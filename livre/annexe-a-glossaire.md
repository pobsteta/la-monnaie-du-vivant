# Glossaire

Ce glossaire donne, pour chaque terme du document, sa définition, l'origine de cette définition, son état et ses sources. Il ne définit que ce qu'une source définit. Un terme que aucune source ne définit porte la mention « à trancher par Pascal », à l'état ouvert, et le glossaire n'y met aucune définition de sa main. — *existe* [@pascal-2026-11-28-terminologie]

L'origine de la définition est dite en quatre mots : « décidée » quand une décision de Pascal la donne, « constatée dans le code » quand le paquet `nemeton` à la version citée la donne, « citée du livre » ou « citée de Bultot » quand elle vient de ces deux textes, qui restent hors du dépôt. Les cinq états sont définis dans la [section 0](00-avertissement.md) ; ils ne sont pas recopiés ici. — *existe* [@pascal-2026-12-01-definition-des-etats ; @pascal-2026-11-28-livre-hors-depot]

## Mesurer

Les douze familles, leur vocation et leur mesure sont dans la [section 3](03-mesurer-la-methode-nemeton.md), tableau « Les douze familles » ; les cinq niveaux de précision sont dans le tableau « Les sources de données » de la même section. Le glossaire n'en recopie pas les lignes. — *existe* [@pascal-2026-11-28-ce-qui-fait-foi]

