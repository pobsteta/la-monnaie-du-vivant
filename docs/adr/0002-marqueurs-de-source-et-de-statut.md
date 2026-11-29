# ADR 0002 — Marqueurs d'état et de source, et commande de vérification

- **Date :** 2026-11-29
- **Statut :** acceptée par Pascal le 2026-11-29 (version 2, après la critique du contradicteur et la correction de Pascal du même jour)
- **Proposée par :** Claude (orchestrateur)
- **Tranchée par :** Pascal

## La décision en une phrase

Chaque paragraphe du document se termine par son **état** suivi de ses **sources** en syntaxe de citation Pandoc, les sources étant décrites dans un registre unique au format CSL JSON ; un script Python sans dépendance en vérifie la forme, et seulement la forme.

## Contexte

Le brief impose que chaque affirmation renvoie à une source et porte un statut ([`brief.md`](../brief.md), contraintes), et la spécification en fait des critères d'acceptation ([`spec.md`](../spec.md) §6). Rien ne peut être rédigé ni relu tant que la forme du marqueur n'est pas fixée.

Une première version de cette ADR proposait un marqueur `[statut | clé]` et un registre YAML. Le contradicteur l'a critiquée le 29/11/2026 (voir `pilotage/journal.md`) : le mot « décidé » confondait plusieurs choses ; la barre verticale cassait les tableaux (testé avec Pandoc 3.1.3) ; la syntaxe de citation de Pandoc n'avait pas été examinée ; le script ne couvrait pas ce que la spécification lui prêtait ; la recherche de termes interdits donnait des faux positifs ; Python ne lit pas le YAML sans bibliothèque. Cette version 2 intègre ces six points.

Options envisagées :

| Option | Forme | Pour | Contre |
|---|---|---|---|
| A | Marqueur maison `[statut \| clé]`, registre YAML | Court | Casse les tableaux ; réinvente la citation ; registre illisible par Python seul |
| B | Notes de bas de page pour les sources, état annoncé une fois par section | Lecture fluide | L'état par section est trop grossier ; vérification difficile |
| C | Blocs balisés propres à un outil | Rendu soigné | Illisible sur GitHub ; lie le texte à l'outil du PDF |
| D | Tableau séparé « affirmation, source, état » | Texte nu | Deux endroits à tenir d'accord |
| E | Une affirmation par ligne, numérotée | Vérification parfaite | Illisible |
| **F** | **État en clair, puis citations Pandoc avec localisateur ; registre CSL JSON** | Convention existante ; lisible en texte brut ; chapitre et section à chaque renvoi ; JSON lu par Python seul | Marqueur visible à chaque paragraphe ; rendu soigné seulement avec un outil qui comprend les citations |

Proposition : l'option F, avec ces règles.

1. **Deux informations distinctes.**
   - **L'état** dit où en est la chose : `existe`, `spécifié`, `projeté`, `ouvert`, `abandonné`. Il remplace les cinq statuts du brief de mission de novembre 2026.
   - **L'autorité** dit d'où vient l'affirmation ; elle se lit dans la source citée : le code, le livre, une décision de Pascal datée, un texte extérieur. Une décision est toujours celle de Pascal, qu'elle ait été proposée par Claude ou non : on ne le précise pas. Claude n'apparaît comme autorité que s'il a décidé par délégation de Pascal (parole de Pascal du 29/11/2026).
