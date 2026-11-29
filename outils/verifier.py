#!/usr/bin/env python3
"""Vérificateur de forme du document (mission 003, ADR 0002 et son complément n° 1).

    python3 outils/verifier.py [dossier] [--termes fichier] [--exceptions fichier]

Il vérifie la forme, et seulement la forme : marqueurs d'état et de source, formes
autorisées, registre et citations, termes, liens. Il ne juge jamais le fond.

Codes de retour (section G) : 0 aucune faute ; 1 au moins une faute ; 2 vérification
impossible (jamais 1 quand c'est le script qui tombe en panne). Tout s'écrit sur la
sortie standard. Python 3, bibliothèque standard seule.
"""

# Refus au-delà de la lettre de l'ADR 0002 (section I et décisions de Pascal du 29/11/2026)
# ----------------------------------------------------------------------------------------
# Le script n'accepte que les lignes qu'il reconnaît comme permises ; dans le doute il refuse,
# sous la règle la plus proche de la section H. Chaque refus ci-dessous va au-delà de la lettre
# de l'ADR et figure dans la demande de fusion. Chacun a son essai (outils/test_verifier_situations.py).
#
# Blocs de code
#  1. Toute ligne qui, espaces de tête retirées, commence par trois accents graves ou plus et n'est
#     pas la clôture « ``` » exacte est forme-non-prevue, dans un bloc (elle le ferme) comme hors bloc.
#  2. Une ouverture « ``` r » (espace avant le mot) ou à quatre accents graves est refusée.
#  3. Dans un bloc de code : seuls les caractères de commande et les invisibles sont refusés ;
#     grec, alphabets mêlés, signes combinants et tabulations passent. Les termes y sont cherchés.
# Tableaux et barres verticales
#  4. Un tableau sans barres extérieures, toute ligne « ---|--- », « ---+--- » ou faite seulement de
#     « - + | : = » est refusé, ainsi qu'un tableau réduit à son en-tête et sa séparation.
#  5. Une barre verticale n'existe pas hors d'une ligne de tableau et hors d'un code en ligne ;
#     dans une ligne de tableau, un code en ligne ne contient pas de barre (chaque cellule est jugée seule).
# Code en ligne, crochets, liens
#  6. Un accent grave non apparié (même longueur, même ligne) est refusé.
#  7. Un crochet n'est permis que pour un lien « [texte](cible) », une image ou le crochet d'un marqueur.
#  8. Liens : crochets imbriqués, espace ou « ? » en tête de cible, cible vide ou réduite à une ancre,
#     cible avec titre : refusés. Seuls « https://x », « http://x » et « mailto:a@b » sont des adresses ;
#     tout autre « x: » est un chemin. Image sans fichier, réduite à une ancre ou externe : lien-casse.
# Caractères et alphabets
#  9. En prose : Cc (hors saut de ligne), Cf, Mn, Me, Co, Cn, Cs, Zl, Zp, tout blanc autre que l'espace,
#     l'insécable et la fine insécable, les remplisseurs U+3164, U+2800, U+115F, U+1160, U+FFA0, et tout
#     mot qui mêle latin, cyrillique ou grec sont refusés (une lettre grecque isolée passe).
# Formes imbriquées
# 10. Le contenu d'une ligne de citation et d'un élément de liste se juge comme une ligne de paragraphe :
#     il ne commence par aucun début de forme (titre, « > », puce, numéro, « + », tableau, accents graves,
#     retrait, ligne de signes, « [x]: », début de liste que Pandoc lirait). Deux espaces après la puce
#     ou le numéro, et deux espaces en fin de ligne (saut forcé), sont refusés.
# 11. Un début de ligne que Pandoc (markdown ou gfm) lit comme une liste est refusé (« d. », « IV. »,
#     « (a) », « (@x) »...). « D. Didion », « C. » et « (GFG) » passent : aucun des deux n'y lit une liste.
#     Les numéros romains de forme inhabituelle (« IVI. ») sont refusés par prudence.
# Marqueurs
# 12. En fin de paragraphe ou d'élément de liste, tout « — *x* » est un marqueur ; si x n'est pas un
#     état : etat-inconnu (« - le hêtre — *Fagus sylvatica* » aussi : mettre des parenthèses).
# 13. Au milieu d'un bloc, seul « — *état valide ou transition* » ou « — *x* [@ » est un marqueur.
#     Dans un titre, une citation, le résumé, une cellule d'en-tête ou une cellule qui n'est pas la
#     dernière, seul un vrai marqueur est une faute. « — *état* » mal écrit au milieu du texte
#     (« —*état* », « – *état* », « — **état** ») est forme-non-prevue.
# 14. Une citation « @clé » précédée de tout caractère qui n'est pas un mot est citation-hors-marqueur.
# Localisateurs et courtes citations
# 15. Interdits : « ; », « @ », « [ », « ] » (ADR), et « * », accent grave, « \ », « ~ », « ^ », accolades,
#     « $ », « < », « > », entités. L'esperluette isolée est permise. Un souligné n'est permis qu'au
#     milieu d'un mot ou d'un chemin (« R/_utils.R » est refusé : Pandoc ne lit plus alors le crochet
#     comme une citation mais comme une citation dans le texte).
# 16. « $ » suivi d'un caractère non blanc, « < » suivi d'une lettre, « / » ou « ! » sont refusés en ligne.
# Termes (décision de Pascal)
# 17. Un terme refusé l'est avec un trait d'union (U+002D, U+2010, U+2011) à la place de l'espace, en toute
#     casse (« Trm » aussi), au pluriel en « s », en pleine chasse, « G 1 », « Ğ 1 », « T.R.M. » compris ;
#     « TRMX » et « G12 » passent. Seule la graphie « Ğ1 » exacte est permise.
# 18. L'expression d'une exception doit être un terme refusé de la liste (ou une graphie refusée de
#     VIVREENFORET) ; « Ğ1 » n'en est pas une (exception-inexacte, elle ne couvre rien). Une exception
#     couvre toutes les largeurs de son terme ; deux exceptions du même fichier qui ne diffèrent que par
#     la largeur rendent le code 2. La graphie de VIVREENFORET s'apparie à la lettre.
# 19. L'URL d'une entrée « texte-… » ou « nemeton-… » du registre commence par « https:// » ou « http:// ».
# Fichiers et contrat
# 20. Un .md en sous-dossier ou atteint par un lien symbolique est forme-non-prevue ; une ligne de plus de
#     20 000 caractères est refusée ; termes.json vide, en double ou aux champs vides, et deux fois la même
#     clé JSON, rendent le code 2 ; une clé de registre avec un blanc est hors convention.
# Blancs et formes reconnues sur le texte brut (troisième relecture)
# 21. Les formes se reconnaissent sur le texte brut (après NFC), comme le fait Pandoc : l'insécable et la
#     fine insécable ne valent une espace que pour la comparaison des termes. Une ligne qui commence par
#     « # », « - », « + », « * », « > », « | » ou « N. » suivi d'un blanc autre que l'espace ordinaire est refusée.
# 22. Une ligne faite seulement de blancs (espaces comprises) n'est pas une ligne vide : refusée. Un blanc
#     (espace, insécable, tabulation) en fin de ligne est refusé, hors d'un bloc de code.
# 23. Un marqueur (vrai : état valide, transition ou « [@ ») dans une légende d'image est refusé.
# 24. Un titre ne se termine ni par des accolades (« {-} », « {lang=fr} », « {#id} ») ni par des dièses fermants.
# 25. Écarts entre lecteurs de Pandoc : un numéro de plus de 9 chiffres suivi d'un point ; « www. » nu (gfm en
#     fait un lien) ; un paragraphe qui commence par « Table: » ou « : » ; « @. » ou « @a) » en début de ligne.
#     L'adresse de courriel nue reste permise (cas c-adresse-de-courriel).
# 26. Italique ou gras non fermé : nombre impair d'astérisques simples ou doubles hors code en ligne, par
#     bloc (par élément, par cellule), ou série de quatre astérisques ou plus.
#
# Limites connues
# ---------------
# - Le script imite Pandoc sans être Pandoc : il reconnaît des formes, il ne lit pas le rendu.
# - Trois relectures ont chacune trouvé un passage neuf ; une quatrième en trouvera sans doute encore.
# - Le relecteur de chaque section lit le rendu (Pandoc, markdown et gfm), pas le seul texte source.
# - La règle des astérisques compte sans apparier : un nombre pair d'astérisques mal placés
#   (« Un * libre et *important — *existe* [@k] ») laisse Pandoc (markdown) afficher l'état sans
#   italique ; le marqueur et sa source restent présents.
# - Les variantes de termes hors de la liste décidée par Pascal ne sont pas vues (« T·R·M », « T R M »,
#   « livre–blanc » au demi-cadratin, « livre_blanc », « jeton de service » au singulier, lettres
#   d'autres écritures).
# - Les numéros romains de forme inhabituelle en majuscules (« IVI. ») sont refusés par prudence.

import datetime
import html
import json
import os
import re
import sys
import unicodedata
from urllib.parse import unquote

RACINE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUTILS = os.path.join(RACINE, "outils")

ETATS = ("existe", "spécifié", "projeté", "ouvert", "abandonné")
LIGNE_MAX = 20000
PLAFOND_TRANSITIONS = 2  # provisoire (ADR 0002, point 6) : gel au bilan du premier cycle
RESUME = "01-resume.md"
CONFORME = "forme vérifiée, fond non vérifié"
CHAMP_ETAT = "État et sources"


class Impossible(Exception):
    """La vérification ne peut pas se faire (code 2)."""


# --------------------------------------------------------------------------- lecture


def _sans_doublon(paires):
    objet = {}
    for cle, valeur in paires:
        if cle in objet:
            raise ValueError("clé en double : %s" % cle)
        objet[cle] = valeur
    return objet


def _constante(nom):
    raise ValueError("constante JSON refusée : %s" % nom)


def lire_json(chemin, nom):
    try:
        with open(chemin, "rb") as f:
            brut = f.read()
        return json.loads(brut.decode("utf-8"), object_pairs_hook=_sans_doublon, parse_constant=_constante)
    except FileNotFoundError:
        raise Impossible("%s absent (%s)" % (nom, chemin))
    except UnicodeDecodeError:
        raise Impossible("%s n'est pas en UTF-8 (%s)" % (nom, chemin))
    except (ValueError, RecursionError):
        raise Impossible("%s illisible : JSON invalide ou clé en double (%s)" % (nom, chemin))
    except OSError as e:
        raise Impossible("%s illisible : %s" % (nom, e.strerror or e))


