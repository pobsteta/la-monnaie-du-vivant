# Architecture

Cette section dit de quoi l'ensemble est fait : ce qui existe et peut servir aujourd'hui, ce qui sera à construire, et les décisions d'architecture qui restent à prendre. — *transition*

## Deux systèmes distincts

GroundForest sera un système distinct de la plateforme Néméton, et la plateforme l'alimentera. Le brief en fait « le système distinct qui portera la monnaie et les jetons ». — *projeté* [@pascal-2026-11-28-groundforest]

Pour la mesure, le code du paquet `nemeton` fait foi. Pour la monnaie et la gouvernance, c'est ce document : celui qui construira GroundForest trouvera JOURNAL, TAR, TSL et GFG définis aux sections [4.1](04-1-remunerer-journal.md), [4.2](04-2-remunerer-tar-et-tsl.md) et [5](05-gouverner-gfg.md), et nulle part ailleurs. — *existe* [@pascal-2026-11-28-autorite-code-document]

## Ce qui existe aujourd'hui

Pascal atteste que la plateforme Néméton existe. Aucun agent de la rédaction n'a lu son dépôt, `nemetonplateforme` : l'affirmation repose sur la parole de Pascal, non sur un fichier que le lecteur peut ouvrir. — *existe* [@pascal-2026-12-02-plateforme-nemeton-existe]

L'inventaire de l'audit du 28 novembre 2026 décrit ainsi le dépôt `nemetonplateforme`, lu à son dernier commit du 24 novembre 2026 : « Poste de pilotage, ADR et documentation. Aucun code produit ». La rédaction n'a pas rouvert ce dépôt. — *existe* [@texte-audit-l1-inventaire, l. 3, « 28 novembre 2026 » ; @texte-audit-l1-inventaire, l. 54, « Poste de pilotage, ADR et documentation. Aucun code produit »]

Les consignes de développement du paquet `nemeton` s'ouvrent sur cette phrase : « Néméton est une plateforme d'analyse forestière systémique ». Elles font du paquet le « cœur métier » et placent l'application dans un paquet séparé, `nemetonshiny`. — *existe* [@nemeton-claude-md, l. 5, « Néméton est une plateforme d'analyse forestière systémique » ; @nemeton-claude-md, l. 7, « cœur métier »]

Aucune source du registre ne dit ce qu'est la plateforme Néméton : de quoi elle est faite, si elle comprend le paquet `nemeton`, son application ou le sommier de `sommieR`, ni si elle est la « plateforme » que nomment les consignes du paquet. À trancher par Pascal. — *ouvert* [@pascal-2026-12-02-plateforme-nemeton-existe]

Ce qui mesure aujourd'hui, et que le lecteur peut ouvrir, c'est le paquet `nemeton`, à la version que cite la [section 3](03-mesurer-vivreenforet.md). Elle donne aussi les trois fonctions que la documentation du paquet déclare stables, pour lire les familles, les indicateurs et leurs libellés. — *existe* [@pascal-2026-11-28-autorite-code-document ; @pascal-2026-11-29-version-nemeton ; @nemeton-indicator-config, indicator_families() l. 657 et 681, indicator_labels() l. 877 et 899 ; @nemeton-indicators-core, list_indicators() l. 400 et 417]

À cette version, le paquet ne nomme GroundForest qu'une fois : ses consignes de développement le rangent parmi les exports d'un contexte « Interopérabilité ». Aucune fonction du paquet ne porte ce nom. — *existe* [@nemeton-claude-md, l. 113, « export IFN, GroundForest, QField, OGC »]

## Le précédent du sommier

Le dépôt `sommieR`, de Pascal, contient un paquet R qui tient le sommier des forêts. Son README dit du sommier qu'il est un « système de registres permanents » : « l'aménagement dit ce qui est prévu, le sommier enregistre ce qui advient ». Son premier invariant : « On n'écrase jamais, on ajoute. » — *existe* [@texte-sommier-readme, l. 13, « système de registres permanents » ; @texte-sommier-readme, l. 14 et 15, « l'aménagement dit ce qui est prévu, le sommier enregistre ce qui advient » ; @texte-sommier-readme, l. 22, « Les trois invariants » ; @texte-sommier-readme, l. 24, « On n'écrase jamais, on ajoute. »]

