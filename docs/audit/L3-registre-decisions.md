# Livrable 3 — Registre des décisions

Audit GroundForest / ForestTokenDAO, 28 novembre 2026. Les identifiants entre parenthèses renvoient à la matrice de concordance (livrable 2).

**Très peu de décisions sont prouvées par une source autre que le brief.** Une seule validation explicite de Pascal a été retrouvée en conversation ; les autres décisions confirmées se lisent dans le code. Tout ce qui touche à la monnaie, aux jetons et à la gouvernance repose sur le brief ou reste ouvert.

## 0. Arbitrages de Pascal du 28 novembre 2026

Réponses données en conversation, une question à la fois, après remise de l'audit. Elles priment sur le classement « à arbitrer » de la matrice pour les éléments cités.

| N° | Question | Décision de Pascal | Effet sur le livre blanc | Matrice |
|---|---|---|---|---|
| Q1 | Nomenclature des douze dimensions | Celle du code `nemeton` : F Fertilité des sols, T Dynamique temporelle, R Risques & Résilience, S Social & Usages, P Production & Économie, E Énergie & Climat, N Naturalité | Tableau des dimensions refait d'après le code ; la liste du livre (Trame, Santé, Patrimoine, Éducation, Nuit) passe en annexe historique | V03, D04 |
| Q2 | Nature de TAR et TSL | Jetons de services : TAR « Arbres & canopée », TSL « Sols & eau » | Chapitre TAR/TSL réécrit ; « Tokenized Asset Registry » et « Tokenized Stewardship Ledger » supprimés | T01, T02, A08 |
| Q3 | GroundForest et la plateforme Néméton | GroundForest est un système distinct, alimenté par la plateforme Néméton | Architecture en deux blocs : Néméton mesure et exporte, GroundForest reçoit ; l'export reste à écrire | A01 |
| Q4 | Statut de la répartition 80/20 | Hypothèse de travail | Retirée des titres et du glossaire ; assiette et bénéficiaires en questions ouvertes | E01 |
| Q5 | La réserve de garantie est-elle la part de 20 % ? | Pas encore décidé | Les deux lectures sont exposées en questions ouvertes, aucune n'est retenue | E02 |

### 0 bis. Suite des arbitrages du 28 novembre 2026, après lecture du livre

Le livre *L'Empire des Forêts — De Colbert au Néméton* (Pascal Obstétar, © 2025, PDF du 10/02/2026) a été joint en cours de séance et lu par reconnaissance de caractères. Ses chapitres 17, 19 et 20 sont la source d'origine de TAR, TSL, GFG, des chambres, du 80/20 et de PPP. Plusieurs réponses données avant sa lecture ont été reposées à Pascal ; **la ligne la plus récente prime**.

