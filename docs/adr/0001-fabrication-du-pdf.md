# ADR 0001 — Fabrication du PDF

- **Date :** 2026-12-01
- **Statut :** proposée (version 2, après la critique du contradicteur et huit décisions de Pascal), à critiquer de nouveau puis à trancher par Pascal
- **Proposée par :** Claude (orchestrateur)
- **Tranchée par :** Pascal

## La décision en une phrase

Le PDF est fabriqué par Quarto à partir des fichiers de `livre/`, sans qu'aucune phrase soit récrite ; il ne compose que les sections écrites, imprime sous chaque paragraphe son état et ses clés, mises en forme et menant à une table des sources tirée du registre ; il est fabriqué et contrôlé sur chaque demande de fusion, avant la validation de Pascal, et porte sur chaque page « Version de travail, non diffusée » tant que Pascal n'a pas décidé une diffusion.

## Contexte

Le brief prévoit « un PDF, produit à partir de ces fichiers, pour la lecture et la diffusion », et renvoie l'outil à une décision au crible FRANCE ([`brief.md`](../brief.md)). La spécification la numérote 0001 ([`spec.md`](../spec.md) §8). Pascal a demandé le 01/12/2026 qu'elle soit instruite maintenant, en parallèle de la rédaction (`pilotage/journal.md` l. 226 et 230).

Une première version proposait Pandoc et XeLaTeX, des marqueurs imprimés tels qu'écrits, une page par section même vide, et un PDF gardé comme pièce jointe à chaque fusion. Le contradicteur l'a critiquée le 01/12/2026 en six points, essais à l'appui (`pilotage/journal.md`, ligne du contradicteur du 01/12/2026). L'orchestrateur a dit l'écart à Pascal : cette version servait l'accord du script et de Pandoc plus que le lecteur du PDF. Les questions de sens ont été posées à Pascal une par une ; ses huit réponses font la décision ci-dessous.

Constats, chacun avec sa provenance :

| Constat | Provenance |
|---|---|
| Pandoc 3.1.3 et XeLaTeX (TeX Live 2023) fabriquent un PDF à partir des sections 0 et 3 en quelques secondes | Essai de l'orchestrateur du 01/12/2026, hors dépôt |
| Un style de citation à clé visible garde les clés dans le texte, les rend cliquables et tire la table des sources du registre | Essai du contradicteur du 01/12/2026, hors dépôt (Pandoc, non Quarto) |
| Imprimées telles qu'écrites, les clés sont coupées en fin de ligne une fois sur deux | Même essai |
| Sans renvoi imprimé, 30 sources sur 45 (les décisions de Pascal) n'offrent au lecteur aucune preuve | Même essai ; `livre/sources.json` |
| 14 fichiers sur 16 sont réduits à leur titre ; une page par fichier donne 14 pages vides sur 27 | Même essai ; `livre/` |
| La section 0 contient un lien vers `sources.json` et deux liens vers d'autres sections, morts dans un PDF fabriqué sans traitement | `livre/00-avertissement.md` l. 17, 27 et 73 |
| Deux titres du registre contiennent « livre blanc », terme refusé dans le document | `livre/sources.json`, clés `pascal-2026-11-28-titre-et-avertissement` et `pascal-2026-12-01-avertissement-ne-se-presente-pas-comme` |
| Sur un dépôt public, la pièce jointe d'une exécution se télécharge avec n'importe quel compte GitHub, et seulement avec un compte | Documentation de GitHub, rapportée par le contradicteur ; non revérifiée par l'orchestrateur |
| **Non vérifié : Quarto.** Il n'est pas installé dans la session de l'orchestrateur et n'a pu y être récupéré. Aucun essai de cette décision n'a été fait avec lui | — |
| Non vérifié : la présence de Quarto et de ses polices sur les machines de GitHub ; le rendu d'un schéma ou d'une image | — |

## Options considérées

**L'outil**

| Option | Pour | Contre |
|---|---|---|
| A. Pandoc et XeLaTeX | Libres, essayés ici ; Pandoc est le lecteur que le script imite | Une chaîne de plus pour Pascal, qui fabrique déjà ses autres documents autrement |
| B. Pandoc et Typst | Libre, léger | Jeune ; non essayé |
| C. Page web puis navigateur | Feuille de style familière | Outils non entretenus ou non libres ; pagination moins sûre |
| **D. Quarto** | Libre ; s'appuie sur Pandoc ; Pascal s'en sert déjà pour la méthodologie du tarif NEMETON : une seule chaîne pour ses travaux | Non essayé ici ; a ses propres conventions d'écriture, que la liste fermée de l'ADR 0002 n'admet pas |
| E. Traitement de texte | Retouche à la main | Le PDF ne serait plus le reflet des fichiers |
| F. Pas de PDF | Rien à entretenir | Contredit le brief |

**Les sections non écrites** : une page par section vide ; ne rien en montrer ; **une page « État du document »**.

**Les phrases qui ne valent que pour le dépôt** : laisser les liens morts ; laisser la fabrication adapter le texte ; **ne récrire aucune phrase et corriger le texte du dépôt**.

