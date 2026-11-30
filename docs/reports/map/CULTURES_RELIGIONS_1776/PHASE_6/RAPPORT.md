# Cultures et religions de 1776 · Révision finale avant test moteur

Sur `integration/next-update`, la phase 6 complète les phases 4 et 5. L’inventaire a été relu à l’échelle du monde. Les nouveaux classements portent sur des communautés identifiées dans les données et corroborées par des sources. Les cas dont la localisation, la chronologie ou la répartition reste incertaine gardent leurs entrées antérieures.

## Lots intégrés

| Région | Modification | Population nominale concernée |
| --- | --- | ---: |
| Amériques | **Guna** chez `K81` au Panama. **Garifuna** chez `C81` à Saint-Vincent. Le trait guna rejoint le groupe chibchan. Le trait garifuna rejoint le groupe arawak, avec l’héritage de la diaspora africaine. | 2 881 et 5 000 |
| Mariannes et Australie | **Chamorro** dans la part des Mariannes administrée par `PHI`. **Arrernte** chez `ARR` au Territoire du Nord et **Yolŋu** chez `YGU` dans le même État. Préservation des affiliations religieuses de leurs blocs. | 3 053, 13 840 et 1 000 |
| Nénètsie | **Nénètse** dans le fragment `NNT` de Nénètsie. Trait distinct de l’ougrien, groupe ouralien commun. Le bloc ougrien du fragment de l’Ob conserve son classement. | 3 008 |
| Yémen et Boukhara | **Juifs yéménites** sous `ZAI` et `LAH`, **Juifs boukhariotes** sous `BUK`. Groupes linguistiques sémitique et iranien, tradition israélite commune et religion juive conservée. | 17 003 et 4 001 |
| Gondar | **Beta Israel** dans deux blocs juifs de la part éthiopienne de Gondar. Le trait amharique, l’héritage abyssin et la religion juive sont conservés. | 14 204 |
| Égypte, Anatolie, Caucase, Iran et Corne de l’Afrique | Création de **Copte orthodoxe**, **Apostolique arménienne** et **Tewahedo**. Ventilation de blocs auparavant orthodoxes orientaux, chacun selon l’intersection de l’Église, de la culture et du fragment. | 295 536, 1 234 384 et 1 329 953 |
| Hokkaidō et Bénin historique | Création des **Traditions aïnoues** et **Traditions edo** dans les blocs aïnous ou edo jusque-là sous Animisme dans leurs noyaux. | 25 169 et 464 164 |
| Ladakh | **Drukpa Kagyu** reprend une entrée déjà en jeu pour la religion de l’État et du souverain. Le bloc tibétain Gelugpa et les minorités gardent leurs affiliations. | 0 |

Sept religions d’État sont précisées. `AIN` et `BEN` prennent les traditions aïnoues et edo. `ETH`, `GJM`, `SHW` et `TGR` prennent Tewahedo. `LAD` prend Drukpa Kagyu. La religion d’État est l’indicateur du moteur pour les institutions ou autorités représentées. Dans le cas aïnou, elle représente la tradition du pays de jeu et ne suppose aucune Église centralisée. Les cultures principales sont mises à jour pour Guna, Garifuna, Nénètse, Arrernte et Yolŋu. Les cultures génériques restent également principales chez `NNT` et `ARR` pour leurs fragments témoins.

