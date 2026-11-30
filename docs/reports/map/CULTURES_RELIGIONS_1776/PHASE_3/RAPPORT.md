# Cultures et religions de 1776 · phase 3

**Statut de la branche** — IMPLEMENTED_READY_FOR_RUNTIME_VALIDATION. Le relevé part du 1ᵉʳ janvier 1776. Les effectifs sont ceux des scripts du mod. Les sources historiques justifient l’attribution ou la présence d’une communauté. Elles établissent rarement l’effectif exact à cette date.

[Atlas interactif à cinq scénarios](ATLAS.html) · [Protocole de validation en jeu](PROTOCOLE_VALIDATION_JOUEUR.md) · [Reçu des contrôles statiques](VALIDATION_STATIQUE.json) · [Sources et points ouverts](SOURCES.md)

**Retour du 28 novembre 2026** — Le mainteneur rapporte que tous ses essais régionaux de phase 3 ont réussi et signale des libellés à revoir. [Périmètre et preuves du retour](VALIDATION_JOUEUR_RAPPORTÉE.md).

## Résultat

| Indicateur | Phase 2 | Phase 3 |
| --- | ---: | ---: |
| Définitions culturelles actives et disponibles | 325 | 326 |
| Définitions religieuses | 20 | 30 |
| Instructions de création de POP | 6 796 | 6 796 |
| Population scriptée nominale | 837 291 287 | 837 291 287 |
| États peuplés dans les scripts | 677 | 677 |
| Population scriptée sous la religion générique **Animisme** | 54 392 331 | 52 080 607 |
| États avec des POP animistes | 295 | 290 |
| Instructions orphelines d’un fragment propriétaire | 18 | 13 |
| Effectif nominal porté par ces instructions | 209 128 | 78 642 |
| Instructions d’ajout de patrie | 1 355 | 1 355 |

Dans les **18 États** dont les instructions de population changent, **35 blocs** changent d’identité culturelle ou religieuse et **5 blocs** retrouvent un fragment propriétaire existant. Dix pays changent de religion d’État. Le filtre signale aussi le Togo, où l’attribution des POP demeure identique et la foi d’État du fragment ASH change. Le nombre d’instructions et les tailles par État, type de POP et condition sont conservés. Les cinq blocs réattachés à Alger peuvent modifier la population effectivement chargée au démarrage. Le découpage des POP en jeu et le coût de simulation restent à mesurer par le joueur.

## Révisions en Afrique

| État et propriétaire | Décision du modèle | Confiance |
| --- | --- | --- |
| États yorùbá, Oyo `OYO` | Le bloc yorùbá de **1 455 127** personnes et la foi d’État passent aux traditions òrìṣà. Le bloc fon de **26 317** conserve son attribution. Le culte de Ṣàngó éclaire la fonction royale à Oyo. | Élevée pour le contexte royal. Moyenne pour l’échelle du bloc. |
| Côte-de-l’Or, Ashanti `ASH` | Le bloc akan du noyau de **410 127** personnes et la foi d’État passent à la religion akan. Les **421 118** Akan du fragment ASH de `STATE_TOGO` conservent l’attribution précédente. | Élevée pour le culte royal et le Tabouret d’or. Moyenne pour la généralisation locale. |
| Madagascar septentrional, Ambohidratrimo `AHI`, Ambohimanga `AVR`, Antananarivo `MAD` | Les deux blocs animistes de chaque fragment central portent les traditions de l’Imerina. Respectivement **29 150**, **29 150** et **29 149** personnes. Les trois cours reçoivent la même religion d’État. Les attributions minoritaires nécessitent des sources propres. | Élevée pour les pratiques ancestrales et le domaine de l’Imerina. Moyenne pour la représentation de chaque bloc en 1776. |

