# Mission 007 — la section 0, « Avertissement et mode de lecture »

> Fiche remplie par l'orchestrateur avant de confier la mission. Une mission = une phrase = une branche = une PR.

## Mission

**En une phrase (quoi, et pourquoi) :** Écrire la section 0 du document, qui dit ce qu'il n'est pas (ni une offre, ni un livre blanc sur les crypto-actifs au sens du règlement MiCA), ce que veulent dire les cinq états et comment se lisent les marqueurs et les sources, pour que personne ne prenne ce document pour ce qu'il n'est pas, et que chacun sache lire la preuve posée sous chaque paragraphe.

**Fichier :** `livre/00-avertissement.md` (créé par la mission 005, réduit à son titre).

**Redite par l'agent** (rédacteur, 01/12/2026) : écrire la section 0 pour qu'un lecteur qui n'ouvre que la première page sache ce que le document n'est pas, ce que veulent dire les cinq états, et comment lire un marqueur et retrouver une source ; la section ne conclut rien en droit.

## Les trois questions (règle de staffing)

| Question | Réponse | Conséquence |
|---|---|---|
| Peut-il redire la mission en une phrase, avec son but ? | oui | — |
| Sait-il comment faire ? (sources, conventions nommées ci-dessous) | oui | Le fond est borné par le brief, critique 3 ; la forme par l'ADR 0002 |
| A-t-il les moyens ? (outils, données d'essai, tests) | oui, sous condition | Le règlement (UE) 2023/1114 n'est pas au registre : il n'a pas pu être ouvert (« à acquérir », fiche 001). Tant qu'il ne l'est pas, la section ne peut citer que la page de l'AMF, lue par extrait, et la décision de Pascal |

**Temps de la main :** donner — l'agent rend d'abord son plan : ce que la section affirme, sur quelle source, et la ou les exceptions à déclarer pour écrire « livre blanc ».

**Degré de la main :** le chef tranche.

## Ma réponse d'abord

> « Qu'on sache lire le document dès la première page »
>
> — Pascal, le 1er décembre 2026, avant le plan de l'agent. Pascal a demandé une formulation (« donne moi une formulation ») ; l'orchestrateur en a donné trois, de sens différents ; Pascal a retenu la deuxième (« la 2eme proposition »).
>
> Ce que cela fait regarder d'abord : le mode de lecture — un lecteur sans contexte comprend-il, après cette page, ce que veulent dire les états et comment retrouver une source ? Prix dit à Pascal : une page plus longue et plus pédagogique, où l'avertissement juridique tient en quelques lignes.

## L'Homme

- **Agent :** `dev`, en rédacteur
- **Modèle :** sonnet
- **Ce qui ne lui est pas demandé :** conclure sur l'application d'un régime juridique au document ou aux jetons (« à instruire par un juriste ») ; décrire JOURNAL, TAR, TSL ou GFG ; nommer les textes à examiner (section 7) ; résumer le document (section 1).

## Harnais

- **Peut (périmètre) :** `livre/00-avertissement.md` ; `outils/exceptions.json`, pour les seules exceptions que l'avertissement exige (« livre blanc »), chacune dite dans le rendu pour que Pascal la relise.
- **Câblé (ne peut pas) :** le contrôle des demandes de fusion lance la commande du livre. Le reste est tenu à la main par l'orchestrateur.
- **Ne doit pas (écrit) :**
  - écrire une phrase qui qualifie juridiquement le document, un jeton ou une émission ; l'orchestrateur et les agents ne sont pas juristes ;
  - présenter au présent JOURNAL, TAR, TSL, GFG ou toute blockchain : ce sont des projets ;
  - affirmer sur le règlement plus que ce que la source ouverte dit, mot pour mot ;
  - promettre ce que le script ne garantit pas : « forme vérifiée » n'est pas « fond vérifié », et les limites connues du script sont dites ;
  - toucher à `livre/sources.json` (une source manquante se demande), au script, à ses cas, à `outils/termes.json`.
- **Sources autorisées :** `docs/brief.md` (critique 3, contraintes) ; les décisions de Pascal du registre (`pascal-…`) ; `texte-amf-crypto-actifs` ; `docs/adr/0002-…md` (états, marqueur, registre, limites) ; l'en-tête de `outils/verifier.py` ; `docs/spec.md`.

## Journal

- **Ce que l'agent inscrit :** une ligne par rendu et par aller-retour, proposée à l'orchestrateur pour `pilotage/journal.md`.

## Valeur provisoire (chiffre, réglage)

- **Valeur provisoire :** aucune.

## Dépend de / rouge attendu jusqu'à

001, 003, 005 (fusionnées). Aucun rouge attendu.

## Tests

- **Comment saura-t-on que c'est juste :**
  - la commande du livre rend 0, chaque exception déclarée étant exacte ;
  - le relecteur rouvre chaque source : la page de l'AMF, les décisions de Pascal, l'ADR 0002 ; il vérifie qu'aucune phrase ne conclut en droit, et que la description des marqueurs est celle que le script applique réellement ;
  - le relecteur lit le rendu (Pandoc), puis fait lire la section à un lecteur sans contexte : sait-il, après lecture, ce que le document n'est pas et comment lire un marqueur ?

## Terrain

- **Échantillon que Pascal vérifiera :** l'avertissement, lu par Pascal comme s'il le signait : il dit s'il engage ce qu'il veut engager, et rien de plus.

## Qui veille, qui tranche

- **Relecteur :** `relecteur`, puis Pascal. Un juriste n'est pas dans l'équipe : la section le dit.
- **Critère d'arrêt de la relecture :** 3 allers-retours ; au-delà, la décision remonte à Pascal.
- **Point de suivi :** au plan de l'agent, à son rendu, puis après la relecture.
- **Qui tranche :** Pascal.

## Comment saura-t-on que ça marche ?

Un lecteur qui n'ouvre que la première page sait que ce document ne propose aucun jeton et ne précède aucune offre, et sait lire l'état et la source d'un paragraphe.
