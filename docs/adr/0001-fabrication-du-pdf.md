# ADR 0001 — Fabrication du PDF

- **Date :** 2026-12-01
- **Statut :** acceptée par Pascal le 2026-12-01 (version 3, après trois lectures du contradicteur et seize décisions de Pascal)
- **Proposée par :** Claude (orchestrateur)
- **Tranchée par :** Pascal

## La décision en une phrase

Le PDF est fabriqué par Quarto à partir des fichiers de `livre/`, sans qu'aucune phrase soit récrite ; il s'ouvre sur une page de titre, ne compose que les sections écrites, imprime chaque marqueur avec son état et ses clés, mises en forme et menant à une table des sources tirée du registre ; GitHub le fabrique et le contrôle sur chaque demande de fusion sans le conserver, l'orchestrateur le remet à Pascal pour sa validation, et chaque page porte « Version de travail, non diffusée » tant que Pascal n'a pas décidé une diffusion.

## Contexte

Le brief prévoit « un PDF, produit à partir de ces fichiers, pour la lecture et la diffusion », et renvoie l'outil à une décision au crible FRANCE ([`brief.md`](../brief.md)). La spécification la numérote 0001 ([`spec.md`](../spec.md) §8). À la question de Pascal sur le début de la fabrication du PDF (`pilotage/journal.md` l. 226), l'orchestrateur a proposé de l'instruire maintenant, en parallèle de la rédaction ; Pascal l'a décidé le 01/12/2026 (l. 230).

Trois versions :

- **Version 1** : Pandoc et XeLaTeX, marqueurs imprimés tels qu'écrits, une page par section même vide, PDF gardé comme pièce jointe à chaque fusion. Critiquée en six points par le contradicteur (journal l. 241). Écart dit à Pascal (l. 242) : elle servait l'accord du script et de Pandoc plus que le lecteur du PDF.
- **Version 2** : écrite d'après huit décisions de Pascal (l. 243 à 250). Critiquée par le contradicteur (l. 252) : tient avec corrections ; mots ajoutés ou perdus, constats faux, cinq questions de sens sans réponse. Deux écarts dits à Pascal (l. 253).
- **Version 3**, celle-ci : corrigée, et complétée par six décisions de Pascal (l. 254 à 259) ; relue pour sa fidélité par le contradicteur (l. 261), puis corrigée encore, avec deux décisions de Pascal (l. 263 et 264).

Constats, chacun avec sa provenance :

| Constat | Provenance |
|---|---|
| Quarto 1.11.9 (qui embarque Pandoc 3.10 et se sert du XeLaTeX présent) fabrique les sections 0 et 3 en 20 pages A4 en 9 secondes | Essai du contradicteur du 01/12/2026, hors dépôt (`pip install quarto-cli`) |
| Les 76 marqueurs des deux sections se relisent dans le PDF, dans l'ordre, tableaux compris, par `pdftotext -raw` ; dans les deux autres modes de `pdftotext`, l'ordre casse | Même essai |
| Les 99 liens de clé du PDF mènent tous à une ligne de la table des sources ; cela se lit dans les liens du PDF, pas dans son texte | Même essai (pypdf) |
| Une clé coupée en fin de ligne se relit altérée (« qui-ecrit-et-qui-decide » devient « qui-ecrit-etqui-decide ») | Même essai |
| Rendue insécable, une longue clé déborde d'un tableau aux largeurs par défaut ; élargir la dernière colonne règle le cas essayé. La plus longue clé fait 56 caractères | Même essai |
| Quarto ne convertit pas les liens entre fichiers ; en projet « livre », il exige un fichier d'accueil et numérote les sections à sa façon ; il n'imprime pas un bloc de schéma en schéma ; il récrit certaines suites de signes même dans du code en ligne | Même essai |
| Sans renvoi imprimé, 30 sources sur 45 (les décisions de Pascal) n'offrent au lecteur aucune preuve ; 19 de ces 30 ont deux ou trois renvois | `livre/sources.json` |
| Les 51 renvois du registre sont justes au 01/12/2026 (mots retrouvés à la ligne dite) ; 14 visent `docs/brief.md` | Relevé du contradicteur |
| 14 fichiers de `livre/` sur 16 sont réduits à leur titre | `livre/` |
| Les deux sections écrites portent dix liens : deux vers une autre section, un vers l'adresse du dépôt, sept vers des fichiers du dépôt qui ne sont pas des sections | `livre/00-avertissement.md` l. 17, 21, 27, 73, 77, 79 ; `livre/03-mesurer-la-methode-nemeton.md` l. 11 |
| Quatre titres du registre citent un terme refusé (« livre blanc » deux fois, « monnaie libre », « collège ») ; une clé porte « trm » | `livre/sources.json` ; `outils/termes.json` |
| Sur GitHub, la pièce jointe d'une exécution se télécharge avec un compte connecté ayant accès en lecture, et se conserve 90 jours par défaut : c'est le motif de la décision de la l. 254 | Documentation de GitHub, lue par le contradicteur ; la page ne nomme pas le cas des dépôts publics |
| Non vérifié : Quarto et ses polices sur les machines de GitHub, et leur épinglage ; la version de Quarto dont Pascal se sert ; le rendu d'une image ou d'un schéma ; les tableaux autres que celui de la section 3 ; les lignes trop pleines ; l'accessibilité | — |

