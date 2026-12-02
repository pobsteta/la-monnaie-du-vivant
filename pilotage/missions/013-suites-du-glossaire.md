# Mission 013 — porter dans le document cinq décisions de Pascal du 2 décembre 2026

> Fiche remplie par l'orchestrateur avant de confier la mission. Une mission = une phrase = une branche = une PR.

## Mission

**En une phrase (quoi, et pourquoi) :** Porter dans le glossaire, dans la section 3, dans le registre et dans l'ADR 0002 les cinq décisions que Pascal a prises le 02/12/2026 après la relecture des annexes (journal l. 308 à 312), pour que le document dise partout la même chose de « la monnaie du vivant » et de « Néméton » avant que les sections 4.1, 4.2 et 5 s'écrivent.

**Les cinq décisions, et ce qu'elles changent :**

| Décision de Pascal | Journal | Ce qui change |
|---|---|---|
| « La monnaie du vivant » a deux sens selon le contexte : JOURNAL seule, ou l'ensemble JOURNAL, TAR et TSL | l. 299 et 308 | Glossaire : la ligne porte les deux sens. Registre : la note de l'entrée dit que Pascal a confirmé la lecture |
| « Néméton » nomme la méthode entière ; sa partie de mesure s'appelle VIVREENFORET | l. 309 | Glossaire : ligne « Néméton ». Section 3 : titre « Mesurer : VIVREENFORET », première phrase (c'est le paquet `nemeton` qui mesure), et toute phrase où « Néméton » veut dire la mesure seule. Nom du fichier de la section 3 et tous les liens qui y mènent. Spécification §3 (titre de la section 3). Registre : une clé |
| La note sur « collège » est levée | l. 310 | ADR 0002 : une précision corrige la phrase qui annonçait cette note. Rien dans le glossaire |
| Pascal atteste que la plateforme Néméton existe | l. 311 | Glossaire : deux lignes (elle existe, *existe* ; elle alimentera GroundForest, *projeté*). Registre : une clé |
| Dans le glossaire, l'état d'une ligne est celui du terme défini | l. 312 | ADR 0002 : une précision au point 4. Glossaire : une phrase d'introduction le dit, si elle se source |

**Fichiers :** `livre/annexe-a-glossaire.md` ; `livre/03-…md` (renommé) ; les fichiers de `livre/` qui portent un lien vers la section 3 ; `livre/sources.json` ; `docs/adr/0002-…md` (précisions, par l'orchestrateur) ; `docs/spec.md` §3 (par l'orchestrateur).

**Redite par l'agent :** à remplir à son plan.

## Les trois questions (règle de staffing)

| Question | Réponse | Conséquence |
|---|---|---|
| Peut-il redire la mission en une phrase, avec son but ? | à vérifier à son plan | — |
| Sait-il comment faire ? | oui | Chaque changement est borné par une ligne du journal ; la forme par l'ADR 0002 |
| A-t-il les moyens ? | oui | Tout est dans le dépôt ; le paquet à l'étiquette citée est fourni hors dépôt pour relire la section 3 |

**Temps de la main :** donner — l'agent rend d'abord la liste exacte des phrases qu'il changera, avant et après.

**Degré de la main :** le chef tranche.

## Ma réponse d'abord

> Écartée. À la demande « « Sans », ou votre phrase ? », posée deux fois, Pascal a répondu « Continue » le 2 décembre 2026. L'orchestrateur le lit comme : sans réponse d'abord, et le lui a dit. Les agents appliquent les cinq décisions mot pour mot, d'après cette fiche.

## L'Homme

- **Agents :** `acquereur` pour le registre (sonnet) ; `dev`, en rédacteur, pour le glossaire et la section 3 (opus, comme pour la section 3 d'origine) ; l'orchestrateur pour les précisions de l'ADR 0002 et la spécification.
- **Ce qui ne leur est pas demandé :** changer le fond de la section 3 ; trancher l'un des dix termes « à trancher par Pascal » ; toucher à la fabrication du PDF (mission 011, qui suivra le nouveau nom de fichier sur sa branche).

## Harnais

- **Peut (périmètre) :** les fichiers nommés ci-dessus, chacun pour son agent.
- **Ne doit pas (écrit) :**
  - écrire un mot de plus que les lignes 308 à 312 du journal ;
  - changer une phrase de la section 3 qui n'emploie pas « Néméton » au sens de la mesure seule ;
  - renommer le fichier sans mettre à jour, dans le même commit, tous les liens qui y mènent et les essais qui le nomment ;
  - récrire une ligne du journal ou d'une fiche de mission passée (elles gardent l'ancien nom du fichier, qui était juste à leur date) ;
  - toucher au script, à ses cas, à `outils/termes.json`, à `outils/exceptions.json`.
- **Sources autorisées :** `pilotage/journal.md` l. 299 et 308 à 312 ; `docs/brief.md` ; `docs/spec.md` ; `docs/adr/0002-…md` ; `livre/` ; le clone du paquet à l'étiquette citée.

## Dépend de / rouge attendu jusqu'à

009 (fusionnée). La branche de la mission 011 nomme l'ancien fichier de la section 3 : elle sera remise à jour après cette fusion.

## Tests

- **Comment saura-t-on que c'est juste :**
  - la commande du livre rend 0 ; les essais rendent 0 ; aucun lien du dépôt ne mène à l'ancien nom du fichier, hors journal et fiches passées ;
  - le relecteur, qui n'a pas vu le travail, compare la section 3 avant et après, phrase par phrase : seules changent celles où « Néméton » voulait dire la mesure ; chaque phrase changée reste vraie contre le code du paquet ;
  - il vérifie que « Néméton » n'a plus, nulle part dans `livre/`, le sens de la mesure seule ; que « la monnaie du vivant » est employée, dans les sections écrites, dans un sens que le glossaire donne ; que les deux précisions de l'ADR 0002 disent exactement les lignes 310 et 312.

## Terrain

- **Échantillon que Pascal vérifiera :** le titre et le premier paragraphe de la section 3, avant et après ; les lignes « Néméton », « monnaie du vivant » et « plateforme Néméton » du glossaire.

## Qui veille, qui tranche

- **Relecteur :** `relecteur`, puis Pascal. **Critère d'arrêt :** 3 allers-retours. **Qui tranche :** Pascal.

## Comment saura-t-on que ça marche ?

Le rédacteur de la section 4.1 ouvre le glossaire et la section 3 et n'y trouve qu'un sens pour « Néméton », et deux sens nommés pour « la monnaie du vivant ».