| Terme | Définition | Origine de la définition | État et sources |
|---|---|---|---|
| Néméton | La méthode de mesure de la forêt en douze dimensions. Le livre la présente comme « une façon cohérente de tenir ensemble ce que l'histoire a séparé ». | citée du livre | *existe* [@livre, ch. 16, « une façon cohérente de tenir ensemble ce que l'histoire a séparé » ; @nemeton-description, l. 10] |
| `nemeton` (le paquet) | Le paquet R qui met en œuvre la méthode. Son application Shiny est dans un autre paquet, `nemetonshiny`. | constatée dans le code | *existe* [@nemeton-description, l. 10, 17 et 18] |
| unité d'analyse | Ce que le paquet mesure : une parcelle forestière par exemple. | constatée dans le code | *existe* [@nemeton-indicators-core, nemeton_compute() l. 1 à 7] |
| indicateur | Une grandeur calculée pour une unité à partir de couches de données géographiques, puis ramenée sur une échelle de 0 à 100. | constatée dans le code | *existe* [@nemeton-indicators-core, nemeton_compute() l. 1 à 7 et 50] |
| indicateur de base | Un indicateur que les couches de base du niveau 0 suffisent à calculer. | constatée dans le code | *existe* [@nemeton-indicators-core, list_indicators() l. 376 à 384] |
| indicateur conditionnel | Un indicateur qui exige une source que les couches de base ne fournissent pas ; sans elle, il rend une valeur absente et le dit. | constatée dans le code | *existe* [@nemeton-indicators-core, list_indicators() l. 376 à 384] |
| famille | Un groupe d'indicateurs, avec une lettre et un nom. Les douze familles qui font foi sont celles du paquet. | décidée | *existe* [@nemeton-indicator-config, INDICATOR_FAMILIES l. 1 ; @pascal-2026-11-28-ce-qui-fait-foi] |
| vocation (d'une famille) | Ce que la famille a pour objet. Les douze vocations sont validées. | décidée | *spécifié* [@pascal-2026-12-01-vocations-des-familles] |
| rattachement à TAR ou à TSL | Règle : chacune des douze familles est rattachée à TAR, à TSL ou aux deux, d'après son sens. | décidée | *spécifié* [@pascal-2026-11-28-vocation-et-ouverture] |
| ouverture à l'émission | Règle : une famille ne donne lieu à des jetons que si ses indicateurs du moment mesurent un service que le gestionnaire peut améliorer. Ce constat est daté et refait à chaque version du paquet. | décidée | *spécifié* [@pascal-2026-11-28-vocation-et-ouverture] |
| score de famille | La moyenne, par défaut, des scores de ses indicateurs disponibles. | constatée dans le code | *existe* [@nemeton-family-system, create_family_index() l. 117 et 133 à 139] |
| indice général | La moyenne des scores des familles disponibles. | constatée dans le code | *existe* [@nemeton-ndp, compute_general_index() l. 638 à 646] |
| normalisation | Le passage de chaque indicateur à une échelle de 0 à 100 avant son agrégation. | constatée dans le code | *existe* [@nemeton-family-system, create_family_index() l. 269 et 270] |
| niveau de précision (NDP) | La qualité des données d'entrée, et non le nombre de familles calculées. Il y en a cinq, de 0 à 4. | constatée dans le code | *existe* [@nemeton-ndp, l. 4 et 5] |
| confiance (d'un niveau) | Le poids cumulé jusqu'au niveau, rapporté au total des poids, 12. | constatée dans le code | *existe* [@nemeton-ndp, get_ndp_confidence() l. 140 et 141] |
| poids de Fibonacci | Le poids d'un niveau de précision : 1, 1, 2, 3 et 5. | constatée dans le code | *existe* [@nemeton-ndp, l. 7] |
| VIVREENFORET | Le nom que ce document donne au système de mesure à douze dimensions. Le nom n'est pas dans le code du paquet. L'acrostiche du livre n'est pas une définition. | décidée | *spécifié* [@pascal-2026-11-28-vivreenforet ; @pascal-2026-12-01-vivreenforet-specifie ; @livre, ch. 17 §5, « non pas une définition précise, mais un mantra »] |
| PPP : Produire, Protéger, Partager | Le triangle qui sert de boussole, dont les douze dimensions sont la déclinaison. | décidée | *existe* [@pascal-2026-11-28-ppp ; @livre, ch. 17 §1, « la déclinaison fine de ce triangle »] |
| tenir les trois | Règle du projet pour les décisions de gestion des forêts. Pour JOURNAL, TAR, TSL et GFG, Produire, Protéger, Partager reste la boussole, sans être une règle qui s'impose à eux. | décidée | *spécifié* [@pascal-2026-12-02-tenir-les-trois ; @pascal-2026-12-02-boussole-sans-regle ; @livre, ch. 17 §1, « il propose de tenir les trois »] |

## Rémunérer : la monnaie et les jetons

La monnaie du vivant et les jetons sont des projets. Le glossaire les dit au futur ou par des noms, sauf quand il rapporte une décision. — *spécifié* [@pascal-2026-12-01-aucune-emission-decidee]

| Terme | Définition | Origine de la définition | État et sources |
|---|---|---|---|
| monnaie du vivant | Le nom de JOURNAL : JOURNAL est la monnaie du vivant. | décidée | *spécifié* [@pascal-2026-11-28-monnaie-du-vivant] |
| JOURNAL | Le projet de monnaie du vivant. Elle s'inspire de la théorie relative de la monnaie et en reprend le mécanisme, le Dividende Universel à taux fixe. Ses membres ne sont pas seulement des humains, mais aussi les hectares de forêt. | décidée | *spécifié* [@pascal-2026-11-28-monnaie-du-vivant ; @pascal-2026-11-28-hectare-membre] |
| théorie relative de la monnaie | La théorie de Stéphane Laborde, que le manuscrit de Bultot présente. Elle propose « de créer régulièrement de la nouvelle monnaie qui sera à tout moment partagée équitablement parmi l'ensemble des individus ». | citée de Bultot | *existe* [@texte-bultot-theorie-relative-de-la-monnaie, §3.3, « de créer régulièrement de la nouvelle monnaie qui sera à tout moment partagée équitablement parmi l'ensemble des individus »] |
| Dividende Universel | La part de nouvelle monnaie que chaque individu reçoit, la même pour tous. Le manuscrit de Bultot dit qu'elle « est alors appelée dividende universel ». | citée de Bultot | *existe* [@texte-bultot-theorie-relative-de-la-monnaie, §3.3, « est alors appelée dividende universel »] |
| dividende des vivants | Décision : JOURNAL est créée par le Dividende Universel de tous les êtres vivants de la forêt, l'homme compris. Pour les non-humains, il est versé au compte de leur forêt, dépensable pour elle seule, sous contrôle de la gouvernance. | décidée | *spécifié* [@pascal-2026-11-28-dividende-des-vivants] |
| taux de création (c) | Le taux est unique et fixe, hors de portée de la gouvernance. Une étude le fixe avant le lancement ; le document ne retient aucun chiffre. Le manuscrit de Bultot dit que le nombre c « est fixé une fois pour toutes lors de la mise en place de la monnaie ». | décidée | *spécifié* [@pascal-2026-11-28-taux-unique-et-fixe ; @texte-bultot-theorie-relative-de-la-monnaie, §3.3, « est fixé une fois pour toutes lors de la mise en place de la monnaie »] |
| Ğ1 (June) | La monnaie citée comme précédent. JOURNAL et la Ğ1 sont indépendantes, sans passerelle prévue. | décidée | *spécifié* [@pascal-2026-11-28-journal-et-g1] |
| membre | L'hectare de forêt est un membre. Il entre quand la forêt y est constatée et inscrite. Il sort quand la forêt ne peut plus y pousser. | décidée | *spécifié* [@pascal-2026-11-28-hectare-membre] |
| compte de forêt | Le compte où est versé le dividende d'un massif. Il ne peut être dépensé que pour ce massif, et un hectare ne peut être inscrit qu'une fois. Celui qui a la charge légale de la forêt engage la dépense. | décidée | *spécifié* [@pascal-2026-11-28-comptes-de-foret] |
| part | Le nombre de parts est fixe par hectare inscrit, identique pour toutes les forêts et sans lien avec les scores. Un humain vaut une part. Le nombre de parts est à fixer. | décidée | *spécifié* [@pascal-2026-11-28-parts-et-socle] |
| socle et complément | Le dividende est sans condition pour toute forêt inscrite. TAR et TSL s'y ajoutent, selon les progrès mesurés. | décidée | *spécifié* [@pascal-2026-11-28-parts-et-socle] |
| TAR | Un jeton de progrès, intitulé « Arbres & canopée ». Le livre dit : « TAR se concentre sur ce que l'on voit et ce que l'on ressent en premier lorsque l'on entre en forêt ». | décidée | *projeté* [@pascal-2026-11-28-tar-tsl ; @livre, ch. 19 §2.1, « TAR se concentre sur ce que l'on voit et ce que l'on ressent en premier lorsque l'on entre en forêt »] |
| TSL | Un jeton de progrès, intitulé « Sols & eau ». Le livre dit : « TSL plonge dans la profondeur et la lenteur ». | décidée | *projeté* [@pascal-2026-11-28-tar-tsl ; @livre, ch. 19 §2.2, « TSL plonge dans la profondeur et la lenteur »] |
| jeton de progrès | TAR et TSL sont des jetons de progrès. | décidée | *spécifié* [@pascal-2026-11-29-jetons-de-progres] |
| progrès | Le livre lie les émissions de TAR et de TSL à des « progrès marginaux », mesurés par l'évolution des scores d'une forêt d'une période à l'autre. | citée du livre | *spécifié* [@livre, ch. 19 §3.1, « Les émissions de TAR et de TSL sont liées à ces progrès marginaux » ; @pascal-2026-11-29-jetons-de-progres] |
| profil de référence | Un profil initial par forêt, puis la mesure des écarts. | citée du livre | *spécifié* [@livre, ch. 19 §3.1, « on calcule d'abord son profil 12D de référence » ; @pascal-2026-11-28-profil-de-reference] |
| établissement du profil de référence | La façon de l'établir et de le faire vérifier : à trancher par Pascal. | à trancher par Pascal | *ouvert* [@pascal-2026-11-28-profil-de-reference] |
| jeton | Sans définition décidée : à trancher par Pascal. | à trancher par Pascal | *ouvert* [@pascal-2026-11-29-jetons-de-progres] |
| émission | Aucune émission de JOURNAL, de TAR ou de TSL n'est décidée au 1er décembre 2026. Ce que le mot recouvre n'est pas défini : à trancher par Pascal. | à trancher par Pascal | *ouvert* [@pascal-2026-12-01-aucune-emission-decidee] |
| seuil de précision | Le niveau de précision minimal au-dessus duquel TAR et TSL pourront être émis, à fixer par GFG. Au niveau 0, aucune émission n'est possible. | décidée | *spécifié* [@pascal-2026-11-28-seuil-de-precision] |
| réserve de garantie | Le livre la dit « bloquée » : une part de chaque émission de TAR ou de TSL, destructible si les scores baissent durablement sans cause naturelle. La répartition de 80 % et 20 % reste une hypothèse de travail. | citée du livre | *ouvert* [@livre, ch. 19 §3.2, « Cette réserve est bloquée » ; @pascal-2026-11-28-reserve-de-garantie] |
| oracle | Le livre propose « pas une seule entité chargée de produire les scores Néméton, mais un réseau d'équipes ». | citée du livre | *ouvert* [@livre, ch. 19 §4.2, « pas une seule entité chargée de produire les scores Néméton, mais un réseau d'équipes »] |
| services écosystémiques | Le nom de ce que les jetons de progrès rémunèrent. Le document n'en donne pas d'autre définition : à trancher par Pascal. | à trancher par Pascal | *ouvert* [@pascal-2026-11-29-jetons-de-progres] |

