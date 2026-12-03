# Mission 018 — la section 6, « Architecture »

> Fiche remplie par l'orchestrateur avant de confier la mission. Une mission = une phrase = une branche = une PR.

## Mission

**En une phrase (quoi, et pourquoi) :** Écrire la section 6 du document, qui dit de quoi l'ensemble est fait : la plateforme Néméton, qui existe et mesure ; GroundForest, système distinct et projeté, qu'elle alimentera ; ce qui irait sur une blockchain et ce qui n'y irait pas ; le précédent du sommier, pour que celui qui construira GroundForest sache où passe la frontière entre ce qui existe et ce qui est à faire.

**Fichier :** `livre/06-architecture.md` (créé par la mission 005, réduit à son titre).

**Redite par l'agent :** Écrire la section 6, qui sépare ce qui existe (le paquet `nemeton`, la plateforme Néméton sur l'attestation de Pascal, le sommier de `sommieR` et son refus de la blockchain) de ce qui est décidé sans être fait (GroundForest alimenté par la plateforme, le périmètre de la blockchain) et de ce qui reste ouvert (nature de la plateforme, export, chaîne, sommier de la décision), pour que celui qui construira GroundForest sache ce qu'il peut utiliser, ce qu'il aura à construire et ce que Pascal doit encore trancher.

## Les trois questions (règle de staffing)

| Question | Réponse | Conséquence |
|---|---|---|
| Peut-il redire la mission en une phrase, avec son but ? | oui, à vérifier à sa redite | — |
| Sait-il comment faire ? | oui | Le fond est borné par les sources autorisées ci-dessous ; la forme par l'ADR 0002 ; les mots par le glossaire |
| A-t-il les moyens ? | oui, sous condition | Le dépôt `nemetonplateforme` n'a pas été lu par l'orchestrateur : l'existence de la plateforme tient à l'attestation de Pascal (`pascal-2026-12-02-plateforme-nemeton-existe`) et à l'inventaire de l'audit ; le dépôt `sommieR` se lit par l'inventaire L1 et, s'il est public, à sa source |

**Temps de la main :** donner — par décision de l'orchestrateur prise par délégation de Pascal (journal l. 356), l'agent rend son plan avec son texte : la liste de ce que les sources ne disent pas, et de ce qu'il a écrit « à trancher par Pascal ».

**Degré de la main :** le chef tranche.

## Ma réponse d'abord

> Non donnée. Elle est réservée à Pascal ; il a remis à l'orchestrateur, le 3 décembre 2026, « toutes les décisions nécessaires pour finir d'écrire le livre » (journal l. 352) sans la donner. L'agent suit la fiche.

## L'Homme

- **Agent :** `dev`, en rédacteur
- **Modèle :** opus
- **Ce qui ne lui est pas demandé :** choisir une chaîne ; décrire un schéma technique que personne n'a décidé ; redire les sections 3, 4 et 5 ; dresser l'état d'avancement (section 8).

## Harnais

- **Peut (périmètre) :** `livre/06-architecture.md` ; `livre/sources.json` pour y ajouter, à la forme des entrées voisines, une source qui manque (décision du journal l. 356) ; une ligne en fin de `pilotage/journal.md`.
- **Câblé (ne peut pas) :** le contrôle des demandes de fusion lance la commande du livre. Le reste est tenu à la main par l'orchestrateur.
- **Ne doit pas (écrit) :**
  - présenter au présent JOURNAL, TAR, TSL, GFG, GroundForest ou une blockchain : ce sont des projets ; futur ou tournure nominale ;
  - écrire un chiffre pour un paramètre ouvert : le document dit qui décide, quand, et dans quelle plage si elle est connue ;
  - prêter à Pascal, au livre ou à une source ce qu'ils n'écrivent pas ; exposer de sa propre connaissance ;
  - combler un silence des sources : ce qui n'est pas tranché s'écrit « à trancher par Pascal », à l'état « ouvert » ;
  - employer un terme refusé (`outils/termes.json`) ; s'écarter des mots du glossaire ;
  - citer le livre ou le manuscrit de Bultot autrement que par de courtes citations, avec chapitre et section ;
  - toucher au script, à ses cas, à `outils/termes.json`, à `outils/exceptions.json`, aux autres fichiers de `livre/` (un écart constaté ailleurs se signale).
  - reprendre de l'audit L4 un élément que le registre des décisions (L3 §0 et §0 bis) contredit : L4 est antérieur à la lecture du livre, L3 prime.

- **Sources autorisées :** les décisions de Pascal au registre (`pascal-2026-11-28-groundforest`, `pascal-2026-11-28-blockchain`, `pascal-2026-12-02-plateforme-nemeton-existe`, `pascal-2026-12-02-nemeton-methode-entiere`, `pascal-2026-11-28-autorite-code-document`, `pascal-2026-11-28-ce-qui-fait-foi`, `pascal-2026-11-28-hors-perimetre`, et celles qu'elles citent) ; `docs/audit/L3-registre-decisions.md` (Q3, Q16, C5, P11 ; §0 et §0 bis priment) ; `docs/audit/L4-architecture-consolidee.md` et `L1-inventaire-corpus.md` pour ce qui existe ; le paquet `nemeton` à `v2026.11.49` ; le livre, ch. 18 ; le glossaire (« sommier » y est « à trancher par Pascal ») et les sections écrites.

## Journal

- **Ce que l'agent inscrit :** une ligne par rendu et par aller-retour, en fin de `pilotage/journal.md`.

## Valeur provisoire (chiffre, réglage)

- **Valeur provisoire :** aucune.

## Dépend de / rouge attendu jusqu'à

015 et 016. Aucun rouge attendu.

## Tests

- **Comment saura-t-on que c'est juste :**
  - la commande du livre rend 0, et les essais du script aussi ;
  - le relecteur, qui n'a pas vu le travail, rouvre chaque source et vérifie chaque citation mot pour mot ;
  - il vérifie qu'aucune phrase ne dit plus que sa source, qu'aucun projet n'est au présent, qu'aucun chiffre ouvert n'est fixé ;
  - il vérifie l'accord avec le glossaire et les sections écrites (mêmes mots pour les mêmes choses).

## Terrain

- **Échantillon que Pascal vérifiera :** le paragraphe sur la frontière entre la plateforme Néméton et GroundForest ; ce qui irait sur une blockchain.

## Qui veille, qui tranche

- **Relecteur :** `relecteur`, puis l'orchestrateur par délégation de Pascal ; Pascal à sa lecture d'ensemble.
- **Critère d'arrêt de la relecture :** 3 allers-retours ; au-delà, l'orchestrateur tranche par délégation et le dit.
- **Qui tranche :** l'orchestrateur dans la portée de la délégation ; Pascal pour tout le reste.

## Comment saura-t-on que ça marche ?

Un développeur lit la section et sait dire ce qu'il peut utiliser aujourd'hui, ce qu'il aurait à construire, et quelles décisions d'architecture restent à prendre.
