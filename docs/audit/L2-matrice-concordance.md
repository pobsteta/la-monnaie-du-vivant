# Livrable 2 — Matrice de concordance

Audit GroundForest / ForestTokenDAO, 28 novembre 2026. Le même contenu est fourni en CSV (`L2-matrice-concordance.csv`, séparateur point-virgule) pour un tableur.

**60 éléments examinés.** Statut principal (premier statut de la ligne quand il y en a deux) :

| Statut | Nombre |
|---|---|
| Développé | 19 |
| Spécifié | 1 |
| Décidé conceptuellement | 19 |
| À arbitrer | 21 |

Aucun élément n'est classé **Abandonné** : aucune source ne montre qu'une proposition a été explicitement écartée.

## Conventions

- « Aucune occurrence dans les 34 dépôts clonés » : recherche par mots-clés, le 28/11/2026, dans les 34 dépôts lus (liste au livrable 1).
- « Décidé conceptuellement » s'appuie le plus souvent sur une affirmation du brief lui-même (« nom retenu », terminologie imposée). C'est une interprétation : le brief vaut déclaration du porteur, mais la décision d'origine n'a pas été retrouvée. La mention « à confirmer » signale les principes que le brief demande expressément de vérifier.
- Les numéros de ligne renvoient à l'état des dépôts au 28/11/2026 (identifiant de commit indiqué à la première citation).

## Monnaie

### M01 — La théorie relative de la monnaie de Stéphane Laborde est la référence théorique principale

| Champ | Contenu |
|---|---|
| Source documentaire | Brief v1.0 (nov. 2026) §2.1 ; Livre blanc v1.0 « reconstruction consolidée » (28/11/2026) §3.1 |
| Preuve conversationnelle | Aucune trouvée (conversations du projet Nemeton) |
| Preuve GitHub | Aucune occurrence dans les 34 dépôts clonés (termes : théorie relative de la monnaie, TRM, monnaie libre, Dividende Universel) |
| Statut | Décidé conceptuellement |
| Niveau de preuve | Moyen |
| Contradiction éventuelle | Aucune. Le document Bultot est un support pédagogique, pas le texte de Laborde, qui n'est pas dans le corpus. |
| Correction à apporter | Citer Laborde comme référence et Bultot comme ressource complémentaire. Ne pas écrire que la théorie « valide » le modèle GroundForest. |

### M02 — JOURNAL est le nom de la monnaie libre du projet

| Champ | Contenu |
|---|---|
| Source documentaire | Brief v1.0 (nov. 2026) §3.6 (« nom retenu ») ; Livre blanc v1.0 « reconstruction consolidée » (28/11/2026) §3.2 |
| Preuve conversationnelle | Aucune trouvée (conversations du projet Nemeton) |
| Preuve GitHub | Aucune occurrence dans les 34 dépôts clonés au sens monétaire |
| Statut | Décidé conceptuellement |
| Niveau de preuve | Moyen |
| Contradiction éventuelle | Homonymie : nemeton/specs/001-mvp-v0.2.0/referentiel-familles.md (l. 5 et 244) cite le « Journal Vivre en Forêt » comme source des 12 familles. Le lien entre ce journal et le nom de la monnaie n'est documenté nulle part. |
| Correction à apporter | Conserver le nom. Expliquer son origine si elle existe, ou lever l'homonymie. |

### M03 — Création monétaire par Dividende Universel versé aux membres humains

| Champ | Contenu |
|---|---|
| Source documentaire | Brief v1.0 (nov. 2026) §3.6 (« principe envisagé ») ; Livre blanc v1.0 « reconstruction consolidée » (28/11/2026) §3.3 ; Bultot, théorie relative de la monnaie en détail (28/08/2025) §3.3 : DU(t) = c × M(t−1) / N(t) |
| Preuve conversationnelle | Aucune trouvée (conversations du projet Nemeton) |
| Preuve GitHub | Aucune occurrence dans les 34 dépôts clonés |
| Statut | À arbitrer |
| Niveau de preuve | Faible |
| Contradiction éventuelle | Le brief parle de principe envisagé, le livre blanc de « mécanisme envisagé ». La formule de la théorie n'est pas reprise dans le livre blanc. |
| Correction à apporter | Présenter le Dividende Universel comme orientation. Donner la formule de la théorie en la distinguant des règles de JOURNAL, qui restent à écrire. |

### M04 — Coefficient c et périodicité de la création monétaire

