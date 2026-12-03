# État d'avancement

Cette section range en quatre listes ce qui existe, ce qui est spécifié, ce qui est projeté et ce qui est ouvert. Chaque ligne reprend l'état et la clé de la section d'origine, et renvoie vers elle. — *transition*

Aucune émission de JOURNAL, de TAR ou de TSL n'est décidée au 1er décembre 2026. — *existe* [@pascal-2026-12-01-aucune-emission-decidee]

## Ce qui existe

« Existe » veut dire : « on peut le constater aujourd'hui, dans le code publié, dans ce dépôt, ou dans un système qui tourne ». — *existe* [@pascal-2026-12-01-definition-des-etats]

| Élément | Section d'origine | État et sources |
|---|---|---|
| La mesure : douze familles, calculées par le paquet `nemeton` à la version citée, l'étiquette `v2026.11.49`, qui compte 45 indicateurs dont 14 conditionnels | [section 3](03-mesurer-vivreenforet.md) | *existe* [@nemeton-indicator-config, INDICATOR_FAMILIES l. 1 à 509 ; @nemeton-indicators-core, list_indicators() l. 372 à 384 ; @pascal-2026-12-01-chiffres-de-version] |
| Cinq niveaux de précision, de 0 à 4, définis par le paquet | [section 3](03-mesurer-vivreenforet.md) | *existe* [@nemeton-ndp, NDP_LEVELS l. 27 à 68] |
| La plateforme Néméton, sur la parole de Pascal ; aucun agent de la rédaction n'a lu son dépôt | [section 6](06-architecture.md) | *existe* [@pascal-2026-12-02-plateforme-nemeton-existe] |
| Le sommier de `sommieR`, « système de registres permanents » | [section 6](06-architecture.md) | *existe* [@texte-sommier-readme, l. 13, « système de registres permanents »] |
| Le contrôle de forme de ce document, qui ne vérifie pas le fond | [section 0](00-avertissement.md) | *existe* [@pascal-2026-11-29-marqueurs] |
| Le livre, qui décrit TAR et TSL comme deux « antennes écologiques » | [section 4.2](04-2-remunerer-tar-et-tsl.md) | *existe* [@livre, ch. 19 §2, « antennes écologiques »] |
| Le manuscrit de Bultot, qui définit le dividende universel | [section 4.1](04-1-remunerer-journal.md) | *existe* [@texte-bultot-theorie-relative-de-la-monnaie, §3.3, « est alors appelée dividende universel »] |

## Ce qui est spécifié

« Spécifié » veut dire : « c'est décidé et écrit, mais pas encore réalisé là où cela doit l'être ». — *existe* [@pascal-2026-12-01-definition-des-etats]

| Élément | Section d'origine | État et sources |
|---|---|---|
| JOURNAL, monnaie du vivant dont les membres seront aussi les hectares de forêt ; Dividende Universel de tous les êtres vivants ; socle versé à toute forêt inscrite ; comptes de forêt ; taux de création unique et fixe, sans valeur retenue | [section 4.1](04-1-remunerer-journal.md) | *spécifié* [@pascal-2026-11-28-monnaie-du-vivant ; @pascal-2026-11-28-dividende-des-vivants ; @pascal-2026-11-28-parts-et-socle ; @pascal-2026-11-28-hectare-membre ; @pascal-2026-11-28-comptes-de-foret ; @pascal-2026-11-28-taux-unique-et-fixe] |
| TAR et TSL, jetons de progrès et seulement cela, qui s'ajouteront au dividende ; chaque famille rattachée à TAR, à TSL ou aux deux | [section 4.2](04-2-remunerer-tar-et-tsl.md) | *spécifié* [@pascal-2026-11-28-tar-tsl ; @pascal-2026-11-29-jetons-de-progres ; @pascal-2026-11-28-rattachement-des-familles] |
| Une réserve de garantie bloquée, destructible si les scores baissent durablement sans cause naturelle | [section 4.2](04-2-remunerer-tar-et-tsl.md) | *spécifié* [@pascal-2026-11-28-reserve-de-garantie] |
| Un niveau de précision minimal pour émettre, fixé par GFG ; aucune émission au niveau 0 | [section 4.2](04-2-remunerer-tar-et-tsl.md) | *spécifié* [@pascal-2026-11-28-seuil-de-precision ; @pascal-2026-11-28-parametres-ouverts-et-amorcage] |
| S, P et E non ouvertes à l'émission ; T garde-fou, une coupe rase détectée suspendant l'émission | [annexe F](annexe-f-ouverture-a-l-emission.md) | *spécifié* [@pascal-2026-11-28-etat-des-familles-a-la-version] |
| GFG, gouvernance à trois chambres, HUM, FOR et EXP, qui ne sera pas un jeton | [section 5](05-gouverner-gfg.md) | *spécifié* [@pascal-2026-11-28-gfg ; @pascal-2026-11-28-chambres] |
| Pour les décisions structurantes, l'accord de deux chambres sur trois | [section 5](05-gouverner-gfg.md) | *spécifié* [@pascal-2026-11-28-regle-de-vote] |
| Une blockchain réservée à JOURNAL, TAR, TSL, à l'accès à GFG et aux votes ; mesures et preuves dans le sommier, empreintes ancrées | [section 6](06-architecture.md) | *spécifié* [@pascal-2026-11-28-blockchain] |
| Les valeurs de départ des expérimentations, arrêtées par Pascal et marquées « provisoires » | [section 5](05-gouverner-gfg.md) | *spécifié* [@pascal-2026-11-28-parametres-ouverts-et-amorcage] |
| Le nom VIVREENFORET et la vocation de chaque famille | [section 3](03-mesurer-vivreenforet.md) | *spécifié* [@pascal-2026-11-28-vivreenforet ; @pascal-2026-12-01-vocations-des-familles] |
| Produire, Protéger, Partager : tenir les trois, règle pour les décisions de gestion des forêts | [section 2](02-la-boussole.md) | *spécifié* [@pascal-2026-12-02-tenir-les-trois ; @pascal-2026-12-02-boussole-sans-regle] |

