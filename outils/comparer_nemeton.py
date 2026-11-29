#!/usr/bin/env python3
"""Contrôle de concordance avec le paquet nemeton (ADR 0003, mission 004).

Compare les fichiers surveillés du paquet `nemeton`, à sa dernière étiquette
publiée, aux empreintes tenues dans `livre/nemeton-reference.json`.

À la main, depuis la racine du dépôt :

    python3 outils/comparer_nemeton.py

Codes de retour :
    0  à jour : aucun fichier surveillé n'a changé (ou : ligne « vu » inscrite) ;
    1  écart : au moins un fichier surveillé a changé, disparu ou été renommé ;
    2  panne : le contrôle n'a pas pu se faire (réseau, GitHub indisponible,
       format d'étiquette inattendu, référence illisible ou incohérente,
       erreur inattendue du script) ;
    3  le script n'a pas pu faire ce qu'on lui demandait (mauvais appel, --vu
       refusé ou sans objet, signalement impossible à écrire sur GitHub).

Options utiles :
    --etiquette vX   compare à cette étiquette au lieu de la dernière publiée ;
    --vu "texte"     avec --etiquette vX (celle du signalement lu) : inscrit
                     dans la référence « vX vu, sans effet sur le document »
                     (décision de Pascal du 29/11/2026) ; le fichier modifié
                     passe ensuite par une PR. Refusé si un fichier surveillé
                     est absent à vX : un renommage se traite en mettant à
                     jour la liste des fichiers dans la référence ;
    --signaler       tient le signalement unique sur GitHub (réservé à
                     l'automatisation : demande l'outil gh et un jeton).

Bibliothèque standard seule ; git doit être installé. Rien n'est écrit dans le
dépôt du paquet : il est seulement lu.
"""

import argparse
import datetime
import hashlib
import json
import os
import re
import subprocess
import sys
import tempfile
import time
import traceback

A_JOUR, ECART, PANNE, IMPOSSIBLE = 0, 1, 2, 3

REFERENCE = os.path.join(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
    "livre",
    "nemeton-reference.json",
)
ETIQUETTE_GITHUB = "controle-nemeton"
TITRE_A_JOUR = "À jour : "  # titre du compte rendu ; celui du signalement est daté
# Titres du signalement unique : l'état, puis une date JJ/MM/AAAA.
ETATS = {
    A_JOUR: "À jour au ",
    ECART: "Écart depuis le ",
    PANNE: "Contrôle en panne depuis le ",
}
TITRE_PANNE = ETATS[PANNE]
# Marque cachée du signalement unique : seul un signalement qui la porte est
# modifié ou fermé par ce script.
MARQUE_SIGNALEMENT = "<!-- controle-nemeton : signalement unique, tenu par outils/comparer_nemeton.py -->"
MARQUE_AVANT_PANNE = "<!-- etat-avant-panne -->"
# Ligne cachée du signalement : la version comparée et les fichiers changés de
# l'écart signalé, pour savoir le lendemain si l'écart est encore le même.
MARQUE_ECART = "<!-- ecart-signale : %s -->"
NOUVELLES = "NEWS.md"
MAX_NOUVELLES = 8000
MAX_DIFFERENCE = 30000

# Les trois formes d'étiquette connues du paquet. Toute autre forme est une panne.
_PUBLIEE = re.compile(r"v(\d+)\.(\d+)\.(\d+)\Z")
_DEVELOPPEMENT = re.compile(r"v\d+\.\d+\.\d+\.9\d{3}\Z")
_PREVERSION = re.compile(r"v\d+\.\d+\.\d+(\.\d+)?-[^\s]+\Z")
_EMPREINTE = re.compile(r"[0-9a-f]{64}\Z")


class Panne(Exception):
    """Le contrôle n'a pas pu se faire."""


class Resultat:
    def __init__(self, code, titre, corps, ecart=None):
        self.code = code
        self.titre = titre
        self.corps = corps
        # pour un écart : la version comparée et les fichiers changés, en une ligne
        self.ecart = ecart if ecart is not None else titre

    def texte(self):
        return "# " + self.titre + "\n\n" + self.corps.rstrip() + "\n"


# --- étiquettes ---------------------------------------------------------------


