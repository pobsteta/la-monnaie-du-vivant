# Rémunérer : TAR et TSL

TAR et TSL sont des projets : aucune émission de TAR ou de TSL n'est décidée au 1er décembre 2026 ([section 0](00-avertissement.md)). — *existe* [@pascal-2026-12-01-aucune-emission-decidee]

TAR, intitulé « Arbres & canopée », et TSL, intitulé « Sols & eau », seront des jetons de progrès, et seulement cela. Ce qu'ils rémunéreront porte le nom de services écosystémiques. — *spécifié* [@pascal-2026-11-28-tar-tsl ; @pascal-2026-11-29-jetons-de-progres]

Dans cette section, « la monnaie du vivant » désigne l'ensemble formé par JOURNAL, TAR et TSL, l'un des deux sens que donne le [glossaire](annexe-a-glossaire.md). — *existe* [@pascal-2026-12-02-monnaie-du-vivant-selon-le-contexte]

TAR et TSL s'ajouteront au dividende de JOURNAL, qui sera un socle versé sans condition à toute forêt inscrite ([section 4.1](04-1-remunerer-journal.md)). Les jetons viendront en plus, selon les progrès mesurés. — *spécifié* [@pascal-2026-11-28-parts-et-socle]

Deux règles du projet encadrent la section. La première est un principe : « on ne commence pas par vendre un jeton ». La seconde : pour TAR et TSL, Produire, Protéger, Partager reste la boussole, sans être une règle qui s'impose à eux ([section 2](02-la-boussole.md)). — *spécifié* [@pascal-2026-11-29-pas-de-jeton-d-abord ; @pascal-2026-12-02-boussole-sans-regle]

Dans ce document, le mot « jeton » désigne TAR et TSL, et eux seuls : un jeton sera une unité attribuée à une forêt pour un progrès mesuré. Une émission est toute création d'unités de JOURNAL, de TAR ou de TSL attribuées à un compte, expérimentations comprises. Le [glossaire](annexe-a-glossaire.md) donne les deux définitions. — *spécifié* [@pascal-2026-12-04-sens-de-jeton ; @pascal-2026-12-04-sens-d-emission]

Les paragraphes de cette section qui citent une clé `claude-2026-12-05-…` disent des décisions prises par l'orchestrateur le 5 décembre 2026, par délégation de Pascal, et non par Pascal ; elles attendent sa lecture ([section 0](00-avertissement.md)). — *existe* [@pascal-2026-12-05-delegation-questions-restantes]

## Ce qu'écrit le livre

Le livre pose la question de départ : si l'on sait décrire ce que fait une forêt, « peut-on, doit-on, lier de la monnaie à ces signes ? » Il y voit « le passage délicat de l’indice à la valeur ». — *existe* [@livre, ch. 19, « peut-on, doit-on, lier de la monnaie à ces signes ? » ; @livre, ch. 19, « le passage délicat de l’indice à la valeur »]

Son but est dit ainsi : faire en sorte que « les gestes qui améliorent le vivant ne soient plus systématiquement perdants face à ceux qui le dégradent ». Il ajoute une mise en garde : « il faut le faire avec une grande méfiance ». — *existe* [@livre, ch. 19 §1, « les gestes qui améliorent le vivant ne soient plus systématiquement perdants face à ceux qui le dégradent » ; @livre, ch. 19 §1, « il faut le faire avec une grande méfiance »]

Le livre décrit TAR et TSL comme deux « antennes écologiques ». Pour lui, « TAR se concentre sur ce que l’on voit et ce que l’on ressent en premier lorsque l’on entre en forêt » ; à l'inverse, « TSL plonge dans la profondeur et la lenteur ». Il résume : « TAR parle à la forêt qui se montre », et TSL « à la forêt qui soutient ». — *existe* [@livre, ch. 19 §2, « antennes écologiques » ; @livre, ch. 19 §2.1, « TAR se concentre sur ce que l’on voit et ce que l’on ressent en premier lorsque l’on entre en forêt » ; @livre, ch. 19 §2.2, « TSL plonge dans la profondeur et la lenteur » ; @livre, ch. 19 §2.2, « TAR parle à la forêt qui se montre » ; @livre, ch. 19 §2.2, « à la forêt qui soutient »]

