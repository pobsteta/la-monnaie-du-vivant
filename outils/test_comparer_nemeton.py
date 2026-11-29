#!/usr/bin/env python3
"""Essais de outils/comparer_nemeton.py (mission 004, ADR 0003).

Depuis la racine du dépôt :

    python3 -m unittest outils/test_comparer_nemeton.py -v

Trois sortes d'essais :
- sans rien : tri des étiquettes, décisions sur le signalement, référence ;
- avec git, sans réseau : un petit dépôt fabriqué dans un dossier temporaire ;
- avec le réseau (classe EssaisReseau) : le vrai dépôt pobsteta/nemeton, lu
  seulement. Ils se sautent d'eux-mêmes si le réseau ou GitHub ne répond pas.

Aucun essai n'écrit sur GitHub : l'outil gh est remplacé par un faux.
"""

import contextlib
import datetime
import io
import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import comparer_nemeton as cn  # noqa: E402

DEPOT_REEL = "https://github.com/pobsteta/nemeton"
CINQ = [
    "R/indicator-config.R",
    "R/indicators-core.R",
    "R/ndp.R",
    "R/normalization.R",
    "R/family-system.R",
]
JOUR = datetime.date(2026, 11, 30)


class EssaisEtiquettes(unittest.TestCase):
    def test_le_tri_ecarte_9000_et_preversions(self):
        noms = ["v2026.11.9", "v2026.11.49", "v2026.11.49.9000", "v2026.12.0-rc1",
                "v0.1.0-rc2", "v2026.11.10", "v0.15.1"]
        publiees, ecartees, inattendues = cn.classer_etiquettes(noms)
        self.assertEqual(publiees, ["v0.15.1", "v2026.11.9", "v2026.11.10", "v2026.11.49"])
        self.assertEqual(sorted(ecartees), ["v0.1.0-rc2", "v2026.11.49.9000", "v2026.12.0-rc1"])
        self.assertEqual(inattendues, [])
        self.assertEqual(cn.derniere_publiee(noms), "v2026.11.49")

    def test_le_tri_est_numerique_pas_alphabetique(self):
        self.assertEqual(cn.derniere_publiee(["v2026.11.9", "v2026.11.10", "v2026.2.99"]), "v2026.11.10")

    def test_une_9000_plus_recente_n_est_jamais_retenue(self):
        self.assertEqual(cn.derniere_publiee(["v1.0.0", "v9.9.9.9000", "v9.9.9-beta"]), "v1.0.0")

    def test_un_format_inattendu_est_une_panne(self):
        for noms in (["v1.0.0", "2027.1.0"], ["v1.0.0", "v1.2"], ["v1.0.0", "v1.2.3.4"], ["v1.0.0", "essai"]):
            with self.assertRaises(cn.Panne):
                cn.derniere_publiee(noms)

    def test_aucune_etiquette_publiee_est_une_panne(self):
        for noms in ([], ["v1.0.0.9000", "v1.0.0-rc1"]):
            with self.assertRaises(cn.Panne):
                cn.derniere_publiee(noms)


class EssaisReference(unittest.TestCase):
    def test_la_reference_livree_est_complete(self):
        reference = cn.lire_reference(cn.REFERENCE)
        self.assertEqual(reference["depot"], DEPOT_REEL)
        self.assertEqual(reference["etiquette"], "v2026.11.49")
        self.assertEqual(reference["commit"], "7e272f189e465cf976bfae5ea5866ede987fd51c")
        self.assertEqual(sorted(reference["fichiers"]), sorted(CINQ))
        for empreinte in reference["fichiers"].values():
            self.assertRegex(empreinte, r"^[0-9a-f]{64}$")
        self.assertRegex(reference["date_controle"], r"^\d{4}-\d{2}-\d{2}$")
        self.assertEqual(reference["vus_sans_effet"], [])
        self.assertNotRegex(reference["etiquette"], r"9000|-")

    def test_une_reference_illisible_ou_incomplete_rend_le_code_de_panne(self):
        with tempfile.TemporaryDirectory() as d:
            absent = os.path.join(d, "absent.json")
            self.assertEqual(cn.controler(absent, jour=JOUR)[0].code, cn.PANNE)
            for contenu in ("{pas du json", "{}", '{"depot": "x", "etiquette": "v1.0.0"}'):
                chemin = os.path.join(d, "r.json")
                with open(chemin, "w", encoding="utf-8") as f:
                    f.write(contenu)
                self.assertEqual(cn.controler(chemin, jour=JOUR)[0].code, cn.PANNE)


