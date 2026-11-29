#!/usr/bin/env python3
"""Essais de outils/comparer_nemeton.py (mission 004, ADR 0003).

Depuis la racine du dépôt :

    python3 -m unittest outils/test_comparer_nemeton.py -v

Trois sortes d'essais :
- sans rien : tri des étiquettes, référence, décisions sur le signalement ;
- avec git, SANS RÉSEAU : de petits dépôts fabriqués dans un dossier temporaire
  (classe EssaisDepotFabrique) ; ils couvrent « écart », « à jour » et « panne » ;
- AVEC RÉSEAU (classe EssaisReseau) : le vrai dépôt pobsteta/nemeton, lu
  seulement. Sans réseau ils se sautent, et le disent sur la sortie.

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
from unittest import mock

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
E64 = "0" * 64


def lancer(*arguments):
    """Lance la ligne de commande ; rend (code, sortie standard, sortie d'erreur)."""
    sortie, erreur = io.StringIO(), io.StringIO()
    with contextlib.redirect_stdout(sortie), contextlib.redirect_stderr(erreur), \
            mock.patch.object(cn.time, "sleep"):
        try:
            code = cn.main(list(arguments))
        except SystemExit as fin:
            code = fin.code
    return code, sortie.getvalue(), erreur.getvalue()


# --- étiquettes -----------------------------------------------------------------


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
        for nom in ("2027.1.0", "V1.2.3", "v1.2", "v1.2.3.4", "v1.2.3.8999", "v1.2.3.90000",
                    "essai", "v1.2.3a", "v1.2.3+build", "nemeton-v1.2.3",
                    "v1.2.3\n", "v1.2.3.9000\n", "v1.2.3-rc1\n"):  # \Z, pas $
            with self.subTest(nom=nom), self.assertRaises(cn.Panne):
                cn.derniere_publiee(["v1.0.0", nom])

    def test_aucune_etiquette_publiee_est_une_panne(self):
        for noms in ([], {}, ["v1.0.0.9000", "v1.0.0-rc1"]):
            with self.assertRaises(cn.Panne):
                cn.derniere_publiee(noms)

    def test_i3_la_plus_recente_n_est_pas_la_plus_grande_c_est_une_panne(self):
        # le paquet repart à v1.0.0 après v2026.11.49 : le plus grand numéro ment
        with self.assertRaises(cn.Panne) as panne:
            cn.derniere_publiee({"v2026.11.49": 1000, "v1.0.0": 2000})
        self.assertIn("le schéma de version a peut-être changé", str(panne.exception))
        self.assertIn("v1.0.0", str(panne.exception))

    def test_i3_la_plus_grande_est_la_plus_recente_ou_du_meme_instant(self):
        self.assertEqual(cn.derniere_publiee({"v1.0.0": 1000, "v1.0.1": 2000}), "v1.0.1")
        self.assertEqual(cn.derniere_publiee({"v1.0.0": 1000, "v1.0.1": 1000}), "v1.0.1")
        # une préversion ou une .9000 plus récente ne compte pas
        self.assertEqual(
            cn.derniere_publiee({"v1.0.1": 1000, "v1.0.1.9000": 3000, "v1.1.0-rc1": 3000}), "v1.0.1")


# --- référence ------------------------------------------------------------------


def _reference(**changements):
    reference = {"depot": "x", "etiquette": "v1.0.0", "commit": "c",
                 "fichiers": {"R/a.R": E64, "R/b.R": E64}, "vus_sans_effet": []}
    reference.update(changements)
    return reference


def _vu(etiquette, fichiers=("R/a.R", "R/b.R")):
    return {"etiquette": etiquette, "commit": "c", "date": "2026-11-30", "note": "n",
            "fichiers": {f: E64 for f in fichiers}}


class EssaisReference(unittest.TestCase):
    def test_la_reference_livree_est_complete(self):
        reference = cn.lire_reference(cn.REFERENCE)
        self.assertEqual(reference["depot"], DEPOT_REEL)
        self.assertEqual(reference["etiquette"], "v2026.11.49")
        self.assertEqual(reference["commit"], "7e272f189e465cf976bfae5ea5866ede987fd51c")
        self.assertEqual(sorted(reference["fichiers"]), sorted(CINQ))
        self.assertRegex(reference["date_controle"], r"^\d{4}-\d{2}-\d{2}$")
        self.assertEqual(reference["vus_sans_effet"], [])
        self.assertIn("se vide", reference["mode_d_emploi"])

    def test_une_reference_illisible_ou_incomplete_rend_le_code_de_panne(self):
        with tempfile.TemporaryDirectory() as d:
            absent = os.path.join(d, "absent.json")
            self.assertEqual(cn.controler(absent, jour=JOUR)[0].code, cn.PANNE)
            for contenu in ("{pas du json", "{}", "[]", '{"depot": "x", "etiquette": "v1.0.0"}'):
                chemin = os.path.join(d, "r.json")
                with open(chemin, "w", encoding="utf-8") as f:
                    f.write(contenu)
                self.assertEqual(cn.controler(chemin, jour=JOUR)[0].code, cn.PANNE)

    def test_une_reference_saine_passe(self):
        cn.valider_reference(_reference(vus_sans_effet=[_vu("v1.0.1"), _vu("v1.0.3")]))

    def test_l_etiquette_citee_n_est_jamais_une_9000(self):
        for etiquette in ("v1.0.0.9000", "v1.0.0-rc1", "1.0.0"):
            with self.assertRaises(cn.Panne):
                cn.valider_reference(_reference(etiquette=etiquette))

    def test_b3_un_fichier_absent_ne_s_inscrit_pas_dans_la_reference(self):
        with self.assertRaises(cn.Panne):
            cn.valider_reference(_reference(fichiers={"R/a.R": E64, "R/b.R": None}))
        vu = _vu("v1.0.1")
        vu["fichiers"]["R/b.R"] = None
        with self.assertRaises(cn.Panne):
            cn.valider_reference(_reference(vus_sans_effet=[vu]))

    def test_b4_une_ligne_vu_plus_ancienne_que_la_citee_est_une_panne_dite(self):
        for etiquette in ("v0.9.9", "v1.0.0"):
            with self.assertRaises(cn.Panne) as panne:
                cn.valider_reference(_reference(vus_sans_effet=[_vu(etiquette)]))
            self.assertIn("se vide", str(panne.exception))
        with self.assertRaises(cn.Panne):  # lignes dans le désordre
            cn.valider_reference(_reference(vus_sans_effet=[_vu("v1.0.3"), _vu("v1.0.1")]))

    def test_b4_une_ligne_vu_avec_d_autres_fichiers_est_une_panne_dite(self):
        for fichiers in (["R/a.R"], ["R/a.R", "R/b.R", "R/n.R"], ["R/a.R", "R/c.R"]):
            with self.assertRaises(cn.Panne) as panne:
                cn.valider_reference(_reference(vus_sans_effet=[_vu("v1.0.1", fichiers)]))
            self.assertIn("ne sont pas ceux de la version citée", str(panne.exception))


# --- le signalement unique --------------------------------------------------------


def _signalement(etat, titre, corps="ancien corps", numero=7, marque=True):
    return {"number": numero, "state": etat, "title": titre,
            "body": (cn.MARQUE_SIGNALEMENT + "\n" if marque else "") + corps}


class FauxGH:
    """Un faux outil gh, qui tient les signalements en mémoire."""

    def __init__(self, panne_sur=None):
        self.signalements, self.appels, self.panne_sur = [], [], panne_sur

    def __call__(self, args, entree=None):
        geste = args[:2]
        self.appels.append(" ".join(geste))
        if self.panne_sur and geste == self.panne_sur:
            raise RuntimeError("gh %s : HTTP 502\n::error::faux" % " ".join(geste))
        if geste == ["issue", "list"]:
            return json.dumps([{c: s[c] for c in ("number", "state", "title", "body")}
                               for s in self.signalements if cn.ETIQUETTE_GITHUB in s["labels"]])
        if geste == ["label", "create"]:
            return ""
        if geste == ["issue", "create"]:
            self.signalements.append({
                "number": len(self.signalements) + 1, "state": "OPEN",
                "title": args[args.index("--title") + 1], "body": entree,
                "labels": [args[args.index("--label") + 1]], "comments": []})
            return ""
        s = [x for x in self.signalements if str(x["number"]) == args[2]][0]
        if geste == ["issue", "reopen"]:
            s["state"] = "OPEN"
        elif geste == ["issue", "edit"]:
            s["title"], s["body"] = args[args.index("--title") + 1], entree
        elif geste == ["issue", "comment"]:
            s["comments"].append(args[args.index("--body") + 1])
        elif geste == ["issue", "close"]:
            s["state"] = "CLOSED"
            s["comments"].append(args[args.index("--comment") + 1])
        return ""

    def humain(self, titre="Question de Pascal", corps="texte humain", etat="OPEN"):
        self.signalements.append({"number": len(self.signalements) + 1, "state": etat,
                                  "title": titre, "body": corps,
                                  "labels": [cn.ETIQUETTE_GITHUB], "comments": []})
        return self.signalements[-1]


class EssaisSignalement(unittest.TestCase):
    """Les deux décisions de Pascal du 29/11/2026, sans toucher à GitHub."""

    a_jour = cn.Resultat(cn.A_JOUR, "À jour : nemeton v2 est la dernière version publiée", "c0")
    ecart = cn.Resultat(cn.ECART, "nemeton v2 : 1 fichier surveillé sur 5 a changé depuis v1", "ECART-CONNU")

    @staticmethod
    def panne(jour="30/11/2026"):
        return cn.Resultat(cn.PANNE, cn.TITRE_PANNE + jour, "panne du " + jour)

    def gestes(self, resultat, signalement):
        return [g[0] for g in cn.decider(resultat, signalement)]

    def suite(self, *resultats, gh=None):
        gh = gh or FauxGH()
        for resultat in resultats:
            if callable(resultat):
                resultat(gh)
            else:
                cn.signaler(resultat, gh)
        return gh

    @staticmethod
    def fermer_a_la_main(gh):
        gh.signalements[-1]["state"] = "CLOSED"

    def test_a_jour_sans_signalement_ne_fait_rien(self):
        self.assertEqual(cn.decider(self.a_jour, None), [])
        self.assertEqual(cn.decider(self.a_jour, _signalement("CLOSED", self.ecart.titre)), [])

    def test_ecart_sans_signalement_en_ouvre_un_qui_porte_la_marque(self):
        ((geste, titre, corps),) = cn.decider(self.ecart, None)
        self.assertEqual((geste, titre), ("creer", self.ecart.titre))
        self.assertTrue(corps.startswith(cn.MARQUE_SIGNALEMENT))

    def test_ecart_deja_signale_met_a_jour_sans_bruit(self):
        self.assertEqual(self.gestes(self.ecart, _signalement("OPEN", self.ecart.titre)), ["editer"])

    def test_nouvelle_version_met_a_jour_et_previent(self):
        ouvert = _signalement("OPEN", "nemeton v1.5 : autre titre")
        self.assertEqual(self.gestes(self.ecart, ouvert), ["editer", "commenter"])

    def test_ferme_a_la_main_se_rouvre_tant_que_l_ecart_existe(self):
        gh = self.suite(self.ecart, self.fermer_a_la_main, self.ecart)
        (s,) = gh.signalements
        self.assertEqual(s["state"], "OPEN")
        self.assertIn("l'écart existe toujours", s["comments"][-1])

    def test_a_jour_ferme_le_signalement_et_y_ecrit_l_etat_a_jour(self):
        for avant in (self.ecart, self.panne()):
            (s,) = self.suite(avant, self.a_jour).signalements
            self.assertEqual(s["state"], "CLOSED")
            self.assertTrue(s["title"].startswith("À jour : "))
            self.assertIn("Le contrôle est repassé", s["comments"][-1])

    def test_un_nouvel_ecart_reprend_le_meme_signalement(self):
        gh = self.suite(self.ecart, self.a_jour, self.ecart)
        (s,) = gh.signalements
        self.assertEqual((s["state"], s["title"]), ("OPEN", self.ecart.titre))
        self.assertNotIn("fermé à la main", s["comments"][-1])

    def test_panne_sans_signalement_ouvre_sous_le_titre_de_panne(self):
        (s,) = self.suite(self.panne()).signalements
        self.assertEqual(s["title"], "contrôle en panne depuis le 30/11/2026")

    def test_panne_sur_un_ecart_ouvert_change_le_titre_et_garde_l_ecart(self):
        (s,) = self.suite(self.ecart, self.panne()).signalements
        self.assertEqual(s["title"], "contrôle en panne depuis le 30/11/2026")
        self.assertIn("ECART-CONNU", s["body"])
        self.assertIn(self.ecart.titre, s["body"])
        self.assertEqual(s["body"].count(cn.MARQUE_SIGNALEMENT), 1)

    def test_panne_qui_dure_garde_sa_date_de_debut_et_ne_fait_pas_de_bruit(self):
        gh = self.suite(self.ecart, self.panne("30/11/2026"))
        commentaires = len(gh.signalements[0]["comments"])
        self.suite(self.panne("01/12/2026"), self.panne("02/12/2026"), gh=gh)
        (s,) = gh.signalements
        self.assertEqual(s["title"], "contrôle en panne depuis le 30/11/2026")
        self.assertIn("panne du 02/12/2026", s["body"])
        self.assertNotIn("panne du 01/12/2026", s["body"])
        self.assertEqual(s["body"].count("ECART-CONNU"), 1)
        self.assertEqual(len(s["comments"]), commentaires)

    def test_i2_panne_sur_un_ecart_ferme_a_la_main_garde_l_ecart_connu(self):
        (s,) = self.suite(self.ecart, self.fermer_a_la_main, self.panne()).signalements
        self.assertEqual(s["state"], "OPEN")
        self.assertEqual(s["title"], "contrôle en panne depuis le 30/11/2026")
        self.assertIn("Dernier état connu avant la panne", s["body"])
        self.assertIn("ECART-CONNU", s["body"])

    def test_i2_panne_fermee_a_la_main_garde_sa_date_de_debut_et_l_ecart_connu(self):
        (s,) = self.suite(self.ecart, self.panne("30/11/2026"), self.fermer_a_la_main,
                          self.panne("01/12/2026")).signalements
        self.assertEqual(s["state"], "OPEN")
        self.assertEqual(s["title"], "contrôle en panne depuis le 30/11/2026")
        self.assertIn("panne du 01/12/2026", s["body"])
        self.assertEqual(s["body"].count("ECART-CONNU"), 1)
        self.assertIn("le contrôle est en panne", s["comments"][-1])

    def test_i2_panne_apres_un_a_jour_prend_une_nouvelle_date_sans_vieil_ecart(self):
        (s,) = self.suite(self.ecart, self.a_jour, self.panne("05/12/2026")).signalements
        self.assertEqual((s["state"], s["title"]), ("OPEN", "contrôle en panne depuis le 05/12/2026"))
        self.assertNotIn("ECART-CONNU", s["body"])

    def test_apres_la_panne_l_ecart_reprend_son_titre(self):
        (s,) = self.suite(self.ecart, self.panne(), self.ecart).signalements
        self.assertEqual(s["title"], self.ecart.titre)
        self.assertNotIn("panne du", s["body"])

    def test_i1_un_signalement_sans_la_marque_n_est_jamais_touche(self):
        gh = FauxGH()
        humain = gh.humain()
        self.suite(self.ecart, self.panne(), self.ecart, self.a_jour, gh=gh)
        self.assertEqual((humain["state"], humain["title"], humain["body"], humain["comments"]),
                         ("OPEN", "Question de Pascal", "texte humain", []))
        self.assertEqual(len(gh.signalements), 2)
        self.assertEqual(gh.signalements[1]["state"], "CLOSED")

    def test_i1_le_signalement_humain_plus_recent_n_est_pas_pris_pour_le_notre(self):
        gh = self.suite(self.ecart)
        humain = gh.humain()
        self.suite(self.ecart, self.a_jour, gh=gh)
        self.assertEqual((humain["state"], humain["body"], humain["comments"]), ("OPEN", "texte humain", []))
        self.assertEqual(gh.signalements[0]["state"], "CLOSED")

    def test_i1_plusieurs_ouverts_avec_la_marque_rien_n_est_ecrit(self):
        gh = FauxGH()
        gh.humain("un", cn.MARQUE_SIGNALEMENT + "\nun")
        gh.humain("deux", cn.MARQUE_SIGNALEMENT + "\ndeux")
        for resultat in (self.ecart, self.panne(), self.a_jour):
            del gh.appels[:]
            with self.assertRaises(RuntimeError):
                cn.signaler(resultat, gh)
            self.assertEqual(gh.appels, ["issue list"])
        self.assertEqual([s["title"] for s in gh.signalements], ["un", "deux"])

    def test_i1_un_ouvert_et_des_fermes_avec_la_marque_l_ouvert_est_retenu(self):
        liste = [_signalement("CLOSED", "a", numero=9), _signalement("OPEN", "b", numero=3),
                 _signalement("OPEN", "humain", numero=12, marque=False)]
        self.assertEqual(cn.choisir_signalement(liste)["number"], 3)
        liste = [_signalement("CLOSED", "a", numero=9), _signalement("CLOSED", "b", numero=3)]
        self.assertEqual(cn.choisir_signalement(liste)["number"], 9)
        self.assertIsNone(cn.choisir_signalement([_signalement("OPEN", "h", marque=False)]))

    def test_jamais_deux_signalements_sur_un_cycle_entier(self):
        gh = self.suite(self.ecart, self.ecart, self.panne(), self.panne("01/12/2026"), self.ecart,
                        self.a_jour, self.a_jour, self.ecart, self.fermer_a_la_main, self.panne(),
                        self.a_jour, self.panne())
        self.assertEqual(len(gh.signalements), 1)
        self.assertEqual(gh.appels.count("issue create"), 1)


# --- dépôts fabriqués, sans réseau ------------------------------------------------


def _git(dossier, *args, date=None):
    env = dict(os.environ)
    if date:
        env["GIT_AUTHOR_DATE"] = env["GIT_COMMITTER_DATE"] = "%d +0000" % date
    subprocess.run(["git", "-c", "user.name=essai", "-c", "user.email=essai@example.invalid",
                    "-c", "commit.gpgsign=false", "-c", "tag.gpgsign=false"] + list(args),
                   cwd=dossier, check=True, capture_output=True, env=env)


@unittest.skipUnless(shutil.which("git"), "git absent : essais sur dépôts fabriqués sautés")
class EssaisDepotFabrique(unittest.TestCase):
    """Bout en bout, SANS RÉSEAU : de petits dépôts locaux qui imitent le paquet."""

    F = ["R/a.R", "R/b.R"]

    def setUp(self):
        self.tmp = tempfile.mkdtemp(prefix="essai-nemeton-")
        self.addCleanup(shutil.rmtree, self.tmp, True)
        self.depot = os.path.join(self.tmp, "paquet")
        os.makedirs(os.path.join(self.depot, "R"))
        _git(self.depot, "init", "-q", ".")
        self.horloge = 1700000000
        self.sortir("v1.0.0", {"R/a.R": "1\n", "R/b.R": "1\n", "NEWS.md": "# paquet 1.0.0\n"})
        self.reference = self.ecrire_reference("v1.0.0")

    def sortir(self, etiquette, contenus=None, annotee=False, date=None):
        """Écrit des fichiers, valide et pose une étiquette (une heure après la précédente)."""
        for chemin, texte in (contenus or {}).items():
            with open(os.path.join(self.depot, chemin), "w", encoding="utf-8") as f:
                f.write(texte)
        self.horloge += 3600
        date = date or self.horloge
        _git(self.depot, "add", "-A", date=date)
        _git(self.depot, "commit", "-q", "--allow-empty", "-m", etiquette, date=date)
        if etiquette:
            _git(self.depot, "tag", "-f", *(["-a", "-m", etiquette] if annotee else []), etiquette, date=date)

    def ecrire_reference(self, etiquette, fichiers=None):
        commit, empreintes = cn.relever(self.depot, etiquette, fichiers or self.F, tentatives=1)
        chemin = os.path.join(self.tmp, "reference.json")
        with open(chemin, "w", encoding="utf-8") as f:
            json.dump({"depot": self.depot, "etiquette": etiquette, "commit": commit,
                       "fichiers": empreintes, "vus_sans_effet": []}, f)
        return chemin

    def controler(self, **options):
        return cn.controler(self.reference, tentatives=1, pause=0, jour=JOUR, **options)

    # la fiche, sans réseau : deux étiquettes, « à jour » puis « écart »

    def test_fiche_une_etiquette_contre_elle_meme_ne_signale_rien(self):
        resultat, _ = self.controler()
        self.assertEqual(resultat.code, cn.A_JOUR)
        self.assertEqual(resultat.titre, "À jour : nemeton v1.0.0 est la dernière version publiée")
        self.assertEqual(lancer("--reference", self.reference)[0], 0)

    def test_fiche_deux_etiquettes_qui_different_signalent_un_ecart(self):
        self.sortir("v1.0.1", {"R/a.R": "2\n", "NEWS.md": "# paquet 1.0.1\n\n## P4 ajouté\n\n# paquet 1.0.0\n"})
        resultat, releve = self.controler()
        self.assertEqual(resultat.code, cn.ECART)
        self.assertEqual(resultat.titre, "nemeton v1.0.1 : 1 fichier surveillé sur 2 a changé depuis v1.0.0")
        self.assertIn("| `R/a.R` | **changé** | +1 −1 |", resultat.corps)
        self.assertIn("| `R/b.R` | inchangé |", resultat.corps)
        self.assertEqual(releve["etiquette"], "v1.0.1")
        self.assertEqual(lancer("--reference", self.reference)[0], 1)

    def test_les_titres_de_news_sont_sous_le_tableau_avant_que_faire(self):
        self.sortir("v1.0.1", {"R/a.R": "2\n", "NEWS.md": "# paquet 1.0.1\n\n## P4 ajouté @quelquun #1 `x`\n\n# paquet 1.0.0\n"})
        corps = self.controler()[0].corps
        self.assertIn("- `paquet 1.0.1`\n  - `P4 ajouté @quelquun #1 'x'`", corps)
        self.assertLess(corps.index("- `paquet 1.0.1`"), corps.index("## Que faire"))
        self.assertLess(corps.index("| `R/b.R` |"), corps.index("- `paquet 1.0.1`"))

    def test_une_version_qui_ne_touche_pas_les_fichiers_surveilles_ne_signale_rien(self):
        self.sortir("v1.0.1", {"R/autre.R": "x\n"})
        resultat, _ = self.controler()
        self.assertEqual(resultat.code, cn.A_JOUR)
        self.assertIn("v1.0.1 ne change aucun fichier surveillé depuis v1.0.0", resultat.titre)

    def test_9000_preversion_et_etiquette_annotee(self):
        self.sortir("v1.0.1", {"R/a.R": "2\n"}, annotee=True)
        self.sortir("v1.0.1.9000", {"R/b.R": "en cours\n"})
        self.sortir("v1.1.0-rc1")
        etiquettes = cn.lister_etiquettes(self.depot, tentatives=1)
        self.assertEqual(sorted(etiquettes), ["v1.0.0", "v1.0.1", "v1.0.1.9000", "v1.1.0-rc1"])
        self.assertEqual(etiquettes["v1.0.1"] - etiquettes["v1.0.0"], 3600)
        resultat, releve = self.controler()
        self.assertEqual(releve["etiquette"], "v1.0.1")
        self.assertNotIn("en cours", resultat.corps)

    # pannes

    def test_panne_simulee_depot_injoignable(self):
        resultat, releve = self.controler(depot=os.path.join(self.tmp, "nulle-part"))
        self.assertEqual(resultat.code, cn.PANNE)
        self.assertEqual(resultat.titre, "contrôle en panne depuis le 30/11/2026")
        self.assertIn("Cause :", resultat.corps)
        self.assertIsNone(releve)

    def test_panne_simulee_par_la_ligne_de_commande(self):
        code, sortie, _ = lancer("--reference", self.reference, "--etiquette", "v9.9.9")
        self.assertEqual(code, 2)
        self.assertIn("contrôle en panne depuis le ", sortie)

    def test_panne_simulee_format_d_etiquette_inattendu(self):
        _git(self.depot, "tag", "essai-format")
        resultat, _ = self.controler()
        self.assertEqual(resultat.code, cn.PANNE)
        self.assertIn("essai-format", resultat.corps)

    def test_panne_depot_sans_etiquette(self):
        _git(self.depot, "tag", "-d", "v1.0.0")
        resultat, _ = self.controler()
        self.assertEqual(resultat.code, cn.PANNE)
        self.assertIn("aucune étiquette publiée", resultat.corps)

    def test_i3_schema_de_version_change_panne_dite(self):
        self.sortir("v0.2.0", {"R/a.R": "CHANGEMENT INVISIBLE AU PLUS GRAND NUMÉRO\n"})
        resultat, _ = self.controler()
        self.assertEqual(resultat.code, cn.PANNE)
        self.assertIn("le schéma de version a peut-être changé", resultat.corps)
        self.assertIn("v0.2.0", resultat.corps)

    def test_un_echec_de_git_show_est_une_panne_pas_une_absence(self):
        self.sortir("v1.0.1", {"R/a.R": "2\n"})
        vrai = cn._git

        def git(args, *reste, **nommes):
            if args[0] == "show":
                raise cn.Panne("git show a échoué : objet illisible")
            return vrai(args, *reste, **nommes)

        with mock.patch.object(cn, "_git", git):
            resultat, _ = self.controler()
        self.assertEqual(resultat.code, cn.PANNE)
        self.assertNotIn("absent", resultat.corps)

    # B1 : rien d'inattendu ne sort en « écart » ni en silence

    def test_b1_une_erreur_inattendue_est_une_panne_pas_un_ecart(self):
        with mock.patch.object(cn, "comparer", side_effect=ZeroDivisionError("imprévu")):
            code, sortie, _ = lancer("--reference", self.reference)
        self.assertEqual(code, cn.PANNE)
        self.assertIn("contrôle en panne depuis le ", sortie)
        self.assertIn("erreur inattendue du script (ZeroDivisionError : imprévu)", sortie)

    def test_b1_une_erreur_inattendue_est_signalee_comme_panne(self):
        gh = FauxGH()
        with mock.patch.object(cn, "comparer", side_effect=KeyError("imprévu")), \
                mock.patch.object(cn, "_gh", gh):
            code, _, _ = lancer("--reference", self.reference, "--signaler")
        self.assertEqual(code, cn.PANNE)
        (s,) = gh.signalements
        self.assertTrue(s["title"].startswith("contrôle en panne depuis le "))
        self.assertIn("erreur inattendue", s["body"])

    def test_b1_code_3_quand_le_signalement_ne_peut_pas_s_ecrire(self):
        self.sortir("v1.0.1", {"R/a.R": "2\n"})
        for panne_sur in (["issue", "list"], ["label", "create"], ["issue", "create"]):
            with mock.patch.object(cn, "_gh", FauxGH(panne_sur)):
                code, _, erreur = lancer("--reference", self.reference, "--signaler")
            self.assertEqual(code, cn.IMPOSSIBLE, panne_sur)
            self.assertIn("Signalement impossible", erreur)
            self.assertFalse([l for l in erreur.splitlines() if l.startswith("::")])

    def test_b1_code_3_quand_la_panne_elle_meme_ne_peut_pas_se_signaler(self):
        with mock.patch.object(cn, "comparer", side_effect=ZeroDivisionError("imprévu")), \
                mock.patch.object(cn, "_gh", FauxGH(["issue", "list"])):
            self.assertEqual(lancer("--reference", self.reference, "--signaler")[0], cn.IMPOSSIBLE)

    def test_b1_code_3_sur_une_erreur_inattendue_du_signalement_ou_du_script(self):
        with mock.patch.object(cn, "signaler", side_effect=TypeError("imprévu")):
            self.assertEqual(lancer("--reference", self.reference, "--signaler")[0], cn.IMPOSSIBLE)
        with mock.patch.object(cn, "controler", side_effect=TypeError("imprévu")):
            self.assertEqual(lancer("--reference", self.reference)[0], cn.IMPOSSIBLE)

    def test_code_3_sur_un_mauvais_appel_et_codes_distincts(self):
        self.assertEqual(len({cn.A_JOUR, cn.ECART, cn.PANNE, cn.IMPOSSIBLE}), 4)
        self.assertEqual(lancer("--option-inconnue")[0], cn.IMPOSSIBLE)
        self.assertEqual(lancer("--reference", self.reference, "--etiquette", "v1.0.0",
                                "--vu", "x", "--signaler")[0], cn.IMPOSSIBLE)
        self.assertEqual(lancer("--reference", self.reference, "--etiquette", "v1.0.0",
                                "--vu", "  ")[0], cn.IMPOSSIBLE)

    def test_bout_en_bout_avec_signalement(self):
        gh = FauxGH()
        with mock.patch.object(cn, "_gh", gh):
            self.assertEqual(lancer("--reference", self.reference, "--signaler")[0], 0)
            self.assertEqual(gh.signalements, [])
            self.sortir("v1.0.1", {"R/a.R": "2\n"})
            self.assertEqual(lancer("--reference", self.reference, "--signaler")[0], 1)
            self.assertEqual(lancer("--reference", self.reference, "--signaler")[0], 1)
            (s,) = gh.signalements
            self.assertEqual((s["state"], s["labels"]), ("OPEN", [cn.ETIQUETTE_GITHUB]))
            self.assertIn("--etiquette v1.0.1 --vu", s["body"])
            self.assertEqual(lancer("--reference", self.reference, "--etiquette", "v1.0.1",
                                    "--vu", "commentaire seul")[0], 0)
            self.assertEqual(lancer("--reference", self.reference, "--signaler")[0], 0)
            self.assertEqual(gh.signalements[0]["state"], "CLOSED")

    # B2 : « vu » n'inscrit que l'étiquette lue

    def test_b2_vu_exige_l_etiquette_lue(self):
        self.sortir("v1.0.1", {"R/a.R": "2\n"})
        code, _, erreur = lancer("--reference", self.reference, "--vu", "x")
        self.assertEqual(code, cn.IMPOSSIBLE)
        self.assertIn("--vu demande --etiquette", erreur)
        self.assertEqual(cn.lire_reference(self.reference)["vus_sans_effet"], [])

    def test_b2_vu_n_inscrit_que_l_etiquette_lue_la_suivante_reste_signalee(self):
        self.sortir("v1.0.1", {"R/a.R": "2 anodin\n"})  # ce que Pascal a lu le matin
        self.sortir("v1.0.2", {"R/b.R": "2 IMPORTANT\n"})  # sorti depuis, pas lu
        code, sortie, _ = lancer("--reference", self.reference, "--etiquette", "v1.0.1",
                                 "--vu", "commentaire seul dans a.R")
        self.assertEqual(code, 0)
        self.assertIn("v1.0.1 vu, sans effet sur le document", sortie)
        reference = cn.lire_reference(self.reference)
        self.assertEqual(reference["etiquette"], "v1.0.0")  # la version citée ne bouge pas
        (vu,) = reference["vus_sans_effet"]
        self.assertEqual((vu["etiquette"], vu["note"]), ("v1.0.1", "commentaire seul dans a.R"))
        resultat, _ = self.controler()
        self.assertEqual(resultat.code, cn.ECART)
        self.assertEqual(resultat.titre, "nemeton v1.0.2 : 1 fichier surveillé sur 2 a changé depuis v1.0.1")
        self.assertIn("| `R/b.R` | **changé** |", resultat.corps)
        self.assertIn("| `R/a.R` | inchangé |", resultat.corps)
        self.assertIn("sans effet", resultat.corps)

    def test_b2_vu_refuse_une_etiquette_non_publiee_ou_plus_ancienne(self):
        self.sortir("v1.0.1", {"R/a.R": "2\n"})
        self.sortir("v1.0.1.9000", {"R/a.R": "3\n"})
        self.reference = self.ecrire_reference("v1.0.1")
        for etiquette in ("v1.0.1.9000", "v1.0.0"):
            code, sortie, _ = lancer("--reference", self.reference, "--etiquette", etiquette, "--vu", "x")
            self.assertEqual(code, cn.IMPOSSIBLE, etiquette)
            self.assertIn("Rien n'est inscrit", sortie)
            self.assertEqual(cn.lire_reference(self.reference)["vus_sans_effet"], [])

    def test_vu_sans_ecart_le_dit_sur_la_sortie_standard_et_ne_rend_pas_a_jour(self):
        code, sortie, _ = lancer("--reference", self.reference, "--etiquette", "v1.0.0", "--vu", "rien")
        self.assertEqual(code, cn.IMPOSSIBLE)
        self.assertNotEqual(code, cn.A_JOUR)
        self.assertIn("Rien n'est inscrit : il n'y a pas d'écart", sortie)
        self.assertEqual(cn.lire_reference(self.reference)["vus_sans_effet"], [])

    # B3 : un fichier absent n'est jamais « à jour », et ne se déclare pas « vu »

    def test_b3_vu_est_refuse_tant_qu_un_fichier_surveille_est_absent(self):
        _git(self.depot, "mv", "R/b.R", "R/c.R")
        self.sortir("v1.0.1")
        resultat, _ = self.controler()
        self.assertEqual(resultat.code, cn.ECART)
        self.assertIn("| `R/b.R` | **absent** (supprimé ou renommé) |", resultat.corps)
        code, sortie, _ = lancer("--reference", self.reference, "--etiquette", "v1.0.1",
                                 "--vu", "simple renommage")
        self.assertEqual(code, cn.IMPOSSIBLE)
        self.assertIn("mettant à jour la liste des fichiers", sortie)
        self.assertEqual(cn.lire_reference(self.reference)["vus_sans_effet"], [])
        # le fichier renommé change : l'écart est toujours là, la surveillance n'est pas éteinte
        self.sortir("v1.0.2", {"R/c.R": "CALCUL CHANGÉ\n"})
        self.assertEqual(self.controler()[0].code, cn.ECART)

    def test_b3_une_reference_qui_porte_un_fichier_absent_est_une_panne(self):
        reference = cn.lire_reference(self.reference)
        reference["fichiers"]["R/b.R"] = None
        with open(self.reference, "w", encoding="utf-8") as f:
            json.dump(reference, f)
        self.assertEqual(self.controler()[0].code, cn.PANNE)

    # B4 : la liste des fichiers vient de la référence, jamais d'une ligne « vu »

    def test_b4_reference_avancee_sans_vider_les_vus_panne_dite(self):
        self.sortir("v1.0.1", {"R/a.R": "2\n"})
        self.assertEqual(lancer("--reference", self.reference, "--etiquette", "v1.0.1", "--vu", "x")[0], 0)
        self.sortir("v1.0.2", {"R/a.R": "3\n"})
        reference = cn.lire_reference(self.reference)
        commit, fichiers = cn.relever(self.depot, "v1.0.2", self.F, tentatives=1)
        reference.update(etiquette="v1.0.2", commit=commit, fichiers=fichiers)
        with open(self.reference, "w", encoding="utf-8") as f:
            json.dump(reference, f)
        resultat, _ = self.controler()
        self.assertEqual(resultat.code, cn.PANNE)
        self.assertIn("« vus_sans_effet » se vide", resultat.corps)

    def test_b4_fichier_ajoute_a_la_reference_ligne_vu_restee_panne_dite(self):
        self.sortir("v1.0.1", {"R/a.R": "2\n", "R/n.R": "1\n"})
        self.assertEqual(lancer("--reference", self.reference, "--etiquette", "v1.0.1", "--vu", "x")[0], 0)
        reference = cn.lire_reference(self.reference)
        reference["fichiers"]["R/n.R"] = E64  # la liste s'allonge, la ligne « vu » reste
        with open(self.reference, "w", encoding="utf-8") as f:
            json.dump(reference, f)
        self.sortir("v1.0.2", {"R/n.R": "2 CHANGÉ\n"})
        resultat, _ = self.controler()
        self.assertEqual(resultat.code, cn.PANNE)
        self.assertIn("ne sont pas ceux de la version citée", resultat.corps)

    def test_b4_la_liste_surveillee_est_celle_de_la_reference(self):
        self.sortir("v1.0.1", {"R/a.R": "2\n"})
        lancer("--reference", self.reference, "--etiquette", "v1.0.1", "--vu", "x")
        reference = cn.lire_reference(self.reference)
        # même ensemble, autre ordre dans la ligne « vu » : c'est l'ordre de la référence qui sert
        vu = reference["vus_sans_effet"][0]
        vu["fichiers"] = dict(reversed(list(vu["fichiers"].items())))
        self.sortir("v1.0.2", {"R/b.R": "2\n"})
        with mock.patch.object(cn, "empreintes", wraps=cn.empreintes) as espion:
            resultat, _ = cn.comparer(reference, tentatives=1)
        self.assertEqual(resultat.code, cn.ECART)
        self.assertEqual(espion.call_args_list[0].args[2], list(reference["fichiers"]))

    # étiquette déplacée, contenu hostile

    def test_etiquette_deplacee_l_ecart_le_dit(self):
        self.sortir("v1.0.0", {"R/a.R": "2\n"})  # même nom, autre commit
        resultat, _ = self.controler()
        self.assertEqual(resultat.code, cn.ECART)
        self.assertIn("elle a été déplacée", resultat.corps)

    def test_le_contenu_du_paquet_ne_sort_pas_de_son_bloc(self):
        hostile = ("# paquet 1.0.1\n`````\n# Titre hors bloc @quelquun #1\n"
                   + cn.MARQUE_AVANT_PANNE + "\n" + cn.MARQUE_SIGNALEMENT + "\n::error::bonjour\n")
        self.sortir("v1.0.1", {"R/a.R": "2\n``````\n" + cn.MARQUE_AVANT_PANNE + "\n", "NEWS.md": hostile})
        resultat, _ = self.controler()
        self.assertEqual(resultat.code, cn.ECART)
        corps = resultat.corps
        self.assertNotIn(cn.MARQUE_AVANT_PANNE, corps)
        self.assertNotIn(cn.MARQUE_SIGNALEMENT, corps)
        self.assertNotIn("<!--", corps)
        # chaque bloc est clos par une suite d'accents graves plus longue que celles du contenu
        lignes = corps.splitlines()
        for langage, plus_longue in (("markdown", 5), ("diff", 6)):
            ouvertures = [i for i, l in enumerate(lignes)
                          if l.startswith("```") and l.lstrip("`") == langage]
            self.assertEqual(len(ouvertures), 1, langage)
            cloture = lignes[ouvertures[0]][:-len(langage)]
            self.assertGreater(len(cloture), plus_longue)
            fin = lignes.index(cloture, ouvertures[0] + 1)
            self.assertFalse([l for l in lignes[ouvertures[0] + 1:fin] if l.startswith(cloture)])
        # la panne du lendemain retrouve l'écart entier sous sa marque, et une seule marque
        panne = cn.Resultat(cn.PANNE, cn.TITRE_PANNE + "30/11/2026", "p1")
        gh = FauxGH()
        cn.signaler(resultat, gh)
        cn.signaler(panne, gh)
        cn.signaler(cn.Resultat(cn.PANNE, cn.TITRE_PANNE + "01/12/2026", "p2"), gh)
        corps_panne = gh.signalements[0]["body"]
        self.assertEqual(corps_panne.count(cn.MARQUE_AVANT_PANNE), 1)
        self.assertTrue(corps_panne.startswith(cn.MARQUE_SIGNALEMENT + "\np2"))
        self.assertIn("## Différence des fichiers surveillés", corps_panne)


class EssaisWorkflow(unittest.TestCase):
    """Lecture du fichier du workflow : il n'est pas exécuté ici."""

    def setUp(self):
        chemin = os.path.join(os.path.dirname(cn.REFERENCE), "..", ".github", "workflows",
                              "controle-nemeton.yml")
        with open(chemin, encoding="utf-8") as f:
            self.texte = f.read()

    def test_le_workflow_rougit_hors_des_codes_0_1_2(self):
        self.assertIn("0|1|2) ;;", self.texte)
        self.assertIn("*) exit 1 ;;", self.texte)

    def test_le_workflow_n_affiche_pas_le_compte_rendu_brut(self):
        self.assertIn("sed 's/^/| /' compte-rendu.md", self.texte)
        self.assertNotIn("\n          cat compte-rendu.md\n", self.texte)

    def test_heure_decalee_a_la_demande_et_droits_minimaux(self):
        self.assertRegex(self.texte, r'cron: "(?!0 )\d+ \d+ \* \* \*"')
        self.assertIn("workflow_dispatch:", self.texte)
        self.assertIn("issues: write", self.texte)
        self.assertNotIn("secrets.", self.texte)


# --- le vrai dépôt, avec réseau -----------------------------------------------------


def _reseau():
    if not shutil.which("git"):
        return False
    try:
        cn._git(["ls-remote", "--tags", DEPOT_REEL, "v2026.11.49"])
    except cn.Panne:
        return False
    return True


class EssaisReseau(unittest.TestCase):
    """ESSAIS AVEC RÉSEAU : lisent le vrai dépôt pobsteta/nemeton (lecture seule)."""

    @classmethod
    def setUpClass(cls):
        if not _reseau():
            raison = ("RÉSEAU ABSENT : les %d essais sur le vrai dépôt pobsteta/nemeton sont "
                      "SAUTÉS (v2026.11.47 contre v2026.11.49, v2026.11.49 contre elle-même, "
                      "dernière étiquette)" % cls.nombre())
            print("\n*** " + raison + " ***", file=sys.stderr)
            raise unittest.SkipTest(raison)
        cls.tmp = tempfile.mkdtemp(prefix="essai-nemeton-")

    @classmethod
    def nombre(cls):
        return len([n for n in dir(cls) if n.startswith("test_")])

    @classmethod
    def tearDownClass(cls):
        shutil.rmtree(getattr(cls, "tmp", ""), ignore_errors=True)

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
        self.assertIn("- `nemeton 2026.11.49 (2026-11-28)`", resultat.corps)
        self.assertIn("P4", resultat.corps)
        self.assertNotIn("Attention", resultat.corps)
        self.assertLess(len(resultat.texte()), 65536)  # limite d'un signalement GitHub

    def test_v2026_11_49_contre_elle_meme_ne_signale_rien(self):
        resultat, releve = cn.controler(cn.REFERENCE, etiquette="v2026.11.49")
        self.assertEqual(resultat.code, cn.A_JOUR)
        reference = cn.lire_reference(cn.REFERENCE)
        self.assertEqual(releve["commit"], reference["commit"])
        self.assertEqual(releve["fichiers"], reference["fichiers"])

    def test_la_derniere_etiquette_du_vrai_depot_est_publiee_et_la_plus_recente(self):
        etiquettes = cn.lister_etiquettes(DEPOT_REEL)
        self.assertGreater(len(etiquettes), 400)
        self.assertRegex(cn.derniere_publiee(etiquettes), r"^v\d+\.\d+\.\d+$")


if __name__ == "__main__":
    unittest.main()
