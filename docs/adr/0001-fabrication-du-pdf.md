# ADR 0001 — Fabrication du PDF

- **Date :** 2026-12-01
- **Statut :** proposée (version 1), à critiquer par le contradicteur puis à trancher par Pascal
- **Proposée par :** Claude (orchestrateur)
- **Tranchée par :** Pascal

## La décision en une phrase

Le PDF est fabriqué par Pandoc et XeLaTeX à partir des fichiers de `livre/`, pris dans l'ordre de leurs noms ; les marqueurs s'y impriment tels qu'ils sont écrits, clés visibles, et une table des sources tirée du registre clôt le volume ; la fabrication tourne dans le dépôt à chaque fusion, compare ce que Pandoc lit à ce que le script de vérification a lu, et le PDF n'est jamais déposé dans le dépôt.

## Contexte

Le brief prévoit « un PDF, produit à partir de ces fichiers, pour la lecture et la diffusion », et renvoie l'outil à une décision au crible FRANCE. La spécification la numérote 0001. Pascal a demandé le 01/12/2026 qu'elle soit instruite maintenant, en parallèle de la rédaction (`pilotage/journal.md`).

Trois choses la rendent pressante :

- **La première page enseigne une lecture.** La section 0 apprend au lecteur à lire un marqueur et à chercher une clé dans le registre. Si le PDF affiche autre chose que ce qu'elle décrit, elle devient fausse.
- **Le script de vérification imite Pandoc sans l'être.** Quatre relectures de la mission 003 ont chacune cherché une ligne que le script lit comme une forme et Pandoc comme une autre ; trois en ont trouvé. Le risque restant est écrit en tête de `outils/verifier.py`, et le relecteur de la mission 003 a renvoyé la question à cette décision.
- **Plusieurs phrases du document attendent cette décision** : le titre et le sous-titre n'ont pas de fichier ; les sections non écrites sont réduites à leur titre ; les lignes de code longues débordent.

Constats, faits le 01/12/2026 dans la session de l'orchestrateur (essais jetables, hors dépôt) :

| Constat | Comment |
|---|---|
| Pandoc 3.1.3 et XeLaTeX (TeX Live 2023) fabriquent un PDF de 8 pages à partir des sections 0 et 3 en un peu plus de 2 secondes | `pandoc … --pdf-engine=xelatex`, polices DejaVu |
| Sans traitement des citations, un marqueur s'imprime « — *existe* [@clé ; @clé] », l'état en italique, les clés lisibles | Même commande, sans `--citeproc` |
| Avec traitement des citations et le registre, le même marqueur s'imprime « — *existe* (Obstétar 2026s ; Obstétar 2026u) » : les clés disparaissent, trente décisions de Pascal ne se distinguent plus que par une lettre | Même commande, avec `--citeproc --bibliography livre/sources.json` |
| Le tableau des douze familles (quatre colonnes) s'imprime en tableau, sur plusieurs pages, chaque ligne avec son état | Lecture du PDF par `pdftotext` |
| Non vérifié : la présence de Pandoc et de XeLaTeX sur les machines de GitHub Actions ; le rendu d'un schéma Mermaid ; le rendu d'une image | — |

## Options considérées

**L'outil**

| Option | Pour | Contre |
|---|---|---|
| A. Pandoc et XeLaTeX | Libres, installés, anciens et stables ; Pandoc est déjà le lecteur que le script imite ; essayé | TeX Live est lourd à installer (plusieurs centaines de mégaoctets) ; les messages d'erreur de LaTeX sont obscurs |
| B. Pandoc et Typst | Libre, léger, rapide, messages clairs | Jeune ; non installé, non essayé ici ; moins de recul pour le test du successeur |
| C. Pandoc vers une page web, puis un navigateur ou `wkhtmltopdf` | Mise en page par feuille de style, familière | `wkhtmltopdf` n'est plus entretenu ; Chrome n'est pas libre ; pagination moins sûre |
| D. Quarto | Pascal s'en sert déjà pour la méthodologie du tarif NEMETON ; s'appuie sur Pandoc | Une couche de plus à installer et à épingler ; ses propres extensions de syntaxe, que la liste fermée de l'ADR 0002 interdit |
| E. LibreOffice (passage par un fichier de traitement de texte) | Retouche à la main possible | La retouche à la main est justement ce qu'on ne veut pas : le PDF ne serait plus le reflet des fichiers |
| F. Pas de PDF : la page du dépôt suffit | Rien à entretenir | Contredit le brief ; un financeur ou un membre d'une chambre ne lit pas un dépôt |

