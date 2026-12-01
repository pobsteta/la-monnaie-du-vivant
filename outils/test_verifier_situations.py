"""Essais des situations que les 270 cas ne couvrent pas (mission 003).

Trois situations (ADR 0002, section G) : panne du script (code 2, jamais 1), appel sans
argument, ``outils/exceptions.json`` absent. Puis le catalogue des textes fautifs trouvés
au-delà des 270 cas (chasse de la mission 003, voir la description de la PR) : chacun doit
rendre 1, avec la règle attendue, quel que soit l'endroit où il est écrit.

Lancer, depuis la racine du dépôt :

    python3 -m unittest outils/test_verifier_situations.py
"""

import json
import os
import shutil
import subprocess
import sys
import tempfile
import unicodedata
import unittest
from pathlib import Path

OUTILS = Path(__file__).resolve().parent
RACINE = OUTILS.parent
SCRIPT = OUTILS / "verifier.py"
ESSAIS = OUTILS / "essais"
ENV = dict(os.environ, PYTHONIOENCODING="utf-8", PYTHONUTF8="1", PYTHONDONTWRITEBYTECODE="1")

SOURCES = (ESSAIS / "c-nominal" / "sources.json").read_text(encoding="utf-8")
BON = "# 2. Section d'essai\n\nUn paragraphe d'essai. — *existe* [@nemeton-essai]\n"
RESUME = "# 1. Résumé\n\nUn résumé d'essai.\n"


def lancer(script, args, cwd, **kw):
    return subprocess.run(
        [sys.executable, str(script)] + list(args),
        cwd=str(cwd), env=ENV, capture_output=True, encoding="utf-8", errors="replace", timeout=60, **kw
    )


def derniere(sortie):
    lignes = [l for l in sortie.splitlines() if l.strip()]
    return lignes[-1] if lignes else ""


def regles(sortie):
    out = set()
    for l in sortie.splitlines():
        parts = l.split(": ")
        if len(parts) >= 3 and parts[1].replace("-", "").isalpha():
            out.add(parts[1])
    return out


class Arbre:
    """Un dépôt minimal en dossier temporaire : outils/verifier.py, outils/termes.json, livre/."""

    def __init__(self, exceptions=None, livre=True):
        self.dossier = Path(tempfile.mkdtemp())
        (self.dossier / "outils").mkdir()
        shutil.copy(SCRIPT, self.dossier / "outils" / "verifier.py")
        shutil.copy(OUTILS / "termes.json", self.dossier / "outils" / "termes.json")
        if exceptions is not None:
            (self.dossier / "outils" / "exceptions.json").write_bytes(exceptions)
        # Une liste vide d'essai, hors de livre/ : les appels en processus ne lisent jamais le fichier du dépôt réel.
        (self.dossier / "aucune-exception.json").write_text("[]", encoding="utf-8")
        if livre:
            (self.dossier / "livre").mkdir()
            (self.dossier / "livre" / "01-resume.md").write_text(RESUME, encoding="utf-8")
            (self.dossier / "livre" / "02-a.md").write_text(BON, encoding="utf-8")
            (self.dossier / "livre" / "sources.json").write_text(SOURCES, encoding="utf-8")
            (self.dossier / "livre" / "schema.svg").write_text("<svg/>", encoding="utf-8")

    def ecrire(self, nom, texte):
        (self.dossier / "livre" / nom).write_text(texte, encoding="utf-8")

    def lancer(self, args=(), cwd=None):
        return lancer(self.dossier / "outils" / "verifier.py", args, cwd or self.dossier)

    def en_processus(self):
        """Le même appel que lancer(), sans nouveau processus (le catalogue en fait des centaines)."""
        import contextlib
        import io

        sys.dont_write_bytecode = True
        if str(OUTILS) not in sys.path:
            sys.path.insert(0, str(OUTILS))
        import verifier

        tampon = io.StringIO()
        with contextlib.redirect_stdout(tampon):
            propre = self.dossier / "outils" / "exceptions.json"
            code = verifier.main([str(self.dossier / "livre"), "--termes", str(OUTILS / "termes.json"),
                                  "--exceptions", str(propre if propre.exists() else self.dossier / "aucune-exception.json")])
        return code, tampon.getvalue()

    def __enter__(self):
        return self

    def __exit__(self, *a):
        shutil.rmtree(self.dossier, ignore_errors=True)


class PanneDuScript(unittest.TestCase):
    """Une panne du script rend 2, jamais 1 (section G)."""

    def verifier_panne(self, code, sortie):
        self.assertEqual(code, 2, sortie)
        self.assertTrue(derniere(sortie).startswith("vérification impossible : "), sortie)
        self.assertNotIn("forme vérifiée", sortie)
        self.assertEqual(regles(sortie), set(), sortie)

    def test_exception_interne_rend_2(self):
        sys.path.insert(0, str(OUTILS))
        sys.dont_write_bytecode = True
        import io
        import contextlib
        import verifier

        for exc in (RuntimeError("x"), MemoryError(), KeyboardInterrupt(), RecursionError()):
            with self.subTest(exc=type(exc).__name__):
                def explose(*a, **k):
                    raise exc

                original = verifier.juger_fichier
                verifier.juger_fichier = explose
                try:
                    with Arbre() as arbre, contextlib.redirect_stdout(io.StringIO()) as sortie:
                        code = verifier.main([
                            str(arbre.dossier / "livre"), "--termes", str(OUTILS / "termes.json"),
                            "--exceptions", str(arbre.dossier / "aucune-exception.json"),
                        ])
                finally:
                    verifier.juger_fichier = original
                self.verifier_panne(code, sortie.getvalue())

    def test_json_imbrique_a_l_exces_rend_2(self):
        with Arbre() as arbre:
            (arbre.dossier / "livre" / "sources.json").write_text("[" * 200000 + "]" * 200000, encoding="utf-8")
            r = arbre.lancer()
            self.verifier_panne(r.returncode, r.stdout + r.stderr)

    def test_sortie_standard_fermee_ne_rend_pas_1(self):
        with Arbre() as arbre:
            cmd = '"%s" "%s" >&-' % (sys.executable, arbre.dossier / "outils" / "verifier.py")
            r = subprocess.run(cmd, shell=True, cwd=str(arbre.dossier), env=ENV, capture_output=True)
            self.assertNotEqual(r.returncode, 1)

    def test_aucune_trace_python_sur_un_fichier_pathologique(self):
        with Arbre() as arbre:
            arbre.ecrire("03-b.md", "# 3. B\n\n" + ("*a [b](c" * 50000) + " — *existe* [@nemeton-essai]\n")
            r = arbre.lancer()
            self.assertIn(r.returncode, (0, 1, 2))
            self.assertNotIn("Traceback", r.stdout + r.stderr)


class AppelSansArgument(unittest.TestCase):
    def test_defauts_lus_depuis_l_emplacement_du_script(self):
        with Arbre() as arbre:
            for cwd in (arbre.dossier, arbre.dossier / "outils", Path(tempfile.gettempdir())):
                with self.subTest(cwd=str(cwd)):
                    r = arbre.lancer(cwd=cwd)
                    self.assertEqual(r.returncode, 0, r.stdout)
                    self.assertEqual(derniere(r.stdout), "forme vérifiée, fond non vérifié")

    def test_sans_livre_rend_2(self):
        with Arbre(livre=False) as arbre:
            r = arbre.lancer()
            self.assertEqual(r.returncode, 2)
            self.assertTrue(derniere(r.stdout).startswith("vérification impossible : dossier introuvable"))

    def test_une_faute_du_livre_rend_1(self):
        with Arbre() as arbre:
            arbre.ecrire("03-b.md", "# 3. B\n\nSans marqueur.\n")
            r = arbre.lancer()
            self.assertEqual(r.returncode, 1)
            self.assertEqual(derniere(r.stdout), "forme non conforme : 1 faute")

    def test_termes_absent_rend_2(self):
        with Arbre() as arbre:
            (arbre.dossier / "outils" / "termes.json").unlink()
            self.assertEqual(arbre.lancer().returncode, 2)


