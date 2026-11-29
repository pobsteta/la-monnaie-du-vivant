# ADR 0002 — Marqueurs de source et de statut, et commande de vérification

- **Date :** 2026-11-29
- **Statut :** proposée
- **Proposée par :** Claude (orchestrateur)
- **Tranchée par :** Pascal

## La décision en une phrase

Chaque paragraphe et chaque ligne de tableau du document se termine par un marqueur en clair, `[statut | clé, clé]`, dont les clés renvoient à un registre unique des sources, `livre/sources.yml` ; un script Python sans dépendance vérifie le tout.

## Contexte

Le brief impose que « chaque affirmation renvoie à une source […] et porte un statut » ([`brief.md`](../brief.md), contraintes), et la spécification en fait les critères d'acceptation 1 à 5, « vérifiables par la commande de vérification du dépôt » ([`spec.md`](../spec.md) §6). Rien ne peut être rédigé ni relu tant que la forme du marqueur n'est pas fixée : c'est pourquoi la décision se prend maintenant.

Options envisagées :

| Option | Forme | Pour | Contre |
|---|---|---|---|
| A | Marqueur en clair en fin de paragraphe : `[développé \| nemeton-ndp]`, clés définies dans `livre/sources.yml` | Lisible sur GitHub, dans un éditeur et dans le PDF ; aucun outil imposé ; vérifiable par un script court | Alourdit la lecture ; oblige à couper un paragraphe qui mêle deux statuts |
| B | Notes de bas de page Markdown pour les sources, statut annoncé une fois par section | Lecture fluide ; forme habituelle | Le statut par section est trop grossier : une section mêle existant et projeté ; vérification difficile |
| C | Blocs balisés propres à un outil (par exemple les `:::` de Pandoc ou Quarto) | Rendu soigné (couleurs par statut) | Illisible sur GitHub ; lie le texte à l'outil du PDF, qui n'est pas encore choisi (ADR 0001) |
| D | Aucun marqueur dans le texte ; un tableau séparé « affirmation, source, statut » | Texte nu | Deux endroits à tenir d'accord : contraire à « un lien plutôt qu'une copie » |
| E (la plus étrange) | Une affirmation par ligne, numérotée, comme un texte de loi | Vérification parfaite | Illisible pour les lecteurs du brief |

Proposition : l'option A, avec ces règles.

1. **Grain** : le paragraphe et la ligne de tableau. Un paragraphe qui mêle deux statuts est coupé en deux.
2. **Statuts**, ceux du brief de mission : `développé`, `spécifié`, `décidé`, `à arbitrer`, `abandonné`.
3. **Registre** `livre/sources.yml` : une entrée par source, avec une clé, un type (`dépôt`, `livre`, `décision`, `texte`), et la référence : dépôt, commit et chemin ; chapitre, section, ISBN et courte citation ; date et ligne du journal ; titre, éditeur et lien.
4. **Exemptions** : titres, section 0, section 1 (résumé), glossaire. Un paragraphe de transition porte `[—]`.
5. **Vérification** : `outils/verifier.py`, Python 3, bibliothèque standard seule. Il contrôle la présence des marqueurs, l'existence des clés, la terminologie imposée, les liens internes. `.claude/test-command` contient `python3 outils/verifier.py`.
6. **Dans le PDF**, le marqueur reste visible tel quel ; l'habiller sera l'affaire de l'ADR 0001.

## Le crible FRANCE

| Lettre | Question | Réponse (une ligne) | Ce que ça coûte | Prêts à payer ? |
|---|---|---|---|---|
| **F**rugale | La solution la plus simple qui tienne ? Réparable avec les moyens du bord ? | Du texte brut et un script d'une centaine de lignes, lisibles sans outil | Un marqueur visible à chaque paragraphe | À trancher par Pascal |
| **R**esponsable | Qui fait quoi ? | Le rédacteur pose le marqueur, le script contrôle sa forme, le relecteur contrôle que la source dit bien ce qu'on lui fait dire, Pascal valide | Le script ne vérifie pas le fond : une source mal citée passe | À trancher par Pascal |
| **A**nticiper | Et si l'imprévu arrive ? | Un changement d'outil pour le PDF ne touche pas au texte ; un successeur lit les marqueurs sans documentation | Dépendance à Python 3 pour la vérification seule | À trancher par Pascal |
| **N**ovateur | Toutes les idées écoutées ? | Cinq options, dont le texte numéroté ligne à ligne | — | — |
| **C**oût | Que coûte la décision à l'ensemble ? | Un registre à tenir ; des paragraphes plus courts | Temps de rédaction plus long ; confort de lecture moindre pour le financeur | À trancher par Pascal |
| **É**cologique | Que réutilise-t-on, qui pourra réutiliser ? | Les cinq statuts du brief de mission ; le registre est réutilisable par l'audit et par les dépôts voisins | — | — |

## Valeurs sacrifiées

- **Le confort de lecture**, au profit de la preuve : le premier lecteur du brief est celui qui construit Néméton, pas celui qu'il faut séduire.
- **La finesse** : le grain est le paragraphe, pas la phrase. « Chaque affirmation » du brief est tenu à la maille du paragraphe.

## Sources

- [`docs/brief.md`](../brief.md), rubriques « Contraintes connues » et « Bénéficiaires ».
- [`docs/spec.md`](../spec.md), §6 (critères d'acceptation) et §8 (ADR à instruire).
- Brief de mission de novembre 2026, §5.1 (définition des cinq statuts), repris dans [`CLAUDE.md`](../../CLAUDE.md).

## Question de contrôle

Cette décision tient-elle nos six valeurs, et que sommes-nous prêts à payer pour cela ?
