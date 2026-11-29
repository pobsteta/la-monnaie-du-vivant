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
            code = verifier.main([str(self.dossier / "livre"), "--termes", str(OUTILS / "termes.json"),
                                  "--exceptions", str(OUTILS / "exceptions.json")])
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
                        code = verifier.main([str(arbre.dossier / "livre"), "--termes", str(OUTILS / "termes.json")])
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

    def test_exceptions_json_est_une_liste_vide(self):
        self.assertEqual(json.loads((OUTILS / "exceptions.json").read_text(encoding="utf-8")), [])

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
            for texte in ("$x$", "<b>x</b>", "http://x.org", "[a](absent.md)", "&amp;", "\\*x\\*", "a\tb"):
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
    ("souligné dans la courte citation du livre",
     "# 2. S\n\nUn texte. — *existe* [@livre, ch. 19, « une _phrase_d'essai »]\n",
     "renvoi-au-livre-incomplet"),
    ("souligné entre le chapitre et la citation du livre",
     "# 2. S\n\nUn texte. — *existe* [@livre, ch. 19 §_x_3, « une phrase »]\n",
     "renvoi-au-livre-incomplet"),
    ("souligné dans le localisateur d'une autre source",
     "# 2. S\n\nUn texte. — *existe* [@texte-essai, « une _phrase_d'essai »]\n",
     "marqueur-absent"),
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
