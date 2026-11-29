"""Essais d'acceptation du vérificateur (mission 002).

Le script jugé, ``outils/verifier.py``, est livré par la mission 003. Ces essais
ne le lisent pas : ils l'appellent en ligne de commande sur chaque dossier de
``outils/essais/`` et comparent ce qu'il rend au résultat attendu, écrit à la
main dans ``attendu.json``. Le contrat supposé est dans ``outils/essais/LISEZMOI.md``.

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

MESSAGE_FINAL = "forme vérifiée, fond non vérifié"

# Les cinq états de l'ADR 0002, point 1.
ETATS = ("existe", "spécifié", "projeté", "ouvert", "abandonné")

# Les noms de règles du contrat (outils/essais/LISEZMOI.md).
REGLES = frozenset(
    {
        "marqueur-absent",
        "etat-inconnu",
        "source-absente",
        "etats-meles",
        "cle-absente",
        "cle-hors-convention",
        "tableau-sans-colonne",
        "tableau-barre-verticale",
        "terme-interdit",
        "exception-inexacte",
        "lien-casse",
        "transitions-trop-nombreuses",
    }
)

# Plafond PROVISOIRE (ADR 0002, point 6 ; fiche de mission 002) : mesuré à la
# mission 006, gelé avant la première publication.
PLAFOND_TRANSITIONS_PROVISOIRE = 2
CAS_DU_PLAFOND = ("c07-deux-transitions-par-section", "f21-trois-transitions")

# « <fichier>:<ligne>: <règle>: … » ou « <fichier>: <règle>: … »
LIGNE_DE_VIOLATION = re.compile(
    r"^(?P<fichier>[^:\s][^:]*?)(?::(?P<ligne>\d+))?: (?P<regle>[a-z]+(?:-[a-z]+)+): "
)


def dossiers_des_cas():
    return sorted(d for d in ESSAIS.iterdir() if d.is_dir())


def lire_attendu(dossier):
    with open(dossier / "attendu.json", encoding="utf-8") as f:
        return json.load(f)


def violations_rendues(sortie):
    """Les couples (règle, nom de fichier) lus dans la sortie du script."""
    trouvees = set()
    for ligne in sortie.splitlines():
        m = LIGNE_DE_VIOLATION.match(ligne.strip())
        if m:
            trouvees.add((m.group("regle"), Path(m.group("fichier")).name))
    return trouvees


class CasDuVerificateur(unittest.TestCase):
    """Un essai par dossier ; les méthodes sont ajoutées plus bas."""

    maxDiff = None

    def lancer(self, dossier):
        if not SCRIPT.is_file():
            self.fail(
                "outils/verifier.py n'existe pas encore : il est livré par la "
                "mission 003 (rouge attendu jusqu'à sa fusion)."
            )
        env = dict(os.environ, PYTHONIOENCODING="utf-8", PYTHONUTF8="1")
        return subprocess.run(
            [sys.executable, str(SCRIPT.relative_to(RACINE)), str(dossier.relative_to(RACINE))],
            cwd=RACINE,
            env=env,
            capture_output=True,
            encoding="utf-8",
            errors="replace",
            timeout=60,
        )

    def juger(self, dossier):
        attendu = lire_attendu(dossier)
        rendu = self.lancer(dossier)
        sortie = rendu.stdout + "\n" + rendu.stderr
        contexte = "\n--- {} : {}\n--- sortie du script :\n{}".format(
            dossier.name, attendu["pourquoi"], sortie
        )

        self.assertEqual(rendu.returncode, attendu["code"], "code de retour" + contexte)

        trouvees = violations_rendues(sortie)
        regles_trouvees = {regle for regle, _ in trouvees}
        self.assertLessEqual(
            regles_trouvees, REGLES, "règle hors du contrat (LISEZMOI.md)" + contexte
        )
        regles_attendues = {v["regle"] for v in attendu["violations"]}
        self.assertEqual(regles_trouvees, regles_attendues, "règles nommées" + contexte)
        for v in attendu["violations"]:
            self.assertIn(
                (v["regle"], v["fichier"]),
                trouvees,
                "la règle doit être nommée avec son fichier" + contexte,
            )

        if attendu["verdict"] == "conforme":
            lignes = [l for l in rendu.stdout.splitlines() if l.strip()]
            self.assertTrue(lignes, "aucune sortie : message final absent" + contexte)
            self.assertIn(MESSAGE_FINAL, lignes[-1], "message final" + contexte)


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
    """Les cas eux-mêmes : complets, autonomes, et couvrant chaque règle.

    Ces essais ne dépendent pas du script ; ils gardent les cas d'essai.
    """

    def test_chaque_cas_est_autonome_et_son_attendu_est_bien_forme(self):
        cas = dossiers_des_cas()
        self.assertTrue(cas, "aucun cas d'essai")
        for dossier in cas:
            with self.subTest(cas=dossier.name):
                self.assertTrue(list(dossier.glob("*.md")), "aucun fichier Markdown")
                with open(dossier / "sources.json", encoding="utf-8") as f:
                    registre = json.load(f)
                self.assertIsInstance(registre, list)
                for entree in registre:
                    self.assertIn("id", entree)
                    self.assertIn("type", entree)
                if (dossier / "exceptions.json").exists():
                    with open(dossier / "exceptions.json", encoding="utf-8") as f:
                        for exception in json.load(f):
                            self.assertEqual(
                                set(exception), {"fichier", "expression", "occurrences"}
                            )
                            self.assertTrue((dossier / exception["fichier"]).is_file())
                attendu = lire_attendu(dossier)
                self.assertTrue(attendu["pourquoi"].strip())
                fautif = dossier.name.startswith("f")
                self.assertEqual(attendu["verdict"], "fautif" if fautif else "conforme")
                self.assertEqual(attendu["code"], 1 if fautif else 0)
                self.assertEqual(bool(attendu["violations"]), fautif)
                for v in attendu["violations"]:
                    self.assertIn(v["regle"], REGLES)
                    self.assertTrue((dossier / v["fichier"]).is_file())

    def test_chaque_regle_a_un_cas_fautif(self):
        couvertes = set()
        for dossier in dossiers_des_cas():
            couvertes |= {v["regle"] for v in lire_attendu(dossier)["violations"]}
        self.assertEqual(couvertes, set(REGLES))

    def test_les_cinq_etats_valides_figurent_dans_un_cas_conforme(self):
        texte = ""
        for dossier in dossiers_des_cas():
            if lire_attendu(dossier)["verdict"] == "conforme":
                texte += "".join(p.read_text(encoding="utf-8") for p in dossier.glob("*.md"))
        for etat in ETATS:
            with self.subTest(etat=etat):
                self.assertIn("— *{}* [@".format(etat), texte)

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
