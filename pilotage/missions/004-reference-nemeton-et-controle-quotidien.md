# Mission 004 — la référence nemeton et le contrôle quotidien

> Fiche remplie par l'orchestrateur avant de confier la mission. Une mission = une phrase = une branche = une PR.

## Mission

**En une phrase (quoi, et pourquoi) :** Écrire le fichier de référence `livre/nemeton-reference.json` et l'automatisation quotidienne qui compare les fichiers surveillés du paquet `nemeton` à la dernière version publiée, pour que Pascal soit prévenu dès que la mesure décrite change.

**Redite par l'agent :** _à compléter par l'agent avant d'agir — s'il n'y arrive pas, il s'arrête._

## Les trois questions (règle de staffing)

| Question | Réponse | Conséquence |
|---|---|---|
| Peut-il redire la mission en une phrase, avec son but ? | oui | — |
| Sait-il comment faire ? (sources, conventions nommées ci-dessous) | oui | Tout est fixé par l'ADR 0003 |
| A-t-il les moyens ? (outils, données d'essai, tests) | oui, sous condition | L'agent ne peut pas déclencher lui-même une exécution planifiée sur GitHub : il livre un script exécutable à la main, que l'orchestrateur lance une fois |

**Temps de la main :** donner — l'automatisation agit hors de la session (elle ouvre des signalements sur GitHub) : l'agent rend d'abord son plan.

**Degré de la main :** le chef tranche.

## Ma réponse d'abord

_Rempli par Pascal seul, avant de lire le travail de l'agent : ce qu'il attend de la mission, et le résultat qu'il prévoit. Une ligne suffit. L'orchestrateur ne le remplit pas._

## L'Homme

- **Agent :** `dev`
- **Modèle :** sonnet
- **Ce qui ne lui est pas demandé :** analyser le contenu des fichiers du paquet ; modifier quoi que ce soit dans `pobsteta/nemeton` ; mettre à jour le document.

## Harnais

- **Peut (périmètre) :** `livre/nemeton-reference.json`, `outils/comparer_nemeton.py`, `outils/test_comparer_nemeton.py`, `.github/workflows/controle-nemeton.yml`.
- **Câblé (ne peut pas) :** rien n'est câblé dans cette session : le plugin `imperatrice` n'y est pas installé. L'orchestrateur tient à la main : pas d'écriture sur `main`, pas de « terminé » sans vérification verte, journal en ajout seul.
- **Ne doit pas (écrit) :** ouvrir plus d'un signalement à la fois ; écrire un secret dans le dépôt ; utiliser une dépendance hors bibliothèque standard.
- **Sources autorisées :** `docs/adr/0003-…md`, le dépôt public `pobsteta/nemeton` (étiquettes, fichiers surveillés, `NEWS.md`), la documentation de GitHub Actions.

## Journal

- **Ce que l'agent inscrit :** une ligne par rendu et par aller-retour, proposée à l'orchestrateur pour `pilotage/journal.md` : ce qu'il a vu, ce qu'il a fait, ce qui permettrait de le défaire.

## Valeur provisoire (chiffre, réglage)

- **Valeur provisoire :** un contrôle par jour ; cinq fichiers surveillés (ADR 0003, point 2).
- **Mesurée par :** un mois de signalements : combien, et combien utiles.
- **Gel :** au premier bilan ; Pascal juge si le rythme et la liste conviennent.

## Dépend de / rouge attendu jusqu'à

aucune.

## Tests

- **Comment saura-t-on que c'est juste :** essai automatique du script sur deux étiquettes réelles : `v2026.11.47` contre `v2026.11.49` doit signaler un écart (P4 ajouté) ; une étiquette contre elle-même ne doit rien signaler.

## Terrain

- **Échantillon que Pascal vérifiera :** le premier signalement ouvert sur GitHub : Pascal dit s'il comprend en dix secondes ce qui a changé.

## Qui veille, qui tranche

- **Relecteur :** `relecteur`, puis Pascal.
- **Critère d'arrêt de la relecture :** 3 allers-retours ; au-delà, la décision remonte à Pascal.
- **Point de suivi :** au rendu de l'agent, puis après la relecture.
- **Qui tranche :** Pascal.

## Comment saura-t-on que ça marche ?

Dans la semaine, un signalement s'ouvre de lui-même à la sortie d'une version de `nemeton` qui touche un fichier surveillé, et aucun ne s'ouvre pour les autres versions.