class ExceptionsAbsent(unittest.TestCase):
    LIVRE_BLANC = "# 3. B\n\nCe livre blanc est cité. — *existe* [@nemeton-essai]\n"
    BONNE = json.dumps([{"fichier": "03-b.md", "expression": "livre blanc", "occurrences": 1}]).encode()

    def test_absent_vaut_aucune_exception(self):
        with Arbre() as arbre:
            arbre.ecrire("03-b.md", self.LIVRE_BLANC)
            r = arbre.lancer()
            self.assertEqual(r.returncode, 1, r.stdout)
            self.assertEqual(regles(r.stdout), {"terme-interdit"})

    def test_liste_vide_donne_le_meme_verdict(self):
        with Arbre(exceptions=b"[]") as arbre:
            arbre.ecrire("03-b.md", self.LIVRE_BLANC)
            r = arbre.lancer()
            self.assertEqual((r.returncode, regles(r.stdout)), (1, {"terme-interdit"}))

    def test_exception_exacte_laisse_passer(self):
        with Arbre(exceptions=self.BONNE) as arbre:
            arbre.ecrire("03-b.md", self.LIVRE_BLANC)
            self.assertEqual(arbre.lancer().returncode, 0)

    def test_exception_morte_est_une_faute(self):
        with Arbre(exceptions=self.BONNE) as arbre:
            r = arbre.lancer()
            self.assertEqual((r.returncode, regles(r.stdout)), (1, {"exception-inexacte"}))

    def test_exceptions_illisible_rend_2(self):
        with Arbre(exceptions=b"pas du json") as arbre:
            self.assertEqual(arbre.lancer().returncode, 2)

    def test_exceptions_mal_formee_rend_2(self):
        for contenu in (b'[{"fichier": "a.md"}]', b'{"a": 1}', json.dumps([json.loads(self.BONNE)[0]] * 2).encode()):
            with self.subTest(contenu=contenu), Arbre(exceptions=contenu) as arbre:
                self.assertEqual(arbre.lancer().returncode, 2)


class FichiersDeConfiguration(unittest.TestCase):
    def test_termes_json_egal_a_celui_des_essais(self):
        """Deux copies : l'une sert à l'équipe, l'autre aux essais ; elles ne doivent pas diverger."""
        self.assertEqual(
            json.loads((OUTILS / "termes.json").read_text(encoding="utf-8")),
            json.loads((ESSAIS / "termes.json").read_text(encoding="utf-8")),
        )

    def test_exceptions_json_du_depot_est_exact_pour_le_livre(self):
        """Garde : une exception fausse ou morte du dépôt se voit ici, pas dans les autres essais."""
        donnees = json.loads((OUTILS / "exceptions.json").read_text(encoding="utf-8"))
        self.assertIsInstance(donnees, list)
        r = lancer(SCRIPT, [], RACINE)
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        self.assertEqual(derniere(r.stdout), "forme vérifiée, fond non vérifié")

    def test_exception_visant_un_fichier_absent_est_une_faute(self):
        """Comportement de l'ADR : l'exception nomme un fichier absent du dossier vérifié."""
        exc = json.dumps([{"fichier": "00-absent.md", "expression": "livre blanc", "occurrences": 1}]).encode()
        with Arbre(exceptions=exc) as arbre:
            r = arbre.lancer()
            self.assertEqual((r.returncode, regles(r.stdout)), (1, {"exception-inexacte"}))
            self.assertIn("absent du dossier vérifié", r.stdout)

    def test_commande_du_livre(self):
        self.assertEqual((RACINE / ".claude" / "test-command").read_text(encoding="utf-8").strip(), "python3 outils/verifier.py")

    def test_le_registre_reel_est_conforme(self):
        with Arbre() as arbre:
            shutil.copy(RACINE / "livre" / "sources.json", arbre.dossier / "livre" / "sources.json")
            r = arbre.lancer()
            self.assertNotIn("sources.json", r.stdout, r.stdout)


# --------------------------------------------------------------------------- catalogue

# (texte fautif, règle qui doit être dite). Chacun est écrit dans un paragraphe, un
# titre, une cellule, un élément marqué, une citation en retrait et une légende.
FORME = "forme-non-prevue"
TERME = "terme-interdit"
CATALOGUE = [
    ("livre&nbsp;blanc", FORME), ("coll&egrave;ge", FORME), ("coll&#233;ge", FORME),
    ("&amp;", FORME), ("&#x41;", FORME),
    ("monnaie _libre_", FORME), ("__livre__ blanc", FORME),
    ("~~livre~~ blanc", FORME), ("^sup^", FORME), ("~sub~", FORME), ("H~2~O", FORME),
    ("livre\\\nblanc", FORME), ("jeton GF\\G", FORME), ("\\*x\\*", FORME),
    ("[livre]{.x} blanc", FORME), ("{#id}", FORME), ("[x](http://a.b){.c}", FORME),
    ("li​vre blanc", FORME), ("livre­blanc", FORME), ("﻿livre blanc", FORME),
    ("a‪b", FORME), ("a‏b", FORME), ("a b", FORME), ("x\x01y", FORME),
    ("a\tb", FORME),
    ("$x$", FORME), ("$5", FORME), ("<b>x</b>", FORME), ("<!-- c -->", FORME),
    ("<http://x.org>", FORME), ("http://x.org", FORME), ("HTTP://x.org", FORME),
    ("[^1]", FORME), ("![i](a.png)", FORME), ("[a][b]", FORME),
    ('[a](02-a.md "t")', FORME), ("[a](#x)", FORME),
    ("livre blanc", TERME), ("LIVRE BLANC", TERME), ("monnaie libre", TERME),
    ("**livre** blanc", TERME), ("*monnaie* *libre*", TERME),
    ("livre blanc", TERME), ("livre blanc", TERME), ("livre　blanc", TERME),
    ("TRM", TERME), ("G1", TERME), ("Ǧ1", TERME), ("collège", TERME), ("jeton GFG", TERME),
    ("jetons de services", TERME),
    ("VIVRE EN FORÊT", TERME), ("Vivre-en-forêt", TERME), ("vivre_en_forêt", TERME),
    ("Vivre En Forêt", TERME), ("vivreenforêt", TERME), ("VIVREENFORÊT", TERME),
    ("[x](02-absent.md)", "lien-casse"), ("[x](../../../../etc/passwd)", "lien-casse"),
    ("[x](%2E%2E/x.md)", "lien-casse"), ("[x](./)", "lien-casse"),
    ("[x](02-A.md)", "lien-casse"),
    ("@nemeton-essai", "citation-hors-marqueur"), ("[@nemeton-essai]", "citation-hors-marqueur"),
]

CONTEXTES = {
    "paragraphe": "# 2. S\n\nUn texte {} fin. — *existe* [@nemeton-essai]\n",
    "deux lignes": "# 2. S\n\nUn texte\nlà {} fin. — *existe* [@nemeton-essai]\n",
    "titre": "# 2. S {}\n\nUn texte. — *existe* [@nemeton-essai]\n",
    "cellule": "# 2. S\n\n| a | État et sources |\n|---|---|\n| un {} fin | *existe* [@nemeton-essai] |\n",
    "élément": "# 2. S\n\nAnnonce ici. — *existe* [@nemeton-essai]\n\n- un {} fin — *existe* [@nemeton-essai]\n",
    "citation": "# 2. S\n\nAnnonce ici. — *existe* [@nemeton-essai]\n\n> un {} fin\n",
    "légende": "# 2. S\n\nAnnonce ici. — *existe* [@nemeton-essai]\n\n![un {} fin](schema.svg)\n",
}


class CatalogueDesTextesFautifs(unittest.TestCase):
    def test_chaque_texte_fautif_est_refuse_partout(self):
        with Arbre() as arbre:
            for nom, modele in CONTEXTES.items():
                for texte, regle in CATALOGUE:
                    if False:
                        modele_ = modele  # le chemin de la légende est lu depuis livre/
                    else:
                        modele_ = modele
                    corps = modele_.replace("{}", texte)
                    arbre.ecrire("03-c.md", corps)
                    code, sortie = arbre.en_processus()
                    attendue = regle
                    if nom == "légende" and "]" in texte:
                        attendue = FORME  # le crochet ferme la légende : l'image est mal formée
                    with self.subTest(contexte=nom, texte=texte):
                        self.assertEqual(code, 1, sortie)
                        self.assertIn(attendue, regles(sortie), sortie)

    def test_ces_textes_sont_permis_dans_un_bloc_de_code(self):
        with Arbre() as arbre:
            for texte in ("$x$", "<b>x</b>", "http://x.org", "[a](absent.md)", "&amp;", "\\*x\\*"):
                arbre.ecrire(
                    "03-c.md",
                    "# 3. C\n\nSchéma. — *existe* [@nemeton-essai]\n\n```\nun %s fin\n```\n" % texte,
                )
                code, sortie = arbre.en_processus()
                with self.subTest(texte=texte):
                    self.assertEqual(code, 0, sortie)