def charger_termes(chemin):
    donnees = lire_json(chemin, "termes.json")
    if not isinstance(donnees, list):
        raise Impossible("termes.json illisible : une liste d'objets est attendue")
    if not donnees:
        raise Impossible("termes.json illisible : la liste est vide")
    termes = []
    vus = set()
    for e in donnees:
        champs = {"terme", "refusees", "casse", "mot_entier", "permises"}
        if (
            not isinstance(e, dict)
            or not {"terme", "refusees", "casse", "mot_entier"} <= set(e)
            or not set(e) <= champs
            or not isinstance(e["terme"], str)
            or not isinstance(e["casse"], bool)
            or not isinstance(e["mot_entier"], bool)
            or not isinstance(e["refusees"], list)
            or not all(isinstance(x, str) and x.strip() for x in e["refusees"])
            or not isinstance(e.get("permises", []), list)
            or not all(isinstance(x, str) and x.strip() for x in e.get("permises", []))
        ):
            raise Impossible("termes.json illisible : une entrée est incomplète ou mal typée")
        if not e["terme"].strip() or not e["refusees"]:
            raise Impossible("termes.json illisible : une entrée n'a pas de terme ou aucune expression refusée")
        marques = [("terme", norm_espaces(e["terme"]).casefold())] + [
            ("refusee", norm_espaces(x).casefold()) for x in e["refusees"]
        ]
        for m in marques:
            if m in vus:
                raise Impossible("termes.json illisible : « %s » est en double" % m[1])
            vus.add(m)
        if len({m for m in marques if m[0] == "refusee"}) != len(e["refusees"]):
            raise Impossible("termes.json illisible : une expression refusée est en double")
        termes.append(e)
    return termes


def charger_exceptions(chemin, obligatoire):
    if not obligatoire and not os.path.exists(chemin):
        return []
    donnees = lire_json(chemin, "exceptions.json")
    if not isinstance(donnees, list):
        raise Impossible("exceptions.json illisible : une liste d'objets est attendue")
    vues = []
    sortie = []
    for e in donnees:
        if (
            not isinstance(e, dict)
            or set(e) != {"fichier", "expression", "occurrences"}
            or not isinstance(e["fichier"], str)
            or not isinstance(e["expression"], str)
            or not e["expression"].strip()
            or isinstance(e["occurrences"], bool)
            or not isinstance(e["occurrences"], int)
            or e["occurrences"] < 1
        ):
            raise Impossible("exceptions.json illisible : une entrée est incomplète ou mal typée")
        for fichier, expr in vues:
            if fichier == e["fichier"] and meme_largeur(expr, e["expression"]):
                raise Impossible(
                    "exceptions.json illisible : deux entrées ne diffèrent que par la largeur (« %s », « %s »)"
                    % (expr, e["expression"])
                )
        vues.append((e["fichier"], norm_espaces(e["expression"])))
        sortie.append(e)
    return sortie


def norm_espaces(s):
    s = unicodedata.normalize("NFC", s)
    return re.sub(r"\s+", " ", s).strip()


def lire_section(chemin):
    try:
        with open(chemin, "rb") as f:
            brut = f.read()
        texte = brut.decode("utf-8")
    except UnicodeDecodeError:
        raise Impossible("fichier qui n'est pas en UTF-8 : %s" % chemin)
    except OSError as e:
        raise Impossible("fichier illisible : %s (%s)" % (chemin, e.strerror or e))
    texte = unicodedata.normalize("NFC", texte)
    texte = texte.replace("\r\n", "\n").replace("\r", "\n")
    # Les formes se reconnaissent sur le texte brut (après NFC), comme le fait Pandoc : l'insécable et la fine
    # insécable ne valent une espace que pour la comparaison des termes (deplier, brut).
    return texte.split("\n")


def lister_sections(dossier):
    racine, sous, liens = [], [], []
    for nom in sorted(os.listdir(dossier)):
        p = os.path.join(dossier, nom)
        if os.path.isfile(p) and nom.lower().endswith(".md"):
            if os.path.islink(p):
                liens.append(nom)
            else:
                racine.append(nom)
    vus = {os.path.realpath(dossier)}
    for rep, noms_rep, noms in os.walk(dossier, followlinks=True):
        noms_rep.sort()
        reels = []
        for d in list(noms_rep):
            r = os.path.realpath(os.path.join(rep, d))
            if r in vus:
                noms_rep.remove(d)
            else:
                vus.add(r)
        if os.path.abspath(rep) == os.path.abspath(dossier):
            continue
        for nom in sorted(noms):
            if nom.lower().endswith(".md"):
                rel = os.path.relpath(os.path.join(rep, nom), dossier).replace(os.sep, "/")
                sous.append(rel)
    return racine, sous, liens


# --------------------------------------------------------------------------- fautes


class Fautes:
    def __init__(self):
        self.liste = []
        self.vues = set()

    def ajouter(self, fichier, ligne, regle, explication):
        cle = (fichier, ligne, regle, explication)
        if cle in self.vues:
            return
        self.vues.add(cle)
        self.liste.append(cle)

    def lignes(self):
        def ordre(f):
            fichier, ligne, regle, _ = f
            return (fichier, -1 if ligne is None else ligne, regle)

        sortie = []
        for fichier, ligne, regle, expl in sorted(self.liste, key=ordre):
            if ligne is None:
                sortie.append("%s: %s: %s" % (fichier, regle, expl))
            else:
                sortie.append("%s:%d: %s: %s" % (fichier, ligne, regle, expl))
        return sortie


# --------------------------------------------------------------------------- registre

CLE_LIVRE = re.compile(r"livre\Z")
CLE_SIMPLE = re.compile(r"(?:nemeton|texte)-[a-z0-9]+(?:-[a-z0-9]+)*\Z")
CLE_DATEE = re.compile(r"(pascal|claude)-([0-9]{4})-([0-9]{2})-([0-9]{2})-[a-z0-9]+(?:-[a-z0-9]+)*\Z")


def date_parts(v):
    """(a, m, j) si v est un objet CSL de date complet et réel, sinon None."""
    try:
        dp = v["date-parts"]
        if len(dp) != 1 or len(dp[0]) != 3:
            return None
        a, m, j = dp[0]
        if any(isinstance(x, bool) or not isinstance(x, int) for x in (a, m, j)):
            return None
        datetime.date(a, m, j)
        return (a, m, j)
    except Exception:
        return None


def url_http(v):
    return isinstance(v, str) and re.match(r"https?://\S", v) is not None


def non_vide(v):
    return isinstance(v, str) and v.strip() != ""


def juger_registre(entrees, fautes):
    """Renvoie l'ensemble des clés du registre."""
    cles = set()
    comptes = {}
    for e in entrees:
        i = e.get("id")
        if isinstance(i, str):
            comptes[i] = comptes.get(i, 0) + 1
    for i, n in comptes.items():
        if n > 1:
            fautes.ajouter("sources.json", None, "cle-en-double", "la clé « %s » est présente %d fois" % (i, n))
    for e in entrees:
        i = e.get("id")
        if not non_vide(i):
            fautes.ajouter("sources.json", None, "registre-incomplet", "une entrée n'a pas de champ « id »")
            continue
        cles.add(i)
        m = CLE_DATEE.match(i)
        valide = bool(CLE_LIVRE.match(i) or CLE_SIMPLE.match(i))
        if i != i.strip() or any(c.isspace() for c in i):
            valide = False
            m = None
        datec = None
        if m:
            try:
                datec = (int(m.group(2)), int(m.group(3)), int(m.group(4)))
                datetime.date(*datec)
                valide = True
            except ValueError:
                valide = False
        if not valide:
            fautes.ajouter(
                "sources.json", None, "cle-hors-convention",
                "la clé « %s » n'a aucune des formes permises" % i,
            )
            continue
        manque = []
        for champ in ("type", "title"):
            if not non_vide(e.get(champ)):
                manque.append(champ)
        if i == "livre":
            if not non_vide(e.get("ISBN")):
                manque.append("ISBN")
        elif i.startswith("texte-"):
            if not url_http(e.get("URL")):
                manque.append("URL (commençant par https:// ou http://)")
            if date_parts(e.get("accessed")) is None:
                manque.append("accessed")
        elif i.startswith(("pascal-", "claude-")):
            if date_parts(e.get("issued")) != datec:
                manque.append("issued (égal à la date de la clé)")
        elif i.startswith("nemeton-"):
            if not non_vide(e.get("version")):
                manque.append("version")
            u = e.get("URL")
            if not url_http(u):
                manque.append("URL (commençant par https:// ou http://)")
            elif not re.search(r"(?<![0-9a-fA-F])[0-9a-f]{40}(?![0-9a-fA-F])", u):
                manque.append("URL portant le commit entier")
        if manque:
            fautes.ajouter(
                "sources.json", None, "registre-incomplet",
                "« %s » : champ(s) exigé(s) manquant(s) ou faux : %s" % (i, ", ".join(manque)),
            )
    return cles


# --------------------------------------------------------------------------- formes

INVISIBLE = ("Cf", "Cc", "Zl", "Zp")

RE_TITRE = re.compile(r"^(#{1,4}) (\S.*)$")
RE_FENCE_OUVRE = re.compile(r"^```[A-Za-z0-9_+-]*$")
RE_ITEM = re.compile(r"^(?:(-)|([0-9]+)\.) (.*)$")
RE_IMBRIQUE = re.compile(r"^(?:- |[0-9]+\. |[*+] |# |#{1,6}$|>|```|\||~~~)")
RE_ITEM_AUTRE = re.compile(r"^(?:[*+] |[0-9]+\) |[-*+]$|[0-9]+[.)]$)")
RE_IMAGE = re.compile(r"^!\[([^\]]*)\]\(([^()\s]*)\)$")
RE_REGLE = re.compile(r"^[=*_\- ]+$")
RE_REFDEF = re.compile(r"^\[[^\]]+\]:")
# Début de ligne que Pandoc (format markdown) lit comme une liste numérotée ou à exemples.
# Vérifié contre Pandoc 3.x, formats markdown et gfm, sur tous les motifs : un seul des deux suffit à refuser.
_ROMAIN = r"(?=[ivxlcdm])m*(?:cm)?d?(?:cd)?c*(?:xc)?l?(?:xl)?x*(?:ix)?v?(?:iv)?i*"
_ROMAIN_MAJ = _ROMAIN.upper()
RE_FANCY = re.compile(
    r"^(?:\(@[A-Za-z0-9_-]*\)(?:[ \t]|$)"
    r"|@[A-Za-z0-9_-]*[.)](?:[ \t]|$)"
    r"|(?:\([0-9#]+\)|[0-9#]+[.)])(?:[ \t]|$)"
    r"|(?:\([a-z]\)|[a-z][.)])(?:[ \t]|$)"
    r"|(?:\([A-Z]\)|[A-Z]\))(?:[ \t]|$)"
    r"|[A-Z]\.(?:[ \t]{2}|\t|[ \t]*$)"
    r"|(?:\(" + _ROMAIN + r"\)|" + _ROMAIN + r"[.)])(?:[ \t]|$)"
    r"|(?:\(" + _ROMAIN_MAJ + r"\)|" + _ROMAIN_MAJ + r"\))(?:[ \t]|$)"
    r"|(?=[IVXLCDM]{2})" + _ROMAIN_MAJ + r"\.(?:[ \t]|$))"
)
RE_MARQUE_BLANC = re.compile(r"^(#{1,6}|[-+*>|]|[0-9]+\.)[^\S ]")
RE_LIGNE_SIGNES = re.compile(r"^[ \t:|+=-]+$")
RE_DEFINITION = re.compile(r"^(?::{1,} |:::|~ )")
RE_SEPARATEUR = re.compile(r"^\|(?: *:?-+:? *\|)+ *$")  # espaces ordinaires seulement : Pandoc lit sinon un bloc de lignes