**L'affichage des sources**

| Option | Pour | Contre |
|---|---|---|
| a. Clés visibles, telles qu'écrites, et table des sources en fin de volume | Le PDF montre ce que la section 0 enseigne et ce que le script vérifie ; chaque décision de Pascal garde son nom daté | Des marqueurs longs, peu élégants ; le lecteur va chercher la clé en fin de volume |
| b. Citations « auteur, année » par Pandoc | Forme savante habituelle | Les clés disparaissent ; « Obstétar 2026s » ne dit rien ; la section 0 devient fausse |
| c. Citations numérotées et bibliographie | Marqueurs courts | Même perte ; le numéro change à chaque source ajoutée |
| d. Clés visibles et cliquables, mises en forme par un filtre | Le meilleur des deux | Un programme de plus à écrire, à essayer et à entretenir ; peut venir plus tard sans rien défaire |

## La décision

1. **L'outil.** Pandoc et XeLaTeX (option A), à des versions épinglées dans le dépôt. Aucune retouche à la main : le PDF est le reflet des fichiers de `livre/`, ou il n'est pas publié.
2. **L'entrée.** Tous les fichiers `.md` de `livre/`, dans l'ordre de leurs noms : sections `00-` à `08-`, puis annexes `annexe-a-` à `annexe-f-` (spécification §3). Chaque fichier commence une page. La fabrication imprime devant chaque titre le numéro tiré du nom du fichier (« 3 », « 4.1 », « Annexe A »), pour que « la section 3 » du texte désigne quelque chose dans le PDF.
3. **Les sources.** Les citations ne sont pas traitées par Pandoc (option a) : les marqueurs s'impriment tels qu'ils sont écrits. La fabrication ajoute en fin de volume une table des sources tirée de `livre/sources.json` : clé, titre, date, et adresse ou ISBN selon le cas. Elle n'est écrite par personne : elle est produite à chaque fabrication.
4. **La couverture.** Le titre « La monnaie du vivant », le sous-titre « Document de référence de la méthode Néméton », le nom de Pascal Obstétar, la date de fabrication, l'état du dépôt dont le PDF est tiré, la version citée du paquet `nemeton` lue dans `livre/nemeton-reference.json`. Ces mentions sont tenues dans un fichier de réglages hors de `livre/`, puisque tout fichier `.md` de `livre/` est une section.
5. **Les sections non écrites.** Une section réduite à son titre s'imprime avec la mention « Cette section n'est pas encore écrite. », ajoutée par la fabrication et absente des fichiers. Tant qu'il en reste une, la couverture porte « Version de travail ».
6. **Le contrôle de concordance.** À chaque fabrication, pour chaque fichier, la suite des formes que Pandoc lit (titre, paragraphe, liste, tableau, citation en retrait, bloc de code, image) est comparée à celle que le script de vérification a lue. Tout écart fait échouer la fabrication et nomme le fichier et la ligne. Le script reste en Python sans dépendance ; c'est la fabrication, non le script, qui appelle Pandoc.
7. **Le contrôle du rendu.** Le texte extrait du PDF contient autant de marqueurs que les fichiers ; sinon la fabrication échoue. Les lignes de code trop longues sont repliées.
8. **Où vit le PDF.** La fabrication tourne à chaque fusion dans `main` et garde le PDF comme pièce jointe de l'exécution. Il n'est jamais déposé dans le dépôt. Une diffusion (une version nommée, datée, publiée) est une décision de Pascal, prise à part ; rien ne se publie seul.
9. **Les limites dites.** Le PDF n'est pas contrôlé par un œil humain à chaque fabrication ; la mise en page est sobre, sans maquette ; l'accessibilité du PDF (structure pour lecteurs d'écran) n'est pas traitée par cette décision.

## Le crible FRANCE

| Lettre | Question | Réponse (une ligne) | Ce que ça coûte | Prêts à payer ? |
|---|---|---|---|---|
| **F**rugale | La solution la plus simple qui tienne ? | Un outil déjà installé et essayé, aucun traitement des citations, aucune maquette | Des marqueurs longs dans le texte imprimé ; une page moins élégante qu'un livre | À trancher par Pascal |
| **R**esponsable | Qui fait quoi ? | La machine fabrique et compare ; le relecteur de chaque section lit le rendu ; Pascal décide de toute diffusion | Un PDF de travail existe à chaque fusion sans que personne l'ait regardé | À trancher par Pascal |
| **A**nticiper | Et si l'imprévu arrive ? | Un écart entre Pandoc et le script arrête la fabrication au lieu de publier un paragraphe sans marqueur | Une fabrication qui échoue pour une forme que le script acceptait : il faudra corriger le texte ou le script ; dépendance à GitHub Actions, service non libre | À trancher par Pascal |
| **N**ovateur | Toutes les idées écoutées ? | Six outils et quatre affichages considérés, dont Quarto, que Pascal pratique, et Typst | Typst, plus léger, est écarté sans avoir été essayé | À trancher par Pascal |
| **C**oût | Que coûte la décision à l'ensemble ? | Une mission pour la fabrication et ses essais, une pour la concordance | Deux missions avant la première diffusion ; TeX Live à installer à chaque exécution, ou une image à épingler | À trancher par Pascal |
| **É**cologique | Que réutilise-t-on, qui pourra réutiliser ? | Pandoc, que le script imite déjà ; le registre, qui devient la table des sources | La chaîne de fabrication ne sert qu'à ce dépôt | — |

## Valeurs sacrifiées

- **L'élégance de la page**, au profit de la preuve visible sous chaque paragraphe.
- **L'habitude de Pascal** (Quarto), au profit d'une chaîne plus courte.
- **La légèreté** (Typst), au profit du recul.

## Ce que cette décision change ailleurs

- **Section 0** : sa phrase « dans le fichier comme sur la page du dépôt, les clés s'affichent telles quelles » vaudra aussi pour le PDF ; elle pourra renvoyer à la table des sources.
- **Spécification** : le critère 7 (ou un critère nouveau) dira que la fabrication réussit ; la liste des ADR passe 0001 à « acceptée ».
- **Script de vérification** : il devra pouvoir dire la suite des formes qu'il a lues (point 6). C'est une mission, à écrire.
- **Rien ne change** dans les fichiers de `livre/` déjà écrits.

## Sources

- `docs/brief.md` (productions ; critique 1 pour le titre) ; `docs/spec.md` §3 et §8.
- `docs/adr/0002-marqueurs-de-source-et-de-statut.md` (formes, registre, limites) ; en-tête de `outils/verifier.py` (« Limites connues »).
- `pilotage/journal.md`, 29/11/2026 et 01/12/2026 : relectures de la mission 003, demande de Pascal du 01/12/2026, relectures des sections 0 et 3 (rendu avec et sans traitement des citations).
- Essais du 01/12/2026 par l'orchestrateur, hors dépôt : Pandoc 3.1.3, XeLaTeX de TeX Live 2023.

## Question de contrôle

Quel problème résout-on, et pour qui ? Que le lecteur du PDF voie, sous chaque paragraphe, le même état et les mêmes sources que ceux que le script a vérifiés et que la première page lui a appris à lire ; et que personne ne publie un PDF que les fichiers ne justifient pas.
