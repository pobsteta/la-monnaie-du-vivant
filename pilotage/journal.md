# Journal de La monnaie du vivant

> **Règle du sommier : on n'efface pas, on ajoute.**
> Chaque inscription est datée et signée (agent ou personne). Une correction est une
> nouvelle ligne qui renvoie à l'ancienne. Un hook refuse toute modification qui
> supprimerait ou réécrirait une inscription existante.
>
> Format : `AAAA-MM-JJ · auteur · mission · ce qui a été fait / décidé / bloqué`
>
> **Le carnet des écarts** (fiche n° 3), en une ligne marquée `écart` :
> `AAAA-MM-JJ · auteur · mission · écart · attendu : … · vu : … · vérifié : comment (ou « non ») · décision : …`
> La décision est l'une des trois : **garder** (vérifié : on adopte), **creuser** (prochain
> essai, daté), **abandonner** (vrai hasard : on le note).
> Règle : on ne sanctionne pas un écart signalé ; on regarde d'abord, on corrige ensuite,
> s'il le faut.
>
> **Les changements de cap** (fiche n° 13), en une ligne marquée `cap`, signée par qui l'a
> décidé : `AAAA-MM-JJ · auteur · mission · cap · ancien → nouveau · pourquoi : … · fait : …`
>
> **La délégation**, en une ligne marquée `délégation`, signée de Pascal :
> `AAAA-MM-JJ · Pascal · — · délégation · portée : … · jusqu'à : … · réservé : …`
> Chaque décision prise par délégation :
> `AAAA-MM-JJ · Claude (orchestrateur, par délégation) · mission · décidé : … · pourquoi : … · ce que Pascal peut défaire : …`

2026-11-28 · Claude (orchestrateur) · — · méthode installée à la demande de Pascal (dépôt créé par lui le même jour). Créés : CLAUDE.md, docs/brief.md (gabarit non rempli), pilotage/equipe.md, kanban.md, journal.md, missions/, docs/adr/. Reste à remplir : la réponse d'abord de Pascal, le brief, la spec, l'équipe, la commande de vérification.
2026-11-28 · Claude (orchestrateur) · — · versés dans docs/audit/ les six livrables de l'audit documentaire du 28/11/2026 (inventaire, matrice, registre des décisions, architecture, rapport, plan). Le registre porte les arbitrages de Pascal du jour (§0 et §0 bis). Les copies du projet Claude « Nemeton » ne font plus foi à partir de cette ligne.
2026-11-28 · Claude (orchestrateur) · — · écart · attendu : l'audit classe chaque élément d'après toutes les sources · vu : le livre de Pascal n'a été lu qu'après l'audit ; matrice (L2) et rapport (L5) classent « à arbitrer » le 80/20, la réserve, les chambres, la règle de vote et PPP, que le livre fonde (ch. 17, 19, 20) · vérifié : oui, lecture des ch. 17, 19, 20 par reconnaissance de caractères · décision : creuser (corriger L2 et L5, mission à proposer à Pascal).
2026-11-28 · Claude (orchestrateur) · — · titre retenu par Pascal : « La monnaie du vivant » (nom donné au dépôt) ; sous-titre proposé par Claude, non tranché : « Livre blanc GroundForest : mesurer, rémunérer et gouverner la forêt ».