def _signalement(etat, titre, corps="ancien corps", numero=7):
    return {"number": numero, "state": etat, "title": titre, "body": corps}


class EssaisSignalement(unittest.TestCase):
    """Les deux décisions de Pascal du 29/11/2026, sans toucher à GitHub."""

    a_jour = cn.Resultat(cn.A_JOUR, "À jour : nemeton v2 est la dernière version publiée", "c0")
    ecart = cn.Resultat(cn.ECART, "nemeton v2 : 1 fichier surveillé sur 5 a changé depuis v1", "c1")
    panne = cn.Resultat(cn.PANNE, cn.TITRE_PANNE + "30/11/2026", "c2")

    def gestes(self, resultat, signalement):
        return [g[0] for g in cn.decider(resultat, signalement)]

    def test_a_jour_sans_signalement_ne_fait_rien(self):
        self.assertEqual(cn.decider(self.a_jour, None), [])
        self.assertEqual(cn.decider(self.a_jour, _signalement("CLOSED", self.ecart.titre)), [])

    def test_ecart_sans_signalement_en_ouvre_un(self):
        self.assertEqual(cn.decider(self.ecart, None), [("creer", self.ecart.titre, "c1")])

    def test_ecart_deja_signale_met_a_jour_sans_bruit(self):
        ouvert = _signalement("OPEN", self.ecart.titre)
        self.assertEqual(cn.decider(self.ecart, ouvert), [("editer", self.ecart.titre, "c1")])

    def test_nouvelle_version_met_a_jour_et_previent(self):
        ouvert = _signalement("OPEN", "nemeton v1.5 : autre titre")
        self.assertEqual(self.gestes(self.ecart, ouvert), ["editer", "commenter"])

    def test_ferme_a_la_main_se_rouvre_tant_que_l_ecart_existe(self):
        ferme = _signalement("CLOSED", self.ecart.titre)
        self.assertEqual(self.gestes(self.ecart, ferme), ["rouvrir", "editer", "commenter"])

    def test_a_jour_ferme_le_signalement_ouvert(self):
        for titre in (self.ecart.titre, self.panne.titre):
            self.assertEqual(self.gestes(self.a_jour, _signalement("OPEN", titre)), ["fermer"])

    def test_panne_sans_signalement_ouvre_sous_le_titre_de_panne(self):
        (geste,) = cn.decider(self.panne, None)
        self.assertEqual(geste[0], "creer")
        self.assertTrue(geste[1].startswith("contrôle en panne depuis le "))

    def test_panne_sur_un_ecart_ouvert_change_le_titre_et_garde_l_ecart(self):
        ouvert = _signalement("OPEN", self.ecart.titre, "corps de l'écart")
        editer, commenter = cn.decider(self.panne, ouvert)
        self.assertEqual(editer[1], self.panne.titre)
        self.assertIn("corps de l'écart", editer[2])
        self.assertIn(self.ecart.titre, editer[2])
        self.assertEqual(commenter[0], "commenter")

    def test_panne_qui_dure_garde_sa_date_de_debut_et_ne_fait_pas_de_bruit(self):
        premier = cn.decider(self.panne, _signalement("OPEN", self.ecart.titre, "corps de l'écart"))[0]
        lendemain = cn.Resultat(cn.PANNE, cn.TITRE_PANNE + "01/12/2026", "c3")
        gestes = cn.decider(lendemain, _signalement("OPEN", premier[1], premier[2]))
        self.assertEqual(len(gestes), 1)
        self.assertEqual(gestes[0][1], cn.TITRE_PANNE + "30/11/2026")
        self.assertTrue(gestes[0][2].startswith("c3"))
        self.assertEqual(gestes[0][2].count("corps de l'écart"), 1)

    def test_panne_sur_un_signalement_ferme_le_rouvre(self):
        self.assertEqual(self.gestes(self.panne, _signalement("CLOSED", self.ecart.titre)),
                         ["rouvrir", "editer", "commenter"])

    def test_apres_la_panne_l_ecart_reprend_son_titre(self):
        ouvert = _signalement("OPEN", self.panne.titre)
        editer = cn.decider(self.ecart, ouvert)[0]
        self.assertEqual(editer[:2], ("editer", self.ecart.titre))

    def test_un_seul_signalement_l_ouvert_d_abord_sinon_le_plus_recent(self):
        self.assertIsNone(cn.choisir_signalement([]))
        liste = [_signalement("CLOSED", "a", numero=9), _signalement("OPEN", "b", numero=3)]
        self.assertEqual(cn.choisir_signalement(liste)["number"], 3)
        liste = [_signalement("CLOSED", "a", numero=9), _signalement("CLOSED", "b", numero=3)]
        self.assertEqual(cn.choisir_signalement(liste)["number"], 9)

    def test_signaler_appelle_gh_sans_jamais_creer_deux_signalements(self):
        appels = []

        def faux_gh(liste):
            def gh(args, entree=None):
                appels.append(args)
                return json.dumps(liste) if args[:2] == ["issue", "list"] else ""
            return gh

        cn.signaler(self.ecart, faux_gh([]))
        self.assertEqual([a[:2] for a in appels],
                         [["issue", "list"], ["label", "create"], ["issue", "create"]])
        self.assertIn(cn.ETIQUETTE_GITHUB, appels[0])
        self.assertIn(cn.ETIQUETTE_GITHUB, appels[2])
        del appels[:]
        cn.signaler(self.ecart, faux_gh([_signalement("CLOSED", self.ecart.titre)]))
        self.assertEqual([a[:2] for a in appels],
                         [["issue", "list"], ["issue", "reopen"], ["issue", "edit"], ["issue", "comment"]])
        self.assertTrue(all(a[2] == "7" for a in appels[1:]))