| N° | Question | Décision de Pascal | Source ou remarque |
|---|---|---|---|
| Q1 bis | Nomenclature des douze dimensions | **Celle du livre** fait référence (F Fertilité, T Trame, R Résilience, S Santé, P Patrimoine, E Éducation, N Nuit). Le code est décrit comme une variante à aligner, avec table de passage. **Remplace Q1.** | Livre ch. 17 et ch. 19 §2 : TAR et TSL sont définis avec cette liste |
| Q5 bis | Réserve de garantie | Réglé par le livre : chaque émission de TAR ou de TSL va pour environ 80 % au propriétaire ou gestionnaire et pour 20 % à une réserve bloquée, destructible si les scores baissent durablement sans cause naturelle. Le taux est un paramètre voté. Reste « hypothèse de travail » (Q4). | Livre ch. 19 §3.2, ch. 20 §2.1. L'assiette est l'émission de jetons, pas une vente de bois |
| Q6 | « Monnaie du vivant » | Nom de l'ensemble à deux étages : JOURNAL (monnaie, dividende du vivant) et TAR/TSL (jetons de progrès) | Livre ch. 19 pour TAR/TSL ; le dividende est un apport de novembre 2026 |
| Q7 | Création de JOURNAL | Par le Dividende Universel de **tous les êtres vivants** de la forêt, l'homme compris (« l'homme fait partie du vivant de la forêt »). **Remplace le brief §3.6**, qui disait « membres humains ». | Parole de Pascal. Extension de la théorie relative de la monnaie, à présenter comme telle |
| Q8 | Dividende des non-humains | Versé au compte de leur forêt, dépensable pour elle seule, sous contrôle de la gouvernance : « une façon de rémunérer les services écosystémiques » | Parole de Pascal, sur proposition de l'assistant |
| Q9 | Comptage des non-humains | Nombre de parts fixe par hectare inscrit, identique pour toutes les forêts, sans lien avec les scores ; un humain vaut une part. Nombre de parts à fixer. | Proposition de l'assistant, retenue |
| Q10 | Dividende et jetons | Socle et complément : dividende sans condition pour toute forêt inscrite ; TAR et TSL en plus, selon les progrès mesurés | Cohérent avec le livre ch. 19 §3.1 (« on ne rémunère jamais la dégradation ») |
| Q11 | Taux c | Fixe, hors de portée de la gouvernance ; valeur arrêtée par une étude avant lancement ; pas de chiffre dans le livre blanc | Proposition de l'assistant, retenue |
| Q12 | JOURNAL et Ğ1 | Indépendantes, aucune passerelle prévue ; la Ğ1 est citée comme précédent | Proposition de l'assistant, retenue |
| Q13 bis | Vocabulaire | **Chambres** HUM, FOR, EXP ; « collège » réservé au collège scientifique. FOR comprend propriétaires, gestionnaires, coopératives, opérateurs économiques ; EXP comprend les institutions publiques. **Corrige le brief.** | Livre ch. 20 §1.1, ch. 18 §3.3 |
| Q14 bis | GFG | **L'architecture de gouvernance à trois chambres**, pas un jeton. Une carte de membre non cessible, une par personne, en est l'outil d'accès. **Corrige le brief.** | Livre ch. 20 (« une architecture de gouvernance : GFG ») |
| Q15 bis | Règle de vote | Deux chambres sur trois pour les décisions structurantes ; quasi-unanimité ou quorum renforcé pour les plus sensibles ; argumentaires majoritaires et minoritaires publiés. Le votant annonce sa casquette, qui est consignée. | Livre ch. 20 §1.2, §2.2 |
| Q16 | Blockchain | Réservée à JOURNAL, TAR, TSL, à l'accès à GFG et aux votes ; mesures et preuves dans le sommier, empreintes ancrées ; choix de la chaîne ouvert, à instruire par une décision d'architecture | Proposition de l'assistant, retenue |
| Q17 | VIVREENFORET | Nom du système à douze dimensions ; l'acrostiche est un « mantra », « non pas une définition précise » | Livre ch. 17 §5 |
| — | PPP | Triangle Produire, Protéger, Partager : la « boussole » dont les douze dimensions sont la déclinaison | Livre ch. 17 §1 |

Réponses remplacées, conservées pour mémoire : Q1 (liste du code), collèges avec aval dans FOR, GFG carte de membre, accord des trois collèges. Elles avaient été proposées par l'assistant avant lecture du livre.

Restent ouverts : le nombre de parts par hectare (Q9), la valeur de c (Q11), qui porte la voix des non-humains dans GFG, les exemples et la feuille de route (Q16 du §4), le financement de l'aval (Q17 du §4). La matrice de concordance (livrable 2) et le rapport (livrable 5) sont à corriger d'après le livre : plusieurs éléments classés « à arbitrer » y ont une source.

## 1. Décisions confirmées

### 1.1. Prouvées par une conversation ou par le code

| N° | Décision | Source |
|---|---|---|
| C1 | « Tout rendre visible, sans croire que tout se chiffre » : formulation du rapport entre mesure et forêt (V05) | Conversation « les 5 doigts de la main », 25/11/2026 : proposée par l'assistant, validée par Pascal (« La formule me va ») |
| C2 | La gouvernance est un « lieu d'écoute » ; les services de la forêt relèvent du temps long | Même conversation : correction de Pascal (« le majeur c'est temps long et service, l'annulaire gouvernance comme lieu d'écoute ») |
| C3 | Douze familles codées C, B, W, A, F, L, T, R, S, P, E, N (V02, N01) | `nemeton/CLAUDE.md`, convention de nommage ; `nemeton/R/family-system.R` |
| C4 | Niveau de précision (NDP) en 5 niveaux, poids de Fibonacci 1-1-2-3-5, « confiance φ » (N03 à N05) | `nemeton/R/ndp.R` ; ADR-011 cité dans `nemeton/CLAUDE.md` |
| C5 | Le registre du sommier forestier n'utilise pas de blockchain : chaîne de hachages et cadre eIDAS (A06) | `sommieR/README.md` l. 50-60 ; conversation « Package sommier par UGF », 04/09/2026 |
| C6 | Les paquets R `nemeton` et `nemetonshiny` sont sous licence GPL-3 | Fichiers `LICENSE` ; `nemetonplateforme/docs/ADR-015_Licence_GPL3.md` |

### 1.2. Énoncées par le brief, sans décision d'origine retrouvée

