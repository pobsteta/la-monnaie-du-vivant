# Équipe de La monnaie du vivant

> Produit par l'orchestrateur avec `/imperatrice:mission`, **validé par Pascal** avant
> tout démarrage. Règle de staffing : un agent par mission qui passe les trois
> questions, jamais un agent « par principe ».

- **Statut :** validée
- **Validée par :** Pascal, le 29/11/2026 (« Oui je valide »), avec le contenu du premier cycle : sections 0, 2 et 3, annexes A et C

## Plafond humain

- **PR ouvertes en même temps, au plus :** 3
- **Rythme de relecture de Pascal :** _…_

## Délégation

> Ce que Pascal demande à l'orchestrateur de trancher à sa place (skill `methode`,
> « La délégation »). Vide : aucune délégation, Pascal tranche tout.

- **Portée :** « Prends toutes les décisions nécessaires pour finir d'écrire le livre » (parole de Pascal du 03/12/2026). Lecture de l'orchestrateur, dite à Pascal : la forme, le plan, les fiches de mission et l'équipe, la validation et la fusion des PR (portes 2 et 3).
- **Jusqu'à :** la dernière section et la dernière annexe écrites et fusionnées dans `main`.
- **Réservé à Pascal :** toute décision de fond sur JOURNAL, TAR, TSL ou GFG qu'il n'a pas prise (le document l'écrit « à trancher par Pascal ») ; la diffusion ; la licence (toujours, même si rien n'est écrit : sa réponse d'abord ;
  rendre la main ; ce qui touche l'extérieur et ne se défait pas)
- **Inscrite au journal le :** 03/12/2026 (l. 352)
- **Éteinte le :** 04/12/2026, à la fusion de la section 1 (PR 29) : son terme est atteint ; Pascal tranche de nouveau tout

### Délégation du 5 décembre 2026

- **Portée :** « Répond au mieux à toutes les questions et va au bout des 70 questions » (parole de Pascal du 05/12/2026). Lecture de l'orchestrateur, dite à Pascal : répondre à chaque question restante de l'annexe D, faire écrire les réponses par une mission relue, fusionner les PR.
- **Jusqu'à :** la fusion de la mission qui écrit ces réponses dans le document.
- **Réservé à Pascal :** ce que lui seul sait (la plateforme Néméton, le sommier, qui construira GroundForest) ; la valeur des paramètres ; ce que le juriste dira ; la diffusion ; la licence (toujours : sa réponse d'abord ; rendre la main ; ce qui touche l'extérieur et ne se défait pas).
- **Inscrite au journal le :** 05/12/2026 (l. 444)

## Le vivier (catalogue, pas une équipe)

| Agent | A / plan | Modèle | Écrit du code ? |
|---|---|---|---|
| `contradicteur` | Abstraction · Polos | opus | non |
| `acquereur` | Acquisition · Ponos | sonnet | non (référentiels et données) |
| `archiviste` | Archivage · Pontos | sonnet | non (docs) |
| `analyste` | Analyse · Ponos | sonnet | non |
| `afficheur` | Affichage · Ponos | sonnet | oui (interface) |
| `dev` | réalisation · Ponos | sonnet | oui |
| `testeur` | réalisation · Ponos | sonnet | oui (tests) |
| `relecteur` | contrôle · C3 | opus | non (lecture seule) |

## Missions

| Mission | Agent | Modèle | Temps de la main | Les 3 questions | Cycle |
|---|---|---|---|---|---|
| 001 — registre des sources | `acquereur` | sonnet | donner | oui, oui, oui sous condition (le livre, fourni par l'orchestrateur) | 1, vague 1 |
| 002 — cas d'essai du vérificateur | `testeur` | sonnet | donner | trois oui | 1, vague 1 |
| 004 — référence nemeton et contrôle quotidien | `dev` | sonnet | donner | oui, oui, oui sous condition (premier lancement par l'orchestrateur) | 1, vague 1 |
| 003 — script de vérification et commande | `dev` | sonnet | donner | fiche à écrire ; dépend de 002 | 1, vague 2 |
| 005 — squelette du document (un fichier par section et annexe) | `archiviste` | sonnet | donner | fiche à écrire ; dépend de 003 | 1, vague 2 |
| 006 — section 3 « Mesurer » | `dev` (rédacteur) | opus | donner | fiche à écrire ; dépend de 001, 003, 004, 005 | 1, vague 3 |
| 007 — section 0 « Avertissement et mode de lecture » | `dev` (rédacteur) | sonnet | donner | fiche à écrire ; dépend de 001, 005 | 1, vague 3 |
| 008 — section 2 « La boussole » | `dev` (rédacteur) | sonnet | donner | fiche à écrire ; dépend de 001, 005 ; a besoin du livre | 1, vague 3 |
| 009 — annexes A (glossaire) et C (incohérences des dépôts) | `archiviste` | sonnet | donner | fiche à écrire ; dépend de 006 | 1, vague 4 |
| 010 — corriger la matrice et le rapport de l'audit d'après le livre | `analyste` | sonnet | donner | fiche à écrire ; a besoin du livre | planifié, hors cycle 1 |
| 013 — porter dans le document cinq décisions de Pascal du 02/12/2026 (glossaire, section 3, registre, ADR 0002) | `acquereur`, `dev` | sonnet, opus | donner | oui à vérifier au plan, oui, oui ; validée par Pascal le 02/12/2026 | hors vagues, après 009 |
| 014 — section 4.1 « Rémunérer : JOURNAL » | `dev` (rédacteur) | opus | donner | oui à vérifier au plan, oui, oui sous condition ; validée par Pascal le 03/12/2026 | cycle 2 |
| 015 — section 4.2 « Rémunérer : TAR et TSL » | `dev` (rédacteur) | opus | donner | oui, oui, oui sous condition (livre hors dépôt) ; validée par l'orchestrateur par délégation le 03/12/2026 | cycle 3, vague A |
| 016 — section 5 « Gouverner : GFG » | `dev` (rédacteur) | opus | donner | idem | cycle 3, vague A |
| 017 — annexe B (table de passage) | `archiviste` | sonnet | donner | idem | cycle 3, vague A |
| 018 — section 6 « Architecture » | `dev` (rédacteur) | opus | donner | idem ; dépend de 015 et 016 | cycle 3, vague B |
| 019 — section 7 « Cadre réglementaire » | `dev` (rédacteur) | opus | donner | idem ; textes à acquérir | cycle 3, vague B |
| 020 — annexes E et F (cadres existants ; ouverture à l'émission) | `archiviste` | opus | donner | idem ; dépend de 015 | cycle 3, vague B |
| 021 — section 8 « État d'avancement » | `dev` (rédacteur) | sonnet | donner | idem ; dépend de toutes les sections | cycle 3, vague C |
| 022 — annexe D (questions ouvertes et paramètres) | `archiviste` | sonnet | donner | idem ; dépend de toutes les sections | cycle 3, vague C |
| 023 — section 1 « Résumé » et suites du glossaire | `dev` (rédacteur) | opus | donner | idem ; écrit en dernier | cycle 3, vague D |

### Ce que la proposition ne couvre pas

- **Le contenu du premier cycle est proposé, non tranché** : sections 0, 2 et 3, annexes A et C (spec §9). Les sections 4 à 8 viennent ensuite.
- **Sept fiches restent à écrire** (003, 005 à 010) : chacune le sera avant que sa vague démarre, et soumise à Pascal avec elle.
- **Le vivier n'a pas de rédacteur** : les sections sont confiées à `dev`, puisque dans ce dépôt « coder » se lit « rédiger » (`CLAUDE.md`).
- **Les agents du plugin ne sont pas installés dans la session de l'orchestrateur** : il lance des agents généraux avec le texte de rôle du plugin. Le harnais n'est donc pas câblé.
- **Le livre est hors dépôt** : les missions 001, 008 et 010 dépendent du texte que Pascal a joint le 28/11/2026, présent dans la session de l'orchestrateur seulement.
- **Les ADR 0001 (outil du PDF) et 0004 (licence) restent à instruire**, avant la première diffusion.
- **« Ma réponse d'abord »** est à remplir par Pascal sur chaque fiche, ou à écarter par lui d'un mot.