def version(nom):
    """Le numéro d'une étiquette publiée, en triplet d'entiers ; None sinon."""
    trouve = _PUBLIEE.match(nom) if isinstance(nom, str) else None
    return tuple(int(x) for x in trouve.groups()) if trouve else None


def classer_etiquettes(noms):
    """Rend (publiées triées par version, écartées, inattendues)."""
    publiees, ecartees, inattendues = [], [], []
    for nom in noms:
        if version(nom):
            publiees.append(nom)
        elif _DEVELOPPEMENT.match(nom) or _PREVERSION.match(nom):
            ecartees.append(nom)
        else:
            inattendues.append(nom)
    publiees.sort(key=version)
    return publiees, ecartees, inattendues


def derniere_publiee(etiquettes):
    """La plus grande étiquette publiée.

    `etiquettes` : les noms, ou un dictionnaire nom → date de création (secondes).
    Avec les dates, si l'étiquette publiée la plus récemment créée n'est pas la
    plus grande, c'est une panne : le schéma de version a peut-être changé.
    """
    publiees, _, inattendues = classer_etiquettes(etiquettes)
    if inattendues:
        raise Panne(
            "format d'étiquette inattendu dans le paquet : "
            + ", ".join(repr(n) for n in sorted(inattendues)[:10])
            + ". Formes connues : vA.B.C (publiée), vA.B.C.9000 (développement), "
            "vA.B.C-suffixe (préversion)."
        )
    if not publiees:
        raise Panne("aucune étiquette publiée de la forme vA.B.C dans le paquet.")
    grande = publiees[-1]
    if isinstance(etiquettes, dict):
        recente = max(publiees, key=lambda n: (etiquettes[n], version(n)))
        if etiquettes[recente] > etiquettes[grande]:
            raise Panne(
                "l'étiquette la plus récemment créée (%s, le %s) n'est pas la plus "
                "grande (%s, créée le %s) : le schéma de version a peut-être changé."
                % (recente, _date_fr(datetime.date.fromtimestamp(etiquettes[recente])),
                   grande, _date_fr(datetime.date.fromtimestamp(etiquettes[grande])))
            )
    return grande


# --- git ----------------------------------------------------------------------


def _git(args, dossier=None, tentatives=1, pause=15):
    """Lance git ; rend la sortie en octets ; lève Panne après les tentatives."""
    env = dict(os.environ, GIT_TERMINAL_PROMPT="0", LC_ALL="C")
    erreur = ""
    for essai in range(tentatives):
        if essai:
            time.sleep(pause)
        try:
            fait = subprocess.run(
                ["git"] + args, cwd=dossier, env=env, capture_output=True, timeout=180
            )
        except FileNotFoundError:
            raise Panne("git n'est pas installé sur cette machine.")
        except subprocess.TimeoutExpired:
            erreur = "délai dépassé (180 s)"
            continue
        if fait.returncode == 0:
            return fait.stdout
        erreur = fait.stderr.decode("utf-8", "replace").strip().splitlines()[-1:]
        erreur = erreur[0] if erreur else "code %d" % fait.returncode
    raise Panne("git %s a échoué : %s" % (args[0], erreur))


def lister_etiquettes(depot, tentatives=3, pause=15):
    """Rend {nom de l'étiquette : date de création en secondes}.

    Les étiquettes sont rapatriées sans le contenu des fichiers (quelques Mo) ;
    la date est celle de l'étiquette annotée, sinon celle de son commit.
    """
    if not _git(["ls-remote", "--tags", depot], None, tentatives, pause).strip():
        return {}  # un dépôt joignable, sans aucune étiquette
    with tempfile.TemporaryDirectory(prefix="nemeton-") as dossier:
        _git(["init", "-q", dossier])
        _git(["remote", "add", "paquet", depot], dossier)
        _git(
            ["fetch", "-q", "--no-tags", "--depth", "1", "--filter=blob:none", "paquet",
             "refs/tags/*:refs/tags/*"],
            dossier, tentatives, pause,
        )
        sortie = _git(
            ["for-each-ref", "--format=%(creatordate:unix)%09%(refname)", "refs/tags"], dossier
        )
    etiquettes = {}
    for ligne in sortie.decode("utf-8", "replace").split("\n"):
        date, _, ref = ligne.partition("\t")
        if ref.startswith("refs/tags/"):
            etiquettes[ref[len("refs/tags/"):]] = int(date)
    return etiquettes