## Options considérées

**L'outil**

| Option | Pour | Contre |
|---|---|---|
| A. Pandoc et XeLaTeX | Libres, essayés ; Pandoc est le lecteur que le script imite | Une chaîne de plus pour Pascal |
| B. Pandoc et Typst | Libre, léger | Jeune ; non essayé |
| C. Page web puis navigateur | Feuille de style familière | Outils non entretenus ou non libres ; pagination moins sûre |
| **D. Quarto** | Libre ; s'appuie sur Pandoc ; Pascal s'en sert déjà pour la méthodologie du tarif NEMETON ; essayé sur les deux sections | A ses propres conventions d'écriture, que la liste fermée de l'ADR 0002 n'admet pas |
| E. Traitement de texte | Retouche à la main | Le PDF ne serait plus le reflet des fichiers |
| F. Pas de PDF | Rien à entretenir | Contredit le brief |

Pour chacune des autres questions, les options écartées et leur prix ont été dits à Pascal avant sa réponse ; ils sont au journal, à la ligne citée sous chaque point.

## La décision

Chaque point porte la ligne du journal où Pascal l'a tranché. Ce qui n'en porte pas est une proposition de l'orchestrateur, que Pascal tranche en acceptant ou non cette décision.

1. **Un seul PDF, aux clés visibles et composées** (l. 243). Les clés sont en petit corps, ne sont pas coupées, sont cliquables, et mènent à une table des sources en fin de volume, tirée du registre. Une édition allégée pour les financeurs pourra être décidée plus tard, à part. Rappel, hors de la parole de Pascal : chaque marqueur s'imprime là où l'ADR 0002 le place, en fin de paragraphe, d'élément de liste ou de ligne de tableau ; « non coupées » vaut pour les clés des marqueurs, non pour une clé montrée en exemple dans un bloc de code.
2. **L'outil est Quarto** (l. 244), sans essai comparatif.
3. **Où le PDF est fabriqué** (l. 245, précisée par l. 254). GitHub fabrique le PDF sur chaque demande de fusion et passe le contrôle de concordance, mais ne conserve pas le fichier. Le PDF que le relecteur et Pascal lisent est fabriqué par l'orchestrateur, au même état du dépôt et avec les mêmes versions d'outils, et remis à Pascal dans la conversation.
4. **La mention de chaque page** (l. 245). Chaque page porte « Version de travail, non diffusée » et l'état du dépôt dont elle est tirée, tant que Pascal n'a pas décidé une diffusion, quel que soit le nombre de sections écrites.
5. **La diffusion** (l. 245). Une diffusion est toute remise du PDF, ou de son lien, à quelqu'un hors de l'équipe. C'est une décision de Pascal, prise à part, après trois choses : une lecture entière par lui, le choix de la licence (décision à instruire), et la question posée à un juriste.
6. **La page de titre** (l. 256 et 257). Elle porte trois lignes et rien d'autre : « La monnaie du vivant », « Document de référence de la méthode Néméton », « Pascal Obstétar ». La fabrication les prend là où ils sont déjà écrits ; un contrôle bloque si la page de titre et la section 0 ne disent pas la même chose. La mention de chaque page y figure.
7. **L'ordre et les sections non écrites** (l. 246, précisée par l. 257). Page de titre, section 0, page « État du document », puis les sections. Le PDF ne compose que les sections écrites. Une seule page « État du document » donne les seize titres dans l'ordre, chacun suivi de « écrite » ou « à venir ». Un renvoi vers une section à venir mène à cette page.
8. **Aucune phrase récrite** (l. 247). Le texte du PDF est exactement celui du dépôt. Les liens entre sections deviennent des renvois internes au PDF, sans changement de mots. La section 0 est corrigée par une demande de fusion validée par Pascal, pour dire que le registre est le fichier `sources.json` du dépôt et que la version imprimée le reproduit dans sa table des sources. Dit à Pascal avec sa réponse : toute phrase qui ne vaut que pour l'une des deux formes doit être écrite pour valoir dans les deux.
9. **Les liens vers les fichiers du dépôt** (l. 259). Un lien vers un fichier qui n'est pas une section garde ses mots et mène, dans le PDF, à l'adresse publique du même fichier sur GitHub, à l'état exact du dépôt dont le PDF est tiré.
10. **La table des sources** (l. 248, corrigée et étendue par l. 255 et 264). Tirée du registre. Pour chaque source : la clé, le titre, l'auteur, la date, et l'adresse ou l'ISBN s'il y en a. Les notes de travail ne s'impriment pas. Pour une décision, la table ajoute le renvoi exact qui la prouve : fichier du dépôt et ligne, tirés du champ des renvois du registre. Dans la table, un terme refusé n'est admis que dans le titre de la décision qui l'écarte : les trois titres concernés (« livre blanc », « monnaie libre », « collège ») s'impriment tels quels, parce qu'ils citent le terme entre guillemets sans l'employer. Le titre de l'entrée `pascal-2026-12-01-avertissement-ne-se-presente-pas-comme`, qui reproduisait la phrase entière de l'avertissement, est raccourci en « Formulation de la première phrase de l'avertissement ».
11. **Le contrôle de concordance** (l. 249, corrigée par l. 263). Au grain du marqueur, sur chaque demande de fusion, avant la validation de Pascal. Il relève dans le dépôt les marqueurs de chaque section, avec leur état et leurs clés ; il relit le PDF fabriqué et y cherche les mêmes, dans le même ordre ; il vérifie que chaque clé du PDF mène à une ligne de la table. Un écart bloque la fusion. Une clé coupée ou tronquée bloque la fusion, comme un marqueur perdu. Le reste de la mise en page (tableau qui déborde sans abîmer une clé, ligne trop pleine, page mal coupée) reste l'affaire du relecteur, qui regarde le PDF.
12. **Les clés** (l. 250, 255 et 258). Avant la première diffusion, elles peuvent être renommées, et Pascal les relit avec les titres de la table ; la clé `texte-bultot-trm` est renommée `texte-bultot-theorie-relative-de-la-monnaie`. À partir de la première diffusion, une clé ne change plus et n'est jamais réutilisée ; une décision remplacée reçoit une nouvelle clé, l'ancienne reste au registre, marquée « remplacée par » ; le script de vérification compare les clés à celles de la dernière version diffusée et refuse toute disparition. Exception écrite : une clé `nemeton-…` désigne un fichier du paquet, non un état de ce fichier ; elle ne change pas d'une version citée à l'autre, et la table imprime pour elle la version citée et l'adresse exacte du fichier à cette version.

