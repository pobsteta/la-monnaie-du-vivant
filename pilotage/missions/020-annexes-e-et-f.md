# Mission 020 — les annexes E et F : correspondance avec les cadres existants, et état d'ouverture à l'émission

> Fiche remplie par l'orchestrateur avant de confier la mission. Une mission = une phrase = une branche = une PR.

## Mission

**En une phrase (quoi, et pourquoi) :** Écrire l'annexe E, qui met en face de chaque mécanisme de TAR et TSL son équivalent dans les cadres existants (Label Bas Carbone, paiements pour services environnementaux, cadres de crédits biodiversité) avec leurs sources vérifiées, et l'annexe F, qui donne pour chacune des douze familles, à la version citée du paquet, si elle serait ouverte à l'émission et pourquoi, pour que le lecteur situe TAR et TSL parmi ce qui existe et voie ce que la mesure d'aujourd'hui permettrait.

**Fichier :** `livre/annexe-e-correspondance-tar-tsl.md` et `livre/annexe-f-ouverture-a-l-emission.md` (créé par la mission 005, réduit à son titre).

**Redite par l'agent :** écrire deux annexes qui constatent sans juger : l'annexe E met en face des mécanismes de TAR et TSL, dits avec les mots de la section 4.2, ce qu'écrivent le Label Bas Carbone, les paiements pour services environnementaux et les crédits « nature », lus à leur source et écrits « non vérifié » quand ils n'ont pas pu l'être ; l'annexe F donne, famille par famille à l'étiquette `v2026.11.49`, l'état d'ouverture à l'émission que le brief décide (S, P, E non ouvertes, T en garde-fou), ce que le paquet écrit des indicateurs, et « à trancher par Pascal, puis vote de GFG » pour le reste ; pour que le lecteur situe TAR et TSL parmi ce qui existe et sache quelles familles ne donneraient aujourd'hui aucun jeton, et pourquoi. (archiviste, 03/12/2026)

## Les trois questions (règle de staffing)

| Question | Réponse | Conséquence |
|---|---|---|
| Peut-il redire la mission en une phrase, avec son but ? | oui, à vérifier à sa redite | — |
| Sait-il comment faire ? | oui | Le fond est borné par les sources autorisées ci-dessous ; la forme par l'ADR 0002 ; les mots par le glossaire |
| A-t-il les moyens ? | oui, sous condition | Les référentiels des cadres existants sont à acquérir à leur source officielle par l'agent, avec WebFetch ; un texte qu'il n'a pas pu ouvrir n'est pas cité comme lu, et la case s'écrit « non vérifié » |

**Temps de la main :** donner — par décision de l'orchestrateur prise par délégation de Pascal (journal l. 356), l'agent rend son plan avec son texte : la liste de ce que les sources ne disent pas, et de ce qu'il a écrit « à trancher par Pascal ».

**Degré de la main :** le chef tranche.

## Ma réponse d'abord

> Non donnée. Elle est réservée à Pascal ; il a remis à l'orchestrateur, le 3 décembre 2026, « toutes les décisions nécessaires pour finir d'écrire le livre » (journal l. 352) sans la donner. L'agent suit la fiche.

## L'Homme

- **Agent :** `archiviste`
- **Modèle :** opus
- **Ce qui ne lui est pas demandé :** juger un cadre existant ; dire que TAR ou TSL fait mieux ; décider de l'ouverture d'une famille que le brief ne tranche pas ; redire la section 4.2.

## Harnais

