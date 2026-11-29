# Cas d'essai du vérificateur (mission 002)

Ces dossiers jugent `outils/verifier.py` (mission 003) sur pièces. Les règles viennent de
l'[ADR 0002](../../docs/adr/0002-marqueurs-de-source-et-de-statut.md) — points 1 à 8 et
complément n° 1, sections A à H — et de la [spécification](../../docs/spec.md), §6, critères 1,
2 et 5. Ce fichier ne redit pas les règles : il dit comment les essais appellent le script,
ce qu'ils jugent, les hypothèses que l'ADR ne fixe pas, et quelle phrase est jugée par quel cas.

Lancer les essais, depuis la racine du dépôt : `python3 -m unittest outils/test_verifier.py`

227 cas : 39 conformes (`c-…`, code 0), 175 fautifs (`f-…`, code 1), 13 où la
vérification est impossible (`x-…`, code 2).

## Un cas = un dossier

| Fichier | Rôle |
|---|---|
| `*.md` | Les sections à vérifier |
| `sources.json` | Le registre du cas, lu dans le dossier vérifié (section G) ; ses entrées ont la forme de celles de `livre/sources.json` et sont fictives, sauf la notice du livre |
| `exceptions.json` | Facultatif : les exceptions du cas, passées par `--exceptions` |
| `attendu.json` | Le résultat attendu, écrit à la main : aucun attendu n'a été calculé par un vérificateur. Les numéros de ligne ont été comptés à partir d'une marque posée à la main sur la ligne fautive |
| autres (`schema.svg`, `termes.json`) | Ce dont le cas a besoin : une image qui existe, un fichier de termes illisible |

Deux fichiers sont partagés, à la racine de `outils/essais/`, pour ne rien recopier dans chaque dossier :

- `termes.json` : la liste de termes d'essai, passée à chaque appel par `--termes` ;
- `aucune-exception.json` : une liste vide, passée par `--exceptions` quand le cas n'a pas d'exceptions, pour que les essais ne dépendent jamais de `outils/exceptions.json`.

**On n'adapte jamais un cas pour qu'il passe** (fiche de mission 002) : si le script et un cas se
contredisent, la question remonte à l'orchestrateur.

## Ce que dit `attendu.json`

| Champ | Sens |
|---|---|
| `verdict`, `code` | `conforme` (0), `fautif` (1) ou `impossible` (2) |
| `violations` | Les fautes attendues : `regle`, et, quand ils sont écrits, `fichier` et `ligne`. Un champ absent n'est pas jugé |
| `regles_jugees: false` | La faute est certaine mais l'ADR ne dit pas son nom : seuls le code et la dernière ligne sont jugés. Le `pourquoi` porte le mot FLOU |
| `tolerees` | Règles que le script peut dire en plus sans faire échouer le cas, quand l'ADR laisse deux lectures. Le `pourquoi` porte le mot FLOU |
| `appel` | Les arguments du script quand ils ne sont pas ceux par défaut ; `{cas}` et `{essais}` sont remplacés par les chemins |
| `provisoire` | Présent quand le cas dépend du plafond provisoire de deux transitions par fichier |
| `juge` | Les phrases normatives que le cas juge (identifiants de la table de couverture) |
| `pourquoi` | La raison du verdict, en clair |

## Contrat d'appel (section G)

**Appel par défaut des essais**, depuis la racine du dépôt :

    python3 outils/verifier.py outils/essais/<cas> --termes outils/essais/termes.json --exceptions <exceptions>

où `<exceptions>` est `outils/essais/<cas>/exceptions.json` s'il existe, sinon
`outils/essais/aucune-exception.json`.

**Ce que les essais jugent**, dans cet ordre :

