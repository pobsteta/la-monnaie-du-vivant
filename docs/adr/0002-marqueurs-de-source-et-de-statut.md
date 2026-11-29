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

## Complément n° 1 — précisions demandées par les cas d'essai

- **Date :** 2026-11-29
- **Statut :** proposé, à trancher par Pascal
- **Origine :** le testeur de la mission 002 a relevé ce que les points 1 à 8 laissent dans le flou ([`pilotage/missions/002-cas-d-essai-du-verificateur.md`](../../pilotage/missions/002-cas-d-essai-du-verificateur.md)). Pascal attend de ces cas « l'exhaustivité des cas d'usage » : elle n'est atteignable que si la règle est complète. Ce complément ne change aucun des points 1 à 8 ; il les précise.

**A. Ce qui porte un marqueur.**

| Bloc | Règle proposée |
|---|---|
| Paragraphe | Un bloc de texte entre deux lignes vides, qui n'est ni un titre, ni un tableau, ni un bloc de code, ni une liste, ni une citation en retrait. Il porte un marqueur (point 2). |
| Liste à puces ou numérotée | Le grain est l'élément de premier niveau, comme la ligne d'un tableau : chaque élément de premier niveau se termine par son marqueur. Les sous-éléments n'en portent pas ; ils relèvent du marqueur de leur élément. |
| Phrase d'annonce | Un paragraphe terminé par « : » et suivi directement d'une liste, d'un tableau, d'un bloc de code ou d'une citation en retrait ne porte pas de marqueur : il n'affirme rien seul. |
| Citation en retrait (`>`) | Elle porte un marqueur, sur sa dernière ligne, à l'intérieur du retrait. |
| Bloc de code (formule, schéma Mermaid) | Ni marqueur, ni recherche de termes, ni liens vérifiés. L'affirmation est portée par le paragraphe qui l'annonce ou le commente. |
| Cellule « État et sources » | L'état en italique puis les citations, sans tiret devant. |

**B. La section.** Une section est un fichier de `livre/` (spécification, §3). Le plafond de deux `— *transition*` se compte par fichier. Le résumé, sans marqueur, est le fichier `01-resume.md`.

**C. Les termes interdits.** La liste n'est pas dans le script : elle vit dans `outils/termes.json`, relue par Pascal comme la liste d'exceptions. Règles de comparaison proposées :

| Terme correct | Formes refusées | Comparaison |
|---|---|---|
| VIVREENFORET | « VIVRE EN FORÊT », « VIVRE EN FORET », « VIVREENFORÊT », « Vivre en Forêt », « VivreEnForêt » | Sensible à la casse : « vivre en forêt » tout en minuscules est du français courant et reste permis |
| théorie relative de la monnaie | « TRM » | Mot entier, sensible à la casse |
| Ğ1 (June) | « G1 » ; et « Ğ1 » dont la première occurrence du fichier n'est pas suivie de « (June) » | Mot entier ; « (June) » exigé une fois par fichier, pas à chaque occurrence |
| chambres HUM, FOR, EXP | « collège », « collèges », sauf dans « collège scientifique » | Insensible à la casse |
| GFG, gouvernance | « jeton GFG », « jetons GFG », « token GFG », « GFG token » | Insensible à la casse. Toute autre façon de dire que GFG est un jeton échappe au script : elle relève du relecteur |
| (JOURNAL n'est pas une) monnaie libre | « monnaie libre », « monnaies libres » | Insensible à la casse |
| document de référence | « livre blanc », « livres blancs » | Insensible à la casse |

Les espaces multiples, les espaces insécables et les retours à la ligne à l'intérieur d'une expression comptent pour une espace.

**D. Les exceptions.** Le chemin d'une exception est relatif au dossier vérifié (`livre/`). Une exception qui nomme un fichier absent, ou dont l'expression n'est trouvée aucune fois, est une faute (`exception-inexacte`) : une exception morte se retire.

**E. Le registre.** Chaque entrée porte au moins `id`, `type` et `title` (`registre-incomplet`). Une clé hors de la convention du point 5 est une faute (`cle-hors-convention`). Une clé présente deux fois est une faute (`cle-en-double`). Tout renvoi à `@livre` porte un localisateur qui commence par « ch. » (`localisateur-absent`) ; la présence de la courte citation et sa justesse relèvent du relecteur.

**F. Les liens.** Un lien interne est un lien Markdown `[texte](chemin)` dont le chemin n'a pas de schéma (`https:`, `mailto:`). Le script vérifie que le fichier existe ; il ne vérifie pas l'ancre (`#…`), dont la forme dépend de l'outil de rendu (ADR 0001, à venir). Un chemin entre accents graves n'est pas un lien et n'est pas vérifié.

**G. Ce que le script dit et rend.**

| Situation | Code de retour | Dernière ligne |
|---|---|---|
| Aucune faute | 0 | « forme vérifiée, fond non vérifié » |
| Au moins une faute | 1 | « forme non conforme : N fautes » ; jamais les mots « forme vérifiée » |
| Vérification impossible : dossier introuvable, registre absent ou illisible, `exceptions.json` ou `termes.json` illisible | 2 | « vérification impossible : » suivi de la cause ; aucune autre règle n'est jugée |

Sans argument, le script vérifie `livre/` avec `livre/sources.json`, `outils/exceptions.json` et `outils/termes.json` ; avec un dossier en argument, il y cherche ces mêmes fichiers. Le script ne s'arrête pas à la première faute.

**Ce que ce complément coûte.** Les listes s'alourdissent d'un marqueur par élément. Quatre règles s'ajoutent (`registre-incomplet`, `cle-en-double`, `localisateur-absent`, et le troisième code de retour), donc des cas d'essai en plus et un script plus long. La règle « (June) une fois par fichier » est plus souple que la consigne de terminologie du dépôt, qui écrit « Ğ1 (June) » sans préciser.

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
