# Mission 024 — les suites des relectures : accorder les sections déjà fusionnées

> Fiche remplie par l'orchestrateur avant de confier la mission. Une mission = une phrase = une branche = une PR.

## Mission

**En une phrase (quoi, et pourquoi) :** Corriger dans les fichiers déjà fusionnés les écarts que les relectures des missions 014 à 020 ont relevés sans pouvoir les corriger (section 0, section 4.2, section 7, glossaire, annexe C), pour que le document ne se contredise pas d'une section à l'autre.

**Fichier :** `livre/00-avertissement.md`, `livre/04-2-remunerer-tar-et-tsl.md`, `livre/07-cadre-reglementaire.md`, `livre/annexe-a-glossaire.md`, `livre/annexe-c-incoherences-des-depots.md` (créé par la mission 005, réduit à son titre).

**Redite par l'agent :** Corriger, après vérification à leur source, les seuls écarts listés par l'orchestrateur (A à F) dans la section 0, la section 4.2, la section 7, le glossaire et l'annexe C, pour que ces fichiers disent la même chose que les sections et annexes écrites depuis, sans rien trancher à la place de Pascal.

## Les trois questions (règle de staffing)

| Question | Réponse | Conséquence |
|---|---|---|
| Peut-il redire la mission en une phrase, avec son but ? | oui, à vérifier à sa redite | — |
| Sait-il comment faire ? | oui | Le fond est borné par les sources autorisées ci-dessous ; la forme par l'ADR 0002 ; les mots par le glossaire |
| A-t-il les moyens ? | oui, sous condition | La liste des écarts est donnée par l'orchestrateur dans sa consigne ; chacun se vérifie à sa source avant correction |

**Temps de la main :** donner — par décision de l'orchestrateur prise par délégation de Pascal (journal l. 356), l'agent rend son plan avec son texte : la liste de ce que les sources ne disent pas, et de ce qu'il a écrit « à trancher par Pascal ».

**Degré de la main :** le chef tranche.

## Ma réponse d'abord

> Non donnée. Elle est réservée à Pascal ; il a remis à l'orchestrateur, le 3 décembre 2026, « toutes les décisions nécessaires pour finir d'écrire le livre » (journal l. 352) sans la donner. L'agent suit la fiche.

## L'Homme

- **Agent :** `dev`, en rédacteur
- **Modèle :** opus
- **Ce qui ne lui est pas demandé :** récrire ce qui n'est pas dans la liste ; trancher un des termes « à trancher par Pascal » ; changer un état que Pascal a validé sans qu'une règle écrite (ADR 0002 et ses précisions) l'exige.

## Harnais

- **Peut (périmètre) :** `livre/00-avertissement.md`, `livre/04-2-remunerer-tar-et-tsl.md`, `livre/07-cadre-reglementaire.md`, `livre/annexe-a-glossaire.md`, `livre/annexe-c-incoherences-des-depots.md` ; `livre/sources.json` pour y ajouter, à la forme des entrées voisines, une source qui manque (décision du journal l. 356) ; une ligne en fin de `pilotage/journal.md`.
- **Câblé (ne peut pas) :** le contrôle des demandes de fusion lance la commande du livre. Le reste est tenu à la main par l'orchestrateur.
- **Ne doit pas (écrit) :**
  - présenter au présent JOURNAL, TAR, TSL, GFG, GroundForest ou une blockchain : ce sont des projets ; futur ou tournure nominale ;
  - écrire un chiffre pour un paramètre ouvert : le document dit qui décide, quand, et dans quelle plage si elle est connue ;
  - prêter à Pascal, au livre ou à une source ce qu'ils n'écrivent pas ; exposer de sa propre connaissance ;
  - combler un silence des sources : ce qui n'est pas tranché s'écrit « à trancher par Pascal », à l'état « ouvert » ;
  - employer un terme refusé (`outils/termes.json`) ; s'écarter des mots du glossaire ;
  - citer le livre ou le manuscrit de Bultot autrement que par de courtes citations, avec chapitre et section ;
  - toucher au script, à ses cas, à `outils/termes.json`, à `outils/exceptions.json`, aux autres fichiers de `livre/` (un écart constaté ailleurs se signale).
  - corriger au-delà de la liste : un écart nouveau se signale ;
  - retirer une phrase validée par Pascal sans dire laquelle dans le rendu.

- **Sources autorisées :** les fichiers de `livre/` ; l'ADR 0002 et ses précisions ; le registre ; le livre et le manuscrit de Bultot pour les citations à rétablir ; le paquet `nemeton` à `v2026.11.49`.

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

- **Échantillon que Pascal vérifiera :** la ligne « compte de forêt » du glossaire ; la section 0, là où elle dit ce qui est écrit et ce qui ne l'est pas.

## Qui veille, qui tranche

- **Relecteur :** `relecteur`, puis l'orchestrateur par délégation de Pascal ; Pascal à sa lecture d'ensemble.
- **Critère d'arrêt de la relecture :** 3 allers-retours ; au-delà, l'orchestrateur tranche par délégation et le dit.
- **Qui tranche :** l'orchestrateur dans la portée de la délégation ; Pascal pour tout le reste.

## Comment saura-t-on que ça marche ?

Un relecteur qui lit le document d'un bout à l'autre ne trouve plus deux endroits qui disent des choses différentes de la même chose.
