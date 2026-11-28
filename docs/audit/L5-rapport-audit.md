# Livrable 5 — Rapport d'audit

Audit documentaire GroundForest / ForestTokenDAO, 28 novembre 2026. Étapes 1 à 10 du brief. Les étapes 11 (validation des arbitrages) et 12 (réécriture) ne sont pas engagées.

## 1. Conclusion

**Le projet a deux moitiés de maturité opposée, et le livre blanc reconstruit décrit la moins avancée en ignorant l'autre.**

- **La mesure existe.** Le paquet `nemeton` calcule 44 indicateurs en 12 familles, avec un niveau de précision des données, une normalisation et une application de restitution. Une vingtaine de dépôts l'entourent : satellites, LiDAR, applications de terrain, registre du sommier.
- **L'économie et la gouvernance sont des intentions.** JOURNAL, GFG, TAR, TSL, les collèges, la répartition 80/20, Cosmos SDK : zéro ligne de code, zéro spécification, et aucune conversation retrouvée où ils auraient été décidés. Leur seule trace est le brief et le livre blanc reconstruit le 28 novembre 2026.
- **Le livre blanc fourni n'est pas une version historique.** Son préambule dit que le fichier antérieur n'a pas été retrouvé. Les versions 0.9 et 1.0 d'origine restent introuvables dans le projet Claude, Google Drive, Notion et les dépôts.

Sur 60 éléments examinés : 19 développés, 1 spécifié, 19 décidés conceptuellement, 21 à arbitrer, aucun abandonné.

## 2. Ce qui limite cet audit

