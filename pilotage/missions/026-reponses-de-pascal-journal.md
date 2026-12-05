# Mission 026 — porter dans le document les 24 réponses de Pascal sur JOURNAL

> Fiche remplie par l'orchestrateur avant de confier la mission. Une mission = une phrase = une branche = une PR.

## Mission

**En une phrase (quoi, et pourquoi) :** Écrire dans la section 4.1, le glossaire, la section 5, la section 7 et l'annexe D les réponses que Pascal a données les 4 et 5 décembre 2026 aux questions 1 à 23 (journal l. 417 à 439), dans les mots inscrits au journal, pour que le document dise ce qui est désormais décidé sur JOURNAL et ne le laisse plus « à trancher ».

**Fichier :** `livre/04-1-remunerer-journal.md`, `livre/annexe-a-glossaire.md`, `livre/05-gouverner-gfg.md`, `livre/07-cadre-reglementaire.md`, `livre/04-2-remunerer-tar-et-tsl.md` et `livre/06-architecture.md` (pour les seuls renvois et les questions que les réponses ferment), `livre/08-etat-d-avancement.md`, `livre/01-resume.md`, `livre/annexe-d-questions-ouvertes.md`.

**Redite par l'agent :** Écrire dans le livre, dans les mots du journal (l. 417 à 439) et au futur, les 23 décisions de Pascal des 4 et 5 décembre 2026 sur JOURNAL (une clé du registre chacune), fermer les questions qu'elles ferment et ouvrir les six points qu'elles font naître, pour que le lecteur de la section 4.1 sache qui est membre, comment le dividende se calcule et se verse, comment une dépense se contrôle, et ce qui reste à trancher ; la Ğ1 (question 24) reste à la mission 027.

## Les trois questions (règle de staffing)

| Question | Réponse | Conséquence |
|---|---|---|
| Peut-il redire la mission en une phrase, avec son but ? | oui, à vérifier à sa redite | — |
| Sait-il comment faire ? | oui | Le fond est borné par les sources autorisées ci-dessous ; la forme par l'ADR 0002 ; les mots par le glossaire |
| A-t-il les moyens ? | oui, sous condition | Chaque réponse est au journal avec sa formule mot pour mot ; la question 24 (la Ğ1) est hors de cette mission |

**Temps de la main :** donner — comme pour les missions 015 à 024 (journal l. 356), l'agent rend son plan avec son texte : la liste de ce que les sources ne disent pas, et de ce qu'il a écrit « à trancher par Pascal ».

**Degré de la main :** le chef tranche.

## Ma réponse d'abord

> Les réponses de Pascal sont la matière même de la mission : journal l. 417 à 441. L'agent les suit mot pour mot.

## L'Homme

- **Agent :** `dev`, en rédacteur
- **Modèle :** opus
- **Ce qui ne lui est pas demandé :** écrire quoi que ce soit de la Ğ1 (mission 027) ; répondre aux six points que les réponses font naître ; améliorer une formule validée ; toucher aux questions de TAR, TSL, GFG et de l'architecture que Pascal n'a pas encore tranchées.

## Harnais

