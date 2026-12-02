# Mission 008 — la section 2, « La boussole »

> Fiche remplie par l'orchestrateur avant de confier la mission. Une mission = une phrase = une branche = une PR.

## Mission

**En une phrase (quoi, et pourquoi) :** Écrire la section 2 du document, qui dit ce qui oriente tout le reste (Produire, Protéger, Partager, et les trois principes : tout rendre visible sans croire que tout se chiffre ; ne pas commencer par le jeton ; ne substituer la gouvernance ni au propriétaire ni au droit), pour que les sections sur la mesure, la rémunération et la gouvernance aient une règle à laquelle se tenir.

**Fichier :** `livre/02-la-boussole.md` (créé par la mission 005, réduit à son titre).

**Redite par l'agent :** à remplir à son plan.

## Les trois questions (règle de staffing)

| Question | Réponse | Conséquence |
|---|---|---|
| Peut-il redire la mission en une phrase, avec son but ? | à vérifier à son plan | — |
| Sait-il comment faire ? (sources, conventions nommées ci-dessous) | oui | Le fond est borné par les décisions de Pascal au registre et par le livre, ch. 16 et 17 ; la forme par l'ADR 0002 |
| A-t-il les moyens ? (outils, données d'essai, tests) | oui, sous condition | Le livre est hors dépôt : l'orchestrateur fournit à l'agent les chapitres 16 et 17 dans sa session, hors de la copie de travail |

**Temps de la main :** donner — l'agent rend d'abord son plan : ce que la section affirme, sur quelle source, avec quel état, et les courtes citations du livre qu'il compte reprendre.

**Degré de la main :** le chef tranche.

## Ma réponse d'abord

> « Qu'on y lise les règles que tout le reste doit tenir. »
>
> — Pascal, le 2 décembre 2026, avant le plan de l'agent. L'orchestrateur a donné trois formulations de sens différents ; Pascal a retenu la deuxième (« 2 »).
>
> Ce que cela fait regarder d'abord : chaque principe est-il une règle nette, que les sections sur JOURNAL, TAR, TSL et GFG pourront respecter et citer ? Prix dit à Pascal : une section courte et sèche, qui laisse le « pourquoi » au livre.

## L'Homme

- **Agent :** `dev`, en rédacteur
- **Modèle :** sonnet (équipe validée le 29/11/2026)
- **Ce qui ne lui est pas demandé :** décrire les douze familles (section 3) ; décrire JOURNAL, TAR, TSL ou GFG (sections 4 et 5) ; résumer le livre ; ajouter un principe que Pascal n'a pas décidé.

## Harnais

- **Peut (périmètre) :** `livre/02-la-boussole.md`.
- **Câblé (ne peut pas) :** le contrôle des demandes de fusion lance la commande du livre. Le reste est tenu à la main par l'orchestrateur.
- **Ne doit pas (écrit) :**
  - copier le livre dans le dépôt : seulement de courtes citations, chacune avec chapitre, section et ISBN par la clé `livre` ;
  - attribuer à Pascal une formule qui n'est ni dans le livre ni dans une décision du registre ;
  - présenter au présent JOURNAL, TAR, TSL, GFG ou toute blockchain : ce sont des projets ;
  - donner à un principe l'état « existe » s'il n'est que décidé : les cinq définitions de Pascal (journal l. 210) s'appliquent ;
  - toucher à `livre/sources.json` (une source manquante se demande), au script, à ses cas, à `outils/termes.json`, à `outils/exceptions.json`.
- **Sources autorisées :** le livre, ch. 16 et 17 (fourni hors dépôt) ; les décisions du registre `pascal-2026-11-28-ppp`, `pascal-2026-11-25-tout-rendre-visible`, `pascal-2026-11-29-pas-de-jeton-d-abord`, `pascal-2026-11-29-gouvernance-ni-proprietaire-ni-droit`, `pascal-2026-11-28-hors-perimetre`, `pascal-2026-11-28-seules-les-familles-comptent` ; `docs/brief.md` ; `docs/spec.md` ; `livre/00-avertissement.md` et `livre/03-mesurer-la-methode-nemeton.md` pour s'accorder avec ce qui est écrit.

## Journal

- **Ce que l'agent inscrit :** une ligne par rendu et par aller-retour, proposée à l'orchestrateur pour `pilotage/journal.md`.

## Valeur provisoire (chiffre, réglage)

- **Valeur provisoire :** aucune.

## Dépend de / rouge attendu jusqu'à

001, 003, 005 (fusionnées). Aucun rouge attendu.

## Tests

- **Comment saura-t-on que c'est juste :**
  - la commande du livre rend 0 ;
  - le relecteur, qui n'a pas vu le travail, rouvre chaque source : chaque citation du livre à son chapitre, mot pour mot ; chaque décision au registre puis au journal ou au brief ;
  - il vérifie qu'aucune phrase ne dit plus que sa source, et qu'aucun projet n'est au présent ;
  - il vérifie l'accord avec les sections 0 et 3 (mêmes mots pour les mêmes choses).

## Terrain

- **Échantillon que Pascal vérifiera :** les trois principes, lus par Pascal comme l'auteur du livre : il dit s'il y reconnaît sa pensée, et rien de plus qu'elle.

## Qui veille, qui tranche

- **Relecteur :** `relecteur`, puis Pascal.
- **Critère d'arrêt de la relecture :** 3 allers-retours ; au-delà, la décision remonte à Pascal.
- **Point de suivi :** au plan de l'agent, à son rendu, puis après la relecture.
- **Qui tranche :** Pascal.

## Comment saura-t-on que ça marche ?

Un lecteur des sections 4 et 5 qui doute d'un choix peut revenir à la section 2 et y trouver le principe qui le fonde, avec sa source.
