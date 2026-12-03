# Mission 015 — la section 4.2, « Rémunérer : TAR et TSL »

> Fiche remplie par l'orchestrateur avant de confier la mission. Une mission = une phrase = une branche = une PR.

## Mission

**En une phrase (quoi, et pourquoi) :** Écrire la section 4.2 du document, qui dit ce que sont les projets TAR « Arbres & canopée » et TSL « Sols & eau » : des jetons de progrès, la vocation des douze familles, l'ouverture à l'émission par version, le profil de référence, la réserve, le seuil de précision pour émettre et les garde-fous du livre, pour que celui qui construira TAR et TSL sache ce qui est décidé, ce qui est ouvert, et qui décidera.

**Fichier :** `livre/04-2-remunerer-tar-et-tsl.md` (créé par la mission 005, réduit à son titre).

**Redite par l'agent :** Écrire la section 4.2, qui dit au futur ce que seront les jetons de progrès TAR et TSL (rattachement des familles, ouverture à l'émission, profil de référence, seuil de précision, réserve, garde-fous du livre), en séparant ce que Pascal a décidé, ce que le livre écrit et ce qui reste à trancher par Pascal, pour que celui qui les construira sache qui décidera de quoi.

## Les trois questions (règle de staffing)

| Question | Réponse | Conséquence |
|---|---|---|
| Peut-il redire la mission en une phrase, avec son but ? | oui, à vérifier à sa redite | — |
| Sait-il comment faire ? | oui | Le fond est borné par les sources autorisées ci-dessous ; la forme par l'ADR 0002 ; les mots par le glossaire |
| A-t-il les moyens ? | oui, sous condition | Le livre est hors dépôt : l'orchestrateur fournit la reconnaissance de caractères du ch. 19 hors de la copie de travail ; elle peut contenir des fautes de lecture |

**Temps de la main :** donner — par décision de l'orchestrateur prise par délégation de Pascal (journal l. 356), l'agent rend son plan avec son texte : la liste de ce que les sources ne disent pas, et de ce qu'il a écrit « à trancher par Pascal ».

**Degré de la main :** le chef tranche.

## Ma réponse d'abord

> Non donnée. Elle est réservée à Pascal ; il a remis à l'orchestrateur, le 3 décembre 2026, « toutes les décisions nécessaires pour finir d'écrire le livre » (journal l. 352) sans la donner. L'agent suit la fiche.

## L'Homme

- **Agent :** `dev`, en rédacteur
- **Modèle :** opus
- **Ce qui ne lui est pas demandé :** donner l'état d'ouverture famille par famille (annexe F) ; comparer aux cadres existants (annexe E) ; décrire JOURNAL (section 4.1) ou GFG (section 5) au-delà du nécessaire ; dire la qualification juridique (section 7) ; fixer un taux de réserve ou une pondération.

## Harnais

- **Peut (périmètre) :** `livre/04-2-remunerer-tar-et-tsl.md` ; `livre/sources.json` pour y ajouter, à la forme des entrées voisines, une source qui manque (décision du journal l. 356) ; une ligne en fin de `pilotage/journal.md`.
- **Câblé (ne peut pas) :** le contrôle des demandes de fusion lance la commande du livre. Le reste est tenu à la main par l'orchestrateur.
- **Ne doit pas (écrit) :**
  - présenter au présent JOURNAL, TAR, TSL, GFG, GroundForest ou une blockchain : ce sont des projets ; futur ou tournure nominale ;
  - écrire un chiffre pour un paramètre ouvert : le document dit qui décide, quand, et dans quelle plage si elle est connue ;
  - prêter à Pascal, au livre ou à une source ce qu'ils n'écrivent pas ; exposer de sa propre connaissance ;
  - combler un silence des sources : ce qui n'est pas tranché s'écrit « à trancher par Pascal », à l'état « ouvert » ;
  - employer un terme refusé (`outils/termes.json`) ; s'écarter des mots du glossaire ;
  - citer le livre ou le manuscrit de Bultot autrement que par de courtes citations, avec chapitre et section ;
  - toucher au script, à ses cas, à `outils/termes.json`, à `outils/exceptions.json`, aux autres fichiers de `livre/` (un écart constaté ailleurs se signale).
  - écrire « 80/20 » ou un taux de réserve autrement que comme l'hypothèse ou l'exemple que la source donne, dit comme tel ; contredire la ligne « réserve de garantie » du registre (`pascal-2026-11-28-reserve-de-garantie`, L3 Q5 bis).

- **Sources autorisées :** les décisions de Pascal au registre (`pascal-2026-11-28-tar-tsl`, `pascal-2026-11-29-jetons-de-progres`, `pascal-2026-11-28-seules-les-familles-comptent`, `pascal-2026-11-28-vocation-et-ouverture`, `pascal-2026-12-01-vocations-des-familles`, `pascal-2026-11-28-profil-de-reference`, `pascal-2026-11-28-seuil-de-precision`, `pascal-2026-11-28-reserve-de-garantie`, `pascal-2026-11-28-parametres-ouverts-et-amorcage`, `pascal-2026-12-01-aucune-emission-decidee`, `pascal-2026-11-29-pas-de-jeton-d-abord`, `pascal-2026-12-02-monnaie-du-vivant-selon-le-contexte`, `pascal-2026-12-02-boussole-sans-regle`, et celles qu'elles citent) ; `docs/brief.md` (critiques 4, 5 et 6) ; `docs/audit/L3-registre-decisions.md` (§0 et §0 bis) ; le livre, ch. 19 (et ch. 20 §2.1 pour la réserve) ; le paquet `nemeton` à `v2026.11.49` pour le niveau de précision ; le glossaire et les sections écrites.

## Journal

- **Ce que l'agent inscrit :** une ligne par rendu et par aller-retour, en fin de `pilotage/journal.md`.

## Valeur provisoire (chiffre, réglage)

- **Valeur provisoire :** aucune.

## Dépend de / rouge attendu jusqu'à

014 (fusionnée). Aucun rouge attendu. Les termes « jeton », « émission », « établissement du profil de référence », « nom de la règle de rattachement » sont « à trancher par Pascal » au glossaire.

## Tests

- **Comment saura-t-on que c'est juste :**
  - la commande du livre rend 0, et les essais du script aussi ;
  - le relecteur, qui n'a pas vu le travail, rouvre chaque source et vérifie chaque citation mot pour mot ;
  - il vérifie qu'aucune phrase ne dit plus que sa source, qu'aucun projet n'est au présent, qu'aucun chiffre ouvert n'est fixé ;
  - il vérifie l'accord avec le glossaire et les sections écrites (mêmes mots pour les mêmes choses).

## Terrain

- **Échantillon que Pascal vérifiera :** le tableau de la vocation des douze familles ; le paragraphe sur la réserve ; les garde-fous du livre.

## Qui veille, qui tranche

- **Relecteur :** `relecteur`, puis l'orchestrateur par délégation de Pascal ; Pascal à sa lecture d'ensemble.
- **Critère d'arrêt de la relecture :** 3 allers-retours ; au-delà, l'orchestrateur tranche par délégation et le dit.
- **Qui tranche :** l'orchestrateur dans la portée de la délégation ; Pascal pour tout le reste.

## Comment saura-t-on que ça marche ?

Un forestier qui gère une forêt lit la section et sait dire ce qui, dans sa gestion, donnerait lieu à des jetons, ce qui n'en donnerait pas, et ce qui reste à décider et par qui.