RE_MARQUEUR = re.compile(
    r"^(?P<corps>.*?)(?P<mk> — \*(?P<etat>[^*]*)\*(?: \[(?P<src>[^\[\]]*)\])?)$", re.S
)
RE_CELLULE = re.compile(r"^\*(?P<etat>[^*]*)\*(?: \[(?P<src>[^\[\]]*)\])?$")
RE_TYPE_MARQUEUR = re.compile(r" — \*[^*]+\*(?: \[[^\[\]]*\])?$")
_ETATS_VALIDES = "|".join(list(ETATS) + ["transition"])
# Un marqueur au milieu du texte : un état valide (ou « transition »), ou n'importe quel état suivi d'un crochet.
RE_MARQUEUR_DANS_CORPS = re.compile(r" — \*(?:%s)\*| — \*[^*]+\* \[@" % _ETATS_VALIDES)
RE_FAUX_MARQUEUR = re.compile(r"[—–][ ]?\*{1,3}(?:%s)\*{1,3}" % _ETATS_VALIDES)
RE_MARQUEUR_VALIDE_DANS = re.compile(r" — \*(?:%s)\*" % _ETATS_VALIDES)
RE_MARQUEUR_FIN = re.compile(r" — \*(?P<e>[^*]+)\*(?P<c> \[[^\[\]]*\])?$")


def marqueur_final(t):
    """Un « — *x* » en fin d'élément (avec ou sans crochet) est un marqueur ; x peut ne pas être un état."""
    return RE_TYPE_MARQUEUR.search(t.rstrip()) is not None


def contient_marqueur(t):
    """Un vrai marqueur dans un texte qui n'en porte pas : un état valide ou « transition », ou « — *x* [@ »."""
    return RE_MARQUEUR_DANS_CORPS.search(t) is not None


def fautes_caractere(t, code=False):
    """Raison pour laquelle une ligne contient un caractère refusé (après NFC), ou None.

    Dans un bloc de code, seuls les caractères de commande (la tabulation exceptée) et les
    invisibles sont refusés : lettres grecques, alphabets mêlés, signes combinants et tabulations passent.
    """
    for c in t:
        cat = unicodedata.category(c)
        if code and (c == "\t" or cat in ("Mn", "Me")):
            continue
        if cat in ("Cc", "Cf", "Mn", "Me", "Co", "Cn", "Cs", "Zl", "Zp") or c in "\u3164\u2800\u115f\u1160\uffa0":
            return "caractère invisible, de commande ou combinant (U+%04X)" % ord(c)
        if c.isspace() and c not in " \u00a0\u202f":
            return "blanc qui n'est pas une espace ordinaire (U+%04X)" % ord(c)
    if code:
        return None
    for m in re.finditer(r"[^\W\d_]+", t):
        mot = m.group(0)
        if mot.isascii():
            continue
        alph = set()
        for c in mot:
            try:
                nom = unicodedata.name(c)
            except ValueError:
                continue
            premier = nom.split(" ")[0]
            if premier in ("LATIN", "CYRILLIC", "GREEK"):
                alph.add(premier)
        if len(alph) > 1:
            return "mot qui mêle deux alphabets (« %s »)" % mot
    return None


RE_CITATION = re.compile(r"(?<!\w)@[A-Za-z0-9]")
RE_SOULIGNE = re.compile(r"(?<![\w])_{1,2}[^\s_](?:[^_]{0,2000}?[^\s_])?_{1,2}(?![\w])")
RE_ENTITE = re.compile(r"&(?:#[0-9]+|#[xX][0-9A-Fa-f]+|[A-Za-z][A-Za-z0-9]*);")
RE_LIEN = re.compile(r"(!?)\[([^\]]{0,2000})\]\(([^)]{0,2000})\)")
RE_LIEN_IMAGE = re.compile(r"!?\[[^\[\]]*\]\([^()\s]*\)")
RE_CROCHET_MARQUEUR = re.compile(r"\[@[^\[\]]*\]")
RE_SEP_LACHE = re.compile(r"^[ \t:|-]*-[ \t:|-]*$")
RE_ACCENTS = re.compile(r"`+")
LIMITE_LIEN = 2000


def spans_code(s):
    """Code en ligne : suites d'accents graves de même longueur sur une même ligne.

    Renvoie (intervalles, non_apparie). Un seul passage par ligne : temps linéaire.
    """
    spans, non = [], False
    base = 0
    for ligne in s.split("\n"):
        suites = [(m.start() + base, m.end() + base) for m in RE_ACCENTS.finditer(ligne)]
        suivant, derniere = [None] * len(suites), {}
        for k in range(len(suites) - 1, -1, -1):
            longueur = suites[k][1] - suites[k][0]
            suivant[k] = derniere.get(longueur)
            derniere[longueur] = k
        k = 0
        while k < len(suites):
            j = suivant[k]
            if j is None:
                non = True
                k += 1
            else:
                spans.append((suites[k][0], suites[j][1]))
                k = j + 1
        base += len(ligne) + 1
    return spans, non


def masquer(s, remplacement="\x00"):
    """Remplace chaque code en ligne par des caractères neutres de même longueur."""
    spans, non = spans_code(s)
    if not spans:
        return s, non
    morceaux, pos = [], 0
    for a, b in spans:
        morceaux.append(s[pos:a])
        morceaux.append(remplacement * (b - a))
        pos = b
    morceaux.append(s[pos:])
    return "".join(morceaux), non


def sans_code(ligne):
    return masquer(ligne)[0]


def faute_en_ligne(ligne, en_tableau=False):
    """Première raison pour laquelle une ligne de texte sort des cinq formes en ligne, ou None."""
    s, non = masquer(ligne)
    if non:
        return "accent grave non apparié : un code en ligne s'ouvre et se ferme sur la même ligne avec le même nombre d'accents graves"
    m = re.search(r"\$(?=\S)", s)
    if m:
        return "formule en ligne : « $ » suivi de « %s »" % s[m.end()]
    m = re.search(r"<(?=[A-Za-z/!])", s)
    if m:
        return "HTML, commentaire ou lien automatique : « < » suivi de « %s »" % s[m.end()]
    if "[^" in s or re.search(r"\^\[", s):
        return "appel de note (« [^ » ou « ^[ »)"
    if "![" in s:
        return "image ailleurs que seule sur sa ligne (« ![ »)"
    if re.search(r"\]\[", s):
        return "lien par référence (« ][ »)"
    m = RE_ENTITE.search(s)
    if m:
        return "entité « %s » : écrire le caractère lui-même" % m.group(0)
    texte = s.replace("\\|", "") if en_tableau else s
    if "|" in texte:
        return "barre verticale hors d'une ligne de tableau ou d'un code en ligne"
    if "\\" in texte:
        return "barre oblique inverse hors du code"
    for m in RE_FAUX_MARQUEUR.finditer(texte):
        if re.fullmatch(r"(?: \[[^\[\]]*\])?\s*", texte[m.end():]):
            continue  # en fin de bloc : jugé par les règles du marqueur (marqueur-absent)
        if texte[max(0, m.start() - 1) : m.start()] != " " or not re.fullmatch(r"— \*[^*]+\*", m.group(0)):
            return "marqueur mal écrit au milieu du texte (« %s ») : « — *état* » avec une espace de chaque côté" % m.group(0)
    # Le marqueur écrit avec des soulignés est jugé par la règle du marqueur (marqueur-absent).
    s_sm = re.sub(r" — _[^_\n]+_(?: \[[^\[\]]*\])?\s*$", "", s)
    if RE_SOULIGNE.search(s_sm):
        return "italique ou gras écrit avec des soulignés : utiliser des astérisques"
    if re.search(r"\]\{|\)\{|\{[#.:=]", s):
        return "attributs entre accolades"
    if "~~" in s or re.search(r"~[^\s~]+~", s) or re.search(r"\^[^\s^]+\^", s):
        return "barré, exposant ou indice (« ~ » ou « ^ »)"
    return None


def fautes_liens(texte, lns):
    """Contrôle des liens sur un texte de plusieurs lignes joint. Renvoie (ligne, explication) ou None.

    Les liens peuvent s'écrire sur deux lignes. Le texte d'un lien ne contient pas de crochet.
    """
    s = masquer(texte)[0]
    trous = []
    liens = []
    for m in re.finditer(r"\]\(", s):
        i = m.start()
        profondeur, k, debut = 0, i - 1, None
        limite = max(-1, i - LIMITE_LIEN - 1)
        while k > limite:
            c = s[k]
            if c == "]":
                profondeur += 1
            elif c == "[":
                if profondeur == 0:
                    debut = k
                    break
                profondeur -= 1
            k -= 1
        if debut is None:
            return lns[i], "« ]( » sans crochet ouvrant : lien mal formé"
        if "[" in s[debut + 1 : i] or "]" in s[debut + 1 : i]:
            return lns[debut], "crochets imbriqués dans le texte d'un lien"
        fin = s.find(")", i + 2, i + 2 + LIMITE_LIEN)
        if fin == -1:
            return lns[i], "cible de lien non fermée"
        cible = s[i + 2 : fin]
        trous.append((i + 1, fin + 1))
        liens.append((debut, fin + 1))
        if cible.strip() == "":
            return lns[i], "lien sans chemin (cible vide)"
        if cible[0] in " \t\n":
            return lns[i], "espace en tête de la cible d'un lien"
        if cible[0] == "?":
            return lns[i], "cible de lien commençant par « ? »"
        if re.search(r"\s", cible):
            return lns[i], "lien avec titre ou espace dans la cible (seul le lien sans titre est permis)"
        if cible[0] == "#":
            return lns[i], "lien réduit à une ancre"
    if trous:
        morceaux, pos = [], 0
        for a, b in trous:
            morceaux.append(s[pos:a])
            morceaux.append(" " * (b - a))
            pos = b
        morceaux.append(s[pos:])
        s = "".join(morceaux)
    m = re.search(r"https?:", s, re.I)
    if m:
        return lns[m.start()], "adresse http hors d'un lien"
    # Un crochet n'est permis que pour un lien, une image ou le crochet d'un marqueur.
    t = list(masquer(texte)[0])
    for a, b in liens:
        t[a:b] = " " * (b - a)
    t = RE_CROCHET_MARQUEUR.sub(lambda m: " " * len(m.group(0)), "".join(t))
    m = re.search(r"[\[\]]", t)
    if m:
        return lns[m.start()], "crochet hors d'un lien, d'une image ou d'un marqueur"
    # « www. » nu : gfm en fait un lien automatique (l'adresse de courriel nue reste permise).
    sans_liens = "".join(t)
    m = re.search(r"(?<![\w.@/-])www\.[A-Za-z0-9]", sans_liens, re.I)
    if m:
        return lns[m.start()], "adresse commençant par « www. » hors d'un lien : gfm en fait un lien automatique"
    return None


