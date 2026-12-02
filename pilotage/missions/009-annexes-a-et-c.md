# Mission 009 — les annexes A (glossaire) et C (incohérences des dépôts)

> Fiche remplie par l'orchestrateur avant de confier la mission. Une mission = une phrase = une branche = une PR.

## Mission

**En une phrase (quoi, et pourquoi) :** Écrire l'annexe A, qui donne pour chaque terme du document sa définition et sa source, et l'annexe C, qui range les incohérences internes des dépôts relevées par la rédaction, pour que les sections à venir emploient les mêmes mots pour les mêmes choses, et que celui qui construit Néméton sache ce qui est à mettre d'accord dans les dépôts.

**Fichiers :** `livre/annexe-a-glossaire.md` et `livre/annexe-c-incoherences-des-depots.md` (créés par la mission 005, réduits à leur titre).

**Redite par l'agent :** à remplir à son plan.

## Les trois questions (règle de staffing)

| Question | Réponse | Conséquence |
|---|---|---|
| Peut-il redire la mission en une phrase, avec son but ? | à vérifier à son plan | — |
| Sait-il comment faire ? (sources, conventions nommées ci-dessous) | oui | Le glossaire ne définit que ce qu'une source définit ; l'annexe C ne liste que ce qui se constate dans un dépôt, à la version citée |
| A-t-il les moyens ? (outils, données d'essai, tests) | oui, sous condition | Le paquet `nemeton` est lu dans un clone à l'étiquette citée (`v2026.11.49`), fourni par l'orchestrateur hors de la copie de travail ; `nemetonplateforme` n'est pas fourni : ce qui le concerne s'écrit « non vérifié », ou ne s'écrit pas |

**Temps de la main :** donner — l'agent rend d'abord son plan : la liste des termes avec, pour chacun, la source de sa définition ; la liste des incohérences avec, pour chacune, les deux endroits qui se contredisent.

**Degré de la main :** le chef tranche.

## Ma réponse d'abord

> « Qu'on parle tous la même langue. »
>
> — Pascal, le 2 décembre 2026, avant le plan de l'agent. L'orchestrateur a donné trois formulations de sens différents ; Pascal a retenu la première (« 1 »).
>
> Ce que cela fait regarder d'abord : le glossaire — tous les termes du document, chacun avec sa définition et sa source, y compris ceux que les sections sur la monnaie et la gouvernance emploieront ; l'annexe C reste courte. Prix dit à Pascal : plusieurs termes n'ont pas de définition décidée ; le glossaire les marque « à trancher par Pascal », et des questions lui reviendront.

## L'Homme

- **Agent :** `archiviste`
- **Modèle :** sonnet (équipe validée le 29/11/2026)
- **Ce qui ne lui est pas demandé :** définir un terme qu'aucune source ne définit (il l'écrit « à trancher par Pascal ») ; dire comment corriger un dépôt (les corrections se font dans ces dépôts, pas ici) ; écrire la table de passage entre dimensions et familles (annexe B) ; décrire JOURNAL, TAR, TSL ou GFG au-delà de ce que le glossaire exige.

## Harnais

- **Peut (périmètre) :** `livre/annexe-a-glossaire.md`, `livre/annexe-c-incoherences-des-depots.md` ; sept entrées dans `outils/exceptions.json` (voir « ne doit pas »).
- **Câblé (ne peut pas) :** le contrôle des demandes de fusion lance la commande du livre. Le reste est tenu à la main par l'orchestrateur.
- **Ne doit pas (écrit) :**
  - inventer une définition, ou en tirer une de sa propre connaissance : chaque définition renvoie à une décision de Pascal, au livre (courte citation), au manuscrit de Bultot, ou au code du paquet ;
  - présenter au présent JOURNAL, TAR, TSL, GFG ou toute blockchain : ce sont des projets ;
  - employer un terme refusé pour le définir ; si le glossaire doit nommer un terme écarté, il le fait par une exception déclarée, demandée à l'orchestrateur et dite à Pascal ;
  - juger un dépôt : l'annexe C constate deux endroits qui ne concordent pas, sans dire lequel a tort, sauf là où une décision de Pascal dit ce qui fait foi ;
  - toucher à `livre/sources.json` (une source manquante se demande), au script, à ses cas, à `outils/termes.json` ;
  - toucher à `outils/exceptions.json` au-delà des sept exceptions décidées par Pascal le 02/12/2026 (journal l. 294) : dans `annexe-a-glossaire.md`, une occurrence chacune de « TRM », « monnaie libre », « collège », « jeton GFG », « livre blanc », « jetons de services » ; dans `annexe-c-incoherences-des-depots.md`, une occurrence de « Vivre en Forêt ». Il les ajoute dans la forme de l'entrée existante, et rien d'autre.
- **Sources autorisées :** `livre/sources.json` (décisions de Pascal, clés `nemeton-…`, `livre`, `texte-…`) ; `docs/brief.md` ; `docs/spec.md` ; `docs/adr/0002-…md` et `0003-…md` ; les sections écrites (`00`, `02`, `03`) ; `docs/audit/L1-inventaire-corpus.md` pour repérer, jamais comme preuve (l'audit est antérieur à la lecture du livre) ; le clone du paquet à l'étiquette citée.

## Journal

- **Ce que l'agent inscrit :** une ligne par rendu et par aller-retour, proposée à l'orchestrateur pour `pilotage/journal.md`.

## Valeur provisoire (chiffre, réglage)

- **Valeur provisoire :** aucune.

## Dépend de / rouge attendu jusqu'à

001, 003, 005, 006, 008 (fusionnées). Aucun rouge attendu.

## Tests

- **Comment saura-t-on que c'est juste :**
  - la commande du livre rend 0 ;
  - le relecteur, qui n'a pas vu le travail, rouvre chaque source : chaque définition à sa décision, à son chapitre ou à son fichier ; chaque incohérence à ses deux endroits, dans le clone à l'étiquette citée ;
  - il vérifie que chaque terme employé dans les sections 0, 2 et 3 et défini quelque part figure au glossaire, et qu'aucune définition du glossaire ne contredit une section ;
  - il vérifie qu'aucune incohérence n'est listée sans ses deux endroits.

## Terrain

- **Échantillon que Pascal vérifiera :** cinq définitions du glossaire, tirées au sort par l'orchestrateur, et les incohérences de l'annexe C qui touchent le décompte des indicateurs et les noms des familles.

## Qui veille, qui tranche

- **Relecteur :** `relecteur`, puis Pascal.
- **Critère d'arrêt de la relecture :** 3 allers-retours ; au-delà, la décision remonte à Pascal.
- **Point de suivi :** au plan de l'agent, à son rendu, puis après la relecture.
- **Qui tranche :** Pascal.

## Comment saura-t-on que ça marche ?

Le rédacteur de la section 4.1 trouve dans le glossaire chaque mot dont il a besoin, avec sa source, sans rien demander ; et celui qui construit Néméton retrouve dans son dépôt, à l'endroit dit, chaque incohérence listée.
