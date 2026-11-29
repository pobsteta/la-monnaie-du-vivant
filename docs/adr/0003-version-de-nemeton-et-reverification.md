# ADR 0003 — Version du paquet `nemeton` citée par le document, et revérification

- **Date :** 2026-11-29
- **Statut :** proposée
- **Proposée par :** Claude (orchestrateur)
- **Tranchée par :** Pascal

## La décision en une phrase

La section « Mesurer » cite une version étiquetée du paquet `nemeton` ; un instantané de ses familles et de ses indicateurs est gardé dans le dépôt, et la revérification se fait quand cet instantané ne concorde plus avec le paquet, contrôlé à chaque cycle de rédaction et avant chaque publication, et non à chaque version.

## Contexte

Le brief dit que, pour la mesure, « le code `nemeton` fait foi », que le document décrit les familles et leurs indicateurs « d'après une version précise du paquet, qu'il cite », et qu'« à chaque nouvelle version du paquet `nemeton`, l'orchestrateur compare » ([`brief.md`](../brief.md), critique 1). La spécification en fait le critère d'acceptation 4 ([`spec.md`](../spec.md) §6).

Constats faits le 29/11/2026 :

- **Le paquet sort une version presque chaque jour.** Les étiquettes du dépôt vont jusqu'à `v2026.11.49` : quarante-neuf versions en novembre 2026 (versionnage calendaire). La copie lue pour l'audit du 28/11 était au commit `e7eea90`, version `2026.11.47.9000` ; le lendemain, la tête du dépôt est au commit `87bf35d`.
- **Le dépôt annonce plusieurs numéros** : `2026.11.47.9000` dans `DESCRIPTION`, `v0.15.1.9000` dans son `CLAUDE.md`.
- **Le décompte tient dans le code** : la table `.INDICATOR_META` de `R/indicators-core.R` déclare 44 indicateurs, dont 13 conditionnels, en 12 familles (C 2, B 5, W 4, A 5, F 2, L 3, T 4, R 7, S 3, P 3, E 2, N 4), au commit `e7eea90`. Le tableau du `CLAUDE.md` du paquet n'en liste que 42.

Comparer le document au code « à chaque nouvelle version » voudrait donc dire le faire presque chaque jour, le plus souvent pour rien : la plupart des versions ne touchent ni aux familles ni à la liste des indicateurs.

Options envisagées :

| Option | Forme | Pour | Contre |
|---|---|---|---|
| A | Citer une étiquette de version, et recomparer à chaque nouvelle version (lecture stricte du brief) | Fidèle à la lettre du brief | Une comparaison par jour, presque toujours vide ; l'orchestrateur n'est pas prévenu des sorties du paquet |
| B | Citer une étiquette ; garder un instantané des familles et des codes d'indicateurs ; ne revérifier que si l'instantané diverge du paquet, contrôlé à chaque cycle de rédaction et avant chaque publication | Travail seulement quand quelque chose a changé ; contrôle automatisable | S'écarte de la lettre du brief ; entre deux contrôles, le document peut être en retard sans qu'on le sache |
| C | Ne citer aucune version : renvoyer « à la version courante » | Rien à tenir | Le document n'est plus vérifiable ; contraire au brief |
| D | Faire produire la section « Mesurer » par le paquet lui-même | Aucune divergence possible | Modifie `nemeton`, ce que le brief exclut |
| E (la plus étrange) | Geler une copie du paquet dans ce dépôt | Tout sous la main | Copie de code : contraire à « un lien plutôt qu'une copie » |

Proposition : l'option B, avec ces règles.

1. **Version citée** : une étiquette publiée du dépôt `pobsteta/nemeton` (par exemple `v2026.11.49`), avec son commit. Jamais une version de développement en `.9000`.
2. **Instantané** `livre/nemeton-reference.json` : l'étiquette, le commit, la date, les douze familles avec leur nom, et la liste des codes d'indicateurs avec leur caractère conditionnel, tirés de `.INDICATOR_META` et de la table des familles du paquet. C'est la seule chose recopiée du code ; le reste du document y renvoie.
3. **Contrôle** : `outils/comparer_nemeton.py`, Python sans dépendance, lit le fichier `R/indicators-core.R` du paquet à une étiquette donnée et le compare à l'instantané. Il tient le critère d'acceptation 4.
4. **Déclencheurs** : l'orchestrateur lance le contrôle au début de chaque cycle de rédaction et avant chaque publication du document, contre la dernière étiquette du paquet. S'il y a un écart, il le signale à Pascal, qui décide de la mise à jour.
5. **Ce que le contrôle ne voit pas** : un indicateur dont le code ne change pas mais dont le calcul change. Le document ne décrit pas les calculs, il y renvoie ; le risque est donc assumé.
6. **Correction du brief** : « à chaque nouvelle version du paquet » devient « à chaque cycle de rédaction et avant chaque publication ».

## Le crible FRANCE

| Lettre | Question | Réponse (une ligne) | Ce que ça coûte | Prêts à payer ? |
|---|---|---|---|---|
| **F**rugale | La solution la plus simple qui tienne ? | Un fichier d'instantané et un script de comparaison | Un fichier de plus à tenir | À trancher par Pascal |
| **R**esponsable | Qui fait quoi ? | L'orchestrateur lance le contrôle ; Pascal décide de la mise à jour | Si l'orchestrateur oublie un cycle, personne d'autre ne le fait | À trancher par Pascal |
| **A**nticiper | Et si l'imprévu arrive ? | Si le paquet renomme sa table ou change de structure, le script échoue bruyamment plutôt que de dire « conforme » | Dépendance à la forme d'un fichier du paquet, qui n'est pas un contrat | À trancher par Pascal |
| **N**ovateur | Toutes les idées écoutées ? | Cinq options, dont la génération par le paquet et la copie gelée | — | — |
| **C**oût | Que coûte la décision à l'ensemble ? | Un contrôle par cycle au lieu d'un par jour | Le document peut retarder de plusieurs versions entre deux contrôles | À trancher par Pascal |
| **É**cologique | Que réutilise-t-on, qui pourra réutiliser ? | La table du paquet, sans la modifier ; l'instantané peut servir à `nemetonplateforme` | — | — |

## Valeurs sacrifiées

- **La lettre du brief** (« à chaque nouvelle version »), au profit d'un contrôle qui a lieu réellement.
- **La fraîcheur** : entre deux cycles, le document peut citer une version dépassée.

## Sources

- [`docs/brief.md`](../brief.md), « Critique 1 — qui fait foi, et qui vérifie ».
- [`docs/spec.md`](../spec.md) §6, critère 4.
- Dépôt `pobsteta/nemeton` : étiquettes relevées le 29/11/2026 par `git ls-remote --tags` (dernière : `v2026.11.49`) ; tête au commit `87bf35d` ; au commit `e7eea90` : `DESCRIPTION` (Version 2026.11.47.9000), `CLAUDE.md` (v0.15.1.9000, tableau des familles), `R/indicators-core.R` (table `.INDICATOR_META`, 44 lignes, 13 conditionnelles ; fonction `list_indicators()` l. 417), `NEWS.md` (première entrée : 2026.11.47, 28/11/2026).

## Question de contrôle

Cette décision tient-elle nos six valeurs, et que sommes-nous prêts à payer pour cela ?
