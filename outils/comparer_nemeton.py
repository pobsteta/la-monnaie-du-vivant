#!/usr/bin/env python3
"""Contrôle de concordance avec le paquet nemeton (ADR 0003, mission 004).

Compare les fichiers surveillés du paquet `nemeton`, à sa dernière étiquette
publiée, aux empreintes tenues dans `livre/nemeton-reference.json`.

À la main, depuis la racine du dépôt :

    python3 outils/comparer_nemeton.py

Codes de retour :
    0  à jour : aucun fichier surveillé n'a changé ;
    1  écart : au moins un fichier surveillé a changé, disparu ou été renommé ;
    2  panne : le contrôle n'a pas pu se faire (réseau, GitHub indisponible,
       format d'étiquette inattendu, référence illisible) ;
    3  le script n'a pas pu faire ce qu'on lui demandait (mauvais appel,
       signalement impossible à écrire sur GitHub).

Options utiles :
    --etiquette vX   compare à cette étiquette au lieu de la dernière publiée ;
    --vu "texte"     inscrit dans la référence « vu, sans effet sur le
                     document » pour l'écart constaté (décision de Pascal du
                     29/11/2026) ; le fichier modifié passe ensuite par une PR ;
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

A_JOUR, ECART, PANNE, IMPOSSIBLE = 0, 1, 2, 3

REFERENCE = os.path.join(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
    "livre",
    "nemeton-reference.json",
)
ETIQUETTE_GITHUB = "controle-nemeton"
TITRE_PANNE = "contrôle en panne depuis le "
MARQUE_AVANT_PANNE = "<!-- etat-avant-panne -->"
NOUVELLES = "NEWS.md"
MAX_NOUVELLES = 8000
MAX_DIFFERENCE = 30000

# Les trois formes d'étiquette connues du paquet. Toute autre forme est une panne.
_PUBLIEE = re.compile(r"^v(\d+)\.(\d+)\.(\d+)$")
_DEVELOPPEMENT = re.compile(r"^v\d+\.\d+\.\d+\.9\d{3}$")
_PREVERSION = re.compile(r"^v\d+\.\d+\.\d+(\.\d+)?-.+$")


class Panne(Exception):
    """Le contrôle n'a pas pu se faire."""


class Resultat:
    def __init__(self, code, titre, corps):
        self.code = code
        self.titre = titre
        self.corps = corps

    def texte(self):
        return "# " + self.titre + "\n\n" + self.corps.rstrip() + "\n"


# --- étiquettes ---------------------------------------------------------------


def classer_etiquettes(noms):
    """Rend (publiées triées par version, écartées, inattendues)."""
    publiees, ecartees, inattendues = [], [], []
    for nom in noms:
        if _PUBLIEE.match(nom):
            publiees.append(nom)
        elif _DEVELOPPEMENT.match(nom) or _PREVERSION.match(nom):
            ecartees.append(nom)
        else:
            inattendues.append(nom)
    publiees.sort(key=lambda n: tuple(int(x) for x in _PUBLIEE.match(n).groups()))
    return publiees, ecartees, inattendues


def derniere_publiee(noms):
    publiees, _, inattendues = classer_etiquettes(noms)
    if inattendues:
        raise Panne(
            "format d'étiquette inattendu dans le paquet : "
            + ", ".join(sorted(inattendues)[:10])
            + ". Formes connues : vA.B.C (publiée), vA.B.C.9000 (développement), "
            "vA.B.C-suffixe (préversion)."
        )
    if not publiees:
        raise Panne("aucune étiquette publiée de la forme vA.B.C dans le paquet.")
    return publiees[-1]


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
    sortie = _git(["ls-remote", "--tags", depot], tentatives=tentatives, pause=pause)
    noms = set()
    for ligne in sortie.decode("utf-8", "replace").splitlines():
        _, _, ref = ligne.partition("\t")
        if ref.startswith("refs/tags/"):
            nom = ref[len("refs/tags/"):]
            noms.add(nom[:-3] if nom.endswith("^{}") else nom)
    return sorted(noms)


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
    """SHA-256 de chaque fichier à l'étiquette ; None si le fichier n'y est pas."""
    rendu = {}
    for chemin in fichiers:
        try:
            contenu = _git(["show", "%s:%s" % (etiquette, chemin)], dossier)
        except Panne:
            rendu[chemin] = None
        else:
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


def valider_reference(reference):
    try:
        assert isinstance(reference["depot"], str) and reference["depot"]
        for etat in [reference] + list(reference.get("vus_sans_effet", [])):
            assert isinstance(etat["etiquette"], str) and isinstance(etat["commit"], str)
            assert isinstance(etat["fichiers"], dict) and etat["fichiers"]
            # null : le fichier n'existe pas à cette étiquette (supprimé ou renommé)
            assert all(v is None or isinstance(v, str) for v in etat["fichiers"].values())
    except (AssertionError, KeyError, TypeError) as e:
        raise Panne("référence incomplète ou mal formée : %r" % (e,))


