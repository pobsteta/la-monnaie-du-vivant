# Mission 019 — la section 7, « Cadre réglementaire »

> Fiche remplie par l'orchestrateur avant de confier la mission. Une mission = une phrase = une branche = une PR.

## Mission

**En une phrase (quoi, et pourquoi) :** Écrire la section 7 du document, qui nomme les textes à examiner avant toute émission et inscrit la qualification de JOURNAL, TAR et TSL comme « à instruire par un juriste avant toute émission », sans rien conclure, pour que le juriste qui sera saisi sache par où commencer et que le lecteur sache que rien n'est qualifié.

**Fichier :** `livre/07-cadre-reglementaire.md` (créé par la mission 005, réduit à son titre).

**Redite par l'agent :** Écrire une section 7 courte qui nomme, à partir des textes ouverts à leur source, ce qu'un juriste devra examiner avant toute émission, et qui dit que JOURNAL, TAR et TSL ne sont pas qualifiés, pour que le juriste sache par où commencer et que le lecteur sache qu'aucun jeton n'est qualifié ni offert.

## Les trois questions (règle de staffing)

| Question | Réponse | Conséquence |
|---|---|---|
| Peut-il redire la mission en une phrase, avec son but ? | oui, à vérifier à sa redite | — |
| Sait-il comment faire ? | oui | Le fond est borné par les sources autorisées ci-dessous ; la forme par l'ADR 0002 ; les mots par le glossaire |
| A-t-il les moyens ? | oui, sous condition | Les textes officiels sont à acquérir à leur source (EUR-Lex, Légifrance, AMF) par l'agent, avec WebFetch ; un texte qu'il n'a pas pu ouvrir n'est pas cité comme lu |

**Temps de la main :** donner — par décision de l'orchestrateur prise par délégation de Pascal (journal l. 356), l'agent rend son plan avec son texte : la liste de ce que les sources ne disent pas, et de ce qu'il a écrit « à trancher par Pascal ».

**Degré de la main :** le chef tranche.

## Ma réponse d'abord

> Non donnée. Elle est réservée à Pascal ; il a remis à l'orchestrateur, le 3 décembre 2026, « toutes les décisions nécessaires pour finir d'écrire le livre » (journal l. 352) sans la donner. L'agent suit la fiche.

## L'Homme

- **Agent :** `dev`, en rédacteur
- **Modèle :** opus
- **Ce qui ne lui est pas demandé :** qualifier un jeton ; dire qu'un texte s'applique ou ne s'applique pas ; donner un avis juridique ; résumer un texte au-delà de son objet tel que son titre ou son article premier le dit.

## Harnais

- **Peut (périmètre) :** `livre/07-cadre-reglementaire.md` ; `livre/sources.json` pour y ajouter, à la forme des entrées voisines, une source qui manque (décision du journal l. 356) ; une ligne en fin de `pilotage/journal.md`.
- **Câblé (ne peut pas) :** le contrôle des demandes de fusion lance la commande du livre. Le reste est tenu à la main par l'orchestrateur.
- **Ne doit pas (écrit) :**
  - présenter au présent JOURNAL, TAR, TSL, GFG, GroundForest ou une blockchain : ce sont des projets ; futur ou tournure nominale ;
  - écrire un chiffre pour un paramètre ouvert : le document dit qui décide, quand, et dans quelle plage si elle est connue ;
  - prêter à Pascal, au livre ou à une source ce qu'ils n'écrivent pas ; exposer de sa propre connaissance ;
  - combler un silence des sources : ce qui n'est pas tranché s'écrit « à trancher par Pascal », à l'état « ouvert » ;
  - employer un terme refusé (`outils/termes.json`) ; s'écarter des mots du glossaire ;
  - citer le livre ou le manuscrit de Bultot autrement que par de courtes citations, avec chapitre et section ;
  - toucher au script, à ses cas, à `outils/termes.json`, à `outils/exceptions.json`, aux autres fichiers de `livre/` (un écart constaté ailleurs se signale).
  - écrire une conclusion juridique, même prudente (« relèverait sans doute de ») : la section nomme, elle ne qualifie pas ;
  - citer un texte sans l'avoir ouvert à sa source officielle : numéro, titre exact, date, adresse, et la date de consultation dans la note du registre ;
  - allonger la liste de sa propre initiative au-delà de ce que le brief (critique 3), la section 0 et les sections 4 et 5 appellent : règlement MiCA ; ce que la page de l'AMF déjà au registre nomme ; les cadres que le brief cite pour TAR et TSL. Un texte que l'agent juge utile sans qu'une source du dépôt l'appelle se propose à part, dans le rendu, et ne s'écrit pas.

- **Sources autorisées :** `docs/brief.md` (critique 3) ; les décisions `pascal-2026-11-28-titre-et-avertissement`, `pascal-2026-12-01-avertissement-ne-se-presente-pas-comme`, `pascal-2026-12-01-aucune-emission-decidee`, `pascal-2026-11-28-hors-perimetre` ; `texte-amf-crypto-actifs` ; la section 0 ; les textes officiels à leur source (règlement (UE) 2023/1114 sur EUR-Lex en premier) ; le glossaire.

## Journal

- **Ce que l'agent inscrit :** une ligne par rendu et par aller-retour, en fin de `pilotage/journal.md`.

## Valeur provisoire (chiffre, réglage)

- **Valeur provisoire :** aucune.

## Dépend de / rouge attendu jusqu'à

014 (fusionnée). Aucun rouge attendu.

## Tests

- **Comment saura-t-on que c'est juste :**
  - la commande du livre rend 0, et les essais du script aussi ;
  - le relecteur, qui n'a pas vu le travail, rouvre chaque source et vérifie chaque citation mot pour mot ;
  - il vérifie qu'aucune phrase ne dit plus que sa source, qu'aucun projet n'est au présent, qu'aucun chiffre ouvert n'est fixé ;
  - il vérifie l'accord avec le glossaire et les sections écrites (mêmes mots pour les mêmes choses).

## Terrain

- **Échantillon que Pascal vérifiera :** la liste des textes, un par un, et la phrase qui dit que rien n'est qualifié.

## Qui veille, qui tranche

- **Relecteur :** `relecteur`, puis l'orchestrateur par délégation de Pascal ; Pascal à sa lecture d'ensemble.
- **Critère d'arrêt de la relecture :** 3 allers-retours ; au-delà, l'orchestrateur tranche par délégation et le dit.
- **Qui tranche :** l'orchestrateur dans la portée de la délégation ; Pascal pour tout le reste.

## Comment saura-t-on que ça marche ?

Un juriste lit la section et sait quels textes ouvrir et quelles questions on lui posera ; un lecteur pressé sait qu'aucun jeton n'est qualifié ni offert.
