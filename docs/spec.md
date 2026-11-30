# Spécification — La monnaie du vivant

> Rédigée par Claude (orchestrateur) le 28/11/2026 à partir de [`brief.md`](brief.md), relu par Pascal et amendé après la critique du contradicteur. Elle n'ajoute aucune décision : là où le brief ne tranche pas, elle écrit « à trancher par Pascal ». **À valider par Pascal (porte n° 1).**

## 1. Ce qu'on écrit

Un document de référence, « La monnaie du vivant — Document de référence de la méthode Néméton », qui décrit comment on mesure la forêt, comment on la rémunère et comment on la gouverne, avec pour chaque affirmation sa source et son statut. Le mot « livre blanc » n'apparaît pas dans le document publié (brief, critique 3).

## 2. Parcours des lecteurs

| Lecteur | Par où il entre | Ce qu'il doit pouvoir faire en sortant |
|---|---|---|
| Celui qui construit Néméton | La section qui le concerne, puis l'annexe C | Savoir quelle définition fait foi ; repérer les incohérences internes des dépôts |
| Celui qui rejoint une chambre | Sections 3 puis 5 | Dire sur quoi il votera, et selon quelle règle |
| Celui qui envisage de financer | Sections 0, 7 et 8 | Distinguer ce qui existe de ce qui est projeté ; savoir qu'aucun jeton n'est offert |

## 3. Plan du document

Une section par fichier, dans `livre/`. Noms des fichiers (décision de Pascal du 30/11/2026) : le numéro de la section en tête (`00-` à `08-`, `04-1-` et `04-2-` pour les deux parties de la section 4), `annexe-<lettre>-` pour les annexes, en minuscules sans accent ; le titre de niveau 1 est celui du tableau ci-dessous, mot pour mot, sans numéro. Les deux fichiers `.json` de `livre/` ne sont pas des sections. Qui fait foi : le code `nemeton` pour la section 3, ce document pour les sections 4 et 5 (brief, critique 1).

| N° | Section | Contenu | Sources principales | Statut dominant |
|---|---|---|---|---|
| 0 | Avertissement et mode de lecture | Ce que le document n'est pas (ni offre, ni livre blanc au sens du règlement MiCA) ; les marqueurs de statut ; comment sont citées les sources | Brief, critique 3 | — |
| 1 | Résumé | Écrit en dernier | — | — |
| 2 | La boussole | Produire, Protéger, Partager ; les principes : tout rendre visible sans croire que tout se chiffre ; ne pas commencer par le jeton ; ne substituer la gouvernance ni au propriétaire ni au droit | Livre ch. 16-17 ; registre des décisions | Décidé |
| 3 | Mesurer : la méthode Néméton | Les douze familles du paquet `nemeton` à une version citée ; le renvoi aux indicateurs ; le niveau de précision et la confiance ; la normalisation ; les sources de données ; VIVREENFORET, nom du système, et son acrostiche | Dépôt `nemeton` ; livre ch. 17 §5 | Développé |
| 4.1 | Rémunérer : JOURNAL | Monnaie du vivant inspirée de la théorie relative de la monnaie, et son écart ; le Dividende Universel ; l'hectare de forêt membre (entrée, sortie) ; les comptes de forêt (qui signe, usages admis, publication, contestation) ; le taux unique et fixe ; l'indépendance vis-à-vis de la Ğ1 | Brief, critique 2 ; manuscrit Bultot §3 | Décidé, non développé |
| 4.2 | Rémunérer : TAR et TSL | Jetons de progrès ; vocation des douze familles ; ouverture à l'émission par version ; profil de référence ; réserve (hypothèse 80/20) ; seuil de précision pour émettre ; garde-fous du livre (pluralité d'oracles, transparence, marchés lents, ancrage territorial) | Livre ch. 19 ; brief, critiques 4 et 5 | Décidé, non développé |
| 5 | Gouverner : GFG | Trois chambres HUM, FOR, EXP ; règle de vote ; la casquette annoncée ; le collège scientifique ; l'amorçage par le porteur | Livre ch. 18 §3.3, ch. 20 ; brief, critique 6 | Décidé, non développé |
| 6 | Architecture | La plateforme Néméton, qui existe ; GroundForest, système distinct, projeté ; le périmètre de la blockchain ; le précédent du sommier | Audit L4 ; registre Q3, Q16 | Mixte |
| 7 | Cadre réglementaire | Les textes à examiner ; la qualification des jetons « à instruire par un juriste avant toute émission » | Brief, critique 3 | À instruire |
| 8 | État d'avancement | Ce qui existe, ce qui est en cours, ce qui est spécifié, ce qui est projeté | Audit L1, L4 | — |

Annexes :

| Lettre | Annexe | Origine |
|---|---|---|
| A | Glossaire | Brief |
| B | Table de passage entre les douze dimensions du livre et les familles du paquet (historique) | Brief |
| C | Incohérences internes des dépôts relevées par la rédaction | Brief, critique 1 |
| D | Questions ouvertes et tableau des paramètres (qui décide, quand, plage) | Brief, critique 6 |
| E | Correspondance de TAR et TSL avec les cadres existants | Brief, critique 4 |
| F | État d'ouverture à l'émission, famille par famille, à la version citée du paquet | Brief, critique 5 |