def rapatrier(depot, etiquette, dossier, tentatives=3, pause=15):
    """Rapatrie une étiquette (profondeur 1) dans le dépôt de travail."""
    if not os.path.isdir(os.path.join(dossier, ".git")):
        _git(["init", "-q", dossier])
    ref = "refs/tags/%s:refs/tags/%s" % (etiquette, etiquette)
    _git(
        ["fetch", "-q", "--no-tags", "--depth", "1", depot, ref],
        dossier,
        tentatives,
        pause,
    )
    return _git(["rev-parse", etiquette + "^{commit}"], dossier).decode().strip()


def empreintes(dossier, etiquette, fichiers):
    """SHA-256 de chaque fichier à l'étiquette ; None si le fichier n'y est pas.

    « Absent » est établi par la liste des fichiers de l'étiquette ; un échec de
    git à la lecture est une panne, pas une absence.
    """
    rendu = {}
    for chemin in fichiers:
        if not _git(["ls-tree", etiquette, "--", chemin], dossier).strip():
            rendu[chemin] = None
        else:
            contenu = _git(["show", "%s:%s" % (etiquette, chemin)], dossier)
            rendu[chemin] = hashlib.sha256(contenu).hexdigest()
    return rendu


def relever(depot, etiquette, fichiers, tentatives=3, pause=15):
    """Rend (commit, empreintes) des fichiers à une étiquette du paquet."""
    with tempfile.TemporaryDirectory(prefix="nemeton-") as dossier:
        commit = rapatrier(depot, etiquette, dossier, tentatives, pause)
        return commit, empreintes(dossier, etiquette, fichiers)


# --- référence ----------------------------------------------------------------


def lire_reference(chemin):
    try:
        with open(chemin, encoding="utf-8") as f:
            reference = json.load(f)
    except (OSError, ValueError) as e:
        raise Panne("référence illisible (%s) : %s" % (chemin, e))
    valider_reference(reference)
    return reference


def _valider_fichiers(fichiers, ou):
    if not isinstance(fichiers, dict) or not fichiers:
        raise Panne("référence : la liste des fichiers manque (%s)." % ou)
    for chemin, empreinte in fichiers.items():
        if not (isinstance(empreinte, str) and _EMPREINTE.match(empreinte)):
            raise Panne(
                "référence : l'empreinte de %s n'est pas un SHA-256 (%s). Un fichier "
                "absent ne s'inscrit pas : on met à jour la liste des fichiers." % (chemin, ou)
            )


def valider_reference(reference):
    """Lève Panne si la référence est incomplète ou incohérente."""
    if not isinstance(reference, dict):
        raise Panne("référence : un objet JSON est attendu.")
    for champ in ("depot", "etiquette", "commit"):
        if not (isinstance(reference.get(champ), str) and reference[champ]):
            raise Panne("référence : le champ « %s » manque." % champ)
    if not version(reference["etiquette"]):
        raise Panne(
            "référence : l'étiquette citée %r n'est pas une version publiée vA.B.C "
            "(jamais de .9000 ni de préversion, ADR 0003)." % reference["etiquette"]
        )
    _valider_fichiers(reference.get("fichiers"), "version citée")
    vus = reference.get("vus_sans_effet", [])
    if not isinstance(vus, list):
        raise Panne("référence : « vus_sans_effet » doit être une liste.")
    precedente = reference["etiquette"]
    for vu in vus:
        if not isinstance(vu, dict) or not version(vu.get("etiquette")) \
                or not isinstance(vu.get("commit"), str):
            raise Panne("référence : une ligne « vu » n'a pas d'étiquette publiée ou de commit.")
        ou = "ligne « vu » %s" % vu["etiquette"]
        if version(vu["etiquette"]) <= version(precedente):
            raise Panne(
                "référence : la %s n'est pas plus récente que %s. Quand l'étiquette "
                "citée change, « vus_sans_effet » se vide." % (ou, precedente)
            )
        _valider_fichiers(vu.get("fichiers"), ou)
        if set(vu["fichiers"]) != set(reference["fichiers"]):
            raise Panne(
                "référence : les fichiers de la %s ne sont pas ceux de la version citée. "
                "Quand la liste des fichiers surveillés change, « vus_sans_effet » se vide." % ou
            )
        precedente = vu["etiquette"]