Il dit pourquoi il en faut deux : « TAR sans TSL risquerait d'encourager des forêts spectaculaires mais fragiles », et TSL sans TAR « pourrait financer des sanctuaires discrets mais socialement invisibles ». — *existe* [@livre, ch. 19 §2.2, « TAR sans TSL risquerait d'encourager des forêts spectaculaires mais fragiles » ; @livre, ch. 19 §2.2, « pourrait financer des sanctuaires discrets mais socialement invisibles »]

Le livre écrit que Néméton répartit chaque indicateur entre les deux jetons « via une matrice de pondération », dont il donne des exemples chiffrés. — *existe* [@livre, ch. 19 §2.2, « via une matrice de pondération »]

Ce document n'en retient aucun : les pondérations de TAR et de TSL sont un paramètre ouvert, voté par GFG (voir le dernier tableau de cette section). — *ouvert* [@pascal-2026-11-28-parametres-ouverts-et-amorcage]

## Les douze familles dans TAR et TSL

Pascal a dit : « À terme seule les familles comptent car les indicateurs les constituants vont évoluer avec le temps ». — *existe* [@pascal-2026-11-28-seules-les-familles-comptent]

La règle qui en est tirée a deux niveaux. D'abord, chacune des douze familles sera rattachée à TAR, à TSL ou aux deux, d'après son sens : c'est la partie stable. Ensuite, l'ouverture à l'émission sera constatée à chaque version du paquet `nemeton` et votée par GFG. — *spécifié* [@pascal-2026-11-28-vocation-et-ouverture]

La règle par laquelle chaque famille est rattachée à TAR, à TSL ou aux deux s'appelle le « rattachement ». « Vocation » est gardé pour ce que la famille a pour objet. Ce que cela coûte : les sources emploient « vocation » dans les deux sens ; le document en fixe un. — *spécifié* [@claude-2026-12-05-nom-du-rattachement ; @pascal-2026-11-28-vocation-et-ouverture ; @pascal-2026-12-01-vocations-des-familles]

Le tableau donne, pour chaque famille, sa vocation validée par Pascal et son rattachement. Les noms et l'ordre des familles sont ceux du paquet ([section 3](03-mesurer-vivreenforet.md)). — *spécifié* [@pascal-2026-12-01-vocations-des-familles ; @pascal-2026-11-28-rattachement-des-familles]

