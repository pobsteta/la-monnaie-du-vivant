#!/usr/bin/env python3
"""Vérificateur de forme du document (mission 003, ADR 0002 et son complément n° 1).

    python3 outils/verifier.py [dossier] [--termes fichier] [--exceptions fichier]

Il vérifie la forme, et seulement la forme : marqueurs d'état et de source, formes
autorisées, registre et citations, termes, liens. Il ne juge jamais le fond.

Codes de retour (section G) : 0 aucune faute ; 1 au moins une faute ; 2 vérification
impossible (jamais 1 quand c'est le script qui tombe en panne). Tout s'écrit sur la
sortie standard. Python 3, bibliothèque standard seule.
"""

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


def lire_json(chemin, nom):
    try:
        with open(chemin, "rb") as f:
            brut = f.read()
        return json.loads(brut.decode("utf-8"))
    except FileNotFoundError:
        raise Impossible("%s absent (%s)" % (nom, chemin))
    except UnicodeDecodeError:
        raise Impossible("%s n'est pas en UTF-8 (%s)" % (nom, chemin))
    except (ValueError, RecursionError):
        raise Impossible("%s illisible : JSON invalide (%s)" % (nom, chemin))
    except OSError as e:
        raise Impossible("%s illisible : %s" % (nom, e.strerror or e))


def charger_termes(chemin):
    donnees = lire_json(chemin, "termes.json")
    if not isinstance(donnees, list):
        raise Impossible("termes.json illisible : une liste d'objets est attendue")
    termes = []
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
        termes.append(e)
    return termes


def charger_exceptions(chemin, obligatoire):
    if not obligatoire and not os.path.exists(chemin):
        return []
    donnees = lire_json(chemin, "exceptions.json")
    if not isinstance(donnees, list):
        raise Impossible("exceptions.json illisible : une liste d'objets est attendue")
    vues = set()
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
        cle = (e["fichier"], norm_espaces(e["expression"]))
        if cle in vues:
            raise Impossible("exceptions.json illisible : une entrée est en double")
        vues.add(cle)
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
    # Les espaces insécables, fines et assimilées comptent pour une espace.
    texte = "".join(
        " " if (unicodedata.category(c) == "Zs" and c != " ") else c for c in texte
    )
    return texte.split("\n")


def lister_sections(dossier):
    racine, sous = [], []
    for nom in sorted(os.listdir(dossier)):
        p = os.path.join(dossier, nom)
        if os.path.isfile(p) and nom.lower().endswith(".md"):
            racine.append(nom)
    for rep, noms_rep, noms in os.walk(dossier):
        noms_rep.sort()
        if os.path.abspath(rep) == os.path.abspath(dossier):
            continue
        for nom in sorted(noms):
            if nom.lower().endswith(".md"):
                rel = os.path.relpath(os.path.join(rep, nom), dossier).replace(os.sep, "/")
                sous.append(rel)
    return racine, sous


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

CLE_LIVRE = re.compile(r"^livre$")
CLE_SIMPLE = re.compile(r"^(?:nemeton|texte)-[a-z0-9]+(?:-[a-z0-9]+)*$")
CLE_DATEE = re.compile(r"^(pascal|claude)-(\d{4})-(\d{2})-(\d{2})-[a-z0-9]+(?:-[a-z0-9]+)*$")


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
            if not non_vide(e.get("URL")):
                manque.append("URL")
            if date_parts(e.get("accessed")) is None:
                manque.append("accessed")
        elif i.startswith(("pascal-", "claude-")):
            if date_parts(e.get("issued")) != datec:
                manque.append("issued (égal à la date de la clé)")
        elif i.startswith("nemeton-"):
            if not non_vide(e.get("version")):
                manque.append("version")
            u = e.get("URL")
            if not non_vide(u) or not re.search(r"(?<![0-9a-fA-F])[0-9a-f]{40}(?![0-9a-fA-F])", u):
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
RE_ITEM = re.compile(r"^(?:(-)|(\d+)\.) (\S.*)$")
RE_ITEM_AUTRE = re.compile(r"^(?:[*+] |\d+\) |[-*+]$|\d+[.)]$)")
RE_IMAGE = re.compile(r"^!\[([^\]]*)\]\(([^()\s]*)\)$")
RE_REGLE = re.compile(r"^[=*_\- ]+$")
RE_REFDEF = re.compile(r"^\[[^\]]+\]:")
RE_FANCY = re.compile(
    r"^(?:\(@[^)]*\) |\([A-Za-z0-9]{1,4}\) |[A-Za-z][.)](?: |$)|[ivxlcdm]+[.)](?: |$)|[IVXLCDM]+[.)](?: |$))"
)
RE_DEFINITION = re.compile(r"^(?::{1,} |:::|~ )")
RE_SEPARATEUR = re.compile(r"^\|(?:\s*:?-+:?\s*\|)+\s*$")

