# Cultures et religions de 1776 · Phase 7

Les données de départ révisées sont présentes sur `integration/next-update`. Les contrôles statiques passent sur le jeu canonique 1.15.0 et donnent les mêmes effectifs et résultats d'attribution avec les données Steam 1.15.2. Le mainteneur a confirmé la réussite des [17 contrôles manuels de la phase 7](VALIDATION_JOUEUR_RAPPORTEE.md). Le [protocole joueur](PROTOCOLE_VALIDATION_JOUEUR.md) décrit les vérifications en partie neuve.

## Bilan des effectifs

| Mesure | Phase 6 archivée | Base locale avant la phase 7 | Phase 7 |
| --- | ---: | ---: | ---: |
| Régions d'État peuplées | 677 | 677 | 677 |
| Blocs de population | 6 795 | 6 797 | 6 797 |
| Population nominale | 837 290 986 | 837 295 986 | 837 295 986 |
| Cultures définies | 336 | 336 | 336 |
| Religions définies | 40 | 40 | 53 |
| Population classée Animiste | 50 233 161 | 50 238 161 | 49 706 636 |

La base locale inclut deux blocs déjà présents avant cette phase, au Colorado (`S72`, 3 000) et chez les Seris (`S74`, 2 000). L'atlas conserve le scénario archivé et propose la base locale à effectif égal pour comparer les changements religieux. Pour chacun des 6 797 blocs, la phase 7 conserve l'effectif, la culture, la profession et le TAG de rattachement. L'audit de carte signale encore 13 blocs hérités, soit 78 642 habitants nominaux, dont la paire région d'État et TAG ne correspond pas aux fragments actifs. La [liste d'audit](AUDIT_RELIGIONS_MAJEURES.tsv) indique ces cas.

## Noms et religions au départ

- Le [point 1j](../../../../../AGENTS.md) et le [standard de nomenclature](../PHASE_4/STANDARD_NOMENCLATURE.md) donnent la priorité aux termes autochtones et aux noms dont l'usage est attesté. La [revue bilingue](NOMENCLATURE.md) examine 23 religions du mod et révise 11 libellés visibles ainsi que leurs libellés associés. Les nouveaux noms français sont Luba, Lunda, Merina, Sakalava, Māori, Aïnou, Edo, Tahitienne, Tongienne, Ryūkyūane et Formose autochtone. Les identifiants d'origine sont conservés. Le dernier nom agrège plusieurs populations du scénario et reste une convention géographique.
- Douze [traditions autochtones d'Amérique du Nord](RELIGIONS_AUTOCHTONES_AMERIQUE_NORD.md) couvrent 691 653 habitants. Chaque tradition a son propre héritage. Cinq traditions du Sud-Est partagent un groupe pour représenter leurs proximités régionales dans le calcul d'acceptation. Les sept autres ont des groupes distincts. Les noms courts sont des conventions de jeu dont le rapport précise le périmètre et les limites. Les réemplois graphiques provisoires sont recensés dans l'[inventaire des icônes](ICONES_PROVISOIRES.tsv).
- Le zaydisme est la religion d'État et du dirigeant d'Azal (`ZAI`). Il partage l'héritage islamique. Les 543 147 yéménites classés chiites dans les deux blocs d'Azal gardent cette catégorie, faute de ventilation locale étayée. Les ajustements ciblés couvrent aussi la génération du dirigeant, le groupe d'intérêt des dévots, le gouvernement et les scripts dont les conditions en dépendent.
- Parmi les 95 blocs réattribués, les défauts culturels touchent les 26 blocs cherokee (96 880 personnes) et les 9 blocs muskogean (25 373 personnes). Le premier hérite de Cherokee. Dans le second, cinq blocs dont la communauté est identifiable par le TAG reçoivent une affiliation explicite et quatre héritent d'Animiste. [Cultures et défauts](CULTURES.tsv) · [Changements par bloc](CHANGEMENTS.tsv)
- Les autres corrections, documentées dans les [dossiers historiques](SOURCES.md), concernent entre autres les attributions protestantes chez certains groupes en Inde, à Madagascar, en Afrique de l'Ouest et en Asie du Sud-Est, ainsi que les attributions orthodoxes visées en Alaska et à Sakhaline. La revue a examiné les cas catholiques, sunnites, chiites et ibadites. Elle conserve les attributions documentées et signale les cas à instruire où le bloc est trop agrégé pour chiffrer une autre répartition.

## Principales affiliations dans la population

| Religion | Base locale avant phase 7 | Phase 7 | Écart |
| --- | ---: | ---: | ---: |
| Confucéenne | 191 345 412 | 191 345 412 | 0 |
| Hindoue | 136 405 173 | 136 958 208 | +553 035 |
| Sunnite | 110 941 217 | 110 941 217 | 0 |
| Mahāyāna | 107 952 550 | 107 952 550 | 0 |
| Catholique | 106 314 163 | 106 314 163 | 0 |
| Animiste | 50 238 161 | 49 706 636 | −531 525 |
| Orthodoxe | 46 983 940 | 46 980 793 | −3 147 |
| Protestante | 38 149 621 | 37 439 605 | −710 016 |
| Theravāda | 9 842 791 | 9 842 791 | 0 |
| Chiite | 9 059 244 | 9 059 244 | 0 |
| Gelugpa | 8 342 572 | 8 342 572 | 0 |
| Shinto | 7 040 577 | 7 040 577 | 0 |
| Orthodoxe orientale | 2 838 031 | 2 838 031 | 0 |
| Juive | 2 659 138 | 2 659 138 | 0 |
| Sikh | 1 087 853 | 1 087 853 | 0 |
| Ibadite | 182 803 | 182 803 | 0 |
| Zaydite | 0 | 0 | 0 |

Le [tableau complet](RELIGIONS.tsv) inclut toutes les religions définies, les effectifs, les noms bilingues, les héritages et les icônes. Il compte 51 religions représentées par des POP en phase 7. La [revue mondiale](REVUE_MONDE.tsv) agrège les décisions par région d'État. L'[audit mondial](AUDIT_RELIGIONS_MAJEURES.tsv) expose les 6 797 lignes, leur source, leur mode d'attribution, leur rattachement, leur profession et leur motif. Il distingue 5 638 blocs inventoriés, 95 corrigés, 28 dont seul le libellé évolue, 84 conservés après examen et 952 signalés pour enquête. Les signaux indiquent un besoin de vérifier l'origine ou le périmètre d'un bloc. Pour les [POP autochtones des Amériques initialement chrétiennes](POP_CHRETIENS_AUTOCHTONES.tsv), le bilan est de 39 blocs corrigés, 47 conservés après examen et 17 à instruire.

## Atlas et contrôles

L'[atlas](ATLAS.html) permet de comparer dix scénarios et inclut les onze filtres de la phase 7. Chaque région sélectionnée donne accès aux religions, cultures, effectifs et TAG de rattachement disponibles. Le filtre catholique affiche zéro correction de POP. Le filtre sunnite et chiite montre Azal au titre du changement de religion d'État. Les [implantations](IMPLANTATIONS.tsv), [religions d'État](ETATS_ET_RELIGIONS.tsv) et [affinités](AFFINITES.tsv) sont aussi consultables en tableau.

Les contrôles couvrent les invariants des POP et de la carte, les références, la syntaxe et l'encodage des fichiers révisés, les clés de localisation des religions dans les deux langues, les icônes et 17 attributions de religion d'État. Le test JavaScript vérifie la présence des dix scénarios et l'application des onze filtres sur les données des 677 régions. `git diff --check` passe. [Résultats et empreintes](VALIDATION_STATIQUE.json) · [Fichiers](FICHIERS.tsv)

## Reproduire les tableaux et la validation

Depuis la racine du dépôt, utiliser Python 3 et Node.js. `REFERENCE_AVANT.json.gz` contient l'audit intégral de la base de travail, avec les deux blocs supplémentaires décrits plus haut. Le second audit vanilla peut être fourni au validateur avec `--steam`.

```powershell
$atlasRoot = 'docs/reports/map/CULTURES_RELIGIONS_1776'
$phase = "$atlasRoot/PHASE_7"
$audit = Join-Path $env:TEMP 'aor1776-phase-7-verification'
python -B "$atlasRoot/AUDIT.py" . 'C:/Games/Victoria 3/game' $audit
python -B "$phase/GENERER.py" "$phase/REFERENCE_AVANT.json.gz" "$audit/mod.json"
python -B "$phase/VALIDER.py" "$phase/REFERENCE_AVANT.json.gz" "$audit/mod.json"
git diff --check
```

Le [plan de correction](PLAN.json) et [son script d'application](APPLIQUER.py) documentent les règles de transformation et permettent de les rejouer sur une copie de la base d'avant phase.

Le suivi général reste ouvert dans [#18](https://github.com/Malzars-sys/1776-Age-of-Revolutions/issues/18). L'étude de Handsome Lake, de Tenskwatawa et des mouvements Ghost Dance est regroupée dans [#70](https://github.com/Malzars-sys/1776-Age-of-Revolutions/issues/70) pour une éventuelle représentation en cours de campagne.