def _git(dossier, *args):
    subprocess.run(["git", "-c", "user.name=essai", "-c", "user.email=essai@example.invalid",
                    "-c", "commit.gpgsign=false", "-c", "tag.gpgsign=false"] + list(args),
                   cwd=dossier, check=True, capture_output=True)


@unittest.skipUnless(shutil.which("git"), "git absent : essais sur dépôt fabriqué sautés")
class EssaisDepotFabrique(unittest.TestCase):
    """Bout en bout, sans réseau : un dépôt local qui imite le paquet."""

    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.mkdtemp(prefix="essai-nemeton-")
        cls.depot = os.path.join(cls.tmp, "paquet")
        os.makedirs(os.path.join(cls.depot, "R"))
        _git(cls.depot, "init", "-q", ".")
        cls.ecrire({f: "contenu 1\n" for f in CINQ + ["NEWS.md", "R/autre.R"]})
        cls.valider("v1.0.0")
        cls.ecrire({"R/autre.R": "contenu 2\n"})  # fichier non surveillé
        cls.valider("v1.0.1")
        cls.ecrire({"R/ndp.R": "contenu 2\n", "NEWS.md": "contenu 1\n# 1.0.2\n\n* P4 ajouté\n"})
        _git(cls.depot, "rm", "-q", "R/normalization.R")
        cls.valider("v1.0.2", annotee=True)
        cls.ecrire({"R/family-system.R": "en cours\n"})
        cls.valider("v1.0.2.9000")
        cls.valider("v1.1.0-rc1")

    @classmethod
    def tearDownClass(cls):
        shutil.rmtree(cls.tmp, ignore_errors=True)

    @classmethod
    def ecrire(cls, contenus):
        for chemin, texte in contenus.items():
            with open(os.path.join(cls.depot, chemin), "w", encoding="utf-8") as f:
                f.write(texte)

    @classmethod
    def valider(cls, etiquette, annotee=False):
        _git(cls.depot, "add", "-A")
        _git(cls.depot, "commit", "-q", "--allow-empty", "-m", etiquette)
        _git(cls.depot, "tag", *(["-a", "-m", etiquette] if annotee else []), etiquette)

    def reference(self, etiquette):
        commit, fichiers = cn.relever(self.depot, etiquette, CINQ, tentatives=1)
        chemin = os.path.join(self.tmp, "reference-%s-%s.json" % (etiquette, self.id().split(".")[-1]))
        with open(chemin, "w", encoding="utf-8") as f:
            json.dump({"depot": self.depot, "etiquette": etiquette, "commit": commit,
                       "fichiers": fichiers, "vus_sans_effet": []}, f)
        return chemin

    def controler(self, chemin, **options):
        return cn.controler(chemin, tentatives=1, pause=0, jour=JOUR, **options)

    def test_les_etiquettes_annotees_sont_lues_une_fois(self):
        noms = cn.lister_etiquettes(self.depot, tentatives=1)
        self.assertEqual(noms, ["v1.0.0", "v1.0.1", "v1.0.2", "v1.0.2.9000", "v1.1.0-rc1"])
        self.assertEqual(cn.derniere_publiee(noms), "v1.0.2")

    def test_une_etiquette_contre_elle_meme_ne_signale_rien(self):
        resultat, _ = self.controler(self.reference("v1.0.2"))
        self.assertEqual(resultat.code, cn.A_JOUR)
        self.assertIn("v1.0.2", resultat.titre)

    def test_une_version_qui_ne_touche_pas_les_fichiers_surveilles_ne_signale_rien(self):
        resultat, _ = self.controler(self.reference("v1.0.0"), etiquette="v1.0.1")
        self.assertEqual(resultat.code, cn.A_JOUR)

    def test_ecart_fichier_change_et_fichier_disparu(self):
        resultat, releve = self.controler(self.reference("v1.0.0"))
        self.assertEqual(resultat.code, cn.ECART)
        self.assertEqual(resultat.titre,
                         "nemeton v1.0.2 : 2 fichiers surveillés sur 5 ont changé depuis v1.0.0")
        self.assertIn("| `R/ndp.R` | **changé** | +1 −1 |", resultat.corps)
        self.assertIn("| `R/normalization.R` | **absent** (supprimé ou renommé) |", resultat.corps)
        self.assertIn("| `R/family-system.R` | inchangé |", resultat.corps)
        self.assertIn("* P4 ajouté", resultat.corps)
        self.assertNotIn("en cours", resultat.corps)  # la .9000 n'est jamais lue
        self.assertIsNone(releve["fichiers"]["R/normalization.R"])

    def test_vu_sans_effet_s_inscrit_et_le_controle_repasse(self):
        chemin = self.reference("v1.0.0")
        with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
            code = cn.main(["--reference", chemin, "--vu", "P4 hors du champ de la section"])
        self.assertEqual(code, cn.ECART)
        reference = cn.lire_reference(chemin)
        self.assertEqual(reference["etiquette"], "v1.0.0")  # la version citée ne bouge pas
        (vu,) = reference["vus_sans_effet"]
        self.assertEqual(vu["etiquette"], "v1.0.2")
        self.assertEqual(vu["note"], "P4 hors du champ de la section")
        self.assertRegex(vu["date"], r"^\d{4}-\d{2}-\d{2}$")
        resultat, _ = self.controler(chemin)
        self.assertEqual(resultat.code, cn.A_JOUR)
        self.assertIn("sans effet", resultat.corps)

    def test_vu_sans_ecart_n_inscrit_rien(self):
        chemin = self.reference("v1.0.2")
        with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
            self.assertEqual(cn.main(["--reference", chemin, "--vu", "rien"]), cn.A_JOUR)
        self.assertEqual(cn.lire_reference(chemin)["vus_sans_effet"], [])

    def test_panne_simulee_depot_injoignable(self):
        chemin = self.reference("v1.0.0")
        resultat, releve = self.controler(chemin, depot=os.path.join(self.tmp, "nulle-part"))
        self.assertEqual(resultat.code, cn.PANNE)
        self.assertEqual(resultat.titre, "contrôle en panne depuis le 30/11/2026")
        self.assertIn("Cause :", resultat.corps)
        self.assertIsNone(releve)

    def test_panne_simulee_par_la_ligne_de_commande(self):
        chemin = self.reference("v1.0.0")
        sortie = io.StringIO()
        with contextlib.redirect_stdout(sortie):
            code = cn.main(["--reference", chemin, "--etiquette", "v9.9.9"])
        self.assertEqual(code, 2)
        self.assertIn("contrôle en panne depuis le ", sortie.getvalue())

    def test_panne_simulee_format_d_etiquette_inattendu(self):
        _git(self.depot, "tag", "essai-format")
        try:
            resultat, _ = self.controler(self.reference("v1.0.0"))
        finally:
            _git(self.depot, "tag", "-d", "essai-format")
        self.assertEqual(resultat.code, cn.PANNE)
        self.assertIn("essai-format", resultat.corps)

    def test_les_codes_de_retour_sont_distincts(self):
        self.assertEqual(len({cn.A_JOUR, cn.ECART, cn.PANNE, cn.IMPOSSIBLE}), 4)
        with contextlib.redirect_stderr(io.StringIO()), self.assertRaises(SystemExit) as sortie:
            cn.main(["--option-inconnue"])
        self.assertEqual(sortie.exception.code, cn.IMPOSSIBLE)