def fautes_emphase(texte, lns):
    """Italique ou gras non fermé : nombre impair d'astérisques simples ou doubles, hors code en ligne."""
    s = masquer(texte)[0]
    simples = doubles = 0
    dernier = None
    for m in re.finditer(r"\*+", s):
        n = len(m.group(0))
        dernier = m.start()
        if n == 1:
            simples += 1
        elif n == 2:
            doubles += 1
        elif n == 3:
            simples += 1
            doubles += 1
        else:
            return lns[m.start()], "série de quatre astérisques ou plus"
    if simples % 2 or doubles % 2:
        return lns[dernier], "italique ou gras non fermé (nombre impair d'astérisques « * » ou « ** » hors du code)"
    return None


class Bloc:
    def __init__(self, genre, lignes):
        self.genre = genre  # titre p liste tableau citation code image forme
        self.lignes = lignes  # [(numéro, texte)]
        self.formes = []  # [(ligne, explication)] : fautes forme-non-prevue
        self.items = []
        self.extra = {}

    @property
    def debut(self):
        return self.lignes[0][0]

    @property
    def fin(self):
        return self.lignes[-1][0]

    def forme(self, ligne, expl):
        self.formes.append((ligne, expl))


def debut_autre_forme(texte):
    """Raison pour laquelle une ligne ne peut pas continuer un paragraphe, ou None."""
    if texte[:1] in (" ", "\t"):
        return "ligne qui commence par une espace"
    m = RE_MARQUE_BLANC.match(texte)
    if m:
        return "« %s » suivi d'un blanc qui n'est pas l'espace ordinaire (U+%04X)" % (m.group(1), ord(texte[m.end(1)]))
    if re.match(r"^[0-9]{10,}[.)]", texte):
        return "numéro de plus de 9 chiffres suivi d'un point ou d'une parenthèse (les lecteurs de Pandoc ne s'accordent pas)"
    if re.match(r"^(?:[Tt]able)?:", texte):
        return "ligne qui commence par « : » ou « Table: » (légende de tableau)"
    if texte[:1] == "#":
        return "ligne qui commence par « # »"
    if texte[:1] == ">":
        return "ligne qui commence par « > »"
    if texte[:1] == "|":
        return "ligne qui commence par une barre verticale"
    if texte.startswith("```"):
        return "ligne d'accents graves au milieu d'un paragraphe"
    if "|" in texte and RE_SEP_LACHE.match(texte):
        return "ligne de séparation de tableau sans barre verticale en tête : un tableau commence et finit ses lignes par une barre verticale"
    if texte.strip() and RE_LIGNE_SIGNES.match(texte):
        return "ligne faite seulement de « - », « + », « | », « : » ou « = »"
    if texte.startswith("~~~"):
        return "bloc ouvert par « ~~~ »"
    if re.match(r"^(?:- |[0-9]+\. )", texte) or RE_ITEM_AUTRE.match(texte):
        return "élément de liste collé au paragraphe"
    if RE_REGLE.match(texte) and texte.strip():
        return "ligne faite seulement de « = », « * », « _ » ou « - »"
    if RE_DEFINITION.match(texte):
        return "liste de définitions"
    if RE_REFDEF.match(texte):
        return "définition de lien par référence"
    if texte.startswith("[^"):
        return "note de bas de page"
    return None


def raison_contenu(texte):
    """Le contenu d'une ligne de citation ou d'un élément de liste se juge comme une ligne de paragraphe.

    Il ne peut commencer par aucun début de forme : titre, citation, puce, numéro, tableau, accents
    graves, retrait, ligne de signes, définition de lien, ni par un numéro de liste que Pandoc lirait.
    """
    r = debut_autre_forme(texte)
    if r:
        return r
    m = RE_FANCY.match(texte)
    if m:
        return "contenu qui commence par « %s » : Pandoc y lit une liste" % m.group(0).strip()
    if texte.startswith(("+", "*")) and RE_ITEM_AUTRE.match(texte):
        return "puce « %s »" % texte[0]
    return None


def decouper(lignes, resume):
    """Découpe un fichier en blocs selon la liste fermée (section A)."""
    n = len(lignes)
    blocs = []
    i = 0

    def run_forme(debut, expl):
        """Une forme interdite : tout ce qui suit sans ligne vide fait un seul bloc."""
        j = debut
        while j < n and lignes[j].strip(" ") != "":
            j += 1
        b = Bloc("forme", [(k + 1, lignes[k]) for k in range(debut, j)])
        b.forme(debut + 1, expl)
        blocs.append(b)
        return j

    def apres_forme_seule(j):
        """Une forme d'une ligne est suivie sans ligne vide : la ligne collée est une faute."""
        if j < n and lignes[j].strip(" ") != "":
            return run_forme(j, "deux formes sans ligne vide entre elles")
        return j

    while i < n:
        t = lignes[i]
        if t.strip(" ") == "":
            i += 1
            continue
        prec = blocs[-1] if blocs else None
        vide_avant = i == 0 or lignes[i - 1].strip(" ") == ""
        if prec is not None and not vide_avant:
            i = run_forme(i, "deux formes sans ligne vide entre elles")
            continue
        raison = None
        if t[:1] in (" ", "\t"):
            raison = "ligne qui commence par une espace"
        elif t[:1] == "#":
            m = RE_TITRE.match(t)
            if m:
                blocs.append(Bloc("titre", [(i + 1, t)]))
                blocs[-1].extra["niveau"] = len(m.group(1))
                i = apres_forme_seule(i + 1)
                continue
            mb = RE_MARQUE_BLANC.match(t)
            raison = (
                "« %s » suivi d'un blanc qui n'est pas l'espace ordinaire (U+%04X) : ce n'est pas un titre" % (mb.group(1), ord(t[mb.end(1)]))
                if mb else "ligne qui commence par « # » sans être un titre"
            )
        elif t.startswith("```"):
            if not RE_FENCE_OUVRE.match(t):
                raison = "ouverture de bloc de code mal formée : trois accents graves, puis éventuellement un mot collé, rien d'autre"
            else:
                j = i + 1
                while j < n and not lignes[j].lstrip(" \t").startswith("```"):
                    j += 1
                if j >= n:
                    b = Bloc("code_ouvert", [(k + 1, lignes[k]) for k in range(i, n)])
                    b.forme(i + 1, "bloc de code non refermé")
                    blocs.append(b)
                    return blocs
                b = Bloc("code", [(k + 1, lignes[k]) for k in range(i, j + 1)])
                if lignes[j] != "```":
                    b.forme(
                        j + 1,
                        "clôture de bloc de code mal formée (retrait, plus de trois accents graves ou texte après) : seule la ligne « ``` » exacte ferme un bloc",
                    )
                blocs.append(b)
                i = apres_forme_seule(j + 1)
                continue
        elif t.startswith("~~~"):
            raison = "bloc ouvert par « ~~~ »"
        elif t.startswith(">"):
            j = i
            b = Bloc("citation", [])
            while j < n and lignes[j].strip(" ") != "":
                b.lignes.append((j + 1, lignes[j]))
                if not lignes[j].startswith(">"):
                    b.forme(j + 1, "ligne collée à une citation en retrait")
                elif lignes[j] != ">" and not lignes[j].startswith("> "):
                    b.forme(j + 1, "« > » suivi d'autre chose qu'une espace")
                elif lignes[j] != ">" and raison_contenu(lignes[j][2:]):
                    b.forme(j + 1, "dans une citation en retrait : " + raison_contenu(lignes[j][2:]))
                j += 1
            blocs.append(b)
            i = j
            continue
        elif t.startswith("|"):
            j = i
            b = Bloc("tableau", [])
            while j < n and lignes[j].startswith("|"):
                b.lignes.append((j + 1, lignes[j]))
                j += 1
            blocs.append(b)
            i = apres_forme_seule(j)
            continue
        elif t.startswith("!["):
            m = RE_IMAGE.match(t)
            if m:
                b = Bloc("image", [(i + 1, t)])
                b.extra["legende"] = m.group(1)
                b.extra["chemin"] = m.group(2)
                blocs.append(b)
                i = apres_forme_seule(i + 1)
                continue
            raison = "image mal formée ou suivie de texte"
        elif RE_ITEM.match(t) or RE_ITEM_AUTRE.match(t):
            if prec is not None and prec.genre == "liste":
                raison = "liste dont deux éléments sont séparés par une ligne vide"
            elif RE_ITEM.match(t):
                b = Bloc("liste", [])
                premier = RE_ITEM.match(t)
                genre = "-" if premier.group(1) else "n"
                j = i
                while j < n and lignes[j].strip(" ") != "":
                    b.lignes.append((j + 1, lignes[j]))
                    m = RE_ITEM.match(lignes[j])
                    if not m:
                        b.forme(j + 1, "élément de liste sur plusieurs lignes, imbriqué ou mal formé")
                    else:
                        if ("-" if m.group(1) else "n") != genre:
                            b.forme(j + 1, "liste qui mêle tirets et numéros")
                        contenu = m.group(3)
                        if m.group(2) and len(m.group(2)) > 9:
                            b.forme(j + 1, "numéro d'élément de plus de 9 chiffres (les lecteurs de Pandoc ne s'accordent pas)")
                        if contenu.strip() == "" or contenu[0] in " \t":
                            b.forme(j + 1, "élément de liste vide ou séparé de sa puce par plus d'une espace")
                        elif raison_contenu(contenu):
                            b.forme(j + 1, "dans un élément de liste : " + raison_contenu(contenu))
                        b.items.append((j + 1, contenu))
                    j += 1
                blocs.append(b)
                i = j
                continue
            else:
                raison = "puce ou numérotation hors de la liste fermée"
        elif RE_REGLE.match(t):
            raison = "ligne faite seulement de « = », « * », « _ » ou « - »"
        elif "|" in t and RE_SEP_LACHE.match(t):
            raison = "ligne de séparation de tableau sans barre verticale en tête"
        elif RE_LIGNE_SIGNES.match(t):
            raison = "ligne faite seulement de « - », « + », « | », « : » ou « = »"
        elif RE_REFDEF.match(t):
            raison = "définition de lien par référence"
        elif t.startswith("[^"):
            raison = "note de bas de page"
        elif RE_DEFINITION.match(t):
            raison = "liste de définitions"
        elif RE_FANCY.match(t):
            raison = (
                "début de paragraphe « %s » : Pandoc y lit une liste numérotée ; écrire autrement" % RE_FANCY.match(t).group(0).strip()
            )
        if raison:
            i = run_forme(i, raison)
            continue
        # Un paragraphe.
        j = i
        b = Bloc("p", [])
        while j < n and lignes[j].strip(" ") != "":
            b.lignes.append((j + 1, lignes[j]))
            r = debut_autre_forme(lignes[j]) if j > i else raison_contenu(lignes[j])
            if r:
                b.forme(j + 1, r)
            if (
                j + 1 < n
                and "|" in sans_code(lignes[j])
                and "|" in lignes[j + 1]
                and RE_SEP_LACHE.match(lignes[j + 1])
            ):
                b.forme(j + 2, "tableau sans barres extérieures : chaque ligne d'un tableau commence et finit par une barre verticale")
            j += 1
        blocs.append(b)
        i = j
    return blocs