def base_de_comparaison(reference):
    """L'état auquel on compare : la dernière ligne « vu, sans effet » s'il y en
    a une, sinon l'étiquette citée par le document. La liste des fichiers
    surveillés, elle, vient toujours de la version citée."""
    vus = reference.get("vus_sans_effet") or []
    return vus[-1] if vus else reference


# --- comparaison --------------------------------------------------------------


def _lien_comparaison(depot, ancienne, nouvelle):
    if depot.startswith("https://github.com/"):
        base = depot[:-4] if depot.endswith(".git") else depot
        return "%s/compare/%s...%s" % (base.rstrip("/"), ancienne, nouvelle)
    return None


def _tronquer(texte, maximum):
    if len(texte) <= maximum:
        return texte
    return texte[:maximum] + "\n[… tronqué : voir le lien de comparaison]"


def neutraliser(texte):
    """Rend inoffensif un texte venu du paquet : il ne peut plus porter une des
    marques cachées du signalement."""
    return texte.replace("<!--", "<!\u200b--")


def bloc_de_code(texte, langage):
    """Un bloc de code dont la clôture est plus longue que toute suite d'accents
    graves du contenu : le contenu ne peut pas en sortir."""
    texte = neutraliser(texte)
    plus_longue = max([len(s) for s in re.findall(r"`+", texte)] + [2])
    cloture = "`" * (plus_longue + 1)
    return [cloture + langage, texte, cloture]


def titres_des_nouvelles(nouvelles, maximum=12):
    """Les titres de NEWS.md des versions traversées, en lignes inertes."""
    titres = [l.strip() for l in nouvelles.splitlines() if re.match(r"#{1,2} \S", l)]
    lignes = []
    for titre in titres[:maximum]:
        niveau, _, texte = titre.partition(" ")
        texte = neutraliser(texte.strip().replace("`", "'"))[:160]
        lignes.append("%s- `%s`" % ("" if niveau == "#" else "  ", texte))
    if len(titres) > maximum:
        lignes.append("- … (%d autres titres : voir plus bas)" % (len(titres) - maximum))
    return lignes