- **Peut (périmètre) :** `livre/annexe-e-correspondance-tar-tsl.md` et `livre/annexe-f-ouverture-a-l-emission.md` ; `livre/sources.json` pour y ajouter, à la forme des entrées voisines, une source qui manque (décision du journal l. 356) ; une ligne en fin de `pilotage/journal.md`.
- **Câblé (ne peut pas) :** le contrôle des demandes de fusion lance la commande du livre. Le reste est tenu à la main par l'orchestrateur.
- **Ne doit pas (écrit) :**
  - présenter au présent JOURNAL, TAR, TSL, GFG, GroundForest ou une blockchain : ce sont des projets ; futur ou tournure nominale ;
  - écrire un chiffre pour un paramètre ouvert : le document dit qui décide, quand, et dans quelle plage si elle est connue ;
  - prêter à Pascal, au livre ou à une source ce qu'ils n'écrivent pas ; exposer de sa propre connaissance ;
  - combler un silence des sources : ce qui n'est pas tranché s'écrit « à trancher par Pascal », à l'état « ouvert » ;
  - employer un terme refusé (`outils/termes.json`) ; s'écarter des mots du glossaire ;
  - citer le livre ou le manuscrit de Bultot autrement que par de courtes citations, avec chapitre et section ;
  - toucher au script, à ses cas, à `outils/termes.json`, à `outils/exceptions.json`, aux autres fichiers de `livre/` (un écart constaté ailleurs se signale).
  - annexe E : citer un article ou une règle d'un cadre sans l'avoir ouvert à sa source ; les articles du Label Bas Carbone cités au brief n'ont pas été recontrôlés : les rouvrir ou les écrire « non vérifié » ;
  - annexe F : aller au-delà de l'état que le brief donne (critique 5 : S, P et E non ouvertes, T en garde-fou) ; pour les autres familles, écrire ce que le critère décidé et les indicateurs du paquet à la version citée permettent de constater, et « à trancher par Pascal » puis vote de GFG pour le reste ; l'état est daté et vaut pour la version citée.

- **Sources autorisées :** `docs/brief.md` (critiques 4 et 5) ; les décisions `pascal-2026-11-28-vocation-et-ouverture`, `pascal-2026-12-01-vocations-des-familles`, `pascal-2026-11-28-seules-les-familles-comptent`, `pascal-2026-11-28-profil-de-reference`, `pascal-2026-11-28-seuil-de-precision`, `pascal-2026-11-28-reserve-de-garantie`, `pascal-2026-11-29-jetons-de-progres` ; la section 4.2 (mission 015) et la section 3 ; le paquet `nemeton` à `v2026.11.49` ; le livre, ch. 19 ; les référentiels officiels à leur source.

## Journal

- **Ce que l'agent inscrit :** une ligne par rendu et par aller-retour, en fin de `pilotage/journal.md`.

## Valeur provisoire (chiffre, réglage)

- **Valeur provisoire :** aucune.

## Dépend de / rouge attendu jusqu'à

015 (section 4.2 fusionnée). Aucun rouge attendu.

## Tests

- **Comment saura-t-on que c'est juste :**
  - la commande du livre rend 0, et les essais du script aussi ;
  - le relecteur, qui n'a pas vu le travail, rouvre chaque source et vérifie chaque citation mot pour mot ;
  - il vérifie qu'aucune phrase ne dit plus que sa source, qu'aucun projet n'est au présent, qu'aucun chiffre ouvert n'est fixé ;
  - il vérifie l'accord avec le glossaire et les sections écrites (mêmes mots pour les mêmes choses).

## Terrain

- **Échantillon que Pascal vérifiera :** annexe E : la ligne du profil de référence et celle de la réserve ; annexe F : les lignes S, P, E et T.

## Qui veille, qui tranche

- **Relecteur :** `relecteur`, puis l'orchestrateur par délégation de Pascal ; Pascal à sa lecture d'ensemble.
- **Critère d'arrêt de la relecture :** 3 allers-retours ; au-delà, l'orchestrateur tranche par délégation et le dit.
- **Qui tranche :** l'orchestrateur dans la portée de la délégation ; Pascal pour tout le reste.

## Comment saura-t-on que ça marche ?

Quelqu'un qui connaît le Label Bas Carbone retrouve dans l'annexe E ce qui lui répond dans TAR et TSL, source à l'appui ; un forestier lit l'annexe F et sait quelles familles, aujourd'hui, ne donneraient lieu à aucun jeton, et pourquoi.