| Lettre | Famille | Vocation | Rattachement | État et sources |
|---|---|---|---|---|
| C | Carbone & Vitalité | Le carbone que la forêt retient et la vigueur qui lui permet de continuer à le retenir. | Surtout TAR | *spécifié* [@pascal-2026-12-01-vocations-des-familles ; @pascal-2026-11-28-rattachement-des-familles] |
| B | Biodiversité | La capacité de la forêt à accueillir le vivant dans toute sa diversité. | Partagée | *spécifié* [@pascal-2026-12-01-vocations-des-familles ; @pascal-2026-11-28-rattachement-des-familles] |
| W | Eau | Ce que la forêt fait à l'eau, et ce que l'eau fait à la forêt. | Surtout TSL | *spécifié* [@pascal-2026-12-01-vocations-des-familles ; @pascal-2026-11-28-rattachement-des-familles] |
| A | Air & Microclimat | Comment la forêt tempère le climat local et protège l'air qui l'entoure. | Surtout TSL | *spécifié* [@pascal-2026-12-01-vocations-des-familles ; @pascal-2026-11-28-rattachement-des-familles] |
| F | Fertilité des Sols | Le sol forestier, sa fertilité et sa tenue. | Surtout TSL | *spécifié* [@pascal-2026-12-01-vocations-des-familles ; @pascal-2026-11-28-rattachement-des-familles] |
| L | Paysage | La place de la parcelle dans son paysage et la cohérence du massif. | Surtout TAR | *spécifié* [@pascal-2026-12-01-vocations-des-familles ; @pascal-2026-11-28-rattachement-des-familles] |
| T | Dynamique Temporelle | La forêt dans la durée, son histoire, ses changements, sa trajectoire. | Partagée | *spécifié* [@pascal-2026-12-01-vocations-des-familles ; @pascal-2026-11-28-rattachement-des-familles] |
| R | Risques & Résilience | Les aléas qui menacent la forêt et sa capacité à s'en relever. | Partagée | *spécifié* [@pascal-2026-12-01-vocations-des-familles ; @pascal-2026-11-28-rattachement-des-familles] |
| S | Social & Récréatif | Ce que la forêt offre aux personnes, accueil, usages, ressourcement. | Surtout TAR | *spécifié* [@pascal-2026-12-01-vocations-des-familles ; @pascal-2026-11-28-rattachement-des-familles] |
| P | Production | Le bois que la forêt peut fournir durablement. | Surtout TAR | *spécifié* [@pascal-2026-12-01-vocations-des-familles ; @pascal-2026-11-28-rattachement-des-familles] |
| E | Énergie & Climat | La part que la forêt prend à l'énergie et au climat. | Surtout TAR | *spécifié* [@pascal-2026-12-01-vocations-des-familles ; @pascal-2026-11-28-rattachement-des-familles] |
| N | Naturalité | Combien la forêt est proche d'une forêt peu touchée par l'homme. | Surtout TSL | *spécifié* [@pascal-2026-12-01-vocations-des-familles ; @pascal-2026-11-28-rattachement-des-familles] |

Le livre range lui aussi les lettres entre les deux jetons, mais pas toujours avec le sens du paquet : il lit par exemple S comme « S (Santé - bien-être en forêt) » et N comme « N (Nuit) ». Pour T, S, P, E et N, les familles du paquet n'ont pas le sens du livre ; Pascal l'a vu avant de valider les vocations. — *existe* [@livre, ch. 19 §2.1, « S (Santé - bien-être en forêt) » ; @livre, ch. 19 §2.2, « N (Nuit) » ; @pascal-2026-12-01-vocations-des-familles, journal l. 191]

Le rattachement ne suffira pas pour émettre. Une famille ne donnera lieu à des jetons que si ses indicateurs du moment mesurent un service que le gestionnaire peut améliorer. Ce constat sera daté, refait à chaque version du paquet `nemeton`, et voté par GFG. — *spécifié* [@pascal-2026-11-28-vocation-et-ouverture]

L'état de ce constat, famille par famille, à la version citée du paquet, sera donné en annexe et non dans le corps du texte : voir l'[annexe F](annexe-f-ouverture-a-l-emission.md). — *spécifié* [@pascal-2026-11-28-vocation-et-ouverture]

L'ouverture de C, B, W, A, F, L, R et N à l'émission sera votée par GFG, à chaque version du paquet, comme Pascal l'a décidé pour toute famille ; pendant l'amorçage, Pascal l'arrêtera à titre provisoire. Le document ne dit pas aujourd'hui lesquelles seront ouvertes. Ce que cela coûte : aucune émission ne sera possible avant ce vote. — *spécifié* [@claude-2026-12-05-ouverture-des-huit-familles ; @pascal-2026-11-28-vocation-et-ouverture]

La famille T ne sera pas ouverte à l'émission : elle servira de garde-fou, par l'indicateur T3 des coupes rases. Ce que cela coûte : quand T3 ne rendra pas de valeur pour un compte, aucun jeton ne sera émis pour ce compte ; à `v2026.11.49`, T3 dépend d'un produit de données ([annexe F](annexe-f-ouverture-a-l-emission.md)). — *spécifié* [@claude-2026-12-05-famille-t-garde-fou]

## Récompenser les progrès

Le livre pose une règle : « On ne rémunère jamais la dégradation. » — *existe* [@livre, ch. 19 §3, « On ne rémunère jamais la dégradation. »]

Le document reprend la règle du livre : un profil initial par forêt, puis la mesure des écarts. — *spécifié* [@pascal-2026-11-28-profil-de-reference]

