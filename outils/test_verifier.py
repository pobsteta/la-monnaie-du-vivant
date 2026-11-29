"""Essais d'acceptation du vérificateur (mission 002).

Le script jugé, ``outils/verifier.py``, est livré par la mission 003. Ces essais
ne le lisent pas : ils l'appellent en ligne de commande sur chaque dossier de
``outils/essais/`` et comparent ce qu'il rend au résultat attendu, écrit à la
main dans ``attendu.json``. Le contrat (ADR 0002, complément n° 1, sections G, H et I)
et ses hypothèses sont dans ``outils/essais/LISEZMOI.md``.

Lancer, depuis la racine du dépôt :

    python3 -m unittest outils/test_verifier.py
"""

import json
import os
import re
import subprocess
import sys
import unittest
from pathlib import Path

OUTILS = Path(__file__).resolve().parent
RACINE = OUTILS.parent
SCRIPT = OUTILS / "verifier.py"
ESSAIS = OUTILS / "essais"
TERMES = ESSAIS / "termes.json"
AUCUNE_EXCEPTION = ESSAIS / "aucune-exception.json"

# Les trois dernières lignes de la section G.
CONFORME = "forme vérifiée, fond non vérifié"
NON_CONFORME = re.compile(r"^forme non conforme : (\d+) (fautes?)$")
IMPOSSIBLE = re.compile(r"^vérification impossible : \S")
MOTS_INTERDITS_SI_FAUTE = "forme vérifiée"

CODES = {"conforme": 0, "fautif": 1, "impossible": 2}
PREFIXES = {"c": "conforme", "f": "fautif", "x": "impossible"}

# Les cinq états de l'ADR 0002, point 1.
ETATS = ("existe", "spécifié", "projeté", "ouvert", "abandonné")

# Les noms des fautes : ADR 0002, complément n° 1, section H.
REGLES = frozenset(
    {
        "forme-non-prevue",
        "marqueur-absent",
        "liste-melee",
        "annonce-absente",
        "etat-inconnu",
        "transition-mal-placee",
        "transitions-trop-nombreuses",
        "source-absente",
        "etats-meles",
        "tableau-sans-colonne",
        "tableau-barre-verticale",
        "cle-absente",
        "cle-hors-convention",
        "cle-en-double",
        "registre-incomplet",
        "citation-hors-marqueur",
        "renvoi-au-livre-incomplet",
        "terme-interdit",
        "exception-inexacte",
        "lien-casse",
    }
)

# Plafond PROVISOIRE (ADR 0002, point 6 ; complément, sections A et H ; fiche de
# mission 002) : mesuré à la mission 006, gelé avant la première publication.
PLAFOND_TRANSITIONS_PROVISOIRE = 2
CAS_DU_PLAFOND = ("c-deux-transitions-par-fichier", "f-trois-transitions")

# « fichier:ligne: règle: explication » (section G). Les fautes du registre et
# des exceptions nomment leur fichier sans numéro de ligne (section I).
LIGNE_DE_FAUTE = re.compile(
    r"^(?P<fichier>[^:\s][^:]*?)(?::(?P<ligne>\d+))?: (?P<regle>[a-z]+(?:-[a-z]+)+): \S"
)


def dossiers_des_cas():
    return sorted(d for d in ESSAIS.iterdir() if d.is_dir())


def lire_attendu(dossier):
    with open(dossier / "attendu.json", encoding="utf-8") as f:
        return json.load(f)


def appel_du_cas(dossier, attendu):
    """Les arguments passés au script, chemins relatifs à la racine du dépôt."""
    cas = dossier.relative_to(RACINE).as_posix()
    essais = ESSAIS.relative_to(RACINE).as_posix()
    if "appel" in attendu:
        return [a.format(cas=cas, essais=essais) for a in attendu["appel"]]
    exceptions = dossier / "exceptions.json"
    if not exceptions.exists():
        exceptions = AUCUNE_EXCEPTION
    return [
        cas,
        "--termes",
        TERMES.relative_to(RACINE).as_posix(),
        "--exceptions",
        exceptions.relative_to(RACINE).as_posix(),
    ]


def fautes_rendues(sortie):
    """Les triplets (règle, nom de fichier, ligne ou None) lus dans la sortie."""
    trouvees = []
    for ligne in sortie.splitlines():
        m = LIGNE_DE_FAUTE.match(ligne.strip())
        if m:
            numero = int(m.group("ligne")) if m.group("ligne") else None
            trouvees.append((m.group("regle"), Path(m.group("fichier")).name, numero))
    return trouvees