**Propositions de l'orchestrateur**, sans ligne de Pascal :

- Le premier travail de la mission de fabrication est de reprendre l'essai de Quarto dans le dépôt et de dire aussitôt à Pascal ce qui coince. Si une convention de Quarto contredit une décision acceptée, la question remonte à Pascal.
- Le PDF n'est jamais déposé dans le dépôt.
- La page « État du document » est tirée des fichiers par la fabrication, sans rédaction.
- La table des sources est refaite à chaque fabrication et imprime toutes les sources du registre, citées ou non ; pour une décision qui a plusieurs renvois (19 sur 30), elle les imprime tous.
- Le contrôle de concordance vérifie aussi que chaque lien du PDF a une cible (points 8 et 9).
- La liste des clés diffusées, que le point 12 compare, vit dans le dépôt.
- La boucle reçoit un passage de plus : le relecteur lit le PDF, et non seulement les fichiers, avant que la section soit soumise à Pascal.

**Laissé à la mission de fabrication**, parce que cela ne touche pas au sens : le format A4 ; le numéro imprimé devant chaque titre, tiré du nom du fichier et non de la numérotation de Quarto ; la largeur des colonnes ; le repli des lignes de code trop longues ; l'épinglage des versions de Quarto et des polices, par un mécanisme écrit et essayé. La mission dit ses choix à Pascal ; s'il y voit une question de sens, elle lui revient. Tout réglage qui demanderait d'écrire dans `livre/` une forme que l'ADR 0002 refuse est exclu.