Le brief est porté par Pascal : ses affirmations fermes sont tenues pour des décisions de niveau de preuve moyen. C'est une interprétation de l'audit.

| N° | Décision | Source |
|---|---|---|
| B1 | La théorie relative de la monnaie de Stéphane Laborde est la référence théorique principale (M01) | Brief §2.1 |
| B2 | La monnaie libre du projet s'appelle JOURNAL (M02) | Brief §3.6 : « nom retenu » |
| B3 | JOURNAL n'est pas la Ğ1 (M07) | Brief §3.6 |
| B4 | On écrit VIVREENFORET, sans accent ; c'est l'indice en 12 dimensions (V01) | Brief §3.3, §9 |
| B5 | TAR désigne « Arbres & canopée », TSL « Sols & eau » (T01, T02) | Brief §3.5, §9 |
| B6 | GFG est le jeton de gouvernance (G02) | Brief §3.4, §9 |
| B7 | PPP signifie Produire, Protéger, Partager (E07) | Brief §3.7 |
| B8 | La blockchain ne stocke pas les données forestières (A07) | Brief §7 |
| B9 | Le livre blanc n'est réécrit qu'après validation des arbitrages | Brief §8, §10 |

### 1.3. Principes que le brief demande de vérifier

Aucune source ne les contredit, aucune ne les établit en dehors du brief et du livre blanc reconstruit. À confirmer par Pascal d'un mot : ne pas commencer par vendre un jeton (E03) ; financer des trajectoires plutôt que spéculer sur les surfaces (E04) ; distinguer valeur écologique, économique et monétaire (E05) ; ne pas confondre indicateur et performance (E06) ; ne pas substituer une DAO au propriétaire ni au droit (G06).

## 2. Décisions remplacées

