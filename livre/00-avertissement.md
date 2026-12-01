# Avertissement et mode de lecture

Cette page dit ce que ce document n'est pas, puis comment le lire. — *transition*

## Ce que ce document n'est pas

Ce document n'est pas un livre blanc sur les crypto-actifs au sens du règlement MiCA ; il ne propose aucun jeton et ne précède aucune offre. — *existe* [@pascal-2026-11-28-titre-et-avertissement ; @pascal-2026-12-01-etat-de-l-avertissement]

Voici ce que « ne propose aucun jeton » veut dire. Le document « n'émet et ne vend aucun jeton, et ne constitue ni une offre, ni une promesse de rendement, ni un avis juridique ». Il décrit des jetons, mais ce sont des projets : il ne présente pas comme existant ce qui est seulement projeté. — *existe* [@pascal-2026-11-28-hors-perimetre]

La qualification juridique de ce document et des jetons qu'il décrit reste à instruire par un juriste avant toute émission. Ce document n'en conclut rien. Les textes à examiner sont dans la [section 7](07-cadre-reglementaire.md). — *ouvert* [@pascal-2026-11-28-titre-et-avertissement ; @pascal-2026-12-01-etat-de-l-avertissement]

## Lire un paragraphe

Ce document est tenu dans un dépôt : un endroit public où ses fichiers et ses sources sont rangés. Son adresse est [la-monnaie-du-vivant sur GitHub](https://github.com/pobsteta/la-monnaie-du-vivant). — *existe* [@pascal-2026-11-28-livre-hors-depot]

Chaque paragraphe se termine par un marqueur. Les titres n'en ont pas, ni le résumé. Le marqueur dit deux choses : où en est ce que le paragraphe affirme, et d'où vient l'affirmation. Un paragraphe n'a qu'un marqueur : s'il mêlait deux états, il serait coupé en deux. — *existe* [@pascal-2026-11-29-marqueurs]

Une liste, une citation en retrait, un bloc de code ou une image suivent toujours un paragraphe qui les annonce. Une liste porte un marqueur à chaque élément, ou n'en porte aucun : sans marqueur, elle vaut par celui du paragraphe qui l'annonce. Il en va de même d'une citation en retrait, d'un bloc de code et d'une image. Les listes de cette page n'ont pas de marqueur d'élément. Un tableau porte son marqueur dans sa dernière colonne, ligne par ligne. Un paragraphe de passage, qui n'affirme rien, porte « transition » à la place d'un état : la première phrase de cette page en est un. — *existe* [@pascal-2026-11-29-marqueurs]

Voici deux exemples réels, copiés de la [section 3](03-mesurer-la-methode-nemeton.md) : un paragraphe, puis une ligne de tableau. — *existe* [@pascal-2026-11-29-marqueurs]

```
Chaque niveau se reconnaît aux données qu'il réunit. — *existe* [@nemeton-ndp, NDP_LEVELS l. 27 à 68]
| F | Fertilité des Sols | Vocation : le sol forestier, sa fertilité et sa tenue. | *spécifié* [@pascal-2026-12-01-vocations-des-familles] |
```

Le marqueur a trois pièces, après le texte. Le tiret long (—) vient d'abord. L'état suit : dans le fichier, il est écrit entre deux astérisques ; à l'affichage, il est en italique. Les sources viennent en dernier, entre crochets. — *existe* [@pascal-2026-11-29-marqueurs]

Voici comment lire les sources. — *existe* [@pascal-2026-11-29-marqueurs]

- L'état est un des cinq mots définis plus bas : « existe » et « spécifié » dans les exemples.
- Plusieurs sources sont séparées par un point-virgule. Chacune commence par `@`, suivi de sa clé.
- La clé est un nom court qui désigne une source du registre, décrit plus bas.
- Après la clé, une virgule introduit le renvoi précis, qui fait partie de la source.
- Pour le code de nemeton, le renvoi donne un nom de fonction ou de table et des lignes du fichier, à la version citée : `NDP_LEVELS l. 27 à 68` dans l'exemple.
- Pour le livre, le renvoi donne le chapitre et une courte citation : `[@livre, ch. 18 §3.1, « la normalisation ne peut pas être définitive »]`.
- Dans un tableau, il n'y a pas de tiret : l'état et les sources occupent la dernière colonne.

Plusieurs renvois peuvent se suivre derrière une même clé. Aucun contrôle automatique ne vérifie ces renvois précis : le relecteur les rouvre. — *existe* [@pascal-2026-11-29-marqueurs]

## Les cinq états

Il y a cinq états. Ils valent pour tout le document. Voici leur définition, mot pour mot. — *existe* [@pascal-2026-12-01-definition-des-etats]

- « existe » : on peut le constater aujourd'hui, dans le code publié, dans ce dépôt, ou dans un système qui tourne
- « spécifié » : c'est décidé et écrit, mais pas encore réalisé là où cela doit l'être
- « projeté » : c'est voulu pour plus tard, sans que le détail soit arrêté
- « ouvert » : ce n'est pas tranché
- « abandonné » : c'est écarté par une décision

Une absence de preuve n'est jamais une preuve d'abandon. — *existe* [@pascal-2026-12-01-definition-des-etats]

Une conséquence : une décision appliquée devient « existe » ; tant qu'elle ne l'est pas, elle est « spécifié ». — *existe* [@pascal-2026-12-01-definition-des-etats]

Le présent est réservé à ce qui existe. Ce qui est projeté s'écrit au futur ou au conditionnel. — *existe* [@pascal-2026-11-28-terminologie]

## Retrouver une source

La clé d'une source commence par un début qui dit de quelle sorte de source il s'agit. Il y en a cinq. — *existe* [@pascal-2026-11-29-marqueurs ; @pascal-2026-11-28-livre-hors-depot]

- `nemeton-…` : un fichier du dépôt de nemeton, le code de la mesure, avec sa version et son chemin.
- `livre` : le livre *L'Empire des Forêts* de Pascal Obstétar (ISBN 9798261956099), qui reste hors du dépôt de ce document.
- `pascal-` suivi de la date (année, mois, jour) et d'un nom : une décision de Pascal.
- `claude-` suivi de la date et d'un nom : une décision prise par Claude sur délégation de Pascal. Le registre n'en contient aucune aujourd'hui.
- `texte-…` : un texte extérieur, avec son adresse et sa date de consultation.

Une décision est toujours celle de Pascal. Claude n'apparaît que s'il a décidé par délégation. — *existe* [@pascal-2026-11-29-autorite-des-decisions]

Le registre est la liste de toutes les sources : c'est le fichier [sources.json](sources.json). Il décrit chaque clé : titre, auteur et, selon le cas, date, adresse ou ISBN. Dans le fichier comme sur la page du dépôt, les clés s'affichent telles quelles : on les cherche dans ce fichier. — *existe* [@pascal-2026-11-29-marqueurs ; @pascal-2026-11-28-citations-du-livre]

## Ce que le contrôle vérifie

Un [script](../outils/verifier.py), c'est-à-dire un petit programme, contrôle la forme du document, et seulement la forme. Il vérifie que chaque paragraphe a son marqueur, que chaque clé citée dans un marqueur est dans le registre, que les termes imposés sont écrits comme il faut et que les liens vers un fichier du dépôt mènent à un fichier. Un lien vers l'extérieur n'est pas contrôlé. Quand il ne trouve aucune faute, il affiche « forme vérifiée, fond non vérifié ». — *existe* [@pascal-2026-11-29-marqueurs]

Cela ne garantit pas que le contenu soit juste. Le script ne lit pas les sources : il ne sait pas si une source dit ce que le paragraphe lui fait dire, ni si l'état choisi est le bon. Il ne contrôle pas les clés montrées en exemple dans du code : celles de cette page ont été vérifiées à la main et peuvent s'écarter de la section 3 si elle change. Il imite Pandoc, un lecteur de Markdown, sans l'être, d'après l'en-tête du [script](../outils/verifier.py) : une forme inhabituelle peut lui échapper. Un relecteur contrôle le fond, puis Pascal valide. — *existe* [@pascal-2026-11-29-marqueurs]