def convient(rendue, attendue):
    """Une faute rendue répond-elle à une faute attendue ?

    Dans l'attendu, « fichier » et « ligne » ne sont jugés que s'ils sont écrits ;
    « ligne » écrite à null exige une faute rendue sans numéro de ligne.
    """
    regle, fichier, ligne = rendue
    return (
        regle == attendue["regle"]
        and attendue.get("fichier") in (None, fichier)
        and ("ligne" not in attendue or attendue["ligne"] == ligne)
    )


class CasDuVerificateur(unittest.TestCase):
    """Un essai par dossier ; les méthodes sont ajoutées plus bas."""

    maxDiff = None

    def lancer(self, dossier, attendu):
        if not SCRIPT.is_file():
            self.fail(
                "outils/verifier.py n'existe pas encore : il est livré par la "
                "mission 003 (rouge attendu jusqu'à sa fusion)."
            )
        env = dict(os.environ, PYTHONIOENCODING="utf-8", PYTHONUTF8="1")
        return subprocess.run(
            [sys.executable, SCRIPT.relative_to(RACINE).as_posix()]
            + appel_du_cas(dossier, attendu),
            cwd=RACINE,
            env=env,
            capture_output=True,
            encoding="utf-8",
            errors="replace",
            timeout=60,
        )

    def juger(self, dossier):
        attendu = lire_attendu(dossier)
        rendu = self.lancer(dossier, attendu)
        # Tout s'écrit sur la sortie standard (section I).
        sortie = rendu.stdout
        contexte = "\n--- {} : {}\n--- sortie standard :\n{}\n--- sortie d'erreur :\n{}".format(
            dossier.name, attendu["pourquoi"], rendu.stdout, rendu.stderr
        )

        # 1. Le code de retour (section G).
        self.assertEqual(rendu.returncode, attendu["code"], "code de retour" + contexte)

        # 2. La dernière ligne (section G).
        lignes = [l.strip() for l in rendu.stdout.splitlines() if l.strip()]
        self.assertTrue(lignes, "sortie standard vide : dernière ligne absente" + contexte)
        derniere = lignes[-1]
        rendues = fautes_rendues(sortie)
        regles_rendues = {regle for regle, _, _ in rendues}
        self.assertLessEqual(
            regles_rendues, REGLES, "règle hors de la section H" + contexte
        )

        if attendu["verdict"] == "conforme":
            self.assertEqual(derniere, CONFORME, "dernière ligne" + contexte)
            self.assertEqual(rendues, [], "aucune faute n'est attendue" + contexte)
            return

        if attendu["verdict"] == "impossible":
            self.assertRegex(derniere, IMPOSSIBLE, "dernière ligne" + contexte)
            self.assertEqual(rendues, [], "aucune règle n'est jugée" + contexte)
            self.assertNotIn(CONFORME, sortie, contexte)
            return

        # Dossier fautif.
        m = NON_CONFORME.match(derniere)
        self.assertTrue(m, "dernière ligne : « forme non conforme : N fautes »" + contexte)
        self.assertNotIn(
            MOTS_INTERDITS_SI_FAUTE, sortie, "jamais les mots « forme vérifiée »" + contexte
        )
        self.assertEqual(
            int(m.group(1)), len(rendues), "N est le nombre de lignes de faute" + contexte
        )
        self.assertEqual(
            m.group(2),
            "faute" if len(rendues) == 1 else "fautes",
            "la dernière ligne s'accorde : « 1 faute », « N fautes »" + contexte,
        )

        # 3. Les fautes : règle, fichier, ligne.
        tolerees = set(attendu.get("tolerees", []))
        jugees = [r for r in rendues if r[0] not in tolerees]
        for rendue in jugees:
            self.assertTrue(
                any(convient(rendue, a) for a in attendu["violations"]),
                "faute inattendue : {}".format(rendue) + contexte,
            )
        for a in attendu["violations"]:
            self.assertTrue(
                any(convient(rendue, a) for rendue in jugees),
                "faute attendue et non dite : {}".format(a) + contexte,
            )


def _fabriquer(dossier):
    def essai(self):
        self.juger(dossier)

    essai.__doc__ = dossier.name
    return essai


for _dossier in dossiers_des_cas():
    setattr(
        CasDuVerificateur,
        "test_" + re.sub(r"\W", "_", _dossier.name),
        _fabriquer(_dossier),
    )