| N° | Ancienne formulation | Nouvelle | Source | Reste incertain |
|---|---|---|---|---|
| R1 | Familles du référentiel v0.2.0 (05/01/2026) : T Trame, R Résilience, S Santé, P Patrimoine, E Éducation, N Nuit | T Dynamique temporelle, R Risques & Résilience, S Social & Usages, P Production & Économie, E Énergie & Climat, N Naturalité | `nemeton/specs/001-mvp-v0.2.0/referentiel-familles.md` puis `nemeton/CLAUDE.md` | La date et le motif du changement (historique non parcouru). Le livre garde l'ancienne liste (V03) |
| R2 | 31 indicateurs, puis 41 | 44 indicateurs (31 de base, 13 conditionnels) | `nemeton/CLAUDE.md` ; traces des anciens chiffres en N02 | — |
| R3 | Licence MIT pour les paquets R (ADR-006 d'origine) | GPL-3 | `nemeton/CLAUDE.md`, tableau des ADR ; ADR-015 | — |
| R4 | Hébergement OVHcloud (ADR-003) | VPS Hostinger | Projet Claude, `deploiement-vps-hostinger.md` ; conversation du 05/11/2026 | L'ADR de remplacement n'a pas été retrouvé dans `nemetonplateforme` |
| R5 | Application Shiny dans le paquet `nemeton` | Paquet séparé `nemetonshiny` (ADR-009) | `nemeton/CLAUDE.md` | — |

## 3. Propositions non validées

Elles figurent dans le livre blanc reconstruit ou dans une réponse de l'assistant. Aucune ne peut être attribuée à Pascal.

| N° | Proposition | Origine |
|---|---|---|
| P1 | TAR = « Tokenized Asset Registry », registre des actifs ; TSL = « Tokenized Stewardship Ledger », registre des engagements | Livre blanc §6. Contredit B5 |
| P2 | Signification F Forêt/structure, T Temps, R Ressources, S Sol, E Expérience | Livre blanc §4.1. Ne correspond ni au livre ni au code |
| P3 | Quatre usages de JOURNAL, dont la rémunération de contributions | Livre blanc §3.5 |
| P4 | Choix d'un collège « pour une période définie », neutralisation du poids, délégation | Livre blanc §7.3 |
| P5 | Garde-fous de décision : publication préalable, amendements, quorum par collège, délai de contestation | Livre blanc §7.4 |
| P6 | Règle 80/20 comme « règle de référence » ; réserve cantonnée, libérée par jalons, avec règle de restitution | Livre blanc §6.4, §8 |
| P7 | Quatre niveaux de preuve : déclaratif, documenté, contrôlé, audité | Livre blanc §5.1 |
| P8 | Feuille de route en quatre phases | Livre blanc §11 |
| P9 | Exemples : boisement, peuplement existant, sols et eau, allée de tilleuls | Livre blanc §8.3 |
| P10 | Adaptation de l'aval : scier l'hétérogène, absorber les crises, contrats indexés sur les profils 12D, scieurs dans les chambres | Conversation du 25/11/2026 : « mon prolongement », dit l'assistant |
| P11 | Journal à chaînage cryptographique plutôt que blockchain | Conversation du 04/09/2026. **Adoptée ensuite** dans `sommieR` (C5) pour le seul sommier |

## 4. Points à arbitrer

Par ordre d'effet sur le livre blanc.

| N° | Question pour Pascal | Pourquoi maintenant | Matrice |
|---|---|---|---|
| Q1 | Quelle nomenclature pour F, T, R, S, P, E, N : celle du livre, celle du code, ou une autre ? | Trois listes circulent : celle du livre, celle du code et celle du livre blanc | V03, D04 |
| Q2 | TAR et TSL sont-ils des catégories de jetons liées à des services (brief, livre) ou des registres (livre blanc) ? | Le §6 du livre blanc est à réécrire dans un cas, à garder dans l'autre | T01, T02, A08 |
| Q3 | GroundForest est-il le nom public de la plateforme Néméton ou un système distinct qu'elle alimente ? | Détermine tout le §9 et la feuille de route | A01 |
| Q4 | La répartition 80/20 est-elle retenue ? Sur quelle assiette, au profit de qui ? | Le brief la dit non adoptée, le livre blanc en fait un titre | E01 |
| Q5 | La réserve de garantie est-elle la part de 20 % ou un mécanisme distinct ? | Les deux lectures du brief sont possibles | E02 |
| Q6 | JOURNAL et la « monnaie du vivant » du livre sont-ils la même chose ? | Deux vocabulaires monétaires | M10 |
| Q7 | Le Dividende Universel est-il la seule création monétaire ? Coefficient c fixe ou gouverné ? Quelle valeur, quelle période ? | Conditionne la fidélité à la théorie | M03, M04, M09 |
| Q8 | Qui est « membre humain » : comment éviter les doublons, que se passe-t-il à l'entrée et à la sortie ? | Le document de référence ne traite pas ce point | M05 |
| Q9 | Quelle articulation avec la Ğ1 : aucune, change, double appartenance ? | Demandé par le brief, absent partout | M07 |
| Q10 | « Collèges » ou « chambres » ? Qui siège dans HUM, FOR, EXP ? Où va l'aval ? | Vocabulaire et composition divergent | G03 |
| Q11 | Comment GFG et le vote par collège se combinent-ils ? | Un jeton et un collège sont deux logiques de vote | G02 |
| Q12 | Règles de scrutin : admission, pondération, quorum, majorités, conflits d'intérêts, changement de collège | Rien n'existe | G04, G05 |
| Q13 | Que met-on sur une blockchain, et pourquoi là où le sommier s'en passe ? | Le seul choix documenté va dans l'autre sens | A06, A07 |
| Q14 | VIVREENFORET : indice, acrostiche, ou les deux ? | Le code en fait un acrostiche | V01, V04 |
| Q15 | Comment PPP se traduit-il dans les indicateurs, la gouvernance et l'économie ? | Demandé par le brief, sans réponse dans le corpus | E07 |
| Q16 | Les exemples du §8.3 et la feuille de route du §11 sont-ils les vôtres ? | Sans source | E09, D02 |
| Q17 | Qui finance la transition de l'outil industriel de l'aval ? | Laissé ouvert par le livre | E10 |

## 5. Questions techniques ouvertes

| N° | Question | État |
|---|---|---|
| X1 | Choix d'une chaîne (Cosmos SDK ou autre) | Piste citée, aucune étude (M08) |
| X2 | Export de nemeton vers GroundForest et table de correspondance familles → TAR/TSL | Nommé dans la documentation, absent du code ; un module aurait été écrit en février 2026 (T03) |
| X3 | Identité des membres de JOURNAL et lutte contre les doublons | Rien (M05) |
| X4 | Alimentation des niveaux NDP 1 à 4 dans l'application | Codés, non utilisés : l'application est en NDP 0 (N03) |
| X5 | Effet réel de la pondération de Fibonacci | Nul tant que le niveau est uniforme : l'indice est une moyenne simple (N04) |
| X6 | Alignement des documents internes : version et nombre d'indicateurs dans `CLAUDE.md`, fichier de l'ADR-011 | Écarts constatés (N02, livrable 1) |
| X7 | Validation de `nemetonsar` contre la carte publiée et du tarif contre les campagnes | En cours (N08, N09) |
| X8 | Qualification juridique de chaque jeton | Aucune analyse (T05) |
