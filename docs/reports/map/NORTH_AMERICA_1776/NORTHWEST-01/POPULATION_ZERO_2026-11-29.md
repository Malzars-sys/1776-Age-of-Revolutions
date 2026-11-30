# Pays décentralisés sans population au départ de 1776

29 novembre 2026 · `IMPLEMENTED_READY_FOR_RUNTIME_VALIDATION`

## Diagnostic et correction

Le sélecteur de population de NORTHWEST-01 redistribuait les cohortes existantes dans chaque région. En Arizona, il n'y avait pas de cohorte `hokan` et les cohortes `paiute` et `oodham` sont allées à d'autres propriétaires. Au Sonora, le sélecteur `oodham` attribuait la cohorte préexistante à `S71` et `SC1`. Les deux nouveaux territoires `S72` et `S74` ont donc été créés dans l'histoire des États sans bloc de population correspondant. L'[inventaire d'une ancienne partie](../../../performance/INITIAL_SIMULATION_ISSUE56_2026_11_17/ECONOMIC_GOALS_2026_11_18/REPORT_FR.md) affichait déjà zéro pour les deux pays.

| Pays | Région du jeu | Provinces | Population avant | Population après |
|---|---|---:|---:|---:|
| Peuples du Colorado (`S72`) | `STATE_ARIZONA` | 19 | 0 | 3 000 |
| Seris (`S74`) | `STATE_SONORA` | 4 | 0 | 2 000 |

- **Colorado.** Les 3 000 habitants représentent un premier noyau mohave dans la vallée du bas Colorado. K. M. Stewart, « Mohave », *Handbook of North American Indians*, vol. 10, p. 57, tableau 1, rapporte 3 000 Mohaves estimés par Garcés en 1776 et 3 000 vers 1770 selon Kroeber. La vallée historique s'étend sur les deux rives. Le chiffre sert d'ordre de grandeur pour la portion jouable, sans ventilation par rive ni extrapolation à tous les peuples regroupés sous `S72`. [Stewart, tableau 1](https://nrm.dfg.ca.gov/FileHandler.ashx?DocumentID=9503)
- **Sonora.** Les 2 000 habitants reprennent l'estimation d'environ 1780 rapportée par W. J. McGee d'après Velasco, arrondie et utilisée comme approximation pour 1776. L'estimation couvre les Comcaac, tandis que le territoire du mod est une représentation agrégée du littoral. Les sources divergent sur les effectifs et leurs périmètres. [McGee, p. 135](https://upload.wikimedia.org/wikipedia/commons/e/e2/The_Seri_Indians_%28IA_cu31924104084870%29.pdf) · [El Colegio de Sonora, tableau 6, p. 108](https://repositorio.colson.edu.mx/server/api/core/bitstreams/474f9e02-0dc0-473e-bae3-7970f15775ea/content)
- Les deux cohortes utilisent `hokan`, une culture déjà déclarée dans les deux pays, et sa religion par défaut `animist`. Ce choix réutilise la représentation du mod. L'identification linguistique du seri comme isolat est documentée. [Marlett, 2025, §3](https://www.scielo.org.mx/pdf/clcm/v12/2007-736X-clcm-12-e348.pdf)

L'opération ajoute les deux cohortes dans `common/history/pops/05_north_america.txt`. La population déclarée passe de 35 283 à 38 283 en Arizona, de 73 293 à 75 293 au Sonora et de 837 290 986 à 837 295 986 dans l'ensemble des fichiers. L'ancien regroupement californien `hokan` couvre un périmètre large et ne ventile pas les effectifs par peuple. Un éventuel recouvrement avec les Mohaves de l'autre rive ne peut donc être quantifié. Les autres cohortes ont gardé leurs effectifs.

## Vérification

Audit avant et après avec `python -B audit.py before` et `python -B audit.py after` depuis la racine du dépôt. Le script temporaire a réutilisé `parse`, `walk` et `normalized` de `tools/validate_diplomacy_ottoman_1776.py`, avec Victoria 3 **1.15.0** comme référence vanilla et `6b6b6a7a` comme HEAD du workspace. Pour reproduire le croisement, monter les `.txt` de `common/country_definitions`, `common/history/states` et `common/history/pops` par chemin relatif, avec priorité aux fichiers du mod. Relever chaque `create_state` doté de provinces, puis sommer les `create_pop.size` de chaque couple région–propriétaire et agréger par pays. Retenir les propriétaires dont `country_type = decentralized` pour le décompte demandé.

- 646 pays avec territoire, dont 260 déclarés décentralisés dans les données, et 1 411 couples région–propriétaire examinés. Le nombre de pays décentralisés à zéro passe de **2 à 0**. Les Apaches (`APC`) gardent une province sans cohorte propre au Sonora et ont des populations dans leurs autres régions.
- Les deux nouvelles cohortes utilisent des couples région–propriétaire existants. La comparaison de l'arbre de scripts après retrait de ces deux blocs retrouve exactement le contenu initial. `git diff --check -- common/history/pops/05_north_america.txt` réussit.
- SHA-256 de `05_north_america.txt` avant `1768e7fd4cfb976a7a613d66e15f43eeda5703a9dd6cb279fbb51470d35b2778`, après `9e832a4578fedbbab5730700eeaed802f2dd05467382022cd3cbde436899c3d4`.

Le contrôle en jeu reste à faire sur une nouvelle partie au 1er janvier 1776. Ouvrir les fiches de `S72` et `S74` et vérifier la présence des deux populations, avec les Hopis et les O’odham comme témoins voisins. Après quelques jours de simulation, sauvegarder puis recharger pour vérifier que les deux populations sont toujours présentes.
