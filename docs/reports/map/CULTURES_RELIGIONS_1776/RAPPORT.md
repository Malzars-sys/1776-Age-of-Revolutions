# Cultures, religions et patries au 1er janvier 1776

L'atlas compare le scénario de 1776 avant et après la passe avec le scénario vanilla de 1836. Il donne les effectifs, les religions et les patries par État du jeu. Le panneau d'affinités liste les cultures ou religions apparentées dans les règles du scénario sélectionné. Les tableaux détaillent les groupes à l'intérieur de chaque État et conservent le pays auquel le script les rattache. Le rapport distingue les écarts historiques étudiés des écarts qui restent à expliquer.

[Ouvrir l’atlas interactif](ATLAS.html) · [Cultures et traits](CULTURES.tsv) · [Religions et héritages](RELIGIONS.tsv) · [Implantations et sources des groupes](IMPLANTATIONS.tsv) · [Patries](PATRIES.tsv) · [Modificateurs d’acceptation](LOIS_ACCEPTATION.tsv) · [Lois et religions initiales explicitement activées](RELIGIONS_ET_LOIS_INITIALES.tsv)

## Ce que le jeu compte

| Indicateur scripté | Vanilla 1836 | 1776 avant | 1776 après |
| --- | ---: | ---: | ---: |
| Cultures définies | 322 | 324 | 325 |
| Cultures représentées dans les groupes de départ | 309 | 304 | 304 |
| Religions définies | 17 | 17 | 18 |
| Religions représentées dans les groupes de départ | 15 | 16 | 17 |
| États avec des groupes de population | 676 | 677 | 677 |
| Instructions de création de groupes | 4 483 | 6 815 | 6 796 |
| Effectif nominal | 1 021 666 179 | 837 328 654 | 837 291 287 |
| Instructions d’ajout de patrie | 1 340 | 1 354 | 1 355 |

Au départ, 635 367 380 personnes, soit environ 76 % de l’effectif scripté de 1776, héritent de la religion par défaut de leur culture. Modifier une religion culturelle par défaut peut donc toucher les implantations d’une culture dans plusieurs États, même si aucun fichier de population ne change. Après la passe, le rapport de contrôle relève encore 18 blocs dont le couple État–TAG ne correspond pas à un `create_state` littéral. Le tableau les signale et les totaux les incluent. Les chiffres décrivent les scripts, avec leurs lacunes, et ne constituent ni un recensement historique ni un décompte observé après chargement.

Le vanilla représente déjà quatre confessions chrétiennes, trois branches de l’islam, le judaïsme, trois entrées bouddhiques distinctes, le confucianisme, l’hindouisme, le shintō, le sikhisme et l’athéisme. L’entrée `animist` regroupe à elle seule **54 795 616 personnes dans 297 États** et se retrouve dans dix groupes d’héritage culturel du moteur. Plus de 37 millions de ces personnes relèvent du groupe d’héritage culturel africain. Le relevé croise les POP avec `common/religions/religion.txt` et `common/discrimination_traits/03_religious_heritages.txt` de l’installation canonique.

## Corrections intégrées

| Périmètre | Avant | Après | Écart d’effectif |
| --- | --- | --- | ---: |
| Île d’Hawaï `HAW` | 49 271 Hawaïens chrétiens et 17 954 personnes dans les blocs de peuplement importés | 49 271 Hawaïens de religion traditionnelle hawaïenne | −17 954 |
| Chefferie de Maui `HMA` | 15 270 Hawaïens chrétiens et 5 563 personnes dans les blocs importés | 15 270 Hawaïens de religion traditionnelle hawaïenne | −5 563 |
| Chefferies des îles sous le vent `HWA` | 36 835 Hawaïens chrétiens et 13 422 personnes dans les blocs importés | 36 835 Hawaïens de religion traditionnelle hawaïenne | −13 422 |
| Terre-Neuve `GBR` | Culture béothuke absente | 300 Béothuks estimés et patrie béothuke dans `STATE_NEWFOUNDLAND` | +300 |
| Australie-Méridionale `KAU` | Groupe australien de 300, aux côtés de groupes autochtones | Groupes autochtones conservés | −300 |
| Île du Sud `TTI` | Groupe australien de 428 aux côtés des Māori | Groupe māori conservé | −428 |
| Total | 837 328 654 | 837 291 287 | −37 367 |

