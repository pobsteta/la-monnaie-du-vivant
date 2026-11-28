# Livrable 1 — Inventaire du corpus

Audit GroundForest / ForestTokenDAO, 28 novembre 2026.

**Le corpus est déséquilibré : la partie mesure (Néméton) est abondamment documentée par du code, la partie monnaie, jetons et gouvernance ne repose que sur le brief et sur un livre blanc reconstruit le jour même.** Les versions 0.9 et 1.0 d'origine du livre blanc, le livre de Pascal et deux conversations de février 2026 manquent.

## 1. Documents fournis

| Référence | Date | Nature | Contenu | Pertinence | Limites |
|---|---|---|---|---|---|
| `livre_blanc_foresttoken.md` | Novembre 2026, v1.0 | Brief de mission | Cadre, concepts à vérifier, méthode, livrables | Référence de l'audit. Seule source pour plusieurs affirmations (« nom retenu », terminologie) | Auteur des formulations non précisé. Demande lui-même de vérifier ce qu'il énonce |
| `Livre_blanc_GroundForest_ForestTokenDAO_v1_consolidee.pdf` | 28/11/2026, 9 pages | Livre blanc « v1.0 — Reconstruction consolidée » | 12 sections : monnaie, indice 12D, TAR/TSL, gouvernance, modèle 80/20, architecture, juridique, feuille de route | Objet de l'audit | Reconstruction : son préambule dit que le fichier antérieur « n'a pas été retrouvé ». Aucune référence de source. Ne prouve aucune décision antérieure |
| `trm-en-detail-2025-08-28.pdf` | 28/08/2025, 23 pages | Manuscrit pédagogique d'Emmanuel Bultot, licence CC-BY | Prix et valeur (§2), fondements de la théorie relative de la monnaie (§3) | Référentiel théorique | Première version : §3.9 (population) marqué « À compléter », §3.10 (points pratiques) réduit à une ligne, encadré §3.1 vide. Ne mentionne pas la Ğ1. Ce n'est pas le texte de Stéphane Laborde |

## 2. Documents recherchés et non retrouvés

| Document | Où il a été cherché | Résultat |
|---|---|---|
| Livre blanc v0.9 et v1.0 d'origine, fichiers Word et PDF | Projet Claude « Nemeton » (22 documents), conversations du projet, Google Drive, Notion, 34 dépôts | Absents. Drive ne contient qu'un « Nouveau-LIVRE-BLANC.pdf » sur la trufficulture |
| Livre de Pascal Obstétar (`KDP_PRINT_NEMETON.pdf`), ch. 15 à 21 | Cité dans une conversation du 25/11/2026 | Non joint à cette session. Connu seulement par ce que l'assistant en a résumé |
| Document « Nemeton Platform v1.1 », §9 tokenisation | Cité dans la même conversation | Absent des dépôts et du projet |
| ADR-011 (nombre d'or) | Cité dans 44 fichiers des dépôts | Fichier non retrouvé ; contenu résumé dans `nemeton/CLAUDE.md` |
| Tableaux économiques, schémas d'architecture du livre blanc | Tous les emplacements ci-dessus | Absents |

## 3. Documents du projet Claude « Nemeton »

22 documents, d'avril à novembre 2026. Tous portent sur la mesure forestière et la plateforme : protocoles de campagne, tarif de cubage, jeux de données de scanner laser, briefs P4 (rendement net et risque, plan d'actions), sylvigenèse, déploiement sur serveur, comparatif d'aménagement (`nemeton-comparatif-v2.docx`). **Aucun ne traite de la monnaie, des jetons, de la gouvernance ou de GroundForest** (recherche dans la base du projet, 6 résultats, aucun pertinent).

## 4. Conversations

Recherche limitée aux conversations du projet « Nemeton ». Neuf requêtes : livre blanc et ForestTokenDAO ; JOURNAL et Dividende Universel ; GFG et collèges ; réserve de garantie et 80/20 ; Cosmos SDK et blockchain ; VIVREENFORET ; groundforest.io, TAR, TSL ; Laborde et monnaie libre ; PPP.