# Passages trouvés par les mutations puis fermés : (nom, texte entier, règle attendue).
DOCUMENTS = [
    ("citation nue dans un en-tête de tableau",
     "# 2. S\n\n| a @nemeton-essai | État et sources |\n|---|---|\n| x | *existe* [@nemeton-essai] |\n",
     "citation-hors-marqueur"),
    ("citation nue entre le chapitre et la citation du livre",
     "# 2. S\n\nUn texte. — *existe* [@livre, ch. 19 @nemeton-essai §3, « une phrase »]\n",
     "renvoi-au-livre-incomplet"),
    ("une lettre suivie d'un point, seule sur sa ligne (liste de Pandoc)",
     "# 2. S\n\nUn texte. — *existe* [@nemeton-essai]\n\ns.\n",
     "forme-non-prevue"),
    ("une lettre suivie d'un point en tête de paragraphe (liste de Pandoc)",
     "# 2. S\n\na. Premier. — *existe* [@nemeton-essai]\n",
     "forme-non-prevue"),
    ("bloc ouvert par des tildes",
     "# 2. S\n\nUn texte. — *existe* [@nemeton-essai]\n\n~~~\ncode\n~~~\n",
     "forme-non-prevue"),
    ("ligne démesurée",
     "# 2. S\n\n" + "mot " * 6000 + "— *existe* [@nemeton-essai]\n",
     "forme-non-prevue"),
    ("paragraphe réduit à son marqueur",
     "# 2. S\n\n— *existe* [@nemeton-essai]\n",
     "forme-non-prevue"),
    ("souligné à la place des astérisques dans le texte",
     "# 2. S\n\nUne chose _importante_ ici. — *existe* [@nemeton-essai]\n",
     "forme-non-prevue"),
    ("ligne faite de signes égal (titre souligné)",
     "# 2. S\n\nUn titre\n=======\n\nUn texte. — *existe* [@nemeton-essai]\n",
     "forme-non-prevue"),
]


class DocumentsFautifs(unittest.TestCase):
    def test_chaque_document_est_refuse_avec_sa_regle(self):
        with Arbre() as arbre:
            for nom, texte, regle in DOCUMENTS:
                arbre.ecrire("03-c.md", texte)
                code, sortie = arbre.en_processus()
                with self.subTest(nom):
                    self.assertEqual(code, 1, sortie)
                    self.assertIn(regle, regles(sortie), sortie)


# --------------------------------------------------------------------------- relecture de fad47ee
# Ce que la relecture a trouvé accepté (à tort) ou refusé (à tort). Chaque document est écrit
# dans livre/03-c.md ; l'explication attendue (sous-chaîne) vérifie que le message dit la cause.
ANN = "Annonce ici. — *existe* [@nemeton-essai]\n\n"
MQ = " — *existe* [@nemeton-essai]"
HEAD = "# 2. S\n\n"
TAB = "| a | État et sources |\n|---|---|\n"

RELECTURE_FAUTIFS = [
    # 1. clôtures et ouvertures de blocs de code
    ("clôture à quatre accents graves", HEAD + ANN + "```\nx\n````\n\nPuis. —" + " *existe* [@nemeton-essai]\n", FORME, "clôture"),
    ("clôture suivie d'une espace", HEAD + ANN + "```\nx\n``` \n\nPuis." + MQ + "\n", FORME, "clôture"),
    ("clôture suivie d'un mot", HEAD + ANN + "```\nx\n```r\n\nPuis." + MQ + "\n", FORME, "clôture"),
    ("ouverture avec une espace avant le mot", HEAD + ANN + "``` r\nx\n```\n", FORME, "ouverture"),
    ("quatre accents graves ouvrent un bloc", HEAD + ANN + "````\nx\n````\n", FORME, "ouverture"),
    ("barrière de trois accents graves dans un paragraphe", HEAD + "Un texte\n```\nsuite" + MQ + "\n", FORME, ""),
    # 2. tableaux sans barres extérieures
    ("tableau sans barres extérieures", HEAD + ANN + "a | État et sources\n--|--\nx | *existe* [@nemeton-essai]\n", FORME, "barre verticale"),
    ("séparation seule sans barres", HEAD + "Un texte\n---|---\n" + MQ.strip() + "\n", FORME, "barre verticale"),
    ("en-tête et séparation sans ligne de données", HEAD + ANN + TAB, FORME, "aucune ligne de données"),
    # 3. accents graves non appariés
    ("accent grave seul", HEAD + "Un `texte" + MQ + "\n", FORME, "accent grave non apparié"),
    ("code en ligne coupé sur deux lignes", HEAD + "Un `texte\nsuite` fin" + MQ + "\n", FORME, "accent grave non apparié"),
    ("accents graves de longueurs différentes", HEAD + "Un ``a` b" + MQ + "\n", FORME, "accent grave non apparié"),
    # 4. un terme dans le milieu d'un renvoi au livre
    ("terme entre le chapitre et la citation", HEAD + "Un texte. — *existe* [@livre, ch. 19 livre blanc, « une phrase »]\n", TERME, ""),
    ("terme dans un localisateur", HEAD + "Un texte. — *existe* [@texte-essai, le livre blanc]\n", TERME, ""),
    # 5. caractères
    ("espace de remplissage U+3164", HEAD + "Unㅤtexte" + MQ + "\n", FORME, "U+3164"),
    ("cellule braille vide U+2800", HEAD + "Un⠀texte" + MQ + "\n", FORME, "U+2800"),
    ("remplissage hangul U+115F", HEAD + "Unᅟtexte" + MQ + "\n", FORME, "U+115F"),
    ("remplissage hangul U+1160", HEAD + "Unᅠtexte" + MQ + "\n", FORME, "U+1160"),
    ("espace cadratin U+2003", HEAD + "Un texte" + MQ + "\n", FORME, "U+2003"),
    ("espace de largeur nulle U+200B", HEAD + "Un​texte" + MQ + "\n", FORME, "U+200B"),
    ("accent combinant isolé", HEAD + "Un x́ texte" + MQ + "\n", FORME, "U+0301"),
    ("usage privé U+E000", HEAD + "Un  texte" + MQ + "\n", FORME, "U+E000"),
    ("non attribué U+0378", HEAD + "Un ͸ texte" + MQ + "\n", FORME, "U+0378"),
    ("séparateur de ligne U+2028", HEAD + "Un texte" + MQ + "\n", FORME, "U+2028"),
    ("mot latin et cyrillique", HEAD + "Le соllège scientifique" + MQ + "\n", FORME, "deux alphabets"),
    ("mot latin et grec", HEAD + "Le hêtre dαns" + MQ + "\n", FORME, "deux alphabets"),
    ("espace de remplissage dans un bloc de code", HEAD + ANN + "```\na\u3164b\n```\n", FORME, "U+3164"),
    # 6. liens et images
    ("crochets imbriqués dans le texte d'un lien", HEAD + "Voir [la note [1]](02-a.md)" + MQ + "\n", FORME, "imbriqués"),
    ("espace en tête de la cible", HEAD + "Voir [a]( 02-a.md)" + MQ + "\n", FORME, "espace"),
    ("point d'interrogation en tête de la cible", HEAD + "Voir [a](?x)" + MQ + "\n", FORME, "?"),
    ("cible vide", HEAD + "Voir [a]()" + MQ + "\n", FORME, "vide"),
    ("cible faite d'une espace", HEAD + "Voir [a]( )" + MQ + "\n", FORME, "vide"),
    ("ancre seule", HEAD + "Voir [a](#x)" + MQ + "\n", FORME, "ancre"),
    ("ancre seule sur deux lignes", HEAD + "Voir [a](\n#x)" + MQ + "\n", FORME, ""),
    ("adresse http dans une légende", HEAD + ANN + "![voir http://x.org](schema.svg)\n", FORME, "http"),
    ("image sans fichier", HEAD + ANN + "![a]()\n", "lien-casse", "image"),
    ("image réduite à une ancre", HEAD + ANN + "![a](#x)\n", "lien-casse", "image"),
    ("image externe", HEAD + ANN + "![a](https://example.org/a.png)\n", "lien-casse", "image externe"),
    ("« fichier.md:12 » n'est pas un schéma", HEAD + "Voir [a](absent.md:12)" + MQ + "\n", "lien-casse", ""),
    ("« x: » n'est pas un schéma", HEAD + "Voir [a](ftp:absent)" + MQ + "\n", "lien-casse", ""),
    # 7. marqueurs là où il n'en faut pas
    ("marqueur au milieu d'un élément de liste",
     HEAD + ANN + "- un — *existe* [@nemeton-essai] puis la suite\n- deux\n", "liste-melee", ""),
    ("marqueurs au milieu de tous les éléments",
     HEAD + ANN + "- un — *existe* [@nemeton-essai] puis\n- deux — *ouvert* [@nemeton-essai] puis\n", "marqueur-absent", ""),
    ("marqueur dans une citation en retrait", HEAD + ANN + "> un texte — *existe* [@nemeton-essai]\n", FORME, "citation"),
    ("marqueur dans un titre", "# 2. S — *existe* [@nemeton-essai]\n\nUn texte" + MQ + "\n", FORME, "titre"),
    ("marqueur dans une cellule qui n'est pas la dernière",
     HEAD + ANN + TAB + "| un — *existe* [@nemeton-essai] | *existe* [@nemeton-essai] |\n", FORME, "dernière"),
    ("marqueur dans une cellule d'en-tête",
     HEAD + ANN + "| a — *existe* | État et sources |\n|---|---|\n| x | *existe* [@nemeton-essai] |\n", FORME, "en-tête"),
    ("marqueur au milieu du résumé", None, FORME, "marqueur"),
    ("deux marqueurs dans un paragraphe : la ligne du second est dite",
     HEAD + "Un texte — *existe* [@nemeton-essai]\net la suite" + MQ + "\n", "etats-meles", "à la ligne 4"),
    # 8. formes imbriquées sur une ligne
    ("puce dans une puce", HEAD + ANN + "- - un" + MQ + "\n", FORME, ""),
    ("titre dans une puce", HEAD + ANN + "- # un" + MQ + "\n", FORME, ""),
    ("citation dans une puce", HEAD + ANN + "- > un" + MQ + "\n", FORME, ""),
    ("citation dans une citation", HEAD + ANN + "> > un\n", FORME, ""),
    ("puce dans une citation", HEAD + ANN + "> - un\n", FORME, ""),
    ("titre dans une citation", HEAD + ANN + "> # un\n", FORME, ""),
    ("deux espaces après la puce", HEAD + ANN + "-  un" + MQ + "\n", FORME, ""),
    ("deux espaces après le numéro", HEAD + ANN + "1.  un" + MQ + "\n", FORME, ""),
    ("deux espaces en fin de ligne (saut forcé)", HEAD + "Un texte  \nsuite" + MQ + "\n", FORME, "deux espaces"),
    ("souligné en tête d'un mot dans la citation du livre", HEAD + "Un texte. — *existe* [@livre, ch. 19, « citation d'_x_essai »]\n", "renvoi-au-livre-incomplet", "souligné"),
    ("souligné autour d'un mot entre le chapitre et la citation", HEAD + "Un texte. — *existe* [@livre, ch. 19 §_x_3, « une phrase »]\n", "renvoi-au-livre-incomplet", "souligné"),
    ("souligné autour d'un mot dans un localisateur", HEAD + "Un texte. — *existe* [@texte-essai, _x_]\n", FORME, "soulignés"),
    ("nom latin en fin d'élément : c'est un marqueur d'état inconnu",
     HEAD + ANN + "- le hêtre — *Fagus sylvatica*\n- le chêne — *Quercus robur*\n", "etat-inconnu", ""),
    ("état mal écrit en fin d'élément", HEAD + ANN + "- premier élément — *projete*\n- second élément — *Projeté*\n", "etat-inconnu", ""),
    # 12. messages qui disent la cause
    ("lettre minuscule suivie d'un point : le message dit le début", HEAD + "d. Didion a publié." + MQ + "\n", FORME, "« d. »"),
    ("numéro romain suivi d'un point", HEAD + "IV. bis ne s'emploie pas." + MQ + "\n", FORME, "« IV. »"),
    ("localisateur refusé : le message dit le caractère", HEAD + "Un texte. — *existe* [@texte-essai, a{b}]\n", "marqueur-absent", "« { »"),
    ("localisateur avec point-virgule", HEAD + "Un texte. — *existe* [@texte-essai, a;b]\n", "marqueur-absent", "« b »"),
    ("renvoi au livre sans chapitre : le message dit ce qui manque", HEAD + "Un texte. — *existe* [@livre, « une phrase »]\n", "renvoi-au-livre-incomplet", "chapitre"),
    ("renvoi au livre sans citation", HEAD + "Un texte. — *existe* [@livre, ch. 19]\n", "renvoi-au-livre-incomplet", "courte citation"),
    ("renvoi au livre : entité dans la citation", HEAD + "Un texte. — *existe* [@livre, ch. 19, « a &amp; b »]\n", FORME, "entité"),
]

