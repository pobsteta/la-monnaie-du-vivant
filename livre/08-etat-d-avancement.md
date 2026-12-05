# État d'avancement

Cette section range en quatre listes ce qui existe, ce qui est spécifié, ce qui est projeté et ce qui est ouvert. Chaque ligne reprend l'état et la clé de la section d'origine, et renvoie vers elle. Les tableaux donnent les grandes lignes : ils ne se disent pas complets, et les sections font foi. — *transition*

Aucune émission de JOURNAL, de TAR ou de TSL n'est décidée au 1er décembre 2026. — *existe* [@pascal-2026-12-01-aucune-emission-decidee]

## Ce qui existe

« Existe » veut dire : « on peut le constater aujourd'hui, dans le code publié, dans ce dépôt, ou dans un système qui tourne ». — *existe* [@pascal-2026-12-01-definition-des-etats]

| Élément | Section d'origine | État et sources |
|---|---|---|
| La mesure : douze familles, calculées par le paquet `nemeton` à la version citée, l'étiquette `v2026.11.49`, qui compte 45 indicateurs dont 14 conditionnels ; l'[annexe C](annexe-c-incoherences-des-depots.md) relève un écart du paquet sur T2 | [section 3](03-mesurer-vivreenforet.md) | *existe* [@nemeton-indicator-config, INDICATOR_FAMILIES l. 1 à 509 ; @nemeton-indicators-core, list_indicators() l. 372 à 384 ; @pascal-2026-12-01-chiffres-de-version] |
| Cinq niveaux de précision, de 0 à 4, définis par le paquet ; à `v2026.11.49`, il ne reconnaît seul que les niveaux 0 à 2, et les niveaux 3 et 4 doivent lui être déclarés avec les données | [section 3](03-mesurer-vivreenforet.md) | *existe* [@nemeton-ndp, NDP_LEVELS l. 27 à 68, detect_ndp() l. 266 à 312 ; @pascal-2026-12-01-chiffres-de-version] |
| Le contrôle quotidien, qui compare les empreintes des fichiers décrits à la dernière version publiée du paquet | [section 3](03-mesurer-vivreenforet.md) | *existe* [@pascal-2026-11-29-version-nemeton] |
| La plateforme Néméton, sur la parole de Pascal ; aucun agent de la rédaction n'a lu son dépôt ; l'inventaire de l'audit du 28 novembre 2026 décrit ce dépôt : « Poste de pilotage, ADR et documentation. Aucun code produit » | [section 6](06-architecture.md) | *existe* [@pascal-2026-12-02-plateforme-nemeton-existe ; @texte-audit-l1-inventaire, l. 54, « Poste de pilotage, ADR et documentation. Aucun code produit »] |
| Le sommier de `sommieR`, « système de registres permanents » | [section 6](06-architecture.md) | *existe* [@texte-sommier-readme, l. 13, « système de registres permanents »] |
| Le contrôle de forme de ce document, qui ne vérifie pas le fond | [section 0](00-avertissement.md) | *existe* [@pascal-2026-11-29-marqueurs] |

## Ce qui est spécifié

« Spécifié » veut dire : « c'est décidé et écrit, mais pas encore réalisé là où cela doit l'être ». — *existe* [@pascal-2026-12-01-definition-des-etats]