| Limite | Effet |
|---|---|
| Les conversations sur la monnaie, les jetons et la gouvernance ne sont pas dans le projet « Nemeton » | Impossible de dater ou d'attribuer ces décisions. Deux conversations de février 2026 sont citées mais inaccessibles |
| Le livre de Pascal n'était pas joint | Ses chapitres 15 à 21 ne sont connus que par un résumé de l'assistant du 25/11/2026 |
| Les dépôts ont été lus à leur dernier état | Les dates de changement (nomenclature, nombre d'indicateurs) ne sont pas établies |
| Lecture détaillée du code pour `nemeton`, `nemetonshiny`, `sommieR` seulement | Pour les autres dépôts, la fonction vient du README et de l'arborescence |
| Les ADR 001 à 010 et 012 sont en `.odt` et `.pdf` | Connus par le tableau de `nemeton/CLAUDE.md` ; l'ADR-011 n'a pas été retrouvé |
| Le texte de Stéphane Laborde n'est pas dans le corpus | La théorie est connue par le seul manuscrit de Bultot, inachevé sur deux sections |

## 3. Acquis du projet

### 3.1. Fonctionnalités développées

| Fonctionnalité | Preuve |
|---|---|
| 44 indicateurs, 31 de base et 13 conditionnels, en 12 familles | `nemeton` v2026.11.47.9000, `R/indicators-*.R`, `CLAUDE.md` |
| Niveau de précision en 5 niveaux, poids de Fibonacci, confiance φ | `nemeton/R/ndp.R` |
| Normalisation par trois méthodes et règles par indicateur | `nemeton/R/normalization.R` |
| Recherche et traitement Sentinel-2 | `nemeton/R/sentinel2.R` |
| Indicateurs de biomasse et de vitalité | `indicateur_c1_biomasse()`, `indicateur_c2_ndvi()` |
| LiDAR HD, BD Forêt, données IGN | `nemeton/R`, 17 et 31 fichiers |
| Application cartographique à 33 modules, profils d'acteurs | `nemetonshiny` v2026.11.6.9029 |
| Registre à chaîne de hachages vérifiable hors ligne | `sommieR` |
| Quatre applications Android de terrain et un projet QField | `marculus`, `groma`, `surculus`, `ramulus`, `vision` |

En cours : coupes rases par Sentinel-1 (`nemetonsar`), cartes annuelles de biomasse (`nemetoncanopee`), tarif volume, biomasse, carbone (`tarif-nemeton`).

### 3.2. Concepts stabilisés

- Les douze lettres C, B, W, A, F, L, T, R, S, P, E, N.
- Le principe « tout rendre visible, sans croire que tout se chiffre », validé par Pascal le 25/11/2026.
- La précision des données comme mesure de confiance, distincte du score.
- Le refus d'une blockchain pour un registre entre acteurs identifiés (sommier).
- La terminologie du brief : JOURNAL, VIVREENFORET, TAR, TSL, GFG, PPP.
- Les garde-fous du livre blanc : pas de promesse de rendement, pas de substitution au titre de propriété, qualification juridique préalable. Ils concordent avec le brief.

## 4. Enseignements de la théorie relative de la monnaie

Ce que le document de Bultot établit, et ce que JOURNAL doit encore décider.

| Principe de la théorie | Référence | Ce que cela demande à JOURNAL |
|---|---|---|
| Monnaie neutre : sa production n'avantage personne, ni dans l'espace ni dans le temps | §3.1 | Aucune allocation initiale réservée. À rapprocher de l'émission de GFG, qui n'est pas une monnaie |
| La masse monétaire moyenne M/N a une valeur invariante | §3.2 | Possibilité d'exprimer les prix en part de M/N ou en dividendes (§3.6). Le livre blanc n'en parle pas |
| Dividende Universel : DU(t) = c × M(t−1) / N(t), d'où M(t) = (1+c)^t × M(0) | §3.3 | Formule à reprendre ou à adapter explicitement |
| c est fixé une fois pour toutes | §3.3, encadré | Contredit une « gouvernance des paramètres » (livre blanc §3.3) : à arbitrer |
| Convergence de tout stock vers la moyenne | §3.5 | Conséquence à expliquer aux acteurs forestiers : un stock de JOURNAL supérieur à la moyenne perd de la valeur relative, un stock inférieur en gagne |
| c autour de 10 % par an, de 9,7 % pour une espérance de vie de 80 ans ; valeur « heuristique » | §3.7 | Aucune valeur n'est choisie pour JOURNAL |
| Quatre libertés économiques | §3.4 | La liberté 0 (libre choix de la monnaie) suppose que JOURNAL soit adopté, non imposé (lecture de l'audit) |
| Population variable | §3.9, vide | Lacune du document : entrées, sorties, identité des membres |
| Prêts, change, étalement du dividende | §3.10, vide | Lacune du document |

**Point d'attention pour une économie forestière.** La théorie crée la monnaie à part égale entre humains, sans lien avec une production. Rémunérer en JOURNAL des services forestiers ou des contributions (livre blanc §3.5) relève de la circulation, pas de la création. Le livre blanc doit le dire, sans quoi JOURNAL sera lu comme un jeton adossé à la forêt, ce que la théorie exclut.

## 5. Incohérences documentaires

Classées par gravité. Détail et chronologie dans la matrice.

### 5.1. Majeures

| N° | Incohérence | Formulations | Chronologie | Décision ultérieure | Correction proposée |
|---|---|---|---|---|---|
| I1 | Sens de TAR et TSL (T01, T02) | Brief et livre : catégories de jetons « Arbres & canopée », « Sols & eau », rémunérant des services. Livre blanc : registres « Tokenized Asset Registry » et « Tokenized Stewardship Ledger » | Livre et conversations de février 2026, puis brief (novembre), puis reconstruction du 28/11 | Aucune retrouvée | Revenir à la définition du brief ; retirer les expansions anglaises |
| I2 | Sens de sept des douze dimensions (V03) | Livre et spécification du 05/01/2026 ; code actuel ; livre blanc | Spécification, puis code ; le livre blanc est le plus récent et le moins sourcé | Le code a remplacé la spécification, sans trace d'arbitrage sur le livre | Arbitrage Q1. À défaut, publier la liste du code |
| I3 | Statut de la règle 80/20 (E01, E02) | Brief : « évoquée », non adoptée. Livre blanc : « règle de référence », titre de chapitre, glossaire | Origine inconnue | Aucune | Déclasser en hypothèse |
| I4 | Nature de GroundForest (A01) | Brief et livre blanc : l'environnement de données entier. Dépôts : une cible d'export externe | Dépôts constants sur ce point | Aucune | Arbitrage Q3 |
| I5 | Le livre blanc ignore l'existant (D02, A02, N01) | Feuille de route : « construire un tableur », « premières interfaces » | — | — | Réécrire à partir de l'inventaire |

### 5.2. Importantes

| N° | Incohérence | Correction proposée |
|---|---|---|
| I6 | Blockchain : couche prévue par le livre blanc, écartée dans `sommieR` (A06) | Confronter les deux cas d'usage |
| I7 | VIVREENFORET : indice dans le brief, acrostiche dans l'application (V01, V04) | Arbitrage Q14 |
| I8 | Nombre d'indicateurs : 41 dans le brief, 44 dans le code, 31 dans des documents plus anciens (N02) | Écrire 44, daté |
| I9 | « Coefficient φ » : dans le code, un taux de confiance de 8,3 % à 100 %, pas le nombre d'or (N05) | Parler de « confiance φ » |
| I10 | Pondération de Fibonacci : sans effet aujourd'hui, l'indice est une moyenne simple en niveau 0 (N04) | Le dire |
| I11 | « Collèges » dans le brief, « chambres » dans le livre (G03) | Un seul terme |
| I12 | Valeurs à distinguer : trois dans le brief, quatre autres dans le livre blanc (E05) | Aligner |

### 5.3. Mineures

Abréviation « TRM » au glossaire contre la consigne du brief (D03) ; « June » sans « Ğ1 » (M07) ; « performance » employé dans le §4.3 (E06) ; niveaux de preuve du §5.1 sans équivalent dans le code (N11) ; version et nombre d'indicateurs périmés dans `nemeton/CLAUDE.md` et `nemetonshiny/CLAUDE.md`.

### 5.4. Éléments ajoutés sans décision explicite

Tous dans le livre blanc reconstruit : expansions anglaises de TAR et TSL ; cinq significations de dimensions ; usages de JOURNAL ; choix d'un collège « pour une période », neutralisation, délégation ; garde-fous du §7.4 ; cantonnement et jalons de la réserve ; quatre niveaux de preuve ; quatre phases ; quatre exemples d'opérations. Liste complète au registre, §3.

## 6. Lacunes

| Domaine | Ce qui manque |
|---|---|
| Sources | Livre blanc v0.9 et v1.0, livre de Pascal, conversations sur la monnaie et la gouvernance, texte de Laborde, ADR-011 |
| Monnaie | Règles de création, coefficient, période, identité des membres, entrées et sorties, rapport à la Ğ1, rapport à la « monnaie du vivant » |
| Jetons | Définition arrêtée de TAR et TSL, droits et émission de GFG, qualification juridique |
| Gouvernance | Toutes les règles de scrutin, composition des collèges, forme juridique de la DAO |
| Économie | Origine et assiette du 80/20, nature de la réserve, traduction de PPP, financement de l'aval |
| Liaison | Export de nemeton vers GroundForest, correspondance entre familles et jetons |
| Mesure | Niveaux de précision 1 à 4 non alimentés ; validations en cours pour le radar et le tarif |

## 7. Arbitrages nécessaires

Dix-sept questions, détaillées au registre des décisions (§4). Quatre conditionnent la structure même du livre blanc et doivent être tranchées d'abord :

1. **Q1** : la nomenclature des douze dimensions.
2. **Q2** : TAR et TSL, jetons de service ou registres.
3. **Q3** : GroundForest, plateforme ou cible.
4. **Q4 et Q5** : le 80/20 et la réserve.

## 8. Corrections à effectuer dans le livre blanc

Sans attendre d'arbitrage :

- Remplacer « Version 1.0 » par « reconstruction de travail » et dater.
- Ajouter une section sur l'existant : paquet `nemeton`, application, sommier, terrain.
- Écrire 44 indicateurs, introduire le niveau de précision et la confiance φ.
- Passer au conditionnel tout ce qui décrit JOURNAL, GFG, TAR, TSL et la DAO.
- Retirer « règle 80/20 » des titres et du glossaire.
- Retirer l'entrée « TRM » ; écrire « Ğ1 (June) ».
- Remplacer « sources envisagées » par « sources exploitées » pour Sentinel-2, LiDAR HD et BD Forêt ; ajouter Sentinel-1.
- Remplacer « performance » par « score ».
- Citer la formule validée : « tout rendre visible, sans croire que tout se chiffre ».

Après arbitrage : tableau des dimensions (§4.1), chapitre TAR et TSL (§6), gouvernance (§7), modèle économique (§8), architecture (§9), feuille de route (§11). Le détail section par section est au livrable 6.