RELECTURE_JUSTES = [
    ("souligné dans le chemin d'un localisateur", HEAD + "Un texte. — *existe* [@texte-essai, R/indicateur_carbone.R]\n"),
    ("souligné dans la courte citation du livre", HEAD + "Un texte. — *existe* [@livre, ch. 19, « une phrase_d'essai »]\n"),
    ("souligné entre le chapitre et la citation du livre", HEAD + "Un texte. — *existe* [@livre, ch. 19 §3_a, « une phrase »]\n"),
    ("esperluette isolée", HEAD + "TAR « Arbres & canopée » et TSL « Sols & eau »." + MQ + "\n"),
    ("lien externe dont le texte est coupé à la ligne", HEAD + "Voir [le dépôt\nnemeton](https://example.org/depot) pour le code." + MQ + "\n"),
    ("tiret cadratin et italique au milieu d'un paragraphe", HEAD + "Le hêtre — *Fagus sylvatica* — domine." + MQ + "\n"),
    ("nom latin en italique au milieu d'un paragraphe", HEAD + "Le hêtre — *Fagus sylvatica* domine." + MQ + "\n"),
    ("initiale et sigle entre parenthèses (aucun lecteur n'y voit une liste)", HEAD + "D. Didion a publié. (GFG) désigne la gouvernance." + MQ + "\n"),
    ("sigle entre parenthèses en tête de paragraphe", HEAD + "(GFG) désigne la gouvernance." + MQ + "\n"),
    ("initiale en tête de paragraphe", HEAD + "D. Didion a publié les EFM." + MQ + "\n"),
    ("grec, alphabets mêlés, combinants et tabulation dans un bloc de code", HEAD + ANN + "```\nΔV = αD^2 ; x\u0304 = 3\ta\n```\n"),
    ("nom latin en italique dans un titre", HEAD + "## Le hêtre — *Fagus sylvatica*\n\nUn texte." + MQ + "\n"),
    ("attribution en citation en retrait", HEAD + ANN + "> La forêt est un bien commun.\n> — *L'Empire des Forêts*\n"),
    ("lettre grecque isolée", HEAD + "Le coefficient α vaut 2 et β aussi." + MQ + "\n"),
    ("mot tout en grec", HEAD + "Le mot δένδρο vient du grec." + MQ + "\n"),
    ("espaces insécables", HEAD + "Un texte : 12 %." + MQ + "\n"),
    ("tabulation dans le code : refusée, voir plus haut", None),
]


class RelectureDesAcceptes(unittest.TestCase):
    """Chaque texte que la relecture a vu accepter doit être refusé, avec la règle et la cause."""

    def test_chaque_texte_est_refuse_avec_sa_cause(self):
        with Arbre() as arbre:
            for nom, texte, regle, cause in RELECTURE_FAUTIFS:
                if texte is None:
                    arbre.ecrire("01-resume.md", "# 1. Résumé\n\nUn résumé — *existe* [@nemeton-essai] suite.\n")
                    arbre.ecrire("03-c.md", BON)
                else:
                    arbre.ecrire("01-resume.md", RESUME)
                    arbre.ecrire("03-c.md", texte)
                code, sortie = arbre.en_processus()
                with self.subTest(nom):
                    self.assertEqual(code, 1, sortie)
                    self.assertIn(regle, regles(sortie), sortie)
                    if cause:
                        self.assertIn(cause, sortie, sortie)
        # Le résumé est replacé dans son état d'origine par le dossier temporaire.

    def test_chaque_texte_juste_est_permis(self):
        with Arbre() as arbre:
            for nom, texte in RELECTURE_JUSTES:
                if texte is None:
                    continue
                arbre.ecrire("03-c.md", texte)
                code, sortie = arbre.en_processus()
                with self.subTest(nom):
                    self.assertEqual(code, 0, sortie)

    def test_ces_formes_restent_permises_dans_un_bloc_de_code(self):
        with Arbre() as arbre:
            arbre.ecrire("03-c.md", HEAD + ANN + "```\nx ```` ``` `\n$x$ <b> [a]( ) ![x]()\n```\n")
            code, sortie = arbre.en_processus()
            self.assertEqual(code, 0, sortie)


