# Mission 001 — le registre des sources

> Fiche remplie par l'orchestrateur avant de confier la mission. Une mission = une phrase = une branche = une PR.

## Mission

**En une phrase (quoi, et pourquoi) :** Constituer le registre des sources du document (`livre/sources.json`), avec les décisions de Pascal, le livre, le paquet `nemeton` à son étiquette et les textes extérieurs déjà vérifiés, pour que chaque paragraphe puisse citer une source qui existe.

**Redite par l'agent :** _à compléter par l'agent avant d'agir — s'il n'y arrive pas, il s'arrête._

## Les trois questions (règle de staffing)

| Question | Réponse | Conséquence |
|---|---|---|
| Peut-il redire la mission en une phrase, avec son but ? | oui | — |
| Sait-il comment faire ? (sources, conventions nommées ci-dessous) | oui | Convention de clés et format fixés par l'ADR 0002 |
| A-t-il les moyens ? (outils, données d'essai, tests) | oui, sous condition | Le livre est hors dépôt : l'orchestrateur fournit à l'agent le texte que Pascal a joint le 28/11/2026 ; sans lui, les entrées du livre ne sont pas vérifiables |

**Temps de la main :** donner — c'est le référentiel sur lequel tout le document s'appuie : l'agent rend d'abord la liste des entrées prévues, relue avant qu'il les écrive.

**Degré de la main :** le chef tranche.

## Ma réponse d'abord

> « Une justesse des sources »
>
> — Pascal, le 29 novembre 2026, dit avant d'avoir lu le plan de l'agent, recopié mot pour mot.

## L'Homme

- **Agent :** `acquereur`
- **Modèle :** sonnet
- **Ce qui ne lui est pas demandé :** juger du fond des sources ; rédiger du texte du document ; ajouter une source qu'il n'a pas ouverte lui-même.

## Harnais

- **Peut (périmètre) :** `livre/sources.json`.
- **Câblé (ne peut pas) :** rien n'est câblé dans cette session : le plugin `imperatrice` n'y est pas installé. L'orchestrateur tient à la main : pas d'écriture sur `main`, pas de « terminé » sans vérification verte, journal en ajout seul.
- **Ne doit pas (écrit) :** inventer une référence ; citer un article de règlement de mémoire ; recopier un passage du livre au-delà d'une courte citation ; verser le livre dans le dépôt.
- **Sources autorisées :** `docs/adr/0002-…md` (format et clés), `docs/brief.md`, `pilotage/journal.md`, `docs/audit/L3-registre-decisions.md`, le dépôt `pobsteta/nemeton` à l'étiquette retenue, le texte du livre fourni par l'orchestrateur, la page de l'AMF « Émission / admission de crypto-actifs ». Fermé : tout texte juridique qu'il n'a pas pu ouvrir (il l'inscrit « à acquérir »).

## Journal

- **Ce que l'agent inscrit :** une ligne par rendu et par aller-retour, proposée à l'orchestrateur pour `pilotage/journal.md` : ce qu'il a vu, ce qu'il a fait, ce qui permettrait de le défaire.

## Valeur provisoire (chiffre, réglage)

aucune.

## Dépend de / rouge attendu jusqu'à

aucune.

## Tests

- **Comment saura-t-on que c'est juste :** le fichier est un CSL JSON valide ; chaque clé suit la convention de l'ADR 0002 ; chaque entrée de type dépôt donne un commit et un chemin qui existent ; chaque entrée de décision renvoie à une ligne datée du brief ou du journal.

## Terrain

- **Échantillon que Pascal vérifiera :** cinq entrées tirées au hasard, que Pascal ouvre pour voir si la source dit bien ce que l'entrée annonce.

## Qui veille, qui tranche

- **Relecteur :** `relecteur`, puis Pascal.
- **Critère d'arrêt de la relecture :** 3 allers-retours ; au-delà, la décision remonte à Pascal.
- **Point de suivi :** au rendu de l'agent, puis après la relecture.
- **Qui tranche :** Pascal.

## Comment saura-t-on que ça marche ?

La mission 006 (section « Mesurer ») trouve dans le registre toutes les sources dont elle a besoin, sans en ajouter.

## Sources à acquérir (hors registre au 29/11/2026)

Relevées par l'acquéreur ; aucune n'est au registre tant qu'elle n'a pas été ouverte.

- Règlement (UE) 2023/1114 du 31 mai 2023 (MiCA) : page EUR-Lex rendue vide ; nécessaire à la section 0.
- Instruction AMF DOC-2025-01 : citée par la page de l'AMF, non ouverte.
- Texte brut de la page de l'AMF : lue par extrait ; titre, date et « 20 jours ouvrables » à recontrôler.
- Conversation du 25/11/2026 : source première de « tout rendre visible… », connue par le seul registre de l'audit (ligne C1).
- Éditeur du livre *L'Empire des Forêts* : absent du texte fourni.
- Site http://monnaie.ploc.be : lien du manuscrit de Bultot, non rouvert.
- Hors premier cycle : texte de Stéphane Laborde et licence de la Ğ1.