RE_MARQUEUR = re.compile(
    r"^(?P<corps>.*?)(?P<mk> — \*(?P<etat>[^*]*)\*(?: \[(?P<src>[^\[\]]*)\])?)$", re.S
)
RE_CELLULE = re.compile(r"^\*(?P<etat>[^*]*)\*(?: \[(?P<src>[^\[\]]*)\])?$")
RE_TYPE_MARQUEUR = re.compile(r" — \*[^*]+\*(?: \[[^\[\]]*\])?$")
RE_MARQUEUR_DANS_CORPS = re.compile(r" — \*[^*]+\*")
RE_CITATION = re.compile(r"(?:^|(?<=[\s\[(;]))@[A-Za-z0-9]")
RE_CODE_EN_LIGNE = re.compile(r"(`+)(?:.{1,2000}?)\1")
RE_SOULIGNE = re.compile(r"(?<![\w])_{1,2}[^\s_](?:[^_]{0,2000}?[^\s_])?_{1,2}(?![\w])")
RE_ENTITE = re.compile(r"&(?:#\d+|#[xX][0-9A-Fa-f]+|[A-Za-z][A-Za-z0-9]*);")
RE_LIEN = re.compile(r"(!?)\[([^\]]{0,2000})\]\(([^)]{0,2000})\)")


def sans_code(ligne):
    return RE_CODE_EN_LIGNE.sub("\x00", ligne)