Six patries sont ajoutées. Le moteur les applique à l’échelle de l’État, ce qui inclut des territoires voisins dans les États composites des Antilles, des Mariannes et du Territoire du Nord. Les patries indigènes existantes ont été conservées. Les deux patries australiennes de Nouvelle-Zélande sont retirées. Les sept australiennes en Australie restent nécessaires au périmètre calculé par `use_culture_states` pour la libération et la formation d’`AST`. `NZL` utilise sa liste explicite. La colonisation britannique d’Australie commence en 1788, et les premières implantations européennes en Nouvelle-Zélande sont postérieures à 1776. [National Library of Australia](https://www.library.gov.au/learn/digital-classroom/australian-migration/colonies) · [Te Ara](https://teara.govt.nz/en/history/print)

## Cas conservés après examen

| Ensemble | Décision |
| --- | --- |
| Europe et dénominations protestantes | Maintien des confessions génériques là où un bloc mêle des Églises ou ne documente que le protestantisme. Les communautés de migrants restent telles quelles quand leurs origines ou la date d’établissement ne sont pas identifiées par province. |
| Islam et religions du Proche-Orient | L’imamat qâsimide relève du zaydisme. Les tailles et emplacements de ses blocs chiites ne permettent pas de séparer les courants. Le type de gouvernement de `ZAI` représente déjà l’imamat et la religion reste Chiite. Pas d’attribution des blocs mixtes du Liban aux Druzes, des blocs kurdes aux Yézidis ou des blocs juifs de Crimée aux Karaïtes. Les Églises syriaques, les Assyriens orthodoxes orientaux et les catholiques restent dans leurs catégories existantes. [Cambridge, Zaydism at the Crossroads](https://www.cambridge.org/core/books/abs/shii-islam/zaydism-at-the-crossroads/5C56345CCC8B985C2C9D9A45C56E7C5D) |
| Afrique du Nord, subsaharienne et Madagascar | Les classifications locales documentées des phases 3 à 5 sont reprises. Les blocs fon du Togo, les secteurs du Kasaï et de l’Angola, les traditions nilotiques et des Grands Lacs, ainsi que les blocs côtiers, diasporiques et composites demandent une attribution plus fine. Les 13 instructions orphelines d’Algérie restent à 78 642 personnes nominales. [Dossiers de la phase 4](../PHASE_4/RAPPORT.md) |
| Asie orientale et intérieure | Les blocs tibétains génériques ne suffisent pas pour retirer une part gelugpa et attribuer des effectifs Sakya ou Bön. Le rattachement de la cour du Ladakh est distingué de son peuplement. Les blocs chinois ne permettent pas de distinguer les pratiques confucéennes, bouddhiques, taoïstes et ancestrales en affiliations exclusives. En Sibérie, l’Ob, le Kamtchatka et les autres agrégats mixtes restent conservés hors corrections localisées. |
| Pacifique et Australasie | Conservation des agrégats là où un État ou fragment combine des îles ou des clans difficiles à localiser. Les deux blocs polynésiens isolés des deux Micronésies restent à 271 chacun. Les traditions māories déjà introduites et les blocs d’Animisme qui demandent une ventilation locale sont conservés. |
| Amériques | Les configurations de Terre-Neuve et du Labrador laissent ouvertes la résidence permanente, la saisonnalité et l’attribution par territoire. Les traditions locales insuffisamment documentées conservent Animisme ou la confession existante. Le bloc garifuna hérite de la religion protestante de son POP antérieur. Le pays `C81` garde sa religion d’État Animisme. Les sources du lot documentent l’identité culturelle et ne ventilent pas les religions à Saint-Vincent. |

La [revue de nomenclature](NOMENCLATURE.md) donne les libellés français et anglais, les sources et les limites de chaque décision. [REVUE_MONDE.tsv](REVUE_MONDE.tsv) couvre les 677 régions peuplées. Les 106 régions maritimes sans POP figurent dans l’audit brut. Il permet de repérer les régions ayant des changements de POP, de religion d’État ou de patrie. La couverture de l’inventaire ne certifie pas chaque estimation historique.

## Affinités, scripts et contrôles

Les trois Églises partagent l’héritage chrétien et le groupe abrahamique existants. Les traditions aïnoues et edo ont chacune un héritage distinct dans le groupe naturaliste existant. Des encyclopédies et ouvrages historiques documentent les traditions ou institutions représentées. Les relations d’acceptation restent celles des lois du jeu appliquées aux traits, avec une distinction entre même religion, héritage commun et groupe commun.

Les filtres des illustrations et les tests du Tanzimat traitent désormais les trois Églises là où ils traitaient déjà les orthodoxes orientaux. Un filtre d’effet sur les POP est répliqué par confession, avec les mêmes valeurs. Le type de gouvernement patriarcal et le groupe des Dévots reconnaissent les trois entrées. Le même fichier des Dévots rattache Drukpa Kagyu et Nyingma aux branches vajrayāna prévues pour Gelugpa. Le fournisseur vanilla utilisé est identique octet par octet dans les installations 1.15.0 et Steam 1.15.2. Les deux conditions qui traitaient les pays animistes concernent également les traditions aïnoues et edo. Les icônes des nouvelles confessions restent provisoires.

| Contrôle | Phase 5 | Phase 6 |
| --- | ---: | ---: |
| Cultures définies | 327 | 336 |
| Religions définies | 35 | 40 |
| Régions peuplées dans les scripts | 677 | 677 |
| Instructions de POP | 6 795 | 6 795 |
| Population nominale | 837 290 986 | 837 290 986 |
| Population Animisme | 50 722 494 | 50 233 161 |
| Patries | 1 356 | 1 360 |

Les 80 blocs révisés représentent **3 413 196** habitants nominaux dans **43** régions. Les tailles, métiers, conditions et propriétaires concordent pour les 6 795 blocs. Les lois sont identiques et les modifications du fichier d’États se limitent aux patries. L’audit des scripts de Steam 1.15.2 concorde avec la référence locale pour ce périmètre. Les contrôles ont porté sur 48 fichiers de jeu et 120 clés de localisation dans chaque langue.

L’initialisation du moteur, le rendu et les effets de jeu restent à vérifier dans la session joueur finale. Le protocole regroupe les contrôles en pause, simulation et sauvegarde/rechargement sur le même scénario. [Protocole unique](PROTOCOLE_VALIDATION_JOUEUR.md) · [Résultat statique](VALIDATION_STATIQUE.json)

## Fichiers et reproduction

- [ATLAS.html](ATLAS.html) compare huit scénarios dont les phases 4, 5 et 6. Les filtres ont été vérifiés dans Edge. Le filtre général isole 49 régions, dont 43 avec des POP révisés. Les six autres régions portent des changements de religion d’État, de culture principale ou de patrie.
- [CHANGEMENTS.tsv](CHANGEMENTS.tsv) donne les 80 blocs modifiés, leurs tailles et les lignes actuelles. [FICHIERS.tsv](FICHIERS.tsv) inventorie les fichiers de jeu et leurs empreintes avant et après.
- [CULTURES.tsv](CULTURES.tsv) · [RELIGIONS.tsv](RELIGIONS.tsv) · [AFFINITES.tsv](AFFINITES.tsv) · [PATRIES.tsv](PATRIES.tsv) · [IMPLANTATIONS.tsv](IMPLANTATIONS.tsv) · [ETATS_ET_RELIGIONS.tsv](ETATS_ET_RELIGIONS.tsv)
- [AUDIT.py](../AUDIT.py) produit les `mod.json` pour les arbres locaux des phases 5 et 6, avec la référence vanilla comme argument. [GENERER.py](GENERER.py) et [VALIDER.py](VALIDER.py) utilisent ces audits. Les entrées sont identifiées par leur SHA-256 dans le résultat statique. Le chemin d’audit de Steam 1.15.2 peut être fourni au validateur avec `--steam-audit`.