| Champ | Contenu |
|---|---|
| Source documentaire | Bultot, théorie relative de la monnaie en détail (28/08/2025) §3.7 : c = (ev/2)^(2/ev) − 1, soit 9,7 % par an pour ev = 80 ans ; 5,6 % avec la première méthode ; raisonnement « heuristique » ; Livre blanc v1.0 « reconstruction consolidée » (28/11/2026) §12.4 (à spécifier) |
| Preuve conversationnelle | Aucune trouvée (conversations du projet Nemeton) |
| Preuve GitHub | Aucune occurrence dans les 34 dépôts clonés |
| Statut | À arbitrer |
| Niveau de preuve | Fort (théorie) / nul (JOURNAL) |
| Contradiction éventuelle | Aucune valeur n'est fixée pour JOURNAL. La théorie fixe c « une fois pour toutes » (§3.3) alors que le livre blanc §3.3 parle de « gouvernance des paramètres ». |
| Correction à apporter | Arbitrer : c fixe ou gouverné, valeur, unité de temps (l'année chez Laborde). Ne pas écrire de valeur avant. |

### M05 — Entrées et sorties de membres, population variable

| Champ | Contenu |
|---|---|
| Source documentaire | Bultot, théorie relative de la monnaie en détail (28/08/2025) §3.9 : section vide (« À compléter… ») ; §3.3 traite le nouvel entrant et le décès ; Livre blanc v1.0 « reconstruction consolidée » (28/11/2026) §3.3 renvoie au protocole |
| Preuve conversationnelle | Aucune trouvée (conversations du projet Nemeton) |
| Preuve GitHub | Aucune occurrence dans les 34 dépôts clonés |
| Statut | À arbitrer |
| Niveau de preuve | Faible |
| Contradiction éventuelle | Le brief demande d'étudier « l'évolution de la population » dans ce document : la section correspondante n'est pas rédigée. |
| Correction à apporter | Signaler la lacune. S'appuyer sur le texte de Laborde, à ajouter au corpus. |

### M06 — Points pratiques : prêts, taux de change, étalement du Dividende Universel

| Champ | Contenu |
|---|---|
| Source documentaire | Bultot, théorie relative de la monnaie en détail (28/08/2025) §3.10 : une ligne de titre, pas de contenu |
| Preuve conversationnelle | Aucune trouvée (conversations du projet Nemeton) |
| Preuve GitHub | Aucune occurrence dans les 34 dépôts clonés |
| Statut | À arbitrer |
| Niveau de preuve | Nul |
| Contradiction éventuelle | Le brief liste ces « questions pratiques » parmi les principes à tirer du document, qui ne les traite pas. |
| Correction à apporter | Ne rien en déduire pour JOURNAL. Section à ouvrir dans le livre blanc comme question ouverte. |

### M07 — JOURNAL n'est pas la Ğ1 (June) ; articulation entre les deux

| Champ | Contenu |
|---|---|
| Source documentaire | Brief v1.0 (nov. 2026) §3.6 ; Livre blanc v1.0 « reconstruction consolidée » (28/11/2026) §3.4 (écrit « June », pas « Ğ1 ») ; Bultot, théorie relative de la monnaie en détail (28/08/2025) : aucune mention de la Ğ1 |
| Preuve conversationnelle | Aucune trouvée (conversations du projet Nemeton) |
| Preuve GitHub | Aucune occurrence dans les 34 dépôts clonés |
| Statut | Décidé conceptuellement (distinction) ; à arbitrer (articulation) |
| Niveau de preuve | Moyen |
| Contradiction éventuelle | Le livre blanc affirme que JOURNAL a « sa gouvernance, ses choix techniques » : rien de tel n'existe. L'articulation demandée par le brief (change, double appartenance, toile de confiance) n'est traitée nulle part. |
| Correction à apporter | Garder la distinction. Écrire « Ğ1 (June) ». Remplacer les affirmations au présent par « devra avoir ». |

### M08 — Architecture technique de JOURNAL ; recours à Cosmos SDK

| Champ | Contenu |
|---|---|
| Source documentaire | Brief v1.0 (nov. 2026) §3.6 (« envisagée ») ; Livre blanc v1.0 « reconstruction consolidée » (28/11/2026) §9.2 (« piste ») |
| Preuve conversationnelle | Aucune trouvée (conversations du projet Nemeton) |
| Preuve GitHub | Aucune occurrence dans les 34 dépôts clonés (Cosmos SDK, cosmos-sdk, CosmWasm) |
| Statut | À arbitrer |
| Niveau de preuve | Faible |
| Contradiction éventuelle | Aucune. Ni spécification ni code. L'origine de la piste Cosmos n'a pas été retrouvée. |
| Correction à apporter | Classer parmi les technologies envisagées. Garder la phrase du livre blanc : « ne doit pas précéder la validation du modèle métier ». |

### M09 — Usages de JOURNAL (échanges, rémunération de contributions, circulation locale, comptabilité)

| Champ | Contenu |
|---|---|
| Source documentaire | Livre blanc v1.0 « reconstruction consolidée » (28/11/2026) §3.5 |
| Preuve conversationnelle | Aucune trouvée (conversations du projet Nemeton) |
| Preuve GitHub | Aucune occurrence dans les 34 dépôts clonés |
| Statut | À arbitrer |
| Niveau de preuve | Faible |
| Contradiction éventuelle | Liste apparue dans la reconstruction du 28/11/2026 sans décision retrouvée. « Rémunération de contributions selon des règles votées » est une seconde voie d'obtention de monnaie, à distinguer de la création par Dividende Universel. |
| Correction à apporter | Présenter comme usages possibles. Préciser que la seule création monétaire est le Dividende Universel, si c'est bien le choix. |

### M10 — « Monnaie du vivant » (livre Néméton, ch. 19-20) et son rapport à JOURNAL

| Champ | Contenu |
|---|---|
| Source documentaire | Livre de Pascal Obstétar (KDP_PRINT_NEMETON.pdf), non fourni pour cet audit |
| Preuve conversationnelle | « les 5 doigts de la main », 25/11/2026 : l'assistant résume les ch. 19-20 par « TAR, TSL, monnaie du vivant et gouvernance en chambres » |
| Preuve GitHub | Aucune occurrence dans les 34 dépôts clonés |
| Statut | À arbitrer |
| Niveau de preuve | Faible (source indirecte) |
| Contradiction éventuelle | Deux vocabulaires monétaires coexistent : « monnaie du vivant » (livre) et JOURNAL (brief). Rien ne dit s'ils désignent la même chose. |
| Correction à apporter | Relire les ch. 19-20 du livre et dire si JOURNAL remplace, précise ou complète la « monnaie du vivant ». |

## Gouvernance

### G01 — ForestTokenDAO : dispositif de gouvernance et de financement

| Champ | Contenu |
|---|---|
| Source documentaire | Brief v1.0 (nov. 2026) §3.4 ; Livre blanc v1.0 « reconstruction consolidée » (28/11/2026) §1, §2.2 |
| Preuve conversationnelle | Aucune trouvée (conversations du projet Nemeton) |
| Preuve GitHub | Aucune occurrence dans les 34 dépôts clonés. Les 15 fichiers contenant « DAO » (marculus, surculus, ramulus) désignent des objets d'accès aux données, sans rapport. |
| Statut | Décidé conceptuellement |
| Niveau de preuve | Moyen |
| Contradiction éventuelle | Aucune spécification : statuts, forme juridique, périmètre des décisions. |
| Correction à apporter | Présenter comme projet de dispositif. Ne décrire aucun mécanisme au présent. |

### G02 — GFG, jeton de gouvernance : rôle, droits, émission

| Champ | Contenu |
|---|---|
| Source documentaire | Brief v1.0 (nov. 2026) §3.4 (« identifié comme », droits et émission « à vérifier ») ; Livre blanc v1.0 « reconstruction consolidée » (28/11/2026) §7.1 |
| Preuve conversationnelle | Aucune trouvée (conversations du projet Nemeton) |
| Preuve GitHub | Aucune occurrence dans les 34 dépôts clonés |
| Statut | Décidé conceptuellement (nom et fonction) ; à arbitrer (droits, émission) |
| Niveau de preuve | Moyen / nul |
| Contradiction éventuelle | Le livre blanc dit que GFG « organise la participation aux décisions » sans dire comment il s'articule avec les collèges : un vote par jeton et un vote par collège sont deux logiques différentes. |
| Correction à apporter | Arbitrer le lien entre GFG et collèges, puis les modalités d'émission. D'ici là, une phrase suffit. |

### G03 — Trois collèges HUM, FOR, EXP

| Champ | Contenu |
|---|---|
| Source documentaire | Brief v1.0 (nov. 2026) §4.1 (« envisagés ») ; Livre blanc v1.0 « reconstruction consolidée » (28/11/2026) §7.2 |
| Preuve conversationnelle | « les 5 doigts de la main », 25/11/2026 : le livre (ch. 20) parle de « gouvernance en chambres » avec habitants, experts et filière ; Pascal y place la gouvernance « comme lieu d'écoute » |
| Preuve GitHub | Aucune occurrence dans les 34 dépôts clonés |
| Statut | À arbitrer |
| Niveau de preuve | Faible |
| Contradiction éventuelle | Vocabulaire : « chambres » dans le livre, « collèges » dans le brief. La place de l'aval (scieurs, industriels) dans FOR vient du livre blanc reconstruit et d'un prolongement de l'assistant, pas d'une décision retrouvée. |
| Correction à apporter | Choisir un seul terme. Faire valider la composition de chaque collège. |

### G04 — Un participant choisit un seul rôle par scrutin

| Champ | Contenu |
|---|---|
| Source documentaire | Brief v1.0 (nov. 2026) §4.1 (« principe évoqué ») ; Livre blanc v1.0 « reconstruction consolidée » (28/11/2026) §7.3 |
| Preuve conversationnelle | Aucune trouvée (conversations du projet Nemeton) |
| Preuve GitHub | Aucune occurrence dans les 34 dépôts clonés |
| Statut | À arbitrer |
| Niveau de preuve | Faible |
| Contradiction éventuelle | Le livre blanc ajoute « ou une période définie », la « neutralisation » du poids dans les autres collèges et la délégation : trois ajouts sans source. |
| Correction à apporter | Revenir à la formulation du brief. Lister les ajouts comme options à trancher. |

### G05 — Admission, pondération des votes, quorum, majorités, conflits d'intérêts, changement de collège

| Champ | Contenu |
|---|---|
| Source documentaire | Livre blanc v1.0 « reconstruction consolidée » (28/11/2026) §7.4 (garde-fous génériques), §12.4 (à spécifier) |
| Preuve conversationnelle | Aucune trouvée (conversations du projet Nemeton) |
| Preuve GitHub | Aucune occurrence dans les 34 dépôts clonés |
| Statut | À arbitrer |
| Niveau de preuve | Nul |
| Contradiction éventuelle | Aucune règle retrouvée. Les garde-fous du livre blanc sont une rédaction de principe, pas des décisions. |
| Correction à apporter | Déplacer en « questions ouvertes ». Ne chiffrer aucun seuil. |

### G06 — La DAO ne se substitue ni au propriétaire ni au droit

| Champ | Contenu |
|---|---|
| Source documentaire | Brief v1.0 (nov. 2026) §4.3 ; Livre blanc v1.0 « reconstruction consolidée » (28/11/2026) §2.4, §10.1 |
| Preuve conversationnelle | Aucune trouvée (conversations du projet Nemeton) |
| Preuve GitHub | Convergence indirecte : sommieR/README.md l. 58-60 (« l'autorité de validation est désignée par le droit ») |
| Statut | Décidé conceptuellement (à confirmer) |
| Niveau de preuve | Moyen |
| Contradiction éventuelle | Aucune. |
| Correction à apporter | Conserver. C'est l'un des passages les plus solides du livre blanc. |

## Économie

### E01 — Répartition 80/20 des flux d'une opération

| Champ | Contenu |
|---|---|
| Source documentaire | Brief v1.0 (nov. 2026) §4.2 (« évoquée », « pas définitivement adoptée ») ; Livre blanc v1.0 « reconstruction consolidée » (28/11/2026) §6.4, §8 (titre), §8.1, glossaire |
| Preuve conversationnelle | Aucune trouvée (conversations du projet Nemeton) |
| Preuve GitHub | Aucune occurrence dans les 34 dépôts clonés. Les « 80/20 » trouvés sont un partage apprentissage/test (nemeton, tutoriel 10) et un mix énergétique (spec 068). |
| Statut | À arbitrer |
| Niveau de preuve | Faible |
| Contradiction éventuelle | Le livre blanc en fait une « règle de référence », un titre de chapitre et une entrée de glossaire, alors que le brief interdit de la tenir pour adoptée. Origine, assiette et justification introuvables. |
| Correction à apporter | Retirer « règle 80/20 » du titre du §8 et du glossaire. Présenter comme hypothèse de travail, avec ses questions ouvertes. |

### E02 — Réserve de garantie « pouvant représenter 20 % »

| Champ | Contenu |
|---|---|
| Source documentaire | Brief v1.0 (nov. 2026) §4.2 ; Livre blanc v1.0 « reconstruction consolidée » (28/11/2026) §6.4, §8.2 |
| Preuve conversationnelle | Aucune trouvée (conversations du projet Nemeton) |
| Preuve GitHub | Aucune occurrence dans les 34 dépôts clonés |
| Statut | À arbitrer |
| Niveau de preuve | Faible |
| Contradiction éventuelle | Le brief cite la répartition 80/20 « ainsi qu'une » réserve de 20 % : il n'est pas dit que les 20 % de l'une sont la réserve de l'autre. Le livre blanc les confond. Cantonnement, jalons et restitution (§8.2) n'ont pas de source. |
| Correction à apporter | Demander à Pascal si la réserve est la part de 20 % ou un mécanisme distinct. Garder la mention « pas une garantie de rendement ». |

### E03 — Ne pas commencer par vendre un token

| Champ | Contenu |
|---|---|
| Source documentaire | Brief v1.0 (nov. 2026) §4.3 ; Livre blanc v1.0 « reconstruction consolidée » (28/11/2026) §11 phase 0 (« sans émission de jetons négociables ») |
| Preuve conversationnelle | Aucune trouvée (conversations du projet Nemeton) |
| Preuve GitHub | Cohérent avec l'existant : aucun jeton dans les dépôts |
| Statut | Décidé conceptuellement (à confirmer) |
| Niveau de preuve | Moyen |
| Contradiction éventuelle | Aucune. |
| Correction à apporter | Conserver et remonter dans les principes directeurs (§2.3). |

### E04 — Financer des trajectoires forestières plutôt que spéculer sur les surfaces

| Champ | Contenu |
|---|---|
| Source documentaire | Brief v1.0 (nov. 2026) §4.3 ; Livre blanc v1.0 « reconstruction consolidée » (28/11/2026) §4.4 |
| Preuve conversationnelle | « les 5 doigts de la main », 25/11/2026 : « contractualiser sur la trajectoire » est un prolongement de l'assistant, signalé comme tel, pas une décision de Pascal |
| Preuve GitHub | nemeton : spec 068-trajectoires-finn et indicateur T4 (vitalité dynamique) |
| Statut | Décidé conceptuellement (à confirmer) |
| Niveau de preuve | Moyen |
| Contradiction éventuelle | Le livre blanc traite la trajectoire comme propriété de l'indice (§4.4), pas comme objet du financement. |
| Correction à apporter | Ajouter au §8 que l'objet financé est une trajectoire mesurée, et dire par quels indicateurs. |

### E05 — Distinguer valeur écologique, valeur économique et valeur monétaire

| Champ | Contenu |
|---|---|
| Source documentaire | Brief v1.0 (nov. 2026) §4.3 ; Livre blanc v1.0 « reconstruction consolidée » (28/11/2026) §2.3 (« valeur patrimoniale, valeur productive, services écosystémiques et valeur d'usage ») |
| Preuve conversationnelle | Aucune trouvée (conversations du projet Nemeton) |
| Preuve GitHub | Aucune occurrence dans les 34 dépôts clonés |
| Statut | Décidé conceptuellement (à confirmer) |
| Niveau de preuve | Moyen |
| Contradiction éventuelle | Le livre blanc utilise une autre partition, en quatre valeurs. |
| Correction à apporter | Reprendre la triade du brief, ou faire valider la partition en quatre. |

### E06 — Ne pas confondre indicateur et performance

| Champ | Contenu |
|---|---|
| Source documentaire | Brief v1.0 (nov. 2026) §3.3, §4.3 ; Livre blanc v1.0 « reconstruction consolidée » (28/11/2026) §4 (intro), §4.3 |
| Preuve conversationnelle | Aucune trouvée (conversations du projet Nemeton) |
| Preuve GitHub | nemetonshiny/R/app_ui.R l. 581-584 : note sur le sens de lecture du score « Risques & Résilience » (spec 048) |
| Statut | Décidé conceptuellement (à confirmer) |
| Niveau de preuve | Moyen |
| Contradiction éventuelle | Le livre blanc §4.3 écrit « une bonne performance sur un critère », ce qui contredit le principe. |
| Correction à apporter | Remplacer « performance » par « score » ou « niveau » dans tout le §4. |

### E07 — PPP : Produire, Protéger, Partager

| Champ | Contenu |
|---|---|
| Source documentaire | Brief v1.0 (nov. 2026) §3.7 ; Livre blanc v1.0 « reconstruction consolidée » (28/11/2026) §12.1 (manifeste), glossaire |
| Preuve conversationnelle | Aucune trouvée (conversations du projet Nemeton) |
| Preuve GitHub | Aucune occurrence dans les 34 dépôts clonés |
| Statut | Décidé conceptuellement (formule) ; à arbitrer (traduction) |
| Niveau de preuve | Moyen / nul |
| Contradiction éventuelle | Le brief demande comment le principe se traduit dans les indicateurs, la gouvernance et l'économie : aucune source ne le dit. Dans le livre blanc, il n'apparaît qu'en conclusion. |
| Correction à apporter | Remonter au §2. Proposer une correspondance entre les trois verbes et les familles, à valider. |

### E08 — La rémunération des services (TAR, TSL) compense une récolte moindre

| Champ | Contenu |
|---|---|
| Source documentaire | Livre de Pascal Obstétar (ch. 19), non fourni |
| Preuve conversationnelle | « les 5 doigts de la main », 25/11/2026 : synthèse de l'assistant d'après le livre ; Pascal précise ensuite « le majeur c'est temps long et service » |
| Preuve GitHub | Aucune occurrence dans les 34 dépôts clonés |
| Statut | Décidé conceptuellement |
| Niveau de preuve | Moyen (source indirecte) |
| Contradiction éventuelle | Absent du livre blanc, qui ne dit jamais à quoi servent économiquement TAR et TSL. |
| Correction à apporter | Intégrer cette fonction économique au §6, après relecture du ch. 19. |

### E09 — Exemples d'opérations : boisement sur terrain nu, peuplement existant, sols et eau, allée de tilleuls

| Champ | Contenu |
|---|---|
| Source documentaire | Livre blanc v1.0 « reconstruction consolidée » (28/11/2026) §8.3 |
| Preuve conversationnelle | Aucune trouvée (conversations du projet Nemeton) |
| Preuve GitHub | Aucune occurrence dans les 34 dépôts clonés |
| Statut | À arbitrer |
| Niveau de preuve | Faible |
| Contradiction éventuelle | Aucune trace de ces exemples ailleurs. L'allée de tilleuls en ville sort du périmètre forestier du reste du document. |
| Correction à apporter | Faire confirmer chaque exemple par Pascal ou les déplacer en annexe. |

### E10 — Qui finance la transition de l'outil industriel de l'aval

| Champ | Contenu |
|---|---|
| Source documentaire | Livre (non fourni) |
| Preuve conversationnelle | « les 5 doigts de la main », 25/11/2026 : « Le livre ne tranche pas » |
| Preuve GitHub | Aucune occurrence dans les 34 dépôts clonés |
| Statut | À arbitrer |
| Niveau de preuve | Moyen |
| Contradiction éventuelle | Question laissée ouverte par le livre, absente du livre blanc. |
| Correction à apporter | L'inscrire dans les questions ouvertes du §8. |

## Tokens

### T01 — TAR : Arbres & canopée (paysage, expérience forestière, carbone aérien)

| Champ | Contenu |
|---|---|
| Source documentaire | Brief v1.0 (nov. 2026) §3.5 et terminologie ; Livre blanc v1.0 « reconstruction consolidée » (28/11/2026) §6.1 : « Tokenized Asset Registry », registre des actifs |
| Preuve conversationnelle | « les 5 doigts de la main », 25/11/2026 : « vos jetons TAR et TSL » rémunèrent des services |
| Preuve GitHub | Aucune occurrence dans les 34 dépôts clonés pour « TAR » en majuscules |
| Statut | Décidé conceptuellement (définition du brief) |
| Niveau de preuve | Moyen |
| Contradiction éventuelle | Contradiction majeure. Le livre blanc fait de TAR un registre d'actifs (parcelle, lot de bois, droit d'usage) ; le brief et le livre en font une catégorie de jetons liée à des services. L'expansion anglaise n'apparaît dans aucune autre source. |
| Correction à apporter | Supprimer « Tokenized Asset Registry » sauf décision contraire. Réécrire le §6.1 à partir de la définition du brief. |

### T02 — TSL : Sols & eau (sols, hydrologie, nuit, fonctions écologiques associées)

| Champ | Contenu |
|---|---|
| Source documentaire | Brief v1.0 (nov. 2026) §3.5 ; Livre blanc v1.0 « reconstruction consolidée » (28/11/2026) §6.2 : « Tokenized Stewardship Ledger », registre des engagements |
| Preuve conversationnelle | « les 5 doigts de la main », 25/11/2026 (idem T01) |
| Preuve GitHub | Aucune occurrence dans les 34 dépôts clonés pour « TSL » |
| Statut | Décidé conceptuellement (définition du brief) |
| Niveau de preuve | Moyen |
| Contradiction éventuelle | Même contradiction que T01. Le livre blanc ne rattache pas la nuit à TSL. |
| Correction à apporter | Supprimer « Tokenized Stewardship Ledger » sauf décision contraire. Rétablir la nuit dans TSL. |

### T03 — Correspondance entre les 12 familles et les métriques TAR et TSL ; export depuis nemeton

| Champ | Contenu |
|---|---|
| Source documentaire | Conversations de février 2026 hors du projet, inaccessibles : « Intégration du package nemeton avec groundforest.io » et « Architecture logicielle… Nemeton Platform v1.1 » (§9 tokenisation) |
| Preuve conversationnelle | « les 5 doigts de la main », 25/11/2026 cite ces deux conversations et décrit « le module R d'export vers les jetons TAR et TSL » |
| Preuve GitHub | nemeton/CLAUDE.md l. 113 et nemetonshiny/CLAUDE.md l. 96 et 304 nomment un export « GroundForest ». Aucune fonction correspondante : nemetonshiny/R/service_export.R ne contient ni « GroundForest » ni « IFN ». |
| Statut | Spécifié |
| Niveau de preuve | Faible |
| Contradiction éventuelle | Un module d'export a été écrit en conversation en février 2026 ; il n'est pas dans le dépôt. Rien ne permet de dire s'il a été abandonné. |
| Correction à apporter | Ne pas présenter l'export comme existant. Rouvrir les deux conversations de février 2026 pour récupérer la table de correspondance. |

### T04 — Jetons techniquement opérationnels (TAR, TSL, GFG, JOURNAL)

| Champ | Contenu |
|---|---|
| Source documentaire | Livre blanc v1.0 « reconstruction consolidée » (28/11/2026) §11 les place en phases 0 et 1 |
| Preuve conversationnelle | Aucune trouvée (conversations du projet Nemeton) |
| Preuve GitHub | Aucune occurrence dans les 34 dépôts clonés : ni contrat, ni chaîne, ni module de jeton |
| Statut | À arbitrer (non développé, non spécifié) |
| Niveau de preuve | Fort (absence vérifiée) |
| Contradiction éventuelle | Aucune : le livre blanc ne prétend pas qu'ils existent. Les verbes au présent (« GFG porte la gouvernance ») peuvent le laisser croire. |
| Correction à apporter | Passer au futur ou au conditionnel toutes les phrases décrivant les jetons. |

### T05 — Qualification juridique des jetons

| Champ | Contenu |
|---|---|
| Source documentaire | Livre blanc v1.0 « reconstruction consolidée » (28/11/2026) préambule, §10 |
| Preuve conversationnelle | Aucune trouvée (conversations du projet Nemeton) |
| Preuve GitHub | Aucune occurrence dans les 34 dépôts clonés |
| Statut | À arbitrer |
| Niveau de preuve | Nul |
| Contradiction éventuelle | Aucune analyse juridique dans le corpus. |
| Correction à apporter | Conserver les réserves du préambule et du §10. |

## VIVREENFORET

### V01 — VIVREENFORET est le nom de l'indice synthétique en 12 dimensions

| Champ | Contenu |
|---|---|
| Source documentaire | Brief v1.0 (nov. 2026) §3.3 ; Livre blanc v1.0 « reconstruction consolidée » (28/11/2026) §4 |
| Preuve conversationnelle | Aucune trouvée (conversations du projet Nemeton) |
| Preuve GitHub | nemetonshiny/R/app_ui.R l. 560 et R/utils_i18n.R l. 2940-2942 : « L'acrostiche VIVREENFORET ». nemeton/R/nemeton-package.R l. 193-195 : méthode « developed by Vivre en Forêt ». L'indice calculé s'appelle « indice général » (nemeton/R/ndp.R l. 675). |
| Statut | Décidé conceptuellement (nom de l'indice) ; développé (acrostiche) |
| Niveau de preuve | Moyen / fort |
| Contradiction éventuelle | Dans le code, VIVREENFORET est un acrostiche de douze adjectifs et « Vivre en Forêt » l'auteur de la méthode ; ce n'est pas le nom de l'indice. |
| Correction à apporter | Dire explicitement que VIVREENFORET désigne à la fois l'acrostiche et l'indice, ou choisir. Aligner le code si le nom est confirmé. |

### V02 — Douze codes C, B, W, A, F, L, T, R, S, P, E, N

| Champ | Contenu |
|---|---|
| Source documentaire | Brief v1.0 (nov. 2026) §3.3 ; Livre blanc v1.0 « reconstruction consolidée » (28/11/2026) §4.1 |
| Preuve conversationnelle | « les 5 doigts de la main », 25/11/2026 (ch. 17 du livre) |
| Preuve GitHub | nemeton/CLAUDE.md l. 14 (codes courts) et tableau des 12 familles ; nemeton/R/family-system.R |
| Statut | Développé |
| Niveau de preuve | Fort |
| Contradiction éventuelle | Aucune sur les lettres. |
| Correction à apporter | Conserver. |

### V03 — Signification de F, T, R, S, P, E, N

| Champ | Contenu |
|---|---|
| Source documentaire | Trois nomenclatures : (a) livre ch. 17 et nemeton/specs/001-mvp-v0.2.0/referentiel-familles.md (05/01/2026) ; (b) code actuel, nemeton/CLAUDE.md ; (c) livre blanc §4.1 |
| Preuve conversationnelle | « les 5 doigts de la main », 25/11/2026 : l'assistant signale que P vaut Patrimoine dans le livre et Production dans le paquet, et qu'« il faudra choisir une seule nomenclature ». Pas de réponse de Pascal. |
| Preuve GitHub | (a) F Fertilité, T Trame, R Résilience, S Santé, P Patrimoine, E Éducation, N Nuit. (b) F Fertilité des sols, T Dynamique temporelle, R Risques & Résilience, S Social & Usages, P Production & Économie, E Énergie & Climat, N Naturalité. |
| Statut | À arbitrer |
| Niveau de preuve | Fort (divergence vérifiée) |
| Contradiction éventuelle | Contradiction majeure. (c) Le livre blanc donne F Forêt/structure, T Temps, R Ressources/résilience, S Sol, P Production, E Expérience, N Nuit : une troisième liste, qui ne correspond ni au livre ni au code. |
| Correction à apporter | Arbitrer une nomenclature unique. À défaut, publier celle du code, seule calculée, et renvoyer celle du livre en annexe historique. |

### V04 — Mots de l'acrostiche

| Champ | Contenu |
|---|---|
| Source documentaire | nemeton/specs/001-mvp-v0.2.0/referentiel-familles.md : Vivant, Infiltrée, Vaporeuse, Riche, Énergétique, Esthétique, Nervurée, Flexible, Ouverte, Radicale, Éducative, Ténébreuse |
| Preuve conversationnelle | Aucune trouvée (conversations du projet Nemeton) |
| Preuve GitHub | nemetonshiny/R/utils_i18n.R l. 2944 et suivantes : Vaporeuse, Infiltrante, Vivante, Racinaire, Éponge, Émissive, Nocturne, Forestière, Oscillante, Résonnante, Étoilée, Tellurique |
| Statut | Développé (version de l'application) |
| Niveau de preuve | Fort |
| Contradiction éventuelle | Deux versions de l'acrostiche. Dans la spécification, chaque mot est lié à une famille ; dans l'application, ce lien n'est plus explicite. |
| Correction à apporter | Si l'acrostiche entre au livre blanc, prendre la version de l'application et dire si chaque lettre renvoie à une dimension. |

### V05 — « Tout rendre visible, sans croire que tout se chiffre »

| Champ | Contenu |
|---|---|
| Source documentaire | Livre ch. 16 (cité en conversation) |
| Preuve conversationnelle | « les 5 doigts de la main », 25/11/2026 : formulation proposée par l'assistant, validée par Pascal (« La formule me va ») |
| Preuve GitHub | — |
| Statut | Décidé conceptuellement |
| Niveau de preuve | Fort |
| Contradiction éventuelle | Le livre blanc §4 dit la même chose en moins net. |
| Correction à apporter | Reprendre la formule validée en tête du §4. |

### V06 — Pondérations entre dimensions, conditions de comparaison entre forêts, limites de précision

| Champ | Contenu |
|---|---|
| Source documentaire | Brief v1.0 (nov. 2026) §3.3 ; Livre blanc v1.0 « reconstruction consolidée » (28/11/2026) §4.3, §12.4 |
| Preuve conversationnelle | Aucune trouvée (conversations du projet Nemeton) |
| Preuve GitHub | nemeton/R/ndp.R : la précision est portée par le NDP et la « confiance φ » (voir N03 à N05). Pas de pondération propre à chaque famille : compute_general_index() fait une moyenne simple des familles (l. 703-706). |
| Statut | Développé (précision) ; à arbitrer (comparaison entre forêts) |
| Niveau de preuve | Moyen |
| Contradiction éventuelle | Le livre blanc annonce des pondérations « publiées, justifiées et testées » sans dire qu'un mécanisme existe déjà dans le code. |
| Correction à apporter | Décrire le mécanisme existant (N03 à N05) avant d'en promettre un autre. |

## Néméton

### N01 — Douze familles d'indicateurs calculées

| Champ | Contenu |
|---|---|
| Source documentaire | nemeton/CLAUDE.md (tableau des familles) ; vignette indicator-families_fr |
| Preuve conversationnelle | — |
| Preuve GitHub | pobsteta/nemeton @ e7eea90, v2026.11.47.9000 : R/family-system.R, R/indicators-*.R (13 fichiers), 266 fichiers dans tests/testthat |
| Statut | Développé |
| Niveau de preuve | Fort |
| Contradiction éventuelle | Le livre blanc ne mentionne pas le paquet nemeton. |
| Correction à apporter | Citer le paquet et sa version dans le §4. |

### N02 — Nombre d'indicateurs

| Champ | Contenu |
|---|---|
| Source documentaire | Brief v1.0 (nov. 2026) §3.2 : 41 « annoncés » ; projet Claude, nemeton-comparatif-v2.docx (avril 2026) : 31 |
| Preuve conversationnelle | — |
| Preuve GitHub | nemeton/CLAUDE.md : 44 (31 de base + 13 conditionnels) ; nemetonplateforme/docs/ARCHITECTURE-nemeton-llm.md l. 63 : 41 ; nemeton/vignettes/indicator-families_fr.Rmd l. 122 : 31 + 10 ; nemetonshiny/CLAUDE.md l. 302 : 31 |
| Statut | Développé |
| Niveau de preuve | Fort |
| Contradiction éventuelle | Trois chiffres coexistent (31, 41, 44). C'est une évolution : 31 de base, puis 10 puis 13 conditionnels. Le 41 du brief est périmé. |
| Correction à apporter | Écrire « 44 indicateurs, dont 31 de base et 13 conditionnels », avec la version et la date. Mettre à jour les documents internes. |

### N03 — Système NDP (niveau de précision), 5 niveaux de Découverte à Jumeau

| Champ | Contenu |
|---|---|
| Source documentaire | nemeton/CLAUDE.md, section NDP ; ADR-011 (fichier non retrouvé dans les dépôts) |
| Preuve conversationnelle | — |
| Preuve GitHub | nemeton/R/ndp.R : NDP_LEVELS (l. 27), detect_ndp() (l. 261) |
| Statut | Développé |
| Niveau de preuve | Fort |
| Contradiction éventuelle | nemeton/CLAUDE.md précise que « l'app actuelle est toujours en NDP 0 » : les niveaux 1 à 4 sont codés mais pas alimentés en pratique. Le livre blanc ignore le NDP et parle de « classe de confiance ». |
| Correction à apporter | Introduire le NDP au §4.2. Dire que seul le niveau 0 (données publiques) est utilisé aujourd'hui. |

### N04 — Pondérations de Fibonacci (1, 1, 2, 3, 5)

| Champ | Contenu |
|---|---|
| Source documentaire | Brief v1.0 (nov. 2026) §3.2 ; nemeton/CLAUDE.md |
| Preuve conversationnelle | — |
| Preuve GitHub | nemeton/R/ndp.R : champ fibonacci de NDP_LEVELS ; compute_general_index() (l. 675) ; compute_general_index_mixed() (l. 749) |
| Statut | Développé |
| Niveau de preuve | Fort |
| Contradiction éventuelle | Le poids de Fibonacci est attaché au niveau de précision des données, pas aux familles. Quand toutes les familles ont le même niveau, compute_general_index() se réduit à une moyenne simple (commentaire l. 703-705) ; la pondération n'agit que dans compute_general_index_mixed(). L'application étant en NDP 0, l'indice affiché aujourd'hui est une moyenne simple des familles. |
| Correction à apporter | Écrire : « le poids dépend de la qualité des données d'entrée, pas de la dimension », et préciser qu'il n'a d'effet que lorsque les niveaux de précision diffèrent. |

### N05 — Coefficient φ

| Champ | Contenu |
|---|---|
| Source documentaire | Brief v1.0 (nov. 2026) §3.2 ; nemeton/CLAUDE.md (« Confiance φ ») |
| Preuve conversationnelle | — |
| Preuve GitHub | nemeton/R/ndp.R : confidence = 1/12, 2/12, 4/12, 7/12 puis 100 % ; get_ndp_confidence() (l. 155) |
| Statut | Développé |
| Niveau de preuve | Fort |
| Contradiction éventuelle | Ce que le code nomme φ est le cumul des poids de Fibonacci divisé par 12 (8,3 % à 100 %), pas le nombre d'or 1,618. |
| Correction à apporter | Parler de « confiance φ » et donner sa définition. Éviter « coefficient φ ». |

### N06 — Méthodes de normalisation

| Champ | Contenu |
|---|---|
| Source documentaire | nemeton, documentation de normalize_indicators() |
| Preuve conversationnelle | — |
| Preuve GitHub | nemeton/R/normalization.R : normalize_indicators() (l. 74), méthodes minmax, zscore, quantile ; normalize_indicator() (l. 641), règles par indicateur |
| Statut | Développé |
| Niveau de preuve | Fort |
| Contradiction éventuelle | Le livre blanc §4.3 reste général. |
| Correction à apporter | Nommer les trois méthodes et renvoyer à la documentation. |

### N07 — Traitements Sentinel-2

| Champ | Contenu |
|---|---|
| Source documentaire | nemeton/NEWS.md |
| Preuve conversationnelle | — |
| Preuve GitHub | nemeton/R/sentinel2.R (29 fonctions, dont stac_search_s2() l. 115, accès CDSE et Planetary Computer), R/source_s2.R, R/sentinel2_cache.R ; pobsteta/treesatnemeton (essences par séries Sentinel-2) |
| Statut | Développé |
| Niveau de preuve | Fort |
| Contradiction éventuelle | Aucune. |
| Correction à apporter | Citer comme existant au §9.3. |

### N08 — Estimation de la biomasse et du carbone

| Champ | Contenu |
|---|---|
| Source documentaire | Projet Claude : protocoles de campagne, tarif v0 (sept. 2026) |
| Preuve conversationnelle | — |
| Preuve GitHub | nemeton/R/indicators-families.R : indicateur_c1_biomasse() (l. 522), indicateur_c2_ndvi() (l. 738). pobsteta/nemetoncanopee @ 460a05a (cartes hauteur, volume, biomasse). pobsteta/tarif-nemeton @ 826d98b (tarif volume, biomasse, carbone). |
| Statut | Développé (indicateurs C1, C2) ; en cours (nemetoncanopee, tarif-nemeton) |
| Niveau de preuve | Fort |
| Contradiction éventuelle | Le tarif dépend de campagnes de terrain décrites comme à mener dans les documents du projet. |
| Correction à apporter | Distinguer l'indicateur disponible du tarif en construction. Garder la mention d'incertitude du §5.3. |

### N09 — Sentinel-1 (coupes rases, méthode SUFOSAT)

| Champ | Contenu |
|---|---|
| Source documentaire | pobsteta/nemetonsar, README |
| Preuve conversationnelle | — |
| Preuve GitHub | pobsteta/nemetonsar @ 8bdece2, v2026.11.3 : nemetonsar_run() ; README : réglages « provisoires jusqu'à la comparaison à la carte publiée v3.0.1 » |
| Statut | Développé (validation en cours) |
| Niveau de preuve | Fort |
| Contradiction éventuelle | Le livre blanc ne cite pas Sentinel-1. |
| Correction à apporter | Ajouter au §9.3 avec la réserve de validation. |

### N10 — LiDAR HD, BD Forêt, données IGN

| Champ | Contenu |
|---|---|
| Source documentaire | Livre blanc v1.0 « reconstruction consolidée » (28/11/2026) §4.2, §9.3 (« sources envisagées ») |
| Preuve conversationnelle | — |
| Preuve GitHub | nemeton/R : 17 fichiers citent le LiDAR HD, 31 la BD Forêt ; resolve_project_chm() (R/project_layers.R l. 350) ; aussi typopeuplement et foretaccess |
| Statut | Développé |
| Niveau de preuve | Fort |
| Contradiction éventuelle | Le livre blanc dit « envisagées » pour des sources déjà exploitées. |
| Correction à apporter | Remplacer « envisagées » par « exploitées » pour ces sources. |

### N11 — Traçabilité des sources de données

| Champ | Contenu |
|---|---|
| Source documentaire | Brief v1.0 (nov. 2026) §3.2 ; Livre blanc v1.0 « reconstruction consolidée » (28/11/2026) §5 |
| Preuve conversationnelle | — |
| Preuve GitHub | nemeton/R/ndp.R : sources déclarées par niveau ; sommieR : journal à chaîne de hachages (voir A06) |
| Statut | Développé (partiel) |
| Niveau de preuve | Moyen |
| Contradiction éventuelle | Les quatre niveaux de preuve du livre blanc §5.1 (déclaratif, documenté, contrôlé, audité) n'existent pas dans le code, qui utilise le NDP. |
| Correction à apporter | Présenter le §5.1 comme proposition, ou le relier au NDP. |

## Architecture

### A01 — GroundForest : environnement de données, de mesure et de pilotage

| Champ | Contenu |
|---|---|
| Source documentaire | Brief v1.0 (nov. 2026) §3.1 ; Livre blanc v1.0 « reconstruction consolidée » (28/11/2026) §1, §5, §9 |
| Preuve conversationnelle | « les 5 doigts de la main », 25/11/2026 : Pascal parle du « livre blanc qu'on a écrit pour groundforest.io » |
| Preuve GitHub | Quatre mentions, toutes comme cible d'export ou passerelle : nemeton/CLAUDE.md l. 113, nemetonshiny/CLAUDE.md l. 96 et 304, nemetonshiny/design/prd-foretaccess.md l. 172. Aucun dépôt ne porte ce nom. |
| Statut | Décidé conceptuellement (rôle) ; à arbitrer (rapport à la plateforme Néméton) |
| Niveau de preuve | Moyen |
| Contradiction éventuelle | Dans les dépôts, l'environnement de données et de pilotage s'appelle « plateforme Néméton » et GroundForest est un système extérieur vers lequel on exporte. Le livre blanc décrit GroundForest comme si rien n'existait. |
| Correction à apporter | Dire si GroundForest est le nom public de la plateforme Néméton ou un système distinct qu'elle alimente. |

### A02 — Application Shiny et interfaces cartographiques

| Champ | Contenu |
|---|---|
| Source documentaire | nemetonshiny/README.md |
| Preuve conversationnelle | — |
| Preuve GitHub | pobsteta/nemetonshiny @ ac4cfc0, v2026.11.6.9029 : 33 modules mod_*.R, 211 fichiers dans tests/testthat, 21 fichiers de profils d'acteurs (inst/experts/*.yml) |
| Statut | Développé |
| Niveau de preuve | Fort |
| Contradiction éventuelle | Le livre blanc §11 place en phase 1 le déploiement de « premières interfaces cartographiques », qui existent. |
| Correction à apporter | Réécrire la feuille de route à partir de l'existant. |

### A03 — Bases de données et identité (PostGIS, Keycloak)

| Champ | Contenu |
|---|---|
| Source documentaire | nemeton/CLAUDE.md : ADR-002, ADR-005 ; projet Claude : deploiement-vps-hostinger.md |
| Preuve conversationnelle | — |
| Preuve GitHub | nemetonshiny/R : 12 fichiers PostGIS, 3 fichiers Keycloak ; nemetonplateforme/docs (ADR-001 à 010, 012 à 016) |
| Statut | Développé |
| Niveau de preuve | Fort |
| Contradiction éventuelle | L'ADR-003 (OVHcloud) est annoncé comme remplacé par un VPS Hostinger dans les documents du projet. |
| Correction à apporter | Citer la pile technique réelle au §9.1. |

### A04 — Outils de terrain

| Champ | Contenu |
|---|---|
| Source documentaire | README des dépôts |
| Preuve conversationnelle | — |
| Preuve GitHub | pobsteta/marculus (martelage, Android), groma (placette par vidéo), surculus (plantations), ramulus (houppiers, protocole DEPERIS), terrain (bibliothèques communes), vision (projet QField) |
| Statut | Développé |
| Niveau de preuve | Fort |
| Contradiction éventuelle | Le livre blanc §11 prévoit des « fiches de terrain » en phase 0. |
| Correction à apporter | Remplacer par la liste des applications existantes. |

### A05 — Briques d'analyse autour de nemeton

| Champ | Contenu |
|---|---|
| Source documentaire | README des dépôts |
| Preuve conversationnelle | — |
| Preuve GitHub | foretaccess (accessibilité), typopeuplement, sylvostation, sylvigenese (simulation), firexpovulnR (incendie), dessertR (desserte), maestronemeton et treesatnemeton (essences), alphaearthnemeton, forptnemeton, opencanopy, flairhubnemeton, nemetonmcp (serveur MCP) |
| Statut | Développé (maturité variable) |
| Niveau de preuve | Moyen (README lus, code non audité en détail) |
| Contradiction éventuelle | Le brief listait 10 dépôts ; 47 existent sur le compte, dont une vingtaine liés à la plateforme. |
| Correction à apporter | Annexer la carte des dépôts (livrable 4). |

### A06 — Registre opposable sans blockchain (sommier forestier)

| Champ | Contenu |
|---|---|
| Source documentaire | sommieR/README.md ; sommieR/specs/brief_sommier-unifie-synthese.md l. 143 et 235 |
| Preuve conversationnelle | « Package sommier par UGF », 04/09/2026 : l'assistant recommande un journal à chaînage cryptographique plutôt qu'une blockchain |
| Preuve GitHub | pobsteta/sommieR @ dfac77e, README l. 50-60 : « Aucune blockchain », chaîne de hachages, sommier_verifier_manifeste() ; CLAUDE.md l. 64 |
| Statut | Développé |
| Niveau de preuve | Fort |
| Contradiction éventuelle | Seul choix sur la blockchain documenté dans un dépôt, et il l'écarte pour un registre partagé et opposable, au profit du cadre eIDAS. Le livre blanc §9 prévoit une couche blockchain pour l'horodatage et les preuves d'intégrité, sans citer ce précédent. |
| Correction à apporter | Confronter les deux : dire pourquoi une chaîne serait nécessaire là où le sommier s'en passe, ou réduire le périmètre de la blockchain. |

### A07 — Blockchain limitée aux identifiants, empreintes, preuves et opérations à tracer

| Champ | Contenu |
|---|---|
| Source documentaire | Brief v1.0 (nov. 2026) §7 (« principe envisagé ») ; Livre blanc v1.0 « reconstruction consolidée » (28/11/2026) §5.2, §9.3 |
| Preuve conversationnelle | « Package sommier par UGF », 04/09/2026 (arguments RGPD et valeur probante) |
| Preuve GitHub | Aucune occurrence dans les 34 dépôts clonés pour une implémentation |
| Statut | Décidé conceptuellement (principe, à confirmer) ; à arbitrer (périmètre) |
| Niveau de preuve | Moyen |
| Contradiction éventuelle | Voir A06. |
| Correction à apporter | Garder le principe. Lister précisément ce qui irait sur chaîne. |

### A08 — Registres TAR et TSL comme composants d'architecture

| Champ | Contenu |
|---|---|
| Source documentaire | Livre blanc v1.0 « reconstruction consolidée » (28/11/2026) §9.1 |
| Preuve conversationnelle | Aucune trouvée (conversations du projet Nemeton) |
| Preuve GitHub | Aucune occurrence dans les 34 dépôts clonés |
| Statut | À arbitrer |
| Niveau de preuve | Faible |
| Contradiction éventuelle | Découle de la définition contestée en T01 et T02. |
| Correction à apporter | Suspendre jusqu'à l'arbitrage T01/T02. |

## Document

### D01 — Versions 0.9 et 1.0 historiques du livre blanc

| Champ | Contenu |
|---|---|
| Source documentaire | Brief v1.0 (nov. 2026) §1, §2.2 ; Livre blanc v1.0 « reconstruction consolidée » (28/11/2026) préambule : « un fichier antérieur qui n'a pas été retrouvé » |
| Preuve conversationnelle | « les 5 doigts de la main », 25/11/2026 : recherche infructueuse dans les conversations, Google Drive et Notion |
| Preuve GitHub | Aucun livre blanc dans les dépôts. Recherche refaite le 28/11/2026 : Drive et Notion, rien. |
| Statut | À arbitrer (documents manquants) |
| Niveau de preuve | Fort (absence vérifiée) |
| Contradiction éventuelle | Le PDF fourni porte « v1.0 » mais est une reconstruction du jour même. Il ne peut pas servir de preuve d'une décision antérieure. |
| Correction à apporter | Le renommer « reconstruction de travail » sans numéro de version. Retrouver les fichiers d'origine. |

### D02 — Feuille de route en quatre phases

| Champ | Contenu |
|---|---|
| Source documentaire | Livre blanc v1.0 « reconstruction consolidée » (28/11/2026) §11 |
| Preuve conversationnelle | Aucune trouvée (conversations du projet Nemeton) |
| Preuve GitHub | L'existant (N01 à N10, A02 à A05) dépasse la phase 1 pour la mesure et la cartographie |
| Statut | À arbitrer |
| Niveau de preuve | Faible |
| Contradiction éventuelle | La phase 0 prévoit de « construire un tableur de calcul » alors qu'un paquet R calcule 44 indicateurs. Aucune source pour le phasage. |
| Correction à apporter | Refaire la feuille de route en deux colonnes : ce qui existe, ce qui reste. |

### D03 — Abréviation « TRM »

| Champ | Contenu |
|---|---|
| Source documentaire | Brief v1.0 (nov. 2026) §9 : préférer l'expression complète ; Livre blanc v1.0 « reconstruction consolidée » (28/11/2026) glossaire : entrée « TRM » |
| Preuve conversationnelle | — |
| Preuve GitHub | — |
| Statut | Décidé conceptuellement |
| Niveau de preuve | Fort |
| Contradiction éventuelle | Écart mineur. |
| Correction à apporter | Retirer l'entrée « TRM » du glossaire ou la réduire à un renvoi. |

### D04 — Dimension N et rattachement de la nuit

| Champ | Contenu |
|---|---|
| Source documentaire | Brief v1.0 (nov. 2026) §3.5 : la nuit relève de TSL ; Livre blanc v1.0 « reconstruction consolidée » (28/11/2026) §4.1 : N = Nuit |
| Preuve conversationnelle | « les 5 doigts de la main », 25/11/2026 : N = Nuit dans le livre |
| Preuve GitHub | nemeton/CLAUDE.md : N = Naturalité (N1, N2, N3, N5) |
| Statut | À arbitrer |
| Niveau de preuve | Fort |
| Contradiction éventuelle | Cas particulier de V03 : la nuit n'est pas une famille calculée dans le code. |
| Correction à apporter | Traiter avec V03. |
