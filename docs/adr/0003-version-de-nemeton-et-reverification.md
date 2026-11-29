# ADR 0003 — Version du paquet `nemeton` citée par le document, et revérification

- **Date :** 2026-11-29
- **Statut :** acceptée par Pascal le 2026-11-29 (version 2, après la critique du contradicteur)
- **Proposée par :** Claude (orchestrateur)
- **Tranchée par :** Pascal

## La décision en une phrase

La section « Mesurer » cite une version étiquetée du paquet `nemeton` ; chaque jour, un contrôle automatique tenu dans ce dépôt compare les fichiers du paquet que le document décrit, entre la version citée et la dernière version publiée, et ouvre un signalement à Pascal dès qu'ils diffèrent.

## Contexte

Le brief dit que, pour la mesure, « le code `nemeton` fait foi », que le document décrit les familles et leurs indicateurs « d'après une version précise du paquet, qu'il cite », et que la comparaison se refait « à chaque nouvelle version du paquet » ([`brief.md`](../brief.md), critiques 1 et 5). La spécification en fait le critère d'acceptation 4 ([`spec.md`](../spec.md) §6). **Cette ADR ne modifie pas le brief** : elle dit comment tenir sa règle.

Une première version proposait de ne comparer qu'à chaque cycle de rédaction. Le contradicteur l'a critiquée le 29/11/2026 (voir `pilotage/journal.md`), et Pascal a retenu à la place un contrôle automatique quotidien.

Constats, chacun avec sa version :

| Constat | À quelle version | Source |
|---|---|---|
| 44 indicateurs, dont 13 conditionnels ; famille P : 3 | Commit `e7eea90`, version de développement `2026.11.47.9000`, non étiquetée | `R/indicators-core.R`, table `.INDICATOR_META` |
| 45 indicateurs, dont 14 conditionnels ; famille P : 4 (P4 ajouté) | Étiquette `v2026.11.49`, commit `7e272f1` | Même table ; `NEWS.md` de l'étiquette |
| Douze familles ; leur nom français est le champ `name_fr` | Les deux | `R/indicator-config.R`, liste `INDICATOR_FAMILIES`, que le paquet désigne comme source unique |
| Fonctions officielles pour lister familles et indicateurs : `list_indicators()`, `indicator_families()`, `indicator_labels()` | `v2026.11.49` | `NAMESPACE` l. 227, 228, 244 |
| 49 étiquettes `v2026.11.*`, sorties par rafales, jusqu'à plusieurs par jour ; chaque étiquette crée une publication GitHub | Relevé du 29/11/2026 | `git ls-remote --tags` ; `.github/workflows/release.yml` |
| Le `CLAUDE.md` du paquet annonce `v0.15.1.9000` et nomme les familles autrement que le code (« Eau & Régulation », « Social & Usages », « Production & Économie » contre « Eau », « Social & Récréatif », « Production ») | `e7eea90` | `CLAUDE.md` du paquet ; `R/indicator-config.R` |

Entre la lecture du paquet pour l'audit (28/11) et la rédaction de cette ADR (29/11), un indicateur est donc apparu. Un contrôle espacé ne tient pas la « cohérence totale » demandée par Pascal en tête du brief.

Options envisagées :

| Option | Forme | Pour | Contre |
|---|---|---|---|
| A | Comparer à la main à chaque version | Lettre du brief | Jusqu'à plusieurs fois par jour ; repose sur la présence de l'orchestrateur |
| B | Comparer à chaque cycle de rédaction (version 1 de cette ADR) | Peu de travail | Démentie le jour même par l'arrivée de P4 ; modifie le brief |
| C | Appeler les fonctions officielles du paquet par `Rscript` et comparer leur sortie | Utilise le contrat stable du paquet | Installer R et les dépendances géospatiales du paquet à chaque contrôle : lourd et lent |
| D | Analyser le fichier source R avec un script Python | Sans R | Analyse fragile d'un fichier qui n'est pas un contrat |
| **E** | **Surveiller les fichiers décrits : comparer leur empreinte entre la version citée et la dernière version, chaque jour, sans les analyser ; en cas d'écart, signalement avec la différence et l'extrait de `NEWS.md`** | Simple, robuste, sans R ; voit aussi un calcul qui change | Signale aussi des changements sans effet sur le document : un humain doit juger |
| F | Faire produire la section par le paquet, ou geler une copie du paquet ici | Aucune divergence | Modifie `nemeton` ou copie du code : exclus par le brief |

Proposition : l'option E, avec ces règles.