Les entrées du sommier forment « un journal à chaînage de hachages » : l'empreinte de chaque entrée est calculée sur l'entrée et sur l'empreinte de la précédente. Changer une entrée passée casse la vérification de cette chaîne de hachages. La chaîne de hachages « ne demande de faire confiance à personne » : « Un destinataire vérifie un export hors ligne ». Le paquet « horodate la tête » de la chaîne de hachages, et sa feuille de route parle d'« ancrage RFC 3161 ». — *existe* [@texte-sommier-readme, l. 36, « un journal à chaînage de hachages » ; @texte-sommier-readme, l. 39, formule ; @texte-sommier-readme, l. 52, « Rien, sans casser la vérification » ; @texte-sommier-readme, l. 54 et 55, « ne demande de faire confiance à personne » ; @texte-sommier-readme, l. 55, « Un destinataire vérifie un export hors ligne » ; @texte-sommier-readme, l. 287, « horodate la tête indépendamment de tout visa » ; @texte-sommier-readme, l. 447, « ancrage RFC 3161 »]

Le README écarte la blockchain et dit pourquoi : « Aucune blockchain. Les acteurs sont identifiés, l'autorité de validation est désignée par le droit », et la valeur probante en France passe « par le cadre eIDAS ». — *existe* [@texte-sommier-readme, l. 58 et 59, « Aucune blockchain. Les acteurs sont identifiés, l'autorité de validation est désignée par le droit » ; @texte-sommier-readme, l. 59 et 60, « par le cadre eIDAS »]

## Ce qui irait sur une blockchain

La décision écrit de la blockchain qu'elle est « Réservée à JOURNAL, TAR, TSL, à l'accès à GFG et aux votes ». Elle écrit aussi : « mesures et preuves dans le sommier, empreintes ancrées ». Le tableau reprend ce partage avec ses mots, sans rien y ajouter. — *spécifié* [@pascal-2026-11-28-blockchain]

| Ce qui est concerné | Ce qu'en écrit la décision | État et sources |
|---|---|---|
| JOURNAL | Dans la liste de ce à quoi la blockchain est « Réservée » | *spécifié* [@pascal-2026-11-28-blockchain] |
| TAR et TSL | Dans la liste de ce à quoi la blockchain est « Réservée » | *spécifié* [@pascal-2026-11-28-blockchain] |
| L'accès à GFG | Dans la liste de ce à quoi la blockchain est « Réservée » | *spécifié* [@pascal-2026-11-28-blockchain] |
| Les votes | Dans la liste de ce à quoi la blockchain est « Réservée » | *spécifié* [@pascal-2026-11-28-blockchain] |
| Les mesures | « dans le sommier » | *spécifié* [@pascal-2026-11-28-blockchain] |
| Les preuves | « dans le sommier » | *spécifié* [@pascal-2026-11-28-blockchain] |
| Les empreintes | « ancrées » | *spécifié* [@pascal-2026-11-28-blockchain] |

Ce document ne choisit pas de blockchain : il en décrit le périmètre, et laisse la chaîne à instruire. — *existe* [@pascal-2026-11-28-hors-perimetre]

Le choix de la chaîne est ouvert ; il sera instruit par une décision d'architecture. — *ouvert* [@pascal-2026-11-28-blockchain]

La décision ne donne pas ses raisons. Le sommier de `sommieR`, lui, se passe de blockchain, et son README dit les siennes. — *existe* [@pascal-2026-11-28-blockchain ; @texte-sommier-readme, l. 58 à 60, « Aucune blockchain »]

## Ce qui reste à décider

Les décisions n'écrivent pas ces points d'architecture, chacun à trancher par Pascal. — *ouvert* [@pascal-2026-12-02-plateforme-nemeton-existe ; @pascal-2026-11-28-groundforest ; @pascal-2026-11-28-blockchain]

- ce que la plateforme transmettra à GroundForest, sous quelle forme, à quel rythme, et qui écrira et tiendra cet échange ;
- ce que sera GroundForest comme logiciel, qui le construira et où il fonctionnera ;
- si la blockchain fera partie de GroundForest ;
- si le sommier de la décision est celui que tient `sommieR`, et comment les mesures et les preuves y entreront ;
- de quoi les empreintes seront prises, où et quand elles seront ancrées ;
- qui prendra la décision d'architecture sur la chaîne, sur quels critères, et avant quelle étape.

D'autres questions ouvertes touchent l'architecture sans relever d'elle seule : qui calculera les scores qui fondent une émission de TAR ou de TSL, et qui l'autorisera ([section 4.2](04-2-remunerer-tar-et-tsl.md)) ; qui délivrera la carte de membre de GFG ([section 5](05-gouverner-gfg.md)). — *ouvert* [@pascal-2026-11-28-vocation-et-ouverture ; @pascal-2026-11-28-gfg]

Le registre des hectares inscrits et les comptes de forêt seront tenus dans GroundForest ([section 4.1](04-1-remunerer-journal.md)). Rien ne pourra y être inscrit tant que GroundForest n'existera pas, même pour une expérimentation. — *spécifié* [@pascal-2026-12-04-registre-dans-groundforest]