| Conversation | Date | Contenu utile | Pertinence | Limites |
|---|---|---|---|---|
| [les 5 doigts de la main](https://claude.ai/chat/175d02cb-e462-4d56-87d4-96d2c6e9af31) | 25/11/2026 | Synthèse du livre : 12 dimensions (ch. 17), TAR et TSL, « monnaie du vivant », gouvernance en chambres. Recherche infructueuse du livre blanc. Une formule validée par Pascal | Forte | Le livre y est résumé par l'assistant. Plusieurs points sont des prolongements de l'assistant, signalés comme tels |
| [Package sommier par UGF](https://claude.ai/chat/6bd968ae-daab-4407-a6df-aeb9c15dea8b) | 04/09/2026 | Argumentaire contre la blockchain pour le sommier ; journal à chaîne de hachages | Forte pour l'architecture | Avis de l'assistant ; la décision se lit dans le dépôt `sommieR` |
| [Comparaison des approches d'aménagement forestier avec Nemeton](https://claude.ai/chat/64abe9c7-d2fc-4c58-a618-57e32b14d481) | 13/04/2026 | État de nemeton v0.14 puis v0.15, correction de Pascal sur la version | Moyenne | Antérieur de sept mois à l'état actuel |
| [Claude comme UX pour nemeton](https://claude.ai/chat/1674afbe-bc5e-4c65-b41b-38991c605e23) | 05/11/2026 | Répartition entre dépôts, hébergement, droits par projet | Moyenne (architecture) | Hors monnaie et gouvernance |
| Suivi travaux forestiers ; Notation d'arbres par photo ; Systèmes de mesure pour placettes permanentes | Octobre 2026 | Applications de terrain Surculus, Ramulus, Groma | Faible | — |
| « Intégration du package nemeton avec groundforest.io » ; « Architecture logicielle pour une plateforme de gestion forestière avec Nemeton » | Février 2026 | D'après la conversation du 25/11 : module R d'export vers TAR et TSL, correspondance familles et métriques, §9 tokenisation | Forte | **Inaccessibles** : hors du projet. À rouvrir par Pascal |

**Aucune conversation retrouvée ne contient** : GFG, HUM, FOR, EXP, la règle 80/20, la réserve de garantie, Cosmos SDK, JOURNAL comme monnaie, le Dividende Universel, PPP. Les conversations où ces éléments ont été élaborés sont ailleurs (autre projet, conversations hors projet, ou autre outil).

## 5. Dépôts GitHub

Le compte `pobsteta` compte 47 dépôts. 34 ont été clonés et lus à leur dernier commit (README, arborescence, recherche par mots-clés, lecture ciblée du code pour `nemeton`, `nemetonshiny`, `sommieR`). L'historique des commits n'a pas été parcouru.

### 5.1. Dépôts liés au projet

| Dépôt | Dernier commit | Version | Fonction constatée | Pertinence | Limites |
|---|---|---|---|---|---|
| `nemeton` | 28/11/2026, e7eea90 | 2026.11.47.9000 | Paquet R cœur : 44 indicateurs, 12 familles, NDP, normalisation, Sentinel-2, LiDAR. 172 fichiers R, 266 fichiers de test, 77 dossiers de spécification | Forte | `CLAUDE.md` annonce encore v0.15.1 |
| `nemetonshiny` | 28/11/2026, ac4cfc0 | 2026.11.6.9029 | Application Shiny : 33 modules, profils d'acteurs, export, PostGIS, Keycloak | Forte | — |
| `nemetonplateforme` | 24/11/2026, c568329 | — | Poste de pilotage, ADR et documentation. Aucun code produit | Forte | ADR-001 à 010 et 012 en `.odt`/`.pdf`, non lus en détail ; ADR-011 absent |
| `nemetonmcp` | 18/11/2026, 0159b24 | — | Serveur MCP en R pour consulter nemeton depuis un assistant | Moyenne | — |
| `sommieR` | 26/11/2026, dfac77e | 2026.11.2.9000 | Registres permanents du sommier forestier, chaîne de hachages, « aucune blockchain » | Forte | — |
| `nemetonsar` | 24/11/2026, 8bdece2 | 2026.11.3 | Coupes rases par radar Sentinel-1 (SUFOSAT) | Moyenne | Réglages déclarés provisoires |
| `nemetoncanopee` | 21/11/2026, 460a05a | — | Cartes annuelles de hauteur, volume, biomasse | Moyenne | 3 fichiers Python : projet jeune |
| `tarif-nemeton` (privé) | 28/11/2026, 826d98b | — | Tarif de cubage volume, biomasse, carbone | Moyenne | En construction, dépend de campagnes |
| `treesatnemeton` | 01/07/2026, ef3b76d | 0.2.0 | Essences par séries Sentinel-2 | Moyenne | — |
| `maestronemeton` | 01/07/2026, b80be1c | 0.3.0 | Essences par le modèle MAESTRO de l'IGN | Moyenne | — |
| `foretaccess` | 25/11/2026, 1940e9c | 2.6.3.9000 | Accessibilité des forêts selon le mode d'exploitation | Moyenne | — |
| `sylvigenese` | 28/11/2026, 9f36a81 | 2026.11.18 | Simulation et visualisation de la construction d'une forêt | Faible | — |
| `terrain` | 20/11/2026, 73a0d54 | — | Bibliothèques communes des applications de terrain | Moyenne | — |
| `marculus`, `groma`, `surculus`, `ramulus` | 10 au 28/11/2026 | — | Applications Android : martelage, placette par vidéo, plantations, état des houppiers | Moyenne | — |
| `vision` | 26/11/2026, 44a97a3 | — | Projet QField modèle | Faible | — |
| `typopeuplement`, `sylvostation` | 21 et 23/11/2026 | 0.1.0, 2026.11.0 | Cartes des types de peuplement et de station | Faible | — |
| `firexpovulnR`, `dessertR`, `biljouR` | Juin à septembre 2026 | 0.37.0, 1.3.0.9000, 0.1.0 | Risque d'incendie, desserte, bilan hydrique | Faible | — |
| `alphaearthnemeton`, `forptnemeton`, `opencanopy`, `flairhubnemeton` | Mars à novembre 2026 | — | Embeddings satellitaires et LiDAR, hauteur de canopée, occupation du sol | Faible | — |

**Écart avec le brief.** Les 10 dépôts cités existent et leur fonction correspond à leur nom. S'y ajoutent une vingtaine de dépôts liés à la plateforme, dont `nemetonplateforme`, `nemetonmcp` et `sommieR`, les plus utiles à cet audit.

### 5.2. Dépôts sans rapport avec le livre blanc

Lus pour vérification : `aigora` (assistants IA dans RStudio ; « gouvernance » y désigne celle des agents, pas une DAO), `methode-imperatrice`, `victor`, `adrien`, `legeai`, `obqo`, `sillon`.

### 5.3. Dépôts non lus

| Dépôt | Raison |
|---|---|
| `regal` (privé) | Accès refusé à cette session |
| `guna-discoverer` (privé, 2025) | Non demandé |
| `le-terminal-analyzer`, `QField` | Copies de dépôts tiers |
| `shinyLiDAR`, `rstudio_fordead`, `shinyCNES`, `cnes_pres`, `shiny-cnes`, `theia2r_presentation`, `theia2r`, `pobsteta.github.io`, `sime-io` | Antérieurs à 2025 |

### 5.4. Résultat de la recherche par mots-clés dans les 34 dépôts

| Terme | Occurrences |
|---|---|
| ForestTokenDAO, GFG, TAR, TSL, HUM/FOR/EXP, PPP, Cosmos SDK | 0 |
| Dividende Universel, théorie relative de la monnaie, monnaie libre, Ğ1 | 0 |
| Réserve de garantie | 0 |
| « 80/20 » | 5 lignes, sans rapport (partage apprentissage/test, mix énergétique, tons de couleur) |
| GroundForest | 4 lignes, dans 3 fichiers de documentation (cible d'export) |
| VIVREENFORET | 3 lignes dans `nemetonshiny` (acrostiche) ; « Vivre en Forêt » : 5 lignes dans `nemeton` (auteur de la méthode) |
| Blockchain | 4 lignes dans `sommieR`, pour l'écarter ; 1 dans un vocabulaire de dictée de `surculus` |
| DAO | 15 fichiers, au sens d'objet d'accès aux données |
