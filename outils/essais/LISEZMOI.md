# Cas d'essai du vérificateur (mission 002)

Ces dossiers jugent `outils/verifier.py` (mission 003) sur pièces. Les règles viennent de
l'[ADR 0002](../../docs/adr/0002-marqueurs-de-source-et-de-statut.md), points 2 à 8, et de la
[spécification](../../docs/spec.md), §6, critères 1, 2 et 5. Ce fichier ne fixe que ce que l'ADR
ne dit pas et dont les essais ont besoin : **le contrat supposé** entre le script et ses essais.
Tout ce qui est marqué « hypothèse » est à confirmer par l'orchestrateur, puis par Pascal.

Lancer les essais, depuis la racine du dépôt : `python3 -m unittest outils/test_verifier.py`

## Un cas = un dossier

| Fichier | Rôle |
|---|---|
| `*.md` | Les sections à vérifier (une section par fichier, spec §3) |
| `sources.json` | Le registre des sources, CSL JSON : une liste d'objets, la clé est le champ `id` |
| `exceptions.json` | Facultatif : liste d'objets `{"fichier", "expression", "occurrences"}` (ADR, point 7) |
| `attendu.json` | Le résultat attendu, **écrit à la main** : `verdict`, `code`, `violations` (règle et fichier), `pourquoi`, et `provisoire` quand le cas dépend d'une valeur provisoire |

Les dossiers `c…` sont conformes, les dossiers `f…` sont fautifs. Les sources des registres
d'essai sont fictives, sauf la notice du livre. **On n'adapte jamais un cas pour qu'il passe**
(fiche de mission 002) : si le script et un cas se contredisent, la question remonte.

## Contrat supposé

**Appel.** `python3 outils/verifier.py <dossier>` vérifie les `*.md` du dossier, avec
`<dossier>/sources.json` et, s'il existe, `<dossier>/exceptions.json`. Sans argument (c'est la
forme de `.claude/test-command`), le script vérifie `livre/` avec `livre/sources.json` et
`outils/exceptions.json` (ADR, points 5, 7 et 8) ; cette forme n'est pas essayée ici, `livre/`
n'existant pas encore.

**Code de retour.** `0` si aucune règle n'est violée ; `1` s'il y a au moins une violation.
Tout autre code (dossier introuvable, registre illisible…) n'est pas essayé : l'ADR n'en dit rien.

**Messages.** Une ligne par violation, sur la sortie standard ou la sortie d'erreur :

    <fichier>:<ligne>: <règle>: <explication libre>

Le numéro de ligne est facultatif (`<fichier>: <règle>: …`). Les essais jugent le code de
retour, l'ensemble exact des règles nommées, et le fichier nommé pour chaque règle ; ils ne
jugent ni le numéro de ligne, ni l'explication, ni le nombre de lignes par règle. Une ligne de
cette forme qui nomme une règle absente du tableau ci-dessous fait échouer l'essai. Le script
ne s'arrête pas à la première faute.

**Message final.** Quand le dossier est conforme, la dernière ligne non vide de la sortie
standard contient « forme vérifiée, fond non vérifié » (ADR, point 8). Quand il est fautif, les
essais ne jugent pas ce message (voir les questions ouvertes).

## Noms des règles

| Règle | Ce qu'elle refuse | Origine | Cas |
|---|---|---|---|
| `marqueur-absent` | Un paragraphe qui ne se termine pas par un marqueur | ADR 2 | f01, f02, f23 |
| `etat-inconnu` | Un état hors de : existe, spécifié, projeté, ouvert, abandonné (et `transition`) | ADR 1 et 2 | f03, f23 |
| `source-absente` | Un état valide sans aucune citation (sauf `transition`) | spec §6 critère 1 | f04 |
| `etats-meles` | Deux marqueurs dans un même paragraphe | ADR 4 | f22 |
| `cle-absente` | Une clé citée sans entrée dans le registre | ADR 5 et 8 | f05, f10 |
| `cle-hors-convention` | Une clé du registre hors des formes `nemeton-…`, `livre`, `pascal-AAAA-MM-JJ-sujet`, `claude-AAAA-MM-JJ-sujet`, `texte-…` ; fichier nommé : `sources.json` | ADR 5 (hypothèse) | f06 |
| `tableau-sans-colonne` | Un tableau dont la dernière colonne n'est pas « État et sources » | ADR 3 | f07 |
| `tableau-barre-verticale` | Une barre verticale dans la cellule « État et sources » : échappée (`\|`), ou nue, la ligne ayant alors plus de cellules que l'en-tête | ADR 3 | f08, f09 |
| `terme-interdit` | Une expression interdite, hors exception | ADR 7, spec §6 critère 2 | f11 à f17, f19 |
| `exception-inexacte` | Une exception dont le nombre d'occurrences déclaré n'est pas le nombre trouvé ; cette règle remplace alors `terme-interdit` pour cette expression dans ce fichier | ADR 7 | f18 |
| `lien-casse` | Un lien interne vers un fichier qui n'existe pas | spec §6 critère 5 | f20, f23 |
| `transitions-trop-nombreuses` | Plus de deux paragraphes `— *transition*` dans une section — **plafond provisoire** | ADR 6 | f21 |

## Hypothèses prises pour pouvoir écrire les cas

- **Paragraphe** : un bloc de texte séparé par des lignes vides, qui n'est ni un titre (`#`) ni un tableau.
- **Section** : un fichier. Les cas de transition tiennent aussi si la section est le titre de niveau 2.
- **Résumé** : le fichier `01-resume.md`, dont le titre est « 1. Résumé ».
- **Cellule de tableau** : l'état en italique puis les citations, sans tiret devant.
- **Expressions interdites essayées** : « VIVRE EN FORÊT », « collèges » (hors « collège scientifique »), « monnaie libre », « jeton GFG », « livre blanc », « TRM », « G1 ». La liste complète et sa casse restent à écrire par la mission 003.
- **Exception** : elle vaut pour un fichier (chemin relatif au dossier vérifié) et une expression.

## Ce que ces cas ne couvrent pas

Voir le rendu de la mission 002 : listes à puces, citations en retrait et blocs de code ;
ancres (`#…`) et chemins entre accents graves ; champs obligatoires du registre ; localisateur
obligatoire pour `@livre` ; exception déclarée mais introuvable ; registre absent ou illisible ;
clé en double ; message final quand le dossier est fautif ; appel sans argument.