## Les limites dites

- **« L'équipe » n'est définie nulle part.** Le point 5 en dépend. À trancher par Pascal avant la première diffusion.
- **Le PDF lu par Pascal n'est pas le fichier que GitHub a contrôlé**, mais un jumeau fabriqué à l'identique ; sa remise dépend de la présence de l'orchestrateur (dit à Pascal, l. 254). Rien ne prouve aujourd'hui que les deux fabrications donnent le même fichier : c'est à l'épinglage de le garantir.
- **Aucune machine ne vérifie que le texte du PDF est celui du dépôt hors marqueurs.** La promesse du point 8 n'est contrôlée que pour les marqueurs, la page de titre et les liens.
- **Les renvois imprimés dans la table ne sont contrôlés par aucun script.** Justes aujourd'hui, ils visent des numéros de ligne qui peuvent bouger, notamment dans `docs/brief.md`.
- **Les titres et les clés du registre deviennent du texte publié** que le script ne lit pas : la règle du point 10 sur les termes refusés est tenue par relecture, jusqu'à ce qu'un complément à l'ADR 0002 étende le contrôle au registre. Pascal les relit avant toute diffusion.
- **Les mots fixes ajoutés par la fabrication** sont écrits ici seulement : « Version de travail, non diffusée », « État du document », « écrite » et « à venir ». S'y ajoutent le titre de la table des sources, ses intitulés (dont le libellé du renvoi) et, si elle s'imprime, la marque « remplacée par » : à trancher par Pascal avant la première diffusion.
- **La page « État du document » n'est pas contrôlée par le script de vérification**, et la numérotation des pages change à chaque section ajoutée (dit à Pascal, l. 246).
- **Le dépôt est public** : le texte y est lisible par tous, et chacun peut en fabriquer un PDF. Cette décision règle ce que l'équipe remet, non ce qu'un tiers peut refaire.
- **Quel PDF est diffusé, fabriqué par qui, depuis quel état de `main`** : cette décision ne le dit pas. C'est à trancher par Pascal avec la première décision de diffusion ; les liens du point 9 d'un PDF diffusé devront viser un état de `main`, non celui d'une branche.
- **L'« état du dépôt »** imprimé sur chaque page doit être celui de la branche lue, non l'état provisoire que GitHub fabrique pour une demande de fusion. Aucun PDF de `main` n'existe après une fusion.
- **Les liens du point 9** ne valent que tant que le dépôt reste public et sur GitHub ; sur papier, le lecteur lit le mot sans adresse (dit à Pascal, l. 259).
- **Pour le code, la clé seule ne suffit pas** à identifier une source : il faut lire la version dans la table (dit à Pascal, l. 258).
- **La mise en page n'est contrôlée par aucune machine**, hormis les clés coupées.
- **L'accessibilité du PDF** (structure pour lecteurs d'écran) n'est pas traitée.
- **Dépendance à GitHub Actions**, service non libre, pour la fabrication et le contrôle.

## Le crible FRANCE

