# Mission 023 — la section 1, « Résumé »

> Fiche remplie par l'orchestrateur avant de confier la mission. Une mission = une phrase = une branche = une PR.

## Mission

**En une phrase (quoi, et pourquoi) :** Écrire la section 1 du document, le résumé, écrit en dernier : en une page, ce qu'est la méthode Néméton, ce qui existe (la mesure VIVREENFORET), ce qui est en projet (JOURNAL, TAR, TSL, GFG, GroundForest) et ce qui reste à décider, pour que le lecteur pressé sache ce qu'est ce document et où aller lire.

**Fichier :** `livre/01-resume.md` (créé par la mission 005, réduit à son titre).

**Redite par l'agent :** Écrire en une page, sans rien ajouter aux sections, ce qu'est ce document et ce qu'il n'est pas, ce qui existe (la mesure du paquet `nemeton` à la version citée), ce qui est décidé ou voulu pour plus tard (JOURNAL, TAR, TSL, GFG, GroundForest, au futur), que rien n'est qualifié ni émis, et où lire l'état d'avancement et les questions ouvertes, sans marqueur (ADR 0002, point 6), la langue portant l'état (présent pour ce qui existe, futur pour les projets, « à trancher par Pascal » pour ce qui est ouvert) et chaque paragraphe renvoyant par un lien à la section qui le fonde, pour que le lecteur pressé sache ce qu'est ce document et où aller lire.

## Les trois questions (règle de staffing)

| Question | Réponse | Conséquence |
|---|---|---|
| Peut-il redire la mission en une phrase, avec son but ? | oui, à vérifier à sa redite | — |
| Sait-il comment faire ? | oui | Le fond est borné par les sources autorisées ci-dessous ; la forme par l'ADR 0002 ; les mots par le glossaire |
| A-t-il les moyens ? | oui, sous condition | Toutes les autres sections sont dans `main` |

**Temps de la main :** donner — par décision de l'orchestrateur prise par délégation de Pascal (journal l. 356), l'agent rend son plan avec son texte : la liste de ce que les sources ne disent pas, et de ce qu'il a écrit « à trancher par Pascal ».

**Degré de la main :** le chef tranche.

## Ma réponse d'abord

> Non donnée. Elle est réservée à Pascal ; il a remis à l'orchestrateur, le 3 décembre 2026, « toutes les décisions nécessaires pour finir d'écrire le livre » (journal l. 352) sans la donner. L'agent suit la fiche.

## L'Homme

- **Agent :** `dev`, en rédacteur
- **Modèle :** opus
- **Ce qui ne lui est pas demandé :** apporter quoi que ce soit que les sections ne portent pas ; promettre ; vendre ; dater un lancement.

## Harnais

- **Peut (périmètre) :** `livre/01-resume.md` ; `livre/sources.json` pour y ajouter, à la forme des entrées voisines, une source qui manque (décision du journal l. 356) ; une ligne en fin de `pilotage/journal.md`.
- **Câblé (ne peut pas) :** le contrôle des demandes de fusion lance la commande du livre. Le reste est tenu à la main par l'orchestrateur.
- **Ne doit pas (écrit) :**
  - présenter au présent JOURNAL, TAR, TSL, GFG, GroundForest ou une blockchain : ce sont des projets ; futur ou tournure nominale ;
  - écrire un chiffre pour un paramètre ouvert : le document dit qui décide, quand, et dans quelle plage si elle est connue ;
  - prêter à Pascal, au livre ou à une source ce qu'ils n'écrivent pas ; exposer de sa propre connaissance ;
  - combler un silence des sources : ce qui n'est pas tranché s'écrit « à trancher par Pascal », à l'état « ouvert » ;
  - employer un terme refusé (`outils/termes.json`) ; s'écarter des mots du glossaire ;
  - citer le livre ou le manuscrit de Bultot autrement que par de courtes citations, avec chapitre et section ;
  - toucher au script, à ses cas, à `outils/termes.json`, à `outils/exceptions.json`, aux autres fichiers de `livre/` (un écart constaté ailleurs se signale).
  - dépasser 600 mots hors marqueurs ;
  - écrire une phrase qui ne renvoie pas à la section qui la fonde (le résumé n'a pas de marqueur : ADR 0002, point 6) ;
  - employer « la monnaie du vivant » sans que son sens soit clair (glossaire).

- **Sources autorisées :** toutes les sections et annexes de `livre/` ; les clés qu'elles citent ; `pascal-2026-11-28-en-une-phrase` ; `docs/brief.md` (« Ce que fait La monnaie du vivant »).

## Journal

- **Ce que l'agent inscrit :** une ligne par rendu et par aller-retour, en fin de `pilotage/journal.md`.

## Valeur provisoire (chiffre, réglage)

- **Valeur provisoire :** aucune.

## Dépend de / rouge attendu jusqu'à

021, 022 et 024. Aucun rouge attendu.

## Tests

- **Comment saura-t-on que c'est juste :**
  - la commande du livre rend 0, et les essais du script aussi ;
  - le relecteur, qui n'a pas vu le travail, rouvre chaque source et vérifie chaque citation mot pour mot ;
  - il vérifie qu'aucune phrase ne dit plus que sa source, qu'aucun projet n'est au présent, qu'aucun chiffre ouvert n'est fixé ;
  - il vérifie l'accord avec le glossaire et les sections écrites (mêmes mots pour les mêmes choses).

## Terrain

- **Échantillon que Pascal vérifiera :** le résumé entier.

## Qui veille, qui tranche

- **Relecteur :** `relecteur`, puis l'orchestrateur par délégation de Pascal ; Pascal à sa lecture d'ensemble.
- **Critère d'arrêt de la relecture :** 3 allers-retours ; au-delà, l'orchestrateur tranche par délégation et le dit.
- **Qui tranche :** l'orchestrateur dans la portée de la délégation ; Pascal pour tout le reste.

## Comment saura-t-on que ça marche ?

Quelqu'un qui ne lit que cette page sait dire ce qui existe, ce qui est en projet, et que rien n'est offert ni émis.
