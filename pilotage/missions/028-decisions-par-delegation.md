# Mission 028 — porter dans le document les décisions prises par l'orchestrateur sur délégation de Pascal, et ses réponses 25 et 26

> Fiche remplie par l'orchestrateur avant de confier la mission. Une mission = une phrase = une branche = une PR.

## Mission

**En une phrase (quoi, et pourquoi) :** Écrire dans le document les réponses 25 et 26 de Pascal (journal l. 442 et 443) et les décisions que l'orchestrateur a prises le 5 décembre 2026 par délégation de Pascal (journal l. 444 à 489), chacune dans les mots du journal et sous le nom de qui l'a prise, pour que le document dise ce qui est décidé, par qui, et ce qui reste à Pascal.

**Fichier :** tous les fichiers de `livre/` que ces décisions touchent (sections 4.1, 4.2, 5, 6, 7, 8, résumé ; annexes A, B, D, E, F), et `livre/sources.json`.

**Redite par l'agent :** Écrire au futur, dans les mots du journal (l. 442 à 488), les réponses 25 et 26 de Pascal sous des clés `pascal-2026-12-05-…` et les 42 décisions que l'orchestrateur a prises par sa délégation du 5 décembre sous des clés `claude-2026-12-05-…`, à la place des paragraphes « ouvert » qu'elles ferment, avec leur coût, pour que le lecteur sache qui a décidé quoi et que l'annexe D ne garde que ce qui reste à Pascal ou au juriste (l. 489), la Ğ1 et les valeurs des paramètres.

## Les trois questions (règle de staffing)

| Question | Réponse | Conséquence |
|---|---|---|
| Peut-il redire la mission en une phrase, avec son but ? | oui, à vérifier à sa redite | — |
| Sait-il comment faire ? | oui | Le fond est borné par les sources autorisées ci-dessous ; la forme par l'ADR 0002 ; les mots par le glossaire |
| A-t-il les moyens ? | oui, sous condition | Chaque décision est au journal, mot pour mot, avec ce qu'elle coûte ; la mission 026 est la base de la branche |

**Temps de la main :** donner — comme pour les missions 015 à 024 (journal l. 356), l'agent rend son plan avec son texte : la liste de ce que les sources ne disent pas, et de ce qu'il a écrit « à trancher par Pascal ».

**Degré de la main :** le chef tranche.

## Ma réponse d'abord

> Non donnée : Pascal a remis les réponses à l'orchestrateur (journal l. 444). L'agent suit le journal mot pour mot.

## L'Homme

- **Agent :** `dev`, en rédacteur
- **Modèle :** opus
- **Ce qui ne lui est pas demandé :** trancher ce que le journal l. 489 laisse à Pascal ou au juriste ; écrire quoi que ce soit de la Ğ1 (mission 027) ; donner une valeur à un paramètre ; améliorer une formule.

## Harnais