| Élément | Section d'origine | État et sources |
|---|---|---|
| JOURNAL, monnaie du vivant dont les membres seront aussi les hectares de forêt ; Dividende Universel de tous les êtres vivants ; socle versé à toute forêt inscrite ; comptes de forêt ; taux de création unique et fixe, sans valeur retenue | [section 4.1](04-1-remunerer-journal.md) | *spécifié* [@pascal-2026-11-28-monnaie-du-vivant ; @pascal-2026-11-28-dividende-des-vivants ; @pascal-2026-11-28-parts-et-socle ; @pascal-2026-11-28-hectare-membre ; @pascal-2026-11-28-comptes-de-foret ; @pascal-2026-11-28-taux-unique-et-fixe] |
| Pour JOURNAL, décidé les 4 et 5 décembre 2026 : les humains membres seront les propriétaires de forêt, une part d'humain par compte, versée au compte ; un compte de forêt par propriétaire et par massif ; un dividende calculé et versé une fois par an, en JOURNAL ; la forêt constatée d'après la BD Forêt de l'IGN, l'inscription demandée par le propriétaire ou son gestionnaire, le registre et les comptes tenus dans GroundForest ; la publication et la contestation des dépenses ; l'étude du taux par un auteur extérieur au projet ; un taux provisoire pendant les expérimentations, définitif au lancement | [section 4.1](04-1-remunerer-journal.md) | *spécifié* [@pascal-2026-12-04-proprietaire-humain-membre ; @pascal-2026-12-04-une-part-d-humain-par-compte ; @pascal-2026-12-04-compte-par-proprietaire-et-par-massif ; @pascal-2026-12-04-dividende-annuel ; @pascal-2026-12-04-unite-journal ; @pascal-2026-12-04-constat-de-la-foret ; @pascal-2026-12-04-qui-inscrit ; @pascal-2026-12-04-registre-dans-groundforest ; @pascal-2026-12-04-publication-des-depenses ; @pascal-2026-12-04-contestation-d-une-depense ; @pascal-2026-12-05-auteur-de-l-etude ; @pascal-2026-12-05-lancement-et-taux-provisoire] |
| Les sens des mots « jeton » (TAR et TSL, et eux seuls) et « émission » (toute création d'unités attribuées à un compte, expérimentations comprises) | [annexe A](annexe-a-glossaire.md) | *spécifié* [@pascal-2026-12-04-sens-de-jeton ; @pascal-2026-12-04-sens-d-emission] |
| TAR et TSL, jetons de progrès et seulement cela, qui s'ajouteront au dividende ; chaque famille rattachée à TAR, à TSL ou aux deux | [section 4.2](04-2-remunerer-tar-et-tsl.md) | *spécifié* [@pascal-2026-11-28-tar-tsl ; @pascal-2026-11-29-jetons-de-progres ; @pascal-2026-11-28-rattachement-des-familles] |
| Une réserve de garantie bloquée, destructible si les scores baissent durablement sans cause naturelle | [section 4.2](04-2-remunerer-tar-et-tsl.md) | *spécifié* [@pascal-2026-11-28-reserve-de-garantie] |
| Un niveau de précision minimal pour émettre, que GFG fixera avant la première émission ; aucune émission au niveau 0 | [section 4.2](04-2-remunerer-tar-et-tsl.md) | *spécifié* [@pascal-2026-11-28-seuil-de-precision ; @pascal-2026-11-28-parametres-ouverts-et-amorcage] |
| S, P et E non ouvertes à l'émission ; T garde-fou, une coupe rase détectée suspendant l'émission : état donné à la version du brief ; à confirmer pour `v2026.11.49`, voir plus bas | [annexe F](annexe-f-ouverture-a-l-emission.md) | *spécifié* [@pascal-2026-11-28-etat-des-familles-a-la-version] |
| GFG, gouvernance à trois chambres, HUM, FOR et EXP, qui ne sera pas un jeton, avec une carte de membre non cessible, une par personne, outil d'accès | [section 5](05-gouverner-gfg.md) | *spécifié* [@pascal-2026-11-28-gfg ; @pascal-2026-11-28-chambres] |
| Pour les décisions structurantes, l'accord de deux chambres sur trois ; au moment de voter, la casquette annoncée par le votant, et consignée ; une contestation de dépense tranchée à deux chambres sur trois, la chambre qui conteste votant | [section 5](05-gouverner-gfg.md) | *spécifié* [@pascal-2026-11-28-regle-de-vote ; @pascal-2026-12-04-vote-d-une-contestation] |
| Une blockchain réservée à JOURNAL, TAR, TSL, à l'accès à GFG et aux votes ; mesures et preuves dans le sommier, empreintes ancrées | [section 6](06-architecture.md) | *spécifié* [@pascal-2026-11-28-blockchain] |
| Tant que les trois chambres ne seront pas constituées, les valeurs de départ des expérimentations, que Pascal arrêtera, marquées « provisoires » ; GFG les confirmera ou les révisera ; pendant ce temps, Pascal pourra contester une dépense et tranchera seul, à titre provisoire | [section 5](05-gouverner-gfg.md) | *spécifié* [@pascal-2026-11-28-parametres-ouverts-et-amorcage ; @pascal-2026-12-04-contestation-pendant-l-amorcage] |
| Un profil de référence par forêt, puis la mesure des écarts de ses scores | [section 4.2](04-2-remunerer-tar-et-tsl.md) | *spécifié* [@pascal-2026-11-28-profil-de-reference] |
| L'ouverture de chaque famille à l'émission, constatée à chaque version du paquet et votée par GFG | [section 4.2](04-2-remunerer-tar-et-tsl.md) et [section 5](05-gouverner-gfg.md) | *spécifié* [@pascal-2026-11-28-vocation-et-ouverture] |
| JOURNAL et la Ğ1 (June) indépendantes, sans passerelle prévue | [section 4.1](04-1-remunerer-journal.md) | *spécifié* [@pascal-2026-11-28-journal-et-g1] |
| Les trois principes : tout rendre visible sans croire que tout se chiffre ; ne pas commencer par vendre un jeton ; une gouvernance qui ne se substitue ni au propriétaire ni au droit | [section 2](02-la-boussole.md) | *spécifié* [@pascal-2026-11-25-tout-rendre-visible ; @pascal-2026-11-29-pas-de-jeton-d-abord ; @pascal-2026-11-29-gouvernance-ni-proprietaire-ni-droit] |
| Le nom VIVREENFORET et la vocation de chaque famille | [section 3](03-mesurer-vivreenforet.md) | *spécifié* [@pascal-2026-11-28-vivreenforet ; @pascal-2026-12-01-vocations-des-familles] |
| Produire, Protéger, Partager : tenir les trois, règle pour les décisions de gestion des forêts | [section 2](02-la-boussole.md) | *spécifié* [@pascal-2026-12-02-tenir-les-trois ; @pascal-2026-12-02-boussole-sans-regle] |

## Ce qui est projeté

« Projeté » veut dire : « c'est voulu pour plus tard, sans que le détail soit arrêté ». — *existe* [@pascal-2026-12-01-definition-des-etats]

| Élément | Section d'origine | État et sources |
|---|---|---|
| GroundForest, système distinct de la plateforme Néméton, que la plateforme alimentera, « le système distinct qui portera la monnaie et les jetons » | [section 6](06-architecture.md) | *projeté* [@pascal-2026-11-28-groundforest, « le système distinct qui portera la monnaie et les jetons »] |

## Ce qui est ouvert

Ce qui n'est pas tranché s'écrit « à trancher par Pascal » dans les sections. L'[annexe D](annexe-d-questions-ouvertes.md) réunit les questions ouvertes et le tableau des paramètres ; les questions ne sont pas redites ici. Les lignes suivantes disent seulement dans quelle section elles se trouvent. Chaque ligne en nomme quelques-uns ; les autres sont dans la section. — *transition*

| Où | Section d'origine | État et sources |
|---|---|---|
| Les paramètres de JOURNAL, dont le taux de création, le nombre de parts, les usages admis, le montant de départ et le délai de contestation | [section 4.1](04-1-remunerer-journal.md) | *ouvert* [@pascal-2026-11-28-parametres-ouverts-et-amorcage ; @pascal-2026-11-28-taux-unique-et-fixe ; @pascal-2026-11-28-parts-et-socle ; @pascal-2026-11-28-comptes-de-foret] |
| Les points nés des décisions des 4 et 5 décembre 2026, par exemple le dividende d'un hectare inscrit en cours d'année, qui tracera la limite d'un massif, et ce qui distinguera une expérimentation d'un lancement | [section 4.1](04-1-remunerer-journal.md) | *ouvert* [@pascal-2026-12-04-dividende-annuel ; @pascal-2026-12-04-massif ; @pascal-2026-12-05-lancement-et-taux-provisoire] |
| Les paramètres de TAR et TSL : taux de la réserve, pondérations, niveau de précision minimal | [section 4.2](04-2-remunerer-tar-et-tsl.md) | *ouvert* [@pascal-2026-11-28-parametres-ouverts-et-amorcage ; @pascal-2026-11-28-reserve-de-garantie ; @pascal-2026-11-28-seuil-de-precision] |
| L'ouverture à l'émission des huit familles que le brief ne tranche pas ; l'état de S, P, E et T, à confirmer pour `v2026.11.49` | [annexe F](annexe-f-ouverture-a-l-emission.md) | *ouvert* [@pascal-2026-11-28-etat-des-familles-a-la-version ; @pascal-2026-11-28-vocation-et-ouverture ; @pascal-2026-11-29-version-nemeton] |
| La place du collège scientifique dans GFG | [section 5](05-gouverner-gfg.md) | *ouvert* [@pascal-2026-11-28-chambres ; @pascal-2026-11-28-parametres-ouverts-et-amorcage] |
| Le choix de la chaîne, ce qu'est la plateforme Néméton, et ce qu'elle transmettra à GroundForest, sous quelle forme et à quel rythme | [section 6](06-architecture.md) | *ouvert* [@pascal-2026-11-28-blockchain ; @pascal-2026-12-02-plateforme-nemeton-existe ; @pascal-2026-11-28-groundforest] |
| La qualification juridique de JOURNAL, de TAR et de TSL, à instruire par un juriste avant toute émission | [section 7](07-cadre-reglementaire.md) | *ouvert* [@pascal-2026-11-28-section-cadre-reglementaire ; @pascal-2026-12-01-etat-de-l-avertissement] |
| Ce que deviennent les contenus du livre rangés sous Trame, Santé, Patrimoine, Éducation et Nuit | [annexe B](annexe-b-table-de-passage.md) | *ouvert* [@pascal-2026-11-28-ce-qui-fait-foi ; @pascal-2026-12-01-definition-des-etats] |
| Les termes du glossaire sans définition décidée, par exemple étiquette, services écosystémiques et sommier | [annexe A](annexe-a-glossaire.md) | *ouvert* [@pascal-2026-11-29-version-nemeton ; @pascal-2026-11-29-jetons-de-progres ; @pascal-2026-11-28-dividende-des-vivants ; @pascal-2026-11-28-blockchain] |
| La correspondance de TAR et TSL avec les cadres existants : la façon d'établir et de faire vérifier le profil de référence, qui vérifiera et autorisera, la durée d'une période de mesure, la cession, et si TAR et TSL reprendront un de ces mécanismes | [annexe E](annexe-e-correspondance-tar-tsl.md) | *ouvert* [@pascal-2026-11-28-annexe-de-correspondance ; @pascal-2026-11-28-profil-de-reference ; @pascal-2026-11-29-jetons-de-progres] |