class ContratDesFichiers(unittest.TestCase):
    def appel(self, arbre, termes_texte):
        chemin = arbre.dossier / "termes-essai.json"
        chemin.write_text(termes_texte, encoding="utf-8")
        return arbre.lancer(["livre", "--termes", str(chemin)])

    def test_termes_json_defectueux_rend_2(self):
        un = {"terme": "livre blanc", "refusees": ["livre blanc"], "permises": []}
        cas = {
            "liste vide": "[]",
            "terme en double": json.dumps([{"terme": "x y", "refusees": ["x y"]}, {"terme": "x y", "refusees": ["z"]}]),
            "refusee en double": json.dumps([{"terme": "x", "refusees": ["a", "A"]}]),
            "refusees vide": json.dumps([{"terme": "x", "refusees": []}]),
            "terme vide": json.dumps([{"terme": "", "refusees": ["a"]}]),
            "constante non JSON": '[{"terme": "x", "refusees": [NaN]}]',
            "deux fois la même clé": '[{"terme": "x", "terme": "y", "refusees": ["a"]}]',
        }
        del un
        with Arbre() as arbre:
            for nom, texte in cas.items():
                r = self.appel(arbre, texte)
                with self.subTest(nom):
                    self.assertEqual(r.returncode, 2, r.stdout + r.stderr)
                    self.assertTrue(derniere(r.stdout).startswith("vérification impossible : "), r.stdout)

    def test_deux_id_dans_une_entree_du_registre_rend_2(self):
        with Arbre() as arbre:
            texte = '[{"id": "a", "id": "b"}]'
            (arbre.dossier / "livre" / "sources.json").write_text(texte, encoding="utf-8")
            r = arbre.lancer()
            self.assertEqual(r.returncode, 2, r.stdout)

    def test_cle_avec_blanc_final_est_hors_convention(self):
        with Arbre() as arbre:
            texte = (arbre.dossier / "livre" / "sources.json").read_text(encoding="utf-8")
            data = json.loads(texte)
            data[0]["id"] = data[0]["id"] + "\n"
            (arbre.dossier / "livre" / "sources.json").write_text(json.dumps(data), encoding="utf-8")
            code, sortie = arbre.en_processus()
            self.assertEqual(code, 1, sortie)
            self.assertIn("cle-hors-convention", regles(sortie), sortie)

    @unittest.skipUnless(hasattr(os, "symlink"), "liens symboliques indisponibles")
    def test_un_md_atteint_par_un_lien_symbolique_dans_un_sous_dossier(self):
        with Arbre() as arbre:
            sous = arbre.dossier / "livre" / "annexes"
            sous.mkdir()
            os.symlink(arbre.dossier / "livre" / "02-a.md", sous / "x.md")
            code, sortie = arbre.en_processus()
            self.assertEqual(code, 1, sortie)
            self.assertIn(FORME, regles(sortie), sortie)


class Duree(unittest.TestCase):
    """Le temps du script reste linéaire : aucune entrée pathologique ne dépasse quelques secondes."""

    def chrono(self, texte, limite):
        import time

        with Arbre() as arbre:
            arbre.ecrire("03-c.md", texte)
            t0 = time.time()
            code, sortie = arbre.en_processus()
            duree = time.time() - t0
        self.assertLess(duree, limite, "%.1f s" % duree)
        return code

    def test_19000_accents_graves_en_moins_de_2_secondes(self):
        self.assertEqual(self.chrono(HEAD + "`" * 19000 + MQ + "\n", 2), 1)

    def test_accents_graves_alternes(self):
        self.chrono(HEAD + "`a" * 9000 + MQ + "\n", 5)

    def test_crochets_ouverts(self):
        self.chrono(HEAD + "[" * 15000 + "](x)" + MQ + "\n", 5)

    def test_crochets_fermants_et_parentheses(self):
        self.chrono(HEAD + "](" * 7000 + MQ + "\n", 5)

    def test_mots_accentues_a_la_suite(self):
        self.chrono(HEAD + "é " * 9000 + MQ + "\n", 5)

    def test_etoiles_et_soulignes(self):
        self.chrono(HEAD + "*_" * 9000 + MQ + "\n", 5)


# --------------------------------------------------------------------------- variantes de termes
# Décision de Pascal du 29/11/2026 (ADR 0002, section I) : trait d'union, casse, pluriel, pleine chasse.
VARIANTES_REFUSEES = [
    "livre-blanc", "livre‑blanc", "livre‐blanc", "Livre-Blanc", "LIVRES-BLANCS", "livres blancs",
    "monnaies-libres", "jetons-GFG", "jeton-de-gouvernance", "jetons de services",
    "trm", "Trm", "TRM", "TRMs", "les trms", "T.R.M.", "T.R.M",
    "g1", "G1", "Ğ 1", "G 1", "ğ1", "Ǧ1", "ǧ1", "G1s", "Ｇ1", "ｇ１", "Ğ-1",
    "COLLÈGE", "collèges", "college",
    "VIVRE-EN-FORÊT", "vivre_en_forêt", "VIVREENFORETS" if False else "Vivre-en-forêt",
]
VARIANTES_PERMISES = [
    "TRMX", "G12", "TRMS2", "la parcelle G12", "Ğ1 (June)", "théorie relative de la monnaie",
    "collège scientifique", "collèges scientifiques", "Collège-scientifique" if False else "Collège scientifique",
    "VIVREENFORET", "Vivre en forêt", "VIVREENFORETS",
]


class VariantesDeTermes(unittest.TestCase):
    def test_les_variantes_sont_refusees(self):
        with Arbre() as arbre:
            for texte in VARIANTES_REFUSEES:
                arbre.ecrire("03-c.md", HEAD + "Un texte %s ici.%s\n" % (texte, MQ))
                code, sortie = arbre.en_processus()
                with self.subTest(texte):
                    self.assertEqual(code, 1, sortie)
                    self.assertIn(TERME, regles(sortie), sortie)

    def test_ces_mots_restent_permis(self):
        with Arbre() as arbre:
            for texte in VARIANTES_PERMISES:
                arbre.ecrire("03-c.md", HEAD + "Un texte %s ici. Puis la Ğ1 (June).%s\n" % (texte, MQ))
                code, sortie = arbre.en_processus()
                with self.subTest(texte):
                    self.assertEqual(code, 0, sortie)

    def test_pas_dans_une_adresse_une_cle_ni_un_code(self):
        with Arbre() as arbre:
            arbre.ecrire("g1.md", HEAD + "Un texte." + MQ + "\n")
            arbre.ecrire("03-c.md", HEAD + "Voir [la section](g1.md) et `g1` et `livre-blanc`." + MQ + "\n")
            code, sortie = arbre.en_processus()
            self.assertEqual(code, 0, sortie)
            arbre.ecrire("03-c.md", HEAD + "Annonce ici." + MQ + "\n\n```\ng1 livre-blanc TRMs\n```\n")
            code, sortie = arbre.en_processus()
            self.assertEqual(code, 1, sortie)  # un bloc de code est cherché tel quel

    def test_variante_coupee_par_une_ligne(self):
        with Arbre() as arbre:
            arbre.ecrire("03-c.md", HEAD + "Un texte livre\nblanc ici." + MQ + "\n")
            code, sortie = arbre.en_processus()
            self.assertEqual(code, 1, sortie)

    def test_vivreenforet_ne_change_pas(self):
        # Point, barre oblique et pluriel ne relient pas : la règle est celle de la section I.
        with Arbre() as arbre:
            for texte in ("vivre.en.forêt", "vivre/en/forêt", "vivre en forêts"):
                arbre.ecrire("03-c.md", HEAD + "Un texte %s ici.%s\n" % (texte, MQ))
                code, sortie = arbre.en_processus()
                with self.subTest(texte):
                    self.assertEqual(code, 0, sortie)


