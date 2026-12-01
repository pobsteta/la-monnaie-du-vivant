# Mesurer : la méthode Néméton

## Ce qui fait foi

Pour la mesure, le code du paquet `nemeton` fait foi. Cette section décrit la méthode d'après une version publiée du paquet, qu'elle cite. Elle ne recopie pas ce que le code sait dire lui-même : elle y renvoie. — *existe* [@pascal-2026-11-28-autorite-code-document ; @pascal-2026-11-29-version-nemeton]

Les familles durent, les indicateurs changent. Pascal l'a dit ainsi : « À terme seule les familles comptent car les indicateurs les constituants vont évoluer avec le temps ». Le corps de la section ne porte donc que les familles et les principes. Les chiffres liés à la version sont réunis dans un seul paragraphe daté, à la fin. — *existe* [@pascal-2026-11-28-seules-les-familles-comptent ; @pascal-2026-12-01-chiffres-de-version]

La version citée et l'empreinte des fichiers du paquet que décrit cette section sont tenues dans le [fichier de référence](nemeton-reference.json). Un contrôle automatique compare chaque jour ces fichiers à la dernière version publiée du paquet. Quand ils diffèrent, il le signale à Pascal, qui décide de la mise à jour de la section ([ADR 0003](../docs/adr/0003-version-de-nemeton-et-reverification.md)). — *existe* [@pascal-2026-11-29-version-nemeton]

## Les douze familles

Le paquet range la mesure en douze familles. Chacune porte une lettre et un nom, le champ `name_fr` de la table des familles, que le paquet donne pour la source unique des codes et des noms. L'ordre est celui du paquet : C, B, W, A, F, L, T, R, S, P, E, N. — *existe* [@nemeton-indicator-config, l. 1 à 509, 580 et 618 ; @pascal-2026-11-29-noms-des-familles]

Le tableau donne deux lignes par famille. La vocation dit ce que la famille a pour objet : c'est la décision de Pascal. La mesure dit ce que le paquet calcule pour cette famille à la version citée. — *existe* [@pascal-2026-12-01-vocations-des-familles ; @pascal-2026-11-29-version-nemeton]

| Lettre | Famille | Vocation ou mesure | État et sources |
|---|---|---|---|
| C | Carbone & Vitalité | Vocation : le carbone que la forêt retient et la vigueur qui lui permet de continuer à le retenir. | *spécifié* [@pascal-2026-12-01-vocations-des-familles] |
| C | Carbone & Vitalité | Mesure : le carbone de la biomasse aérienne et la vitalité de la végétation. | *existe* [@nemeton-indicator-config, l. 2 à 40] |
| B | Biodiversité | Vocation : la capacité de la forêt à accueillir le vivant dans toute sa diversité. | *spécifié* [@pascal-2026-12-01-vocations-des-familles] |
| B | Biodiversité | Mesure : des conditions d'habitat pour le vivant, non des espèces. | *existe* [@nemeton-indicator-config, l. 41 à 87] |
| W | Eau | Vocation : ce que la forêt fait à l'eau, et ce que l'eau fait à la forêt. | *spécifié* [@pascal-2026-12-01-vocations-des-familles] |
| W | Eau | Mesure : la présence de l'eau autour de la parcelle et la sécheresse de l'air sous le couvert. | *existe* [@nemeton-indicator-config, l. 89 à 129] |
| A | Air & Microclimat | Vocation : comment la forêt tempère le climat local et protège l'air qui l'entoure. | *spécifié* [@pascal-2026-12-01-vocations-des-familles] |
| A | Air & Microclimat | Mesure : l'effet tampon du couvert sur la chaleur, et l'éloignement aux sources de pollution. | *existe* [@nemeton-indicator-config, l. 131 à 177] |
| F | Fertilité des Sols | Vocation : le sol forestier, sa fertilité et sa tenue. | *spécifié* [@pascal-2026-12-01-vocations-des-familles] |
| F | Fertilité des Sols | Mesure : la fertilité du sol et sa résistance à l'érosion. | *existe* [@nemeton-indicator-config, l. 179 à 212] |
| L | Paysage | Vocation : la place de la parcelle dans son paysage et la cohérence du massif. | *spécifié* [@pascal-2026-12-01-vocations-des-familles] |
| L | Paysage | Mesure : l'effet des lisières, le morcellement des massifs voisins et la variété de la mosaïque forestière. | *existe* [@nemeton-indicator-config, l. 214 à 248] |
| T | Dynamique Temporelle | Vocation : la forêt dans la durée, son histoire, ses changements, sa trajectoire. | *spécifié* [@pascal-2026-12-01-vocations-des-familles] |
| T | Dynamique Temporelle | Mesure : l'ancienneté de l'état boisé et les changements récents du couvert, coupes et croissance comprises. | *existe* [@nemeton-indicator-config, l. 250 à 290] |
| R | Risques & Résilience | Vocation : les aléas qui menacent la forêt et sa capacité à s'en relever. | *spécifié* [@pascal-2026-12-01-vocations-des-familles] |
| R | Risques & Résilience | Mesure : l'exposition et la sensibilité du peuplement aux aléas. | *existe* [@nemeton-indicator-config, l. 292 à 350] |
| S | Social & Récréatif | Vocation : ce que la forêt offre aux personnes, accueil, usages, ressourcement. | *spécifié* [@pascal-2026-12-01-vocations-des-familles] |
| S | Social & Récréatif | Mesure : la proximité aux voies et aux habitants. | *existe* [@nemeton-indicator-config, l. 352 à 394] |
| P | Production | Vocation : le bois que la forêt peut fournir durablement. | *spécifié* [@pascal-2026-12-01-vocations-des-familles] |
| P | Production | Mesure : le volume sur pied, le potentiel de la station, la qualité du bois et le revenu net des aléas. | *existe* [@nemeton-indicator-config, l. 396 à 436] |
| E | Énergie & Climat | Vocation : la part que la forêt prend à l'énergie et au climat. | *spécifié* [@pascal-2026-12-01-vocations-des-familles] |
| E | Énergie & Climat | Mesure : le bois-énergie disponible et les émissions fossiles que son usage éviterait, l'un et l'autre déduits du volume de bois. | *existe* [@nemeton-indicator-config, l. 438 à 466 ; @nemeton-normalization, l. 679 à 695] |
| N | Naturalité | Vocation : combien la forêt est proche d'une forêt peu touchée par l'homme. | *spécifié* [@pascal-2026-12-01-vocations-des-familles] |
| N | Naturalité | Mesure : l'éloignement des infrastructures, la continuité du couvert et la ressemblance à des forêts peu perturbées. | *existe* [@nemeton-indicator-config, l. 468 à 508] |

