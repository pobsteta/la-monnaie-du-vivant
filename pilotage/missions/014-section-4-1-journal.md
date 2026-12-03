# Mission 014 — la section 4.1, « Rémunérer : JOURNAL »

> Fiche remplie par l'orchestrateur avant de confier la mission. Une mission = une phrase = une branche = une PR.

## Mission

**En une phrase (quoi, et pourquoi) :** Écrire la section 4.1 du document, qui dit ce qu'est le projet JOURNAL : ce qu'il reprend de la théorie relative de la monnaie et en quoi il s'en écarte, le Dividende Universel, l'hectare de forêt membre (entrée, sortie), les comptes de forêt (qui signe, usages admis, publication, contestation), le taux unique et fixe, l'indépendance vis-à-vis de la Ğ1 (June), pour que celui qui construira JOURNAL sache ce qui est décidé, ce qui est ouvert, et qui décidera.

**Fichier :** `livre/04-1-remunerer-journal.md` (créé par la mission 005, réduit à son titre).

**Redite par l'agent** (dev, 03/12/2026) : écrire `livre/04-1-remunerer-journal.md`, qui dit, au futur, ce que JOURNAL reprendra de la théorie relative de la monnaie et en quoi elle s'en écartera (Dividende Universel, hectare membre, comptes de forêt, taux, Ğ1, paramètres ouverts), chaque phrase tenue à une décision de Pascal ou à une courte citation de Bultot, pour que celui qui construira JOURNAL sache ce qui est décidé, ce qui est ouvert, et qui décidera.

## Les trois questions (règle de staffing)

