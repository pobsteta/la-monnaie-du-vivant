# Mesurer : la méthode Néméton

Néméton mesure une unité d'analyse, une parcelle forestière par exemple. Il le fait au moyen d'indicateurs : chacun est une grandeur calculée pour l'unité à partir de couches de données géographiques. Chaque indicateur est ramené sur une échelle de 0 à 100. Les indicateurs d'une même famille donnent un score de famille, et les scores des familles un indice général. Le niveau de précision dit la qualité des données employées, et donc la confiance due au résultat. — *existe* [@nemeton-indicators-core, nemeton_compute() l. 1 à 7 et 50 ; @nemeton-family-system, create_family_index() l. 269 et 270 ; @nemeton-ndp, l. 4 et 5, compute_general_index() l. 640 et 641]

## Ce qui fait foi

Pour la mesure, le code du paquet `nemeton` fait foi. Cette section décrit la méthode d'après une version publiée du paquet, qu'elle cite. Elle ne recopie pas ce que le code sait dire lui-même : elle y renvoie. — *existe* [@pascal-2026-11-28-autorite-code-document ; @pascal-2026-11-29-version-nemeton]

Les familles durent, les indicateurs changent. Pascal l'a dit ainsi : « À terme seule les familles comptent car les indicateurs les constituants vont évoluer avec le temps ». Le corps de la section porte donc les familles, leur vocation, les principes de la mesure et, pour chaque famille, ce que le paquet mesure à la version citée. Les chiffres liés à la version sont réunis dans un seul paragraphe daté, à la fin. — *existe* [@pascal-2026-11-28-seules-les-familles-comptent ; @pascal-2026-12-01-chiffres-de-version]

La version citée est une étiquette, c'est-à-dire une version publiée et nommée du paquet. Elle est tenue dans le [fichier de référence](nemeton-reference.json), avec l'empreinte de chaque fichier que décrit cette section : un code qui change dès que le fichier change. Un [contrôle automatique](../.github/workflows/controle-nemeton.yml) lance chaque jour un [script de comparaison](../outils/comparer_nemeton.py) entre ces empreintes et la dernière version publiée du paquet. Quand elles diffèrent, il le signale à Pascal, qui décide de la mise à jour de la section ([ADR 0003](../docs/adr/0003-version-de-nemeton-et-reverification.md)). — *existe* [@pascal-2026-11-29-version-nemeton]

## Les douze familles

Le paquet range la mesure en douze familles. Chacune porte une lettre et un nom, le champ `name_fr` de la table des familles, que le paquet donne pour la source unique des codes et des noms. L'ordre est celui du paquet : C, B, W, A, F, L, T, R, S, P, E, N. — *existe* [@nemeton-indicator-config, INDICATOR_FAMILIES l. 1 à 509, indicator_families() l. 580, 618 et 619 ; @pascal-2026-11-29-noms-des-familles]

Le tableau donne deux lignes par famille. La vocation dit ce que la famille a pour objet : c'est la décision de Pascal. La mesure dit ce que le paquet calcule pour cette famille à la version citée. — *existe* [@pascal-2026-12-01-vocations-des-familles ; @pascal-2026-11-29-version-nemeton]

