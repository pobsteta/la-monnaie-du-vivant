# Mission 016 — la section 5, « Gouverner : GFG »

> Fiche remplie par l'orchestrateur avant de confier la mission. Une mission = une phrase = une branche = une PR.

## Mission

**En une phrase (quoi, et pourquoi) :** Écrire la section 5 du document, qui dit ce que sera GFG, la gouvernance du projet : les trois chambres HUM, FOR et EXP, la règle de vote, la casquette annoncée, le collège scientifique, l'amorçage par le porteur, et ce que GFG ne décide pas, pour que celui qui siégera dans une chambre sache ce qu'elle décide, comment, et ce qui reste à trancher.

**Fichier :** `livre/05-gouverner-gfg.md` (créé par la mission 005, réduit à son titre).

**Redite par l'agent :** Écrire la section 5, qui dit au futur ce que sera GFG (trois chambres, casquette annoncée, règle de vote, ce qu'elle votera, collège scientifique, amorçage, ce qu'elle ne décidera pas) d'après les seules décisions de Pascal et le livre (ch. 18 §3.3, ch. 20), chaque silence écrit « à trancher par Pascal », pour qu'un futur membre d'une chambre sache où il siégerait, sur quoi et comment il voterait, et ce qui reste ouvert.

## Les trois questions (règle de staffing)

| Question | Réponse | Conséquence |
|---|---|---|
| Peut-il redire la mission en une phrase, avec son but ? | oui, à vérifier à sa redite | — |
| Sait-il comment faire ? | oui | Le fond est borné par les sources autorisées ci-dessous ; la forme par l'ADR 0002 ; les mots par le glossaire |
| A-t-il les moyens ? | oui, sous condition | Le livre est hors dépôt : l'orchestrateur fournit la reconnaissance de caractères des ch. 18 et 20 hors de la copie de travail ; elle peut contenir des fautes de lecture |

**Temps de la main :** donner — par décision de l'orchestrateur prise par délégation de Pascal (journal l. 356), l'agent rend son plan avec son texte : la liste de ce que les sources ne disent pas, et de ce qu'il a écrit « à trancher par Pascal ».

**Degré de la main :** le chef tranche.

## Ma réponse d'abord

> Non donnée. Elle est réservée à Pascal ; il a remis à l'orchestrateur, le 3 décembre 2026, « toutes les décisions nécessaires pour finir d'écrire le livre » (journal l. 352) sans la donner. L'agent suit la fiche.

## L'Homme

- **Agent :** `dev`, en rédacteur
- **Modèle :** opus
- **Ce qui ne lui est pas demandé :** décrire JOURNAL, TAR ou TSL au-delà de ce que GFG en décide ; dresser le tableau complet des paramètres (annexe D) ; dire le statut juridique de GFG (section 7) ; décrire la blockchain (section 6).

## Harnais

- **Peut (périmètre) :** `livre/05-gouverner-gfg.md` ; `livre/sources.json` pour y ajouter, à la forme des entrées voisines, une source qui manque (décision du journal l. 356) ; une ligne en fin de `pilotage/journal.md`.
- **Câblé (ne peut pas) :** le contrôle des demandes de fusion lance la commande du livre. Le reste est tenu à la main par l'orchestrateur.
- **Ne doit pas (écrit) :**
  - présenter au présent JOURNAL, TAR, TSL, GFG, GroundForest ou une blockchain : ce sont des projets ; futur ou tournure nominale ;
  - écrire un chiffre pour un paramètre ouvert : le document dit qui décide, quand, et dans quelle plage si elle est connue ;
  - prêter à Pascal, au livre ou à une source ce qu'ils n'écrivent pas ; exposer de sa propre connaissance ;
  - combler un silence des sources : ce qui n'est pas tranché s'écrit « à trancher par Pascal », à l'état « ouvert » ;
  - employer un terme refusé (`outils/termes.json`) ; s'écarter des mots du glossaire ;
  - citer le livre ou le manuscrit de Bultot autrement que par de courtes citations, avec chapitre et section ;
  - toucher au script, à ses cas, à `outils/termes.json`, à `outils/exceptions.json`, aux autres fichiers de `livre/` (un écart constaté ailleurs se signale).
  - écrire « collège » pour une chambre (« collège » est réservé au collège scientifique) ; présenter GFG comme un jeton ; écrire que la gouvernance se substitue au propriétaire ou au droit.

- **Sources autorisées :** les décisions de Pascal au registre (`pascal-2026-11-28-gfg`, `pascal-2026-11-28-chambres`, `pascal-2026-11-28-regle-de-vote`, `pascal-2026-11-28-parametres-ouverts-et-amorcage`, `pascal-2026-11-29-gouvernance-ni-proprietaire-ni-droit`, `pascal-2026-11-28-comptes-de-foret`, `pascal-2026-11-28-taux-unique-et-fixe`, `pascal-2026-11-28-seuil-de-precision`, `pascal-2026-11-28-vocation-et-ouverture`, `pascal-2026-11-28-reserve-de-garantie`, `pascal-2026-12-02-boussole-sans-regle`, `pascal-2026-12-02-note-college-levee`, et celles qu'elles citent) ; `docs/brief.md` (critique 6) ; `docs/audit/L3-registre-decisions.md` (§0 et §0 bis) ; le livre, ch. 18 §3.3 et ch. 20 ; le glossaire et les sections écrites (2 et 4.1 surtout).

## Journal

- **Ce que l'agent inscrit :** une ligne par rendu et par aller-retour, en fin de `pilotage/journal.md`.

## Valeur provisoire (chiffre, réglage)

- **Valeur provisoire :** aucune.

## Dépend de / rouge attendu jusqu'à

014 (fusionnée). Aucun rouge attendu.

## Tests

- **Comment saura-t-on que c'est juste :**
  - la commande du livre rend 0, et les essais du script aussi ;
  - le relecteur, qui n'a pas vu le travail, rouvre chaque source et vérifie chaque citation mot pour mot ;
  - il vérifie qu'aucune phrase ne dit plus que sa source, qu'aucun projet n'est au présent, qu'aucun chiffre ouvert n'est fixé ;
  - il vérifie l'accord avec le glossaire et les sections écrites (mêmes mots pour les mêmes choses).

## Terrain

- **Échantillon que Pascal vérifiera :** la règle de vote ; le paragraphe sur la casquette annoncée ; ce que GFG ne décide pas (le taux, le nombre de parts, le droit du propriétaire).

## Qui veille, qui tranche

- **Relecteur :** `relecteur`, puis l'orchestrateur par délégation de Pascal ; Pascal à sa lecture d'ensemble.
- **Critère d'arrêt de la relecture :** 3 allers-retours ; au-delà, l'orchestrateur tranche par délégation et le dit.
- **Qui tranche :** l'orchestrateur dans la portée de la délégation ; Pascal pour tout le reste.

## Comment saura-t-on que ça marche ?

Un élu, un propriétaire ou un scientifique lit la section et sait dire dans quelle chambre il siégerait, ce que cette chambre déciderait, et ce qu'aucune chambre ne décidera.