2026-11-28 · Pascal · — · autorise un seul premier commit direct sur `main`, limité à l'installation de la méthode et à l'audit, parce que le dépôt vide n'a pas de branche de base pour une PR. Exception nommée ; tout le reste passe par des PR. Inscrit par Claude (orchestrateur) à sa demande.
2026-11-28 · Claude (orchestrateur) · brief · réponse d'abord de Pascal recopiée mot pour mot dans docs/brief.md, avant toute proposition. Branche `brief/porte-1` ouverte ; la PR sera proposée quand le brief sera rempli et relu par Pascal.
2026-11-28 · Claude (orchestrateur) · brief · rubrique « Problème » : proposition de Claude tirée de l'audit, retenue telle quelle par Pascal (« oui je retiens ce texte »).
2026-11-28 · Claude (orchestrateur) · brief · rubrique « Bénéficiaires » : proposition de Claude validée par Pascal (« je valide ») ; premier lecteur : ceux qui construisent Néméton. Coût complet inscrit « inconnu », faute de source.
2026-11-28 · Claude (orchestrateur) · brief · rubrique « En une phrase » : proposition de Claude validée par Pascal (« je valide »). Sujet du livre blanc : la méthode Néméton ; chaque affirmation porte source et statut.
2026-11-28 · Claude (orchestrateur) · brief · rubriques « Les gestes » et « Ce qu'il produit » : proposition de Claude validée par Pascal (« je valide »). Markdown par section, PDF, quatre annexes dont la liste des écarts à corriger dans nemeton et nemetonplateforme.
2026-11-28 · Claude (orchestrateur) · brief · rubrique « Ce qu'il ne fait pas » : sept exclusions proposées par Claude, validées telles quelles par Pascal (« je valide comme tel »). Les paramètres chiffrés du livre sont cités comme exemples, pas comme règles.
2026-11-28 · Claude (orchestrateur) · brief · parole de Pascal sur ce qui fait foi, recopiée mot pour mot : « ce qui fait foi, ce sont les 12 familles d'indicateurs, donc la méthode nemeton. Il faut donc aligner le livre blanc sur la méthode pas l'inverse ». Non encore reportée au brief : Claude demande d'abord si « les 12 familles » sont celles que calcule le paquet nemeton aujourd'hui, ce qui reviendrait sur la décision Q1 bis du même jour (liste du livre).
2026-11-28 · Pascal · brief · cap · « la liste du livre fait référence pour les douze dimensions » (Q1 bis du registre, même jour) → « les 12 familles qui font foi sont celles du paquet nemeton ; le livre blanc s'aligne sur la méthode, pas l'inverse » · pourquoi : cohérence totale avec nemeton et nemetonplateforme (sa réponse d'abord) · fait : reporté aux contraintes de docs/brief.md ; le registre docs/audit/L3 n'est pas réécrit, cette ligne le remplace sur ce point. Inscrit par Claude (orchestrateur) d'après ses mots.
2026-11-28 · Pascal · brief · demande à Claude des propositions pour que les 12 familles du paquet se retrouvent dans TAR et TSL.
2026-11-28 · Claude (orchestrateur) · brief · TAR et TSL : principe d'une répartition qualitative des 12 familles du paquet en trois colonnes, sans chiffres, pondérations laissées au vote de GFG ; proposition de Claude validée par Pascal (« oui je valide ta proposition »). Le tableau famille par famille reste une première proposition, à affiner par une mission ; l'idée de T comme garde-fou n'est pas tranchée.
2026-11-28 · Claude (orchestrateur) · brief · contrainte retenue par Pascal : le livre L'Empire des Forêts reste hors du dépôt public. Malentendu levé avant : « le livre est dans le dépôt » désignait le livre blanc, à écrire ici ; rien n'a été versé.
2026-11-28 · Claude (orchestrateur) · brief · six autres contraintes (langue, terminologie, preuve, temps des verbes, formats, pas d'échéance) proposées par Claude, validées par Pascal (« Oui je valide »). Toutes les rubriques du brief sont remplies ; il est rendu à Pascal pour relecture avant tout lancement du contradicteur.
2026-11-28 · Claude (orchestrateur) · brief · brief relu par Pascal : « Oui je valide ». Lancement du contradicteur sur docs/brief.md.
2026-11-28 · contradicteur · brief · six critiques rendues : autorité code/livre blanc circulaire et sans vérificateur ni version épinglée ; dividende par hectare contraire à la théorie relative de la monnaie (manuscrit Bultot §3.2, §3.3, §3.7) ; MiCA et « livre blanc » non traités ; TAR/TSL sans scénario de référence ni NDP minimal (Label Bas Carbone, arrêté du 5/09/2025) ; S, P, E à sortir des jetons ; premier vote de GFG non prévu. Non vérifié par lui : articles de MiCA, règlement (UE) 2024/3012, cadre IAPB, licence Ğ1. À arbitrer par Pascal, une question à la fois.
2026-11-28 · Claude (orchestrateur) · brief · critique du contradicteur rendue à Pascal, classée, sans l'adoucir. Les références juridiques citées par le contradicteur n'ont pas été recontrôlées par l'orchestrateur.
2026-11-28 · Claude (orchestrateur) · brief · parole de Pascal sur la critique 2 du contradicteur (dividende par hectare), recopiée mot pour mot : « Je m'appuie sur le fait que nous sommes dans un monde fini, donc la surface forestière est finie. » Non encore reportée au brief. La question sur la critique 1 (partage d'autorité code / livre blanc) reste sans réponse de Pascal.
2026-11-28 · Claude (orchestrateur) · brief · parole de Pascal, recopiée mot pour mot : « Le taux de création tient si on considère qu'un arbre a une espérance de vie de 1000 ans sauf cas extrême non ? Pour le reste je te laisse me faire des propositions ». Calcul fait par Claude avec la formule du manuscrit Bultot §3.7, c = (ev/2)^(2/ev) − 1 : 9,66 % par an pour 80 ans, 1,25 % par an pour 1000 ans.
2026-11-28 · Claude (orchestrateur) · brief · parole de Pascal, recopiée mot pour mot : « L'hectare de forêt meurt si la forêt ne peut plus y pousser, montée des eaux par exemple. Que proposes tu ? ». Elle corrige l'objection de Claude « un hectare ne meurt pas ».
2026-11-28 · Claude (orchestrateur) · brief · critique 2 : « l'hectare de forêt est un membre » (entrée, sortie, solde affecté au massif, taux unique et fixe confié à une étude comparant deux durées) — proposition de Claude d'après les paroles de Pascal, retenue par lui (« Oui je retiens ta proposition »). Reporté à docs/brief.md, rubrique des arbitrages.
2026-11-28 · Claude (orchestrateur) · brief · critique 2 : JOURNAL est nommée « monnaie du vivant », inspirée de la théorie relative de la monnaie, et non « monnaie libre » au sens de Laborde ; l'écart (membres non humains) est dit. Proposition de Claude retenue par Pascal (« Je retiens ta proposition »). Corrige le brief de mission sur ce mot.
2026-11-28 · Claude (orchestrateur) · brief · critique 2 : pas de plafond de parts par titulaire ; un hectare inscrit une seule fois ; dépense du compte verrouillée au massif et publiée. Proposition de Claude validée par Pascal (« Je valide »).
2026-11-28 · Claude (orchestrateur) · brief · critique 2 : le responsable légal de la forêt (propriétaire ou gestionnaire désigné) engage la dépense du compte ; usages admis votés par GFG ; dépenses publiées et contestables par une chambre. Proposition de Claude retenue par Pascal (« Oui »). La critique 2 est entièrement arbitrée.
2026-11-28 · Claude (orchestrateur) · brief · critique 1 : partage d'autorité validé par Pascal (« Oui je valide ») — le code nemeton fait foi pour la mesure, à une version citée ; le livre blanc fait foi pour la monnaie et la gouvernance ; l'orchestrateur revérifie à chaque version du paquet ; l'annexe des écarts liste les incohérences internes des dépôts.
2026-11-28 · Claude (orchestrateur) · brief · critique 3 : sous-titre « Document de référence de la méthode Néméton », le mot « livre blanc » retiré du document publié ; avertissement MiCA en tête ; section « cadre réglementaire » avec qualification des jetons à instruire par un juriste. Proposition de Claude validée par Pascal (« Je valide »). Source vérifiée : AMF, « Émission / admission de crypto-actifs » (notification 20 jours ouvrables avant publication).