## Ce qui est projeté

« Projeté » veut dire : « c'est voulu pour plus tard, sans que le détail soit arrêté ». — *existe* [@pascal-2026-12-01-definition-des-etats]

| Élément | Section d'origine | État et sources |
|---|---|---|
| GroundForest, système distinct de la plateforme Néméton, que la plateforme alimentera | [section 6](06-architecture.md) | *projeté* [@pascal-2026-11-28-groundforest] |

## Ce qui est ouvert

Ce qui n'est pas tranché s'écrit « à trancher par Pascal » dans les sections. L'[annexe D](annexe-d-questions-ouvertes.md) est celle des questions ouvertes et du tableau des paramètres ; les questions ne sont pas redites ici. Les lignes suivantes disent seulement dans quelle section elles se trouvent. — *ouvert* [@pascal-2026-11-28-parametres-ouverts-et-amorcage]

| Où | Section d'origine | État et sources |
|---|---|---|
| Les trois paramètres de JOURNAL : taux de création, nombre de parts, usages admis | [section 4.1](04-1-remunerer-journal.md) | *ouvert* [@pascal-2026-11-28-parametres-ouverts-et-amorcage ; @pascal-2026-11-28-taux-unique-et-fixe ; @pascal-2026-11-28-parts-et-socle ; @pascal-2026-11-28-comptes-de-foret] |
| Les trois paramètres de TAR et TSL : taux de la réserve, pondérations, niveau de précision minimal | [section 4.2](04-2-remunerer-tar-et-tsl.md) | *ouvert* [@pascal-2026-11-28-parametres-ouverts-et-amorcage ; @pascal-2026-11-28-reserve-de-garantie ; @pascal-2026-11-28-seuil-de-precision] |
| L'ouverture à l'émission des huit familles que le brief ne tranche pas ; l'état de S, P, E et T, à confirmer pour `v2026.11.49` | [annexe F](annexe-f-ouverture-a-l-emission.md) | *ouvert* [@pascal-2026-11-28-etat-des-familles-a-la-version ; @pascal-2026-11-28-vocation-et-ouverture ; @pascal-2026-11-29-version-nemeton] |
| La place du collège scientifique dans GFG | [section 5](05-gouverner-gfg.md) | *ouvert* [@pascal-2026-11-28-chambres ; @pascal-2026-11-28-parametres-ouverts-et-amorcage] |
| Le choix de la chaîne, et ce qu'est la plateforme Néméton | [section 6](06-architecture.md) | *ouvert* [@pascal-2026-11-28-blockchain ; @pascal-2026-12-02-plateforme-nemeton-existe] |
| La qualification juridique de JOURNAL, de TAR et de TSL, à instruire par un juriste avant toute émission | [section 7](07-cadre-reglementaire.md) | *ouvert* [@pascal-2026-11-28-section-cadre-reglementaire ; @pascal-2026-12-01-etat-de-l-avertissement] |
| Ce que recouvrent les mots « jeton » et « émission » | [section 4.2](04-2-remunerer-tar-et-tsl.md) | *ouvert* [@pascal-2026-11-29-jetons-de-progres ; @pascal-2026-12-01-aucune-emission-decidee] |
| Ce que deviennent les contenus du livre rangés sous Trame, Santé, Patrimoine, Éducation et Nuit | [annexe B](annexe-b-table-de-passage.md) | *ouvert* [@pascal-2026-11-28-ce-qui-fait-foi ; @pascal-2026-12-01-definition-des-etats] |