| Question | Réponse | Conséquence |
|---|---|---|
| Peut-il redire la mission en une phrase, avec son but ? | oui | — |
| Sait-il comment faire ? (sources, conventions nommées ci-dessous) | oui | Le fond est borné par les décisions de Pascal au registre, le brief (critique 2) et le manuscrit de Bultot, §3 ; la forme par l'ADR 0002 ; les mots par le glossaire |
| A-t-il les moyens ? (outils, données d'essai, tests) | oui, sous condition | Le manuscrit de Bultot et le livre sont hors dépôt : l'orchestrateur les fournit à l'agent dans sa session, hors de la copie de travail. Aucune source du registre ne dit ce qu'est la Ğ1 |

**Temps de la main :** donner — l'agent rend d'abord son plan : pour chaque paragraphe prévu, ce qu'il affirme, sa source avec son localisateur, son état ; et la liste de ce que les sources ne disent pas.

**Degré de la main :** le chef tranche.

## Ma réponse d'abord

> Écartée. À la question « Validez-vous la mission 014 avec un rédacteur sur opus ? », Pascal a répondu « continue l'écriture » le 3 décembre 2026. L'orchestrateur le lit comme : mission validée, sans réponse d'abord, comme pour la mission 013 (« Continue »), et le lui a dit. Le rédacteur suit la fiche.

## L'Homme

- **Agent :** `dev`, en rédacteur
- **Modèle :** opus (proposition : c'est la section la plus chargée en décisions et en écarts à une théorie)
- **Ce qui ne lui est pas demandé :** décrire TAR et TSL (section 4.2) ou GFG (section 5) au-delà de ce que JOURNAL exige de dire ; exposer la théorie relative de la monnaie au-delà de ce que JOURNAL en reprend ou en écarte ; fixer un paramètre ouvert ; dire la qualification juridique de JOURNAL (section 7) ; définir un terme que le glossaire marque « à trancher par Pascal ».

## Harnais

- **Peut (périmètre) :** `livre/04-1-remunerer-journal.md`.
- **Câblé (ne peut pas) :** le contrôle des demandes de fusion lance la commande du livre. Le reste est tenu à la main par l'orchestrateur.
- **Ne doit pas (écrit) :**
  - présenter JOURNAL au présent comme existant : c'est un projet ; futur ou tournure nominale ;
  - écrire un chiffre pour un paramètre ouvert (taux de création, nombre de parts) : le document dit qui décide, quand, et dans quelle plage si elle est connue, sans fixer la valeur ; les bornes du brief sont des « bornes d'illustration » et se disent comme telles ;
  - attribuer à Laborde ou à Bultot ce qu'ils n'écrivent pas ; exposer la théorie de sa propre connaissance : seulement ce que le manuscrit de Bultot écrit, par courte citation avec sa section ;
  - employer « la monnaie du vivant » sans que le sens soit clair (JOURNAL seule, ou l'ensemble : glossaire) ;
  - employer un terme refusé ; « Ğ1 (June) » à la première occurrence ;
  - combler un silence des sources : ce qui n'est pas tranché s'écrit « à trancher par Pascal », à l'état « ouvert » ;
  - toucher à `livre/sources.json` (une source manquante se demande), au script, à ses cas, à `outils/termes.json`, à `outils/exceptions.json`, au glossaire (un terme à ajouter se demande).
- **Sources autorisées :** les décisions de Pascal au registre (`pascal-2026-11-28-monnaie-du-vivant`, `-hectare-membre`, `-taux-unique-et-fixe`, `-comptes-de-foret`, `-dividende-des-vivants`, `-parts-et-socle`, `-journal-et-g1`, `-parametres-ouverts-et-amorcage`, `pascal-2026-12-02-monnaie-du-vivant-selon-le-contexte`, `pascal-2026-12-02-boussole-sans-regle`, `pascal-2026-11-28-autorite-code-document`, `pascal-2026-11-28-seuil-de-precision`, `pascal-2026-11-28-hors-perimetre`, `pascal-2026-11-28-regle-de-vote`, `pascal-2026-11-28-monde-fini` quand l'acquéreur l'aura créée, et celles qu'elles citent) ; `docs/brief.md` (critique 2 et paramètres ouverts) ; `docs/audit/L3-registre-decisions.md` (§0 et §0 bis, la ligne la plus récente prime) ; le manuscrit de Bultot, §3 entier, §3.4 compris (clé `texte-bultot-theorie-relative-de-la-monnaie`) ; le livre, ch. 19 ; `livre/annexe-a-glossaire.md` et les sections écrites, pour s'accorder.

## Journal

- **Ce que l'agent inscrit :** une ligne par rendu et par aller-retour, proposée à l'orchestrateur pour `pilotage/journal.md`.

## Valeur provisoire (chiffre, réglage)

- **Valeur provisoire :** aucune ; la section n'écrit aucun chiffre ouvert.

## Dépend de / rouge attendu jusqu'à

009 et 013 (fusionnées). Aucun rouge attendu. Les termes « jeton », « émission », « inscription », « massif » et « Ğ1 (June) » sont « à trancher par Pascal » au glossaire : la section les emploie tels quels ou renvoie la question.

## Tests

- **Comment saura-t-on que c'est juste :**
  - la commande du livre rend 0 ;
  - le relecteur, qui n'a pas vu le travail, rouvre chaque source : chaque décision au registre puis au brief, au journal ou au registre de l'audit ; chaque citation de Bultot à sa section, mot pour mot ;
  - il vérifie qu'aucune phrase ne dit plus que sa source ; qu'aucun projet n'est au présent ; qu'aucun chiffre ouvert n'est fixé ; que chaque écart annoncé entre JOURNAL et la théorie est fondé des deux côtés (ce que Bultot écrit, ce que Pascal a décidé) ;
  - il vérifie l'accord avec le glossaire et les sections 0, 2 et 3 (mêmes mots pour les mêmes choses).

## Terrain

- **Échantillon que Pascal vérifiera :** les écarts entre JOURNAL et la théorie relative de la monnaie, un par un ; et le paragraphe sur les comptes de forêt (qui signe, pour quels usages, qui peut contester).

## Qui veille, qui tranche

- **Relecteur :** `relecteur`, puis Pascal.
- **Critère d'arrêt de la relecture :** 3 allers-retours ; au-delà, la décision remonte à Pascal.
- **Point de suivi :** au plan de l'agent, à son rendu, puis après la relecture.
- **Qui tranche :** Pascal.

## Comment saura-t-on que ça marche ?

Quelqu'un qui connaît la théorie relative de la monnaie lit la section et sait dire, sans rien demander, ce que JOURNAL en garde, ce qu'il en change, et ce qui reste à décider et par qui.
