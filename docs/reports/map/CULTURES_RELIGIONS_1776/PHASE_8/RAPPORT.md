# Cultures et religions de 1776 · Phase 8

Branche `integration/next-update`, à partir de `521ff93244a90677b72300f709130fb9aa4ac0bf`. Le mainteneur a confirmé les [17 contrôles manuels de la phase 7](../PHASE_7/VALIDATION_JOUEUR_RAPPORTEE.md). Les aires examinées, les attributions et les incertitudes de phase 8 sont documentées dans les dossiers régionaux.

| Mesure | Phase 7 vérifiée | Phase 8 |
| --- | ---: | ---: |
| Cultures définies | 336 | 340 |
| Religions définies | 53 | 60 |
| Religions représentées par des POP | 51 | 59 |
| Régions d’État peuplées | 677 | 677 |
| Instructions de création de POP | 6 797 | 6 797 |
| Population nominale | 837 295 986 | 837 295 986 |
| Animiste générique | 49 706 636 | 49 732 002 |
| Instructions sans fragment actif | 13 | 13 |
| Population nominale de ces instructions | 78 642 | 78 642 |

**26 blocs, 886 860 habitants nominaux**, changent de culture, de religion ou des deux. Les identifiants de territoire et de propriétaire, tailles, professions, conditions et nombres d’instructions sont conservés. Une instruction scriptée peut être agrégée par le moteur avec d’autres instructions. Les 25 366 habitants nets ajoutés à Animiste combinent notamment des corrections de blocs protestants de Mosquitia, des blocs auparavant attribués à la religion cherokee et le remplacement d’Animiste par des traditions spécifiques. [Changements](CHANGEMENTS.tsv) · [Inventaire mondial](IMPLANTATIONS.tsv)

## Attributions

- **Amérique du Nord.** Les distributions dans sept blocs cherokee, pour un total de 48 280 habitants, sont corrigées chez les Caddos, les Comanches, les Wichitas, les Osages et les Quapaws. Les cultures Wichita, Osage et Quapaw sont créées avec des langues propres. La religion Caddo couvre 4 498 habitants dans ses fragments attestés. Les autres cohortes occidentales héritées de 1836 restent en enquête lorsque la géographie de 1776 est incertaine. [Dossier nord-américain](RECONSTRUCTION_CULTURELLE_AMERIQUE_NORD.md)
- **Amériques centrale et du Sud.** Nouvelles religions Guna, Garifuna, Wayuu et Mapuche. La religion mapuche s’appuie aussi sur une nouvelle culture et sur Mapudungun. Deux blocs protestants hérités de Mosquitia deviennent Animistes. Les blocs catholiques des anciennes réductions guarani et des ensembles andins étudiés sont conservés. [Dossier des Amériques](RELIGIONS_AUTOCHTONES_AMERIQUE_CENTRALE_SUD.md)
- **Moyen-Orient.** Les deux blocs chiites d’Azal deviennent zaydites, soit 543 147 habitants. Ourmia reçoit un bloc de 35 753 adeptes de l’Église de l’Orient et préserve son bloc catholique. Les autres minorités restent tributaires de la ventilation des agrégats. [Dossier du Moyen-Orient](MINORITES_RELIGIEUSES_MOYEN_ORIENT.md)
- **Inde et Madagascar.** Les trois blocs de 178 502 Malayalam protestants au total du Travancore géographique sont rattachés aux Chrétiens de saint Thomas. Ce libellé confessionnel agrège des communautés de tradition syriaque orientale et occidentale, avec différentes obédiences, faute de ventilation. À Madagascar, quatre blocs explicitement Animistes de phase 7 totalisant 3 008 habitants rejoignent Merina ou Sakalava, sur les mêmes fragments que les attributions déjà établies. La présence catholique à Madagascar reste à relier aux communautés locales. À Ceylan, le témoin réformé côtier est plausible. Le bloc intérieur de Kandy reste ouvert. [Sources AS-TRA, AS-CEY, AF-MER et AF-SAK](SOURCES.md)
- **Asie du Sud-Est.** Le Parmalim institutionnel de 1890 et la classification moderne du Kaharingan ne conviennent pas aux agrégats Batak et Dayak de 1776. Les communautés de Java, de Sulawesi, des Moluques, du Timor et des Philippines demandent une attribution à l’échelle de la mission et de l’implantation. Les confessions des communautés insulaires documentées sont conservées. [Sources AS-SEA](SOURCES.md)

## Pays, patries et affinités