def comparer(reference, depot=None, etiquette=None, tentatives=3, pause=15):
    """Compare la référence au paquet. Rend (Resultat, relevé de la version lue)."""
    depot = depot or reference["depot"]
    base = base_de_comparaison(reference)
    citee = reference["etiquette"]
    fichiers = list(reference["fichiers"])  # jamais ceux d'une ligne « vu »
    demandee = etiquette is not None
    if not demandee:
        etiquette = derniere_publiee(lister_etiquettes(depot, tentatives, pause))

    with tempfile.TemporaryDirectory(prefix="nemeton-") as dossier:
        commit = rapatrier(depot, etiquette, dossier, tentatives, pause)
        vues = empreintes(dossier, etiquette, fichiers)
        releve = {"etiquette": etiquette, "commit": commit, "fichiers": vues}
        # Un fichier absent n'est jamais « à jour ».
        changes = [f for f in fichiers if vues[f] is None or vues[f] != base["fichiers"][f]]

        lignes = [
            "- Version citée par le document : `%s` (commit `%s`)"
            % (citee, reference["commit"][:7])
        ]
        if base is not reference:
            lignes.append(
                "- Dernière version vue « sans effet sur le document » : `%s` "
                "(commit `%s`, le %s) : c'est à elle qu'on compare"
                % (base["etiquette"], base["commit"][:7], base.get("date", "?"))
            )
        lignes.append(
            "- %s : `%s` (commit `%s`)"
            % ("Version comparée, demandée à la main" if demandee else "Dernière version publiée",
               etiquette, commit[:7])
        )

        if not changes:
            if etiquette == base["etiquette"] and not demandee:
                titre = TITRE_A_JOUR + "nemeton %s est la dernière version publiée" % etiquette
            else:
                titre = TITRE_A_JOUR + "nemeton %s ne change aucun fichier surveillé depuis %s" % (
                    etiquette, base["etiquette"])
            return Resultat(A_JOUR, titre, "\n".join(lignes)), releve

        if len(changes) > 1:
            titre = "nemeton %s : %d fichiers surveillés sur %d ont changé depuis %s" % (
                etiquette, len(changes), len(fichiers), base["etiquette"])
        else:
            titre = "nemeton %s : 1 fichier surveillé sur %d a changé depuis %s" % (
                etiquette, len(fichiers), base["etiquette"])

        lien = _lien_comparaison(depot, base["etiquette"], etiquette)
        if lien:
            lignes.append("- Comparaison sur GitHub : %s" % lien)

        # La différence demande aussi l'ancienne étiquette ; sans elle, l'écart
        # reste établi par les empreintes.
        comptes, nouvelles, difference, avertissements = {}, "", "", []
        try:
            commit_base = rapatrier(depot, base["etiquette"], dossier, tentatives, pause)
            paire = [base["etiquette"], etiquette]
            if commit_base != base["commit"]:
                avertissements.append(
                    "**Attention :** l'étiquette `%s` ne désigne plus le commit de la "
                    "référence (`%s`) mais `%s` : elle a été déplacée."
                    % (base["etiquette"], base["commit"][:7], commit_base[:7])
                )
            if empreintes(dossier, base["etiquette"], fichiers) != base["fichiers"]:
                avertissements.append(
                    "**Attention :** les empreintes de la référence ne sont pas celles "
                    "des fichiers à l'étiquette `%s` qu'elle nomme. La référence est à "
                    "refaire." % base["etiquette"]
                )
            brut = _git(["diff", "--numstat"] + paire + ["--"] + changes, dossier)
            for ligne in brut.decode("utf-8", "replace").splitlines():
                plus, moins, chemin = ligne.split("\t", 2)
                comptes[chemin] = "+%s −%s" % (plus, moins)
            brut = _git(["diff", "-U0"] + paire + ["--", NOUVELLES], dossier)
            nouvelles = "\n".join(
                l[1:]
                for l in brut.decode("utf-8", "replace").splitlines()
                if l.startswith("+") and not l.startswith("+++")
            ).strip()
            difference = _git(["diff"] + paire + ["--"] + changes, dossier).decode(
                "utf-8", "replace"
            )
        except Panne as e:
            avertissements.append("Différence détaillée indisponible : %s" % neutraliser(str(e)))

    corps = lignes + ["", "| Fichier surveillé | État | Lignes |", "|---|---|---|"]
    for f in fichiers:
        if f not in changes:
            etat = "inchangé"
        elif vues[f] is None:
            etat = "**absent** (supprimé ou renommé)"
        else:
            etat = "**changé**"
        corps.append("| `%s` | %s | %s |" % (f, etat, comptes.get(f, "") if f in changes else ""))
    for avertissement in avertissements:
        corps += ["", avertissement]
    titres = titres_des_nouvelles(nouvelles)
    if titres:
        corps += ["", "Ce que le paquet annonce (titres de `NEWS.md` des versions traversées) :", ""]
        corps += titres
    corps += [
        "",
        "## Que faire",
        "",
        "Pascal décide (ADR 0003, point 6) :",
        "",
        "- la section « Mesurer » doit changer : une mission la met à jour et fait "
        "passer `livre/nemeton-reference.json` à `%s` ;" % etiquette,
        "- vu, sans effet sur le document : `python3 outils/comparer_nemeton.py "
        "--etiquette %s --vu \"pourquoi\"` inscrit la ligne dans la référence, qui "
        "passe par une PR ;" % etiquette,
        "- un fichier absent (renommé) : la liste des fichiers de la référence est "
        "à mettre à jour ; « vu » est alors refusé.",
        "",
        "Ce signalement reste ouvert : c'est le tableau de bord du contrôle. Il "
        "repasse « à jour » quand la référence est mise à jour ; fermé à la main, il "
        "est rouvert au contrôle suivant.",
    ]
    if nouvelles:
        corps += [
            "",
            "## Ce que le paquet annonce (`NEWS.md`, lignes ajoutées)",
            "",
        ] + bloc_de_code(_tronquer(nouvelles, MAX_NOUVELLES), "markdown")
    if difference:
        corps += [
            "",
            "## Différence des fichiers surveillés",
            "",
        ] + bloc_de_code(_tronquer(difference.rstrip(), MAX_DIFFERENCE), "diff")
    return Resultat(ECART, titre, "\n".join(corps), etiquette + " ; " + ", ".join(changes)), releve