- **Peut (périmètre) :** tous les fichiers de `livre/` que ces décisions touchent (sections 4.1, 4.2, 5, 6, 7, 8, résumé ; annexes A, B, D, E, F), et `livre/sources.json` ; `livre/sources.json` pour y ajouter, à la forme des entrées voisines, une source qui manque (décision du journal l. 356) ; une ligne en fin de `pilotage/journal.md`.
- **Câblé (ne peut pas) :** le contrôle des demandes de fusion lance la commande du livre. Le reste est tenu à la main par l'orchestrateur.
- **Ne doit pas (écrit) :**
  - présenter au présent JOURNAL, TAR, TSL, GFG, GroundForest ou une blockchain : ce sont des projets ; futur ou tournure nominale ;
  - écrire un chiffre pour un paramètre ouvert : le document dit qui décide, quand, et dans quelle plage si elle est connue ;
  - prêter à Pascal, au livre ou à une source ce qu'ils n'écrivent pas ; exposer de sa propre connaissance ;
  - combler un silence des sources : ce qui n'est pas tranché s'écrit « à trancher par Pascal », à l'état « ouvert » ;
  - employer un terme refusé (`outils/termes.json`) ; s'écarter des mots du glossaire ;
  - citer le livre ou le manuscrit de Bultot autrement que par de courtes citations, avec chapitre et section ;
  - toucher au script, à ses cas, à `outils/termes.json`, à `outils/exceptions.json`, aux autres fichiers de `livre/` (un écart constaté ailleurs se signale).
  - attribuer à Pascal une décision de l'orchestrateur : chaque décision des l. 445 à 488 porte au registre une clé `claude-2026-12-05-…` (forme de `claude-2026-12-03-ligne-neutralite-retiree`), dont la note dit qu'elle est prise par délégation de Pascal (l. 444) et n'est pas sa décision ; les réponses 25 et 26 portent des clés `pascal-2026-12-05-…` ;
  - changer un mot d'une formule du journal (mise au futur exceptée) ;
  - taire ce qu'une décision coûte ou ce qui n'est pas vérifié quand le journal le dit et que le lecteur en a besoin (incertitude du paquet non vérifiée ; T3 conditionnel ; cession fermée jusqu'à l'avis du juriste ; lecture du titre, du livre ou d'une parole de Pascal par l'orchestrateur) ;
  - laisser « à trancher par Pascal » ce qu'une décision ferme, ou fermer ce que la l. 489 laisse ouvert ;
  - laisser le lecteur croire que Pascal a lu ces décisions : une phrase, dans la section 0 ou en tête de l'annexe D (à l'endroit que la forme permet), dit que les décisions portant une clé `claude-…` ont été prises par l'orchestrateur sur délégation de Pascal du 5 décembre 2026 et attendent sa lecture.

- **Sources autorisées :** `pilotage/journal.md` l. 442 à 489 ; le registre ; le livre (ch. 19 et 20) et le paquet `nemeton` à `v2026.11.49` pour les citations déjà en place ; les sections écrites.

## Journal

- **Ce que l'agent inscrit :** une ligne par rendu et par aller-retour, en fin de `pilotage/journal.md`.

## Valeur provisoire (chiffre, réglage)

- **Valeur provisoire :** aucune.

## Dépend de / rouge attendu jusqu'à

026 (base de la branche). Aucun rouge attendu.

## Tests

- **Comment saura-t-on que c'est juste :**
  - la commande du livre rend 0, et les essais du script aussi ;
  - le relecteur, qui n'a pas vu le travail, rouvre chaque source et vérifie chaque citation mot pour mot ;
  - il vérifie qu'aucune phrase ne dit plus que sa source, qu'aucun projet n'est au présent, qu'aucun chiffre ouvert n'est fixé ;
  - il vérifie l'accord avec le glossaire et les sections écrites (mêmes mots pour les mêmes choses).

## Terrain

- **Échantillon que Pascal vérifiera :** la section 4.2 (réserve, garde-fous, cession), la section 5 (chambres, règle de vote, collège scientifique) et l'annexe D, qui ne doit plus porter que ce que la l. 489 laisse ouvert, la Ğ1 et les valeurs des paramètres.

## Qui veille, qui tranche

- **Relecteur :** `relecteur`, puis l'orchestrateur par délégation de Pascal ; Pascal à sa lecture d'ensemble.
- **Critère d'arrêt de la relecture :** 3 allers-retours ; au-delà, l'orchestrateur tranche par délégation et le dit.
- **Qui tranche :** l'orchestrateur dans la portée de la délégation ; Pascal pour tout le reste.

## Comment saura-t-on que ça marche ?

Un lecteur sait dire, pour chaque règle de TAR, TSL et GFG, si Pascal l'a décidée ou si l'orchestrateur l'a décidée par délégation, et retrouve à l'annexe D la courte liste de ce qui reste à Pascal.