# --------------------------------------------------------------------------- marqueurs


def separer_sources(src):
    """Coupe sur « ; » hors des guillemets « »."""
    parts, cur, prof = [], "", 0
    for c in src:
        if c == "«":
            prof += 1
        elif c == "»" and prof:
            prof -= 1
        if c == ";" and prof == 0:
            parts.append(cur)
            cur = ""
        else:
            cur += c
    parts.append(cur)
    return parts


INTERDITS_LOCALISATEUR = ";@[]*`\\~^{}$<>"


def caractere_interdit(texte):
    """Premier caractère refusé dans un localisateur ou une courte citation, ou None.

    Les interdits de la section I (« ; », « @ », « [ », « ] ») et ce qui crée une forme ou
    cache un terme : astérisque, accent grave, barre oblique inverse, « ~ », « ^ », accolades,
    « $ », « < », « > », entité. Le souligné dans un mot et l'esperluette isolée sont permis.
    """
    for c in texte:
        if c in INTERDITS_LOCALISATEUR:
            return "« %s »" % c
    m = RE_ENTITE.search(texte)
    if m:
        return "l'entité « %s »" % m.group(0)
    if re.search(r"(?<![^\W_])_|_(?![^\W_])", texte):
        # Pandoc (format markdown) lit alors « [@clé, R/_x.R] » comme une citation dans le texte, plus comme un marqueur.
        return "un souligné qui n'est pas au milieu d'un mot (Pandoc ne lit plus le crochet comme une citation)"
    return None


def examiner_livre(loc):
    """(raison, texte à chercher) : raison est None quand le renvoi au livre est complet."""
    if loc is None:
        return "il manque le chapitre et la courte citation : « [@livre, ch. N, « … »] »", ""
    loc = loc.strip()
    m = re.match(r"ch\. ([0-9]+)(?![\w.])", loc)
    mb = re.match(r"ch\.([\u00a0\u202f])", loc)
    if mb:
        return "« ch. » est suivi d'un blanc U+%04X : écrire une espace ordinaire entre « ch. » et le numéro" % ord(mb.group(1)), ""
    if not m:
        return "il manque le chapitre : « ch. » suivi d'une espace puis d'un nombre", ""
    reste = loc[m.end():]
    debut = reste.find("«")
    if debut < 0 or not reste.rstrip().endswith("»"):
        return "il manque la courte citation entre « et » à la fin du renvoi", reste
    citation = reste[debut + 1 : len(reste.rstrip()) - 1].strip()
    milieu = reste[:debut]
    if citation == "":
        return "la courte citation entre « » est vide", milieu
    if not milieu.rstrip().endswith(","):
        return "il manque la virgule entre le chapitre et la courte citation", milieu
    interdit = caractere_interdit(milieu)
    if interdit:
        return "%s est refusé entre le chapitre et la courte citation" % interdit, milieu
    interdit = caractere_interdit(citation)
    if interdit:
        return "%s est refusé dans la courte citation" % interdit, milieu
    return None, milieu


def juger_sources(src, fichier, ligne, cles, fautes):
    """Juge le contenu d'un crochet de marqueur. Renvoie (ok, locateurs à chercher, raison)."""
    locs = []
    raison = None
    items = []
    for part in separer_sources(src):
        part = part.strip()
        m = re.fullmatch(r"@([^\s,;@\[\]]+)(?:,\s*(.*))?", part, re.S)
        if not m:
            raison = raison or "la source « %s » n'est pas de la forme « @clé » ou « @clé, localisateur »" % (part or "(vide)")
            continue
        cle, loc = m.group(1), m.group(2)
        if cle == "livre":
            r, milieu = examiner_livre(loc)
            if r:
                fautes.ajouter(fichier, ligne, "renvoi-au-livre-incomplet", "renvoi au livre incomplet : " + r)
            if milieu.strip():
                locs.append(milieu)
        else:
            if loc is not None and loc.strip() == "":
                raison = raison or "localisateur vide après « @%s, »" % cle
                continue
            interdit = caractere_interdit(loc) if loc is not None else None
            if interdit:
                raison = raison or "%s est refusé dans le localisateur de @%s" % (interdit, cle)
                continue
            if loc:
                locs.append(loc)
        items.append(cle)
    if raison:
        return False, [], raison
    for cle in items:
        if cle not in cles:
            fautes.ajouter(fichier, ligne, "cle-absente", "la clé « %s » n'est pas au registre" % cle)
    return True, locs, None


def juger_marqueur(etat, src, fichier, ligne, cles, fautes, lieu):
    """Juge un marqueur reconnu. lieu : p, item, cellule. Renvoie (transition?, locateurs)."""
    locs = []
    transition = etat == "transition"
    if not transition and etat not in ETATS:
        fautes.ajouter(fichier, ligne, "etat-inconnu", "l'état « %s » n'est pas un des cinq états" % etat)
    if transition:
        if src is not None:
            fautes.ajouter(
                fichier, ligne, "marqueur-absent",
                "« transition » ne porte aucune source",
            )
            return False, locs
        if lieu != "p":
            fautes.ajouter(
                fichier, ligne, "transition-mal-placee",
                "« transition » dans %s" % ("une liste" if lieu == "item" else "un tableau"),
            )
        return lieu == "p", locs
    if src is None:
        fautes.ajouter(fichier, ligne, "source-absente", "l'état « %s » n'a aucune source" % etat)
        return False, locs
    ok, locs, raison = juger_sources(src, fichier, ligne, cles, fautes)
    if not ok:
        fautes.ajouter(fichier, ligne, "marqueur-absent", "marqueur invalide : " + raison)
        return False, []
    return False, locs


# --------------------------------------------------------------------------- texte déplié


def deplier(s, lns):
    """Déplie un texte pour y chercher les termes (section C, renforcée).

    Retourne (texte, lignes) : une ligne par caractère du texte déplié.
    """
    chs, ls = list(s), list(lns)

    class _M:
        def __init__(self, a, b, t):
            self._a, self._b, self._t = a, b, t

        def start(self):
            return self._a

        def end(self):
            return self._b

        def group(self, n=0):
            return self._t

    def appliquer(regex, fonction):
        nonlocal chs, ls
        txt = "".join(chs)
        nc, nl, pos = [], [], 0
        if regex is None:
            correspondances = [_M(a, b, txt[a:b]) for a, b in spans_code(txt)[0]]
        else:
            correspondances = regex.finditer(txt)
        for m in correspondances:
            nc.extend(chs[pos : m.start()])
            nl.extend(ls[pos : m.start()])
            rep = fonction(m)
            nc.extend(rep)
            nl.extend([ls[m.start()]] * len(rep))
            pos = m.end()
        nc.extend(chs[pos:])
        nl.extend(ls[pos:])
        chs, ls = nc, nl

    appliquer(None, lambda m: "\x01")
    appliquer(RE_LIEN, lambda m: m.group(2))
    appliquer(re.compile(r"[*~^\\]"), lambda m: "")
    appliquer(RE_SOULIGNE, lambda m: re.sub(r"^_+|_+$", "", m.group(0)))
    appliquer(RE_ENTITE, lambda m: html.unescape(m.group(0)))
    appliquer(re.compile(r"[^\S\n]*\n[^\S\n]*|\s+"), lambda m: " ")
    appliquer(re.compile("[\u00ad\u200b-\u200f\u2060\ufeff]"), lambda m: "")
    return "".join(chs), ls


def brut(s, lns):
    """Texte d'un bloc de code : cherché tel quel, espaces comptées pour une."""
    chs = []
    ls = []
    prev_esp = False
    for c, l in zip(s, lns):
        if c.isspace():
            if prev_esp:
                continue
            c = " "
            prev_esp = True
        else:
            prev_esp = False
        if unicodedata.category(c) == "Cf":
            continue
        chs.append(c)
        ls.append(l)
    return "".join(chs), ls


def joindre(lignes):
    """[(numéro, texte)] -> (texte joint par des retours, lignes par caractère)."""
    chs, lns = [], []
    for k, (num, t) in enumerate(lignes):
        if k:
            chs.append("\n")
            lns.append(num)
        chs.extend(t)
        lns.extend([num] * len(t))
    return "".join(chs), lns


TIRETS = "\\-\u2010\u2011"
SEPARATEUR_MOTS = r"[\s%s]+" % TIRETS


def largeur(s):
    """Ramène les caractères de pleine chasse (et autres formes de compatibilité) à leur forme simple.

    La longueur ne change jamais : un caractère qui se développerait en plusieurs reste tel quel.
    """
    if s.isascii():
        return s
    sortie = []
    for c in s:
        n = unicodedata.normalize("NFKC", c)
        sortie.append(n if len(n) == 1 else c)
    return "".join(sortie)


def motif_mot(mot):
    """Un mot d'une expression, avec ses largeurs : « G1 » lit aussi « G 1 », « TRM » lit « T.R.M. », pluriel en s."""
    sigle = len(mot) >= 2 and mot.isascii() and mot.isalpha() and mot.isupper()
    sortie = []
    for i, c in enumerate(mot):
        if i:
            avant = mot[i - 1]
            if avant.isalpha() and c.isdigit():
                sortie.append(r"[ %s]?" % TIRETS)
            elif sigle:
                sortie.append(r"\.?")
        sortie.append(re.escape(c))
    if sigle:
        sortie.append(r"\.?")
    sortie.append("s?")
    return "".join(sortie)


def corps_expression(expr):
    mots = [m for m in re.split(SEPARATEUR_MOTS, largeur(norm_espaces(expr))) if m]
    return SEPARATEUR_MOTS.join(motif_mot(m) for m in mots)


def motif_expression(expr, casse, mot_entier):
    """La comparaison est large pour toute expression : casse, trait d'union, pluriel, pleine chasse."""
    corps = corps_expression(expr)
    if mot_entier:
        corps = r"(?<!\w)" + corps + r"(?!\w)"
    return re.compile(corps, re.IGNORECASE)


