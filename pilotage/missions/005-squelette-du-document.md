# Mission 005 — le squelette du document

> Fiche remplie par l'orchestrateur avant de confier la mission. Une mission = une phrase = une branche = une PR.

## Mission

**En une phrase (quoi, et pourquoi) :** Créer dans `livre/` un fichier par section et par annexe du plan de la spécification, chacun réduit à son titre et à ce que la règle exige pour passer la vérification, pour que les rédacteurs des sections sachent où écrire et que la commande de vérification ait enfin un document à vérifier.

**Redite par l'agent** (archiviste, 30/11/2026) : créer dans `livre/` un fichier `.md` par section et par annexe du plan de la spécification §3, chacun réduit à son titre, pour que les rédacteurs des missions 006 à 008 trouvent leur fichier sans rien demander ; les 16 fichiers passent `python3 outils/verifier.py`, et le contrôle des PR lance la commande du livre sans condition.

## Les trois questions (règle de staffing)

| Question | Réponse | Conséquence |
|---|---|---|
| Peut-il redire la mission en une phrase, avec son but ? | oui | — |
| Sait-il comment faire ? (sources, conventions nommées ci-dessous) | oui | Le plan est dans `docs/spec.md` §3 ; la forme dans l'ADR 0002 et son complément |
| A-t-il les moyens ? (outils, données d'essai, tests) | oui | `python3 outils/verifier.py` dit si le squelette est conforme |

**Temps de la main :** donner — l'agent rend d'abord son plan : la liste des fichiers et de leurs noms, et ce que contient un fichier vide de texte.

**Degré de la main :** le chef tranche.

## Ma réponse d'abord

> « Que le rédacteur sache où écrire sans rien demander »
>
> — Pascal, le 30 novembre 2026, avant le plan de l'agent. Pascal a demandé des formulations (« Propose ») ; l'orchestrateur en a donné trois, de sens différents ; Pascal a retenu la deuxième (« La 2ème solution »).
>
> Ce que cela fait regarder d'abord : les noms et l'ordre des fichiers, vus par quelqu'un qui n'a pas suivi les échanges. Prix dit à Pascal : un peu de liberté sur les noms par rapport au plan, pour qu'ils parlent d'eux-mêmes.

## L'Homme

- **Agent :** `archiviste`
- **Modèle :** sonnet
- **Ce qui ne lui est pas demandé :** écrire le contenu d'une section ; affirmer quoi que ce soit sur Néméton, JOURNAL, TAR, TSL ou GFG ; changer le plan de la spécification.

## Harnais

- **Peut (périmètre) :** les fichiers `.md` de `livre/` ; `.github/workflows/verification.yml`, pour y retirer la seule condition marquée « provisoire, à retirer à la mission 005 ».
- **Câblé (ne peut pas) :** rien n'est câblé dans cette session. L'orchestrateur tient à la main : pas d'écriture sur `main`, pas de « terminé » sans vérification verte, journal en ajout seul.
- **Ne doit pas (écrit) :** toucher à `livre/sources.json`, à `livre/nemeton-reference.json`, au script, à ses cas ou à ses listes ; écrire une phrase qui affirme ; déclarer une exception.
- **Sources autorisées :** `docs/spec.md` §3 (plan et annexes), `docs/brief.md` (titre et sous-titre), `docs/adr/0002-…md`, l'en-tête de `outils/verifier.py` (refus et limites).

## Journal

- **Ce que l'agent inscrit :** une ligne par rendu et par aller-retour, proposée à l'orchestrateur pour `pilotage/journal.md`.

## Valeur provisoire (chiffre, réglage)

- **Valeur provisoire :** aucune.

## Dépend de / rouge attendu jusqu'à

003 (fusionnée). La commande `.claude/test-command` rend 2 jusqu'à cette mission : elle se termine quand elle rend 0 sur `livre/`.

## Tests

- **Comment saura-t-on que c'est juste :** `python3 outils/verifier.py` rend 0 et « forme vérifiée, fond non vérifié » ; le contrôle des demandes de fusion lance la commande du livre sans condition et reste vert ; chaque section et chaque annexe du plan de la spécification a son fichier, et aucun fichier n'est hors du plan.

## Terrain

- **Échantillon que Pascal vérifiera :** la liste des fichiers, lue en une minute : Pascal dit s'il retrouve son plan, dans l'ordre, sous des noms qu'il comprend.

## Qui veille, qui tranche

- **Relecteur :** `relecteur`, puis Pascal.
- **Critère d'arrêt de la relecture :** 3 allers-retours ; au-delà, la décision remonte à Pascal.
- **Point de suivi :** au plan de l'agent, à son rendu, puis après la relecture.
- **Qui tranche :** Pascal.

## Comment saura-t-on que ça marche ?

Les rédacteurs des missions 006, 007 et 008 ouvrent chacun leur fichier sans demander où écrire, et la vérification passe dès leur première phrase correctement marquée.
