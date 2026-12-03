# Mission 021 — la section 8, « État d'avancement »

> Fiche remplie par l'orchestrateur avant de confier la mission. Une mission = une phrase = une branche = une PR.

## Mission

**En une phrase (quoi, et pourquoi) :** Écrire la section 8 du document, qui range en quatre listes ce qui existe, ce qui est spécifié, ce qui est projeté et ce qui est ouvert, d'après les seules sections et annexes écrites, pour que le lecteur voie d'un coup d'œil où en est Néméton sans relire tout le document.

**Fichier :** `livre/08-etat-d-avancement.md` (créé par la mission 005, réduit à son titre).

**Redite par l'agent :** Écrire la section 8, qui range en quatre tableaux ce qui existe, ce qui est spécifié, ce qui est projeté et ce qui est ouvert, chaque ligne reprenant l'état et la clé de sa section d'origine avec un lien, pour que le lecteur voie en deux minutes où en est Néméton ; les questions ouvertes restent à l'annexe D.

## Les trois questions (règle de staffing)

| Question | Réponse | Conséquence |
|---|---|---|
| Peut-il redire la mission en une phrase, avec son but ? | oui, à vérifier à sa redite | — |
| Sait-il comment faire ? | oui | Le fond est borné par les sources autorisées ci-dessous ; la forme par l'ADR 0002 ; les mots par le glossaire |
| A-t-il les moyens ? | oui, sous condition | Toutes les sections sources sont dans `main` ; la section ne s'appuie que sur elles et sur le registre |

**Temps de la main :** donner — par décision de l'orchestrateur prise par délégation de Pascal (journal l. 356), l'agent rend son plan avec son texte : la liste de ce que les sources ne disent pas, et de ce qu'il a écrit « à trancher par Pascal ».

**Degré de la main :** le chef tranche.

## Ma réponse d'abord

> Non donnée. Elle est réservée à Pascal ; il a remis à l'orchestrateur, le 3 décembre 2026, « toutes les décisions nécessaires pour finir d'écrire le livre » (journal l. 352) sans la donner. L'agent suit la fiche.

## L'Homme

- **Agent :** `dev`, en rédacteur
- **Modèle :** sonnet
- **Ce qui ne lui est pas demandé :** apporter un fait, une décision ou une date que les sections écrites ne portent pas ; dresser une feuille de route ou un calendrier (aucune source n'en donne) ; redire les questions ouvertes une par une (annexe D).

## Harnais

- **Peut (périmètre) :** `livre/08-etat-d-avancement.md` ; `livre/sources.json` pour y ajouter, à la forme des entrées voisines, une source qui manque (décision du journal l. 356) ; une ligne en fin de `pilotage/journal.md`.
- **Câblé (ne peut pas) :** le contrôle des demandes de fusion lance la commande du livre. Le reste est tenu à la main par l'orchestrateur.
- **Ne doit pas (écrit) :**
  - présenter au présent JOURNAL, TAR, TSL, GFG, GroundForest ou une blockchain : ce sont des projets ; futur ou tournure nominale ;
  - écrire un chiffre pour un paramètre ouvert : le document dit qui décide, quand, et dans quelle plage si elle est connue ;
  - prêter à Pascal, au livre ou à une source ce qu'ils n'écrivent pas ; exposer de sa propre connaissance ;
  - combler un silence des sources : ce qui n'est pas tranché s'écrit « à trancher par Pascal », à l'état « ouvert » ;
  - employer un terme refusé (`outils/termes.json`) ; s'écarter des mots du glossaire ;
  - citer le livre ou le manuscrit de Bultot autrement que par de courtes citations, avec chapitre et section ;
  - toucher au script, à ses cas, à `outils/termes.json`, à `outils/exceptions.json`, aux autres fichiers de `livre/` (un écart constaté ailleurs se signale).
  - changer l'état qu'une section donne à une chose : la section 8 reprend l'état et la clé de la section d'origine, avec un lien vers elle ;
  - écrire « en cours » comme un état : les états sont ceux de l'ADR 0002 ; ce que la spécification appelle « en cours » se dit par l'état de la section d'origine ;
  - dater autrement que par la version citée du paquet (`v2026.11.49`) et la date des décisions.

- **Sources autorisées :** toutes les sections et annexes de `livre/` déjà écrites, et les clés qu'elles citent ; `docs/audit/L1-inventaire-corpus.md` pour ce qui existe (clé `texte-audit-l1-inventaire`) ; l'ADR 0002 et `pascal-2026-12-01-definition-des-etats` pour le sens des états.

## Journal

- **Ce que l'agent inscrit :** une ligne par rendu et par aller-retour, en fin de `pilotage/journal.md`.

## Valeur provisoire (chiffre, réglage)

- **Valeur provisoire :** aucune.

## Dépend de / rouge attendu jusqu'à

014 à 020 (fusionnées). Aucun rouge attendu.

## Tests

- **Comment saura-t-on que c'est juste :**
  - la commande du livre rend 0, et les essais du script aussi ;
  - le relecteur, qui n'a pas vu le travail, rouvre chaque source et vérifie chaque citation mot pour mot ;
  - il vérifie qu'aucune phrase ne dit plus que sa source, qu'aucun projet n'est au présent, qu'aucun chiffre ouvert n'est fixé ;
  - il vérifie l'accord avec le glossaire et les sections écrites (mêmes mots pour les mêmes choses).

## Terrain

- **Échantillon que Pascal vérifiera :** la liste « ce qui existe » et la liste « ce qui est projeté ».

## Qui veille, qui tranche

- **Relecteur :** `relecteur`, puis l'orchestrateur par délégation de Pascal ; Pascal à sa lecture d'ensemble.
- **Critère d'arrêt de la relecture :** 3 allers-retours ; au-delà, l'orchestrateur tranche par délégation et le dit.
- **Qui tranche :** l'orchestrateur dans la portée de la délégation ; Pascal pour tout le reste.

## Comment saura-t-on que ça marche ?

Un financeur lit la section en deux minutes et sait dire ce qu'il peut voir fonctionner aujourd'hui, ce qui est décidé sans être fait, et ce qui n'est pas décidé.