def motif_exception(expr):
    return re.compile(corps_expression(expr), re.IGNORECASE)


def meme_largeur(a, b):
    """Deux expressions qui ne diffèrent que par la largeur (casse, tiret, pluriel, pleine chasse)."""
    return bool(
        motif_exception(a).fullmatch(largeur(norm_espaces(b)))
        or motif_exception(b).fullmatch(largeur(norm_espaces(a)))
    )


class Recherche:
    def __init__(self, termes):
        self.termes = []
        for e in termes:
            refus = [(x, motif_expression(x, e["casse"], e["mot_entier"])) for x in e["refusees"]]
            # Un terme d'un seul mot, écrit dans une casse sensible : seule sa graphie exacte est permise (« Ğ1 »).
            exact = None
            terme = norm_espaces(e["terme"])
            if e["casse"] and " " not in terme and "," not in terme:
                exact = largeur(terme)
                refus.append((terme, motif_expression(terme, e["casse"], e["mot_entier"])))
            perm = [motif_expression(p, e["casse"], e["mot_entier"]) for p in e.get("permises", [])]
            self.termes.append((e, refus, perm, exact))

    def chercher(self, u, lns):
        """[(ligne, forme lue, étiquette, genre)] pour un texte déplié."""
        trouves = []
        uf = largeur(u)
        for e, refus, perm, exact in self.termes:
            masque = uf
            for p in perm:
                masque = p.sub(lambda m: "\x02" * len(m.group(0)), masque)
            vus = set()
            for etiquette, motif in refus:
                for m in motif.finditer(masque):
                    if (m.start(), m.end()) in vus:
                        continue
                    vus.add((m.start(), m.end()))
                    lu = norm_espaces(m.group(0))
                    if exact is not None and lu == exact:
                        continue
                    trouves.append((lns[m.start()], lu, etiquette, "terme"))
        trouves.extend(self.vivreenforet(u, lns))
        return trouves

    def expression_refusee(self, expr):
        """Vrai si l'expression est refusée par la liste (largeur comprise) ou est une graphie refusée de VIVREENFORET."""
        lu = largeur(norm_espaces(expr))
        for e, refus, perm, exact in self.termes:
            for etiquette, motif in refus:
                if etiquette == e["terme"] and exact is not None:
                    # la graphie exacte du terme n'est pas refusée ; ses variantes le sont
                    if motif.fullmatch(lu) and lu != exact:
                        return True
                elif motif.fullmatch(lu):
                    return True
        return bool(self.vivreenforet(expr, [0] * len(expr)))

    @staticmethod
    def reduire(mot):
        d = unicodedata.normalize("NFD", largeur(mot))
        d = "".join(c for c in d if unicodedata.category(c) != "Mn")
        return d.lower()

    def vivreenforet(self, u, lns):
        mots = [(m.start(), m.end(), m.group(0)) for m in re.finditer(r"[^\W_]+", u)]
        sortie = []
        cible = "vivreenforet"
        for i in range(len(mots)):
            acc = ""
            for j in range(i, len(mots)):
                if j > i and not re.fullmatch(r"[ \-_]+", u[mots[j - 1][1] : mots[j][0]]):
                    break
                acc += self.reduire(mots[j][2])
                if not cible.startswith(acc):
                    break
                if acc == cible:
                    lit = u[mots[i][0] : mots[j][1]]
                    if lit == "VIVREENFORET" or re.fullmatch(r"[Vv]ivre en forêt", lit):
                        break
                    sortie.append((lns[mots[i][0]], lit, lit, "vivre"))
                    break
        return sortie


# --------------------------------------------------------------------------- liens


def existe_exactement(chemin):
    """Le fichier existe, avec la casse exacte de chaque élément du chemin."""
    chemin = os.path.abspath(chemin)
    if not os.path.isfile(chemin):
        return False
    tete, queue = os.path.split(chemin)
    while queue:
        try:
            if queue not in os.listdir(tete):
                return False
        except OSError:
            return False
        nouveau, queue = os.path.split(tete)
        if nouveau == tete:
            break
        tete = nouveau
        if not queue:
            break
    return True


def verifier_liens(s, lns, dossier_fichier, borne, fichier, fautes):
    for m in RE_LIEN.finditer(sans_code_texte(s)):
        cible = (m.group(3).split() or [""])[0]
        verifier_cible(cible, lns[m.start()], dossier_fichier, borne, fichier, fautes)


def sans_code_texte(s):
    return masquer(s)[0]


def verifier_cible(cible, ligne, dossier_fichier, borne, fichier, fautes, image=False):
    """Un lien sort du dépôt seulement par https, http ou mailto ; tout autre « x: » est un chemin."""
    if re.match(r"^(?:https?://\S|mailto:[^@\s]+@\S)", cible, re.I):
        if image:
            fautes.ajouter(fichier, ligne, "lien-casse", "image externe « %s » : une image est un fichier du dépôt" % cible)
        return
    chemin = cible.split("#", 1)[0].split("?", 1)[0]
    if chemin == "":
        if image:
            fautes.ajouter(fichier, ligne, "lien-casse", "image sans fichier (chemin vide ou réduit à une ancre)")
        return
    chemin = unquote(chemin)
    complet = os.path.normpath(os.path.join(dossier_fichier, chemin))
    dedans = os.path.commonpath([os.path.abspath(complet), borne]) == borne
    if not dedans or not existe_exactement(complet):
        fautes.ajouter(fichier, ligne, "lien-casse", "le fichier « %s » n'existe pas dans le dépôt" % cible)


# --------------------------------------------------------------------------- jugement d'un fichier


class Segment:
    def __init__(self, texte, lns, genre="texte", june=False, code=False):
        self.texte, self.lns, self.genre, self.june, self.code = texte, lns, genre, june, code


def cellules(ligne):
    s = ligne.strip()
    interieur = s[1:-1] if s.endswith("|") and len(s) >= 2 else s[1:]
    parts, cur, i = [], "", 0
    while i < len(interieur):
        c = interieur[i]
        if c == "\\" and i + 1 < len(interieur) and interieur[i + 1] == "|":
            cur += "\\|"
            i += 2
            continue
        if c == "|":
            parts.append(cur)
            cur = ""
        else:
            cur += c
        i += 1
    parts.append(cur)
    return parts


def juger_fichier(nom, lignes, cles, ctx):
    fautes, recherche = ctx["fautes"], ctx["recherche"]
    resume = nom == RESUME
    dossier_fichier = os.path.dirname(os.path.join(ctx["dossier"], nom))
    blocs = decouper(lignes, resume)
    segments = []
    transitions = []
    premier = lignes[0] if lignes else ""
    if not re.match(r"^# \S", premier):
        fautes.ajouter(nom, 1, "forme-non-prevue", "le fichier ne commence pas par un titre de niveau 1")

    # Une ligne démesurée est refusée : elle ruine le temps de lecture et personne ne la relit.
    for k, t in enumerate(lignes):
        if len(t) > LIGNE_MAX:
            fautes.ajouter(nom, k + 1, "forme-non-prevue", "ligne de plus de %d caractères" % LIGNE_MAX)
            lignes = lignes[:k] + [""] + lignes[k + 1 :]
    # Caractères refusés : partout ; dans un bloc de code, seuls les invisibles et les commandes.
    en_code = set()
    for b0 in blocs:
        if b0.genre in ("code", "code_ouvert"):
            en_code.update(num for num, _ in b0.lignes)
    for k, t in enumerate(lignes):
        raison = fautes_caractere(t, code=(k + 1) in en_code)
        if raison:
            fautes.ajouter(nom, k + 1, "forme-non-prevue", raison)
        if (k + 1) not in en_code and t:
            if t.strip() == "":
                fautes.ajouter(nom, k + 1, "forme-non-prevue", "ligne faite seulement de blancs : une ligne vide est vide")
            elif t.endswith("  "):
                fautes.ajouter(nom, k + 1, "forme-non-prevue", "deux espaces en fin de ligne (saut de ligne forcé)")
            elif t[-1].isspace():
                fautes.ajouter(nom, k + 1, "forme-non-prevue", "blanc (espace, insécable ou tabulation) en fin de ligne")

    for idx, b in enumerate(blocs):
        precedent = blocs[idx - 1] if idx else None
        suivant = blocs[idx + 1] if idx + 1 < len(blocs) else None
        # Résumé : titres et paragraphes seulement.
        if resume and b.genre not in ("titre", "p", "forme", "code_ouvert") and not b.formes:
            b.forme(b.debut, "le résumé n'emploie que le titre et le paragraphe")
        # Fautes de forme en ligne.
        if b.genre in ("p", "titre", "citation", "liste", "tableau", "forme"):
            for num, t in b.lignes:
                if b.genre == "tableau" and not t.startswith("|"):
                    continue
                texte = t[2:] if b.genre == "citation" and t.startswith("> ") else t
                if b.genre == "forme" and b.formes and num < b.formes[0][0]:
                    pass
                if b.genre == "forme" and t.startswith("```"):
                    continue
                if b.genre == "tableau":
                    mb = RE_MARQUE_BLANC.match(t)
                    if mb:
                        b.forme(num, "« | » suivi d'un blanc qui n'est pas l'espace ordinaire (U+%04X) : Pandoc y lit un bloc de lignes" % ord(t[mb.end(1)]))
                        break
                    if RE_SEPARATEUR.match(t.strip()):
                        continue
                    raison = None
                    for cel in cellules(t):
                        raison = faute_en_ligne(cel, en_tableau=True)
                        if raison and raison.startswith("accent grave non apparié"):
                            raison = (
                                "accent grave non apparié dans la cellule : un code en ligne qui contient une barre "
                                "verticale s'écrit avec la barre échappée (« \\| »)"
                            )
                        if raison:
                            break
                else:
                    raison = faute_en_ligne(texte)
                if raison:
                    b.forme(num, raison)
                    break
        elif b.genre == "image":
            raison = faute_en_ligne(b.extra["legende"])
            if raison:
                b.forme(b.debut, raison)
            r = fautes_liens(b.extra["legende"], [b.debut] * len(b.extra["legende"])) or fautes_emphase(
                b.extra["legende"], [b.debut] * len(b.extra["legende"])
            )
            if r:
                b.forme(b.debut, r[1])
        # Liens : jugés sur le texte joint (un lien peut se couper à la ligne dans un paragraphe,
        # une citation ou un bloc de forme non prévue), ligne à ligne ailleurs.
        if b.genre in ("p", "citation", "forme"):
            lg = [(n, t[2:] if b.genre == "citation" and t.startswith("> ") else t) for n, t in b.lignes]
            sj, lj = joindre(lg)
            r = fautes_liens(sj, lj) or fautes_emphase(sj, lj)
            if r:
                b.forme(r[0], r[1])
        elif b.genre in ("titre", "liste", "tableau"):
            for num, t in b.lignes:
                r = fautes_liens(t, [num] * len(t))
                if not r and b.genre == "tableau":
                    for cel in cellules(t) if t.startswith("|") else []:
                        r = fautes_emphase(cel, [num] * len(cel))
                        if r:
                            break
                elif not r:
                    r = fautes_emphase(t, [num] * len(t))
                if r:
                    b.forme(r[0], r[1])
                    break
        if b.genre == "p" and resume and contient_marqueur(" ".join(t.rstrip() for _, t in b.lignes)):
            b.forme(b.fin, "le résumé n'a aucun marqueur")
        if b.genre == "titre" and contient_marqueur(b.lignes[0][1]):
            b.forme(b.debut, "un titre ne porte aucun marqueur")
        if b.genre in ("p", "liste") and not resume:
            textes = [" ".join(t.rstrip() for _, t in b.lignes)] if b.genre == "p" else [t for _, t in b.items]
            for t in textes:
                if re.match(r"^\s*— \*[^*]+\*(?: \[[^\[\]]*\])?$", t):
                    b.forme(b.fin, "paragraphe réduit à son marqueur")
        if b.genre == "citation":
            dernier = " ".join(t[2:].rstrip() for _, t in b.lignes if t.startswith("> "))
            if contient_marqueur(dernier):
                b.forme(b.fin, "une citation en retrait ne porte aucun marqueur")
        if b.genre not in ("code", "code_ouvert", "image"):
            for num, t in b.lignes:
                if t.endswith("  "):
                    b.forme(num, "deux espaces en fin de ligne (saut de ligne forcé)")
                    break
        # Légende d'image : seul un vrai marqueur est une faute ; titre : accolades ou dièses fermants.
        if b.genre == "image" and contient_marqueur(b.extra["legende"]):
            b.forme(b.debut, "un marqueur dans une légende d'image")
        if b.genre == "titre":
            texte_titre = b.lignes[0][1]
            if re.search(r"\{[^{}]*\}\s*$", texte_titre):
                b.forme(b.debut, "accolades en fin de titre (attributs de titre)")
            elif re.search(r" #+\s*$", texte_titre):
                b.forme(b.debut, "dièses fermants en fin de titre")
        if b.genre == "liste" and resume:
            pass

        formes = sorted(b.formes, key=lambda f: f[0])  # à ligne égale, la faute de structure d'abord
        faute_forme = formes[0] if formes else None
        if faute_forme:
            fautes.ajouter(nom, faute_forme[0], "forme-non-prevue", faute_forme[1])

        # Segments de recherche et liens.
        crochets_de_marqueur = None
        locs = []
        if not faute_forme:
            locs = juger_bloc(nom, b, precedent, suivant, resume, cles, ctx, transitions)
        segs = segments_du_bloc(b, locs, faute_forme)
        segments.extend(segs)
        if b.genre not in ("code",):
            for sg in segs:
                if sg.genre == "texte" and not sg.code:
                    pass
        liens_du_bloc(nom, b, dossier_fichier, ctx, fautes)

    if len(transitions) > PLAFOND_TRANSITIONS:
        fautes.ajouter(
            nom, transitions[PLAFOND_TRANSITIONS], "transitions-trop-nombreuses",
            "plus de %d transitions dans ce fichier (plafond provisoire)" % PLAFOND_TRANSITIONS,
        )
    return segments