**La table des sources** : sans notes ni renvois ; avec toutes les notes de travail ; **sans notes, avec le renvoi qui prouve chaque décision**.

**La concordance** : à l'œil ; un signalement sans blocage ; **un contrôle bloquant au grain du marqueur**.

**Les clés** : toujours libres ; gelées dès maintenant ; **libres jusqu'à la première diffusion, figées ensuite**.

## La décision

Chaque point porte la ligne du journal où Pascal l'a tranché.

1. **Un seul PDF, aux clés visibles et composées** (l. 243). Sous chaque paragraphe, l'état et les clés s'impriment. Les clés sont en petit corps, ne sont jamais coupées, et chacune mène à sa ligne dans la table des sources. Une édition allégée pour les financeurs pourra être décidée plus tard, à part.
2. **L'outil est Quarto** (l. 244), sans essai comparatif. Le premier travail de la mission de fabrication est de l'essayer sur les deux sections écrites et de dire aussitôt à Pascal ce qui coince. Si une convention de Quarto contredit une décision acceptée, la question remonte à Pascal ; la mission ne la tranche pas.
3. **Quand, et pour qui** (l. 245). Le PDF est fabriqué sur chaque demande de fusion, pour le relecteur et pour Pascal au moment de valider. Il est conservé peu de temps ; la mission propose un nombre de jours. Il n'est jamais déposé dans le dépôt.
4. **La mention de chaque page** (l. 245). Chaque page porte « Version de travail, non diffusée » et l'état du dépôt dont elle est tirée, tant que Pascal n'a pas décidé une diffusion, quel que soit le nombre de sections écrites.
5. **La diffusion** (l. 245). Une diffusion est toute remise du PDF, ou de son lien, à quelqu'un hors de l'équipe. C'est une décision de Pascal, prise à part, après trois choses : une lecture entière par lui, le choix de la licence (ADR 0004, à instruire), et la question posée à un juriste.
6. **Les sections non écrites** (l. 246). Le PDF ne compose que les sections écrites. Juste après la première page, une seule page « État du document » donne les seize titres dans l'ordre, chacun suivi de « écrite » ou « à venir ». Un renvoi vers une section à venir mène à cette page. Cette page est tirée des fichiers par la fabrication ; personne ne la rédige.
7. **Aucune phrase récrite** (l. 247). Le texte du PDF est exactement celui du dépôt. Les liens entre sections deviennent des renvois internes au PDF, sans changement de mots. Une phrase qui ne vaut que pour l'une des deux formes se corrige dans le dépôt, par une demande de fusion validée par Pascal. Première application : la phrase de la section 0 sur le registre.
8. **La table des sources** (l. 248). En fin de volume, tirée de `livre/sources.json` à chaque fabrication. Pour chaque source : la clé, le titre, l'auteur, la date, et l'adresse ou l'ISBN s'il y en a. Les notes de travail ne s'impriment pas. Pour une décision, la table ajoute le renvoi qui la prouve : fichier du dépôt et ligne, tirés du champ des renvois du registre. Les deux titres qui contiennent « livre blanc » s'impriment tels quels.
9. **Le contrôle de concordance** (l. 249). Sur chaque demande de fusion, avant la validation de Pascal. Il relève dans le dépôt les marqueurs de chaque section, avec leur état et leurs clés ; il relit le PDF fabriqué et y cherche les mêmes, dans le même ordre ; il vérifie que chaque clé du PDF mène à une ligne de la table. Un écart bloque la fusion. Il ne dit rien de la mise en page : le relecteur regarde le PDF.
10. **Les clés** (l. 250). Avant la première diffusion, elles peuvent être renommées, et Pascal les relit avec les titres de la table. À partir de la première diffusion, une clé ne change plus et n'est jamais réutilisée ; une décision remplacée reçoit une nouvelle clé, l'ancienne reste au registre, marquée « remplacée par » ; le script de vérification refuse toute disparition d'une clé diffusée.

**Ce qui est laissé à la mission de fabrication**, parce que cela ne touche pas au sens : le format A4 ; la couverture (titre, sous-titre, nom de Pascal, état du dépôt, version citée du paquet `nemeton` lue dans `livre/nemeton-reference.json`) ; le numéro imprimé devant chaque titre, tiré du nom du fichier ; le repli des lignes de code trop longues ; l'épinglage des versions de Quarto et des polices, par un mécanisme écrit et essayé. La mission dit ses choix à Pascal ; s'il y voit une question de sens, elle lui revient.

## Les limites dites

