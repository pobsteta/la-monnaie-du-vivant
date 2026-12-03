# Glossaire

Ce glossaire donne, pour chaque terme du document, sa définition, l'origine de cette définition, son état et ses sources. — *transition*

L'origine de la définition est dite en cinq formules, parfois jointes : « décidée » quand une décision de Pascal la donne, « constatée dans le code » quand le paquet `nemeton` à la version citée la donne, « citée du livre » ou « citée de Bultot » quand elle vient de ces deux textes, qui restent hors du dépôt, et « à trancher par Pascal » quand aucune source ne la donne. Les cinq états sont définis dans la [section 0](00-avertissement.md) ; ils ne sont pas recopiés ici. — *existe* [@pascal-2026-12-01-definition-des-etats ; @pascal-2026-11-28-livre-hors-depot]

L'état d'une ligne est celui du terme défini. — *spécifié* [@pascal-2026-12-02-etat-d-une-ligne-du-glossaire]

## Mesurer

Les douze familles, leur vocation et leur mesure sont dans la [section 3](03-mesurer-vivreenforet.md), tableau « Les douze familles » ; les cinq niveaux de précision sont dans le tableau « Les sources de données » de la même section. Le glossaire n'en recopie pas les lignes. — *existe* [@pascal-2026-11-28-ce-qui-fait-foi]

