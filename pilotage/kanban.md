# Kanban de La monnaie du vivant

> Cinq colonnes (fiche n° 8). Chaque carte porte l'Homme (qui), la Mission (quoi, quand,
> combien) et les Moyens (comment, où, avec qui), et renvoie à sa fiche dans
> `pilotage/missions/`. Elle note aussi depuis quel cycle de `/boucle` elle est dans sa
> colonne ; on change ce numéro chaque fois qu'elle change de colonne.
> **Une carte qui ne bouge pas est souvent la mauvaise nouvelle à dire tout de suite.**

**Dernier cycle :** 4 _(augmenté de 1 à la fin de chaque `/boucle`, même quand elle n'a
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

## Planifié

- 011 fabrication du PDF — branche `mission/011-fabrication-du-pdf`, à jour de `main`, non relue depuis sa première relecture, non fusionnée ; réglages de mise en page à trancher · depuis le cycle 2
- 012 contrôle de concordance et fabrication sur chaque PR — fiche à écrire.
- 010 correction de l'audit — fiche à écrire (voir `equipe.md`).

## Terminé

- [001-registre-des-sources](missions/001-registre-des-sources.md) · depuis le cycle 1
  - Homme : `acquereur`
  - Mission : le registre des sources ; vague 1
  - Moyens : ADR 0002 ; le livre fourni par l'orchestrateur
- [002-cas-d-essai-du-verificateur](missions/002-cas-d-essai-du-verificateur.md) · depuis le cycle 1
  - Homme : `testeur`
  - Mission : les cas d'essai du vérificateur ; vague 1
  - Moyens : ADR 0002 ; Python standard
- [004-reference-nemeton-et-controle-quotidien](missions/004-reference-nemeton-et-controle-quotidien.md) · depuis le cycle 1
  - Homme : `dev`
  - Mission : la référence nemeton et le contrôle quotidien ; vague 1
  - Moyens : ADR 0003 ; dépôt public `nemeton`

- [003-script-de-verification](missions/003-script-de-verification.md) · depuis le cycle 2
  - Homme : `dev`
  - Mission : le script de vérification et sa commande ; vague 2 ; vague 2
  - Moyens : ADR 0002 et son complément ; les 270 cas de la mission 002

- [005-squelette-du-document](missions/005-squelette-du-document.md) · depuis le cycle 2
  - Homme : `archiviste`
  - Mission : le squelette du document ; vague 2 ; vague 2
  - Moyens : spécification §3 ; le script de vérification

- [006-section-3-mesurer](missions/006-section-3-mesurer.md) · depuis le cycle 2
  - Homme : `dev` (rédacteur)
  - Mission : la section 3 « Mesurer » ; vague 3
  - Moyens : le paquet `nemeton` à la version citée, le registre, le script

- [007-section-0-avertissement](missions/007-section-0-avertissement.md) · depuis le cycle 3
  - Homme : `dev` (rédacteur)
  - Mission : la section 0 « Avertissement et mode de lecture » ; vague 3 ; section écrite et relue deux fois, en attente de Pascal
  - Moyens : brief, critique 3 ; ADR 0002 ; page de l'AMF ; le règlement MiCA reste à acquérir
- [008-section-2-la-boussole](missions/008-section-2-la-boussole.md) · depuis le cycle 3
  - Homme : `dev` (rédacteur)
  - Mission : la section 2 « La boussole » ; écrite, relue trois fois, validée par Pascal le 02/12/2026
  - Moyens : livre ch. 16 et 17 (hors dépôt) ; décisions de Pascal au registre
- [009-annexes-a-et-c](missions/009-annexes-a-et-c.md) · depuis le cycle 3
  - Homme : `archiviste`
  - Mission : les annexes A (glossaire) et C (incohérences des dépôts) ; écrites, relues trois fois, validées par Pascal le 02/12/2026
  - Moyens : registre (76 sources) ; paquet `nemeton` à `v2026.11.49` ; livre et manuscrit de Bultot hors dépôt
- [013-suites-du-glossaire](missions/013-suites-du-glossaire.md) · depuis le cycle 3
  - Homme : `acquereur`, `dev`
  - Mission : cinq décisions de Pascal du 02/12/2026 portées dans le glossaire, la section 3, le registre et l'ADR 0002 ; validée par Pascal le 02/12/2026
- [014-section-4-1-journal](missions/014-section-4-1-journal.md) · depuis le cycle 3
  - Homme : `dev` (rédacteur)
  - Mission : la section 4.1 « Rémunérer : JOURNAL » ; écrite, relue trois fois, validée par l'orchestrateur par délégation de Pascal le 03/12/2026

- Missions 015 à 024 (sections 4.2, 5, 6, 7, 8 et 1 ; annexes B, D, E et F ; suites des relectures) · depuis le cycle 4
  - Homme : `dev` (rédacteur), `archiviste`, `relecteur`
  - Mission : écrites, relues, validées par l'orchestrateur par délégation de Pascal des 3 et 4 décembre 2026 ; fiches dans `missions/` ; PR 20 à 29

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

- cycle 1 · le registre des sources (36 entrées), les 270 cas d'essai du vérificateur et le contrôle quotidien de concordance avec `nemeton` · pour ceux qui construisent Néméton et pour Pascal · premier cycle : rien avant lui. Aucune ligne du document n'est encore écrite.
- cycle 1 · mauvaise nouvelle : le contrôle quotidien n'a pas pu être lancé à la main par l'orchestrateur (403) ; son premier essai réel sera l'exécution planifiée du 30/11/2026 · pour Pascal · un travail peut être relu deux fois et rester non essayé sur le terrain.
- cycle 2 · le script de vérification de la forme, jugé par 289 cas et quatre relectures, et le premier contrôle réel de concordance avec `nemeton` (signalement n° 11, compris par Pascal en dix secondes) · pour les rédacteurs des sections et pour Pascal · le cycle 1 livrait des cas sans script et un contrôle jamais lancé.
- cycle 2 · mauvaise nouvelle : trois relectures de suite ont chacune trouvé un paragraphe publié sans marqueur ; le script imite Pandoc sans l'être · pour le relecteur de chaque section · « forme vérifiée » ne dispense pas de lire le rendu ; la question se reposera à l'ADR 0001.
- cycle 3 · la section 4.1 « Rémunérer : JOURNAL » · pour celui qui construira JOURNAL et pour Pascal · première section sur la monnaie ; le cycle 2 n'avait que la mesure et la boussole.
- cycle 4 · les seize fichiers du document écrits et fusionnés (30 000 mots), et une version de travail en PDF de 116 pages · pour Pascal, qui peut lire le document d'un bout à l'autre · le cycle 3 s'arrêtait à la section 4.1.
- cycle 4 · mauvaise nouvelle : dix missions ont été validées par l'orchestrateur sans que Pascal lise une ligne avant fusion ; une centaine de questions restent « à trancher par Pascal » (annexe D) ; plusieurs derniers allers-retours n'ont pas été relus · pour Pascal · un document complet n'est pas un document lu : sa lecture d'ensemble est la vraie porte 3.