def faute_en_ligne(ligne, en_tableau=False):
    """Première raison pour laquelle une ligne de texte sort des cinq formes en ligne, ou None."""
    for c in ligne:
        if c == "\t":
            return "tabulation"
        if unicodedata.category(c) in INVISIBLE:
            return "caractère invisible ou de commande (U+%04X)" % ord(c)
    s = sans_code(ligne)
    if re.search(r"\$(?=\S)", s):
        return "formule en ligne (« $ » suivi d'un caractère)"
    if re.search(r"<(?=[A-Za-z/!])", s):
        return "HTML, commentaire ou lien automatique (« < »)"
    if "[^" in s or re.search(r"\^\[", s):
        return "appel de note (« [^ »)"
    if "![" in s:
        return "image ailleurs que seule sur sa ligne (« ![ »)"
    cible = RE_LIEN.sub(lambda m: "[" + m.group(2) + "]", s)
    if re.search(r"https?:", cible, re.I):
        return "adresse http hors d'un lien"
    for m in RE_LIEN.finditer(s):
        t = m.group(3)
        if re.search(r"\s", t.strip()):
            return "lien avec titre (seul le lien sans titre est permis)"
        if t.startswith("#"):
            return "lien réduit à une ancre"
        if t == "":
            return "lien sans chemin"
    if re.search(r"\]\[", s):
        return "lien par référence"
    if RE_ENTITE.search(s):
        return "entité (« &…; »)"
    texte = s.replace("\\|", "") if en_tableau else s
    if "\\" in texte:
        return "barre oblique inverse hors du code"
    # Le marqueur écrit avec des soulignés est jugé par la règle du marqueur (marqueur-absent).
    s_sm = re.sub(r" — _[^_\n]+_(?: \[[^\[\]]*\])?\s*$", "", s)
    if RE_SOULIGNE.search(s_sm):
        return "italique ou gras écrit avec des soulignés"
    if re.search(r"\]\{|\)\{|\{[#.:=]", s):
        return "attributs entre accolades"
    if "~~" in s or re.search(r"~[^\s~]+~", s) or re.search(r"\^[^\s^]+\^", s):
        return "barré, exposant ou indice"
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
    if texte[:1] == "#":
        return "ligne qui commence par « # »"
    if texte[:1] == ">":
        return "ligne qui commence par « > »"
    if texte[:1] == "|":
        return "ligne qui commence par une barre verticale"
    if texte.startswith("```"):
        return "ligne d'accents graves au milieu d'un paragraphe"
    if texte.startswith("~~~"):
        return "bloc ouvert par « ~~~ »"
    if re.match(r"^(?:- |\d+\. )", texte) or RE_ITEM_AUTRE.match(texte):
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
            raison = "ligne qui commence par « # » sans être un titre"
        elif t.startswith("```"):
            if not RE_FENCE_OUVRE.match(t):
                raison = "ouverture de bloc de code mal formée"
            else:
                j = i + 1
                while j < n and lignes[j] != "```":
                    j += 1
                if j >= n:
                    b = Bloc("code_ouvert", [(k + 1, lignes[k]) for k in range(i, n)])
                    b.forme(i + 1, "bloc de code non refermé")
                    blocs.append(b)
                    return blocs
                blocs.append(Bloc("code", [(k + 1, lignes[k]) for k in range(i, j + 1)]))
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
                        b.items.append((j + 1, m.group(3)))
                    j += 1
                blocs.append(b)
                i = j
                continue
            else:
                raison = "puce ou numérotation hors de la liste fermée"
        elif RE_REGLE.match(t):
            raison = "ligne faite seulement de « = », « * », « _ » ou « - »"
        elif RE_REFDEF.match(t):
            raison = "définition de lien par référence"
        elif t.startswith("[^"):
            raison = "note de bas de page"
        elif RE_DEFINITION.match(t):
            raison = "liste de définitions"
        elif RE_FANCY.match(t):
            raison = "liste hors de la liste fermée (lettre, chiffre romain ou exemple)"
        if raison:
            i = run_forme(i, raison)
            continue
        # Un paragraphe.
        j = i
        b = Bloc("p", [])
        while j < n and lignes[j].strip(" ") != "":
            b.lignes.append((j + 1, lignes[j]))
            if j > i:
                r = debut_autre_forme(lignes[j])
                if r:
                    b.forme(j + 1, r)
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


def juger_sources(src, fichier, ligne, cles, fautes):
    """Juge le contenu d'un crochet de marqueur. Renvoie (ok, locateurs hors livre)."""
    locs = []
    ok = True
    items = []
    for part in separer_sources(src):
        part = part.strip()
        m = re.fullmatch(r"@([^\s,;@\[\]]+)(?:,\s*(.*))?", part, re.S)
        if not m:
            ok = False
            continue
        cle, loc = m.group(1), m.group(2)
        if cle == "livre":
            if not renvoi_livre_valide(loc):
                fautes.ajouter(
                    fichier, ligne, "renvoi-au-livre-incomplet",
                    "le renvoi au livre exige « ch. » suivi d'un nombre et une courte citation entre « » sans « ; » ni « @ »",
                )
        else:
            if loc is not None and (loc.strip() == "" or re.search(r"[;@\[\]_*`\\~^{}$<>&]", loc)):
                ok = False
                continue
            if loc:
                locs.append(loc)
        items.append(cle)
    if not ok:
        return False, []
    for cle in items:
        if cle not in cles:
            fautes.ajouter(fichier, ligne, "cle-absente", "la clé « %s » n'est pas au registre" % cle)
    return True, locs


def renvoi_livre_valide(loc):
    if loc is None:
        return False
    m = re.fullmatch(r"ch\. (\d+)(?![\w.])([^«»;@\[\]_*`\\~^{}$<>&]*?),\s*«\s*(.*?)\s*»", loc.strip(), re.S)
    if not m:
        return False
    q = m.group(3)
    return q != "" and not re.search(r"[;@_*`\\~^{}$<>&]", q)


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
    ok, locs = juger_sources(src, fichier, ligne, cles, fautes)
    if not ok:
        fautes.ajouter(
            fichier, ligne, "marqueur-absent",
            "les sources du marqueur ne sont pas de la forme « [@clé ; @clé, localisateur] »",
        )
        return False, []
    return False, locs