def base_de_comparaison(reference):
    """L'état auquel on compare : la dernière ligne « vu, sans effet » s'il y en
    a une, sinon l'étiquette citée par le document."""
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


def comparer(reference, depot=None, etiquette=None, tentatives=3, pause=15):
    """Compare la référence au paquet. Rend (Resultat, relevé de la version lue)."""
    depot = depot or reference["depot"]
    base = base_de_comparaison(reference)
    citee = reference["etiquette"]
    fichiers = list(base["fichiers"])
    demandee = etiquette is not None
    if not demandee:
        etiquette = derniere_publiee(lister_etiquettes(depot, tentatives, pause))

    with tempfile.TemporaryDirectory(prefix="nemeton-") as dossier:
        commit = rapatrier(depot, etiquette, dossier, tentatives, pause)
        vues = empreintes(dossier, etiquette, fichiers)
        releve = {"etiquette": etiquette, "commit": commit, "fichiers": vues}
        changes = [f for f in fichiers if vues[f] != base["fichiers"][f]]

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
                titre = "À jour : nemeton %s est la dernière version publiée" % etiquette
            else:
                titre = "À jour : nemeton %s ne change aucun fichier surveillé depuis %s" % (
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
        comptes, nouvelles, difference, avertissement = {}, "", "", ""
        try:
            rapatrier(depot, base["etiquette"], dossier, tentatives, pause)
            paire = [base["etiquette"], etiquette]
            if empreintes(dossier, base["etiquette"], fichiers) != base["fichiers"]:
                avertissement = (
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
            avertissement = "Différence détaillée indisponible : %s" % e

    corps = lignes + ["", "| Fichier surveillé | État | Lignes |", "|---|---|---|"]
    for f in fichiers:
        if f not in changes:
            etat = "inchangé"
        elif vues[f] is None:
            etat = "**absent** (supprimé ou renommé)"
        else:
            etat = "**changé**"
        corps.append("| `%s` | %s | %s |" % (f, etat, comptes.get(f, "") if f in changes else ""))
    if avertissement:
        corps += ["", avertissement]
    corps += [
        "",
        "## Que faire",
        "",
        "Pascal décide (ADR 0003, point 6) :",
        "",
        "- la section « Mesurer » doit changer : une mission la met à jour et fait "
        "passer `livre/nemeton-reference.json` à `%s` ;" % etiquette,
        "- vu, sans effet sur le document : `python3 outils/comparer_nemeton.py "
        "--vu \"pourquoi\"` inscrit la ligne dans la référence, qui passe par une PR.",
        "",
        "Ce signalement se referme seul quand la référence est à jour. Fermé à la "
        "main sans cela, il se rouvre au contrôle suivant.",
    ]
    if nouvelles:
        corps += [
            "",
            "## Ce que le paquet annonce (`NEWS.md`, lignes ajoutées)",
            "",
            "````markdown",
            _tronquer(nouvelles, MAX_NOUVELLES),
            "````",
        ]
    if difference:
        corps += [
            "",
            "## Différence des fichiers surveillés",
            "",
            "````diff",
            _tronquer(difference.rstrip(), MAX_DIFFERENCE),
            "````",
        ]
    return Resultat(ECART, titre, "\n".join(corps)), releve


def _date_fr(jour):
    return jour.strftime("%d/%m/%Y")


def _aujourdhui():
    return datetime.datetime.now(datetime.timezone.utc).date()


def controler(chemin_reference=REFERENCE, depot=None, etiquette=None,
              tentatives=3, pause=15, jour=None):
    """Le contrôle entier : ne lève jamais Panne, la rend en Resultat de code 2."""
    try:
        reference = lire_reference(chemin_reference)
        return comparer(reference, depot, etiquette, tentatives, pause)
    except Panne as e:
        corps = (
            "Le contrôle quotidien n'a pas pu comparer `nemeton` à la référence : "
            "on ne sait pas si le document est à jour.\n\n"
            "- Cause : %s\n"
            "- Constaté le %s (UTC)\n\n"
            "Ce signalement se referme seul quand le contrôle repasse."
            % (e, _date_fr(jour or _aujourdhui()))
        )
        return Resultat(PANNE, TITRE_PANNE + _date_fr(jour or _aujourdhui()), corps), None


# --- « vu, sans effet » ---------------------------------------------------------


def inscrire_vu(chemin_reference, releve, note, jour=None):
    """Ajoute à la référence la ligne « vu, sans effet sur le document »."""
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
    with open(chemin_reference, "w", encoding="utf-8") as f:
        json.dump(reference, f, ensure_ascii=False, indent=2)
        f.write("\n")


# --- le signalement unique ------------------------------------------------------


def choisir_signalement(signalements):
    """Le signalement unique : celui qui est ouvert, sinon le plus récent."""
    if not signalements:
        return None
    ouverts = [s for s in signalements if s["state"] == "OPEN"]
    return max(ouverts or signalements, key=lambda s: s["number"])


def decider(resultat, signalement):
    """Rend la liste des gestes à faire sur le signalement unique.

    Gestes : ("creer", titre, corps), ("rouvrir",), ("editer", titre, corps),
    ("commenter", texte), ("fermer", texte). Décisions de Pascal du 29/11/2026 :
    la panne s'écrit dans le même signalement sous un titre distinct, et il se
    referme seul quand le contrôle repasse ; un signalement fermé à la main se
    rouvre tant que l'écart existe.
    """
    ouvert = signalement is not None and signalement["state"] == "OPEN"
    ancien_titre = signalement["title"] if signalement else ""
    ancien_corps = (signalement.get("body") or "") if signalement else ""
    titre, corps = resultat.titre, resultat.corps

    if resultat.code == A_JOUR:
        if ouvert:
            return [("fermer", "Le contrôle est repassé. " + titre + ".")]
        return []

    if resultat.code == PANNE and ouvert:
        if ancien_titre.startswith(TITRE_PANNE):
            titre = ancien_titre  # la date du début de la panne est gardée
            _, marque, avant = ancien_corps.partition(MARQUE_AVANT_PANNE)
            if marque:
                corps += "\n\n" + MARQUE_AVANT_PANNE + avant
            return [("editer", titre, corps)]
        corps += (
            "\n\n" + MARQUE_AVANT_PANNE + "\n## Dernier état connu avant la panne\n\n"
            "**" + ancien_titre + "**\n\n" + ancien_corps
        )

    if signalement is None:
        return [("creer", titre, corps)]
    gestes = []
    if not ouvert:
        gestes.append(("rouvrir",))
    gestes.append(("editer", titre, corps))
    if not ouvert and resultat.code == ECART:
        gestes.append(("commenter", "Rouvert : l'écart existe toujours. " + titre + "."))
    elif titre != ancien_titre:
        gestes.append(("commenter", titre + "."))
    return gestes


def _gh(args, entree=None):
    fait = subprocess.run(["gh"] + args, input=entree, capture_output=True, text=True)
    if fait.returncode != 0:
        raise RuntimeError("gh %s : %s" % (" ".join(args[:2]), fait.stderr.strip()))
    return fait.stdout


def signaler(resultat, gh=_gh):
    """Tient le signalement unique sur GitHub, avec l'outil gh."""
    champs = "number,state,title,body"
    signalements = json.loads(
        gh(["issue", "list", "--label", ETIQUETTE_GITHUB, "--state", "all",
            "--limit", "100", "--json", champs])
    )
    signalement = choisir_signalement(signalements)
    numero = str(signalement["number"]) if signalement else None
    gestes = decider(resultat, signalement)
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
        elif geste[0] == "fermer":
            gh(["issue", "close", numero, "--comment", geste[1]])
    return gestes


# --- ligne de commande ----------------------------------------------------------


class _Analyseur(argparse.ArgumentParser):
    def error(self, message):
        self.print_usage(sys.stderr)
        self.exit(IMPOSSIBLE, "%s : %s\n" % (self.prog, message))


def main(argv=None):
    analyseur = _Analyseur(
        description="Compare les fichiers surveillés de nemeton à la référence.",
        epilog="Codes de retour : 0 à jour, 1 écart, 2 panne, 3 appel ou signalement impossible.",
    )
    analyseur.add_argument("--reference", default=REFERENCE, help="fichier de référence")
    analyseur.add_argument("--depot", help="dépôt du paquet (par défaut : celui de la référence)")
    analyseur.add_argument("--etiquette", help="étiquette à comparer (par défaut : la dernière publiée)")
    analyseur.add_argument("--vu", metavar="TEXTE", help="inscrire « vu, sans effet sur le document »")
    analyseur.add_argument("--signaler", action="store_true", help="tenir le signalement unique sur GitHub")
    options = analyseur.parse_args(argv)

    resultat, releve = controler(options.reference, options.depot, options.etiquette)
    print(resultat.texte())

    if options.vu is not None:
        if resultat.code != ECART:
            print("Rien n'est inscrit : il n'y a pas d'écart à déclarer sans effet.", file=sys.stderr)
        elif not options.vu.strip():
            print("Rien n'est inscrit : le texte de --vu est vide.", file=sys.stderr)
            return IMPOSSIBLE
        else:
            inscrire_vu(options.reference, releve, options.vu.strip())
            print("Inscrit dans %s : %s vu, sans effet sur le document. À faire "
                  "passer par une PR." % (options.reference, releve["etiquette"]), file=sys.stderr)

    if options.signaler:
        try:
            for geste in signaler(resultat):
                print("signalement : " + geste[0], file=sys.stderr)
        except (RuntimeError, OSError, ValueError) as e:
            print("Signalement impossible : %s" % e, file=sys.stderr)
            return IMPOSSIBLE
    return resultat.code


if __name__ == "__main__":
    sys.exit(main())