| Lettre | Famille | Vocation ou mesure | État et sources |
|---|---|---|---|
| C | Carbone & Vitalité | Vocation : le carbone que la forêt retient et la vigueur qui lui permet de continuer à le retenir. | *spécifié* [@pascal-2026-12-01-vocations-des-familles] |
| C | Carbone & Vitalité | Mesure : le carbone de la biomasse aérienne et la vitalité de la végétation. | *existe* [@nemeton-indicator-config, INDICATOR_FAMILIES l. 2 à 40] |
| B | Biodiversité | Vocation : la capacité de la forêt à accueillir le vivant dans toute sa diversité. | *spécifié* [@pascal-2026-12-01-vocations-des-familles] |
| B | Biodiversité | Mesure : le statut de protection, la structure du peuplement, sa connexion aux milieux voisins et sa diversité vue d'en haut. | *existe* [@nemeton-indicator-config, INDICATOR_FAMILIES l. 41 à 87] |
| W | Eau | Vocation : ce que la forêt fait à l'eau, et ce que l'eau fait à la forêt. | *spécifié* [@pascal-2026-12-01-vocations-des-familles] |
| W | Eau | Mesure : l'eau dans et autour de la parcelle, et la sécheresse de l'air sous le couvert. | *existe* [@nemeton-indicator-config, INDICATOR_FAMILIES l. 89 à 129] |
| A | Air & Microclimat | Vocation : comment la forêt tempère le climat local et protège l'air qui l'entoure. | *spécifié* [@pascal-2026-12-01-vocations-des-familles] |
| A | Air & Microclimat | Mesure : l'effet tampon du couvert sur la chaleur, et l'éloignement aux sources de pollution. | *existe* [@nemeton-indicator-config, INDICATOR_FAMILIES l. 131 à 177] |
| F | Fertilité des Sols | Vocation : le sol forestier, sa fertilité et sa tenue. | *spécifié* [@pascal-2026-12-01-vocations-des-familles] |
| F | Fertilité des Sols | Mesure : la fertilité du sol et sa résistance à l'érosion. | *existe* [@nemeton-indicator-config, INDICATOR_FAMILIES l. 179 à 212] |
| L | Paysage | Vocation : la place de la parcelle dans son paysage et la cohérence du massif. | *spécifié* [@pascal-2026-12-01-vocations-des-familles] |
| L | Paysage | Mesure : l'effet des lisières, le morcellement des massifs voisins et la variété de la mosaïque forestière. | *existe* [@nemeton-indicator-config, INDICATOR_FAMILIES l. 214 à 248] |
| T | Dynamique Temporelle | Vocation : la forêt dans la durée, son histoire, ses changements, sa trajectoire. | *spécifié* [@pascal-2026-12-01-vocations-des-familles] |
| T | Dynamique Temporelle | Mesure : l'ancienneté de l'état boisé et les changements récents du couvert, coupes et croissance comprises. | *existe* [@nemeton-indicator-config, INDICATOR_FAMILIES l. 250 à 290] |
| R | Risques & Résilience | Vocation : les aléas qui menacent la forêt et sa capacité à s'en relever. | *spécifié* [@pascal-2026-12-01-vocations-des-familles] |
| R | Risques & Résilience | Mesure : l'exposition et la sensibilité du peuplement aux aléas, la pression du gibier et le dépérissement constaté. | *existe* [@nemeton-indicator-config, INDICATOR_FAMILIES l. 292 à 350] |
| S | Social & Récréatif | Vocation : ce que la forêt offre aux personnes, accueil, usages, ressourcement. | *spécifié* [@pascal-2026-12-01-vocations-des-familles] |
| S | Social & Récréatif | Mesure : la proximité aux voies, aux bâtiments et à la population. | *existe* [@nemeton-indicator-config, INDICATOR_FAMILIES l. 352 à 394] |
| P | Production | Vocation : le bois que la forêt peut fournir durablement. | *spécifié* [@pascal-2026-12-01-vocations-des-familles] |
| P | Production | Mesure : le volume sur pied, le potentiel de la station, la qualité du bois et le rendement du capital sur pied, net des pertes attendues des aléas. | *existe* [@nemeton-indicator-config, INDICATOR_FAMILIES l. 396 à 436] |
| E | Énergie & Climat | Vocation : la part que la forêt prend à l'énergie et au climat. | *spécifié* [@pascal-2026-12-01-vocations-des-familles] |
| E | Énergie & Climat | Mesure : le bois-énergie disponible et les émissions fossiles que son usage éviterait, les secondes déduites du premier. | *existe* [@nemeton-indicator-config, INDICATOR_FAMILIES l. 438 à 466] |
| N | Naturalité | Vocation : combien la forêt est proche d'une forêt peu touchée par l'homme. | *spécifié* [@pascal-2026-12-01-vocations-des-familles] |
| N | Naturalité | Mesure : l'éloignement des infrastructures, la continuité du couvert, un score de naturalité d'ensemble et la ressemblance à des forêts peu perturbées. | *existe* [@nemeton-indicator-config, INDICATOR_FAMILIES l. 468 à 508] |

