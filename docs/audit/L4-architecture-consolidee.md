# Livrable 4 — Architecture consolidée

Audit GroundForest / ForestTokenDAO, 28 novembre 2026. Les identifiants renvoient à la matrice de concordance (livrable 2).

**L'architecture réelle s'arrête à la mesure, à la restitution et au registre du sommier.** Tout ce qui est monnaie, jetons, gouvernance et blockchain est à l'état d'intention : ni code, ni spécification. Le seul lien prévu entre les deux moitiés, l'export vers GroundForest, est nommé dans la documentation mais n'est pas codé.

## 1. Schéma

```mermaid
flowchart TB
  subgraph SRC["Sources de données"]
    S2["Sentinel-2"]:::dev
    S1["Sentinel-1"]:::cours
    LIDAR["LiDAR HD, BD Forêt, IGN"]:::dev
    TERRAIN["Applications de terrain : Marculus, Groma, Surculus, Ramulus, Vision"]:::dev
  end

  subgraph MES["Mesure : méthode Néméton"]
    NEM["Paquet nemeton : 44 indicateurs, 12 familles, NDP, normalisation"]:::dev
    SAT["Paquets satellites : nemetonsar, nemetoncanopee, treesatnemeton, maestronemeton"]:::cours
    TARIF["tarif-nemeton : volume, biomasse, carbone"]:::cours
    IDX["Indice général et radar 12 dimensions"]:::dev
  end

  subgraph PLAT["Plateforme Néméton"]
    SHINY["nemetonshiny : cartes, radar, profils d'acteurs, rapports"]:::dev
    MCP["nemetonmcp : accès par assistant"]:::dev
    BDD["PostGIS, Keycloak"]:::dev
    SOM["sommieR : registres, chaîne de hachages, sans blockchain"]:::dev
  end

  subgraph GF["GroundForest"]
    EXP["Export nemeton vers GroundForest"]:::spec
    CORR["Correspondance familles vers TAR et TSL"]:::spec
  end

  subgraph DAO["ForestTokenDAO"]
    TAR["TAR : Arbres et canopée"]:::env
    TSL["TSL : Sols et eau"]:::env
    GFG["GFG : jeton de gouvernance"]:::env
    COL["Collèges HUM, FOR, EXP"]:::ouvert
    RES["Répartition 80/20, réserve de garantie"]:::ouvert
  end

  subgraph MON["Monnaie"]
    JOU["JOURNAL : Dividende Universel"]:::env
    CH["Chaîne : Cosmos SDK ou autre"]:::ouvert
  end

  S2 --> NEM
  LIDAR --> NEM
  S1 --> SAT
  TERRAIN --> NEM
  SAT --> NEM
  TARIF -.-> NEM
  NEM --> IDX
  IDX --> SHINY
  NEM --> MCP
  SHINY --> BDD
  TERRAIN --> SOM
  IDX -.-> EXP
  EXP -.-> CORR
  CORR -.-> TAR
  CORR -.-> TSL
  GFG -.-> COL
  COL -.-> RES
  JOU -.-> CH
  TAR -.-> CH
  TSL -.-> CH

  classDef dev fill:#d9ead3,stroke:#38761d,color:#000
  classDef cours fill:#fff2cc,stroke:#bf9000,color:#000
  classDef spec fill:#cfe2f3,stroke:#0b5394,color:#000
  classDef env fill:#f3f3f3,stroke:#666666,color:#000,stroke-dasharray: 5 5
  classDef ouvert fill:#f4cccc,stroke:#990000,color:#000,stroke-dasharray: 2 2
```

## 2. Légende

| Couleur | Catégorie | Critère |
|---|---|---|
| Vert | Développé | Code présent dans un dépôt, avec tests |
| Jaune | En cours de développement | Code présent, validation ou données de calage manquantes |
| Bleu | Spécifié | Nommé dans une documentation technique, sans code retrouvé |
| Gris, tirets | Technologie ou composant envisagé | Cité dans le brief ou le livre blanc, sans spécification |
| Rouge, pointillés | Choix ouvert | Aucune décision retrouvée, arbitrage nécessaire |

Trait plein : flux de données constaté dans le code ou les README. Trait pointillé : lien prévu ou supposé.