Les indicateurs ne sont pas recopiés ici : ni leur liste, ni leurs libellés, ni leurs fiches. Le paquet les donne par trois fonctions, que sa documentation déclare stables : `indicator_families()`, `indicator_labels()` et `list_indicators()`. Le score de chaque famille sort dans une colonne au nom fixe, `famille_carbone` pour C par exemple, que `indicator_families()` donne aussi. — *existe* [@nemeton-indicator-config, l. 657, 681, 877 et 899 ; @nemeton-indicators-core, l. 400 et 417 ; @nemeton-family-system, l. 16 à 29 et 35 à 37]

## De l'indicateur à la famille : la normalisation

Une tonne de carbone, un mètre cube et une distance ne se comparent pas. Le paquet ramène donc chaque indicateur sur une même échelle, de 0 à 100, avant de l'agréger. Plus le score est haut, plus l'état est favorable. — *existe* [@nemeton-family-system, l. 269 et 270 ; @nemeton-normalization, l. 641 et 738 à 743]

Chaque indicateur a sa propre règle : une borne, une échelle adaptée à sa grandeur, ou une inversion quand la valeur brute monte avec le danger, comme le risque de feu. Pour le score de famille, la règle tient à l'indicateur. Elle ne dépend pas des autres parcelles du lot calculé. — *existe* [@nemeton-normalization, l. 641 à 876 ; @nemeton-family-system, l. 229 à 236]

Un indicateur sans règle est seulement borné entre 0 et 100. Le paquet le signale alors par un avertissement, au lieu de fausser le score en silence. — *existe* [@nemeton-normalization, l. 879 à 890 ; @nemeton-family-system, l. 289 à 300]

Le score d'une famille est, par défaut, la moyenne des scores de ses indicateurs disponibles. Le paquet admet d'autres pondérations et d'autres méthodes d'agrégation. L'indice général est la moyenne des scores des familles. — *existe* [@nemeton-family-system, l. 133 à 139, 164 à 166 et 337 à 345 ; @nemeton-ndp, l. 640 à 643]

Le livre en donne la raison et la limite : un score de 0 à 100 rend les profils comparables, mais « la normalisation ne peut pas être définitive ». Les règles du paquet changent d'une version à l'autre. C'est pourquoi cette section n'en donne aucune valeur. — *existe* [@livre, ch. 18 §3.1, « la normalisation ne peut pas être définitive » ; @nemeton-normalization, l. 745 à 752]