- **Peut (périmètre) :** `livre/04-1-remunerer-journal.md`, `livre/annexe-a-glossaire.md`, `livre/05-gouverner-gfg.md`, `livre/07-cadre-reglementaire.md`, `livre/04-2-remunerer-tar-et-tsl.md` et `livre/06-architecture.md` (pour les seuls renvois et les questions que les réponses ferment), `livre/08-etat-d-avancement.md`, `livre/01-resume.md`, `livre/annexe-d-questions-ouvertes.md` ; `livre/sources.json` pour y ajouter, à la forme des entrées voisines, une source qui manque (décision du journal l. 356) ; une ligne en fin de `pilotage/journal.md`.
- **Câblé (ne peut pas) :** le contrôle des demandes de fusion lance la commande du livre. Le reste est tenu à la main par l'orchestrateur.
- **Ne doit pas (écrit) :**
  - présenter au présent JOURNAL, TAR, TSL, GFG, GroundForest ou une blockchain : ce sont des projets ; futur ou tournure nominale ;
  - écrire un chiffre pour un paramètre ouvert : le document dit qui décide, quand, et dans quelle plage si elle est connue ;
  - prêter à Pascal, au livre ou à une source ce qu'ils n'écrivent pas ; exposer de sa propre connaissance ;
  - combler un silence des sources : ce qui n'est pas tranché s'écrit « à trancher par Pascal », à l'état « ouvert » ;
  - employer un terme refusé (`outils/termes.json`) ; s'écarter des mots du glossaire ;
  - citer le livre ou le manuscrit de Bultot autrement que par de courtes citations, avec chapitre et section ;
  - toucher au script, à ses cas, à `outils/termes.json`, à `outils/exceptions.json`, aux autres fichiers de `livre/` (un écart constaté ailleurs se signale).
  - changer un mot d'une formule que Pascal a validée : chaque décision s'écrit dans les mots du journal, mis au futur là où la règle des projets l'exige, sans rien ajouter ;
  - écrire une décision sans dire ce qu'elle coûte quand le journal le dit et que le lecteur en a besoin (par exemple : la BD Forêt n'est nommée par aucune autre source et ses seuils n'ont pas été lus ; Pascal accuse et juge seul pendant l'amorçage) ;
  - prêter à Pascal comme sa formule ce qui est une proposition qu'il a validée : la règle du dépôt dit qu'une décision est toujours celle de Pascal, on n'écrit pas « sur proposition de » ; la note du registre, elle, dit l'origine ;
  - laisser « à trancher par Pascal » une question que ses réponses ferment, ou fermer une question qu'elles ne ferment pas ;
  - oublier les six points nés des réponses : ils entrent à la section 4.1 et à l'annexe D à l'état « ouvert », « à trancher par Pascal ».

- **Sources autorisées :** `pilotage/journal.md` l. 417 à 441 (une clé `pascal-2026-12-04-…` ou `pascal-2026-12-05-…` par décision, renvoi à sa ligne, mots copiés) ; les décisions antérieures du registre qu'elles précisent ; le manuscrit de Bultot pour le tableau des écarts ; les sections écrites.

## Journal

- **Ce que l'agent inscrit :** une ligne par rendu et par aller-retour, en fin de `pilotage/journal.md`.

## Valeur provisoire (chiffre, réglage)

- **Valeur provisoire :** aucune.

## Dépend de / rouge attendu jusqu'à

025 (fusionnée). Aucun rouge attendu.

## Tests

- **Comment saura-t-on que c'est juste :**
  - la commande du livre rend 0, et les essais du script aussi ;
  - le relecteur, qui n'a pas vu le travail, rouvre chaque source et vérifie chaque citation mot pour mot ;
  - il vérifie qu'aucune phrase ne dit plus que sa source, qu'aucun projet n'est au présent, qu'aucun chiffre ouvert n'est fixé ;
  - il vérifie l'accord avec le glossaire et les sections écrites (mêmes mots pour les mêmes choses).

## Terrain

- **Échantillon que Pascal vérifiera :** la section 4.1 entière, et les lignes « jeton », « émission », « massif », « compte de forêt », « inscription » du glossaire.

## Qui veille, qui tranche

- **Relecteur :** `relecteur`, puis Pascal (porte 3).
- **Critère d'arrêt de la relecture :** 3 allers-retours ; au-delà, la décision remonte à Pascal.
- **Qui tranche :** Pascal.

## Comment saura-t-on que ça marche ?

Un lecteur de la section 4.1 sait dire, sans rouvrir le journal, qui est membre de JOURNAL, comment le dividende se calcule et se verse, comment une dépense se contrôle, et ce qui reste à trancher.