def juger_bloc(nom, b, precedent, suivant, resume, cles, ctx, transitions):
    """Juge un bloc sans faute de forme. Renvoie les localisateurs hors livre (à chercher)."""
    fautes = ctx["fautes"]
    g = b.genre
    locs_sortie = []
    if g in ("liste", "citation", "code", "image"):
        if precedent is None or precedent.genre != "p":
            fautes.ajouter(nom, b.debut, "annonce-absente", "pas de paragraphe d'annonce avant cette forme")
    if g == "titre":
        texte = b.lignes[0][1]
        if RE_CITATION.search(sans_code(texte)):
            fautes.ajouter(nom, b.debut, "citation-hors-marqueur", "une citation hors d'un marqueur")
    elif g == "p":
        jointure = " ".join(t.rstrip() for _, t in b.lignes)
        if resume:
            for num, t in b.lignes:
                if RE_CITATION.search(sans_code(t)):
                    fautes.ajouter(nom, num, "citation-hors-marqueur", "une citation hors d'un marqueur")
        else:
            m = RE_MARQUEUR.match(jointure)
            if not m:
                fautes.ajouter(nom, b.fin, "marqueur-absent", "le paragraphe ne se termine pas par son marqueur")
            else:
                etat, src = m.group("etat"), m.group("src")
                corps = m.group("corps")
                mm = RE_MARQUEUR_DANS_CORPS.search(corps)
                if mm:
                    l1 = ligne_de(b, mm.start())
                    fautes.ajouter(
                        nom, b.fin, "etats-meles",
                        "deux marqueurs dans le même paragraphe (le premier à la ligne %d, le second à la ligne %d)" % (l1, b.fin),
                    )
                tr, locs = juger_marqueur(etat, src, nom, b.fin, cles, fautes, "p")
                locs_sortie = locs
                annonce = suivant is not None and suivant.genre in ("liste", "citation", "code", "image")
                if etat == "transition" and src is None:
                    if annonce:
                        fautes.ajouter(nom, b.fin, "transition-mal-placee", "« transition » sur un paragraphe qui annonce une autre forme")
                    else:
                        transitions.append(b.fin)
                if not RE_MARQUEUR_DANS_CORPS.search(corps):
                    cite_hors_marqueur(nom, b, jointure, len(corps), fautes)
    elif g == "liste":
        textes = [(n, t) for n, t in b.items]
        marques = [marqueur_final(t) or contient_marqueur(t) for _, t in textes]
        if any(marques) and not all(marques):
            n = next(num for (num, _), mq in zip(textes, marques) if not mq)
            fautes.ajouter(nom, n, "liste-melee", "des éléments portent un marqueur et d'autres non")
        elif all(marques):
            for num, t in textes:
                m = RE_MARQUEUR.match(t.rstrip())
                if not m:
                    fautes.ajouter(nom, num, "marqueur-absent", "l'élément ne se termine pas par son marqueur (un marqueur se trouve au milieu du texte)")
                    continue
                if RE_MARQUEUR_DANS_CORPS.search(m.group("corps")):
                    fautes.ajouter(nom, num, "etats-meles", "deux marqueurs dans le même élément (à la ligne %d)" % num)
                _, locs = juger_marqueur(m.group("etat"), m.group("src"), nom, num, cles, fautes, "item")
                locs_sortie.extend(locs)
                if not RE_MARQUEUR_DANS_CORPS.search(m.group("corps")) and RE_CITATION.search(sans_code(m.group("corps"))):
                    fautes.ajouter(nom, num, "citation-hors-marqueur", "une citation hors d'un marqueur")
        else:
            for num, t in textes:
                if RE_CITATION.search(sans_code(t)):
                    fautes.ajouter(nom, num, "citation-hors-marqueur", "une citation hors d'un marqueur")
    elif g == "image":
        if RE_CITATION.search(sans_code(b.extra["legende"])):
            fautes.ajouter(nom, b.debut, "citation-hors-marqueur", "une citation hors d'un marqueur")
    elif g == "citation":
        for num, t in b.lignes:
            if RE_CITATION.search(sans_code(t)):
                fautes.ajouter(nom, num, "citation-hors-marqueur", "une citation hors d'un marqueur")
    elif g == "tableau":
        locs_sortie = juger_tableau(nom, b, cles, ctx)
    return locs_sortie


def ligne_de(b, pos):
    """Numéro de la ligne du bloc où tombe la position pos du texte joint par des espaces."""
    cumul = 0
    for num, t in b.lignes:
        cumul += len(t.rstrip()) + 1
        if pos < cumul:
            return num
    return b.fin


def cite_hors_marqueur(nom, b, jointure, longueur_corps, fautes):
    """Cherche les « @clé » dans le corps du paragraphe, hors marqueur."""
    pos = 0
    for k, (num, t) in enumerate(b.lignes):
        fin = pos + len(t.rstrip())
        debut_ligne = pos
        coupe = min(fin, longueur_corps) - debut_ligne
        if coupe > 0:
            morceau = t.rstrip()[:coupe]
            if RE_CITATION.search(sans_code(morceau)):
                fautes.ajouter(nom, num, "citation-hors-marqueur", "une citation hors d'un marqueur")
        pos = fin + 1


def juger_tableau(nom, b, cles, ctx):
    fautes = ctx["fautes"]
    lignes = b.lignes
    locs_sortie = []
    if len(lignes) < 2:
        fautes.ajouter(nom, lignes[0][0], "forme-non-prevue", "tableau sans ligne de séparation")
        return locs_sortie
    if not RE_SEPARATEUR.match(lignes[1][1].strip()):
        fautes.ajouter(nom, lignes[1][0], "forme-non-prevue", "la deuxième ligne du tableau n'est pas la ligne de séparation")
        return locs_sortie
    for num, t in lignes:
        if not t.rstrip().endswith("|") or len(t.strip()) < 2:
            fautes.ajouter(nom, num, "forme-non-prevue", "ligne de tableau qui ne finit pas par une barre verticale")
            return locs_sortie
    if len(lignes) < 3:
        fautes.ajouter(nom, lignes[0][0], "forme-non-prevue", "tableau réduit à son en-tête et à sa ligne de séparation : aucune ligne de données")
    entete = cellules(lignes[0][1])
    sep = cellules(lignes[1][1])
    if len(sep) != len(entete):
        fautes.ajouter(nom, lignes[1][0], "tableau-barre-verticale", "la ligne de séparation n'a pas le nombre de cellules de l'en-tête")
    bon_entete = norm_espaces(entete[-1]) == CHAMP_ETAT
    if not bon_entete:
        fautes.ajouter(
            nom, lignes[0][0], "tableau-sans-colonne",
            "la dernière colonne du tableau doit s'appeler « %s »" % CHAMP_ETAT,
        )
    for c in entete[:-1]:
        if contient_marqueur(c):
            fautes.ajouter(nom, lignes[0][0], "forme-non-prevue", "marqueur dans une cellule de l'en-tête")
    for c in entete:
        if RE_CITATION.search(sans_code(c)):
            fautes.ajouter(nom, lignes[0][0], "citation-hors-marqueur", "une citation hors d'un marqueur")
    for num, t in lignes[2:]:
        cs = cellules(t)
        if len(cs) != len(entete):
            fautes.ajouter(nom, num, "tableau-barre-verticale", "la ligne n'a pas le nombre de cellules de l'en-tête (barre verticale dans une cellule ?)")
            continue
        for c in cs[:-1]:
            if contient_marqueur(c):
                fautes.ajouter(nom, num, "forme-non-prevue", "marqueur dans une cellule qui n'est pas la dernière")
            if RE_CITATION.search(sans_code(c)):
                fautes.ajouter(nom, num, "citation-hors-marqueur", "une citation hors d'un marqueur")
        if "\\|" in cs[-1]:
            fautes.ajouter(nom, num, "tableau-barre-verticale", "la cellule « État et sources » contient une barre verticale")
            continue
        if not bon_entete:
            continue
        c = cs[-1].strip()
        if c == "" or c.startswith("—"):
            fautes.ajouter(nom, num, "marqueur-absent", "cellule « État et sources » vide ou commençant par un tiret")
            continue
        m = RE_CELLULE.match(c)
        if not m:
            fautes.ajouter(nom, num, "marqueur-absent", "la cellule « État et sources » n'a pas la forme « *état* [@clé] »")
            continue
        _, locs = juger_marqueur(m.group("etat"), m.group("src"), nom, num, cles, fautes, "cellule")
        locs_sortie.extend(locs)
    return locs_sortie


