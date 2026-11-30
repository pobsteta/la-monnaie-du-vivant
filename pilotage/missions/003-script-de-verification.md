# Mission 003 — le script de vérification et sa commande

> Fiche remplie par l'orchestrateur avant de confier la mission. Une mission = une phrase = une branche = une PR.

## Mission

**En une phrase (quoi, et pourquoi) :** Écrire `outils/verifier.py`, la liste de termes `outils/termes.json` et la commande `.claude/test-command`, pour que la forme de chaque section soit vérifiée de la même façon par tous, avant toute relecture, et que personne ne prenne « forme vérifiée » pour « fond vérifié ».

**Redite par l'agent :** _à compléter par l'agent avant d'agir — s'il n'y arrive pas, il s'arrête._

## Les trois questions (règle de staffing)

| Question | Réponse | Conséquence |
|---|---|---|
| Peut-il redire la mission en une phrase, avec son but ? | oui | — |
| Sait-il comment faire ? (sources, conventions nommées ci-dessous) | oui | Tout est fixé par l'ADR 0002 et son complément n° 1 (sections A à I) ; rien n'est à inventer |
| A-t-il les moyens ? (outils, données d'essai, tests) | oui | 270 cas d'essai écrits à la main (mission 002) jugent le script ; Python 3, bibliothèque standard |

**Temps de la main :** donner — l'agent rend d'abord son plan (découpage du script, ordre dans lequel il fait passer les cas).

**Degré de la main :** le chef tranche.

## Ma réponse d'abord

> « Qu'il ne laisse rien passer »
>
> — Pascal, le 29 novembre 2026, avant le plan de l'agent. Pascal a demandé des formulations (« fais moi une proposition ») ; l'orchestrateur en a donné trois, de sens différents ; Pascal a retenu la première (« le 1ere proposition »).
>
> Ce que cela fait regarder d'abord : les 270 cas au vert sans qu'un seul ait été touché, puis la recherche d'un texte fautif que le script accepte. Prix dit à Pascal : un script sévère, qui refusera parfois un texte juste et demandera une exception.

## L'Homme

- **Agent :** `dev`
- **Modèle :** sonnet
- **Ce qui ne lui est pas demandé :** juger le fond d'un texte ; écrire ou corriger une section du document ; changer une règle de l'ADR.

## Harnais

- **Peut (périmètre) :** `outils/verifier.py`, `outils/termes.json`, `outils/exceptions.json` (liste vide), `.claude/test-command`, `outils/test_verifier_situations.py` (essais des situations que la mission 002 n'a pas couvertes et catalogue des textes fautifs trouvés au-delà des 270 cas ; ajouté le 29/11/2026 à la demande de l'agent), et un workflow `.github/workflows/verification.yml` qui lance les essais sur chaque PR.
- **Câblé (ne peut pas) :** rien n'est câblé dans cette session : le plugin `imperatrice` n'y est pas installé. L'orchestrateur tient à la main : pas d'écriture sur `main`, pas de « terminé » sans vérification verte, journal en ajout seul.
- **Ne doit pas (écrit) :** modifier un cas d'essai ou son attendu (`outils/essais/`, `outils/test_verifier.py`) : si le script et un cas se contredisent, ou si l'ADR laisse un flou, la question remonte à l'orchestrateur avec l'exemple ; utiliser une dépendance hors bibliothèque standard ; écrire dans `livre/`.
- **Sources autorisées :** `docs/adr/0002-…md`, `docs/spec.md` §6, `outils/essais/LISEZMOI.md` et les cas, `CLAUDE.md` (terminologie).

## Journal

- **Ce que l'agent inscrit :** une ligne par rendu et par aller-retour, proposée à l'orchestrateur pour `pilotage/journal.md` : ce qu'il a vu, ce qu'il a fait, ce qui permettrait de le défaire.

## Valeur provisoire (chiffre, réglage)

- **Valeur provisoire :** plafond de deux `— *transition*` par section (ADR 0002, point 6).
- **Mesurée par :** le nombre de transitions réellement écrites dans les sections du premier cycle.
- **Gel :** au bilan du premier cycle ; Pascal juge.

## Dépend de / rouge attendu jusqu'à

002 (fusionnée). Les 270 essais sont rouges jusqu'à cette mission : elle se termine quand ils sont tous verts. Rouge attendu qui demeure après elle : la commande `.claude/test-command` rend 2 (« aucun fichier .md ») tant que `livre/` n'a pas de section, c'est-à-dire jusqu'à la mission 005 ; d'ici là le contrôle des demandes de fusion lance les essais et affiche un avis (arrangement provisoire, à retirer à la mission 005).

## Tests

- **Comment saura-t-on que c'est juste :** `python3 -m unittest outils/test_verifier.py` : 277 essais verts, sans qu'un seul cas ait été touché. Les trois situations que la mission 002 n'a pas pu couvrir sont essayées ici : panne du script lui-même (code 2, jamais 1), appel sans argument, `outils/exceptions.json` absent.

## Terrain

- **Échantillon que Pascal vérifiera :** le script lancé sur un court texte que Pascal écrit lui-même, avec une faute de son choix : Pascal dit si le message lui permet de corriger sans aide.

## Qui veille, qui tranche

- **Relecteur :** `relecteur`, puis Pascal.
- **Critère d'arrêt de la relecture :** 3 allers-retours ; au-delà, la décision remonte à Pascal.
- **Point de suivi :** au plan de l'agent, à son rendu, puis après la relecture.
- **Qui tranche :** Pascal.

## Comment saura-t-on que ça marche ?

La mission 005 (squelette) puis les sections du premier cycle passent la commande de vérification sans que personne ait à expliquer un message du script.
