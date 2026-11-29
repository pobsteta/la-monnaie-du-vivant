# La monnaie du vivant — brief

> Rédigé par Claude avec `/imperatrice:brief` : à chaque question, une proposition de
> Claude que Pascal retient, corrige ou rejette ; relu par Pascal, puis critiqué par le
> `contradicteur`. Dans l'ordre : 1. ma réponse d'abord, dans les mots de Pascal ;
> 2. les questions et leurs propositions, ajustées aux réponses, puis le brief rédigé ;
> 3. la relecture de Pascal ; 4. la critique du contradicteur, puis les arbitrages de Pascal.

## Ma réponse d'abord (fiche n° 15)

> « J'attends de ce livre blanc une méthode parfaitement décrite pour être en cohérence totale avec Nemeton et nemetonplateforme »
>
> — Pascal, le 28 novembre 2026, dit avant toute proposition de Claude, recopié mot pour mot.

## Le problème, et pour qui (Abstraction)

- **Problème** : la méthode est décrite à quatre endroits qui ne disent pas la même chose : le livre *L'Empire des Forêts*, le code `nemeton`, la documentation de `nemetonplateforme` et le livre blanc reconstruit. Les douze dimensions ont trois définitions, le nombre d'indicateurs trois valeurs (31, 41, 44), TAR, TSL et GFG deux sens chacun. La partie monnaie et gouvernance n'est écrite nulle part de façon suivie. Quelqu'un qui veut comprendre, financer ou rejoindre le projet ne peut pas savoir ce qui existe, ce qui est décidé et ce qui reste ouvert. Constaté par l'audit documentaire du 28/11/2026 ([`docs/audit/L5-rapport-audit.md`](audit/L5-rapport-audit.md)), à la demande de Pascal. *(Proposition de Claude, retenue par Pascal le 28/11/2026.)*
- **Bénéficiaires** : *(proposition de Claude, validée par Pascal le 28/11/2026)*
  - **d'abord** : ceux qui construisent Néméton, c'est-à-dire Pascal et les agents qui écrivent le code et la documentation de `nemeton` et de `nemetonplateforme`. Ils ont besoin d'une référence unique à laquelle se conformer ;
  - **ensuite** : ceux qui rejoindront le projet et siégeront dans les trois chambres, soit les propriétaires et gestionnaires forestiers, les habitants et les collectivités, les scientifiques et les institutions ;
  - **enfin** : ceux qui pourraient le financer, qui y cherchent ce qui existe et ce qui est seulement projeté.
- **Coût complet aujourd'hui** : inconnu (ni Pascal ni une source ne le chiffre).

## Ce que fait La monnaie du vivant

- **En une phrase** : « La monnaie du vivant » décrit, en un seul document de référence, la méthode Néméton : comment on mesure la forêt en douze dimensions (VIVREENFORET), comment on la rémunère (JOURNAL, TAR et TSL) et comment on la gouverne (GFG), en donnant pour chaque affirmation sa source et son statut, afin que `nemeton` et `nemetonplateforme` puissent s'y conformer. *(Proposition de Claude, validée par Pascal le 28/11/2026. Le sujet est la méthode Néméton ; GroundForest y apparaît comme le système distinct qui portera la monnaie et les jetons.)*
- **Les gestes sur le terrain** : *(proposition de Claude, validée par Pascal le 28/11/2026)*
  - celui qui construit Néméton ouvre la section qui le concerne, y lit la définition qui fait foi et corrige le code ou la documentation qui s'en écarte ;
  - celui qui rejoint une chambre lit la partie sur la mesure, puis celle sur la gouvernance, et sait ce sur quoi il votera ;
  - celui qui envisage de financer lit l'état d'avancement et distingue ce qui existe de ce qui est projeté.