class ExceptionsEtLargeur(unittest.TestCase):
    def exception(self, expression, n=1, fichier="03-c.md"):
        return json.dumps([{"fichier": fichier, "expression": expression, "occurrences": n}]).encode()

    def test_une_exception_couvre_toutes_les_largeurs_de_son_terme(self):
        texte = HEAD + "Un livre blanc, le Livre-Blanc et les livres-blancs." + MQ + "\n"
        with Arbre(exceptions=self.exception("LIVRE BLANC", 3)) as arbre:
            arbre.ecrire("03-c.md", texte)
            self.assertEqual(arbre.lancer().returncode, 0, arbre.lancer().stdout)

    def test_le_compte_se_fait_sur_toutes_les_largeurs(self):
        texte = HEAD + "Un livre blanc et le Livre-Blanc." + MQ + "\n"
        with Arbre(exceptions=self.exception("livre blanc", 1)) as arbre:
            arbre.ecrire("03-c.md", texte)
            r = arbre.lancer()
            self.assertEqual(r.returncode, 1, r.stdout)
            self.assertIn("exception-inexacte", r.stdout)

    def test_exception_en_trait_d_union_couvre_l_espace(self):
        with Arbre(exceptions=self.exception("livre-blanc")) as arbre:
            arbre.ecrire("03-c.md", HEAD + "Un livre blanc ici." + MQ + "\n")
            self.assertEqual(arbre.lancer().returncode, 0)

    def test_deux_exceptions_qui_ne_different_que_par_la_largeur_rendent_2(self):
        doublon = json.dumps([
            {"fichier": "03-c.md", "expression": "livre blanc", "occurrences": 1},
            {"fichier": "03-c.md", "expression": "Livres-Blancs", "occurrences": 1},
        ]).encode()
        with Arbre(exceptions=doublon) as arbre:
            arbre.ecrire("03-c.md", HEAD + "Un livre blanc ici." + MQ + "\n")
            r = arbre.lancer()
            self.assertEqual(r.returncode, 2, r.stdout)

    def test_meme_expression_dans_deux_fichiers_n_est_pas_un_doublon(self):
        deux = json.dumps([
            {"fichier": "03-c.md", "expression": "livre blanc", "occurrences": 1},
            {"fichier": "04-d.md", "expression": "livre blanc", "occurrences": 1},
        ]).encode()
        with Arbre(exceptions=deux) as arbre:
            arbre.ecrire("03-c.md", HEAD + "Un livre blanc ici." + MQ + "\n")
            arbre.ecrire("04-d.md", HEAD + "Un livre-blanc ici." + MQ + "\n")
            self.assertEqual(arbre.lancer().returncode, 0)

    def test_exception_pour_une_graphie_de_vivreenforet_a_la_lettre(self):
        with Arbre(exceptions=self.exception("vivre-en-forêt")) as arbre:
            arbre.ecrire("03-c.md", HEAD + "Un texte vivre-en-forêt ici." + MQ + "\n")
            self.assertEqual(arbre.lancer().returncode, 0)
        with Arbre(exceptions=self.exception("Vivre-en-forêt")) as arbre:
            arbre.ecrire("03-c.md", HEAD + "Un texte vivre-en-forêt ici." + MQ + "\n")
            self.assertEqual(arbre.lancer().returncode, 1)


class JuneEtRegistre(unittest.TestCase):
    def test_premiere_occurrence_dans_une_legende_compte(self):
        with Arbre() as arbre:
            arbre.ecrire("03-c.md", HEAD + ANN + "![la Ğ1 en schéma](schema.svg)\n")
            code, sortie = arbre.en_processus()
            self.assertEqual(code, 1, sortie)
            self.assertIn("(June)", sortie)
            arbre.ecrire("03-c.md", HEAD + ANN + "![la Ğ1 (June) en schéma](schema.svg)\n")
            self.assertEqual(arbre.en_processus()[0], 0)

    def test_premiere_occurrence_dans_un_localisateur_ne_compte_pas(self):
        with Arbre() as arbre:
            arbre.ecrire("03-c.md", HEAD + "Un texte. — *existe* [@texte-essai, sur la Ğ1]\n\nPuis la Ğ1 (June).%s\n" % MQ)
            code, sortie = arbre.en_processus()
            self.assertEqual(code, 0, sortie)

    def test_terme_cherche_dans_un_localisateur(self):
        with Arbre() as arbre:
            arbre.ecrire("03-c.md", HEAD + "Un texte. — *existe* [@texte-essai, sur la g1]\n")
            code, sortie = arbre.en_processus()
            self.assertEqual(code, 1, sortie)
            self.assertIn(TERME, regles(sortie))

    def test_url_du_registre_commence_par_http(self):
        with Arbre() as arbre:
            chemin = arbre.dossier / "livre" / "sources.json"
            data = json.loads(chemin.read_text(encoding="utf-8"))
            cible = next(e for e in data if e["id"].startswith("texte-"))
            for url, attendu in (("https://x.org/a", 0), ("http://x.org/a", 0), ("x.org/a", 1), ("ftp://x.org", 1), ("", 1)):
                cible["URL"] = url
                chemin.write_text(json.dumps(data), encoding="utf-8")
                code, sortie = arbre.en_processus()
                with self.subTest(url):
                    self.assertEqual(code, attendu, sortie)
                    if attendu:
                        self.assertIn("registre-incomplet", regles(sortie), sortie)


# --------------------------------------------------------------------------- seconde relecture
# Liste d'autorisation : chaque ligne doit être d'une forme permise ; le contenu d'une citation et
# d'un élément de liste se juge comme une ligne de paragraphe (ADR 0002, section I).
B2 = "Voir ici." + MQ + "\n"
SECONDE_FAUTIFS = [
    # C : clôtures en retrait
    ("clôture en retrait d'une espace", HEAD + ANN + "```\nx\n ```\n\n" + B2, FORME, "clôture"),
    ("clôture en retrait de trois espaces avec un mot", HEAD + ANN + "```\nx\n   ```text\n\n" + B2, FORME, "clôture"),
    ("ouverture en retrait", HEAD + ANN + " ```\nx\n```\n", FORME, "espace"),
    # B : contenu d'une citation
    ("définition de lien dans une citation", HEAD + ANN + "> [nom]: absente.md\n", FORME, "citation"),
    ("définition de lien avec adresse dans une citation", HEAD + ANN + "> [nom]: https://exemple.org/x\n", FORME, ""),
    ("tableau sans barres dans une citation", HEAD + ANN + "> Indicateur | Valeur\n> ---|---\n> Eau | Un\n", FORME, "barre verticale"),
    ("titre souligné dans une citation", HEAD + ANN + "> Titre\n> ===\n", FORME, "citation"),
    ("règle dans une citation", HEAD + ANN + "> texte\n>\n> ---\n>\n> suite\n", FORME, "citation"),
    ("code en retrait dans une citation", HEAD + ANN + ">     code en retrait\n", FORME, "citation"),
    ("puce plus dans une citation", HEAD + ANN + "> + un\n", FORME, "citation"),
    ("numéro à parenthèse dans une citation", HEAD + ANN + "> 1) un\n", FORME, "citation"),
    ("lettre et point dans une citation", HEAD + ANN + "> a. un\n", FORME, "citation"),
    ("accents graves dans une citation", HEAD + ANN + "> ```\n", FORME, "citation"),
    # B : contenu d'un élément de liste
    ("définition de lien dans une liste", HEAD + ANN + "- [nom]: absente.md\n", FORME, "liste"),
    ("numéro à parenthèse dans une liste", HEAD + ANN + "- 1) sous-élément\n- a. sous-élément\n", FORME, "liste"),
    ("règle dans une liste", HEAD + ANN + "- ---\n- ===\n", FORME, "liste"),
    ("tableau dans une liste", HEAD + ANN + "- | a | b |\n", FORME, "liste"),
    ("accents graves dans une liste", HEAD + ANN + "- ```\n", FORME, "liste"),
    # D : barre, crochet, lignes de signes
    ("tableau sans barres extérieures et séparation en plus", HEAD + "a | b\n---+---\nc | d" + MQ + "\n", FORME, "barre verticale"),
    ("ligne faite de plus et de tirets", HEAD + "Un texte\n---+---\nsuite" + MQ + "\n", FORME, "ligne faite seulement"),
    ("ligne faite de signes deux-points et tirets", HEAD + "Un texte\n:--:\nsuite" + MQ + "\n", FORME, ""),
    ("barre verticale dans de la prose", HEAD + "Le choix A | B reste ouvert." + MQ + "\n", FORME, "barre verticale"),
    ("code en ligne qui enjambe des cellules",
     HEAD + "| x | y | z | État et sources |\n|---|---|---|---|\n| `a | <b>gras</b> $x$ | c` | *existe* [@nemeton-essai] |\n", FORME, "accent grave"),
    ("crochet seul dans de la prose", HEAD + "Un mot [sic] ici." + MQ + "\n", FORME, "crochet"),
    ("crochets dans un titre", "# 2. S [sic]\n\nUn texte." + MQ + "\n", FORME, "crochet"),
    # E : schémas de lien
    ("« https: » sans deux barres est un chemin", HEAD + "Voir [x](https:absente.md)." + MQ + "\n", "lien-casse", ""),
    ("« mailto: » sans adresse est un chemin", HEAD + "Voir [x](mailto:)." + MQ + "\n", "lien-casse", ""),
    # F : marqueurs
    ("état mal écrit en fin d'élément", HEAD + ANN + "- premier élément — *projete*\n", "etat-inconnu", ""),
    ("nom latin en fin d'élément d'une liste", HEAD + ANN + "- le hêtre — *Fagus sylvatica*\n", "etat-inconnu", ""),
    ("marqueur en gras au milieu d'un paragraphe", HEAD + "Début — **projeté** puis suite." + MQ + "\n", FORME, "marqueur mal écrit"),
    ("marqueur sans espace au milieu d'un paragraphe", HEAD + "Début —*projeté* puis suite." + MQ + "\n", FORME, "marqueur mal écrit"),
    ("marqueur au demi-cadratin au milieu d'un paragraphe", HEAD + "Début – *projeté* puis suite." + MQ + "\n", FORME, "marqueur mal écrit"),
    ("vrai marqueur dans un titre", "# 2. S — *existe* [@nemeton-essai]\n\nUn texte." + MQ + "\n", FORME, "titre"),
    ("vrai marqueur dans une citation", HEAD + ANN + "> un texte — *existe* [@nemeton-essai]\n", FORME, "citation"),
    # G : exceptions
    # H : alphabets en prose
    ("mélange de grec et de latin en prose", HEAD + "Le coefficient αD vaut 2." + MQ + "\n", FORME, "deux alphabets"),
    # J
    ("souligné en tête de segment de chemin : Pandoc ne lit plus la citation", HEAD + "Un texte. — *existe* [@nemeton-essai, R/_utils.R]\n", "marqueur-absent", "souligné"),
]