def segments_du_bloc(b, locs, faute_forme):
    """Les textes à chercher pour les termes, et si leur première Ğ1 compte."""
    segs = []
    g = b.genre

    def corps_sans_marqueur(texte):
        m = RE_MARQUEUR.match(texte)
        return m.group("corps") if m else texte

    def avec_cles_retirees(texte):
        return re.sub(r"(?<![\w])@[^\s,;\]\[]+", " ", texte)

    if g == "titre":
        num, t = b.lignes[0]
        s, ls = joindre([(num, t[t.index(" ") + 1 :])])
        segs.append(Segment(*deplier(s, ls), june=False))
    elif g == "p":
        s, ls = joindre([(n, t.rstrip()) for n, t in b.lignes])
        if faute_forme:
            s2 = avec_cles_retirees(s)
            segs.append(Segment(*deplier(s2, ls[: len(s2)]) if len(s2) == len(s) else deplier(s, ls), june=True))
        else:
            m = RE_MARQUEUR.match(s.replace("\n", " "))
            cut = len(m.group("corps")) if m else len(s)
            segs.append(Segment(*deplier(s[:cut], ls[:cut]), june=True))
            for loc in locs:
                segs.append(Segment(*deplier(loc, [b.fin] * len(loc)), june=False))
    elif g == "liste":
        for num, t in b.items:
            m = RE_MARQUEUR.match(t.rstrip())
            corps = m.group("corps") if m else t
            segs.append(Segment(*deplier(corps, [num] * len(corps)), june=True))
        for loc in locs:
            segs.append(Segment(*deplier(loc, [b.fin] * len(loc)), june=False))
    elif g == "tableau":
        for num, t in b.lignes[2:] if len(b.lignes) > 1 else []:
            pass
        for k, (num, t) in enumerate(b.lignes):
            if k == 1 and RE_SEPARATEUR.match(t.strip()):
                continue
            for j, c in enumerate(cellules(t)):
                c2 = c.strip()
                if j == len(cellules(t)) - 1 and k >= 2:
                    mm = RE_CELLULE.match(c2)
                    if mm:
                        continue
                c2 = avec_cles_retirees(c2) if k >= 2 and j == len(cellules(t)) - 1 else c2
                segs.append(Segment(*deplier(c2, [num] * len(c2)), june=True))
        for loc in locs:
            segs.append(Segment(*deplier(loc, [b.fin] * len(loc)), june=False))
    elif g == "citation":
        s, ls = joindre([(n, t[2:] if t.startswith("> ") else t.lstrip(">")) for n, t in b.lignes])
        segs.append(Segment(*deplier(s, ls), june=False))
    elif g == "image":
        leg = b.extra["legende"]
        segs.append(Segment(*deplier(leg, [b.debut] * len(leg)), june=True))
    elif g in ("code", "code_ouvert"):
        s, ls = joindre(b.lignes)
        segs.append(Segment(*brut(s, ls), june=False, code=True))
    elif g == "forme":
        s, ls = joindre([(n, t.rstrip()) for n, t in b.lignes])
        s2 = avec_cles_retirees(s)
        segs.append(Segment(*deplier(s2, ls[: len(s2)]) if len(s2) == len(s) else deplier(s, ls), june=True))
    return segs


def liens_du_bloc(nom, b, dossier_fichier, ctx, fautes):
    borne = ctx["borne"]
    g = b.genre
    if g == "code":
        return
    if g == "code_ouvert":
        lignes = b.lignes[1:]
    else:
        lignes = b.lignes
    if g == "image":
        verifier_cible(b.extra["chemin"], b.debut, dossier_fichier, borne, nom, fautes, image=True)
        return
    if g == "citation":
        lignes = [(n, t[2:] if t.startswith("> ") else t) for n, t in lignes]
    s, ls = joindre(lignes)
    verifier_liens(s, ls, dossier_fichier, borne, nom, fautes)


# --------------------------------------------------------------------------- orchestration


def verifier(dossier, termes, exceptions, chemin_exceptions, borne):
    fautes = Fautes()
    racine, sous, liens = lister_sections(dossier)
    if not racine:
        raise Impossible("aucun fichier .md dans %s" % dossier)
    entrees = lire_json(os.path.join(dossier, "sources.json"), "sources.json")
    if not isinstance(entrees, list) or not all(isinstance(e, dict) for e in entrees):
        raise Impossible("sources.json illisible : une liste d'objets est attendue")
    textes = {}
    for nom in racine:
        textes[nom] = lire_section(os.path.join(dossier, nom))
    for nom in sous:
        lire_section(os.path.join(dossier, nom))  # une erreur d'encodage rend 2
        fautes.ajouter(nom, None, "forme-non-prevue", "un fichier .md dans un sous-dossier : une section se place directement dans le dossier")
    for nom in liens:
        fautes.ajouter(nom, None, "forme-non-prevue", "un fichier .md atteint par un lien symbolique : une section est un vrai fichier")
    cles = juger_registre(entrees, fautes)
    recherche = Recherche(termes)
    ctx = {"fautes": fautes, "recherche": recherche, "dossier": dossier, "borne": borne}

    occurrences = {}  # fichier -> [[ligne, forme lue, étiquette, genre, couverte]]
    for nom in racine:
        segments = juger_fichier(nom, textes[nom], cles, ctx)
        premier_june_vu = False
        for sg in segments:
            if sg.june and not premier_june_vu:
                m = re.search(r"(?<!\w)Ğ1(?!\w)", sg.texte)
                if m:
                    premier_june_vu = True
                    if not sg.texte.startswith(" (June)", m.end()):
                        fautes.ajouter(
                            nom, sg.lns[m.start()], "terme-interdit",
                            "la première occurrence de « Ğ1 » doit être suivie de « (June) »",
                        )
            for ligne, lu, etiquette, genre in recherche.chercher(sg.texte, sg.lns):
                occurrences.setdefault(nom, []).append([ligne, lu, etiquette, genre, False])
    # Exceptions : une exception s'apparie avec la même largeur que le terme qu'elle couvre,
    # sauf la graphie de VIVREENFORET, appariée à la lettre.
    for e in exceptions:
        fichier, expr, n = e["fichier"], norm_espaces(e["expression"]), e["occurrences"]
        if fichier not in textes:
            fautes.ajouter(chemin_exceptions, None, "exception-inexacte",
                           "l'exception nomme le fichier « %s », absent du dossier vérifié" % fichier)
            continue
        motif = motif_exception(expr)
        if not recherche.expression_refusee(expr):
            fautes.ajouter(chemin_exceptions, None, "exception-inexacte",
                           "« %s » n'est pas une expression refusée de la liste (ni une graphie refusée de VIVREENFORET) : "
                           "une exception ne couvre qu'un terme refusé" % expr)
            continue
        trouve = [
            o for o in occurrences.get(fichier, [])
            if (o[3] == "vivre" and o[1] == expr) or (o[3] != "vivre" and motif.fullmatch(o[1]))
        ]
        if len(trouve) != n:
            fautes.ajouter(chemin_exceptions, None, "exception-inexacte",
                           "« %s » dans %s : %d occurrence(s) déclarée(s), %d trouvée(s)" % (expr, fichier, n, len(trouve)))
        for o in trouve:
            o[4] = True
    for fichier, liste in occurrences.items():
        for ligne, lu, etiquette, genre, couverte in liste:
            if not couverte:
                fautes.ajouter(fichier, ligne, "terme-interdit", "l'expression « %s » est refusée" % lu)
    return fautes


def analyser_appel(argv):
    termes = exceptions = dossier = None
    i = 0
    while i < len(argv):
        a = argv[i]
        if a in ("--termes", "--exceptions"):
            if i + 1 >= len(argv):
                raise Impossible("erreur d'appel : %s attend un fichier" % a)
            if a == "--termes":
                termes = argv[i + 1]
            else:
                exceptions = argv[i + 1]
            i += 2
        elif a.startswith("-") and a != "-":
            raise Impossible("erreur d'appel : option inconnue « %s »" % a)
        else:
            if dossier is not None:
                raise Impossible("erreur d'appel : un seul dossier est attendu")
            dossier = a
            i += 1
    return dossier, termes, exceptions


def executer(argv):
    dossier, termes_opt, exc_opt = analyser_appel(argv)
    if dossier is None:
        dossier = os.path.join(RACINE, "livre")
    if not os.path.exists(dossier):
        raise Impossible("dossier introuvable : %s" % dossier)
    if not os.path.isdir(dossier):
        raise Impossible("erreur d'appel : %s n'est pas un dossier" % dossier)
    termes = charger_termes(termes_opt or os.path.join(OUTILS, "termes.json"))
    chemin_exc = exc_opt or os.path.join(OUTILS, "exceptions.json")
    exceptions = charger_exceptions(chemin_exc, obligatoire=exc_opt is not None)
    absolu = os.path.abspath(dossier)
    borne = RACINE if os.path.commonpath([absolu, RACINE]) == RACINE else absolu
    fautes = verifier(dossier, termes, exceptions, chemin_exc.replace(os.sep, "/"), borne)
    lignes = fautes.lignes()
    if not lignes:
        return 0, [CONFORME]
    n = len(lignes)
    return 1, lignes + ["forme non conforme : %d %s" % (n, "faute" if n == 1 else "fautes")]


def ecrire(lignes):
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:
        pass
    sys.stdout.write("\n".join(lignes) + "\n")
    sys.stdout.flush()


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    try:
        code, lignes = executer(argv)
    except Impossible as e:
        code, lignes = 2, ["vérification impossible : %s" % e]
    except BaseException as e:  # une panne du script ne rend jamais 1
        code, lignes = 2, ["vérification impossible : panne du script (%s)" % type(e).__name__]
    try:
        ecrire(lignes)
    except BaseException:
        return 2
    return code


if __name__ == "__main__":
    sys.exit(main())