Cinq religions d’État évoluent chez `CAD`, `K81`, `C81`, `WYU` et `H91`. Le dirigeant historique de `C81` suit la religion garifuna. Les deux seuls changements du défaut d’une culture existante concernent Guna et Garifuna et touchent un bloc chacun. Cinq pays changent de cultures principales ou en reçoivent une supplémentaire. Le maintien de `patagonian` en tête chez `PAT` conserve le consommateur territorial brésilien et la confession de pays héritée. [Pays et religions](ETATS_ET_RELIGIONS.tsv)

Sept entrées de patrie sont ajoutées, pour Wichita et Comanche en Oklahoma, Wichita au Texas, Osage au Missouri, Quapaw en Arkansas et Mapuche en Araucanie et à Los Ríos. La patrie cherokee d’Oklahoma est retirée. Aucune géométrie ni possession ne change. [Patries](PATRIES.tsv)

Les nouvelles traditions autochtones reçoivent cinq héritages et cinq groupes distincts. Les deux nouvelles affiliations chrétiennes partagent l’héritage chrétien. Les lois existantes s’appliquent aux relations exactes de religion, d’héritage et de groupe, tandis que les langues des nouvelles cultures suivent leurs propres classifications. Cette évolution réduit localement le rapprochement mécanique artificiel du groupe naturaliste. Les règles plus larges des religions africaines, polynésiennes et bouddhistes et des communautés juives restent des dossiers indépendants. Les religions d’État autochtones développées conservent l’accès prévu par les conditions spécialisées du décret et de l’événement déjà adaptés en phase 7. Les dévots utilisent leurs règles générales pour ces attributions. Les branches qui nomment les Églises orthodoxes orientales et les institutions islamiques existantes restent attachées à leur périmètre. [Affinités](AFFINITES.tsv)

## Suivi des 952 blocs

| Décision | Blocs |
| --- | ---: |
| Examinés en phase 8 | 63 |
| Dont corrigés | 10 |
| Dont historiquement plausibles à l’échelle du fragment | 2 |
| Dont examinés, avec attribution à instruire | 51 |
| Reportés sans examen de bloc en phase 8 | 889 |
| **Restent à résoudre** | **940** |

Les priorités de recherche distinguent les blocs examinés avec un dossier, les gros agrégats des catégories confessionnelles principales et les autres cas reportés. Un même statut de plausibilité autorise le maintien de la confession sans valider la taille nominale. L’Algérie conserve 13 instructions françaises orphelines. Les 78 642 habitants nominaux comprennent 1 130 Français à Alger, 31 480 habitants à Constantine et 46 032 à Oran. Les trois juridictions et les résidents étrangers demandent une enquête par fragment. La présence espagnole à Oran et la chronologie de la conquête française invalident un transfert de masse vers un seul propriétaire. [File de suivi](SUIVI_BLOCS_SIGNALES.tsv) · [Issue #69](https://github.com/Malzars-sys/1776-Age-of-Revolutions/issues/69)

## Reproduction et validation

L’[atlas interactif](ATLAS.html) conserve les dix scénarios précédents, ajoute la phase 8 et propose treize filtres de comparaison. Le [relevé statique](VALIDATION_STATIQUE.json) donne les résultats par version installée et les empreintes des fichiers. Le [protocole joueur](PROTOCOLE_VALIDATION_JOUEUR.md) couvre les nouveaux éléments en partie neuve. La réussite en jeu de la phase 8 reste à établir par le mainteneur.

Depuis la racine, exécuter avec Python 3 et Node.js. Le fichier `REFERENCE_PHASE_7.json.gz` contient l’audit de référence, et `APPLIQUER_PHASE_8.py` peut rejouer les modifications sur une copie de travail de cette référence avec l’option `--apply`. Pour reproduire la vérification croisée, fournir les deux audits d’avant passe issus de la phase 7 dans les installations locales correspondantes. Les deux audits d’après passe sont générés en lecture seule sur le jeu.

```powershell
$base = 'docs/reports/map/CULTURES_RELIGIONS_1776'
$phase = "$base/PHASE_8"
python -B "$base/AUDIT.py" . 'C:/Games/Victoria 3/game' "$env:TEMP/aor-phase8-canon"
python -B "$base/AUDIT.py" . 'C:/Program Files (x86)/Steam/steamapps/common/Victoria 3/game' "$env:TEMP/aor-phase8-steam"
python -B "$phase/GENERER.py" "$phase/REFERENCE_PHASE_7.json.gz" "$env:TEMP/aor-phase8-canon/mod.json"
python -B "$phase/VALIDER.py" "$phase/REFERENCE_PHASE_7.json.gz" "$env:TEMP/aor-phase8-canon/mod.json" "$phase/REFERENCE_PHASE_7_STEAM.json.gz" "$env:TEMP/aor-phase8-steam/mod.json"
git diff --check
```