1. **Version citée** : une étiquette publiée de `pobsteta/nemeton`, avec son commit, jamais une version de développement en `.9000`. Aucun chiffre du paquet n'est écrit sans son étiquette.
2. **Fichiers surveillés**, ceux que la section « Mesurer » décrit : `R/indicator-config.R` (familles et indicateurs), `R/indicators-core.R` (métadonnées, caractère conditionnel), `R/ndp.R` (niveau de précision), `R/normalization.R` (normalisation), `R/family-system.R` (agrégation). La liste est tenue dans le fichier de référence et s'allonge si la section décrit autre chose.
3. **Fichier de référence** `livre/nemeton-reference.json` : l'étiquette citée, son commit, la date, la liste des fichiers surveillés et leur empreinte à cette étiquette. Rien du code n'est recopié.
4. **Les noms qui font foi** sont ceux du code (`name_fr`). Le brief sera corrigé sur trois noms de familles (W, S, P) ; l'écart entre le code et le `CLAUDE.md` du paquet va à l'annexe C.
5. **Contrôle quotidien** : une automatisation planifiée dans ce dépôt (GitHub Actions) lit la dernière étiquette du paquet, compare les empreintes des fichiers surveillés à celles du fichier de référence et, en cas d'écart, ouvre un signalement (issue) avec la liste des fichiers changés, leur différence et les entrées de `NEWS.md` entre les deux étiquettes. Un seul signalement ouvert à la fois, mis à jour tant qu'il n'est pas traité.
6. **Suite d'un signalement** : Pascal décide. Si la section doit changer, une mission la met à jour, le relecteur vérifie le tableau des familles et le décompte contre le fichier du paquet à la nouvelle étiquette (critère d'acceptation 4), et le fichier de référence passe à cette étiquette.
7. **Rien n'est modifié dans `nemeton`.**

## Précisions du 29/11/2026 (décisions de Pascal, mission 004)

Elles précisent les points 5 et 6 sans les changer ; la troisième répond au coût nommé à la ligne « Anticiper » (une automatisation qui tombe en panne en silence).

- **Une panne du contrôle** s'écrit dans le signalement unique, sous un titre distinct (« contrôle en panne depuis le … »).
- **« Vu, sans effet »** : un signalement ne se traite pas en le fermant. Pour dire qu'une version ne touche pas le document, on l'inscrit dans `livre/nemeton-reference.json`, avec la raison ; tant que ce n'est pas fait, l'écart reste signalé.
- **Le signalement unique reste ouvert en permanence** et sert de tableau de bord : son titre porte l'état et la date du dernier contrôle (« à jour au … », « écart depuis le … », « contrôle en panne depuis le … »). Une date ancienne dit que le contrôle ne tourne plus. Cette décision remplace celle du matin même, selon laquelle le signalement se refermait seul. Fermé à la main, il est rouvert au contrôle suivant.

## Le crible FRANCE

| Lettre | Question | Réponse (une ligne) | Ce que ça coûte | Prêts à payer ? |
|---|---|---|---|---|
| **F**rugale | La solution la plus simple qui tienne ? | Comparer des empreintes de fichiers, sans analyser le code | Des signalements pour des changements parfois sans effet sur le document | Oui (Pascal, 29/11/2026) |
| **R**esponsable | Qui fait quoi ? | La machine détecte, Pascal décide, une mission met à jour, le relecteur vérifie | Un signalement à traiter par Pascal chaque fois que le paquet touche à ces fichiers : deux fois en deux jours fin novembre 2026 | Oui (Pascal, 29/11/2026) |
| **A**nticiper | Et si l'imprévu arrive ? | Un fichier renommé ou supprimé dans le paquet est un écart, donc signalé | Dépendance à GitHub Actions, service non libre ; si l'automatisation tombe en panne en silence, plus personne ne contrôle | Oui (Pascal, 29/11/2026) |
| **N**ovateur | Toutes les idées écoutées ? | Six options, dont l'appel des fonctions officielles du paquet | Les fonctions officielles, plus justes sur le fond, sont écartées pour leur poids | Oui (Pascal, 29/11/2026) |
| **C**oût | Que coûte la décision à l'ensemble ? | Une exécution courte par jour | Une automatisation de plus à entretenir dans ce dépôt | Oui (Pascal, 29/11/2026) |
| **É**cologique | Que réutilise-t-on, qui pourra réutiliser ? | Les étiquettes et le `NEWS.md` que le paquet publie déjà | Le fichier de référence ne sert qu'à ce dépôt | — |

## Valeurs sacrifiées

- **La justesse fine** : on détecte qu'un fichier a changé, pas ce que le changement signifie. Le jugement revient à Pascal.
- **L'indépendance** : le contrôle repose sur un service de GitHub.

## Sources

- [`docs/brief.md`](../brief.md), critiques 1 et 5 ; réponse d'abord de Pascal.
- [`docs/spec.md`](../spec.md) §3 (contenu de la section 3) et §6 (critère 4).
- Dépôt `pobsteta/nemeton` : étiquette `v2026.11.49` clonée et lue le 29/11/2026 (commit `7e272f1`, `DESCRIPTION`, `NAMESPACE`, `NEWS.md`, `R/indicators-core.R`, `R/indicator-config.R`) ; copie au commit `e7eea90` lue le 28/11/2026 ; `git ls-remote --tags` du 29/11/2026.
- Critique du contradicteur du 29/11/2026 et décision de Pascal du même jour, dans `pilotage/journal.md`.

## Question de contrôle

Cette décision tient-elle nos six valeurs, et que sommes-nous prêts à payer pour cela ?