Trois réserves sur le schéma. Le découpage entre « Plateforme Néméton » et « GroundForest » est une lecture de l'audit : le brief fait de GroundForest l'environnement entier, les dépôts en font une cible d'export (question Q3 du registre). Le flux entre les applications de terrain et `sommieR` est établi pour Surculus par les documents de conception ; il n'a pas été vérifié pour les autres. Le lien entre TAR, TSL et une chaîne est une hypothèse du livre blanc.

## 3. Composants par niveau de maturité

### 3.1. Développés

| Composant | Preuve | Remarque |
|---|---|---|
| Indicateurs et familles | `nemeton/R/indicators-*.R` (13 fichiers), `R/family-system.R` | 44 indicateurs, dont 13 conditionnels |
| Niveau de précision et confiance | `nemeton/R/ndp.R` | Seul le niveau 0 est utilisé par l'application |
| Normalisation | `nemeton/R/normalization.R` | Méthodes minmax, zscore, quantile |
| Sentinel-2 | `nemeton/R/sentinel2.R`, `R/source_s2.R` | Accès CDSE et Planetary Computer |
| LiDAR HD, BD Forêt | `nemeton/R/project_layers.R` et 16 autres fichiers | — |
| Application | `nemetonshiny`, 33 modules | — |
| Accès par assistant | `nemetonmcp` | — |
| Registre opposable | `sommieR`, `sommier_verifier_manifeste()` | Chaîne de hachages, sans blockchain |
| Terrain | `marculus`, `groma`, `surculus`, `ramulus`, `terrain`, `vision` | Android et QField |
| Analyses associées | `foretaccess`, `firexpovulnR`, `dessertR`, `typopeuplement`, `sylvostation` | Maturité variable, non auditée en détail |

### 3.2. En cours de développement

| Composant | Preuve | Ce qui manque |
|---|---|---|
| Coupes rases par radar | `nemetonsar`, README | Comparaison à la carte publiée |
| Hauteur, volume, biomasse annuels | `nemetoncanopee`, README | Projet récent, 3 fichiers de code |
| Tarif volume, biomasse, carbone | `tarif-nemeton` ; documents du projet Claude | Campagnes de terrain |
| Simulation forestière | `sylvigenese` | Hors périmètre du livre blanc |

### 3.3. Spécifiés

| Composant | Preuve | Remarque |
|---|---|---|
| Export vers GroundForest | `nemeton/CLAUDE.md` l. 113 ; `nemetonshiny/CLAUDE.md` l. 96 et 304 | Aucune fonction dans `service_export.R` |
| Correspondance familles → TAR et TSL | Conversation de février 2026, inaccessible | À récupérer |

### 3.4. Technologies envisagées

| Composant | Source | Remarque |
|---|---|---|
| JOURNAL et son Dividende Universel | Brief §3.6 | Règles monétaires non écrites |
| Jetons TAR, TSL, GFG | Brief §3.4, §3.5 | Définition de TAR et TSL contestée par le livre blanc |
| Cosmos SDK | Brief §3.6 ; livre blanc §9.2 | Aucune étude |
| Contrats de gouvernance, horodatage sur chaîne | Livre blanc §9.1 | — |

### 3.5. Choix techniques encore ouverts

| Choix | Options en présence |
|---|---|
| Périmètre de la blockchain | Identifiants, empreintes et preuves seulement (brief §7), ou rien, comme dans `sommieR` |
| Chaîne | Cosmos SDK ou autre, non comparées |
| Nom et frontière de GroundForest | Plateforme entière ou système cible d'un export |
| Nomenclature des 12 dimensions | Livre, code, livre blanc |
| Mécanique de vote | Par jeton GFG, par collège, ou combinaison |

## 4. Écarts avec l'architecture du livre blanc (§9)

| Livre blanc | Constat | Correction |
|---|---|---|
| Quatre couches : données, services, interface, registres, plus blockchain | Les trois premières existent sous le nom de plateforme Néméton ; les registres TAR et TSL et la blockchain n'existent pas | Présenter deux blocs : l'existant et le projeté |
| Outils cités : QGIS, PostGIS, R | Aucun paquet du projet n'est nommé | Citer `nemeton`, `nemetonshiny`, `sommieR` et les applications de terrain |
| Sources « envisagées » : BD Forêt, Sentinel-2, LiDAR HD | Déjà exploitées | Changer le verbe |
| Blockchain pour « horodatage et preuves d'intégrité » | `sommieR` obtient l'intégrité sans chaîne | Justifier ou réduire |
| Sentinel-1, NDP, 44 indicateurs | Absents du livre blanc | Ajouter |