### Hawaï

Les scripts de 1776 avaient réparti le même ensemble de catégories que les données vanilla entre les trois pouvoirs locaux, dont des missionnaires, des capitalistes étrangers et de grands groupes han. Les premiers contacts non polynésiens documentés datent de 1778 et les missionnaires protestants débarquent en 1820. La société des chefferies était déjà structurée par des pratiques religieuses et le système du `kapu`. L’étude de Clarence E. Glick montre par ailleurs que l’immigration chinoise liée aux plantations s’est développée bien plus tard. [University of Hawaiʻi at Mānoa, guide des récits anciens](https://guides.library.manoa.hawaii.edu/hawaiiearlyaccounts) · [National Park Service, Puʻukoholā Heiau](https://www.nps.gov/puhe/learn/historyculture/index.htm) · [Clarence E. Glick, *Sojourners and Settlers*](https://scholarspace.manoa.hawaii.edu/server/api/core/bitstreams/018c2a81-94b2-4dec-9672-c336881bb350/content)

La correction garde **101 376 Hawaïens déjà inscrits**, avec leurs trois rattachements politiques. Cet effectif n’est pas une nouvelle estimation de la population précontact. Les 36 939 personnes des blocs importés sont retirées du scénario initial et ne sont pas réaffectées à un autre peuple. Les trois pays et la culture hawaïenne utilisent désormais la même religion traditionnelle hawaïenne. La patrie hawaïenne était déjà au bon endroit. Un déclencheur d’événement qui excluait les pays de religion `animist` conserve le même traitement pour les trois pays sous leur nouvelle religion. Le calendrier des institutions scolaires hawaïennes reste un dossier à part.

L'hawaïen devient un trait distinct dans le groupe linguistique austronésien. Il partage donc encore un groupe avec le trait vanilla employé par les Māori et les Polynésiens. L'héritage culturel polynésien et les graphismes hawaïens sont conservés. Les listes de noms vanilla contiennent encore des prénoms chrétiens pour les personnages générés et demandent un travail de datation séparé. La religion traditionnelle reçoit un héritage propre dans le groupe religieux naturaliste. Cette appartenance rend la proximité mécanique lisible sans attribuer à toutes les religions autochtones un même héritage précis. [Glottolog, hawaïen](https://glottolog.org/resource/languoid/id/hawa1245) · [ASJP, classement de la langue hawaïenne](https://asjp.clld.org/languages/HAWAIIAN)

### Béothuks et Terre-Neuve

Les Béothuks constituent le cas retenu d’une nation autochtone encore présente en 1776 et absente du répertoire de départ de 1836. Les travaux archéologiques et les récits citent différentes parties de l’île, notamment l’Exploits et l’intérieur. Les estimations donnent un ordre de grandeur d’environ 350 personnes vers 1768 et 72 en 1811. L’interpolation entre ces deux repères donne environ 298 en 1776, arrondis à **300 dans le modèle**. Cette interpolation sert à dimensionner le groupe. Elle ne représente ni une série de recensements ni un rythme de déclin constaté. Le décès de Shanawdithit en 1829 marque la fin de la présence béothuke insulaire connue dans ces sources. [Holly et al., *PLOS ONE*, 2019, section sur les Béothuks](https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0210187) · [Heritage Newfoundland and Labrador, répartition](https://www.heritage.nf.ca/articles/indigenous/beothuk-distribution.php) · [Heritage Newfoundland and Labrador, évolution des effectifs](https://www.heritage.nf.ca/articles/indigenous/beothuk-disappearance.php) · [Dictionnaire biographique du Canada, Shanawdithit](https://www.biographi.ca/en/bio.php?BioId=37250)

Le groupe rejoint la région d’État britannique existante et reçoit une patrie à l’échelle du `STATE_NEWFOUNDLAND` du jeu. Le marqueur de patrie a la résolution de cet État et ne trace ni aire d’occupation fine, ni revendication, ni souveraineté. Le groupe inuit, les groupes irlandais et anglo-canadiens et la patrie déjà déclarée sont conservés. Le total local de 200 300 et la présence inuit héritée demandent une enquête propre sur le périmètre île–Labrador.

L’héritage béothuk est distinct et relève du groupe large autochtone des Amériques. La langue reçoit un groupe dédié faute de parenté établie avec une langue définie dans le moteur. Certains auteurs ont proposé une association algonquienne, mais cette piste ne justifie pas un bonus de même langue ou de même famille. Les quelques noms de personnage documentés sont des variantes de transcription connues. Le graphisme autochtone nord-américain et la religion `animist` servent de références provisoires au moteur. [Glottolog, béothuk](https://glottolog.org/resource/languoid/id/beot1247) · [ASJP, références linguistiques](https://asjp.clld.org/languages/BEOTHUK) · [Dictionnaire biographique du Canada, noms et variantes](https://www.biographi.ca/bio.php?id=3128)

### Australasie

Les deux blocs `australian` dans des pouvoirs autochtones représentaient une population issue d’une colonisation ultérieure. La First Fleet atteint la Nouvelle-Galles du Sud en 1788. Te Ara situe les premières implantations européennes documentées en Nouvelle-Zélande au tournant du XIXᵉ siècle et la première mission en 1814. La culture australienne conserve sa définition pour les campagnes qui verront apparaître des sociétés coloniales. Les neuf patries australiennes héritées, dont deux en Nouvelle-Zélande, sont encore prépositionnées. Il faut examiner les conditions de formation coloniale, d’acceptation et de migration avant de les faire apparaître dynamiquement. [National Library of Australia, *The Colonies*](https://www.library.gov.au/learn/digital-classroom/australian-migration/colonies) · [Te Ara, premières implantations](https://teara.govt.nz/en/history-of-immigration/page-1)

## Affinités et acceptation

Une culture possède un héritage et une langue qui appartiennent chacun à un groupe. Des traditions partagées peuvent s’y ajouter. Une religion possède un héritage religieux rattaché à un groupe religieux, distinct des groupes culturels. Le pays, ses lois et la patrie déclarée de la culture déterminent quelles ressemblances ont un effet. Le moteur offre une proximité par trait ou groupe, sans arbre généalogique arbitrairement imbriqué. Le rapport traite ces valeurs comme des entrées de calcul. Le résultat pour un groupe précis dépend aussi de son État, de sa communauté et des autres règles actives. Sources techniques : contrats `common/discrimination_traits/*.md`, `common/discrimination_trait_groups/*.md` et règles effectives du mod recensées dans [LOIS_ACCEPTATION.tsv](LOIS_ACCEPTATION.tsv).

| Loi religieuse | Religion d’État | Même héritage religieux | Groupe religieux commun | Aucun héritage ni groupe en commun |
| --- | ---: | ---: | ---: | ---: |
| Religion d’État | +25 | 0 | −10 | −25 |
| Système des millets | +25 | +10 | +10 | −25 |
| Liberté de conscience | +20 | +15 | +5 | 0 |
| Séparation totale | +15 | +15 | +15 | +15 |
| Césaropapisme | +25 | 0 | −10 | −25 |

Exemples utiles pour vérifier en partie.

- Sous **Sujétion**, un trait linguistique partagé apporte +20 et un groupe linguistique commun apporte +15 dans les paramètres. Hawaïen et polynésien passent du premier cas au second. Leur héritage culturel polynésien reste partagé. La comparaison vaut aussi face au trait actuellement attribué à la culture māorie.
- Sous **Suprématie nationale**, les modificateurs culturels pour l’héritage partagé, le groupe commun et l’absence de lien sont respectivement +40, +20 et −10. Pour la langue, ils sont +30, +15 et −5. La langue béothuke n’obtient donc aucun bonus inventé de parenté. La patrie de Terre-Neuve peut avoir un effet différent sous une autre loi. Sous Sujétion, le paramètre lié à la patrie vaut +30.
- Sous **Liberté de conscience**, les POP hawaïens de la religion d’État relèvent désormais du champ +20. La religion générique `animist` garde un groupe religieux commun avec la religion hawaïenne, ce qui correspond au champ +5. Les deux religions ont des héritages distincts.
- Les différences entre sunnisme, chiisme et ibadisme mobilisent déjà l’héritage religieux islamique. Catholicisme et protestantisme partagent un héritage chrétien. Islam et christianisme partagent seulement le groupe abrahamique. Hindouisme, sikhisme et les entrées bouddhiques partagent l’héritage `heritage_dharmic` en jeu. Ce classement mécanique reste une représentation simplifiée des filiations historiques.

## Écarts à examiner dans les prochaines passes

La comparaison des cultures présentes donne deux cas de compatibilité propres au mod avant correction, `north_caucasian` et `siberian`. La passe ajoute `aor1776_beothuk`. Huit cultures peuplées en vanilla disparaissent de la population initiale de 1776 après correction : abkhaze, australienne, turque du Caucase, tchouktche, tatare de Crimée, daghestanaise, evenk et ossète. Cet écart reflète les scripts et leurs regroupements. Il ne date pas à lui seul l’apparition ou la disparition de ces peuples. Les cultures latino-américaines sans POP initial, comme `argentine` ou `bolivian`, restent disponibles pour les évolutions ultérieures. Les groupes présents de langue et d’héritage différents, comme les Corses, sont déjà distingués dans la nomenclature. Voir le relevé [CULTURES.tsv](CULTURES.tsv) et le dossier de compatibilité [des cultures restaurées en 1.15](../../compatibility/V1_15_ISSUE40_REMOVED_CULTURES_2026_11_09/REPORT.md).

| Dossier | Observation et travail requis |
| --- | --- |
| Aotearoa et Polynésie | Les pratiques māories antérieures aux missions méritent une entrée propre. Le travail doit distinguer les traditions des iwi, l’héritage polynésien partagé et les affinements à représenter en jeu. L’hawaïen, le māori et les autres langues polynésiennes peuvent partager une famille sans partager un trait de langue unique. |
| Caucase et Sibérie | Les deux catégories agrégées étaient une solution de compatibilité. Leur dissociation demande de retrouver les populations locales pour l’Abkhazie, le Daghestan, l’Ossétie, la Tchoukotka et les terres evenkes avant de diviser les blocs. Aucune assimilation globale vers une seule culture du Caucase ou de Sibérie. |
| Terre-Neuve et Labrador | Reprendre les populations résidentes, la pêche saisonnière et les peuplements inuit et mi’kmaq sur des périmètres de source compatibles. L’ajout béothuk traite une absence définie. Les autres chiffres restent à auditer. |
| Bhoutan | Le Drukpa Kagyü a une place d’État documentée dans le système du Zhabdrung et du Je Khenpo. Le pays a 112 316 POP tibétains de religion par défaut gelugpa dans son fragment. Une simple nouvelle religion d’État attribuerait au pays une confession sans POP pour la porter et modifierait leur acceptation. Une ventilation cohérente doit distinguer Drukpa Kagyü et Nyingma sans déduire leurs proportions d’une seule source institutionnelle. |
| Ryūkyū et Amami | Le royaume est configuré confucéen et sa population ryūkyū est surtout attribuée au mahāyāna par défaut. Les sanctuaires, le culte des ancêtres et les rites de la grande prêtresse justifient de modéliser la tradition ryūkyū. Le travail doit distinguer la cour, les pratiques locales, les traditions bouddhiques et confucéennes et les fragments contrôlés par Satsuma. |
| Chine des Qing | Les trois enseignements et les cultes populaires se superposent. Un bloc confucéen du jeu peut représenter une attribution par défaut. Une division entre confucianisme, daoïsme, bouddhismes et religions populaires doit s’appuyer sur des lieux, des institutions et des pratiques définies. Le moteur demande une religion par POP. |
| Afrique de l’Ouest et bassin du Congo | Les 37,1 millions d’habitants du groupe culturel africain codés `animist` justifient une étude par royaume et région, en distinguant par exemple traditions vodun et òrìṣà. Au Kongo, la christianisation monarchique documentée invite à examiner cour, christianismes locaux et pratiques rurales en 1776. La date de conversion royale ne quantifie pas la population du XVIIIᵉ siècle. |
| Sous-continent indien | Auditer séparément hindous, sikhs, musulmans et bouddhistes déjà représentés. Le jaïnisme mérite une entrée distincte et une recherche par centres marchands. Les enquêtes modernes ne donnent pas les effectifs de 1776. Les travaux sur le Gujarat médiéval donnent une piste géographique antérieure. |

Sources d’orientation pour ces dossiers. [Te Ara, histoire des origines māories](https://teara.govt.nz/en/ideas-about-maori-origins/page-1) · [Cambridge University Press, institutions religieuses du Bhoutan, section 12.3](https://www.cambridge.org/core/books/buddhism-and-comparative-constitutional-law/himalayan-asia/10146D1BD089C99893970DAAB4EDD31A) · [UNESCO, dossier Ryūkyū, section 2-G](https://whc.unesco.org/uploads/nominations/972.pdf) · [Columbia University, religions en Chine impériale tardive](https://afe.easia.columbia.edu/cosmos/index.htm) · [Metropolitan Museum of Art, crucifix du Kongo](https://www.metmuseum.org/art/collection/search/318320) · [Samira Sheikh, *State and Society in Gujarat*, chapitre sur les communautés marchandes](https://ora.ox.ac.uk/objects/uuid%3A9d9736d6-dc29-4911-833d-d30786199a3f/files/m01a00bc6b4b31a89e3b2a39943d9f719)

## Contrôles

L'audit a comparé les scripts effectifs et vérifié les fournisseurs des cultures, religions, traits et groupes. Il retrouve 6 796 blocs de création de POP après correction et zéro référence POP-culture ou POP-religion manquante. Les changements de populations sont circonscrits à quatre États et les changements nationaux à trois religions d'État. Le contrôle confronte les 14 fichiers de jeu à leurs empreintes. Les données de référence proviennent de Victoria 3 canonique 1.15.0 et du mod sur `601685b3`. La syntaxe `REPLACE:` surcharge le seul objet hawaïen. L'atlas a été vérifié dans Edge pour le changement de scénario, les couches, les affinités, la sélection sur la carte et l'accès à la patrie béothuke. [Documentation des types pris en charge par la surcharge](https://github.com/Victoria-3-Modding-Co-op/Modding-Digests/blob/main/1.12.0/inject_types.md)

Les nouvelles entrées reçoivent les huit modificateurs statiques attendus par le moteur et les quatre définitions de types qu'ils référencent. Les modèles sont ceux de l'hawaïen et d'`animist` dans le jeu de base. Les premiers chargements ont permis de repérer les deux séries de définitions attendues. [Référence technique des modificateurs culturels](https://github.com/Victoria-3-Modding-Co-op/Modding-Digests/blob/main/1.10.0/discord.md)

Le lancement isolé dans Victoria 3 Steam 1.15.2 a atteint la validation des événements. Le journal final ne signale aucune erreur liée aux nouveaux identifiants. Les avertissements de modificateurs concernant les agrégats préexistants du Caucase et de Sibérie restent visibles au chargement. Le moteur a enregistré le passage au menu principal. Le chargement d'une campagne neuve et les valeurs d'acceptation à l'écran restent à vérifier.

Pour rejouer l’inventaire depuis la racine du dépôt avec Python 3.11 ou ultérieur. Choisir un dossier de sortie de contrôle.

```powershell
python -B docs/reports/map/CULTURES_RELIGIONS_1776/AUDIT.py . "C:/Games/Victoria 3/game" "$env:TEMP/aor1776_audit_populations"
git diff --check
```

[Contrôles et empreintes](VALIDATION.json) · [Script d’inventaire](AUDIT.py)

Une validation de campagne neuve doit contrôler la carte des cultures, la religion d’État d’HAW, HMA et HWA, les POP et la patrie béothuks, ainsi que les effets de la Sujétion et de la Liberté de conscience sur les cas cités.