Le vodun de Dahomey garde son héritage gbe. Les traditions òrìṣà et akan reçoivent chacune un héritage et un groupe distincts. Les correspondances de pratiques, emprunts entre communautés et parentés linguistiques demandent des preuves distinctes. Sous Religion d’État, deux traditions locales issues de l’ancienne même catégorie peuvent désormais recevoir la composante « sans affinité ». Les blocs fon et ewe des autres propriétaires restent dans l’inventaire pour une étude locale. [Sources africaines et travaux à poursuivre](SOURCES.md#afrique)

## Révisions en Asie

| État et propriétaire | Décision du modèle | Confiance |
| --- | --- | --- |
| Himalaya oriental, Bhoutan `BHU` | **112 316** Tibétains passent de Gelugpa à Drukpa Kagyu. La tradition drukpa devient religion d’État. Les **12 804** Népalais hindous et le défaut gelugpa de la culture tibétaine sont conservés. | Élevée pour l’institution bhoutanaise. Moyenne pour l’attribution du bloc entier et la représentation des Nyingma. |
| Ryūkyū, royaume `RYU` | La religion traditionnelle modélise l’institution des prêtresses de la cour. Le bloc de **138 473** Ryūkyūans auparavant mahāyāna la reçoit. Le bloc confucéen de **25 671** et les blocs Han et japonais du royaume conservent leur attribution. Le bloc de Satsuma sous `JAP` est indépendant de cette correction. | Élevée pour la religion rituelle de la monarchie. Moyenne pour l’étiquette unique sur le bloc. |
| Formose, Qing `CHI` et peuples autochtones `FRS` | Les **55 833** et **130 277** autochtones des deux fragments reçoivent une catégorie régionale de traditions. `FRS` la reçoit comme foi d’État. Le confucianisme, le mahāyāna et la foi d’État des Qing gardent leurs attributions. | Élevée pour la pluralité de traditions. Moyenne pour leur regroupement dans une seule catégorie de jeu. |
| Sous-continent indien | **16 039** personnes dans quatre blocs commentés `# parsis` reçoivent le zoroastrisme. **59 585** personnes dans douze blocs `# jains` ou `# jainism` reçoivent le jaïnisme. Les cultures restent celles des scripts. | Élevée pour l’attribution des blocs identifiés. Variable pour les tailles et juridictions héritées de 1836. |

Le Drukpa Kagyu et le jaïnisme ont des héritages distincts. Le moteur les rattache au groupe oriental existant, également utilisé pour Gelugpa, le mahāyāna, l’hindouisme et d’autres religions. Ce niveau décrit une affinité du système de lois. Le chapitre des sources détaille la distinction entre les traditions et l’arbitrage qui reste à faire sur le groupe oriental. Le zoroastrisme reçoit un groupe iranien propre. Le jaïnisme reprend le tabou du bien `meat` de ses blocs issus de l’hindouisme. Avec un seul champ de religion par POP, le Qing et Ryūkyū requièrent une interprétation prudente des pratiques conjointes. [Sources et périmètres asiatiques](SOURCES.md#asie)

## Pacifique, Amériques, Caucase et Sibérie

| État et propriétaire | Décision du modèle | Confiance |
| --- | --- | --- |
| Tahiti `PLY` | La religion tahitienne remplace Animisme pour les deux blocs polynésiens (**126 872** personnes) et la foi d’État. Les **301** Français catholiques restent à dater. La culture générique et la patrie polynésienne de la région sont préservées en attendant d’isoler toutes les îles. | Élevée pour le contexte religieux. Moyenne à la résolution des îles réunies au démarrage. |
| Tonga `TNG` | **30 000** personnes passent à la culture tongienne et à la religion tongienne. Le pays, le personnage de départ et la patrie suivent la nouvelle attribution. Polynésie `PNS` inclut la culture tongienne dans sa liste. | Élevée pour l’implantation et la parenté linguistique. Moyenne pour la composition exacte du bloc. |
| Nauru `NRU` | Les **938** personnes, la culture principale et la patrie passent de mélanésien à micronésien. L’attribution religieuse reste générique. | Élevée pour le classement de la langue nauruane. Moyenne pour le choix de l’agrégat micronésien vanilla. |
| Tchoukotka `CKC` | **9 254** personnes de l’agrégat sibérien prennent la culture tchouktche existante. Elle remplace l’agrégat dans les cultures principales et les patries locales. Les **1 049** Inuit et leur rôle de culture principale et de patrie restent en place. | Élevée pour la présence régionale. Moyenne pour l’affectation du bloc. |
| Kouban et Caucase du Nord, Circassie `CIR` | **40 001** et **10 141** personnes rejoignent la culture circassienne existante. Les totaux circassiens de CIR atteignent **472 000** et **55 231**. Les blocs conservent le sunnisme et les patries existantes. | Élevée pour l’aire adyguéenne. Moyenne pour l’affectation du bloc entier. |

Le tongien a son propre trait linguistique dans le groupe polynésien déjà utilisé pour le polynésien générique, le maori et l’hawaïen. Le trait d’héritage culturel polynésien est partagé avec l’hawaïen et le polynésien générique. Du point de vue historique, le groupe est une branche de l’austronésien. Le moteur n’autorise qu’un groupe direct par trait. La parenté plus large ne procure donc pas de bonus distinct avec des cultures comme le tagalog. Tahiti et Tonga rejoignent le groupe **religieux** polynésien avec des héritages propres. Les langues adyguéenne et tchouktche reprennent les traits vanilla. Leurs héritages restent les mêmes que ceux des agrégats régionaux respectifs.

Terre-Neuve, le Labrador, les deux blocs polynésiens de Micronésie, les patries australiennes et les autres ensembles caucasiens et sibériens restent des dossiers ouverts. [Sources et résolutions à poursuivre](SOURCES.md#pacifique-et-amériques)

## Attribution des POP d’Alger

Le vanilla 1836 répartit ces catégories entre des fragments locaux et coloniaux. Le port et le reste de la région d’Alger relèvent de `MAS` dans les provinces du scénario 1776. La comparaison des scripts montre des ensembles séparés hérités de deux propriétaires de 1836, ramenés à l’échelle du scénario. Les nombres présentés ici restent une reconstruction du modèle. [Provenance et périmètre](SOURCES.md#algérie)

| Groupe raccordé à Alger `MAS` | Effectif passé de `FRA` à `MAS` |
| --- | ---: |
| Maghrébins sunnites | 79 636 |
| Berbères sunnites | 37 733 |
| Turcs sunnites | 2 540 |
| Séfarades juifs | 7 379 |
| Bambara animistes | 3 198 |
| **Total** | **130 486** |

Les **1 130** Français catholiques d’Alger restent en attente d’un examen de provenance. À Oran (**46 032**), la division entre la place espagnole et l’arrière-pays exige d’autres preuves. À Constantine (**31 480**), la concession de La Calle et les juridictions de `CON` et `AIT` rendent l’attribution plus délicate. Les treize entrées restantes sont listées par culture et religion. [Fragments orphelins](ANOMALIES_TERRITORIALES.tsv)

## Lois existantes et essais

| Loi | Religion identique | Même héritage | Même groupe seul | Aucun lien |
| --- | ---: | ---: | ---: | ---: |
| Religion d’État | +25 | 0 | −10 | −25 |
| Système des millets | +25 | +10 | +10 | −25 |
| Gens du Livre | +25 | +5 | +5 | −25 |
| Liberté de conscience | +20 | +15 | +5 | 0 |
| Séparation totale | +15 | +15 | +15 | +15 |
| Athéisme d’État | +15 | 0 | −5 | −10 |
| Césaropapisme | +25 | 0 | −10 | −25 |

| Loi | Langue exacte | Même groupe linguistique seul | Langue sans lien | Héritage exact | Même groupe d’héritage seul | Héritage sans lien | Patrie | Culture principale |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Sujétion | +20 | +15 | 0 | +20 | +15 | 0 | +30 | +100 |
| Suprématie nationale | +30 | +15 | −5 | +40 | +20 | −10 | Champ absent | +100 |

Les valeurs proviennent des définitions de lois et correspondent à des **composantes individuelles**. Le total, les contributions des traditions et l’affichage des infobulles sont à relever en jeu. Sous Liberté de conscience, Drukpa Kagyu face à Gelugpa relève du groupe (+5) et une religion tahitienne confrontée à la religion tongienne aussi (+5). Deux traditions òrìṣà et vodun relèvent de la catégorie sans lien (0). Sous Sujétion, le tongien face au polynésien générique passe de la catégorie de langue exacte (+20) à celle du groupe (+15). Le changement d’identité peut aussi faire intervenir les composantes de patrie et de culture principale.

## Contrôles et reproduction

Les scripts ont été analysés avec l’audit existant et un contrôle complémentaire. Les vérifications couvrent les identifiants, références, types et groupes, modificateurs, icônes, localisations bilingues et BOM, conservation des blocs, propriétaires des modifications, nouvelles religions d’État et lois. Les deux exclusions explicites qui couvraient déjà l’animisme continuent de s’appliquer aux six traditions dont la religion d’État en dérive. Les religions de Ryūkyū et du Bhoutan héritent des conditions antérieures de leurs pays. Le journal russe des expulsions circassiennes cible désormais davantage de POP par son identifiant existant.

Le relevé est effectué sur les fichiers vanilla locaux 1.15.0. La campagne manuelle de référence utilise l’exécutable Steam **1.15.2**. L’atlas a été ouvert et contrôlé dans Edge en local. Les cinq scénarios, les 19 États du filtre de changements, les 290 États du filtre Animisme, les anomalies, les réseaux d’affinités et l’affichage des propriétaires ont été exercés. Les phases 1 et 2 ont leurs propres preuves. La phase 3 attend les essais du joueur et aucun benchmark de cette phase n’a été lancé.

- [Culture et distribution](CULTURES.tsv) · [Religions et distribution](RELIGIONS.tsv) · [Traits et groupes](AFFINITES.tsv)
- [POP par état, propriétaire et ligne source](IMPLANTATIONS.tsv) · [Attributions modifiées](CHANGEMENTS.tsv)
- [Patries](PATRIES.tsv) · [Religions d’État](ETATS_ET_RELIGIONS.tsv) · [Animisme restant](ANIMISTE_PAR_ETAT.tsv)
- [Fichiers modifiés et empreintes SHA-256](VALIDATION_STATIQUE.json) · [Bilan phase 2](../PHASE_2/RAPPORT.md)

Depuis la branche phase 3, créer une seconde copie Git temporaire du commit phase 2 `3fca20c3` et lancer les commandes suivantes en remplaçant `<copie-phase-2>` par son chemin. La colonne de fournisseurs de l’audit est relative à chaque racine.

```powershell
$d = 'docs/reports/map/CULTURES_RELIGIONS_1776'
$v = 'C:/Games/Victoria 3/game'
python -B "$d/AUDIT.py" '<copie-phase-2>' $v "$env:TEMP/aor-p3-base"
python -B "$d/AUDIT.py" . $v "$env:TEMP/aor-p3-candidate"
python -B "$d/PHASE_3/GENERER.py" "$env:TEMP/aor-p3-base/mod.json" "$env:TEMP/aor-p3-candidate/mod.json"
python -B "$d/PHASE_3/VALIDER.py" "$env:TEMP/aor-p3-base/mod.json" "$env:TEMP/aor-p3-candidate/mod.json" $v --base 3fca20c3
git diff --check 3fca20c3 HEAD
```