- **Quarto n'a pas été essayé.** Toute cette décision repose, pour l'outil, sur des essais faits avec Pandoc seul. Il se peut que le point 1 (clés jamais coupées), le point 6 (page tirée des fichiers) ou le point 9 (relire les marqueurs dans le PDF) demandent avec Quarto un travail que personne n'a mesuré.
- **Le PDF d'une demande de fusion reste téléchargeable par tout compte GitHub** pendant sa conservation, parce que le dépôt est public. Le texte qu'il compose est déjà lisible sur le dépôt ; la mention de chaque page est la seule garde. Si Pascal veut qu'aucun PDF ne soit accessible hors de l'équipe, il faut un autre lieu de fabrication : à trancher par Pascal.
- **Les titres et les clés du registre deviennent du texte publié** que le script ne contrôle pas comme tel. Ils sont relus par Pascal avant toute diffusion (points 5 et 10).
- **La page « État du document », la couverture et la mention de chaque page** sont produites par la fabrication, hors du script de vérification. Leurs mots fixes sont écrits dans cette décision ou dans la fiche de mission, et nulle part ailleurs.
- **La mise en page n'est contrôlée par aucune machine.**
- **L'accessibilité du PDF** (structure pour lecteurs d'écran) n'est pas traitée.
- **Dépendance à GitHub Actions**, service non libre, pour la fabrication sur les demandes de fusion.

## Le crible FRANCE

| Lettre | Question | Réponse (une ligne) | Ce que ça coûte | Prêts à payer ? |
|---|---|---|---|---|
| **F**rugale | La solution la plus simple qui tienne ? | Un outil que Pascal pratique déjà, un seul PDF, aucune récriture | Un contrôle de concordance et une table des sources à écrire | Oui (l. 243, 244, 249) |
| **R**esponsable | Qui fait quoi ? | La machine fabrique et compare ; le relecteur regarde le rendu ; Pascal valide avec le PDF sous les yeux et décide seul de toute diffusion | Pas de PDF à jour à envoyer d'un clic | Oui (l. 245) |
| **A**nticiper | Et si l'imprévu arrive ? | Un marqueur perdu bloque la fusion ; une clé diffusée ne disparaît plus | Une fusion peut être bloquée par un défaut de l'outil et non du texte ; une clé maladroite reste | Oui (l. 249, 250) |
| **N**ovateur | Toutes les idées écoutées ? | Six outils considérés ; la critique du contradicteur a changé cinq points sur neuf | Quarto retenu sans avoir été essayé | Oui (l. 244) |
| **C**oût | Que coûte la décision à l'ensemble ? | Deux missions (fabrication, concordance), une correction de la section 0, une évolution du script pour les clés figées | Du travail d'outillage avant que la rédaction soit finie | À trancher par Pascal en acceptant cette décision |
| **É**cologique | Que réutilise-t-on, qui pourra réutiliser ? | Quarto, déjà en usage chez Pascal ; le registre, qui devient la table des sources | — | — |

## Valeurs sacrifiées

- **La disponibilité** : pas de PDF public toujours à jour, au profit d'un document que rien ne fait sortir sans Pascal.
- **La certitude sur l'outil** : Quarto est retenu sans essai, au profit d'une seule chaîne pour les travaux de Pascal.
- **La liberté de renommer** les clés après diffusion, au profit de versions comparables source à source.
- **La brièveté de la table des sources**, au profit de la preuve visible de chaque décision.

## Ce que cette décision change ailleurs

- **Section 0** : sa phrase sur le registre est corrigée pour valoir sur le dépôt et dans le PDF (point 7), par une demande de fusion validée par Pascal.
- **Termes refusés** : une exception écrite admet « livre blanc » dans les deux titres du registre nommés au contexte (point 8). Sa forme est à préciser par la mission, puisque `outils/exceptions.json` ne connaît aujourd'hui que les fichiers de `livre/`.
- **Script de vérification** : après la première diffusion, il compare les clés du registre à celles de la dernière version diffusée (point 10). Le registre reçoit de quoi marquer une clé « remplacée par ». C'est un complément à l'ADR 0002, à instruire le moment venu.
- **Spécification** : un critère dit que la fabrication et la concordance réussissent sur chaque demande de fusion ; la liste des ADR passe 0001 à « acceptée ».
- **Missions** : fabrication du PDF (Quarto essayé d'abord) ; contrôle de concordance.
- **Rien ne change** dans la section 3.

## Sources

- `docs/brief.md` (productions) ; `docs/spec.md` §3 et §8.
- `docs/adr/0002-marqueurs-de-source-et-de-statut.md` (formes, registre, termes) ; en-tête de `outils/verifier.py` (« Limites connues »).
- `pilotage/journal.md`, 01/12/2026 : l. 226 et 230 (demande de Pascal), critique du contradicteur, écart de l'orchestrateur, l. 243 à 250 (les huit décisions de Pascal).
- Essais du 01/12/2026, hors dépôt : orchestrateur (Pandoc 3.1.3, XeLaTeX de TeX Live 2023) ; contradicteur (style de citation à clé visible).

## Question de contrôle

Quel problème résout-on, et pour qui ? Que le relecteur, puis Pascal, puis un jour le lecteur, lisent dans le PDF exactement le texte du dépôt, avec sous chaque paragraphe le même état et les mêmes sources, chacune menant à sa preuve ; et que ce PDF ne quitte l'équipe que par une décision de Pascal.