class CoherenceDesCas(unittest.TestCase):
    """Les cas eux-mêmes : complets, bien formés, et couvrant chaque règle.

    Ces essais ne dépendent pas du script ; ils gardent les cas d'essai.
    """

    def test_les_fichiers_partages_existent_et_sont_bien_formes(self):
        with open(TERMES, encoding="utf-8") as f:
            termes = json.load(f)
        for entree in termes:
            with self.subTest(terme=entree.get("terme")):
                self.assertLessEqual(
                    {"terme", "refusees", "casse", "mot_entier"}, set(entree)
                )
                self.assertLessEqual(
                    set(entree), {"terme", "refusees", "casse", "mot_entier", "permises"}
                )
        with open(AUCUNE_EXCEPTION, encoding="utf-8") as f:
            self.assertEqual(json.load(f), [])

    def test_chaque_attendu_est_bien_forme(self):
        cas = dossiers_des_cas()
        self.assertTrue(cas, "aucun cas d'essai")
        for dossier in cas:
            with self.subTest(cas=dossier.name):
                attendu = lire_attendu(dossier)
                verdict = PREFIXES[dossier.name[0]]
                self.assertEqual(attendu["verdict"], verdict)
                self.assertEqual(attendu["code"], CODES[verdict])
                self.assertTrue(attendu["pourquoi"].strip())
                self.assertTrue(attendu["juge"])
                self.assertLessEqual(set(attendu.get("tolerees", [])), REGLES)
                if verdict != "fautif":
                    self.assertEqual(attendu["violations"], [])
                else:
                    self.assertNotIn("regles_jugees", attendu, "plus de cas jugé sur le code seul")
                    self.assertTrue(attendu["violations"])
                if attendu.get("tolerees"):
                    self.assertIn("FLOU", attendu["pourquoi"])
                for v in attendu["violations"]:
                    self.assertIn(v["regle"], REGLES)
                    if "fichier" in v:
                        trouves = list(dossier.rglob(v["fichier"]))
                        self.assertEqual(len(trouves), 1, v["fichier"])
                        if v.get("ligne") is not None:
                            with open(trouves[0], encoding="utf-8") as f:
                                self.assertLessEqual(v["ligne"], len(f.read().split("\n")))
                if verdict != "impossible":
                    self.assertTrue(list(dossier.glob("*.md")), "aucun fichier Markdown")
                    with open(dossier / "sources.json", encoding="utf-8") as f:
                        self.assertIsInstance(json.load(f), list)
                    if (dossier / "exceptions.json").exists():
                        with open(dossier / "exceptions.json", encoding="utf-8") as f:
                            for exception in json.load(f):
                                self.assertEqual(
                                    set(exception), {"fichier", "expression", "occurrences"}
                                )

    def test_chaque_regle_a_un_cas_fautif_qui_la_nomme(self):
        couvertes = set()
        for dossier in dossiers_des_cas():
            couvertes |= {v["regle"] for v in lire_attendu(dossier)["violations"]}
        self.assertEqual(couvertes, set(REGLES))

    def test_les_trois_codes_de_retour_ont_des_cas(self):
        verdicts = {lire_attendu(d)["verdict"] for d in dossiers_des_cas()}
        self.assertEqual(verdicts, set(CODES))

    def test_les_cinq_etats_valides_figurent_dans_un_cas_conforme(self):
        texte = ""
        for dossier in dossiers_des_cas():
            if dossier.name.startswith("c-"):
                texte += "".join(p.read_text(encoding="utf-8") for p in dossier.glob("*.md"))
        for etat in ETATS:
            with self.subTest(etat=etat):
                self.assertIn("— *{}* [@".format(etat), texte)

    def test_chaque_cas_figure_dans_la_table_de_couverture(self):
        lisezmoi = (ESSAIS / "LISEZMOI.md").read_text(encoding="utf-8")
        cites = set(re.findall(r"`([cfx]-[a-z0-9-]+)`", lisezmoi))
        noms = {d.name for d in dossiers_des_cas()}
        self.assertEqual(noms - cites, set(), "cas absents de la table de couverture")
        self.assertEqual(cites - noms, set(), "la table cite des cas qui n'existent pas")

    def test_le_plafond_des_transitions_est_marque_provisoire(self):
        self.assertEqual(PLAFOND_TRANSITIONS_PROVISOIRE, 2)
        for nom in CAS_DU_PLAFOND:
            with self.subTest(cas=nom):
                attendu = lire_attendu(ESSAIS / nom)
                self.assertIn("provisoire", attendu.get("provisoire", ""))
                plus_haut = max(
                    p.read_text(encoding="utf-8").count("— *transition*")
                    for p in (ESSAIS / nom).glob("*.md")
                )
                self.assertEqual(
                    plus_haut,
                    PLAFOND_TRANSITIONS_PROVISOIRE + (1 if nom.startswith("f") else 0),
                )


if __name__ == "__main__":
    unittest.main()