2. **Forme dans un paragraphe** : en fin de paragraphe, un tiret, l'état en italique, puis les citations. Exemple : `— *projeté* [@livre, ch. 19 §3.2, « on ne rémunère jamais la dégradation » ; @pascal-2026-11-28-reserve]`.
3. **Forme dans un tableau** : une dernière colonne « État et sources », sans barre verticale dans la cellule.
4. **Grain** : le paragraphe et la ligne de tableau. Un paragraphe qui mêle deux états est coupé en deux.
5. **Registre** `livre/sources.json`, au format CSL JSON, une entrée par source. Convention de clés : `nemeton-…` pour le code (avec dépôt, commit et chemin), `livre` pour *L'Empire des Forêts* (avec ISBN ; chapitre, section et courte citation sont donnés à chaque renvoi), `pascal-AAAA-MM-JJ-sujet` pour une décision de Pascal (avec le renvoi au brief ou au journal), `claude-AAAA-MM-JJ-sujet` pour une décision prise par délégation, `texte-…` pour un texte extérieur (titre, éditeur, lien, date de consultation).
6. **Aucune exemption de section.** La section 0, qui porte les affirmations juridiques, est sourcée comme les autres. Seuls les titres et le résumé (section 1) n'ont pas de marqueur. Un paragraphe de transition porte `— *transition*` ; le script les compte et refuse plus de deux par section.
7. **Terminologie** : la recherche des termes interdits s'appuie sur une liste d'exceptions explicite (`outils/exceptions.json` : fichier, expression, nombre d'occurrences attendu), relue par Pascal. Elle permet d'écrire « livre blanc » dans l'avertissement et « monnaie libre » pour dire que JOURNAL n'en est pas une.
8. **Vérification** : `outils/verifier.py`, Python 3, bibliothèque standard seule ; `.claude/test-command` contient `python3 outils/verifier.py`. Le script couvre les critères 1, 2 et 5 de la spécification : présence et forme des marqueurs, existence des clés, terminologie, liens internes. Il affiche en fin d'exécution : « forme vérifiée, fond non vérifié ». Le critère 4 (concordance avec le paquet `nemeton`) relève de l'ADR 0003 ; les critères 3, 6, 7 et 8 relèvent du relecteur. La spécification est corrigée en ce sens.

## Le crible FRANCE

| Lettre | Question | Réponse (une ligne) | Ce que ça coûte | Prêts à payer ? |
|---|---|---|---|---|
| **F**rugale | La solution la plus simple qui tienne ? | Du texte brut, une convention de citation qui existe, un script court | Un marqueur visible à chaque paragraphe | Oui (Pascal, 29/11/2026) |
| **R**esponsable | Qui fait quoi ? | Le rédacteur pose le marqueur ; le script contrôle la forme ; le relecteur contrôle que la source dit bien ce qu'on lui fait dire ; Pascal valide | Une source mal citée passe le script : le fond reste à la charge du relecteur | Oui (Pascal, 29/11/2026) |
| **A**nticiper | Et si l'imprévu arrive ? | Le texte reste lisible sans outil ; le registre est dans un format normalisé | Sans outil qui comprend les citations, le lecteur voit les clés brutes | Oui (Pascal, 29/11/2026) |
| **N**ovateur | Toutes les idées écoutées ? | Six options, dont la convention existante que la première version avait ignorée | Une version de l'ADR à refaire | Payé |
| **C**oût | Que coûte la décision à l'ensemble ? | Un registre à tenir, des paragraphes plus courts | Rédaction plus lente ; lecture moins confortable pour le financeur et pour le membre d'une chambre, qui ne cherchent pas la preuve à chaque ligne | Oui (Pascal, 29/11/2026) |
| **É**cologique | Que réutilise-t-on, qui pourra réutiliser ? | La syntaxe de citation de Pandoc et le format CSL JSON ; le registre est réutilisable par les dépôts voisins | Le vocabulaire d'états s'écarte de celui de l'audit du 28/11/2026, qui ne sera pas réutilisable tel quel | Oui (Pascal, 29/11/2026) |

## Valeurs sacrifiées

- **Le confort de lecture**, au profit de la preuve : le premier lecteur du brief est celui qui construit Néméton.
- **La finesse** : le grain est le paragraphe, pas la phrase.
- **La continuité avec l'audit** : ses cinq statuts sont remplacés par cinq états.

## Sources

- [`docs/brief.md`](../brief.md), rubriques « Contraintes connues », « Bénéficiaires » et critique 6 (citations du livre).
- [`docs/spec.md`](../spec.md), §6 et §8.
- Critique du contradicteur du 29/11/2026, résumée dans `pilotage/journal.md` ; essais faits par lui avec Pandoc 3.1.3.
- Manuel de Pandoc, sections sur les citations et les formats de bibliographie : https://pandoc.org/MANUAL.html (consulté en partie par le contradicteur le 29/11/2026).
- Parole de Pascal du 29/11/2026 sur l'autorité des décisions, recopiée dans `pilotage/journal.md`.

## Question de contrôle

Cette décision tient-elle nos six valeurs, et que sommes-nous prêts à payer pour cela ?