# --------------------------------------------------------------------------- texte déplié


def deplier(s, lns):
    """Déplie un texte pour y chercher les termes (section C, renforcée).

    Retourne (texte, lignes) : une ligne par caractère du texte déplié.
    """
    chs, ls = list(s), list(lns)

    def appliquer(regex, fonction):
        nonlocal chs, ls
        txt = "".join(chs)
        nc, nl, pos = [], [], 0
        for m in regex.finditer(txt):
            nc.extend(chs[pos : m.start()])
            nl.extend(ls[pos : m.start()])
            rep = fonction(m)
            nc.extend(rep)
            nl.extend([ls[m.start()]] * len(rep))
            pos = m.end()
        nc.extend(chs[pos:])
        nl.extend(ls[pos:])
        chs, ls = nc, nl

    appliquer(RE_CODE_EN_LIGNE, lambda m: "\x01")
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


def motif_expression(expr, casse, mot_entier):
    mots = [re.escape(m) for m in norm_espaces(expr).split(" ")]
    corps = r"\s+".join(mots)
    if mot_entier:
        corps = r"(?<![^\W_])" + corps + r"(?![^\W_])" if False else r"(?<!\w)" + corps + r"(?!\w)"
    return re.compile(corps, 0 if casse else re.IGNORECASE)


def pluriel(expr):
    return " ".join(m + "s" for m in expr.split(" "))


class Recherche:
    def __init__(self, termes):
        self.termes = []
        for e in termes:
            refus = [(x, motif_expression(x, e["casse"], e["mot_entier"])) for x in e["refusees"]]
            perm = []
            for p in e.get("permises", []):
                for forme in (p, pluriel(norm_espaces(p))):
                    perm.append(motif_expression(forme, e["casse"], e["mot_entier"]))
            self.termes.append((e, refus, perm))

    def chercher(self, u, lns):
        """[(ligne, clé de comparaison, étiquette, genre)] pour un texte déplié."""
        trouves = []
        for e, refus, perm in self.termes:
            masque = u
            for p in perm:
                masque = p.sub(lambda m: "\x02" * len(m.group(0)), masque)
            for etiquette, motif in refus:
                for m in motif.finditer(masque):
                    cle = etiquette if e["casse"] else norm_espaces(etiquette).casefold()
                    trouves.append((lns[m.start()], cle, etiquette, "terme"))
        trouves.extend(self.vivreenforet(u, lns))
        return trouves

    @staticmethod
    def reduire(mot):
        d = unicodedata.normalize("NFD", mot)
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
    return RE_CODE_EN_LIGNE.sub(lambda m: "\x00" * len(m.group(0)), s)