Le brief annonçait quatre annexes ; les arbitrages après la critique en ajoutent deux (E et F).

## 4. Données manipulées

- **Les décisions de Pascal** : `docs/brief.md` (qui prime), `docs/audit/L3-registre-decisions.md` (§0 et §0 bis, sauf là où le brief ou le journal les remplacent), `pilotage/journal.md`.
- **Le paquet `nemeton`** à une version épinglée (commit et numéro), à fixer par une ADR.
- **Le livre** *L'Empire des Forêts* (ISBN 9798261956099), hors dépôt, fourni par Pascal à la mission qui en a besoin.
- **Le manuscrit de Bultot** sur la théorie relative de la monnaie (28/08/2025), hors dépôt.
- **L'audit du 28/11/2026** (`docs/audit/`), antérieur à la lecture du livre : sa matrice et son rapport sont à corriger avant d'être cités (voir le journal).

## 5. Hors périmètre

Les sept exclusions du brief (« Ce qu'il ne fait pas ») s'appliquent telles quelles. Rappel des deux plus contraignantes pour la rédaction : aucun paramètre chiffré n'est fixé ; rien de projeté n'est écrit au présent.

## 6. Critères d'acceptation

Une section n'est proposée à Pascal que si elle passe ces critères. Les critères 1, 2 et 5 sont vérifiés par la commande de vérification du dépôt, pour la forme seulement ; le critère 4 par une comparaison au dépôt `nemeton` (ADR 0003) ; les critères 3, 6, 7 et 8 par le relecteur (corrigé le 29/11/2026 d'après l'ADR 0002).

| N° | Critère | Vérification |
|---|---|---|
| 1 | Chaque affirmation porte une source (dépôt et chemin, chapitre et section du livre avec ISBN et courte citation, ou décision datée de Pascal) et un état (existe, spécifié, projeté, ouvert, abandonné) | Automatique : présence et forme des marqueurs |
| 2 | Terminologie : VIVREENFORET sans accent ; « théorie relative de la monnaie » en toutes lettres ; « Ğ1 (June) » à la première occurrence de chaque section, puis « Ğ1 » ; « chambres » pour HUM, FOR, EXP ; GFG n'est jamais appelée jeton ; TAR et TSL sont des « jetons de progrès », jamais « de services » ; JOURNAL n'est jamais appelée « monnaie libre » ; pas de « livre blanc » dans le texte publié | Automatique pour les expressions listées ; relecteur pour le sens (ADR 0002, complément n° 1, corrigé le 29/11/2026) |
| 3 | Aucune valeur n'est fixée pour un paramètre du tableau de l'annexe D | Relecteur |
| 4 | La section 3 concorde avec le paquet `nemeton` à la version épinglée : mêmes douze familles, même décompte d'indicateurs | Comparaison au dépôt (ADR 0003) |
| 5 | Les liens internes existent ; tout fichier nommé est prouvé par un lien ou une citation | Automatique pour les liens ; relecteur pour les fichiers nommés (corrigé le 29/11/2026) |
| 6 | Le présent n'est employé que pour ce qui existe | Relecteur |
| 7 | Un lecteur sans contexte peut dire, après lecture : ce qu'apporte Néméton, comment fonctionne VIVREENFORET, quelle place occupent JOURNAL, TAR, TSL et GFG, ce qui existe déjà, ce qui reste à développer, ce qui reste à décider | Relecteur lancé sans contexte |
| 8 | Rien n'est attribué à Pascal qu'il n'ait dit ou validé | Relecteur, contre le brief et le journal |

## 7. Besoins en référentiels

À confier à l'agent acquéreur, sources vérifiées et citées :

| Besoin | Pour | Remarque |
|---|---|---|
| Règlement européen MiCA et pages de l'AMF sur le livre blanc des crypto-actifs | Sections 0 et 7 | La page de l'AMF a été vérifiée le 28/11/2026 ; le texte du règlement ne l'a pas été |
| Label Bas Carbone, paiements pour services environnementaux, cadres de crédits biodiversité | Annexe E | Références du contradicteur non recontrôlées |
| Texte de Stéphane Laborde sur la théorie relative de la monnaie ; licence de la Ğ1 | Section 4.1 | Le corpus n'a que le manuscrit de Bultot |
| Statistiques de surface forestière (entrées et sorties annuelles) | Section 4.1, durée d'existence d'un hectare | Aucune donnée dans le corpus |
| Version et décompte exacts du paquet `nemeton` | Section 3, annexe C | Le dépôt annonce plusieurs numéros de version et deux décomptes |

## 8. Décisions structurantes à instruire

Chacune fera l'objet d'une ADR au crible FRANCE, critiquée par le contradicteur, puis tranchée par Pascal.

| ADR à proposer | Question |
|---|---|
| 0001 | Outil qui fabrique le PDF à partir du Markdown |
| 0002 | Forme des marqueurs de source et de statut, et commande de vérification |
| 0003 | Version épinglée du paquet `nemeton` et déclencheur de la revérification |
| 0004 | Licence du texte |

## 9. Découpage

Le brief demande de lancer petit, sans échéance : une première version courte, puis des cycles. Le contenu du premier cycle est **à trancher par Pascal** ; proposition de Claude : les sections 0, 2 et 3 et les annexes A et C, qui ne dépendent d'aucune question ouverte.
