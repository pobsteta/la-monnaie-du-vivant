# Mission 006 — la section 3, « Mesurer : la méthode Néméton »

> Fiche remplie par l'orchestrateur avant de confier la mission. Une mission = une phrase = une branche = une PR.

## Mission

**En une phrase (quoi, et pourquoi) :** Écrire la section 3 du document, qui décrit comment Néméton mesure la forêt (les douze familles du paquet `nemeton` à la version citée, le renvoi aux indicateurs, le niveau de précision et la confiance, la normalisation, les sources de données, VIVREENFORET et son acrostiche), pour que celui qui construit Néméton y trouve une méthode qui dit exactement ce que fait le code, et rien de plus.

**Fichier :** `livre/03-mesurer-la-methode-nemeton.md` (créé par la mission 005, réduit à son titre).

**Redite par l'agent** (rédacteur, 01/12/2026) : écrire la section 3, qui décrit comment Néméton mesure la forêt d'après le paquet `nemeton` à l'étiquette citée — les douze familles, avec leur vocation et ce qu'elles mesurent, les principes de normalisation, le niveau de précision et la confiance, les sources de données et VIVREENFORET — pour qu'elle tienne dans le temps et qu'un constructeur qui ouvre le paquet n'y trouve aucune phrase que le code contredit.

## Les trois questions (règle de staffing)

| Question | Réponse | Conséquence |
|---|---|---|
| Peut-il redire la mission en une phrase, avec son but ? | oui | — |
| Sait-il comment faire ? (sources, conventions nommées ci-dessous) | oui | Le contenu est borné par la spécification §3, ligne 3 ; la forme par l'ADR 0002 ; la version par l'ADR 0003 |
| A-t-il les moyens ? (outils, données d'essai, tests) | oui, sous condition | Le registre porte douze entrées du paquet ; si une source manque, il ne l'ajoute pas lui-même : il la demande, l'acquéreur l'ouvre |

**Temps de la main :** donner — l'agent rend d'abord son plan : les sous-titres, ce que chaque partie affirme et sur quelle source, ce qu'il renvoie au code au lieu de le recopier.

**Degré de la main :** le chef tranche.

## Ma réponse d'abord

> « Qu'elle tienne dans le temps »
>
> — Pascal, le 1er décembre 2026, avant le plan de l'agent. Pascal a demandé des formulations (« Fais moi une proposition ») ; l'orchestrateur en a donné trois, de sens différents ; Pascal a retenu la troisième (« La 3eme proposition »).
>
> Ce que cela fait regarder d'abord : ce qui survivrait à dix versions du paquet — les douze familles, leur sens, les principes de précision et de normalisation — et rien qui dépende d'un indicateur du moment. Prix dit à Pascal : une section plus abstraite, où celui qui construit Néméton trouve le cadre mais pas le détail d'aujourd'hui.

## L'Homme

- **Agent :** `dev`, en rédacteur
- **Modèle :** opus
- **Ce qui ne lui est pas demandé :** décrire JOURNAL, TAR, TSL ou GFG (sections 4 et 5) ; rattacher une famille à un jeton ; lister ou commenter les incohérences des dépôts (annexe C) ; corriger quoi que ce soit dans `nemeton` ; fixer une valeur de paramètre (critère 3).

## Harnais

- **Peut (périmètre) :** `livre/03-mesurer-la-methode-nemeton.md` ; `outils/exceptions.json`, seulement pour déclarer une exception que le texte exige, chacune dite dans le rendu pour que Pascal la relise.
- **Câblé (ne peut pas) :** le contrôle des demandes de fusion lance la commande du livre : une forme fautive rend la PR rouge. Le reste est tenu à la main par l'orchestrateur : pas d'écriture sur `main`, journal en ajout seul.
- **Ne doit pas (écrit) :**
  - écrire au présent ce qui n'existe pas dans le paquet à l'étiquette citée ;
  - recopier ce que le code sait dire lui-même (la liste des indicateurs, leurs formules) : il y renvoie, par une citation (parole de Pascal : « à terme seules les familles comptent, car les indicateurs qui les constituent vont évoluer ») ;
  - nommer une famille autrement que par le champ `name_fr` du code ;
  - attribuer à Pascal ce qu'il n'a pas dit ou validé ;
  - toucher à `livre/sources.json`, à `livre/nemeton-reference.json`, au script, à ses cas ou à `outils/termes.json` ;
  - recopier du livre plus qu'une courte citation par renvoi.
- **Sources autorisées :** le paquet `pobsteta/nemeton` à l'étiquette de `livre/nemeton-reference.json` (aujourd'hui `v2026.11.49`), par les entrées `nemeton-…` du registre ; le livre, ch. 17 §5, pour VIVREENFORET et l'acrostiche (texte fourni par l'orchestrateur, hors dépôt) ; les décisions de Pascal du registre (`pascal-…`) ; `docs/brief.md`, `docs/spec.md`, `docs/adr/0002-…md`, `docs/adr/0003-…md`, l'en-tête de `outils/verifier.py`.

## Journal

- **Ce que l'agent inscrit :** une ligne par rendu et par aller-retour, proposée à l'orchestrateur pour `pilotage/journal.md`.

## Valeur provisoire (chiffre, réglage)

- **Valeur provisoire :** le plafond de deux `— *transition*` par section (ADR 0002, point 6).
- **Mesurée par :** le nombre de transitions que cette section, la plus longue du premier cycle, demande vraiment.
- **Gel :** au bilan du premier cycle ; Pascal juge.

## Dépend de / rouge attendu jusqu'à

001, 003, 004, 005 (fusionnées). Aucun rouge attendu.

## Tests

- **Comment saura-t-on que c'est juste :**
  - la commande du livre rend 0 (critères 1, 2 et 5, pour la forme) ;
  - critère 4 : le relecteur rouvre le paquet à l'étiquette citée et vérifie, fichier en main, les douze familles, leurs noms, le décompte d'indicateurs et chaque nombre que la section avance ;
  - critères 6 et 8 : le relecteur vérifie que le présent n'est employé que pour ce qui existe, et que rien n'est attribué à Pascal sans source ;
  - le relecteur lit le rendu (Pandoc), pas le seul texte source (limites connues du script).

## Terrain

- **Échantillon que Pascal vérifiera :** la section lue en entier par Pascal, qui a écrit le paquet : il dit si c'est bien sa méthode, et marque ce qui est faux, flou ou de trop.

## Qui veille, qui tranche

- **Relecteur :** `relecteur`, puis Pascal.
- **Critère d'arrêt de la relecture :** 3 allers-retours ; au-delà, la décision remonte à Pascal.
- **Point de suivi :** au plan de l'agent, à son rendu, puis après la relecture.
- **Qui tranche :** Pascal.

## Comment saura-t-on que ça marche ?

Quelqu'un qui construit Néméton lit la section, ouvre le paquet à la version citée, et ne trouve aucune phrase que le code contredit.