def _reseau():
    if not shutil.which("git"):
        return False
    try:
        cn.lister_etiquettes(DEPOT_REEL, tentatives=1)
    except cn.Panne:
        return False
    return True


class EssaisReseau(unittest.TestCase):
    """ESSAIS AVEC RÉSEAU : lisent le vrai dépôt pobsteta/nemeton (lecture seule)."""

    @classmethod
    def setUpClass(cls):
        if not _reseau():
            raise unittest.SkipTest("réseau ou GitHub injoignable : essais sur le vrai dépôt sautés")
        cls.tmp = tempfile.mkdtemp(prefix="essai-nemeton-")

    @classmethod
    def tearDownClass(cls):
        shutil.rmtree(cls.tmp, ignore_errors=True)

    def test_v2026_11_47_contre_v2026_11_49_signale_un_ecart(self):
        commit, fichiers = cn.relever(DEPOT_REEL, "v2026.11.47", CINQ)
        chemin = os.path.join(self.tmp, "reference-47.json")
        with open(chemin, "w", encoding="utf-8") as f:
            json.dump({"depot": DEPOT_REEL, "etiquette": "v2026.11.47", "commit": commit,
                       "fichiers": fichiers}, f)
        resultat, _ = cn.controler(chemin, etiquette="v2026.11.49")
        self.assertEqual(resultat.code, cn.ECART)
        self.assertEqual(resultat.titre,
                         "nemeton v2026.11.49 : 3 fichiers surveillés sur 5 ont changé depuis v2026.11.47")
        for f in ("R/indicator-config.R", "R/indicators-core.R", "R/normalization.R"):
            self.assertIn("| `%s` | **changé** |" % f, resultat.corps)
        for f in ("R/ndp.R", "R/family-system.R"):
            self.assertIn("| `%s` | inchangé |" % f, resultat.corps)
        self.assertIn("https://github.com/pobsteta/nemeton/compare/v2026.11.47...v2026.11.49",
                      resultat.corps)
        self.assertIn("P4", resultat.corps)
        self.assertLess(len(resultat.texte()), 65536)  # limite d'un signalement GitHub

    def test_v2026_11_49_contre_elle_meme_ne_signale_rien(self):
        resultat, releve = cn.controler(cn.REFERENCE, etiquette="v2026.11.49")
        self.assertEqual(resultat.code, cn.A_JOUR)
        reference = cn.lire_reference(cn.REFERENCE)
        self.assertEqual(releve["commit"], reference["commit"])
        self.assertEqual(releve["fichiers"], reference["fichiers"])

    def test_la_derniere_etiquette_du_vrai_depot_est_une_version_publiee(self):
        derniere = cn.derniere_publiee(cn.lister_etiquettes(DEPOT_REEL))
        self.assertRegex(derniere, r"^v\d+\.\d+\.\d+$")


if __name__ == "__main__":
    unittest.main()
