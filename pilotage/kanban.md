# Kanban de La monnaie du vivant

> Cinq colonnes (fiche n° 8). Chaque carte porte l'Homme (qui), la Mission (quoi, quand,
> combien) et les Moyens (comment, où, avec qui), et renvoie à sa fiche dans
> `pilotage/missions/`. Elle note aussi depuis quel cycle de `/boucle` elle est dans sa
> colonne ; on change ce numéro chaque fois qu'elle change de colonne.
> **Une carte qui ne bouge pas est souvent la mauvaise nouvelle à dire tout de suite.**

**Dernier cycle :** 0 _(augmenté de 1 à la fin de chaque `/boucle`, même quand elle n'a
rien lancé. Une carte est immobile quand dernier cycle − N ≥ 2.)_

_Modèle de carte :_

```
- [NNN-titre](missions/NNN-titre.md) · depuis le cycle N
  - Homme : qui
  - Mission : quoi, quand, combien
  - Moyens : comment, où, avec qui
```

## Bac à sable

## Validé

- [001-registre-des-sources](missions/001-registre-des-sources.md) · depuis le cycle 0
  - Homme : `acquereur`
  - Mission : le registre des sources ; vague 1
  - Moyens : ADR 0002 ; le livre fourni par l'orchestrateur
- [002-cas-d-essai-du-verificateur](missions/002-cas-d-essai-du-verificateur.md) · depuis le cycle 0
  - Homme : `testeur`
  - Mission : les cas d'essai du vérificateur ; vague 1
  - Moyens : ADR 0002 ; Python standard
- [004-reference-nemeton-et-controle-quotidien](missions/004-reference-nemeton-et-controle-quotidien.md) · depuis le cycle 0
  - Homme : `dev`
  - Mission : la référence nemeton et le contrôle quotidien ; vague 1
  - Moyens : ADR 0003 ; dépôt public `nemeton`

## Planifié

- 003 script de vérification · 005 squelette · 006 section 3 · 007 section 0 · 008 section 2 · 009 annexes A et C · 010 correction de l'audit — fiches à écrire avant chaque vague (voir `equipe.md`).

## Terminé

## Abandonné

_Avec la raison, en une ligne._

## Livraisons

_Une ligne par cycle, ajoutée sous la précédente à la fin de chaque `/boucle`, et une
par `/bilan` : la livraison que Pascal a retenue, pour qui, et ce qu'elle apporte de plus
que la précédente du même rythme. On lance petit (fiche n° 12) : la plus petite version
qui rend déjà un service réel, un MVP, essayée tout de suite sur le terrain. Un cycle sans livraison neuve livre sa mauvaise
nouvelle, car
« une mauvaise nouvelle est une livraison sur laquelle on apprend » (Pascal) : on
l'inscrit avec ce qu'elle nous apprend._

```
- cycle N · livraison · pour qui · ce qu'elle apporte de plus que la précédente
- cycle N · mauvaise nouvelle : … · pour qui · ce qu'elle nous apprend
- bilan du AAAA-MM-JJ · livraison · pour qui · ce qu'elle apporte de plus que la précédente
- bilan du AAAA-MM-JJ · mauvaise nouvelle : … · pour qui · ce qu'elle nous apprend
```
