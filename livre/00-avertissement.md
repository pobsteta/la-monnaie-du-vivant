# Avertissement et mode de lecture

Cette page dit ce que ce document n'est pas, puis comment le lire. — *transition*

## Ce que ce document n'est pas

Ce document n'est pas un livre blanc sur les crypto-actifs au sens du règlement MiCA ; il ne propose aucun jeton et ne précède aucune offre. — *existe* [@pascal-2026-11-28-titre-et-avertissement ; @pascal-2026-12-01-etat-de-l-avertissement]

Voici ce que « ne propose aucun jeton » veut dire. Le document « n'émet et ne vend aucun jeton, et ne constitue ni une offre, ni une promesse de rendement, ni un avis juridique ». Il décrit des jetons, mais ce sont des projets : il ne présente pas comme existant ce qui est seulement projeté. — *existe* [@pascal-2026-11-28-hors-perimetre]

La qualification juridique de ce document et des jetons qu'il décrit reste à instruire par un juriste avant toute émission. Ce document n'en conclut rien. Les textes à examiner sont dans la [section 7](07-cadre-reglementaire.md). — *ouvert* [@pascal-2026-11-28-titre-et-avertissement ; @pascal-2026-12-01-etat-de-l-avertissement]

## Lire un paragraphe

Chaque paragraphe de ce document se termine par une marque, appelée marqueur. Le marqueur dit deux choses : où en est ce que le paragraphe affirme, et d'où vient l'affirmation. Un paragraphe n'a qu'un marqueur : s'il mêlait deux états, il serait coupé en deux. — *existe* [@pascal-2026-11-29-marqueurs]

Voici deux paragraphes réels, copiés de la [section 3](03-mesurer-la-methode-nemeton.md), avec leur marqueur. Le premier, sur le nom du système, est « spécifié ». Le paragraphe est « Sous cette graphie, ce nom n'est pas dans le code du paquet. » et son marqueur est `— *spécifié* [@pascal-2026-12-01-vivreenforet-specifie]`. Le second est « existe », en bloc de code ci-dessous. — *existe* [@pascal-2026-11-29-marqueurs]

```
Pour la mesure, le code du paquet `nemeton` fait foi. Cette section décrit la méthode d'après une version publiée du paquet, qu'elle cite. Elle ne recopie pas ce que le code sait dire lui-même : elle y renvoie. — *existe* [@pascal-2026-11-28-autorite-code-document ; @pascal-2026-11-29-version-nemeton]
```

Un marqueur se lit de gauche à droite, en cinq pièces. — *existe* [@pascal-2026-11-29-marqueurs]

- Le texte vient d'abord : c'est l'affirmation.
- Le tiret long (—) sépare le texte du marqueur.
- L'état est le mot en italique : `spécifié` dans le premier exemple, `existe` dans le second.
- Les sources sont entre crochets, séparées par un point-virgule. Chacune commence par `@` suivi d'une clé.
- Après la clé, une virgule peut introduire un renvoi précis : une ligne de code, ou un chapitre du livre avec une courte citation, comme `[@livre, ch. 18 §3.1, « la normalisation ne peut pas être définitive »]`.

## Les cinq états

Il y a cinq états. Ils valent pour tout le document. Voici leur définition, mot pour mot. — *existe* [@pascal-2026-12-01-definition-des-etats]

- **existe** — on peut le constater aujourd'hui, dans le code publié, dans ce dépôt, ou dans un système qui tourne
- **spécifié** — c'est décidé et écrit, mais pas encore réalisé là où cela doit l'être
- **projeté** — c'est voulu pour plus tard, sans que le détail soit arrêté
- **ouvert** — ce n'est pas tranché
- **abandonné** — c'est écarté par une décision

Une absence de preuve n'est jamais une preuve d'abandon. Une décision appliquée est « existe » ; tant qu'elle ne l'est pas, elle est « spécifié ». — *existe* [@pascal-2026-12-01-definition-des-etats]

Le présent est réservé à ce qui existe. Ce qui est projeté s'écrit au futur ou au conditionnel. — *existe* [@pascal-2026-11-28-terminologie]

## Retrouver une source

La clé d'une source commence par un préfixe, qui dit de quelle sorte de source il s'agit. — *existe* [@pascal-2026-11-29-marqueurs]

- `nemeton-…` : un fichier du code du paquet nemeton, avec sa version et son chemin.
- `livre` : le livre *L'Empire des Forêts* de Pascal Obstétar (ISBN 9798261956099), qui n'est pas dans ce dépôt.
- `pascal-AAAA-MM-JJ-…` : une décision de Pascal, avec sa date. Une décision est toujours celle de Pascal.
- `texte-…` : un texte extérieur, avec son adresse et sa date de consultation.

Le registre de toutes les sources est le fichier [sources.json](sources.json). Il décrit chaque clé : titre, auteur et, selon le cas, date, adresse ou ISBN. Sans outil qui comprend les citations, le texte montre les clés telles quelles : il suffit de les chercher dans ce fichier. — *existe* [@pascal-2026-11-29-marqueurs ; @pascal-2026-11-28-citations-du-livre]

## Ce que le contrôle vérifie

Un [script](../outils/verifier.py) contrôle la forme du document, et seulement la forme. Il vérifie que chaque paragraphe a un état et des sources, que chaque clé existe dans le registre, que les termes imposés sont écrits comme il faut et que les liens mènent à un fichier. À la fin, il affiche « forme vérifiée, fond non vérifié ». — *existe* [@pascal-2026-11-29-marqueurs]

Cela ne garantit pas que le contenu soit juste. Le script ne lit pas les sources : il ne sait pas si une source dit ce que le paragraphe lui fait dire, ni si l'état choisi est le bon. Il peut aussi laisser passer une forme inhabituelle, car il imite le logiciel de mise en page sans le remplacer. Un relecteur contrôle le fond, puis Pascal valide. — *existe* [@pascal-2026-11-29-marqueurs]

Une liste, une citation en retrait, un bloc de code ou une image n'ont pas de marqueur à eux : ils valent par celui du paragraphe qui les annonce. Les listes de cette page en sont un exemple. Un tableau porte son état et ses sources dans sa dernière colonne, ligne par ligne. Un titre n'en porte pas. Un paragraphe de passage, qui n'affirme rien, porte « transition » à la place d'un état : la première phrase de cette page en est un. — *existe* [@pascal-2026-11-29-marqueurs]