- **Ce qu'il produit** : *(proposition de Claude, validée par Pascal le 28/11/2026)*
  - le texte du livre blanc, écrit en Markdown dans ce dépôt, une section par fichier ;
  - un PDF, produit à partir de ces fichiers, pour la lecture et la diffusion (l'outil est à trancher par une ADR au crible FRANCE) ;
  - quatre annexes : le glossaire ; la table de passage entre les douze dimensions du livre et les familles du code ; la liste des écarts à corriger dans `nemeton` et `nemetonplateforme` (les corrections se font dans ces dépôts, pas ici) ; les questions ouvertes.

## Ce qu'il ne fait pas (hors périmètre)

*(Proposition de Claude, validée telle quelle par Pascal le 28/11/2026.)* Le livre blanc :

- **ne modifie pas le code** de `nemeton` ni la documentation de `nemetonplateforme` : il liste les écarts, les corrections se font dans ces dépôts ;
- **n'émet et ne vend aucun jeton**, et ne constitue ni une offre, ni une promesse de rendement, ni un avis juridique ;
- **ne fixe aucun paramètre chiffré encore ouvert** : taux de création de JOURNAL, nombre de parts par hectare, pondérations de TAR et TSL, taux de la réserve. Les valeurs données par le livre (20 % de réserve, 60 % du carbone vers TAR) sont citées comme exemples du livre, pas comme règles ;
- **ne choisit pas de blockchain** : le périmètre est décrit, la chaîne reste à instruire ;
- **ne présente pas comme existant** ce qui est seulement projeté ;
- **ne remplace pas le livre** *L'Empire des Forêts* : il en reprend la méthode, pas l'histoire forestière ;
- **ne tranche pas** les questions que Pascal a laissées ouvertes : voix des non-humains dans les chambres, financement de l'aval.

## Contraintes connues

- **Ce qui fait foi** : « ce qui fait foi, ce sont les 12 familles d'indicateurs, donc la méthode nemeton. Il faut donc aligner le livre blanc sur la méthode pas l'inverse » ; « oui les 12 familles sont celles du paquet nemeton » (Pascal, 28/11/2026). Le livre blanc décrit les douze familles que calcule le paquet `nemeton` ; il ne demande pas au code de changer. La liste du livre *L'Empire des Forêts* (Trame, Santé, Patrimoine, Éducation, Nuit) va en annexe historique, avec la table de passage.
- **TAR et TSL** : redéfinis pour que les douze familles du paquet s'y retrouvent. Principe validé par Pascal le 28/11/2026, sur proposition de Claude : une répartition **qualitative** en trois colonnes (surtout TAR, surtout TSL, partagée), **sans chiffres** ; les pondérations sont laissées au vote de GFG. TAR reste « la forêt qui se montre », TSL « la forêt qui soutient » (livre, ch. 19).
  - Première répartition proposée par Claude, à affiner indicateur par indicateur par une mission : surtout TAR : C, L, S, P, E ; surtout TSL : W, F, A, N ; partagées : B, R, T.
  - Réserves à écrire dans le livre blanc : S, P et E ne mesurent pas un service que le propriétaire améliore (on ne rémunère que les progrès) ; la nuit, le carbone du sol, le patrimoine et l'éducation, que le livre rattachait à TAR et TSL, n'ont pas d'indicateur dans le paquet et vont à l'annexe des écarts.
  - Idée non tranchée : faire de la famille T un garde-fou (une coupe rase détectée suspend l'émission) plutôt qu'une famille pondérée. À trancher par Pascal.

- **Sources hors dépôt** : le livre *L'Empire des Forêts* reste hors du dépôt, qui est public (« Oui effectivement il reste hors dépôt », Pascal, 28/11/2026, sur proposition de Claude). Le livre blanc le cite par chapitre ; Pascal le joint quand une mission en a besoin.

- **Autres contraintes** *(proposition de Claude, validée par Pascal le 28/11/2026)* :
  - **Langue** : français. Les noms techniques du code restent tels quels (`nemeton`, noms de fonctions).
  - **Terminologie imposée** : VIVREENFORET sans accent ; « théorie relative de la monnaie » en toutes lettres ; Ğ1 (June) ; chambres HUM, FOR, EXP ; GFG est la gouvernance.
  - **Preuve** : chaque affirmation renvoie à une source (dépôt et chemin de fichier, chapitre du livre, ou décision datée de Pascal) et porte un statut.
  - **Temps des verbes** : le présent est réservé à ce qui existe ; ce qui est projeté s'écrit au futur ou au conditionnel.
  - **Formats** : Markdown dans le dépôt, formats ouverts, outils libres.
  - **Pas de date de remise fixée** : on lance petit, une première version courte, puis des cycles.

## Arbitrages de Pascal après la critique du contradicteur

> Critique rendue le 28/11/2026 (six points, voir `pilotage/journal.md`). Chaque arbitrage est de Pascal ; l'origine de la formulation est indiquée.

### Critique 2 — le dividende étendu au vivant

- **Fondement** : « Je m'appuie sur le fait que nous sommes dans un monde fini, donc la surface forestière est finie. » (Pascal, 28/11/2026.) Le nombre de parts est donc borné et vérifiable.
- **L'hectare de forêt est un membre** *(proposition de Claude d'après la parole de Pascal : « L'hectare de forêt meurt si la forêt ne peut plus y pousser, montée des eaux par exemple » ; retenue par Pascal le 28/11/2026)*. Il entre quand la forêt y est constatée et inscrite. Il sort quand la forêt ne peut plus y pousser : submersion, défrichement, artificialisation. Un incendie ou une tempête ne le font pas sortir, puisque la forêt y repousse.
- **À la sortie**, le dividende cesse. Le solde du compte reste affecté au massif dont l'hectare dépendait.
- **Le taux reste unique et fixe.** L'étude qui le fixera comparera deux durées : l'espérance de vie humaine et la durée d'existence d'un hectare forestier, à estimer d'après les statistiques de surface. Le livre blanc ne retient aucun chiffre. Bornes d'illustration calculées avec la formule du manuscrit de Bultot (§3.7) : 9,66 % par an pour 80 ans, 1,25 % par an pour 1000 ans.
- **Le nom** *(proposition de Claude, retenue par Pascal le 28/11/2026)* : JOURNAL est la **monnaie du vivant**. Elle s'inspire de la théorie relative de la monnaie et en reprend le mécanisme, le Dividende Universel à taux fixe. Elle s'en écarte sur un point, dit clairement : ses membres ne sont pas seulement des humains, mais aussi les hectares de forêt. Le livre blanc ne l'appelle donc pas « monnaie libre » au sens de Laborde. Corrige le brief de mission de novembre 2026 sur ce mot.
- **Pas de plafond de parts, verrou sur la dépense** *(proposition de Claude, validée par Pascal le 28/11/2026)* : chaque hectare de forêt inscrit reçoit son dividende, quel que soit son propriétaire ; aucun plafond ne limite le nombre d'hectares qu'un même titulaire peut inscrire. En contrepartie, un hectare ne peut être inscrit qu'une fois, et le dividende d'un massif ne peut être dépensé que pour ce massif. Les dépenses de chaque compte de forêt sont publiées. Limite assumée : ce choix ne répond pas à l'inquiétude d'une monnaie créée surtout sur les terres de quelques grands propriétaires.
- **Qui signe pour le compte d'une forêt** *(proposition de Claude, retenue par Pascal le 28/11/2026)* : celui qui a la charge légale de la forêt engage la dépense, c'est-à-dire son propriétaire ou le gestionnaire qu'il a désigné. Il ne peut dépenser que pour des usages admis, dont la liste est votée par GFG (par exemple travaux, protection, suivi, restauration). Chaque dépense est publiée, avec le massif concerné ; une chambre peut la contester, et la contestation est tranchée par GFG selon sa règle de vote. Reste ouvert : qui parle au nom des vivants non humains quand le propriétaire et l'intérêt de la forêt divergent (ici, les chambres, par le droit de contester).

### Critique 1 — qui fait foi, et qui vérifie

*(Proposition de Claude, validée par Pascal le 28/11/2026. Elle précise la rubrique « Bénéficiaires » et la contrainte « Ce qui fait foi ».)*

- **Pour la mesure, le code `nemeton` fait foi.** Le livre blanc décrit les douze familles et leurs indicateurs d'après une version précise du paquet, qu'il cite. Il ne recopie pas ce que le code sait dire lui-même : il y renvoie.
- **Pour la monnaie et la gouvernance, le livre blanc fait foi.** JOURNAL, TAR, TSL et GFG n'existent nulle part ailleurs ; c'est ici qu'ils sont définis. « Une référence unique à laquelle se conformer » ne vaut que pour cette partie.
- **La vérification** : à chaque nouvelle version du paquet `nemeton`, l'orchestrateur compare la partie « mesure » du livre blanc au code et signale les écarts à Pascal, qui décide de la mise à jour.
- **L'annexe des écarts** change d'objet : elle ne liste plus des corrections à imposer au code, mais les incohérences internes des dépôts que la rédaction révèle (numéros de version, décomptes d'indicateurs qui ne concordent pas).

### Critique 3 — le cadre juridique et le mot « livre blanc »

*(Proposition de Claude, validée par Pascal le 28/11/2026. Vérifié par l'orchestrateur sur le site de l'AMF, page « Émission / admission de crypto-actifs » : sous le règlement MiCA, le livre blanc d'une offre de crypto-actifs au public est notifié à l'AMF au moins 20 jours ouvrables avant sa publication. L'orchestrateur n'est pas juriste et ne conclut pas sur l'application de ce régime au présent document.)*

1. **Le titre reste « La monnaie du vivant »**, avec pour sous-titre « Document de référence de la méthode Néméton ». Le mot « livre blanc » n'apparaît plus sur le document publié ; il reste le nom d'usage dans le dépôt.
2. **Un avertissement en tête** : ce document n'est pas un livre blanc sur les crypto-actifs au sens du règlement MiCA ; il ne propose aucun jeton et ne précède aucune offre.
3. **Une section « cadre réglementaire »** nomme les textes à examiner et inscrit la qualification de JOURNAL, TAR et TSL comme « à instruire par un juriste avant toute émission ». Le document ne conclut rien lui-même.

### Critique 4 — TAR et TSL face aux cadres de certification existants

*(Proposition de Claude, retenue par Pascal le 28/11/2026. Les articles du Label Bas Carbone cités par le contradicteur n'ont pas été recontrôlés par l'orchestrateur.)*

1. **Le profil de référence** : le document reprend la règle du livre (un profil initial par forêt, puis la mesure des écarts ; ch. 19 §3.1) et inscrit en question ouverte la façon de l'établir et de le faire vérifier.
2. **Une annexe de correspondance** : un tableau qui met en face de chaque mécanisme de TAR et TSL son équivalent dans les cadres existants (Label Bas Carbone, paiements pour services environnementaux, cadres de crédits biodiversité), avec leurs sources vérifiées. À confier à un agent chargé des référentiels ; Pascal valide.
3. **Un seuil de précision pour émettre** *(proposition de Claude, absente du livre et du code)* : TAR et TSL ne peuvent être émis qu'au-dessus d'un niveau de précision (NDP) minimal, à fixer par GFG ; au niveau 0 (données publiques seules), aucune émission n'est possible. Le dividende en JOURNAL ne dépend pas des scores et n'est pas concerné. Conséquence dite à Pascal : avec l'application telle qu'elle est aujourd'hui, aucun jeton TAR ou TSL ne pourrait être émis.

### Critique 5 — les douze familles dans TAR et TSL

*(Règle proposée par Claude d'après la parole de Pascal : « À terme seule les familles comptent car les indicateurs les constituants vont évoluer avec le temps » ; retenue par Pascal le 28/11/2026. **Elle remplace**, dans les contraintes ci-dessus, la « première répartition proposée », les « réserves » sur S, P, E et l'« idée non tranchée » sur T.)*

- **La vocation, par famille** (partie stable du document) : chacune des douze familles est rattachée à TAR, à TSL ou aux deux, d'après son sens.
  - surtout TAR : C (Carbone & Vitalité), L (Paysage), S (Social & Récréatif), P (Production), E (Énergie & Climat) ;
  - surtout TSL : W (Eau), F (Fertilité des Sols), A (Air & Microclimat), N (Naturalité) ;
  - partagées : B (Biodiversité), R (Risques & Résilience), T (Dynamique Temporelle).
- **L'ouverture à l'émission, par version** : une famille ne donne lieu à des jetons que si ses indicateurs du moment mesurent un service que le gestionnaire peut améliorer *(critère formulé par Claude d'après la règle du livre, ne rémunérer que les progrès)*. Ce constat est daté, refait à chaque version du paquet `nemeton`, et voté par GFG.
- **L'état à la version d'aujourd'hui**, donné en annexe et non dans le corps du texte : S, P et E ne sont pas ouvertes à l'émission, parce que leurs indicateurs actuels décrivent un contexte ou du bois déjà payé par le marché ; T sert de garde-fou, une coupe rase détectée suspendant l'émission.

### Critique 6 — qui décide des paramètres, et comment citer le livre

*(Proposition de Claude, retenue par Pascal le 28/11/2026.)*

1. **Un tableau des paramètres ouverts.** Pour chacun, le document dit qui décide, quand, et dans quelle plage si elle est connue. Il ne fixe aucune valeur.

   | Paramètre | Qui décide | Quand | Plage connue |
   |---|---|---|---|
   | Taux de création de JOURNAL | Une étude, puis Pascal | Avant tout lancement ; ensuite fixe | Entre 1,25 % et 9,7 % par an (bornes d'illustration) |
   | Nombre de parts par hectare | Une étude, puis Pascal | Avant tout lancement | Aucune |
   | Taux de la réserve | GFG | À chaque révision | 10, 20 ou 30 % (exemples du livre, ch. 20 §2.1) |
   | Pondérations de TAR et TSL | GFG | À chaque révision | Aucune |
   | Niveau de précision minimal pour émettre | GFG | Avant la première émission | Au-dessus du niveau 0 |
   | Usages admis pour les comptes de forêt | GFG | Avant le premier dividende | Aucune |

2. **L'amorçage.** Tant que les trois chambres ne sont pas constituées, Pascal, porteur du projet, arrête les valeurs de départ pour les expérimentations. Elles sont marquées « provisoires » et GFG les confirme ou les révise dès qu'elle existe. Le taux de création et le nombre de parts restent à Pascal après l'amorçage, le taux étant hors de portée de la gouvernance.
3. **Les citations du livre.** Chaque renvoi donne le chapitre et la section, l'ISBN (9798261956099) et une courte citation entre guillemets, pour que le lecteur sans le livre puisse juger sur pièce.

### Correction du 29/11/2026 — noms des familles

Les noms des familles sont ceux du code (`R/indicator-config.R`, champ `name_fr`), puisque le code fait foi pour la mesure : « Eau », « Fertilité des Sols », « Dynamique Temporelle », « Social & Récréatif », « Production ». Les noms « Social & Usages » et « Production & Économie », pris dans le `CLAUDE.md` du paquet, ont été remplacés dans la critique 5 (ADR 0003).