SECONDE_JUSTES = [
    ("initiale", HEAD + "D. Didion a publié les EFM." + MQ + "\n"),
    ("sigle entre parenthèses", HEAD + "(GFG) désigne la gouvernance." + MQ + "\n"),
    ("phrase entre parenthèses", HEAD + "(Voir la famille C.) Suite." + MQ + "\n"),
    ("C point", HEAD + "C. Carbone est la première famille." + MQ + "\n"),
    ("M point", HEAD + "M. Vallet a mesuré." + MQ + "\n"),
    ("nom latin dans un titre", HEAD + "## Le hêtre — *Fagus sylvatica*\n\nUn texte." + MQ + "\n"),
    ("attribution dans une citation", HEAD + ANN + "> La forêt est un bien commun.\n> — *L'Empire des Forêts*\n"),
    ("nom latin dans une cellule qui n'est pas la dernière",
     HEAD + "| Essence | État et sources |\n|---|---|\n| hêtre — *Fagus sylvatica* | *existe* [@nemeton-essai] |\n"),
    ("nom latin au milieu d'un paragraphe", HEAD + "Le hêtre — *Fagus sylvatica* — domine." + MQ + "\n"),
    ("lien externe d'adresse complète", HEAD + "Voir [le dépôt](https://example.org/depot)." + MQ + "\n"),
    ("lien par courriel", HEAD + "Écrire à [nous](mailto:contact@example.org)." + MQ + "\n"),
    ("souligné au milieu d'un nom de fichier dans un localisateur", HEAD + "Un texte. — *existe* [@nemeton-essai, tests/test_x.py::test_a]\n"),
    ("grec et combinants dans un bloc de code", HEAD + ANN + "```\nΔV = αD ; x̄\ta\n```\n"),
]


class SecondeRelecture(unittest.TestCase):
    def test_chaque_texte_est_refuse_avec_sa_cause(self):
        with Arbre() as arbre:
            for nom, texte, regle, cause in SECONDE_FAUTIFS:
                arbre.ecrire("03-c.md", texte)
                code, sortie = arbre.en_processus()
                with self.subTest(nom):
                    self.assertEqual(code, 1, sortie)
                    self.assertIn(regle, regles(sortie), sortie)
                    if cause:
                        self.assertIn(cause, sortie, sortie)

    def test_chaque_texte_juste_est_permis(self):
        with Arbre() as arbre:
            for nom, texte in SECONDE_JUSTES:
                arbre.ecrire("03-c.md", texte)
                code, sortie = arbre.en_processus()
                with self.subTest(nom):
                    self.assertEqual(code, 0, sortie)

    def test_resume_avec_nom_latin_et_faux_marqueur(self):
        with Arbre() as arbre:
            arbre.ecrire("01-resume.md", "# 1. Résumé\n\nLe hêtre domine — *Fagus sylvatica*\n")
            self.assertEqual(arbre.en_processus()[0], 0)
            arbre.ecrire("01-resume.md", "# 1. Résumé\n\nLe hêtre domine — *existe* [@nemeton-essai]\n")
            code, sortie = arbre.en_processus()
            self.assertEqual(code, 1, sortie)

    def test_une_exception_ne_couvre_que_des_termes_refuses(self):
        exc = json.dumps([{"fichier": "03-c.md", "expression": "Ğ1", "occurrences": 2}]).encode()
        with Arbre(exceptions=exc) as arbre:
            arbre.ecrire("03-c.md", HEAD + "La ğ1 circule et la Ğ 1 aussi. Voir la Ğ1 (June)." + MQ + "\n")
            r = arbre.lancer()
            self.assertEqual(r.returncode, 1, r.stdout)
            self.assertIn("exception-inexacte", r.stdout)
            self.assertIn("n'est pas une expression refusée", r.stdout)
            self.assertIn("terme-interdit", r.stdout)  # l'exception ne couvre rien
        exc = json.dumps([{"fichier": "03-c.md", "expression": "ğ1", "occurrences": 1}]).encode()
        with Arbre(exceptions=exc) as arbre:
            arbre.ecrire("03-c.md", HEAD + "La ğ1 circule et la Ğ1 (June)." + MQ + "\n")
            self.assertEqual(arbre.lancer().returncode, 0)

    @unittest.skipUnless(shutil.which("pandoc"), "Pandoc absent")
    def test_les_debuts_de_liste_refuses_sont_ceux_de_pandoc(self):
        import itertools

        sys.path.insert(0, str(OUTILS))
        import verifier

        def liste(texte, fmt):
            r = subprocess.run(["pandoc", "-f", fmt, "-t", "json"], input=texte.encode(), capture_output=True)
            return any(m in r.stdout.decode() for m in ('"t":"OrderedList"', '"t":"BulletList"'))

        jetons = ["a", "d", "i", "x", "A", "D", "I", "V", "IV", "ii", "MM", "il", "DD", "C", "Z", "1", "12", "#", "@x", "cd", "XIV"]
        formes = ["%s.", "%s)", "(%s)"]
        for j in jetons:
            for f in formes:
                for fin in (" x", "  x", "\tx"):
                    t = (f % j) + fin
                    if j == "@x" and f != "(%s)":
                        continue
                    attendu = liste(t + "\n", "markdown") or liste(t + "\n", "gfm")
                    with self.subTest(t):
                        self.assertEqual(bool(verifier.RE_FANCY.match(t)), attendu)