Le livre l'écrit ainsi : pour chaque forêt inscrite, « on calcule d’abord son profil 12D de référence », puis, à chaque période, « on mesure l’évolution de ses scores ». — *existe* [@livre, ch. 19 §3.1, « on calcule d’abord son profil 12D de référence » ; @livre, ch. 19 §3.1, « on mesure l’évolution de ses scores »]

Le livre lie les émissions à ces « progrès marginaux ». Si certains scores augmentent de manière significative, « la forêt devient éligible à une émission de nouveaux tokens ». S'ils stagnent, « l'émission est nulle ou très faible ». S'ils régressent, elle est suspendue. — *existe* [@livre, ch. 19 §3.1, « Les émissions de TAR et de TSL sont liées à ces progrès marginaux » ; @livre, ch. 19 §3.1, « la forêt devient éligible à une émission de nouveaux tokens » ; @livre, ch. 19 §3.1, « l'émission est nulle ou très faible »]

Il en tire la conséquence : « on ne paie pas pour le simple fait de posséder une belle forêt héritée du passé », mais « pour l'effort actualisé de la maintenir ou de l'améliorer ». — *existe* [@livre, ch. 19 §3.1, « on ne paie pas pour le simple fait de posséder une belle forêt héritée du passé » ; @livre, ch. 19 §3.1, « pour l'effort actualisé de la maintenir ou de l'améliorer »]

Le profil de référence d'un compte de forêt sera la première mesure VIVREENFORET faite après son inscription, par le paquet `nemeton` à sa version du moment. Il sera publié avec la version du paquet et les données employées, et ne se modifiera plus. — *spécifié* [@pascal-2026-12-05-profil-de-reference]

Ce que cela coûte, dit à Pascal avant sa réponse : la vérification, ce sera de pouvoir recalculer le profil, non un audit ; une forêt dégradée juste avant l'inscription partira d'un profil bas, et sa simple remontée comptera comme progrès ; un changement de version du paquet rendra l'ancienne mesure et la nouvelle difficiles à comparer. — *spécifié* [@pascal-2026-12-05-profil-de-reference]

Sur la durée d'une période de mesure, Pascal a répondu : « Comme pour les mesures de placettes permanentes prévoir 5 ans entre chaque mesure pour éviter de mesurer du bruit ». La durée d'une période de mesure sera donc de cinq ans. Ce n'est pas un paramètre voté par GFG. — *spécifié* [@pascal-2026-12-05-periode-de-cinq-ans]

La référence aux placettes permanentes n'est portée par aucune source du registre. — *existe* [@pascal-2026-12-05-periode-de-cinq-ans]

Il en découle que la première mesure d'un progrès viendra cinq ans après le profil de référence : aucun TAR ni TSL ne pourrait être émis pour une forêt avant cinq ans. Le dividende de JOURNAL, lui, restera annuel ([section 4.1](04-1-remunerer-journal.md)). — *spécifié* [@pascal-2026-12-05-periode-de-cinq-ans ; @pascal-2026-12-04-dividende-annuel]

Un progrès sera significatif quand l'écart mesuré entre deux périodes dépassera l'incertitude de la mesure, au niveau de précision où elle aura été faite ; en dessous, il comptera pour nul. Un indicateur dont le paquet ne donne pas l'incertitude ne pourra pas fonder une émission. Le progrès se lira sur les seules familles ouvertes à l'émission. Ce que cela coûte : le seuil découlera de la qualité de la mesure, non d'un chiffre choisi. — *spécifié* [@claude-2026-12-05-progres-significatif]

À `v2026.11.49`, le paquet ne donne d'incertitude de mesure pour aucun indicateur d'une unité. Ce qu'il appelle « confidence », pour chaque niveau de précision, est le rapport du poids cumulé du niveau au total, non une incertitude. Une seule colonne s'en approche : dans un mode optionnel, P2 donne l'erreur type relative de l'estimation de l'inventaire forestier pour la sylvoécorégion de l'unité, ou un échelon plus large, non pour l'unité elle-même. — *existe* [@nemeton-ndp, NDP_LEVELS l. 27 à 68, l. 140 et 141 ; @nemeton-indicators-productive, l. 298, 306 à 308 et 436 ; @claude-2026-12-05-aucune-incertitude-a-v2026-11-49]

