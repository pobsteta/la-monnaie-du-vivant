# Mission 022 — l'annexe D, questions ouvertes et tableau des paramètres

> Fiche remplie par l'orchestrateur avant de confier la mission. Une mission = une phrase = une branche = une PR.

## Mission

**En une phrase (quoi, et pourquoi) :** Écrire l'annexe D du document, qui réunit en un seul endroit toutes les questions que les sections laissent « à trancher par Pascal », rangées par section, et le tableau des paramètres ouverts (qui décide, quand, plage), pour que Pascal et GFG aient la liste complète de ce qui reste à décider.

**Fichier :** `livre/annexe-d-questions-ouvertes.md` (créé par la mission 005, réduit à son titre).

**Redite par l'agent :** Écrire l'annexe D en relevant, par un script hors dépôt, chaque paragraphe, élément de liste ou ligne de tableau à l'état « ouvert » et chaque « à trancher par Pascal » des sections et annexes écrites, pour que Pascal et GFG aient en un seul endroit, section par section, la liste complète de ce qui reste à décider, suivie du tableau des six paramètres du brief (qui décide, quand, plage).

## Les trois questions (règle de staffing)

| Question | Réponse | Conséquence |
|---|---|---|
| Peut-il redire la mission en une phrase, avec son but ? | oui, à vérifier à sa redite | — |
| Sait-il comment faire ? | oui | Le fond est borné par les sources autorisées ci-dessous ; la forme par l'ADR 0002 ; les mots par le glossaire |
| A-t-il les moyens ? | oui, sous condition | Toutes les sections sources sont dans `main` |

**Temps de la main :** donner — par décision de l'orchestrateur prise par délégation de Pascal (journal l. 356), l'agent rend son plan avec son texte : la liste de ce que les sources ne disent pas, et de ce qu'il a écrit « à trancher par Pascal ».

**Degré de la main :** le chef tranche.

## Ma réponse d'abord

> Non donnée. Elle est réservée à Pascal ; il a remis à l'orchestrateur, le 3 décembre 2026, « toutes les décisions nécessaires pour finir d'écrire le livre » (journal l. 352) sans la donner. L'agent suit la fiche.

## L'Homme

- **Agent :** `archiviste`
- **Modèle :** sonnet
- **Ce qui ne lui est pas demandé :** répondre à une question ; en ajouter une que les sections ne posent pas ; proposer une valeur ; classer les questions par importance (aucune source ne le fait).

## Harnais

- **Peut (périmètre) :** `livre/annexe-d-questions-ouvertes.md` ; `livre/sources.json` pour y ajouter, à la forme des entrées voisines, une source qui manque (décision du journal l. 356) ; une ligne en fin de `pilotage/journal.md`.
- **Câblé (ne peut pas) :** le contrôle des demandes de fusion lance la commande du livre. Le reste est tenu à la main par l'orchestrateur.
- **Ne doit pas (écrit) :**
  - présenter au présent JOURNAL, TAR, TSL, GFG, GroundForest ou une blockchain : ce sont des projets ; futur ou tournure nominale ;
  - écrire un chiffre pour un paramètre ouvert : le document dit qui décide, quand, et dans quelle plage si elle est connue ;
  - prêter à Pascal, au livre ou à une source ce qu'ils n'écrivent pas ; exposer de sa propre connaissance ;
  - combler un silence des sources : ce qui n'est pas tranché s'écrit « à trancher par Pascal », à l'état « ouvert » ;
  - employer un terme refusé (`outils/termes.json`) ; s'écarter des mots du glossaire ;
  - citer le livre ou le manuscrit de Bultot autrement que par de courtes citations, avec chapitre et section ;
  - toucher au script, à ses cas, à `outils/termes.json`, à `outils/exceptions.json`, aux autres fichiers de `livre/` (un écart constaté ailleurs se signale).
  - oublier une question : l'annexe se construit en relevant chaque « à trancher par Pascal » et chaque paragraphe à l'état « ouvert » de tous les fichiers de `livre/`, par un script hors dépôt, et le décompte par fichier est rendu à l'orchestrateur ;
  - reformuler une question au point d'en changer le sens : les mots de la section d'origine, raccourcis si besoin, avec un lien vers elle et la clé qu'elle cite ;
  - écrire dans le tableau des paramètres autre chose que le tableau du brief (critique 6, l. 120-129) : six paramètres, qui décide, quand, plage ; les bornes du taux sous la forme validée par Pascal (`pascal-2026-12-03-bornes-du-taux`).

- **Sources autorisées :** toutes les sections et annexes de `livre/` déjà écrites et les clés qu'elles citent ; `docs/brief.md`, critique 6 ; `pascal-2026-11-28-parametres-ouverts-et-amorcage`, `pascal-2026-12-03-bornes-du-taux` ; le glossaire pour les dix termes « à trancher par Pascal ».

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

- **Échantillon que Pascal vérifiera :** le tableau des paramètres ; et, pour une section au choix de Pascal, la liste de ses questions comparée à la section.

## Qui veille, qui tranche

- **Relecteur :** `relecteur`, puis l'orchestrateur par délégation de Pascal ; Pascal à sa lecture d'ensemble.
- **Critère d'arrêt de la relecture :** 3 allers-retours ; au-delà, l'orchestrateur tranche par délégation et le dit.
- **Qui tranche :** l'orchestrateur dans la portée de la délégation ; Pascal pour tout le reste.

## Comment saura-t-on que ça marche ?

Pascal ouvre l'annexe et peut répondre aux questions une par une, sans rouvrir les sections pour savoir ce qui lui est demandé.