1. **Le code de retour** : 0, 1 ou 2.
2. **La dernière ligne non vide** de la sortie standard (de la sortie d'erreur si la sortie standard est vide) :
   - code 0 : exactement « forme vérifiée, fond non vérifié » ;
   - code 1 : « forme non conforme : N fautes », où N est le nombre de lignes de faute rendues ; les mots « forme vérifiée » ne figurent nulle part dans la sortie ;
   - code 2 : « vérification impossible : » suivi d'une cause ; aucune ligne de faute.
3. **Les lignes de faute**, `fichier:ligne: règle: explication`, lues sur les deux sorties. Chaque faute rendue doit répondre à une faute attendue (même règle ; même fichier et même ligne quand l'attendu les écrit), et chaque faute attendue doit être dite. Une règle hors de la section H fait échouer l'essai. Le nombre de lignes par faute attendue et le texte de l'explication ne sont pas jugés.

La ligne est écrite dans l'attendu quand le bloc fautif tient sur une ligne ; elle ne l'est pas
pour un bloc de plusieurs lignes, pour une faute de fichier entier (transitions, premier titre)
ni pour une faute du registre ou des exceptions.

## Hypothèses nommées

L'ADR ne fixe pas ces points ; les essais en ont besoin. Chacune est à confirmer, et la mission 003 s'y conforme en attendant.

- **H1 — format de `termes.json`.** Une liste d'objets. Champs fixés par l'ADR (section C) : `terme` (le terme correct, texte), `refusees` (liste des expressions refusées, chacune écrite en toutes lettres : singulier, pluriel, avec et sans accent), `casse` (vrai si la casse compte), `mot_entier` (vrai si l'expression est un mot entier). Champ ajouté par hypothèse : `permises` (liste d'expressions permises qui contiennent une expression refusée ; sert à « collège scientifique »). Les deux règles VIVREENFORET et « Ğ1 (June) » ne sont pas dans ce fichier : l'ADR les écrit dans le script.
- **H2 — `mot_entier` pour les cinq dernières lignes de la table.** L'ADR ne donne « mot entier » que pour « TRM », « G1 » et « Ǧ1 ». Le fichier d'essai met `mot_entier` à vrai partout ; aucun cas n'en dépend pour ces cinq lignes.
- **H3 — format d'`exceptions.json`.** Une liste d'objets `{"fichier", "expression", "occurrences"}`.
- **H4 — sorties.** Les lignes de faute sont lues sur la sortie standard et la sortie d'erreur ; la dernière ligne est celle de la sortie standard, ou de la sortie d'erreur si la sortie standard est vide.
- **H5 — « N fautes ».** Les essais acceptent « 1 faute » comme « 1 fautes » ; N est comparé au nombre de lignes de faute rendues.
- **H6 — numéro de ligne.** Les essais tolèrent `fichier: règle: explication` sans numéro de ligne (fautes du registre, des exceptions, de fichier entier).
- **H7 — dates du registre.** `issued` et `accessed` s'écrivent en `date-parts`, comme dans `livre/sources.json`.

## Lectures à la lettre

Deux cas conformes reposent sur une lecture stricte du texte ; ils sont signalés pour que Pascal les voie.

- `c-transition-avant-tableau` : un paragraphe placé avant un tableau n'est pas un « paragraphe d'annonce » (l'ADR ne nomme que la liste, la citation en retrait, le bloc de code et l'image) ; il peut donc porter « transition ».
- `c-gfg-jeton-sous-une-forme-non-listee` : « GFG serait un jeton comme un autre » passe le script (section C, « ce que le script ne voit pas ») ; c'est le relecteur qui la refuse.

## Cas dont le nom de règle n'est pas jugé, ou jugé avec tolérance

- Nom non jugé (`regles_jugees: false`) : `f-citation-en-retrait-avec-marqueur`, `f-citation-sans-crochets`, `f-etat-sans-italique`, `f-liste-ligne-vide-entre-elements`, `f-sources-separees-par-une-virgule`, `f-tableau-barre-nue`, `f-tableau-cellule-avec-tiret`, `f-tableau-cellule-vide`, `f-titre-cinq-croisillons`, `f-titre-colle-au-paragraphe`, `f-titre-sans-espace`.
- Règle tolérée en plus (`tolerees`) : `f-cle-hors-convention-pascal-date-a-l-envers`, `f-cle-hors-convention-pascal-sans-date`, `f-element-de-liste-de-plusieurs-paragraphes`, `f-exception-nombre-depasse`, `f-exception-nombre-insuffisant`, `f-lien-par-reference`, `f-liste-melee`.

Chacun correspond à un flou de l'ADR, décrit dans son `pourquoi` et remonté dans le rendu de la mission 002.

## Table de couverture : phrase normative → cas

| Phrase normative | Cas qui la jugent |
|---|---|
| **Points 1 à 8** | |
| Point 1 : cinq états — existe, spécifié, projeté, ouvert, abandonné | `c-nominal`, `f-etat-inconnu`, `f-etat-sans-accent` |
| Point 2 : en fin de paragraphe, un tiret, l'état en italique, puis les citations | `c-nominal`, `f-marqueur-absent`, `f-marqueur-absent-sur-plusieurs-lignes`, `f-marqueur-pas-en-fin`, `f-etat-sans-italique`, `f-source-absente` |
| Point 3 : dernière colonne « État et sources », sans barre verticale dans la cellule | `c-tableau`, `f-tableau-sans-colonne`, `f-tableau-colonne-pas-en-dernier`, `f-tableau-barre-echappee`, `f-tableau-barre-nue` |
| Point 4 (modifié) : le grain est le paragraphe, la ligne de tableau et l'élément de liste ; un paragraphe qui mêle deux états est coupé en deux | `c-nominal`, `c-liste-marquee`, `f-etats-meles-dans-un-paragraphe`, `f-etats-meles-dans-un-element`, `f-liste-element-etat-inconnu` |
| Point 5 : registre `sources.json`, CSL JSON, une entrée par source, convention de clés | `c-registre-cles-conformes`, `f-tableau-cle-absente`, `f-cle-absente` |
| Point 6 : aucune exemption de section ; la section 0 est sourcée comme les autres | `f-section-0-sans-marqueur` |
| Point 6 : seuls les titres et le résumé n'ont pas de marqueur | `c-titres`, `c-resume` |
| Point 6 : le script compte les transitions et en refuse plus de deux (provisoire) | `c-deux-transitions-par-fichier`, `f-trois-transitions` |
| Point 7 : liste d'exceptions explicite (fichier, expression, nombre) ; « livre blanc » dans l'avertissement, « monnaie libre » pour JOURNAL | `c-exception-declaree` |
| Point 8 : le script couvre marqueurs, clés, terminologie, liens | `f-cle-absente`, `f-lien-casse` |
| **A. Les sept formes** | |
| Toute autre forme est une faute (`forme-non-prevue`) | Phrase générale : elle est jugée par tous les cas qui attendent `forme-non-prevue` (table des règles, plus bas). Une forme que personne n'a imaginée n'a pas de cas. |
| Une ligne vide sépare toujours deux formes | `f-titre-colle-au-paragraphe`, `f-liste-collee-au-paragraphe`, `f-tableau-colle-au-paragraphe` |
| Titre : un à quatre `#`, une espace, puis le texte | `c-titres` |
| Titre : le fichier commence par un titre de niveau 1 | `f-fichier-sans-titre`, `f-fichier-commence-par-un-titre-de-niveau-2`, `f-en-tete-de-metadonnees` |
| Titre : `#` sans espace, ou cinq `#`, n'est pas un titre | `f-titre-sans-espace`, `f-titre-cinq-croisillons` |
| Titre : aucun marqueur | `c-titres`, `f-citation-dans-un-titre` |
| Paragraphe : se termine par son marqueur, y compris quand il annonce une autre forme | `c-nominal`, `c-liste-heritee`, `f-marqueur-absent`, `f-annonce-sans-marqueur` |
| Liste : un seul niveau | `f-liste-imbriquee` |
| Liste : chaque élément tient sur une seule ligne | `f-element-de-liste-sur-deux-lignes` |
| Liste : l'élément commence par `- ` ou par un nombre suivi de `. ` | `c-liste-heritee` |
| Liste : aucune ligne vide entre deux éléments | `f-liste-ligne-vide-entre-elements` |
| Liste : elle suit un paragraphe d'annonce | `c-liste-heritee` |
| Liste : tous les éléments portent un marqueur, ou aucun (la liste hérite alors du paragraphe d'annonce) | `c-liste-heritee`, `c-liste-marquee` |
| Liste : le mélange est une faute | `f-liste-melee` |
| Tableau : lignes qui commencent et finissent par une barre verticale ; la deuxième est la ligne de séparation | `c-tableau`, `f-tableau-sans-ligne-de-separation`, `f-tableau-ligne-sans-barre-finale` |
| Tableau : dans la dernière colonne, l'état en italique puis les citations, sans tiret | `c-tableau`, `f-tableau-etat-inconnu`, `f-tableau-source-absente`, `f-tableau-cellule-vide`, `f-tableau-cellule-avec-tiret` |
| Citation en retrait : chaque ligne commence par `> ` | `c-citation-en-retrait` |
| Citation en retrait : hérite du paragraphe d'annonce ; aucun marqueur à l'intérieur | `c-citation-en-retrait`, `f-citation-en-retrait-avec-marqueur` |
| Bloc de code clos : entre deux lignes de trois accents graves | `c-bloc-de-code`, `f-bloc-de-code-non-referme` |
| Bloc de code clos : hérite du paragraphe d'annonce | `c-bloc-de-code` |
| Image : seule sur sa ligne, `![légende](chemin)` | `c-image` |
| Image : hérite du paragraphe d'annonce ; le fichier doit exister | `c-image`, `f-image-absente` |
| Dans une ligne, cinq formes seulement : italique, gras, code en ligne, lien sans titre, citation dans le marqueur | `c-formes-en-ligne`, `f-lien-avec-titre` |
| Faute : `$` suivi d'un caractère autre qu'une espace | `c-motifs-voisins-permis`, `f-formule-en-ligne`, `f-formule-en-bloc` |
| Faute : `<` suivi d'une lettre, de `/` ou de `!` | `c-motifs-voisins-permis`, `f-balise-html`, `f-commentaire-cache`, `f-lien-automatique` |
| Faute : `[^` (appel de note) | `f-appel-de-note` |
| Faute : `![` ailleurs qu'en début de ligne | `f-image-dans-une-ligne` |
| Faute : une adresse `http` hors d'un lien | `f-lien-automatique`, `f-adresse-nue` |
| Une ligne de paragraphe autre que la première ne commence ni par `#`, ni par `>`, ni par une barre verticale, ni par `- `, ni par un nombre suivi d'un point, ni par trois accents graves | `c-motifs-voisins-permis`, `f-ligne-de-paragraphe-croisillon`, `f-ligne-de-paragraphe-chevron`, `f-ligne-de-paragraphe-barre-verticale`, `f-ligne-de-paragraphe-tiret`, `f-ligne-de-paragraphe-nombre-suivi-d-un-point`, `f-ligne-de-paragraphe-trois-accents-graves` |
| Le paragraphe d'annonce précède immédiatement, à une ligne vide près, une liste, une citation en retrait, un bloc de code ou une image ; s'il manque : `annonce-absente` | `c-liste-heritee`, `c-citation-en-retrait`, `c-bloc-de-code`, `c-image`, `f-annonce-absente-liste`, `f-annonce-absente-citation-en-retrait`, `f-annonce-absente-bloc-de-code`, `f-annonce-absente-image`, `f-annonce-absente-apres-une-liste` |
| `— *transition*` ne se pose que sur un paragraphe qui n'annonce rien ; ni dans une liste, ni dans un tableau | `c-transition-avant-tableau`, `f-transition-sur-un-paragraphe-d-annonce`, `f-transition-dans-une-liste`, `f-transition-dans-un-tableau` |
| Le plafond de deux se compte par fichier (provisoire) | `c-deux-transitions-par-fichier`, `f-trois-transitions` |
| Le résumé n'emploie que le titre et le paragraphe, sans marqueur ; les règles de termes et de liens s'y appliquent | `c-resume`, `f-resume-avec-une-liste`, `f-resume-terme-interdit`, `f-resume-lien-casse`, `f-resume-g1-sans-june` |
| Sont des fautes : les notes de bas de page | `f-appel-de-note` |
| Sont des fautes : les listes de définitions | `f-liste-de-definitions` |
| Sont des fautes : les formules en notation mathématique (`$$`) | `f-formule-en-bloc` |
| Sont des fautes : le HTML et les commentaires cachés | `f-balise-html`, `f-commentaire-cache` |
| Sont des fautes : les listes imbriquées | `f-liste-imbriquee` |
| Sont des fautes : les éléments de liste de plusieurs paragraphes | `f-element-de-liste-de-plusieurs-paragraphes` |
| Sont des fautes : les titres soulignés | `f-titre-souligne` |
| Sont des fautes : le code par retrait | `f-code-par-retrait` |
| Sont des fautes : les lignes horizontales | `f-ligne-horizontale` |
| Sont des fautes : les en-têtes de métadonnées | `f-en-tete-de-metadonnees` |
| Sont des fautes : une liste ou un tableau collé au paragraphe sans ligne vide | `f-liste-collee-au-paragraphe`, `f-tableau-colle-au-paragraphe` |
| **B. La section** | |
| Une section est un fichier `.md` placé directement dans le dossier ; tout fichier `.md` est une section | `c-nominal`, `c-g1-june-dans-chaque-section`, `f-tout-fichier-md-est-une-section`, `f-g1-june-dans-une-autre-section` |
| Il n'y a pas de sous-dossier de texte | Non jugée. FLOU : l'ADR ne dit pas ce que rend le script devant un `.md` rangé dans un sous-dossier (ignoré, faute, ou vérification impossible). |
| Le résumé, sans marqueur, est `01-resume.md` | `c-resume` |
| Les fichiers sont en UTF-8 | `x-fichier-md-pas-en-utf-8` |
| **C. Les termes** | |
| Le texte est normalisé : NFC ; espaces multiples, espaces insécables et retours à la ligne comptés pour une espace | `c-g1-june-sur-deux-lignes`, `c-g1-june-en-forme-decomposee`, `f-terme-en-forme-decomposee`, `f-terme-avec-espace-insecable`, `f-terme-avec-espaces-multiples`, `f-terme-sur-deux-lignes`, `f-terme-sur-deux-lignes-de-citation-en-retrait` |
| On cherche partout : titres, résumé, légendes d'images et blocs de code compris | `f-resume-terme-interdit`, `f-terme-dans-un-titre`, `f-terme-dans-une-legende`, `f-terme-dans-un-bloc-de-code`, `f-terme-dans-une-cellule`, `f-terme-dans-une-liste`, `f-terme-dans-une-citation-en-retrait`, `f-cascade-bloc-de-code-non-referme` |
| On ne cherche pas dans les clés de citation | `c-terme-dans-cle-de-citation` |
| On ne cherche pas dans les adresses des liens | `c-terme-dans-adresse-de-lien` |
| On ne cherche pas dans le code en ligne | `c-terme-dans-code-en-ligne`, `c-g1-code-en-ligne-ne-compte-pas` |
| On ne cherche pas dans la courte citation d'un renvoi à `@livre` (le livre seul) | `c-terme-dans-citation-du-livre`, `f-terme-dans-la-citation-d-une-autre-source` |
| Le texte est déplié : on retire le `> `, les signes d'italique et de gras, on ne garde d'un lien que son texte | `f-terme-dans-une-citation-en-retrait`, `f-terme-sur-deux-lignes-de-citation-en-retrait`, `f-terme-avec-italique`, `f-terme-avec-gras`, `f-terme-dans-le-texte-d-un-lien` |
| La liste vit dans `termes.json` ; chaque entrée dit le terme correct, les expressions refusées, la casse, le mot entier | `f-terme-01-trm`, `f-terme-02-g1-sans-breve`, `f-terme-03-g1-avec-caron`, `f-terme-04-college`, `f-terme-05-colleges`, `f-terme-06-college-sans-accent`, `f-terme-07-colleges-sans-accent`, `f-terme-08-colleges-en-capitales`, `f-terme-09-jeton-gfg`, `f-terme-10-jetons-gfg`, `f-terme-11-token-gfg`, `f-terme-12-tokens-gfg`, `f-terme-13-jeton-de-gouvernance`, `f-terme-14-jetons-de-gouvernance`, `f-terme-15-jeton-de-gouvernance-autre-casse`, `f-terme-16-jeton-de-services`, `f-terme-17-jetons-de-services`, `f-terme-18-monnaie-libre`, `f-terme-19-monnaies-libres`, `f-terme-20-monnaie-libre-autre-casse`, `f-terme-21-livre-blanc`, `f-terme-22-livres-blancs`, `f-terme-23-livre-blanc-en-capitales` |
| Table : « TRM », mot entier, casse exacte | `c-termes-corrects`, `c-casse-exacte-et-mot-entier`, `f-terme-01-trm` |
| Table : « G1 », « Ǧ1 », mot entier, casse exacte | `c-termes-corrects`, `c-casse-exacte-et-mot-entier`, `f-terme-02-g1-sans-breve`, `f-terme-03-g1-avec-caron` |
| Table : « collège », « collèges », avec ou sans accent, sans la casse ; « collège scientifique » est permis | `c-termes-corrects`, `c-college-scientifique`, `f-terme-04-college`, `f-terme-05-colleges`, `f-terme-06-college-sans-accent`, `f-terme-07-colleges-sans-accent`, `f-terme-08-colleges-en-capitales` |
| Table : « jeton GFG », « token GFG », « jeton de gouvernance », singulier et pluriel, sans la casse | `c-termes-corrects`, `f-terme-09-jeton-gfg`, `f-terme-10-jetons-gfg`, `f-terme-11-token-gfg`, `f-terme-12-tokens-gfg`, `f-terme-13-jeton-de-gouvernance`, `f-terme-14-jetons-de-gouvernance`, `f-terme-15-jeton-de-gouvernance-autre-casse` |
| Table : « jeton de services », « jetons de services », sans la casse | `c-termes-corrects`, `f-terme-16-jeton-de-services`, `f-terme-17-jetons-de-services` |
| Table : « monnaie libre », « monnaies libres », sans la casse | `f-terme-18-monnaie-libre`, `f-terme-19-monnaies-libres`, `f-terme-20-monnaie-libre-autre-casse` |
| Table : « livre blanc », « livres blancs », sans la casse | `f-terme-21-livre-blanc`, `f-terme-22-livres-blancs`, `f-terme-23-livre-blanc-en-capitales` |
| VIVREENFORET : deux graphies acceptées, `VIVREENFORET` et « vivre en forêt » en français courant ; toute autre est refusée | `c-termes-corrects`, `c-vivre-en-foret-graphies-acceptees`, `f-vivreenforet-capitales-avec-accent`, `f-vivreenforet-un-mot-avec-accent`, `f-vivreenforet-capitales-en-trois-mots`, `f-vivreenforet-un-mot-en-minuscules`, `f-vivreenforet-majuscules-initiales`, `f-vivreenforet-traits-d-union`, `f-vivreenforet-minuscules-sans-accent`, `f-vivreenforet-casse-melee` |
| Ğ1 (June) : dans chaque section, la première occurrence dans le texte est suivie de « (June) » ; les suivantes s'écrivent « Ğ1 » | `c-termes-corrects`, `c-g1-june-premiere-occurrence`, `c-g1-june-dans-chaque-section`, `c-g1-june-sur-deux-lignes`, `f-resume-g1-sans-june`, `f-g1-sans-june`, `f-g1-june-a-la-seconde-occurrence`, `f-g1-june-dans-une-autre-section` |
| Ğ1 (June) : un titre s'écrit « Ğ1 » et ne compte pas comme première occurrence | `c-g1-titre-ne-compte-pas`, `f-g1-titre-puis-texte-sans-june` |
| Ğ1 (June) : ne comptent pas les occurrences des citations en retrait ni celles des endroits où l'on ne cherche pas | `c-g1-citation-en-retrait-ne-compte-pas`, `c-g1-code-en-ligne-ne-compte-pas`, `f-g1-citation-en-retrait-puis-texte-sans-june` |
| Ğ1 (June) : répéter « (June) » plus loin n'est pas une faute | `c-g1-june-repete` |
| Le script ne voit pas qu'une phrase présente GFG comme un jeton sous une autre forme que les expressions listées | `c-gfg-jeton-sous-une-forme-non-listee` |
| Une phrase juste qui contient une expression refusée passe par la liste d'exceptions | `c-exception-declaree`, `c-exception-phrases-justes` |
| **D. Les exceptions** | |
| Une exception nomme un fichier (chemin relatif au dossier vérifié), une expression et un nombre d'occurrences | `c-exception-declaree`, `c-exception-phrases-justes`, `f-exception-pour-un-autre-fichier` |
| Un nombre qui n'est pas le nombre trouvé est une faute | `f-exception-nombre-depasse`, `f-exception-nombre-insuffisant` |
| Un fichier absent est une faute | `f-exception-fichier-absent` |
| Une expression trouvée aucune fois est une faute | `f-exception-expression-introuvable` |
| **E. Le registre et les citations** | |
| Formes de clé : `livre` ; `nemeton-…`, `texte-…` ; `pascal-AAAA-MM-JJ-…`, `claude-AAAA-MM-JJ-…` ; minuscules sans accent | `c-nominal`, `c-registre-cles-conformes`, `f-cle-hors-convention-citee`, `f-cle-hors-convention-majuscule`, `f-cle-hors-convention-accent`, `f-cle-hors-convention-prefixe-inconnu`, `f-cle-hors-convention-soulignement`, `f-cle-hors-convention-livre-avec-suffixe`, `f-cle-hors-convention-pascal-sans-date`, `f-cle-hors-convention-pascal-date-a-l-envers` |
| Une clé présente deux fois est une faute | `f-cle-en-double` |
| Champs exigés pour toute entrée : `id`, `type`, `title` | `c-registre-cles-conformes`, `f-registre-sans-title`, `f-registre-sans-type`, `f-registre-sans-id` |
| Champs exigés pour `livre` : `ISBN` | `f-registre-livre-sans-isbn` |
| Champs exigés pour `texte-…` : `URL` et `accessed` | `f-registre-texte-sans-url`, `f-registre-texte-sans-accessed` |
| Champs exigés pour `pascal-…` et `claude-…` : `issued` égal à la date de la clé | `f-registre-pascal-sans-issued`, `f-registre-pascal-issued-autre-date`, `f-registre-pascal-issued-annee-seule`, `f-registre-claude-sans-issued`, `f-registre-claude-issued-autre-date` |
| Champs exigés pour `nemeton-…` : `version` et une `URL` qui porte le commit entier | `f-registre-nemeton-sans-version`, `f-registre-nemeton-sans-url`, `f-registre-nemeton-commit-abrege` |
| Une citation ne s'écrit que dans un marqueur, entre crochets, les sources séparées par des points-virgules ; un `@clé` ailleurs est une faute | `c-nominal`, `f-sources-separees-par-une-virgule`, `f-citation-sans-crochets`, `f-citation-dans-le-texte`, `f-citation-entre-crochets-dans-le-texte`, `f-citation-dans-un-titre` |
| Le renvoi au livre porte toujours `ch. ` suivi d'un nombre et une citation non vide entre « » | `c-renvoi-au-livre`, `f-renvoi-au-livre-sans-rien`, `f-renvoi-au-livre-sans-chapitre`, `f-renvoi-au-livre-chapitre-sans-nombre`, `f-renvoi-au-livre-chapitre-sans-espace`, `f-renvoi-au-livre-sans-citation`, `f-renvoi-au-livre-citation-vide`, `f-renvoi-au-livre-apres-une-autre-source`, `f-renvoi-au-livre-dans-une-cellule` |
| La courte citation ne contient ni `;` ni `@` | `f-renvoi-au-livre-citation-avec-point-virgule`, `f-renvoi-au-livre-citation-avec-arobase` |
| **F. Les liens et les fichiers nommés** | |
| On ne renvoie jamais à un fichier par son seul chemin | `c-chemin-entre-accents-graves` — Non jugée par le script : contrôle du relecteur (section F). Le cas cité montre seulement que le script laisse passer un chemin nommé. |
| Un lien s'écrit `[texte](chemin)` ; les liens par référence sont une faute | `c-lien-interne`, `f-lien-avec-titre`, `f-lien-par-reference` |
| Sans schéma, le fichier doit exister dans le dépôt, le chemin étant lu depuis le fichier qui le porte ; de même pour une image | `c-image`, `c-lien-interne`, `c-lien-externe`, `c-lien-lu-depuis-le-fichier-porteur`, `f-image-absente`, `f-lien-casse` |
| L'ancre n'est pas vérifiée ; un lien réduit à une ancre est une faute | `c-lien-avec-ancre`, `f-lien-reduit-a-une-ancre`, `f-lien-casse-avec-ancre` |
| Un chemin entre accents graves est un nom, pas une preuve ; le relecteur le contrôle | `c-chemin-entre-accents-graves` |
| **G. Ce que le script dit et rend** | |
| Aucune faute : code 0, dernière ligne « forme vérifiée, fond non vérifié » | `c-nominal`, `c-lien-externe` |
| Au moins une faute : code 1, dernière ligne « forme non conforme : N fautes », jamais les mots « forme vérifiée » | `f-fautes-dans-plusieurs-fichiers` |
| Vérification impossible : code 2, dernière ligne « vérification impossible : » suivie de la cause ; aucune règle n'est jugée | `x-dossier-introuvable`, `x-dossier-qui-est-un-fichier`, `x-aucun-fichier-md`, `x-sources-absent`, `x-sources-illisible`, `x-sources-pas-en-utf-8`, `x-termes-absent`, `x-termes-illisible`, `x-exceptions-illisible`, `x-fichier-md-pas-en-utf-8`, `x-appel-option-inconnue`, `x-appel-option-sans-valeur`, `x-appel-deux-dossiers` |
| Cause : dossier introuvable | `x-dossier-introuvable`, `x-dossier-qui-est-un-fichier` |
| Cause : aucun fichier `.md` | `x-aucun-fichier-md` |
| Cause : `sources.json` absent ou illisible | `x-sources-absent`, `x-sources-illisible`, `x-sources-pas-en-utf-8` |
| Cause : `termes.json` absent ou illisible | `x-termes-absent`, `x-termes-illisible` |
| Cause : `exceptions.json` illisible | `x-exceptions-illisible` |
| Cause : fichier qui n'est pas en UTF-8 | `x-sources-pas-en-utf-8`, `x-fichier-md-pas-en-utf-8` |
| Cause : erreur d'appel | `x-dossier-qui-est-un-fichier`, `x-appel-option-inconnue`, `x-appel-option-sans-valeur`, `x-appel-deux-dossiers` |
| Cause : toute panne du script lui-même ; un script qui plante ne rend jamais 1 | Non jugée : une panne du script ne se provoque pas du dehors sans lire son code, ce que le testeur ne fait pas. |
| Appel : `python3 outils/verifier.py [dossier]`, par défaut `livre/` | Non jugée : `livre/` ne contient pas encore de section et `outils/termes.json` n'existe pas ; l'appel sans argument rendrait 2 pour une raison étrangère aux cas. |
| Le registre est `sources.json` dans le dossier vérifié | `c-registre-cles-conformes`, `x-sources-absent` |
| `termes.json` et `exceptions.json` se lisent dans `outils/` ; `--termes` et `--exceptions` désignent d'autres fichiers | `c-exception-declaree`, `x-termes-absent` |
| `exceptions.json` absent vaut « aucune exception » | Non jugée : il faudrait appeler le script sans `--exceptions`, donc dépendre de la présence ou non de `outils/exceptions.json`, fichier réel qui n'appartient pas aux essais. |
| Une ligne par faute, `fichier:ligne: règle: explication` ; le script ne s'arrête pas à la première | `f-fautes-dans-plusieurs-fichiers` |
| **H. La cascade** | |
| Un bloc `forme-non-prevue` n'est jugé pour aucune autre règle que les termes et les liens | `f-cascade-forme-non-prevue` |
| Un bloc de code non refermé arrête le jugement des formes pour la fin du fichier | `f-bloc-de-code-non-referme`, `f-cascade-bloc-de-code-non-referme` |
| Hors ces deux cas, toutes les fautes d'un bloc sont dites | `f-cascade-toutes-les-fautes-d-un-bloc` |

## Table de couverture : règle → cas

| Règle (section H) | Cas fautifs qui l'attendent |
|---|---|
| `forme-non-prevue` | `f-adresse-nue`, `f-appel-de-note`, `f-balise-html`, `f-bloc-de-code-non-referme`, `f-cascade-bloc-de-code-non-referme`, `f-cascade-forme-non-prevue`, `f-code-par-retrait`, `f-commentaire-cache`, `f-element-de-liste-de-plusieurs-paragraphes`, `f-element-de-liste-sur-deux-lignes`, `f-en-tete-de-metadonnees`, `f-fichier-commence-par-un-titre-de-niveau-2`, `f-fichier-sans-titre`, `f-formule-en-bloc`, `f-formule-en-ligne`, `f-image-dans-une-ligne`, `f-lien-automatique`, `f-lien-avec-titre`, `f-lien-par-reference`, `f-lien-reduit-a-une-ancre`, `f-ligne-de-paragraphe-barre-verticale`, `f-ligne-de-paragraphe-chevron`, `f-ligne-de-paragraphe-croisillon`, `f-ligne-de-paragraphe-nombre-suivi-d-un-point`, `f-ligne-de-paragraphe-tiret`, `f-ligne-de-paragraphe-trois-accents-graves`, `f-ligne-horizontale`, `f-liste-collee-au-paragraphe`, `f-liste-de-definitions`, `f-liste-imbriquee`, `f-resume-avec-une-liste`, `f-tableau-colle-au-paragraphe`, `f-tableau-ligne-sans-barre-finale`, `f-tableau-sans-ligne-de-separation`, `f-titre-souligne` |
| `marqueur-absent` | `f-annonce-sans-marqueur`, `f-fautes-dans-plusieurs-fichiers`, `f-marqueur-absent`, `f-marqueur-absent-sur-plusieurs-lignes`, `f-marqueur-pas-en-fin`, `f-section-0-sans-marqueur`, `f-tout-fichier-md-est-une-section` |
| `liste-melee` | `f-liste-melee` |
| `annonce-absente` | `f-annonce-absente-apres-une-liste`, `f-annonce-absente-bloc-de-code`, `f-annonce-absente-citation-en-retrait`, `f-annonce-absente-image`, `f-annonce-absente-liste` |
| `etat-inconnu` | `f-cascade-toutes-les-fautes-d-un-bloc`, `f-etat-inconnu`, `f-etat-sans-accent`, `f-fautes-dans-plusieurs-fichiers`, `f-liste-element-etat-inconnu`, `f-tableau-etat-inconnu` |
| `transition-mal-placee` | `f-transition-dans-un-tableau`, `f-transition-dans-une-liste`, `f-transition-sur-un-paragraphe-d-annonce` |
| `transitions-trop-nombreuses` | `f-trois-transitions` |
| `source-absente` | `f-source-absente`, `f-tableau-source-absente` |
| `etats-meles` | `f-etats-meles-dans-un-element`, `f-etats-meles-dans-un-paragraphe` |
| `tableau-sans-colonne` | `f-tableau-colonne-pas-en-dernier`, `f-tableau-sans-colonne` |
| `tableau-barre-verticale` | `f-tableau-barre-echappee` |
| `cle-absente` | `f-cascade-toutes-les-fautes-d-un-bloc`, `f-cle-absente`, `f-tableau-cle-absente` |
| `cle-hors-convention` | `f-cle-hors-convention-accent`, `f-cle-hors-convention-citee`, `f-cle-hors-convention-livre-avec-suffixe`, `f-cle-hors-convention-majuscule`, `f-cle-hors-convention-pascal-date-a-l-envers`, `f-cle-hors-convention-pascal-sans-date`, `f-cle-hors-convention-prefixe-inconnu`, `f-cle-hors-convention-soulignement` |
| `cle-en-double` | `f-cle-en-double` |
| `registre-incomplet` | `f-registre-claude-issued-autre-date`, `f-registre-claude-sans-issued`, `f-registre-livre-sans-isbn`, `f-registre-nemeton-commit-abrege`, `f-registre-nemeton-sans-url`, `f-registre-nemeton-sans-version`, `f-registre-pascal-issued-annee-seule`, `f-registre-pascal-issued-autre-date`, `f-registre-pascal-sans-issued`, `f-registre-sans-id`, `f-registre-sans-title`, `f-registre-sans-type`, `f-registre-texte-sans-accessed`, `f-registre-texte-sans-url` |
| `citation-hors-marqueur` | `f-citation-dans-le-texte`, `f-citation-dans-un-titre`, `f-citation-entre-crochets-dans-le-texte` |
| `renvoi-au-livre-incomplet` | `f-renvoi-au-livre-apres-une-autre-source`, `f-renvoi-au-livre-chapitre-sans-espace`, `f-renvoi-au-livre-chapitre-sans-nombre`, `f-renvoi-au-livre-citation-avec-arobase`, `f-renvoi-au-livre-citation-avec-point-virgule`, `f-renvoi-au-livre-citation-vide`, `f-renvoi-au-livre-dans-une-cellule`, `f-renvoi-au-livre-sans-chapitre`, `f-renvoi-au-livre-sans-citation`, `f-renvoi-au-livre-sans-rien` |
| `terme-interdit` | `f-cascade-bloc-de-code-non-referme`, `f-cascade-forme-non-prevue`, `f-cascade-toutes-les-fautes-d-un-bloc`, `f-exception-pour-un-autre-fichier`, `f-g1-citation-en-retrait-puis-texte-sans-june`, `f-g1-june-a-la-seconde-occurrence`, `f-g1-june-dans-une-autre-section`, `f-g1-sans-june`, `f-g1-titre-puis-texte-sans-june`, `f-resume-g1-sans-june`, `f-resume-terme-interdit`, `f-terme-01-trm`, `f-terme-02-g1-sans-breve`, `f-terme-03-g1-avec-caron`, `f-terme-04-college`, `f-terme-05-colleges`, `f-terme-06-college-sans-accent`, `f-terme-07-colleges-sans-accent`, `f-terme-08-colleges-en-capitales`, `f-terme-09-jeton-gfg`, `f-terme-10-jetons-gfg`, `f-terme-11-token-gfg`, `f-terme-12-tokens-gfg`, `f-terme-13-jeton-de-gouvernance`, `f-terme-14-jetons-de-gouvernance`, `f-terme-15-jeton-de-gouvernance-autre-casse`, `f-terme-16-jeton-de-services`, `f-terme-17-jetons-de-services`, `f-terme-18-monnaie-libre`, `f-terme-19-monnaies-libres`, `f-terme-20-monnaie-libre-autre-casse`, `f-terme-21-livre-blanc`, `f-terme-22-livres-blancs`, `f-terme-23-livre-blanc-en-capitales`, `f-terme-avec-espace-insecable`, `f-terme-avec-espaces-multiples`, `f-terme-avec-gras`, `f-terme-avec-italique`, `f-terme-dans-la-citation-d-une-autre-source`, `f-terme-dans-le-texte-d-un-lien`, `f-terme-dans-un-bloc-de-code`, `f-terme-dans-un-titre`, `f-terme-dans-une-cellule`, `f-terme-dans-une-citation-en-retrait`, `f-terme-dans-une-legende`, `f-terme-dans-une-liste`, `f-terme-en-forme-decomposee`, `f-terme-sur-deux-lignes`, `f-terme-sur-deux-lignes-de-citation-en-retrait`, `f-vivreenforet-capitales-avec-accent`, `f-vivreenforet-capitales-en-trois-mots`, `f-vivreenforet-casse-melee`, `f-vivreenforet-majuscules-initiales`, `f-vivreenforet-minuscules-sans-accent`, `f-vivreenforet-traits-d-union`, `f-vivreenforet-un-mot-avec-accent`, `f-vivreenforet-un-mot-en-minuscules` |
| `exception-inexacte` | `f-exception-expression-introuvable`, `f-exception-fichier-absent`, `f-exception-nombre-depasse`, `f-exception-nombre-insuffisant` |
| `lien-casse` | `f-cascade-forme-non-prevue`, `f-cascade-toutes-les-fautes-d-un-bloc`, `f-fautes-dans-plusieurs-fichiers`, `f-image-absente`, `f-lien-casse`, `f-lien-casse-avec-ancre`, `f-resume-lien-casse` |