La famille P n'étant pas ouverte à l'émission, la règle du progrès significatif est gardée : à cette version, aucun indicateur ne peut donc fonder une émission de TAR ou de TSL. Ce que cela coûte : aucun jeton ne sera possible tant que le paquet ne donnera pas l'incertitude de ses mesures ; c'est un travail à faire dans le paquet, hors de ce document. — *spécifié* [@claude-2026-12-05-aucune-incertitude-a-v2026-11-49 ; @claude-2026-12-05-progres-significatif]

Le nombre de jetons émis pour un compte de forêt sera proportionnel au progrès significatif de chaque famille ouverte, à la pondération de cette famille pour TAR ou pour TSL, et à la surface inscrite du compte. Le barème, nombre de jetons par point de progrès et par hectare, sera un paramètre voté par GFG (voir le dernier tableau de cette section). Ce que cela coûte : un paramètre de plus ; le livre parle d'une « matrice de pondération » sans donner cette formule. — *spécifié* [@claude-2026-12-05-conversion-en-jetons ; @livre, ch. 19 §2.2, « via une matrice de pondération »]

Les scores seront calculés par le paquet `nemeton`, à une version publiée, sur des données publiées : quiconque pourra refaire le calcul. Une émission découlera de l'application des règles votées ; GFG votera les règles, non chaque émission. Une chambre pourra contester une émission comme elle contestera une dépense. Ce que cela coûte : personne n'auditera forêt par forêt ; le contrôle reposera sur la possibilité de recalculer et sur la contestation. — *spécifié* [@claude-2026-12-05-calcul-des-scores-et-autorisation]

Une émission se contestera comme une dépense : par un vote d'une chambre, dans le même délai, tranchée à deux chambres sur trois. Si GFG donne raison à la chambre, les jetons émis à tort seront détruits. Pendant l'amorçage, Pascal contestera et tranchera seul, à titre provisoire, sans rien détruire. Ce que cela coûte : le délai de contestation vaudra pour les dépenses et pour les émissions ; pendant l'amorçage, une émission contestée restera en l'état. — *spécifié* [@claude-2026-12-05-contestation-d-une-emission]

Sans progrès significatif, l'émission sera nulle. Après une régression, aucune émission n'aura lieu tant que les scores n'auront pas retrouvé le dernier niveau qui a donné lieu à des jetons. Ce que cela coûte : le livre écrit « nulle ou très faible » : le document retient « nulle » ; un même progrès ne sera jamais payé deux fois. — *spécifié* [@claude-2026-12-05-stagnation-et-regression ; @livre, ch. 19 §3.1, « l'émission est nulle ou très faible »]

## Le seuil de précision pour émettre

TAR et TSL ne pourront être émis qu'au-dessus d'un niveau de précision minimal, que GFG fixera avant la première émission. Au niveau 0, celui des données publiques seules, aucune émission ne sera possible. Le dividende de JOURNAL, qui ne dépendra pas des scores, ne sera pas concerné. — *spécifié* [@pascal-2026-11-28-seuil-de-precision ; @pascal-2026-11-28-parametres-ouverts-et-amorcage]

Le paquet `nemeton` définit cinq niveaux de précision, de 0 à 4. Le niveau 0 réunit des données publiques : images satellitaires, climat, base topographique, relief. Le tableau « Les sources de données » de la [section 3](03-mesurer-vivreenforet.md) donne chaque niveau. — *existe* [@nemeton-ndp, NDP_LEVELS l. 27 à 68]

Quel niveau, au-dessus de 0, sera exigé : GFG le dira. Le document ne le fixe pas. — *ouvert* [@pascal-2026-11-28-seuil-de-precision ; @pascal-2026-11-28-parametres-ouverts-et-amorcage]

## La réserve de garantie

