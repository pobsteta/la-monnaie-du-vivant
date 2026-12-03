# Mission 017 — l'annexe B, table de passage entre les douze dimensions du livre et les familles du paquet

> Fiche remplie par l'orchestrateur avant de confier la mission. Une mission = une phrase = une branche = une PR.

## Mission

**En une phrase (quoi, et pourquoi) :** Écrire l'annexe B du document, qui met en face de chacune des douze dimensions du livre (ch. 17) la famille du paquet `nemeton` à la version citée, avec les noms des deux côtés et les écarts constatés, pour que le lecteur du livre retrouve dans le paquet ce qu'il a lu, et que cette table reste comme trace historique.

**Fichier :** `livre/annexe-b-table-de-passage.md` (créé par la mission 005, réduit à son titre).

**Redite par l'agent :** Écrire l'annexe B, qui met en face de chacune des douze dimensions du chapitre 17 du livre la famille du paquet `nemeton` à `v2026.11.49` portant la même lettre, avec les noms des deux côtés et les écarts constatés dans les libellés, pour que le lecteur du livre retrouve dans le paquet ce qu'il a lu ; sans juger lequel des deux est le bon (le code fait foi pour la mesure), et en écrivant « à trancher par Pascal » ce que les sources ne tranchent pas.

## Les trois questions (règle de staffing)

| Question | Réponse | Conséquence |
|---|---|---|
| Peut-il redire la mission en une phrase, avec son but ? | oui, à vérifier à sa redite | — |
| Sait-il comment faire ? | oui | Le fond est borné par les sources autorisées ci-dessous ; la forme par l'ADR 0002 ; les mots par le glossaire |
| A-t-il les moyens ? | oui, sous condition | Le livre est hors dépôt : l'orchestrateur fournit la reconnaissance de caractères du ch. 17 hors de la copie de travail ; elle peut contenir des fautes de lecture. Le paquet est cloné à l'étiquette citée dans `/tmp/nem49` |

**Temps de la main :** donner — par décision de l'orchestrateur prise par délégation de Pascal (journal l. 356), l'agent rend son plan avec son texte : la liste de ce que les sources ne disent pas, et de ce qu'il a écrit « à trancher par Pascal ».

**Degré de la main :** le chef tranche.

## Ma réponse d'abord

> Non donnée. Elle est réservée à Pascal ; il a remis à l'orchestrateur, le 3 décembre 2026, « toutes les décisions nécessaires pour finir d'écrire le livre » (journal l. 352) sans la donner. L'agent suit la fiche.

## L'Homme

- **Agent :** `archiviste`
- **Modèle :** sonnet
- **Ce qui ne lui est pas demandé :** décrire les indicateurs (section 3) ; dire la vocation TAR ou TSL des familles (section 4.2) ; juger lequel des deux noms est le bon : le code fait foi pour la mesure.

## Harnais

- **Peut (périmètre) :** `livre/annexe-b-table-de-passage.md` ; `livre/sources.json` pour y ajouter, à la forme des entrées voisines, une source qui manque (décision du journal l. 356) ; une ligne en fin de `pilotage/journal.md`.
- **Câblé (ne peut pas) :** le contrôle des demandes de fusion lance la commande du livre. Le reste est tenu à la main par l'orchestrateur.
- **Ne doit pas (écrit) :**
  - présenter au présent JOURNAL, TAR, TSL, GFG, GroundForest ou une blockchain : ce sont des projets ; futur ou tournure nominale ;
  - écrire un chiffre pour un paramètre ouvert : le document dit qui décide, quand, et dans quelle plage si elle est connue ;
  - prêter à Pascal, au livre ou à une source ce qu'ils n'écrivent pas ; exposer de sa propre connaissance ;
  - combler un silence des sources : ce qui n'est pas tranché s'écrit « à trancher par Pascal », à l'état « ouvert » ;
  - employer un terme refusé (`outils/termes.json`) ; s'écarter des mots du glossaire ;
  - citer le livre ou le manuscrit de Bultot autrement que par de courtes citations, avec chapitre et section ;
  - toucher au script, à ses cas, à `outils/termes.json`, à `outils/exceptions.json`, aux autres fichiers de `livre/` (un écart constaté ailleurs se signale).

- **Sources autorisées :** le livre, ch. 17 (et ch. 16 pour le nom 12D – VIVREENFORET) ; le paquet `nemeton` à `v2026.11.49` (clés `nemeton-…` du registre, `R/indicator-config.R` surtout) ; les décisions `pascal-2026-11-29-noms-des-familles`, `pascal-2026-11-28-vivreenforet`, `pascal-2026-12-01-vivreenforet-specifie`, `pascal-2026-11-28-autorite-code-document`, `pascal-2026-12-02-nemeton-methode-entiere` ; la section 3, le glossaire et l'annexe C, pour s'accorder.

## Journal

- **Ce que l'agent inscrit :** une ligne par rendu et par aller-retour, en fin de `pilotage/journal.md`.

## Valeur provisoire (chiffre, réglage)

- **Valeur provisoire :** aucune.

## Dépend de / rouge attendu jusqu'à

006 et 009 (fusionnées). Aucun rouge attendu.

## Tests

- **Comment saura-t-on que c'est juste :**
  - la commande du livre rend 0, et les essais du script aussi ;
  - le relecteur, qui n'a pas vu le travail, rouvre chaque source et vérifie chaque citation mot pour mot ;
  - il vérifie qu'aucune phrase ne dit plus que sa source, qu'aucun projet n'est au présent, qu'aucun chiffre ouvert n'est fixé ;
  - il vérifie l'accord avec le glossaire et les sections écrites (mêmes mots pour les mêmes choses).

## Terrain

- **Échantillon que Pascal vérifiera :** la table elle-même, ligne par ligne, et les écarts de nom ou de contenu qu'elle relève.

## Qui veille, qui tranche

- **Relecteur :** `relecteur`, puis l'orchestrateur par délégation de Pascal ; Pascal à sa lecture d'ensemble.
- **Critère d'arrêt de la relecture :** 3 allers-retours ; au-delà, l'orchestrateur tranche par délégation et le dit.
- **Qui tranche :** l'orchestrateur dans la portée de la délégation ; Pascal pour tout le reste.

## Comment saura-t-on que ça marche ?

Quelqu'un qui a le livre ouvert au chapitre 17 trouve, pour chaque dimension, la famille du paquet qui lui répond, et voit où les deux ne disent pas la même chose.