| Lettre | Question | Réponse (une ligne) | Ce que ça coûte | Prêts à payer ? |
|---|---|---|---|---|
| **F**rugale | La solution la plus simple qui tienne ? | Un outil que Pascal pratique déjà, un seul PDF, aucune récriture | Un contrôle de concordance, une table des sources et des filtres de liens à écrire | Oui (l. 243, 244, 249) |
| **R**esponsable | Qui fait quoi ? | GitHub fabrique et compare ; le relecteur regarde le rendu ; l'orchestrateur remet le PDF ; Pascal valide avec le PDF sous les yeux et décide seul de toute diffusion | Pas de PDF à jour à envoyer d'un clic ; une remise qui dépend de l'orchestrateur | Oui (l. 245, 254) |
| **A**nticiper | Et si l'imprévu arrive ? | Un marqueur perdu ou une clé coupée bloque la fusion ; une clé diffusée ne disparaît plus | Une fusion peut être bloquée par un défaut de l'outil et non du texte ; une clé maladroite reste | Oui (l. 249, 250, 263) |
| **N**ovateur | Toutes les idées écoutées ? | Cinq outils et l'absence de PDF considérés ; deux critiques du contradicteur ont changé la décision | Quarto retenu sans essai comparatif | Oui (l. 244) |
| **C**oût | Que coûte la décision à l'ensemble ? | Deux missions (fabrication, concordance), une correction de la section 0, le renommage d'une clé, un complément à venir à l'ADR 0002 | Du travail d'outillage avant que la rédaction soit finie | À trancher par Pascal en acceptant cette décision |
| **É**cologique | Que réutilise-t-on, qui pourra réutiliser ? | Quarto, déjà en usage chez Pascal ; le registre, qui devient la table des sources | — | — |

## Valeurs sacrifiées

- **La disponibilité** : pas de PDF public toujours à jour, ni même conservé sur GitHub, au profit d'un PDF que l'équipe ne remet à personne sans Pascal.
- **L'identité stricte** entre le PDF contrôlé et le PDF lu, au profit de la même garantie.
- **La liberté de renommer** les clés après diffusion, au profit de versions comparables.
- **La brièveté de la table des sources**, au profit de la preuve visible de chaque décision.

## Ce que cette décision change ailleurs

- **Section 0** : sa phrase sur le registre est corrigée (point 8), par une demande de fusion validée par Pascal.
- **Sections 0 et 3** : leurs sept liens vers des fichiers du dépôt (trois dans la section 0, quatre dans la section 3) changent de cible dans le PDF, sans changement de mots (point 9).
- **Registre** : un titre raccourci (point 10) et une clé renommée (point 12). Elle n'est employée dans aucune section au 01/12/2026.
- **ADR 0002** : un complément est à instruire le moment venu, pour les clés figées, la marque « remplacée par », et le contrôle des termes dans les titres du registre.
- **Spécification** : son §1 et son critère 2 disent que « livre blanc » n'apparaît pas dans le texte publié ; le critère 2 refuse aussi « monnaie libre » et « collège » pour les chambres ; ils sont à accorder avec le point 10 (ces termes paraissent dans trois titres de la table). Un critère dira que la fabrication et la concordance réussissent sur chaque demande de fusion. À soumettre à Pascal.
- **Missions** : fabrication du PDF ; contrôle de concordance.

## Sources

- `docs/brief.md` (productions) ; `docs/spec.md` §1, §3, §6 et §8.
- `docs/adr/0002-marqueurs-de-source-et-de-statut.md` ; `docs/adr/0003-version-de-nemeton-et-reverification.md` ; en-tête de `outils/verifier.py` (« Limites connues »).
- `pilotage/journal.md`, 01/12/2026 : l. 226 (question de Pascal) et 230 (sa décision) ; l. 241 et 252 (critiques du contradicteur) ; l. 242 et 253 (écarts de l'orchestrateur) ; l. 243 à 250, 254 à 259, 263 et 264 (décisions de Pascal).
- Essais du 01/12/2026, hors dépôt : orchestrateur (Pandoc 3.1.3, XeLaTeX de TeX Live 2023) ; contradicteur (Quarto 1.11.9).

## Question de contrôle

Quel problème résout-on, et pour qui ? Que le relecteur, puis Pascal, puis un jour le lecteur, lisent dans le PDF exactement le texte du dépôt, chaque marqueur portant le même état et les mêmes sources, chacune menant à sa preuve ; et que ce PDF ne quitte l'équipe que par une décision de Pascal.