def _date_fr(jour):
    """JJ/MM/AAAA, d'une date ou d'une date et heure."""
    return jour.strftime("%d/%m/%Y")


def _aujourdhui():
    return datetime.datetime.now(datetime.timezone.utc).date()


def controler(chemin_reference=REFERENCE, depot=None, etiquette=None,
              tentatives=3, pause=15, jour=None):
    """Le contrôle entier. Ne lève rien : une panne, comme toute erreur
    inattendue, est rendue en Resultat de code 2 (jamais en « écart »)."""
    try:
        reference = lire_reference(chemin_reference)
        return comparer(reference, depot, etiquette, tentatives, pause)
    except Panne as e:
        cause = str(e)
    except Exception as e:  # une erreur du script n'est ni « à jour » ni « écart »
        traceback.print_exc(file=sys.stderr)
        cause = "erreur inattendue du script (%s : %s)" % (type(e).__name__, e)
    jour = _date_fr(jour or _aujourdhui())
    corps = (
        "Le contrôle quotidien n'a pas pu comparer `nemeton` à la référence : "
        "on ne sait pas si le document est à jour.\n\n"
        "- Cause : %s\n"
        "- Constaté le %s (UTC)\n\n"
        "Le titre reprendra l'état du contrôle dès qu'il repassera."
        % (neutraliser(" ".join(cause.split())), jour)
    )
    return Resultat(PANNE, TITRE_PANNE + jour, corps), None


# --- « vu, sans effet » ---------------------------------------------------------


def inscrire_vu(chemin_reference, releve, note, jour=None):
    """Ajoute à la référence la ligne « vu, sans effet sur le document » pour
    l'étiquette relevée, et pour elle seule. Lève Panne si la ligne est refusée."""
    absents = [f for f, e in releve["fichiers"].items() if e is None]
    if absents:
        raise Panne(
            "fichier surveillé absent à %s : %s. Un renommage ou une suppression se "
            "traite en mettant à jour la liste des fichiers dans la référence, pas par « vu »."
            % (releve["etiquette"], ", ".join(absents))
        )
    reference = lire_reference(chemin_reference)
    reference.setdefault("vus_sans_effet", []).append(
        {
            "etiquette": releve["etiquette"],
            "commit": releve["commit"],
            "date": (jour or _aujourdhui()).isoformat(),
            "note": note,
            "fichiers": releve["fichiers"],
        }
    )
    valider_reference(reference)  # refuse une étiquette non publiée ou trop ancienne
    with open(chemin_reference, "w", encoding="utf-8") as f:
        json.dump(reference, f, ensure_ascii=False, indent=2)
        f.write("\n")


# --- le signalement unique ------------------------------------------------------


def choisir_signalement(signalements):
    """Le signalement unique parmi ceux que rend la recherche par étiquette GitHub.

    Seuls comptent ceux qui portent la marque cachée : un signalement écrit par
    quelqu'un d'autre n'est jamais touché. Plusieurs ouverts avec la marque :
    on n'écrit rien (RuntimeError, code 3). Sinon l'ouvert, sinon le plus récent.
    """
    marques = [s for s in signalements if MARQUE_SIGNALEMENT in (s.get("body") or "")]
    ouverts = [s for s in marques if s["state"] == "OPEN"]
    if len(ouverts) > 1:
        raise RuntimeError(
            "plusieurs signalements ouverts portent la marque du contrôle (%s) : rien "
            "n'est écrit, il faut n'en garder qu'un."
            % ", ".join("n° %d" % s["number"] for s in ouverts)
        )
    if not marques:
        return None
    return max(ouverts or marques, key=lambda s: s["number"])


def lire_titre(titre):
    """Rend (état, date JJ/MM/AAAA) d'un titre du signalement ; (None, None) sinon."""
    for etat, debut in ETATS.items():
        trouve = re.match(re.escape(debut) + r"(\d{2}/\d{2}/\d{4})", titre or "")
        if trouve:
            return etat, trouve.group(1)
    return None, None