## Le niveau de précision et la confiance

Le niveau de précision dit la qualité des données qui alimentent la mesure. Il ne change pas le nombre de familles : les douze sont toujours calculées, plus ou moins finement selon le niveau. — *existe* [@nemeton-ndp, l. 4 et 5]

Le paquet définit cinq niveaux, numérotés de 0 à 4. Ils sont cumulatifs : chacun suppose les données du précédent. Une parcelle prend le plus haut niveau dont toutes les données sont présentes. Des placettes relevées sur le terrain peuvent aussi relever son niveau. — *existe* [@nemeton-ndp, l. 27 à 68, 200 et 268 à 314]

Une donnée prédite par apprentissage automatique, une hauteur ou une essence par exemple, ne relève pas le niveau. Le paquet la signale à part. — *existe* [@nemeton-ndp, l. 201 et 202]

Chaque niveau porte un poids, pris dans la suite de Fibonacci. La confiance d'un niveau est la somme des poids jusqu'à lui, rapportée à la somme de tous les poids. Elle croît donc avec le niveau et atteint son plein au dernier. Le paquet donne ces valeurs par `ndp_table()`. — *existe* [@nemeton-ndp, l. 7, 27 à 68, 140 et 141, 178]

Quand toutes les familles viennent du même niveau, l'indice général est leur moyenne simple, et le niveau n'en donne que la confiance. Quand elles viennent de niveaux différents, chaque famille pèse selon le poids de son niveau. — *existe* [@nemeton-ndp, l. 640 à 646 et 749]

## Les sources de données

Chaque niveau se reconnaît aux données dont il dispose. — *existe* [@nemeton-ndp, l. 27 à 68]

| Niveau | Nom | Données qui le caractérisent | État et sources |
|---|---|---|---|
| 0 | Découverte | Données publiques : images satellitaires, climat, topographie | *existe* [@nemeton-ndp, l. 28 à 35] |
| 1 | Observation | LiDAR aérien, relief fin et orthophotographies | *existe* [@nemeton-ndp, l. 36 à 43] |
| 2 | Exploration | Prises de vue et LiDAR par drone | *existe* [@nemeton-ndp, l. 44 à 51] |
| 3 | Diagnostic | Inventaire de terrain | *existe* [@nemeton-ndp, l. 52 à 59] |
| 4 | Jumeau | Scanner terrestre ou modèle en trois dimensions | *existe* [@nemeton-ndp, l. 60 à 67] |

Un indicateur est de base quand les données publiques suffisent à le calculer. Il est conditionnel quand il lui faut une source de plus. Sans cette source, il rend une valeur absente et dit pourquoi, sans arrêter le calcul des autres. — *existe* [@nemeton-indicators-core, l. 376 à 383 et 179 à 185]

La liste des indicateurs conditionnels, avec la source qui manque à chacun, est donnée par `list_indicators()`. Les données de chaque niveau sont données par `get_ndp_level()`. — *existe* [@nemeton-indicators-core, l. 386 à 397 ; @nemeton-ndp, l. 72 à 91]

## VIVREENFORET

VIVREENFORET est le nom que ce document donne au système de mesure à douze dimensions. Ce nom n'est pas dans le code du paquet. — *spécifié* [@pascal-2026-11-28-vivreenforet ; @pascal-2026-12-01-vivreenforet-specifie]

Le livre fait de ce nom un acrostiche de douze lettres. Il le donne pour un mantra, non pour une définition ni pour un tableau d'indicateurs. Les lettres de l'acrostiche ne sont pas celles des familles. — *existe* [@livre, ch. 17 §5, « une forêt vaporeuse, infiltrante, vivante, racinaire, éponge, émissive, nocturne, forestière, oscillante, résonnante, étoilée, tellurique » ; @nemeton-indicator-config, l. 618]

## À la version citée

Au 1er décembre 2026, la version citée est l'étiquette `v2026.11.49` du paquet `nemeton` (commit `7e272f1`). Elle compte 45 indicateurs, dont 14 conditionnels. Le paquet n'y reconnaît pas de lui-même les niveaux de précision 3 et 4 : dans ses couches, il voit au plus le niveau 1, et dans le cache d'un projet, au plus le niveau 2. Les niveaux 3 et 4 ne sont atteints que si les relevés de terrain ou le scanner lui sont déclarés. — *existe* [@pascal-2026-12-01-chiffres-de-version ; @nemeton-indicators-core, l. 372 à 383 ; @nemeton-ndp, l. 268 à 314, 526, 553 et 629]