Pour les indicateurs eux-mêmes, leur liste, leurs libellés et leurs fiches, le paquet fournit trois fonctions que sa documentation déclare stables : `indicator_families()`, `indicator_labels()` et `list_indicators()`. Le score de chaque famille sort dans une colonne au nom fixe, `famille_carbone` pour C par exemple, que `indicator_families()` donne aussi. — *existe* [@nemeton-indicator-config, indicator_families() l. 657 et 681, indicator_labels() l. 877 et 899 ; @nemeton-indicators-core, list_indicators() l. 400 et 417 ; @nemeton-family-system, FAMILLE_NMT_MAP l. 16 à 29, get_famille_col() l. 35 à 40]

## De l'indicateur à la famille : la normalisation

Une tonne de carbone, un mètre cube et une distance ne se comparent pas. Le paquet ramène donc chaque indicateur sur une même échelle, de 0 à 100, avant de l'agréger. Plus le score est haut, plus l'état est favorable. — *existe* [@nemeton-family-system, create_family_index() l. 269 et 270 ; @nemeton-normalization, normalize_indicator() l. 641 et 738 à 743]

Chaque indicateur a sa propre règle : une borne, une échelle adaptée à sa grandeur, ou une inversion quand la valeur brute monte avec le danger, comme le risque de feu. Quand la valeur brute de l'indicateur est fournie, le score de famille suit cette règle, et non un étalement entre les parcelles du lot calculé. — *existe* [@nemeton-normalization, normalize_indicator() l. 641 à 876 ; @nemeton-family-system, create_family_index() l. 229 à 236]

Un indicateur sans règle est seulement borné entre 0 et 100. Le paquet avertit dans deux cas : un indicateur des familles qu'il n'a pas déclaré déjà exprimé de 0 à 100, ou une colonne sans règle dont des valeurs sortent de cette échelle. — *existe* [@nemeton-normalization, normalize_indicator() l. 879 à 890 ; @nemeton-family-system, create_family_index() l. 289 à 300]

Le score d'une famille est, par défaut, la moyenne des scores de ses indicateurs disponibles : un indicateur sans valeur est écarté. Le paquet admet d'autres pondérations et d'autres méthodes d'agrégation. — *existe* [@nemeton-family-system, create_family_index() l. 117, 133 à 139, 164 à 166 et 350 à 359]

Le livre en donne la raison et la limite : un score de 0 à 100 rend les profils comparables, mais « la normalisation ne peut pas être définitive ». Les règles du paquet changent d'une version à l'autre. Leurs valeurs se lisent dans le code, par `normalize_indicator()`. — *existe* [@livre, ch. 18 §3.1, « la normalisation ne peut pas être définitive » ; @nemeton-normalization, normalize_indicator() l. 745 à 752]

## Le niveau de précision et la confiance

Le niveau de précision dit la qualité des données qui alimentent la mesure. Il ne change pas le nombre de familles : les douze sont toujours calculées, plus ou moins finement selon le niveau. — *existe* [@nemeton-ndp, l. 4 et 5]

Le paquet définit cinq niveaux, numérotés de 0 à 4. Le niveau s'établit pour l'ensemble du jeu de données, non parcelle par parcelle. Chaque niveau suppose le précédent et exige sa propre donnée : le LiDAR aérien, un relevé laser fait d'avion, au niveau 1 ; des images ou un LiDAR de drone au niveau 2 ; un inventaire de terrain au niveau 3 ; un scanner terrestre ou un modèle en trois dimensions au niveau 4. Des placettes relevées sur le terrain peuvent aussi porter le jeu de données à un niveau intermédiaire. — *existe* [@nemeton-ndp, NDP_LEVELS l. 27 à 68, detect_ndp() l. 196 à 198, 218 à 223, 266 à 276 et 288 à 312]

Une donnée prédite par apprentissage automatique, une hauteur ou une essence par exemple, ne relève pas le niveau. Le paquet la signale à part. — *existe* [@nemeton-ndp, detect_ndp() l. 201, 202, 229 et 230]

Chaque niveau porte un poids, pris dans la suite de Fibonacci. La confiance d'un niveau est la somme des poids jusqu'à lui, rapportée à la somme de tous les poids. Elle croît donc avec le niveau et atteint son plein au dernier. Le paquet donne ces valeurs par `ndp_table()`. — *existe* [@nemeton-ndp, l. 7, NDP_LEVELS l. 27 à 68, get_ndp_confidence() l. 140 et 141, ndp_table() l. 178]