# --------------------------------------------------------------------------- troisième relecture
NB = " "
FINE = " "
TROISIEME_FAUTIFS = [
    # 1 : les formes se reconnaissent sur le texte brut
    ("titre suivi d'une insécable", HEAD + "##" + NB + "Un titre\n\nTexte." + MQ + "\n", FORME, "U+00A0"),
    ("titre suivi d'une fine insécable", HEAD + "##" + FINE + "Un titre\n\nTexte." + MQ + "\n", FORME, "U+202F"),
    ("puce suivie d'une insécable", HEAD + ANN + "-" + NB + "un élément\n", FORME, "U+00A0"),
    ("numéro suivi d'une insécable", HEAD + ANN + "1." + NB + "un élément\n", FORME, "U+00A0"),
    ("citation suivie d'une insécable", HEAD + ANN + ">" + NB + "un texte\n", FORME, ""),
    ("plus suivi d'une fine insécable", HEAD + "+" + FINE + "un texte" + MQ + "\n", FORME, "U+202F"),
    ("étoile suivie d'une tabulation", HEAD + "*\tun texte" + MQ + "\n", FORME, "U+0009"),
    ("barre de tableau suivie d'une insécable (bloc de lignes pour Pandoc)",
     HEAD + "|" + NB + "a | État et sources |\n|---|---|\n| x | *existe* [@nemeton-essai] |\n", FORME, "U+00A0"),
    ("insécable dans la ligne de séparation d'un tableau",
     HEAD + "| a | État et sources |\n|---|" + NB + "---|\n| x | *existe* [@nemeton-essai] |\n", FORME, "séparation"),
    # 2 : lignes de blancs et blancs en fin de ligne
    ("ligne d'insécable entre deux paragraphes", HEAD + "Un texte." + MQ + "\n" + NB + "\nUn autre." + MQ + "\n", FORME, "ligne faite seulement de blancs"),
    ("ligne d'espaces entre deux paragraphes", HEAD + "Un texte." + MQ + "\n   \nUn autre." + MQ + "\n", FORME, "ligne faite seulement de blancs"),
    ("ligne d'espaces après un titre", "# 2. S\n \nUn texte." + MQ + "\n", FORME, "ligne faite seulement de blancs"),
    ("une espace en fin de ligne", HEAD + "Un texte. " + "\n" + "suite" + MQ + "\n", FORME, "en fin de ligne"),
    ("une insécable en fin de ligne", HEAD + "Un texte." + NB + "\nsuite" + MQ + "\n", FORME, "en fin de ligne"),
    ("une espace en fin de ligne d'un élément", HEAD + ANN + "- un élément" + MQ + " \n", FORME, "en fin de ligne"),
    # 3 : marqueur dans une légende
    ("marqueur dans une légende", HEAD + ANN + "![Le jeton — *projeté*](schema.svg)\n", FORME, "légende"),
    ("marqueur avec source dans une légende", HEAD + ANN + "![Le jeton — *projeté* [@nemeton-essai]](schema.svg)\n", FORME, ""),
    # 4 : titres
    ("accolade tiret en fin de titre", "# 2. S\n\n## Partie {-}\n\nTexte." + MQ + "\n", FORME, "accolades"),
    ("accolades de langue en fin de titre", "# 2. S\n\n## Partie {lang=fr}\n\nTexte." + MQ + "\n", FORME, "accolades"),
    ("identifiant en fin de titre", "# 2. S\n\n## Partie {#id}\n\nTexte." + MQ + "\n", FORME, "accolades"),
    ("dièses fermants", "# 2. S\n\n## Partie ##\n\nTexte." + MQ + "\n", FORME, "dièses fermants"),
    # 5 : écarts entre lecteurs
    ("numéro de dix chiffres", HEAD + ANN + "1234567890. un élément\n", FORME, "9 chiffres"),
    ("numéro de dix chiffres en tête de paragraphe", HEAD + "1234567890. un texte" + MQ + "\n", FORME, "9 chiffres"),
    ("adresse « www. » nue", HEAD + "Voir www.example.org ici." + MQ + "\n", FORME, "www."),
    ("légende de tableau « Table: »", HEAD + "Table: une légende" + MQ + "\n", FORME, "Table:"),
    ("paragraphe qui commence par deux-points", HEAD + ": une légende" + MQ + "\n", FORME, ""),
    ("« @. » en début de ligne", HEAD + "@. un texte" + MQ + "\n", FORME, ""),
    ("« @a) » en début de ligne", HEAD + "@a) un texte" + MQ + "\n", FORME, ""),
    # 6 : emphase non fermée
    ("italique non fermé qui avale le marqueur", HEAD + "Texte *important — *existe* [@nemeton-essai]\n", FORME, "non fermé"),
    ("gras non fermé", HEAD + "Un **texte" + MQ + "\n", FORME, "non fermé"),
    ("astérisque simple isolé", HEAD + "Le volume vaut 2 * 3 m³." + MQ + "\n", FORME, "non fermé"),
    ("série de quatre astérisques", HEAD + "Un ****texte**** ici." + MQ + "\n", FORME, "quatre astérisques"),
    ("italique non fermé dans un élément", HEAD + ANN + "- un *texte\n", FORME, "non fermé"),
    ("italique non fermé dans une cellule", HEAD + "| a | État et sources |\n|---|---|\n| un *texte | *existe* [@nemeton-essai] |\n", FORME, "non fermé"),
    ("« ch. » suivi d'une insécable : le message dit le caractère", HEAD + "Un texte. — *existe* [@livre, ch.\u00a019, « une phrase »]\n", "renvoi-au-livre-incomplet", "U+00A0"),
    ("« ch. » suivi d'une fine insécable", HEAD + "Un texte. — *existe* [@livre, ch.\u202f19, « une phrase »]\n", "renvoi-au-livre-incomplet", "espace ordinaire"),
    # message : barre dans un code en ligne de cellule
    ("code en ligne avec barre dans une cellule", HEAD + "| Appel | État et sources |\n|---|---|\n| `x |> f()` | *existe* [@nemeton-essai] |\n", FORME, "échappée"),
]

TROISIEME_JUSTES = [
    ("insécable et fine insécable dans la prose", HEAD + "Soit 12" + NB + "%, 5" + FINE + "kg et « un mot »." + MQ + "\n"),
    ("insécable dans un bloc de code", HEAD + ANN + "```\na" + NB + "b\n```\n"),
    ("barre échappée dans un code en ligne de cellule", HEAD + "| Appel | État et sources |\n|---|---|\n| `a \\| b` | *existe* [@nemeton-essai] |\n"),
    ("adresse de courriel nue", HEAD + "Écrire à contact@example.org ici." + MQ + "\n"),
    ("adresse de courriel dans un lien mailto", HEAD + "Écrire à [nous](mailto:contact@example.org)." + MQ + "\n"),
    ("« www. » dans du code en ligne", HEAD + "Le domaine `www.example.org` existe." + MQ + "\n"),
    ("italique et gras fermés", HEAD + "Un *texte* et un **mot** et ***tout***." + MQ + "\n"),
    ("astérisque dans du code en ligne", HEAD + "Le motif `a * b` existe." + MQ + "\n"),
    ("titre sans accolades ni dièses fermants", "# 2. S\n\n## Partie C#\n\nTexte." + MQ + "\n"),
    ("légende sans marqueur", HEAD + ANN + "![Le schéma du jeton — *vu de face*](schema.svg)\n"),
]


class TroisiemeRelecture(unittest.TestCase):
    def test_chaque_texte_est_refuse_avec_sa_cause(self):
        with Arbre() as arbre:
            for nom, texte, regle, cause in TROISIEME_FAUTIFS:
                arbre.ecrire("03-c.md", texte)
                code, sortie = arbre.en_processus()
                with self.subTest(nom):
                    self.assertEqual(code, 1, sortie)
                    self.assertIn(regle, regles(sortie), sortie)
                    if cause:
                        self.assertIn(cause, sortie, sortie)

    def test_chaque_texte_juste_est_permis(self):
        with Arbre() as arbre:
            for nom, texte in TROISIEME_JUSTES:
                arbre.ecrire("03-c.md", texte)
                code, sortie = arbre.en_processus()
                with self.subTest(nom):
                    self.assertEqual(code, 0, sortie)

    def test_les_termes_se_comparent_avec_insecable_comme_espace(self):
        with Arbre() as arbre:
            arbre.ecrire("03-c.md", HEAD + "Un livre" + NB + "blanc ici et le livre" + FINE + "blanc." + MQ + "\n")
            code, sortie = arbre.en_processus()
            self.assertEqual(code, 1, sortie)
            self.assertIn(TERME, regles(sortie), sortie)


class InvarianceDuVerdict(unittest.TestCase):
    def test_un_texte_juste_reste_juste_sous_d_autres_ecritures(self):
        base = (ESSAIS / "c-nominal" / "02-boussole.md").read_text(encoding="utf-8")
        variantes = {
            "CRLF": base.replace("\n", "\r\n"),
            "NFD": unicodedata.normalize("NFD", base),
        }
        with Arbre() as arbre:
            shutil.copy(ESSAIS / "c-nominal" / "sources.json", arbre.dossier / "livre" / "sources.json")
            shutil.copy(ESSAIS / "c-nominal" / "03-mesurer.md", arbre.dossier / "livre" / "03-mesurer.md")
            for nom, texte in variantes.items():
                (arbre.dossier / "livre" / "02-a.md").write_bytes(texte.encode("utf-8"))
                r = arbre.lancer()
                with self.subTest(variante=nom):
                    self.assertEqual(r.returncode, 0, r.stdout)

    def test_sans_retour_a_la_ligne_final(self):
        with Arbre() as arbre:
            arbre.ecrire("02-a.md", BON.rstrip("\n"))
            self.assertEqual(arbre.lancer().returncode, 0)

    def test_un_fichier_vide_est_une_faute(self):
        with Arbre() as arbre:
            arbre.ecrire("03-c.md", "")
            r = arbre.lancer()
            self.assertEqual(r.returncode, 1, r.stdout)


if __name__ == "__main__":
    unittest.main()
