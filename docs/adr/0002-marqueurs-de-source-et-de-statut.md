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

## Complément n° 1 — la liste fermée des formes et le contrat du script

- **Date :** 2026-11-29
- **Statut :** accepté par Pascal le 2026-11-29 (version 3, après deux critiques du contradicteur et sept décisions de Pascal du même jour ; la version 3 n'a pas été recritiquée)
- **Origine :** le testeur de la mission 002 a relevé ce que les points 1 à 8 laissent dans le flou ; Pascal attend de ses cas « l'exhaustivité des cas d'usage ». Une première version de ce complément prétendait ne rien changer aux points 1 à 8 : le contradicteur a montré qu'elle en modifiait trois et qu'elle laissait une douzaine de formes sans règle (`pilotage/journal.md`, 29/11/2026).
- **Ce que ce complément fait aux points acceptés :** il **précise** les points 2, 3, 5 et 7 ; il **modifie** le point 4 (le grain s'étend à l'élément de liste), le point 6 (cinq formes héritent leur marqueur au lieu d'en porter un) et le point 8 (ce que le script couvre des critères 2 et 5 de la spécification, corrigée en ce sens).
- **Ce qu'il protège :** qu'aucune affirmation du document ne s'écrive sans état ni source. Une règle qui simplifie le script en laissant passer une affirmation n'y a pas sa place.

### A. Les sept formes autorisées (décisions de Pascal du 29/11/2026)

Le document ne s'écrit qu'avec ces sept formes. **Toute autre forme est une faute** (`forme-non-prevue`) ; en ajouter une demande une décision. Une ligne vide sépare toujours deux formes.

| Forme | Comment elle s'écrit | Règle de marqueur |
|---|---|---|
| Titre | Une ligne faite d'un à quatre `#`, d'une espace, puis du texte ; le fichier commence par un titre de niveau 1. `#` sans espace, ou cinq `#`, n'est pas un titre | Aucun marqueur |
| Paragraphe | Des lignes de texte entre deux lignes vides | Se termine par son marqueur (point 2), y compris quand il annonce une autre forme |
| Liste | Un seul niveau ; chaque élément tient sur **une seule ligne** et commence par `- ` ou par un nombre suivi de `. ` ; aucune ligne vide entre deux éléments | La liste suit un paragraphe d'annonce. Ses éléments portent **tous** un marqueur en fin d'élément, ou **aucun** : la liste hérite alors de l'état et des sources du paragraphe d'annonce. Le mélange est une faute |
| Tableau | Lignes qui commencent et finissent par une barre verticale ; la deuxième est la ligne de séparation (`|---|`) | Dernière colonne « État et sources » : l'état en italique puis les citations, sans tiret (point 3) |
| Citation en retrait | Chaque ligne commence par `> ` | Hérite du paragraphe d'annonce ; aucun marqueur à l'intérieur |
| Bloc de code clos | Entre deux lignes de trois accents graves ; sert aux formules et aux schémas Mermaid | Hérite du paragraphe d'annonce |
| Image | Seule sur sa ligne : `![légende](chemin)` | Hérite du paragraphe d'annonce ; le fichier doit exister |

- **Dans une ligne**, cinq formes seulement : l'italique, le gras, le code en ligne entre accents graves, le lien `[texte](chemin)` sans titre, et la citation dans le marqueur. Sont des fautes (`forme-non-prevue`), reconnues à leur forme littérale : `$` suivi d'un caractère autre qu'une espace (formule en ligne), `<` suivi d'une lettre, de `/` ou de `!` (HTML, commentaire, lien automatique), `[^` (appel de note), `![` ailleurs qu'en début de ligne, une adresse `http` hors d'un lien.
- **Une ligne de paragraphe autre que la première** ne commence ni par `#`, ni par `>`, ni par `|`, ni par `- `, ni par un nombre suivi d'un point, ni par trois accents graves : sinon les lecteurs de Markdown ne s'accordent pas sur ce qu'elle est (`forme-non-prevue`).
- **Le paragraphe d'annonce** est le paragraphe qui précède immédiatement, à une ligne vide près, une liste, une citation en retrait, un bloc de code ou une image. S'il manque, c'est une faute (`annonce-absente`).
- **`— *transition*`** ne se pose que sur un paragraphe qui n'annonce rien ; ni dans une liste, ni dans un tableau. Le plafond de deux se compte par fichier.
- **Le résumé** (`01-resume.md`) n'emploie que le titre et le paragraphe, sans marqueur ; les règles de termes et de liens s'y appliquent.
- **Sont donc des fautes**, entre autres : les notes de bas de page, les listes de définitions (le glossaire s'écrit en tableau), les formules en notation mathématique (`$$`), le HTML et les commentaires cachés, les listes imbriquées, les éléments de liste de plusieurs paragraphes, les titres soulignés, le code par retrait, les lignes horizontales, les en-têtes de métadonnées, une liste ou un tableau collé au paragraphe sans ligne vide.

### B. La section

Une section est un fichier `.md` placé directement dans `livre/` (spécification, §3) ; il n'y a pas de sous-dossier de texte, et tout fichier `.md` de `livre/` est une section. Le résumé, sans marqueur, est `01-resume.md`. Les fichiers sont en UTF-8.

### C. Les termes

Le texte est normalisé (forme Unicode NFC ; espaces multiples, espaces insécables et retours à la ligne comptés pour une espace) avant toute comparaison.

**Où l'on cherche :** partout, titres, résumé, légendes d'images et blocs de code compris (le texte d'un schéma est publié). **Où l'on ne cherche pas :** les clés de citation, les adresses des liens, le code en ligne entre accents graves, et la courte citation entre guillemets « » d'un renvoi à `@livre`, qui reste telle que le livre l'écrit (décision de Pascal, donnée pour le livre seul ; le glossaire note une fois que le livre dit « collège » là où le document dit « chambre »).

**Avant de chercher**, le texte est déplié : on retire le `> ` des citations en retrait et les signes d'italique et de gras, et on ne garde d'un lien que son texte. « une monnaie *libre* » est donc trouvée.

**La liste** vit dans `outils/termes.json`, relue par Pascal comme `outils/exceptions.json`. Chaque entrée dit : le terme correct, les expressions refusées, si la casse compte, si l'expression est un mot entier.

| Terme correct | Expressions refusées | Comparaison |
|---|---|---|
| théorie relative de la monnaie | « TRM » | Mot entier, casse exacte |
| Ğ1 | « G1 », « Ǧ1 » | Mot entier, casse exacte |
| chambres HUM, FOR, EXP | « collège », « collèges », avec ou sans accent | Sans la casse ; « collège scientifique » est permis |
| GFG, gouvernance | « jeton GFG », « token GFG », « jeton de gouvernance », au singulier et au pluriel | Sans la casse |
| jetons de progrès | « jeton de services », « jetons de services » | Sans la casse |
| (JOURNAL n'est pas une) monnaie libre | « monnaie libre », « monnaies libres » | Sans la casse |
| document de référence | « livre blanc », « livres blancs » | Sans la casse |

Deux règles ne sont pas des listes d'expressions et sont écrites dans le script :

- **VIVREENFORET.** On réduit chaque suite de mots (sans accents, espaces ni traits d'union, en minuscules). Si elle donne « vivreenforet », deux graphies seulement sont acceptées : `VIVREENFORET`, et « vivre en forêt » en français courant (minuscules, ou seule majuscule initiale). Toute autre est refusée.
- **Ğ1 (June)** (décision de Pascal). Dans chaque section, la première occurrence de « Ğ1 » dans le texte est suivie de « (June) » ; les suivantes s'écrivent « Ğ1 ». Un titre s'écrit « Ğ1 » et ne compte pas comme première occurrence ; ne comptent pas non plus les occurrences des citations en retrait (texte d'autrui) ni celles des endroits où l'on ne cherche pas. Répéter « (June) » plus loin n'est pas une faute.

**Ce que le script ne voit pas** (décision de Pascal) : qu'une phrase présente GFG comme un jeton sous une autre forme que les expressions listées. Le relecteur le garantit, et sa consigne le dit. Une phrase juste qui contient une expression refusée (« GFG n'est pas un jeton de gouvernance », « la Ğ1 est une monnaie libre », « ce collège » pour le collège scientifique) passe par la liste d'exceptions.

### D. Les exceptions

Une exception nomme un fichier (chemin relatif au dossier vérifié), une expression et un nombre d'occurrences. Un nombre qui n'est pas le nombre trouvé, un fichier absent ou une expression trouvée aucune fois est une faute (`exception-inexacte`) : une exception morte se retire.

### E. Le registre et les citations

- **Clés.** Une clé a exactement l'une de ces formes, en minuscules sans accent : `livre` ; `nemeton-` ou `texte-` suivi de lettres, chiffres et traits d'union ; `pascal-AAAA-MM-JJ-` ou `claude-AAAA-MM-JJ-` suivi de même (`cle-hors-convention`). Une clé présente deux fois est une faute (`cle-en-double`).
- **Champs exigés** (`registre-incomplet`), d'après le point 5 : pour toute entrée `id`, `type`, `title` ; pour `livre`, `ISBN` ; pour `texte-…`, `URL` et `accessed` ; pour `pascal-…` et `claude-…`, `issued` égal à la date de la clé ; pour `nemeton-…`, `version` et une `URL` qui porte le commit entier. Le registre fusionné le 29/11/2026 tient ces règles (contrôlé par l'orchestrateur).
- **Une citation ne s'écrit que dans un marqueur**, entre crochets, les sources séparées par des points-virgules. Un `@clé` ailleurs est une faute (`citation-hors-marqueur`).
- **Le renvoi au livre** porte toujours le chapitre et une courte citation : `[@livre, ch. 19 §3.2, « … »]`. Le script exige `ch. ` suivi d'un nombre et une citation non vide entre « » (`renvoi-au-livre-incomplet`). La courte citation ne contient ni `;` ni `@`, qui cassent la citation pour Pandoc (essayé par le contradicteur, Pandoc 3.1.3) : le rédacteur coupe la citation (`renvoi-au-livre-incomplet`). C'est une convention du projet ; la justesse de la citation relève du relecteur.

### F. Les liens et les fichiers nommés (décision de Pascal)

- On ne renvoie jamais à un fichier par son seul chemin. Un fichier de ce dépôt se désigne par un lien ; un fichier d'un autre dépôt par une citation, le registre portant dépôt, version et chemin.
- Un lien s'écrit `[texte](chemin)` ; les liens par référence sont une faute (`forme-non-prevue`). Si le chemin n'a pas de schéma (`https:`, `mailto:`), le fichier doit exister dans le dépôt, le chemin étant lu depuis le fichier qui le porte (`lien-casse`) ; il en va de même pour une image. L'ancre (`#…`) n'est pas vérifiée ; un lien réduit à une ancre est une faute.
- Un chemin entre accents graves est un nom, pas une preuve : le même paragraphe porte le lien ou la citation qui le prouve. Le relecteur le contrôle.

### G. Ce que le script dit et rend

| Situation | Code de retour | Dernière ligne |
|---|---|---|
| Aucune faute | 0 | « forme vérifiée, fond non vérifié » |
| Au moins une faute | 1 | « forme non conforme : N fautes » ; jamais les mots « forme vérifiée » |
| Vérification impossible | 2 | « vérification impossible : » suivi de la cause ; aucune règle n'est jugée |

- **Vérification impossible :** dossier introuvable ; aucun fichier `.md` ; `sources.json` ou `termes.json` absent ou illisible ; `exceptions.json` illisible ; fichier qui n'est pas en UTF-8 ; erreur d'appel ; toute panne du script lui-même. Un script qui plante ne rend jamais 1.
- **Appel.** `python3 outils/verifier.py [dossier]`, par défaut `livre/`. Le registre est `sources.json` dans le dossier vérifié. `termes.json` et `exceptions.json` se lisent toujours dans `outils/` ; les options `--termes` et `--exceptions` désignent d'autres fichiers, pour les cas d'essai. `exceptions.json` absent vaut « aucune exception ».
- Une ligne par faute, `fichier:ligne: règle: explication` ; le script ne s'arrête pas à la première.

### H. Les noms des fautes

| Règle | Ce qu'elle refuse |
|---|---|
| `forme-non-prevue` | Tout bloc ou toute forme en ligne hors des listes de la section A ; un fichier qui ne commence pas par un titre de niveau 1 ; un bloc de code non refermé ; un lien par référence ; un lien réduit à une ancre |
| `marqueur-absent` | Un paragraphe, ou une cellule « État et sources », qui ne se termine pas par un marqueur de la forme exacte ; dans le résumé, la règle ne s'applique pas |
| `liste-melee` | Une liste dont certains éléments portent un marqueur et d'autres non |
| `annonce-absente` | Une liste, une citation en retrait, un bloc de code ou une image sans paragraphe d'annonce |
| `etat-inconnu` | Un état hors des cinq états et de `transition` |
| `transition-mal-placee` | `— *transition*` sur un paragraphe d'annonce, dans une liste ou dans un tableau |
| `transitions-trop-nombreuses` | Plus de deux transitions dans un fichier (plafond provisoire) |
| `source-absente` | Un état sans citation, sauf `transition` |
| `etats-meles` | Deux marqueurs dans un même paragraphe ou un même élément |
| `tableau-sans-colonne`, `tableau-barre-verticale` | Voir le point 3 |
| `cle-absente`, `cle-hors-convention`, `cle-en-double`, `registre-incomplet` | Voir la section E |
| `citation-hors-marqueur`, `renvoi-au-livre-incomplet` | Voir la section E |
| `terme-interdit` | Une expression refusée, une graphie refusée de VIVREENFORET, « Ğ1 » sans « (June) » à la première occurrence d'une section |
| `exception-inexacte` | Voir la section D |
| `lien-casse` | Un lien ou une image vers un fichier absent |

**Cascade.** Un bloc `forme-non-prevue` n'est jugé pour aucune autre règle que les termes et les liens. Un bloc de code non refermé arrête le jugement des formes pour la fin du fichier. Hors ces deux cas, toutes les fautes d'un bloc sont dites.

### I. Précisions techniques (réglées par l'orchestrateur le 29/11/2026, après les 21 flous relevés par le testeur)

Aucune ne touche au sens ; chacune fixe un nom, une frontière ou une sortie pour qu'un cas d'essai ait un seul attendu.

**Le marqueur.**

- La forme est exacte : une espace, un tiret cadratin, une espace, l'état entre deux astérisques, puis, sauf pour `transition`, une espace et un crochet de citations séparées par des points-virgules ; rien après. Tout paragraphe qui ne finit pas ainsi est `marqueur-absent` : tiret court, soulignés à la place des astérisques, état sans italique, point après le crochet, sources séparées par une virgule ou sans crochets, `— *transition*` suivi d'un crochet.
- Une cellule « État et sources » vide, ou qui commence par un tiret, est `marqueur-absent`. Une ligne de tableau qui n'a pas le nombre de cellules de l'en-tête, ou dont la dernière cellule contient une barre échappée, est `tableau-barre-verticale`.
- Une liste dont certains éléments seulement portent un marqueur est `liste-melee`, et rien d'autre.
- Dans un bloc `marqueur-absent`, les `@clé` ne sont pas jugés `citation-hors-marqueur` : une faute, un nom.
- La normalisation NFC porte sur tout le fichier, avant toute règle : un état écrit en forme décomposée est reconnu.

**Les formes.**

- Sont `forme-non-prevue` : une ligne qui commence par `#` sans être un titre (pas d'espace, ou plus de quatre `#`) ; deux formes sans ligne vide entre elles ; une liste dont deux éléments sont séparés par une ligne vide ; une ligne qui commence par une espace ; une puce `* ` ou `+ `, une numérotation `1) ` ; une liste qui mêle `- ` et numéros ; `>` suivi d'autre chose qu'une espace ou la fin de ligne ; un marqueur dans une citation en retrait ou dans le résumé ; la ligne de définition d'un lien par référence (`[nom]: chemin`) ; un fichier `.md` dans un sous-dossier du dossier vérifié.
- Un élément numéroté commence par un nombre, un point et une espace : « 1.5 hectare » n'en est pas un.
- Un bloc de code s'ouvre par trois accents graves, suivis ou non d'un mot (`mermaid`), et se ferme par trois accents graves seuls. La ligne de séparation d'un tableau peut porter des deux-points. Une ligne `>` vide est permise dans une citation en retrait.
- Dans un bloc de code et dans le code en ligne, les motifs refusés de la section A ne sont pas cherchés, et les liens ne sont pas vérifiés. Les termes sont cherchés dans les blocs de code, pas dans le code en ligne.

**Les termes et les exceptions.**

- Toute expression se compare mot entier par mot entier : « monnaie librement consentie » n'est pas trouvée. « collèges scientifiques » est permis comme le singulier. L'espace fine insécable compte pour une espace.
- « Ğ1 (June) » : la première occurrence « dans le texte » est la première d'un paragraphe, d'un élément de liste, d'une cellule ou d'une légende d'image. Un titre qui écrit « Ğ1 (June) » n'est pas une faute.
- Une exception se déclare pour une expression de la liste ou pour une graphie refusée de VIVREENFORET, pas pour la règle « (June) » : une exception déclarée pour « Ğ1 » est `exception-inexacte`. Une occurrence permise (« collège scientifique ») ne compte pas dans le nombre. Quand le nombre déclaré n'est pas le nombre trouvé, seule `exception-inexacte` est dite pour cette expression dans ce fichier.

**Le registre et les citations.**

- `cle-hors-convention`, `cle-en-double` et `registre-incomplet` nomment `sources.json`. Une entrée dont la clé est hors convention (date absente ou impossible comprise) n'est pas jugée pour `registre-incomplet`. Une clé citée qui n'est pas au registre est `cle-absente`, quelle que soit sa forme.
- Un `@` est une citation quand il suit un début de ligne, une espace, un crochet ouvrant, une parenthèse ou un point-virgule, et qu'une lettre ou un chiffre le suit. Une adresse de courriel n'en est pas une. Dans un titre ou dans le résumé, c'est `citation-hors-marqueur`.
- Un `sources.json` qui n'est pas une liste d'objets est illisible : code 2.

**La sortie.**

- Tout s'écrit sur la sortie standard. La dernière ligne s'accorde : « 1 faute », « N fautes » ; N est le nombre de lignes de faute.
- La ligne nommée est celle qui porte la faute : la ligne de la cellule, de l'élément de liste ou du terme ; la dernière ligne d'un paragraphe sans marqueur ; pour `forme-non-prevue`, la première ligne qui rompt la forme (le second élément d'une liste aérée, la ligne en retrait, la ligne collée à un titre, la ligne d'accents graves au milieu d'un paragraphe) ; celle de la troisième transition pour `transitions-trop-nombreuses`. Un fichier en sous-dossier est nommé sans numéro de ligne. Cas particuliers : la ligne d'ouverture d'un bloc de code non refermé ; le premier élément sans marqueur d'une liste mêlée ; la deuxième ligne d'un tableau sans ligne de séparation, d'un titre souligné ou d'une liste de définitions ; la ligne où commence un terme coupé par un retour à la ligne. Les fautes du registre et des exceptions nomment leur fichier, sans numéro de ligne ; `exception-inexacte` nomme toujours le fichier d'exceptions.
- **Formats** (hypothèses du testeur confirmées) : `termes.json` est une liste d'objets `terme`, `refusees`, `casse`, `mot_entier`, `permises` ; `exceptions.json` une liste d'objets `fichier`, `expression`, `occurrences` ; les dates du registre sont en `date-parts` ; un fichier est nommé par son chemin relatif au dossier vérifié.
- `--termes` ou `--exceptions` vers un fichier absent : code 2. Seul `outils/exceptions.json`, lu par défaut, peut manquer.

**Les variantes de termes** (décision de Pascal du 29/11/2026, après la relecture de la mission 003 ; elle remplace, pour « TRM » et « G1 », la « casse exacte » du tableau de la section C).

- Un terme refusé l'est aussi avec un trait d'union à la place d'une espace (insécable compris), en minuscules ou en capitales, au pluriel, et écrit en caractères de pleine chasse : « livre-blanc », « la trm », « les TRMs », « la g1 », « la ğ1 », « jetons-GFG ».
- Une phrase juste qui en serait victime passe par la liste d'exceptions ; une exception s'apparie avec la même largeur que le terme qu'elle couvre.
- Réglé par l'orchestrateur, technique : le pluriel est le « s » final de chaque mot (« TRMX » et « G12 » sont d'autres mots, permis) ; la casse mêlée (« Trm ») est refusée ; le champ `casse` de `termes.json` est gardé mais n'a plus d'effet ; la règle VIVREENFORET ne change pas (c'est un nom, pas un terme refusé) ; une barre échappée dans une cellule reste `tableau-barre-verticale` et un marqueur écrit avec des soulignés reste `marqueur-absent`, avant `forme-non-prevue` ; « Ğ 1 » et « T.R.M. » sont refusés de même ; une première occurrence de « Ğ1 » dans une légende d'image compte, pas celle d'un localisateur ; le champ `URL` du registre commence par `https://` ou `http://`.

**Ce que la liste fermée refuse encore** (précisé le 29/11/2026 d'après le plan de la mission 003, essais faits avec Pandoc ; application de la décision « toute autre forme est une faute », sans décision nouvelle).

- Sont `forme-non-prevue`, parce qu'elles font lire au lecteur autre chose que ce que le script voit : une entité (`&nbsp;`, `&egrave;`, `&#…;`) ; une barre oblique inverse hors du code ; l'italique ou le gras écrits avec des soulignés ; un texte entre crochets suivi d'accolades ; un bloc ouvert par `~~~` ; une ligne faite seulement de `=`, `*`, `_` ou `-` ; une tabulation en début de ligne ; un caractère invisible (espace sans chasse, trait d'union conditionnel, marque d'ordre des octets) ; un paragraphe réduit à son marqueur.
- Dans le doute, le script refuse, sous la règle la plus proche de la section H, et chaque choix de ce genre est listé dans la demande de fusion du script.
- Dans un crochet de marqueur, chaque source est `@clé` seule, ou `@clé` suivie d'une virgule et d'un texte non vide sans `;`, `@`, `[` ni `]`.
- VIVREENFORET : deux mots se relient par une espace, un trait d'union ou un souligné. Une exception pour une graphie refusée s'apparie à la lettre, accents et casse compris.
- Quand l'en-tête d'un tableau est fautif (`tableau-sans-colonne`), ses cellules ne sont pas jugées. Une ligne de séparation qui n'a pas le nombre de cellules de l'en-tête est `tableau-barre-verticale`.
- Le pluriel d'une expression permise est permis (un `s` à chaque mot). Un `termes.json` ou un `exceptions.json` dont une entrée est incomplète, mal typée ou en double est illisible : code 2.

### Ce que ce complément coûte

- **Au rédacteur :** sept formes seulement, et des éléments de liste d'une ligne. Pas de note de bas de page, pas de liste imbriquée, pas de belle typographie pour les formules (l'ADR 0001 pourra y revenir). Un paragraphe d'annonce, avec son marqueur, devant chaque liste, citation, schéma ou image.
- **Au lecteur :** une liste sans marqueurs vaut par celui de son paragraphe d'annonce ; l'avertissement (section 0) le dit.
- **Au relecteur :** trois contrôles que le script ne fait pas, à écrire dans sa consigne : GFG présentée comme un jeton sous une forme non listée ; un chemin nommé sans lien ni citation dans son paragraphe ; la justesse de chaque courte citation.
- **À l'équipe :** les trente cas de la mission 002 sont à compléter (un cas par forme, un par faute nommée, les trois codes de retour) et leur contrat d'appel à aligner sur la section G ; le script de la mission 003 est plus long.

## Précisions du 2026-12-02 (annexes A et C)

Deux décisions de Pascal, prises après la relecture du glossaire, précisent cette décision sans la défaire. Pour chacune, la réponse de Pascal est donnée d'abord ; le reste est dit comme venant de l'orchestrateur.

- **La note sur un mot du livre est levée.** À la question « Levez-vous la demande de cette note ? », Pascal a répondu « Oui » (journal l. 310). La section C du complément n° 1 annonçait que le glossaire noterait une fois que le livre dit « collège » là où le document dit « chambre » ; cette note n'est pas écrite. Motif, constaté par l'orchestrateur et deux relecteurs dans la reconnaissance de caractères du livre : aux chapitres 16 à 21, « collège » ne désigne que le collège scientifique, et le livre écrit « trois « chambres » » (ch. 20).
- **L'état d'une ligne du glossaire.** À la question « Retenez-vous que l'état d'une ligne du glossaire est celui du terme défini ? », Pascal a répondu « oui » (journal l. 312). Lecture de l'orchestrateur, pour le point 4 (« Grain ») : dans le glossaire seulement, un terme décidé et pas encore réalisé est « spécifié », même quand une citation du livre vient à l'appui, et la ligne n'est pas coupée en deux ; partout ailleurs, le point 4 s'applique tel quel.

## Précision du 2026-12-03 (section 4.1)

Décision de l'orchestrateur, prise par délégation de Pascal (journal l. 352 et 353) ; elle précise le point 4 (« Grain ») sans le défaire.

- **L'état d'une ligne qui compare une source et une décision.** Dans un tableau qui met en face ce qu'écrit une source et ce que Pascal a décidé, l'état de la ligne est celui de la décision, et la ligne n'est pas coupée en deux. Ce que cela coûte : sur ces lignes, le lecteur ne voit pas que la citation de la source est un fait constatable. Partout ailleurs, le point 4 s'applique tel quel.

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