Le livre écrit : « Chaque émission de TAR ou de TSL est partagée en deux flux ». Environ 80 % vont « au propriétaire ou au gestionnaire, libres d’usage » ; 20 % « sont versés dans une réserve de garantie associée au projet ». Il précise : « Cette réserve est bloquée ». — *existe* [@livre, ch. 19 §3.2, « Chaque émission de TAR ou de TSL est partagée en deux flux » ; @livre, ch. 19 §3.2, « au propriétaire ou au gestionnaire, libres d’usage » ; @livre, ch. 19 §3.2, « sont versés dans une réserve de garantie associée au projet » ; @livre, ch. 19 §3.2, « Cette réserve est bloquée »]

Selon le livre, si les scores « baissent durablement sans cause naturelle majeure », une partie de la réserve « peut être détruite (burn) ou mise en sommeil ». La réserve sert alors de « mémoire économique ». — *existe* [@livre, ch. 19 §3.2, « baissent durablement sans cause naturelle majeure » ; @livre, ch. 19 §3.2, « peut être détruite (burn) ou mise en sommeil » ; @livre, ch. 19 §3.2, « mémoire économique »]

Pascal a retenu ce mécanisme. Chaque émission de TAR ou de TSL ira pour une part au propriétaire ou au gestionnaire, et pour l'autre part à une réserve bloquée. Cette réserve sera destructible si les scores baissent durablement sans cause naturelle. — *spécifié* [@pascal-2026-11-28-reserve-de-garantie]

Au ch. 20, le livre fait du pourcentage mis en réserve un choix à voter et en donne trois exemples, « (10 %, 20 %, 30 % ?) ». — *existe* [@livre, ch. 20 §2.1, « (10 %, 20 %, 30 % ?) »]

La répartition 80/20 du livre reste une hypothèse de travail. Le taux de la réserve sera un paramètre voté par GFG, à chaque révision. Ce document ne fixe aucun taux. — *ouvert* [@pascal-2026-11-28-reserve-de-garantie ; @pascal-2026-11-28-parametres-ouverts-et-amorcage]