def decider(resultat, signalement, maintenant=None):
    """Rend la liste des gestes à faire sur le signalement unique.

    Gestes : ("creer", titre, corps), ("rouvrir",), ("editer", titre, corps),
    ("commenter", texte). Le signalement n'est jamais fermé : il reste ouvert en
    permanence et sert de tableau de bord (ADR 0003, précisions de Pascal du
    29/11/2026). Fermé à la main, il est rouvert, quel que soit l'état.

    Titre : « À jour au J : … » (J change chaque jour), « Écart depuis le J : … »
    et « Contrôle en panne depuis le J » (J gardé tant que l'état dure).
    Un commentaire, donc un courriel, quand l'état change, quand le signalement
    est rouvert, et quand, l'état restant « écart », la version comparée ou la
    liste des fichiers changés n'est plus celle de la veille (Pascal ne dit
    « vu » que pour la version qu'il a lue : il doit savoir qu'une autre est
    sortie). Jamais pour un simple changement de date.
    """
    maintenant = maintenant or datetime.datetime.now(datetime.timezone.utc)
    jour = _date_fr(maintenant)
    ouvert = signalement is not None and signalement["state"] == "OPEN"
    ancien_titre = signalement["title"] if signalement else ""
    ancien_corps = (signalement.get("body") or "") if signalement else ""
    ancien_etat, ancienne_date = lire_titre(ancien_titre)
    _, marque, avant = ancien_corps.partition(MARQUE_AVANT_PANNE)
    etat = resultat.code

    ecart_signale = re.search(re.escape(MARQUE_ECART) .replace("%s", "(.*?)"), ancien_corps)
    meme_ecart = ecart_signale is not None and ecart_signale.group(1) == resultat.ecart
    corps = (
        MARQUE_SIGNALEMENT + "\n"
        + (MARQUE_ECART % resultat.ecart + "\n" if etat == ECART else "")
        + "Dernier contrôle : le %s à %s UTC. Si cette date a plus de deux jours, "
        "le contrôle ne tourne plus.\n\n" % (jour, maintenant.strftime("%H:%M"))
        + resultat.corps
    )

    depuis = jour
    if etat == ancien_etat and etat != A_JOUR:
        depuis = ancienne_date  # l'état dure : sa date de début est gardée
    elif etat == ECART and ancien_etat == PANNE and marque:
        # l'écart d'avant la panne reprend : il garde sa date
        avant_etat, avant_date = lire_titre(avant.split("**", 2)[1] if avant.count("**") >= 2 else "")
        if avant_etat == ECART:
            depuis = avant_date

    if etat == A_JOUR:
        titre = ETATS[A_JOUR] + jour + " : " + resultat.titre[len(TITRE_A_JOUR):]
    elif etat == ECART:
        titre = ETATS[ECART] + depuis + " : " + resultat.titre
    else:
        titre = ETATS[PANNE] + depuis
        if ancien_etat == PANNE:
            if marque:
                corps += "\n\n" + MARQUE_AVANT_PANNE + avant
        elif signalement is not None:
            corps += (
                "\n\n" + MARQUE_AVANT_PANNE + "\n## Dernier état connu avant la panne\n\n"
                "**" + ancien_titre + "**\n\n"
                + ancien_corps.replace(MARQUE_SIGNALEMENT, "").strip()
            )

    if signalement is None:
        return [("creer", titre, corps)]
    gestes = []
    if not ouvert:
        gestes.append(("rouvrir",))
    gestes.append(("editer", titre, corps))
    if not ouvert:
        gestes.append(("commenter", "Rouvert : ce signalement est le tableau de bord du "
                       "contrôle, il reste ouvert. " + titre + "."))
    elif etat != ancien_etat:
        gestes.append(("commenter", titre + "."))
    elif etat == ECART and not meme_ecart:
        gestes.append(("commenter", "L'écart n'est plus le même que la veille (autre version "
                       "ou autres fichiers) : " + resultat.ecart + ". " + titre + "."))
    return gestes


def _gh(args, entree=None):
    fait = subprocess.run(["gh"] + args, input=entree, capture_output=True, text=True)
    if fait.returncode != 0:
        raise RuntimeError("gh %s : %s" % (" ".join(args[:2]), fait.stderr.strip()))
    return fait.stdout