| Terme | Définition | Origine de la définition | État et sources |
|---|---|---|---|
| Néméton | La méthode entière. La décision « en une phrase » la décrit ainsi : « comment on mesure la forêt en douze dimensions (VIVREENFORET), comment on la rémunère (JOURNAL, TAR et TSL) et comment on la gouverne (GFG) ». Le livre dit : « une façon cohérente de tenir ensemble ce que l’histoire a séparé ». | décidée | *spécifié* [@pascal-2026-12-02-nemeton-methode-entiere ; @pascal-2026-11-28-en-une-phrase ; @livre, ch. 16, « une façon cohérente de tenir ensemble ce que l’histoire a séparé »] |
| `nemeton` (le paquet) | Le paquet R qui met en œuvre la mesure de la méthode Néméton. Son application Shiny est dans un autre paquet, `nemetonshiny`. | constatée dans le code ; décidée | *existe* [@nemeton-description, l. 10 à 14, 17 et 18 ; @pascal-2026-12-02-nemeton-methode-entiere] |
| dimension | Le livre écrit que les douze dimensions de Néméton « sont une tentative pour organiser cette complexité sans la mutiler », et pour « fabriquer une grammaire de signes qui ne ramène pas la forêt à un seul chiffre ». | citée du livre | *existe* [@livre, ch. 17, « sont une tentative pour organiser cette complexité sans la mutiler »] |
| unité d'analyse | Ce que le paquet mesure : une parcelle forestière par exemple. | constatée dans le code | *existe* [@nemeton-indicators-core, nemeton_compute() l. 1 à 7 et 50] |
| indicateur | Une grandeur calculée pour une unité à partir de couches de données géographiques, puis ramenée sur une échelle de 0 à 100 avant son agrégation. | constatée dans le code | *existe* [@nemeton-indicators-core, nemeton_compute() l. 1 à 7 et 50 ; @nemeton-family-system, create_family_index() l. 269 et 270] |
| indicateur de base | Un indicateur que les couches de base du niveau 0 suffisent à calculer. | constatée dans le code | *existe* [@nemeton-indicators-core, list_indicators() l. 376 à 384] |
| indicateur conditionnel | Un indicateur qui exige une source que les couches de base ne fournissent pas ; sans elle, il rend une valeur absente et le dit. | constatée dans le code | *existe* [@nemeton-indicators-core, list_indicators() l. 376 à 384] |
| famille | Un groupe d'indicateurs, avec une lettre et un nom. Les douze familles qui font foi sont celles du paquet. | décidée | *existe* [@nemeton-indicator-config, INDICATOR_FAMILIES l. 1 ; @pascal-2026-11-28-ce-qui-fait-foi] |
| vocation (d'une famille) | Ce que la famille a pour objet. Les douze vocations sont validées. | décidée | *spécifié* [@pascal-2026-12-01-vocations-des-familles] |
| chacune des douze familles est rattachée à TAR, à TSL ou aux deux | La règle du brief, « d'après son sens ». Le brief l'appelle « la vocation, par famille », et la décision rapportée le même jour « vocation stable » ; la [section 3](03-mesurer-vivreenforet.md) appelle « vocation » ce que la famille a pour objet. Les deux emplois du mot se heurtent : le nom de cette règle est à trancher par Pascal. | décidée ; nom à trancher par Pascal | *spécifié* [@pascal-2026-11-28-vocation-et-ouverture ; @pascal-2026-12-01-vocations-des-familles] |
| ouverture à l'émission | Règle : une famille ne donnera lieu à des jetons que si ses indicateurs du moment mesurent un service que le gestionnaire peut améliorer. Ce constat sera daté, refait à chaque version du paquet et voté par GFG. | décidée | *spécifié* [@pascal-2026-11-28-vocation-et-ouverture] |
| score de famille | La moyenne, par défaut, des scores de ses indicateurs disponibles. | constatée dans le code | *existe* [@nemeton-family-system, create_family_index() l. 117, 133 à 139 et 165] |
| indice général | La moyenne des scores des familles disponibles, quand toutes viennent du même niveau de précision ; quand elles viennent de niveaux différents, chaque famille pèse selon le poids de son niveau. | constatée dans le code | *existe* [@nemeton-ndp, compute_general_index() l. 638 à 646, compute_general_index_mixed() l. 749] |
| normalisation | Le passage de chaque indicateur à une échelle de 0 à 100 avant son agrégation. | constatée dans le code | *existe* [@nemeton-family-system, create_family_index() l. 269 et 270] |
| niveau de précision (NDP) | La qualité des données d'entrée, et non le nombre de familles calculées. Il y en a cinq, de 0 à 4. | constatée dans le code | *existe* [@nemeton-ndp, l. 4 et 5, NDP_LEVELS l. 27 à 68] |
| confiance (d'un niveau) | Le poids cumulé jusqu'au niveau, rapporté au total des poids, 12. | constatée dans le code | *existe* [@nemeton-ndp, get_ndp_confidence() l. 140 et 141] |
| poids de Fibonacci | Le poids d'un niveau de précision : 1, 1, 2, 3 et 5. | constatée dans le code | *existe* [@nemeton-ndp, l. 7] |
| fichier de référence | Le fichier qui tient l'étiquette citée, son commit, la date, la liste des fichiers surveillés et leur empreinte à cette étiquette : voir [nemeton-reference.json](nemeton-reference.json). | décidée | *existe* [@pascal-2026-11-29-version-nemeton] |
| contrôle quotidien | Une automatisation planifiée du dépôt, qui lit la dernière étiquette du paquet, compare les empreintes des fichiers surveillés à celles du fichier de référence et, en cas d'écart, ouvre un signalement. | décidée | *existe* [@pascal-2026-11-29-version-nemeton] |
| version citée | Une étiquette publiée de `pobsteta/nemeton`, avec son commit, jamais une version de développement en `.9000`. | décidée | *existe* [@pascal-2026-11-29-version-nemeton] |
| étiquette | Aucune source du registre ne la définit : à trancher par Pascal. | à trancher par Pascal | *ouvert* [@pascal-2026-11-29-version-nemeton] |
| VIVREENFORET | Le nom que ce document donne au système de mesure à douze dimensions. Sous cette graphie, le nom n'est pas dans le code du paquet. L'acrostiche du livre n'est pas une définition. | décidée | *spécifié* [@pascal-2026-11-28-vivreenforet ; @pascal-2026-12-01-vivreenforet-specifie ; @livre, ch. 17 §5, « non pas une définition précise, mais un mantra »] |
| PPP : Produire, Protéger, Partager | Le triangle qui sert de boussole, dont les douze dimensions sont la déclinaison. | décidée | *spécifié* [@pascal-2026-11-28-ppp ; @livre, ch. 17 §1, « la déclinaison fine de ce triangle »] |
| tenir les trois | Règle du projet pour les décisions de gestion des forêts. Pour JOURNAL, TAR, TSL et GFG, Produire, Protéger, Partager reste la boussole, sans être une règle qui s'impose à eux. | décidée | *spécifié* [@pascal-2026-12-02-tenir-les-trois ; @pascal-2026-12-02-boussole-sans-regle ; @livre, ch. 17 §1, « il propose de tenir les trois »] |

## Les trois principes

| Terme | Définition | Origine de la définition | État et sources |
|---|---|---|---|
| « Tout rendre visible, sans croire que tout se chiffre » | Le premier principe. | décidée | *spécifié* [@pascal-2026-11-25-tout-rendre-visible] |
| « on ne commence pas par vendre un jeton » | Le deuxième principe. | décidée | *spécifié* [@pascal-2026-11-29-pas-de-jeton-d-abord] |
| « la gouvernance ne se substitue ni au propriétaire ni au droit » | Le troisième principe. | décidée | *spécifié* [@pascal-2026-11-29-gouvernance-ni-proprietaire-ni-droit] |

## Rémunérer : la monnaie et les jetons

La monnaie du vivant et les jetons sont des projets : le glossaire les dit au futur ou par des noms. — *existe* [@pascal-2026-11-28-terminologie]

| Terme | Définition | Origine de la définition | État et sources |
|---|---|---|---|
| monnaie du vivant | Deux sens, selon le contexte : JOURNAL seule, que le brief nomme ainsi ; ou l'ensemble formé par JOURNAL, TAR et TSL. Le titre du document, « La monnaie du vivant », emploie aussi l'expression ; dans quel sens : à trancher par Pascal. | décidée | *spécifié* [@pascal-2026-11-28-monnaie-du-vivant ; @pascal-2026-12-02-monnaie-du-vivant-selon-le-contexte ; @pascal-2026-11-28-titre-et-avertissement] |
| JOURNAL | Le projet de monnaie du vivant. JOURNAL s'inspirera de la théorie relative de la monnaie et en reprendra le mécanisme, le Dividende Universel à taux fixe. Ses membres ne seront pas seulement des humains, mais aussi les hectares de forêt. | décidée | *spécifié* [@pascal-2026-11-28-monnaie-du-vivant ; @pascal-2026-11-28-hectare-membre] |
| théorie relative de la monnaie | La théorie de Stéphane Laborde, que le manuscrit de Bultot présente. Elle propose « de créer régulièrement de la nouvelle monnaie qui sera à tout moment partagée équitablement parmi l’ensemble des individus ». | citée de Bultot | *existe* [@texte-bultot-theorie-relative-de-la-monnaie, §3.3, « de créer régulièrement de la nouvelle monnaie qui sera à tout moment partagée équitablement parmi l’ensemble des individus »] |
| Dividende Universel | Dans la théorie relative de la monnaie, la part de nouvelle monnaie que chaque individu reçoit, la même pour tous. Le manuscrit de Bultot dit qu'elle « est alors appelée dividende universel ». | citée de Bultot | *existe* [@texte-bultot-theorie-relative-de-la-monnaie, §3.3, « est alors appelée dividende universel »] |
| Dividende Universel de tous les êtres vivants de la forêt | Les mots de la décision : JOURNAL sera créée par le Dividende Universel de tous les êtres vivants de la forêt, l'homme compris. Le dividende des non-humains sera versé au compte de leur forêt, dépensable pour elle seule, sous contrôle de la gouvernance. | décidée | *spécifié* [@pascal-2026-11-28-dividende-des-vivants] |
| taux de création (c) | Le taux sera unique et fixe, hors de portée de la gouvernance. Une étude le fixera avant le lancement ; le document ne retient aucun chiffre. Le manuscrit de Bultot dit que le nombre c « est fixé une fois pour toutes lors de la mise en place de la monnaie ». | décidée | *spécifié* [@pascal-2026-11-28-taux-unique-et-fixe ; @texte-bultot-theorie-relative-de-la-monnaie, §3.3, « est fixé une fois pour toutes lors de la mise en place de la monnaie »] |
| Ğ1 (June) | Citée comme précédent de JOURNAL ; JOURNAL et la Ğ1 seront indépendantes, sans passerelle prévue. Aucune source du registre ne définit la Ğ1 : à trancher par Pascal. | à trancher par Pascal | *ouvert* [@pascal-2026-11-28-journal-et-g1] |
| membre (de JOURNAL) | Les membres de JOURNAL seront les humains et les hectares de forêt. L'hectare entrera quand la forêt y sera constatée et inscrite ; il sortira quand la forêt ne pourra plus y pousser. | décidée | *spécifié* [@pascal-2026-11-28-hectare-membre ; @pascal-2026-11-28-monnaie-du-vivant] |
| massif | Sans définition décidée : à trancher par Pascal. Le dividende d'un massif ne pourra être dépensé que pour ce massif. | à trancher par Pascal | *ouvert* [@pascal-2026-11-28-comptes-de-foret] |
| inscription (d'une forêt) | Un hectare ne pourra être inscrit qu'une fois. Qui inscrit, et où, est à trancher par Pascal. | à trancher par Pascal | *ouvert* [@pascal-2026-11-28-comptes-de-foret ; @pascal-2026-11-28-hectare-membre] |
| compte de forêt | Le compte de la forêt, où sera versé le dividende de ses non-humains, dépensable pour elle seule. Le dividende d'un massif ne pourra être dépensé que pour ce massif. Si le compte sera tenu par hectare, par forêt ou par massif : à trancher par Pascal. Celui qui a la charge légale de la forêt engagera la dépense, publiée, et une chambre pourra la contester. | décidée ; échelle du compte à trancher par Pascal | *spécifié* [@pascal-2026-11-28-dividende-des-vivants ; @pascal-2026-11-28-comptes-de-foret] |
| usages admis | Les usages pour lesquels le responsable légal d'une forêt pourra dépenser le dividende de son compte. La liste sera votée par GFG, par exemple travaux, protection, suivi, restauration. | décidée | *spécifié* [@pascal-2026-11-28-comptes-de-foret] |
| part | Le nombre de parts sera fixe par hectare inscrit, identique pour toutes les forêts et sans lien avec les scores. Un humain vaudra une part. Le nombre de parts est à fixer. | décidée | *spécifié* [@pascal-2026-11-28-parts-et-socle] |
| socle et complément | Le dividende sera sans condition pour toute forêt inscrite. TAR et TSL s'y ajouteront, selon les progrès mesurés. | décidée | *spécifié* [@pascal-2026-11-28-parts-et-socle] |
| paramètre ouvert | Un paramètre que le document ne fixe pas : il dit qui décide et quand. Il y en a six : le taux de création de JOURNAL, le nombre de parts par hectare, le taux de la réserve, les pondérations de TAR et de TSL, le niveau de précision minimal pour émettre, les usages admis pour les comptes de forêt. | décidée | *spécifié* [@pascal-2026-11-28-parametres-ouverts-et-amorcage] |
| amorçage | Tant que les trois chambres ne sont pas constituées, Pascal arrêtera les valeurs de départ des expérimentations. Elles seront marquées « provisoires », et GFG les confirmera ou les révisera dès qu'elle existera. | décidée | *spécifié* [@pascal-2026-11-28-parametres-ouverts-et-amorcage] |
| TAR | Un jeton de progrès, intitulé « Arbres & canopée ». Le livre dit : « TAR se concentre sur ce que l’on voit et ce que l’on ressent en premier lorsque l’on entre en forêt ». | décidée | *spécifié* [@pascal-2026-11-28-tar-tsl ; @pascal-2026-11-29-jetons-de-progres ; @livre, ch. 19 §2.1, « TAR se concentre sur ce que l’on voit et ce que l’on ressent en premier lorsque l’on entre en forêt »] |
| TSL | Un jeton de progrès, intitulé « Sols & eau ». Le livre dit : « TSL plonge dans la profondeur et la lenteur ». | décidée | *spécifié* [@pascal-2026-11-28-tar-tsl ; @pascal-2026-11-29-jetons-de-progres ; @livre, ch. 19 §2.2, « TSL plonge dans la profondeur et la lenteur »] |
| jeton de progrès | TAR et TSL seront des jetons de progrès. | décidée | *spécifié* [@pascal-2026-11-29-jetons-de-progres] |
| progrès | Le livre lie les émissions de TAR et de TSL à des « progrès marginaux », mesurés par l'évolution des scores d'une forêt d'une période à l'autre. | citée du livre | *spécifié* [@pascal-2026-11-29-jetons-de-progres ; @pascal-2026-11-28-parts-et-socle ; @livre, ch. 19 §3.1, « Les émissions de TAR et de TSL sont liées à ces progrès marginaux »] |
| profil de référence | Un profil initial par forêt, puis la mesure des écarts. | décidée | *spécifié* [@livre, ch. 19 §3.1, « on calcule d’abord son profil 12D de référence » ; @pascal-2026-11-28-profil-de-reference] |
| établissement du profil de référence | La façon de l'établir et de le faire vérifier : à trancher par Pascal. | à trancher par Pascal | *ouvert* [@pascal-2026-11-28-profil-de-reference] |
| jeton | Sans définition décidée : à trancher par Pascal. | à trancher par Pascal | *ouvert* [@pascal-2026-11-29-jetons-de-progres] |
| émission | Aucune émission de JOURNAL, de TAR ou de TSL n'est décidée au 1er décembre 2026. Ce que le mot recouvre n'est pas défini : à trancher par Pascal. | à trancher par Pascal | *ouvert* [@pascal-2026-12-01-aucune-emission-decidee] |
| seuil de précision | Le niveau de précision minimal au-dessus duquel TAR et TSL pourront être émis, à fixer par GFG. Au niveau 0, aucune émission ne sera possible. | décidée | *spécifié* [@pascal-2026-11-28-seuil-de-precision] |
| réserve de garantie | Une part de chaque émission de TAR ou de TSL sera versée à une réserve bloquée, destructible si les scores baissent durablement sans cause naturelle. Le taux sera un paramètre voté. | décidée | *spécifié* [@pascal-2026-11-28-reserve-de-garantie] |
| services écosystémiques | Le nom de ce que les jetons de progrès rémunéreront. Pour les non-humains, le dividende sera « une façon de rémunérer les services écosystémiques ». Le document n'en donne pas d'autre définition : à trancher par Pascal. | à trancher par Pascal | *ouvert* [@pascal-2026-11-29-jetons-de-progres ; @pascal-2026-11-28-dividende-des-vivants] |
| pluralité d'oracles | Le livre dit : « pas une seule entité chargée de produire les scores Néméton, mais un réseau d’équipes ». | citée du livre | *existe* [@livre, ch. 19 §4.2, « pas une seule entité chargée de produire les scores Néméton, mais un réseau d’équipes »] |
| garde-fous structurels | Le livre en nomme cinq : la pluralité d'oracles, la gouvernance multi-chambres (GFG), la transparence radicale, la limitation des usages spéculatifs et l'ancrage territorial des validateurs. | citée du livre | *existe* [@livre, ch. 19 §4.2, « Les garde-fous structurels » ; @livre, ch. 19 §4.2, « publication des scores 12D, des pondérations, des émissions de tokens et de leurs détenteurs de premier rang » ; @livre, ch. 19 §4.2, « ne sont pas totalement déterritorialisés »] |

## Gouverner : GFG

Le glossaire dit GFG au futur ou par des noms, comme les autres projets. — *existe* [@pascal-2026-11-28-terminologie]

| Terme | Définition | Origine de la définition | État et sources |
|---|---|---|---|
| GFG | L'architecture de gouvernance à trois chambres, pas un jeton. | décidée | *spécifié* [@pascal-2026-11-28-gfg] |
| carte de membre | Une carte non cessible, une par personne, qui sera l'outil d'accès à GFG. | décidée | *spécifié* [@pascal-2026-11-28-gfg] |
| chambre | Chacun des trois ensembles d'acteurs de GFG : HUM, FOR et EXP. Le livre dit qu'elles ont « chacune une légitimité partielle, jamais totale ». | décidée | *spécifié* [@pascal-2026-11-28-chambres ; @livre, ch. 20 §1.1, « chacune une légitimité partielle, jamais totale »] |
| HUM | La chambre des humains : elle comprendra notamment habitants, usagers, citoyens. | décidée | *spécifié* [@pascal-2026-11-28-chambres ; @livre, ch. 20 §1.1, « chambre des humains : habitants, usagers, citoyens »] |
| FOR | La chambre des forestiers : elle comprendra propriétaires, gestionnaires, coopératives, opérateurs économiques. | décidée | *spécifié* [@pascal-2026-11-28-chambres] |
| EXP | La chambre des experts et des communs. Elle comprendra les institutions publiques. | décidée | *spécifié* [@pascal-2026-11-28-chambres ; @livre, ch. 20 §1.1, « mais aussi institutions publiques (agences de l’eau, parcs naturels, collectivités) »] |
| casquette | Chaque personne pourra porter plusieurs casquettes ; au moment de voter, elle annoncera celle sous laquelle elle s'exprime, et cette casquette sera consignée. | décidée | *spécifié* [@pascal-2026-11-28-regle-de-vote ; @livre, ch. 20 §1.2, « chaque personne peut porter plusieurs casquettes (HUM, FOR, EXP) »] |
| règle de vote | Deux chambres sur trois pour les décisions structurantes ; quasi-unanimité ou quorum renforcé pour les plus sensibles ; argumentaires majoritaires et minoritaires publiés. | décidée | *spécifié* [@pascal-2026-11-28-regle-de-vote] |
| décision structurante | Le livre dit : « toute décision structurante (pondérations, seuils, règles d'émission) ». | citée du livre | *spécifié* [@pascal-2026-11-28-regle-de-vote ; @livre, ch. 20 §2.2, « toute décision structurante (pondérations, seuils, règles d'émission) »] |
| collège scientifique | Le livre dit de cette instance qu'elle est « non pas un aréopage infaillible, mais un espace de controverse organisée ». | citée du livre | *existe* [@livre, ch. 18 §3.3, « non pas un aréopage infaillible, mais un espace de controverse organisée »] |

## Architecture

| Terme | Définition | Origine de la définition | État et sources |
|---|---|---|---|
| GroundForest | Un système distinct de la plateforme Néméton, qu'elle alimentera. | décidée | *projeté* [@pascal-2026-11-28-groundforest] |
| plateforme Néméton | Pascal atteste que la plateforme Néméton existe. Aucune source du registre ne dit ce qu'elle est : à trancher par Pascal. | décidée ; nature à trancher par Pascal | *existe* [@pascal-2026-12-02-plateforme-nemeton-existe] |
| plateforme Néméton | La plateforme Néméton alimentera GroundForest. | décidée | *projeté* [@pascal-2026-11-28-groundforest] |
| blockchain | Un projet : la décision la réserve à JOURNAL, TAR, TSL, à l'accès à GFG et aux votes. | décidée | *spécifié* [@pascal-2026-11-28-blockchain] |
| choix de la chaîne | Le choix de la chaîne est ouvert ; il sera instruit par une décision d'architecture. | décidée | *ouvert* [@pascal-2026-11-28-blockchain] |
| sommier | La décision sur la blockchain place les mesures et les preuves dans le sommier. Aucune source du registre ne définit le sommier de cette décision : à trancher par Pascal. Le README de `sommieR` décrit un sommier des forêts, « système de registres permanents » ; Si c'est le sommier de la décision : à trancher par Pascal, comme le dit la [section 6](06-architecture.md). | à trancher par Pascal | *ouvert* [@pascal-2026-11-28-blockchain ; @texte-sommier-readme, l. 13, « système de registres permanents »] |

## Lire le document

| Terme | Définition | Origine de la définition | État et sources |
|---|---|---|---|
| document de référence | Un seul document de référence qui décrit la méthode Néméton, en donnant pour chaque affirmation sa source et son statut. | décidée | *spécifié* [@pascal-2026-11-28-en-une-phrase] |
| porteur du projet | Pascal Obstétar, porteur du projet et auteur de la méthode. | décidée | *existe* [@pascal-2026-12-01-qui-ecrit-et-qui-decide] |
| état | L'un des cinq états d'une affirmation : existe, spécifié, projeté, ouvert, abandonné. Une absence de preuve n'est jamais une preuve d'abandon. | décidée | *existe* [@pascal-2026-12-01-definition-des-etats] |
| marqueur | Ce qui termine chaque paragraphe : l'état, puis les sources. | décidée | *existe* [@pascal-2026-11-29-marqueurs] |
| clé | Un nom court qui désigne une source dans le registre. | décidée | *existe* [@pascal-2026-11-29-marqueurs] |
| registre | La liste de toutes les sources : le fichier [sources.json](sources.json). | décidée | *existe* [@pascal-2026-11-29-marqueurs] |
| renvoi | Ce qui, après la clé, donne l'endroit précis de la source. | décidée | *existe* [@pascal-2026-11-29-marqueurs] |
| transition | Un paragraphe de passage, qui n'affirme rien et n'annonce rien : il porte le mot « transition » à la place de l'état. Le plafond provisoire est de deux par fichier. | décidée | *existe* [@pascal-2026-11-29-marqueurs] |
| ce qui fait foi | Pour la mesure, le code du paquet fait foi ; pour la monnaie et la gouvernance, c'est le document. | décidée | *existe* [@pascal-2026-11-28-autorite-code-document] |

## Termes écartés

Ces expressions ne s'écrivent pas dans le texte du document, hors des exceptions déclarées. Le tableau dit ce qu'on écrit à la place. — *existe* [@pascal-2026-11-28-terminologie]

| Expression écartée | Ce qu'on écrit à la place | État et sources |
|---|---|---|
| TRM | « théorie relative de la monnaie », en toutes lettres | *existe* [@pascal-2026-11-28-terminologie] |
| monnaie libre | « monnaie du vivant », le nom de JOURNAL | *existe* [@pascal-2026-11-28-monnaie-du-vivant] |
| collège | « chambre » pour HUM, FOR et EXP ; seul le collège scientifique garde ce mot | *existe* [@pascal-2026-11-28-chambres] |
| jeton GFG | GFG, la gouvernance, qui n'est pas un jeton | *existe* [@pascal-2026-11-28-gfg] |
| livre blanc | « document de référence » | *existe* [@pascal-2026-11-28-titre-et-avertissement] |
| jetons de services | « jetons de progrès » | *existe* [@pascal-2026-11-29-jetons-de-progres] |