## Gouverner : GFG

GFG est un projet de gouvernance. Le glossaire le dit comme les autres projets. — *spécifié* [@pascal-2026-11-28-gfg]

| Terme | Définition | Origine de la définition | État et sources |
|---|---|---|---|
| GFG | L'architecture de gouvernance à trois chambres, pas un jeton. Une carte de membre non cessible, une par personne, en sera l'outil d'accès. | décidée | *spécifié* [@pascal-2026-11-28-gfg] |
| gouvernance | Principe : la gouvernance ne se substitue ni au propriétaire ni au droit. | décidée | *spécifié* [@pascal-2026-11-29-gouvernance-ni-proprietaire-ni-droit] |
| chambre | Chacun des trois ensembles d'acteurs de GFG : HUM, FOR et EXP. Le livre dit qu'elles ont « chacune une légitimité partielle, jamais totale ». | décidée | *spécifié* [@pascal-2026-11-28-chambres ; @livre, ch. 20 §1.1, « chacune une légitimité partielle, jamais totale »] |
| HUM | La chambre des humains : habitants, usagers, citoyens. | citée du livre | *spécifié* [@pascal-2026-11-28-chambres ; @livre, ch. 20 §1.1, « chambre des humains : habitants, usagers, citoyens »] |
| FOR | La chambre des forestiers : propriétaires, gestionnaires, coopératives, opérateurs économiques. | citée du livre | *spécifié* [@pascal-2026-11-28-chambres ; @livre, ch. 20 §1.1, « chambre des forestiers : propriétaires, gestionnaires publics et privés »] |
| EXP | La chambre des experts et des communs. Elle comprend les institutions publiques. | citée du livre | *spécifié* [@pascal-2026-11-28-chambres ; @livre, ch. 20 §1.1, « mais aussi institutions publiques (agences de l'eau, parcs naturels, collectivités) »] |
| casquette | Chaque personne peut porter plusieurs casquettes ; au moment de voter, elle annonce celle sous laquelle elle s'exprime, et cette casquette est consignée. | citée du livre | *spécifié* [@livre, ch. 20 §1.2, « chaque personne peut porter plusieurs casquettes (HUM, FOR, EXP) » ; @pascal-2026-11-28-regle-de-vote] |
| règle de vote | Deux chambres sur trois pour les décisions structurantes ; quasi-unanimité ou quorum renforcé pour les plus sensibles ; argumentaires majoritaires et minoritaires publiés. | décidée | *spécifié* [@pascal-2026-11-28-regle-de-vote] |
| décision structurante | Sans définition décidée : à trancher par Pascal. | à trancher par Pascal | *ouvert* [@pascal-2026-11-28-regle-de-vote] |
| collège scientifique | Une instance que le livre dit « non pas un aréopage infaillible, mais un espace de controverse organisée ». | citée du livre | *projeté* [@pascal-2026-11-28-chambres ; @livre, ch. 18 §3.3, « non pas un aréopage infaillible, mais un espace de controverse organisée »] |

## Architecture

| Terme | Définition | Origine de la définition | État et sources |
|---|---|---|---|
| GroundForest | Un système distinct, alimenté par la plateforme Néméton. | décidée | *spécifié* [@pascal-2026-11-28-groundforest] |
| plateforme Néméton | Ce qui alimente GroundForest. Le dépôt `nemetonplateforme` n'a pas été lu : ce qu'il contient est non vérifié. | décidée | *spécifié* [@pascal-2026-11-28-groundforest] |
| blockchain | Un projet : elle sera réservée à JOURNAL, TAR, TSL, à l'accès à GFG et aux votes. Le choix de la chaîne est ouvert. | décidée | *projeté* [@pascal-2026-11-28-blockchain] |
| sommier | La décision sur la blockchain place les mesures et les preuves dans le sommier. Ce qu'est le sommier n'est pas défini : à trancher par Pascal. | à trancher par Pascal | *ouvert* [@pascal-2026-11-28-blockchain] |

## Lire le document

| Terme | Définition | Origine de la définition | État et sources |
|---|---|---|---|
| document de référence | Le document unique qui expose la mesure de la forêt en douze dimensions, puis les projets de rémunération (JOURNAL, TAR et TSL) et de gouvernance (GFG), en donnant pour chaque affirmation sa source et son statut. | décidée | *spécifié* [@pascal-2026-11-28-en-une-phrase] |
| état | L'un des cinq états d'une affirmation : existe, spécifié, projeté, ouvert, abandonné. Une absence de preuve n'est jamais une preuve d'abandon. | décidée | *existe* [@pascal-2026-12-01-definition-des-etats] |
| marqueur | Ce qui termine chaque paragraphe : l'état, puis les sources. | décidée | *existe* [@pascal-2026-11-29-marqueurs] |
| ce qui fait foi | Pour la mesure, le code du paquet fait foi ; pour la monnaie et la gouvernance, c'est le document. | décidée | *existe* [@pascal-2026-11-28-autorite-code-document] |
| version citée | Une version publiée et nommée du paquet, avec son commit, jamais une version de développement. | décidée | *existe* [@pascal-2026-11-29-version-nemeton] |

## Termes écartés

Ces expressions ne s'écrivent pas dans le document. Le tableau dit ce qu'on écrit à la place. — *existe* [@pascal-2026-11-28-terminologie]

| Expression écartée | Ce qu'on écrit à la place | État et sources |
|---|---|---|
| TRM | « théorie relative de la monnaie », en toutes lettres | *existe* [@pascal-2026-11-28-terminologie] |
| monnaie libre | JOURNAL est la monnaie du vivant | *spécifié* [@pascal-2026-11-28-monnaie-du-vivant] |
| collège | « chambre » pour HUM, FOR et EXP ; seul le collège scientifique garde ce mot | *spécifié* [@pascal-2026-11-28-chambres] |
| jeton GFG | GFG, la gouvernance, qui n'est pas un jeton | *spécifié* [@pascal-2026-11-28-gfg] |
| livre blanc | « document de référence » | *existe* [@pascal-2026-11-28-titre-et-avertissement] |
| jetons de services | « jetons de progrès » | *spécifié* [@pascal-2026-11-29-jetons-de-progres] |