def signaler(resultat, gh=None, maintenant=None):
    """Tient le signalement unique sur GitHub, avec l'outil gh."""
    gh = gh or _gh
    champs = "number,state,title,body"
    signalements = json.loads(
        gh(["issue", "list", "--label", ETIQUETTE_GITHUB, "--state", "all",
            "--limit", "100", "--json", champs])
    )
    signalement = choisir_signalement(signalements)
    numero = str(signalement["number"]) if signalement else None
    gestes = decider(resultat, signalement, maintenant)
    for geste in gestes:
        if geste[0] == "creer":
            gh(["label", "create", ETIQUETTE_GITHUB, "--force", "--description",
                "Signalement unique du contrôle quotidien de nemeton (ADR 0003)"])
            gh(["issue", "create", "--label", ETIQUETTE_GITHUB, "--title", geste[1],
                "--body-file", "-"], geste[2])
        elif geste[0] == "rouvrir":
            gh(["issue", "reopen", numero])
        elif geste[0] == "editer":
            gh(["issue", "edit", numero, "--title", geste[1], "--body-file", "-"], geste[2])
        elif geste[0] == "commenter":
            gh(["issue", "comment", numero, "--body", geste[1]])
    return gestes


# --- ligne de commande ----------------------------------------------------------


class _Analyseur(argparse.ArgumentParser):
    def error(self, message):
        self.print_usage(sys.stderr)
        self.exit(IMPOSSIBLE, "%s : %s\n" % (self.prog, message))


def _principal(argv):
    analyseur = _Analyseur(
        description="Compare les fichiers surveillés de nemeton à la référence.",
        epilog="Codes de retour : 0 à jour (ou « vu » inscrit), 1 écart, 2 panne, "
               "3 appel, « vu » ou signalement impossible.",
    )
    analyseur.add_argument("--reference", default=REFERENCE, help="fichier de référence")
    analyseur.add_argument("--depot", help="dépôt du paquet (par défaut : celui de la référence)")
    analyseur.add_argument("--etiquette", help="étiquette à comparer (par défaut : la dernière publiée)")
    analyseur.add_argument("--vu", metavar="TEXTE",
                           help="avec --etiquette : inscrire cette étiquette « vue, sans effet sur le document »")
    analyseur.add_argument("--signaler", action="store_true", help="tenir le signalement unique sur GitHub")
    options = analyseur.parse_args(argv)
    if options.signaler and options.etiquette and options.vu is None:
        # le tableau de bord dit l'état face à la DERNIÈRE version publiée
        analyseur.error("--etiquette et --signaler ne vont pas ensemble")
    if options.vu is not None:
        if not options.etiquette:
            analyseur.error("--vu demande --etiquette : l'étiquette du signalement que vous avez lu")
        if options.signaler:
            analyseur.error("--vu et --signaler ne vont pas ensemble")
        if not options.vu.strip():
            analyseur.error("le texte de --vu est vide")

    resultat, releve = controler(options.reference, options.depot, options.etiquette)
    print(resultat.texte())

    if options.vu is not None:
        if resultat.code == PANNE:
            print("Rien n'est inscrit : le contrôle est en panne.")
            return PANNE
        if resultat.code == A_JOUR:
            print("Rien n'est inscrit : il n'y a pas d'écart à déclarer sans effet.")
            return IMPOSSIBLE
        try:
            inscrire_vu(options.reference, releve, options.vu.strip())
        except Panne as e:
            print("Rien n'est inscrit : %s" % e)
            return IMPOSSIBLE
        print("Inscrit dans %s : %s vu, sans effet sur le document. À faire passer par "
              "une PR. Une version plus récente, s'il y en a une, reste comparée et "
              "signalée." % (options.reference, releve["etiquette"]))
        return A_JOUR

    if options.signaler:
        try:
            for geste in signaler(resultat):
                print("signalement : " + geste[0], file=sys.stderr)
        except Exception as e:
            print("Signalement impossible : %s" % " ".join(str(e).split()), file=sys.stderr)
            return IMPOSSIBLE
    return resultat.code


def main(argv=None):
    """Ne laisse sortir aucune erreur sous un code qui dirait « à jour » ou « écart »."""
    try:
        return _principal(argv)
    except Exception:
        traceback.print_exc(file=sys.stderr)
        return IMPOSSIBLE


if __name__ == "__main__":
    sys.exit(main())