L'indice général est la moyenne des scores des familles disponibles. Quand toutes viennent du même niveau de précision, c'est une moyenne simple, et le niveau n'en donne que la confiance. Quand elles viennent de niveaux différents, chaque famille pèse selon le poids de son niveau. — *existe* [@nemeton-ndp, compute_general_index() l. 638 à 646, compute_general_index_mixed() l. 749]

## Les sources de données

Chaque niveau se reconnaît aux données qu'il réunit. — *existe* [@nemeton-ndp, NDP_LEVELS l. 27 à 68]

| Niveau | Nom | Données du niveau | État et sources |
|---|---|---|---|
| 0 | Découverte | Données publiques : images satellitaires, climat, BD TOPO, relief à 25 m, représentation issue d'un modèle de fondation | *existe* [@nemeton-ndp, NDP_LEVELS l. 28 à 35] |
| 1 | Observation | LiDAR aérien, relief fin et orthophotographies | *existe* [@nemeton-ndp, NDP_LEVELS l. 36 à 43] |
| 2 | Exploration | Prises de vue ou LiDAR par drone | *existe* [@nemeton-ndp, NDP_LEVELS l. 44 à 51] |
| 3 | Diagnostic | Inventaire de terrain | *existe* [@nemeton-ndp, NDP_LEVELS l. 52 à 59] |
| 4 | Jumeau | Scanner terrestre ou modèle en trois dimensions | *existe* [@nemeton-ndp, NDP_LEVELS l. 60 à 67] |

Un indicateur est de base quand les couches de base du niveau 0 suffisent à le calculer. Il est conditionnel quand il lui faut une source que ces couches ne fournissent pas. Sans cette source, il rend une valeur absente et dit pourquoi, sans arrêter le calcul des autres. — *existe* [@nemeton-indicators-core, list_indicators() l. 376 à 384, nemeton_compute() l. 179 à 185]

La liste des indicateurs conditionnels, avec la source qui manque à chacun, est donnée par `list_indicators()`. Les données de chaque niveau sont données par `get_ndp_level()`. — *existe* [@nemeton-indicators-core, list_indicators() l. 386 à 397 ; @nemeton-ndp, get_ndp_level() l. 72 à 91]

## VIVREENFORET

VIVREENFORET est le nom que ce document donne au système de mesure à douze dimensions. — *spécifié* [@pascal-2026-11-28-vivreenforet]

Sous cette graphie, ce nom n'est pas dans le code du paquet. — *spécifié* [@pascal-2026-12-01-vivreenforet-specifie]

Le livre fait de ce nom un acrostiche de douze lettres. Il le donne non pas pour une définition précise, mais pour un mantra, et dit qu'il n'a pas vocation à être un tableau d'indicateurs. Ses lettres ne désignent pas les familles, même là où une lettre est aussi celle d'une famille. — *existe* [@livre, ch. 17 §5, « une forêt vaporeuse, infiltrante, vivante, racinaire, éponge, émissive, nocturne, forestière, oscillante, résonnante, étoilée, tellurique » ; @nemeton-indicator-config, indicator_families() l. 618 et 619]

## À la version citée

Au 1er décembre 2026, la version citée est l'étiquette `v2026.11.49` du paquet `nemeton` (commit `7e272f1`). Elle compte 45 indicateurs, dont 14 conditionnels. À cette version, le paquet n'établit pas seul les niveaux de précision les plus élevés. À partir des couches qu'il télécharge, il reconnaît au plus le niveau 1. À partir des fichiers déjà enregistrés dans un projet, il reconnaît au plus le niveau 2. Les niveaux 3 et 4 ne sont atteints que si les relevés de terrain ou le scanner lui sont déclarés avec les données. À chaque nouvelle version citée, les douze lignes « Mesure » du tableau des familles se relisent contre le code. — *existe* [@pascal-2026-12-01-chiffres-de-version ; @pascal-2026-11-29-version-nemeton ; @nemeton-indicators-core, list_indicators() l. 372 à 384 ; @nemeton-ndp, detect_ndp() l. 266 à 312, l. 507, 526, 553, 598 et 629]