Pour l'aléa, le livre écrit qu'après une tempête, un incendie d'origine naturelle ou une crise sanitaire, « l'émission de nouveaux TAR/TSL est bloquée ». La gouvernance « peut décider de ne pas brûler la réserve ». — *existe* [@livre, ch. 19 §3.3, « l'émission de nouveaux TAR/TSL est bloquée » ; @livre, ch. 19 §3.3, « peut décider de ne pas brûler la réserve »]

Une baisse sera durable quand elle sera significative et constatée à deux mesures de suite, soit dix ans. Ce que cela coûte : la réserve restera bloquée dix ans avant qu'on puisse y toucher. — *spécifié* [@claude-2026-12-05-baisse-durable ; @pascal-2026-12-05-periode-de-cinq-ans]

GFG constatera une cause naturelle et décidera de détruire une part de la réserve, par un vote à deux chambres sur trois, après un avis publié du collège scientifique. Ce que cela coûte : deux chambres pourront détruire la réserve d'un propriétaire contre l'avis de la chambre FOR. — *spécifié* [@claude-2026-12-05-cause-naturelle-et-destruction]

Aucune part de réserve ne sera détruite pendant l'amorçage, ni tant que le collège scientifique ne sera pas nommé : une destruction ne se défait pas. Pendant l'amorçage, Pascal constatera une cause naturelle à titre provisoire, sans rien détruire. Ce que cela coûte : une baisse durable sans cause naturelle restera sans effet tant que GFG et le collège scientifique n'existeront pas. — *spécifié* [@claude-2026-12-05-pas-de-destruction-sans-college]

La part de la réserve qui pourra être détruite sera en proportion du progrès perdu : toute la réserve si tout le progrès récompensé est perdu. Ce que cela coûte : aucun chiffre ; la proportion se calculera sur les mêmes mesures. — *spécifié* [@claude-2026-12-05-part-destructible]

Quand un hectare sortira par une cause naturelle constatée, la part de la réserve qui lui correspond ne sera pas détruite : elle restera au compte de forêt. Quand il sortira du fait de son propriétaire, défrichement, artificialisation ou retrait, elle sera détruite. Ce que cela coûte : il faudra constater la cause de chaque sortie ; un retrait volontaire coûtera la réserve : elle garantira la durée. — *spécifié* [@claude-2026-12-05-reserve-selon-la-cause-de-sortie ; @claude-2026-12-05-reserve-d-une-foret-qui-sort]

Les règles du livre pour l'aléa seront reprises : après une tempête, un incendie d'origine naturelle ou une crise sanitaire, constatés par GFG, l'émission sera bloquée pour la période, et la réserve ne sera pas détruite. Ce que cela coûte : une forêt sinistrée ne recevra ni jeton ni sanction ; le dividende de JOURNAL, lui, continuera. — *spécifié* [@claude-2026-12-05-alea-naturel]

Pendant l'amorçage, c'est Pascal qui constatera un aléa naturel, à titre provisoire, comme il constatera une cause naturelle. Ce que cela coûte : un rôle de plus pour Pascal pendant l'amorçage. — *spécifié* [@claude-2026-12-05-amorcage-alea-et-propositions]

## Les garde-fous du livre

Le livre nomme les risques : la « spéculation sur TAR/TSL », la « capture du système par les acteurs les plus riches », le « greenwashing » et la « complexité opaque ». Il juge : « Ces risques sont sérieux ». — *existe* [@livre, ch. 19 §4.1, « spéculation sur TAR/TSL » ; @livre, ch. 19 §4.1, « capture du système par les acteurs les plus riches » ; @livre, ch. 19 §4.1, « greenwashing » ; @livre, ch. 19 §4.1, « complexité opaque » ; @livre, ch. 19 §4.1, « Ces risques sont sérieux »]

Il esquisse cinq garde-fous structurels, qu'il dit pouvoir présenter comme des « contre-forces à la financiarisation ». — *existe* [@livre, ch. 19 §4.2, « contre-forces à la financiarisation » ; @livre, ch. 19 §4.2, « pas une seule entité chargée de produire les scores Néméton, mais un réseau d’équipes » ; @livre, ch. 19 §4.2, « publication des scores 12D, des pondérations, des émissions de tokens et de leurs détenteurs de premier rang » ; @livre, ch. 19 §4.2, « les décisions structurantes exigent au moins deux chambres sur trois » ; @livre, ch. 19 §4.2, « préférer des marchés lents, de gré à gré, ancrés dans les territoires » ; @livre, ch. 19 §4.2, « ne sont pas totalement déterritorialisés »]

- la pluralité d'oracles : « pas une seule entité chargée de produire les scores Néméton, mais un réseau d’équipes » ;
- la gouvernance multi-chambres, GFG : « les décisions structurantes exigent au moins deux chambres sur trois » ;
- la transparence radicale : « publication des scores 12D, des pondérations, des émissions de tokens et de leurs détenteurs de premier rang » ;
- la limitation des usages spéculatifs : « préférer des marchés lents, de gré à gré, ancrés dans les territoires » ;
- l'ancrage territorial des validateurs, qui « ne sont pas totalement déterritorialisés ».

Le livre ne promet pas qu'ils suffiront : « L'idée n’est pas d’affirmer que ces garde-fous suffiront ». Il ajoute « qu'aucune monnaie du vivant n’est neutre ». — *existe* [@livre, ch. 19 §4.2, « L'idée n’est pas d’affirmer que ces garde-fous suffiront » ; @livre, ch. 19 §4.2, « qu'aucune monnaie du vivant n’est neutre »]

Le deuxième garde-fou rejoint deux décisions de Pascal : GFG sera l'architecture de gouvernance à trois chambres, et les décisions structurantes y demanderont deux chambres sur trois ([section 5](05-gouverner-gfg.md)). — *spécifié* [@pascal-2026-11-28-gfg ; @pascal-2026-11-28-regle-de-vote]

Pour les quatre autres, l'orchestrateur a décidé, par délégation de Pascal, ce qui suit. — *spécifié* [@claude-2026-12-05-autres-garde-fous]

- Pluralité d'oracles : retenue sous la forme du calcul que quiconque pourra refaire, sans réseau d'équipes décidé.
- Transparence : retenue ; scores, pondérations et émissions seront publiés, par compte de forêt et sans nom.
- Limitation des usages spéculatifs : attend l'avis du juriste, avec la cession.
- Ancrage territorial des validateurs : renvoyé à la décision d'architecture sur la chaîne, comme un de ses critères ([section 6](06-architecture.md)).

Ce que cela coûte : deux des quatre garde-fous ne sont pas encore des règles. — *spécifié* [@claude-2026-12-05-autres-garde-fous]

TAR et TSL ne pourront pas être cédés tant que le juriste n'aura pas rendu son avis. La cession, et le marché où elle se ferait, se décideront après cet avis. Ce que cela coûte : tant que la cession ne sera pas ouverte, un jeton ne rapportera rien à qui le reçoit ; le livre, lui, écrit des jetons « libres d’usage ». — *spécifié* [@claude-2026-12-05-cession-apres-avis-du-juriste ; @livre, ch. 19 §3.2, « au propriétaire ou au gestionnaire, libres d’usage »]

Ce qui se décidera après l'avis du juriste, à trancher par Pascal : si TAR et TSL pourront être cédés, et sur quel marché ; si la limitation des usages spéculatifs sera retenue, et sous quelle forme. — *ouvert* [@claude-2026-12-05-cession-apres-avis-du-juriste ; @claude-2026-12-05-autres-garde-fous]

## Les paramètres ouverts de TAR et TSL

Pour chaque paramètre ouvert, le document dit qui décide, quand, et dans quelle plage si elle est connue. Il ne fixe aucune valeur. Il ne compte pas ses paramètres : il les donne dans le tableau. — *spécifié* [@pascal-2026-11-28-parametres-ouverts-et-amorcage ; @claude-2026-12-05-parametres-sans-nombre]

| Paramètre | Qui décide | Quand | Plage connue | État et sources |
|---|---|---|---|---|
| Taux de la réserve | GFG | À chaque révision | 10, 20 ou 30 % (exemples du livre, ch. 20 §2.1) | *ouvert* [@pascal-2026-11-28-parametres-ouverts-et-amorcage ; @pascal-2026-11-28-reserve-de-garantie ; @livre, ch. 20 §2.1, « Définir le pourcentage de tokens mis en réserve »] |
| Pondérations de TAR et TSL | GFG | À chaque révision | Aucune | *ouvert* [@pascal-2026-11-28-parametres-ouverts-et-amorcage] |
| Niveau de précision minimal pour émettre | GFG | Avant la première émission | Au-dessus du niveau 0 | *ouvert* [@pascal-2026-11-28-parametres-ouverts-et-amorcage ; @pascal-2026-11-28-seuil-de-precision] |
| Barème de conversion : nombre de jetons par point de progrès et par hectare | GFG | Non dit | Aucune | *ouvert* [@claude-2026-12-05-conversion-en-jetons ; @claude-2026-12-05-parametres-sans-nombre] |

Tant que les trois chambres ne seront pas constituées, Pascal, porteur du projet, arrêtera les valeurs de départ des expérimentations. Elles seront marquées « provisoires », et GFG les confirmera ou les révisera dès qu'elle existera, sauf le taux de création et le nombre de parts par hectare, qui ne seront ni confirmés ni révisés par GFG : ils resteront à Pascal, qui arrêtera le taux définitif au lancement ([section 4.1](04-1-remunerer-journal.md)). — *spécifié* [@pascal-2026-11-28-parametres-ouverts-et-amorcage ; @claude-2026-12-05-parametres-sans-nombre ; @pascal-2026-12-05-lancement-et-taux-provisoire]

La qualification juridique de TAR et de TSL reste à instruire par un juriste avant toute émission ([section 0](00-avertissement.md)). Ce document n'en conclut rien. — *ouvert* [@pascal-2026-11-28-titre-et-avertissement ; @pascal-2026-12-01-etat-de-l-avertissement]
