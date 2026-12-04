# Mission 025 — la section 7 : ajouter les textes proposés et non écrits

> Fiche remplie par l'orchestrateur avant de confier la mission. Une mission = une phrase = une branche = une PR.

## Mission

**En une phrase (quoi, et pourquoi) :** Ajouter à la section 7 les textes que le rédacteur de la mission 019 avait proposés sans les écrire, chacun ouvert à sa source officielle ou dit non ouvert, sans rien qualifier, pour que le juriste qui sera saisi ait la liste entière des textes à examiner.

**Fichier :** `livre/07-cadre-reglementaire.md` ; et `livre/annexe-d-questions-ouvertes.md` si une question ouverte de la section 7 change.

**Redite par l'agent :** ajouter à la section 7, sans rien récrire, les textes de la liste (ordonnance n° 2024-936, décret n° 2025-169, règlement (UE) 2024/3012, orientations JC 2024 28, directives sur la monnaie électronique et sur les services de paiement, décret de 2018 et arrêté du 5 septembre 2025 du Label bas-carbone), chacun dit ouvert à sa source ou nommé par une source et non ouvert, sans dire s'il s'applique, pour que le juriste ait la liste entière des textes à examiner.

## Les trois questions (règle de staffing)

| Question | Réponse | Conséquence |
|---|---|---|
| Peut-il redire la mission en une phrase, avec son but ? | oui, à vérifier à sa redite | — |
| Sait-il comment faire ? | oui | Le fond est borné par les sources autorisées ci-dessous ; la forme par l'ADR 0002 ; les mots par le glossaire |
| A-t-il les moyens ? | oui, sous condition | Les textes sont à ouvrir à leur source officielle (EUR-Lex, Légifrance, ESMA, AMF, ecologie.gouv.fr) avec WebFetch ; Légifrance refuse souvent l'outil : un texte non ouvert est nommé d'après la source publique qui le nomme, et dit non ouvert |

**Temps de la main :** donner — comme pour les missions 015 à 024 (journal l. 356), l'agent rend son plan avec son texte : la liste de ce que les sources ne disent pas, et de ce qu'il a écrit « à trancher par Pascal ».

**Degré de la main :** le chef tranche.

## Ma réponse d'abord

> Non donnée : Pascal a demandé « Ajoute la section 7 » (journal l. 410) sans la donner. L'agent suit la fiche.

## L'Homme

- **Agent :** `dev`, en rédacteur
- **Modèle :** opus
- **Ce qui ne lui est pas demandé :** qualifier un jeton ; dire qu'un texte s'applique ou ne s'applique pas ; résumer un texte au-delà de son titre et de son objet tel que son article premier le dit ; ajouter un texte hors de la liste de la fiche.

## Harnais

- **Peut (périmètre) :** `livre/07-cadre-reglementaire.md` ; et `livre/annexe-d-questions-ouvertes.md` si une question ouverte de la section 7 change ; `livre/sources.json` pour y ajouter, à la forme des entrées voisines, une source qui manque (décision du journal l. 356) ; une ligne en fin de `pilotage/journal.md`.
- **Câblé (ne peut pas) :** le contrôle des demandes de fusion lance la commande du livre. Le reste est tenu à la main par l'orchestrateur.
- **Ne doit pas (écrit) :**
  - présenter au présent JOURNAL, TAR, TSL, GFG, GroundForest ou une blockchain : ce sont des projets ; futur ou tournure nominale ;
  - écrire un chiffre pour un paramètre ouvert : le document dit qui décide, quand, et dans quelle plage si elle est connue ;
  - prêter à Pascal, au livre ou à une source ce qu'ils n'écrivent pas ; exposer de sa propre connaissance ;
  - combler un silence des sources : ce qui n'est pas tranché s'écrit « à trancher par Pascal », à l'état « ouvert » ;
  - employer un terme refusé (`outils/termes.json`) ; s'écarter des mots du glossaire ;
  - citer le livre ou le manuscrit de Bultot autrement que par de courtes citations, avec chapitre et section ;
  - toucher au script, à ses cas, à `outils/termes.json`, à `outils/exceptions.json`, aux autres fichiers de `livre/` (un écart constaté ailleurs se signale).
  - écrire une conclusion juridique, même prudente ;
  - donner un texte pour lu sans l'avoir ouvert : numéro, titre exact, date, adresse, date de consultation dans la note du registre ; un texte seulement vu nommé par une autre page est écrit « nommé par …, non ouvert » ;
  - dire pourquoi un texte pourrait concerner JOURNAL, TAR ou TSL autrement que par la question, posée sans réponse, que le juriste aura à instruire ;
  - sortir de la liste : (1) l'ordonnance n° 2024-936 du 15 octobre 2024 relative aux marchés de crypto-actifs ; (2) le décret n° 2025-169 du 21 février 2025 relatif aux marchés de crypto-actifs ; (3) le règlement (UE) 2024/3012 ; (4) les orientations de l'ESMA auxquelles renvoie la page de l'AMF ; (5) la directive sur la monnaie électronique et la directive sur les services de paiement ; (6) le texte de création du Label bas-carbone (décret de 2018) et l'arrêté du 5 septembre 2025, déjà au registre par l'annexe E.

- **Sources autorisées :** la parole de Pascal du 04/12/2026 (journal) ; la section 7 et le rendu de la mission 019 (journal, lignes de la mission 019) ; les textes officiels à leur source ; `texte-amf-crypto-actifs`, `texte-reglement-ue-2023-1114`, `texte-arrete-2025-09-05-label-bas-carbone` ; l'annexe E.

## Journal

- **Ce que l'agent inscrit :** une ligne par rendu et par aller-retour, en fin de `pilotage/journal.md`.

## Valeur provisoire (chiffre, réglage)

- **Valeur provisoire :** aucune.

## Dépend de / rouge attendu jusqu'à

019, 020, 022 et 024 (fusionnées). Aucun rouge attendu.

## Tests

- **Comment saura-t-on que c'est juste :**
  - la commande du livre rend 0, et les essais du script aussi ;
  - le relecteur, qui n'a pas vu le travail, rouvre chaque source et vérifie chaque citation mot pour mot ;
  - il vérifie qu'aucune phrase ne dit plus que sa source, qu'aucun projet n'est au présent, qu'aucun chiffre ouvert n'est fixé ;
  - il vérifie l'accord avec le glossaire et les sections écrites (mêmes mots pour les mêmes choses).

## Terrain

- **Échantillon que Pascal vérifiera :** la liste des textes ajoutés, un par un : lu ou non ouvert, et l'absence de toute qualification.

## Qui veille, qui tranche

- **Relecteur :** `relecteur`, puis Pascal (porte 3) : la délégation est éteinte.
- **Critère d'arrêt de la relecture :** 3 allers-retours ; au-delà, la décision remonte à Pascal.
- **Qui tranche :** Pascal.

## Comment saura-t-on que ça marche ?

Un juriste lit la section 7 et y trouve, pour chaque texte, son nom exact, où l'ouvrir, et si la rédaction l'a lu ; il n'y trouve aucune réponse à sa place.
