# Mission 002 — les cas d'essai du vérificateur

> Fiche remplie par l'orchestrateur avant de confier la mission. Une mission = une phrase = une branche = une PR.

## Mission

**En une phrase (quoi, et pourquoi) :** Écrire les cas d'essai du script de vérification (petits documents conformes et fautifs, avec le résultat attendu écrit à la main), pour que le script soit jugé sur pièces et non sur sa propre parole.

**Redite par l'agent :** _à compléter par l'agent avant d'agir — s'il n'y arrive pas, il s'arrête._

## Les trois questions (règle de staffing)

| Question | Réponse | Conséquence |
|---|---|---|
| Peut-il redire la mission en une phrase, avec son but ? | oui | — |
| Sait-il comment faire ? (sources, conventions nommées ci-dessous) | oui | Règles à tester : ADR 0002, points 2 à 8 |
| A-t-il les moyens ? (outils, données d'essai, tests) | oui | Python 3 et sa bibliothèque standard suffisent |

**Temps de la main :** donner — par défaut.

**Degré de la main :** le chef tranche.

## Ma réponse d'abord

_Rempli par Pascal seul, avant de lire le travail de l'agent : ce qu'il attend de la mission, et le résultat qu'il prévoit. Une ligne suffit. L'orchestrateur ne le remplit pas._

## L'Homme

- **Agent :** `testeur`
- **Modèle :** sonnet
- **Ce qui ne lui est pas demandé :** écrire le script lui-même (mission 003) ; décider d'une règle que l'ADR ne dit pas.

## Harnais

- **Peut (périmètre) :** `outils/essais/` (documents d'essai et résultats attendus) et `outils/test_verifier.py`.
- **Câblé (ne peut pas) :** rien n'est câblé dans cette session : le plugin `imperatrice` n'y est pas installé. L'orchestrateur tient à la main : pas d'écriture sur `main`, pas de « terminé » sans vérification verte, journal en ajout seul.
- **Ne doit pas (écrit) :** adapter un cas d'essai pour qu'il passe ; écrire dans `livre/`.
- **Sources autorisées :** `docs/adr/0002-…md`, `docs/spec.md` §6, `CLAUDE.md` (terminologie).

## Journal

- **Ce que l'agent inscrit :** une ligne par rendu et par aller-retour, proposée à l'orchestrateur pour `pilotage/journal.md` : ce qu'il a vu, ce qu'il a fait, ce qui permettrait de le défaire.

## Valeur provisoire (chiffre, réglage)

- **Valeur provisoire :** « au plus deux paragraphes de transition par section » (ADR 0002, point 6).
- **Mesurée par :** la rédaction de la première section réelle (mission 006).
- **Gel :** avant la première publication ; d'ici là, le plafond reste marqué « provisoire » dans le script.

## Dépend de / rouge attendu jusqu'à

- **Dépend de :** aucune.
- **Ordre de fusion :** 002 → 003.
- **PR en brouillon jusqu'à :** —
- **CI rouge attendue :** les essais échouent tant que la mission 003 n'a pas livré le script ; rouge justifié jusqu'à la fusion de 003.

## Tests

- **Comment saura-t-on que c'est juste :** au moins un cas conforme et un cas fautif pour chaque règle de l'ADR 0002 : marqueur absent, état inconnu, clé absente du registre, barre verticale dans une cellule, terme interdit hors exception, terme interdit couvert par une exception, lien interne cassé, trop de transitions.

## Terrain

- **Échantillon que Pascal vérifiera :** la liste des cas, lue en deux minutes : Pascal dit s'il manque un cas qui lui importe.

## Qui veille, qui tranche

- **Relecteur :** `relecteur`, puis Pascal.
- **Critère d'arrêt de la relecture :** 3 allers-retours ; au-delà, la décision remonte à Pascal.
- **Point de suivi :** au rendu de l'agent, puis après la relecture.
- **Qui tranche :** Pascal.

## Comment saura-t-on que ça marche ?

Le script de la mission 003 échoue sur chaque cas fautif avec un message qui nomme la règle.