def verifier_cible(cible, ligne, dossier_fichier, borne, fichier, fautes):
    if re.match(r"^[A-Za-z][A-Za-z0-9+.\-]*:", cible):
        return
    chemin = cible.split("#", 1)[0].split("?", 1)[0]
    if chemin == "":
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
    # Caractères invisibles : partout, blocs de code compris.
    for k, t in enumerate(lignes):
        for c in t:
            if unicodedata.category(c) in ("Cf", "Zl", "Zp") or (
                unicodedata.category(c) == "Cc" and c != "\t"
            ):
                fautes.ajouter(nom, k + 1, "forme-non-prevue", "caractère invisible ou de commande (U+%04X)" % ord(c))
                break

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
                raison = faute_en_ligne(texte, en_tableau=b.genre == "tableau")
                if raison:
                    b.forme(num, raison)
                    break
        elif b.genre == "image":
            raison = faute_en_ligne(b.extra["legende"])
            if raison:
                b.forme(b.debut, raison)
        if b.genre == "p" and resume and RE_TYPE_MARQUEUR.search(" ".join(t.rstrip() for _, t in b.lignes)):
            b.forme(b.fin, "le résumé n'a aucun marqueur")
        if b.genre in ("p", "liste") and not resume:
            textes = [" ".join(t.rstrip() for _, t in b.lignes)] if b.genre == "p" else [t for _, t in b.items]
            for t in textes:
                if re.match(r"^\s*— \*[^*]+\*(?: \[[^\[\]]*\])?$", t):
                    b.forme(b.fin, "paragraphe réduit à son marqueur")
        if b.genre == "citation":
            dernier = " ".join(t[2:].rstrip() for _, t in b.lignes if t.startswith("> "))
            if RE_TYPE_MARQUEUR.search(dernier):
                b.forme(b.fin, "une citation en retrait ne porte aucun marqueur")
        if b.genre == "liste" and resume:
            pass

        formes = sorted(b.formes)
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
                if RE_MARQUEUR_DANS_CORPS.search(corps):
                    fautes.ajouter(nom, b.fin, "etats-meles", "deux marqueurs dans le même paragraphe")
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
        marques = [RE_TYPE_MARQUEUR.search(t) is not None for _, t in textes]
        if any(marques) and not all(marques):
            n = next(num for (num, _), mq in zip(textes, marques) if not mq)
            fautes.ajouter(nom, n, "liste-melee", "des éléments portent un marqueur et d'autres non")
        elif all(marques):
            for num, t in textes:
                m = RE_MARQUEUR.match(t.rstrip())
                if not m:
                    fautes.ajouter(nom, num, "marqueur-absent", "l'élément ne se termine pas par son marqueur")
                    continue
                if RE_MARQUEUR_DANS_CORPS.search(m.group("corps")):
                    fautes.ajouter(nom, num, "etats-meles", "deux marqueurs dans le même élément")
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
    for c in entete:
        if RE_CITATION.search(sans_code(c)):
            fautes.ajouter(nom, lignes[0][0], "citation-hors-marqueur", "une citation hors d'un marqueur")
    for num, t in lignes[2:]:
        cs = cellules(t)
        if len(cs) != len(entete):
            fautes.ajouter(nom, num, "tableau-barre-verticale", "la ligne n'a pas le nombre de cellules de l'en-tête (barre verticale dans une cellule ?)")
            continue
        for c in cs[:-1]:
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
        verifier_cible(b.extra["chemin"], b.debut, dossier_fichier, borne, nom, fautes)
        return
    if g == "citation":
        lignes = [(n, t[2:] if t.startswith("> ") else t) for n, t in lignes]
    s, ls = joindre(lignes)
    verifier_liens(s, ls, dossier_fichier, borne, nom, fautes)


# --------------------------------------------------------------------------- orchestration


def verifier(dossier, termes, exceptions, chemin_exceptions, borne):
    fautes = Fautes()
    racine, sous = lister_sections(dossier)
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
    cles = juger_registre(entrees, fautes)
    recherche = Recherche(termes)
    ctx = {"fautes": fautes, "recherche": recherche, "dossier": dossier, "borne": borne}

    occurrences = {}  # (fichier, clé) -> [ligne]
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
            for ligne, cle, etiquette, genre in recherche.chercher(sg.texte, sg.lns):
                occurrences.setdefault((nom, cle), []).append((ligne, etiquette, genre))
    # Exceptions.
    couvertes = set()
    for e in exceptions:
        fichier, expr, n = e["fichier"], norm_espaces(e["expression"]), e["occurrences"]
        trouve = []
        cle_utilisee = None
        if fichier in textes:
            for cle in (expr, expr.casefold()):
                if (fichier, cle) in occurrences:
                    trouve = occurrences[(fichier, cle)]
                    cle_utilisee = cle
                    break
        if fichier not in textes:
            fautes.ajouter(chemin_exceptions, None, "exception-inexacte",
                           "l'exception nomme le fichier « %s », absent du dossier vérifié" % fichier)
        elif len(trouve) != n:
            fautes.ajouter(chemin_exceptions, None, "exception-inexacte",
                           "« %s » dans %s : %d occurrence(s) déclarée(s), %d trouvée(s)" % (expr, fichier, n, len(trouve)))
            if cle_utilisee is not None:
                couvertes.add((fichier, cle_utilisee))
        else:
            couvertes.add((fichier, cle_utilisee))
    for (fichier, cle), liste in occurrences.items():
        if (fichier, cle) in couvertes:
            continue
        for ligne, etiquette, genre in liste:
            fautes.ajouter(fichier, ligne, "terme-interdit", "l'expression « %s » est refusée" % etiquette)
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
