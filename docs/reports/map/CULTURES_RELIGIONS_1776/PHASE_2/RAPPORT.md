# Cultures et religions de 1776 — phase 2

Le lot révise sept blocs de population à Aotearoa, à Tahiti et au Dahomey. Il crée deux religions et affine les liens entre langues et traditions polynésiennes. Le scénario conserve **837 291 287 personnes scriptées** réparties dans **6 796 instructions de création de POP**. L’inventaire couvre les 677 États peuplés du scénario. Les effectifs ci-dessous décrivent le modèle du jeu.

[Atlas à quatre scénarios](ATLAS.html) · [Cultures](CULTURES.tsv) · [Religions](RELIGIONS.tsv) · [Affinités et groupes](AFFINITES.tsv) · [Implantations phase 1 et phase 2](IMPLANTATIONS.tsv) · [Religions d’État scriptées ou déduites](ETATS_ET_RELIGIONS.tsv) · [Classification et hypothèses](CLASSIFICATION.md)

## Ce qui a été intégré

| Périmètre | Phase 1 | Phase 2 | Confiance historique et choix de modèle |
| --- | --- | --- | --- |
| Aotearoa, groupe māori | 133 000 `animist` sur deux îles. Le bloc de 30 000 personnes chez UNT était protestant. | Les cinq blocs māoris totalisant 163 000 personnes utilisent `aor1776_maori_religion`. UNT et TTI reçoivent cette religion d’État. NTU la prend de la culture par défaut. | Élevée pour l’attribution préchrétienne et la communauté linguistique. Les populations des iwi restent représentées à la résolution existante du scénario. |
| Tahiti, fragment PLY | 126 751 Polynésiens `animist` et 121 protestants. Foi d’État protestante. | Les 121 rejoignent l’attribution traditionnelle générique du modèle. PLY prend cette même religion d’État. | Élevée pour l’anachronisme. Le lot prévoit encore un examen du découpage insulaire et de l’origine des 301 Français catholiques. |
| Dahomey, fragment DAH | Foi d’État `animist` héritée de la culture fon. Le bloc fon de 270 706 avait la même attribution. | `aor1776_dahomean_vodun` devient la religion d’État et l’attribution du bloc fon de DAH. | Élevée pour la place politique et rituelle du vodun. Moyenne pour l’attribution au bloc de jeu. Les effectifs sont ceux du bloc existant, et l’étude des minorités d’Abomey reste ouverte. |
| Langues polynésiennes | Māori et Polynésien partageaient un trait. L’hawaïen avait un trait distinct dans le groupe austronésien. | Māori, Hawaïen et Polynésien ont trois traits dans le même groupe polynésien. | Élevée pour la parenté. Le groupe représente une branche de l’austronésien à la seule profondeur disponible dans le moteur. |
| Affinités religieuses du Pacifique | Hawaï partageait le groupe naturaliste avec `animist`. | Religions hawaïenne et māorie ont chacune un héritage dans un groupe polynésien commun. Le vodun dispose d’un héritage dans un groupe gbe distinct. | Élevée pour les liens polynésiens attestés. Le classement gbe donne un cadre à une tradition attestée du Dahomey. Toute extension demande une nouvelle preuve. |
| Caucase et Sibérie | Six modificateurs statiques manquaient par culture agrégée. | Ajout des douze modificateurs et des six types nécessaires. | Les identifiants et signatures suivent le vanilla et les erreurs enregistrées en 1.15.2. Le chantier de reconstruction démographique dispose de son propre dossier. |

La première mission chrétienne permanente en Nouvelle-Zélande a commencé en 1814. Le modèle māori s’appuie sur le rôle des atua et les pratiques de karakia, ainsi que sur la documentation des parentés de traditions entre Aotearoa et Hawaiʻi. L’ASJP classe le māori et l’hawaïen dans les langues polynésiennes orientales avec des branches distinctes. Le mod utilise le même niveau de groupe pour le polynésien générique. Cette granularité convient à l’affinité du jeu et elle laisse apparaître les traits individuels. [Te Ara, religion māorie](https://teara.govt.nz/en/traditional-maori-religion-nga-karakia-a-te-maori/print) · [Te Ara, premières missions](https://teara.govt.nz/en/missions-and-missionaries) · [Te Ara, liens polynésiens](https://teara.govt.nz/en/whakapapa-genealogy/page-3) · [ASJP, Māori](https://asjp.clld.org/languages/MAORI) · [ASJP, Hawaiian](https://asjp.clld.org/languages/HAWAIIAN)

Le bloc māori protestant se trouve en entier dans l’île du Nord, chez UNT. Le passage de la religion culturelle par défaut affecte 133 000 personnes en quatre blocs dans les fragments UNT, NTU et TTI. Le retrait de la surcharge protestante réattribue le cinquième bloc. À Tahiti, l’archive de la London Missionary Society situe son arrivée en mars 1797. Le jeu conserve les deux blocs polynésiens et leurs effectifs. [SOAS, catalogue des archives de la London Missionary Society, section South Seas/Pacific](https://digital.soas.ac.uk/content/AA/00/00/08/85/00001/LMS.pdf) · [Royal Museums Greenwich, débarquement à Matavai](https://www.rmg.co.uk/collections/objects/rmgc-object-578752)

Au Dahomey, les réformes de Tegbesu et Hwanjile ont organisé des cultes dynastiques et locaux avant le règne de Kpengla, qui commence en 1774. Les sources documentent aussi des pratiques de sujets de la cour et des minorités chrétiennes et musulmanes à Abomey sous Kpengla. Le jeu représente le bloc fon hérité du fragment dahoméen par le vodun, avec ses effectifs antérieurs. Les 146 645 Fon des autres fragments gardent leur attribution. Les groupes yorùbá, akan et peuls de DAH sont explicitement hors de ce choix local. [Cambridge, *Rituals, Runaways, and the Haitian Revolution*, sections sur le Dahomey](https://www.cambridge.org/core/books/rituals-runaways-and-the-haitian-revolution/homelands-diaspora-and-slave-society/0EFBA3D2C01A5C42F2727A83CC86F1F8) · [Arthur Vido, *Biographie du roi Kpengla du Danhomè*](https://bec.uac.bj/uploads/publication/dc984f28f4bedc9767044cbc0b19f748.pdf)

Les religions nouvelles ont des héritages, groupes, couleurs, localisations française et anglaise, types de modificateurs et modificateurs statiques. Elles utilisent l’icône générique du jeu de base. Le changement de religion du Dahomey surcharge uniquement la définition de DAH. L’événement de loi agraire `land_ownership_law_events.11` traite les deux nouvelles religions comme il traitait ces pays lorsqu’ils relevaient d’`animist`. Les scripts de population et de pays explicitent où s’appliquent les attributions. Le moteur attribue chaque trait de langue à un seul groupe. Retenir le groupe polynésien réduit donc certaines affinités auparavant modélisées à l’échelle austronésienne. [Contrat des données surchargeables](https://github.com/Victoria-3-Modding-Co-op/Modding-Digests/blob/main/1.12.0/inject_types.md)

## Lecture mondiale d’animist

Le groupe générique passe de **54 795 916** à **54 392 331 personnes** et de **297 à 295 États**. Cela correspond à **403 585 réattributions nettes**. Le groupe culturel africain en représente encore **36 824 051**. Les catégories de la colonne de gauche sont des groupes culturels du moteur. Le fichier par État permet de retrouver les nombres locaux à partir des scripts de départ.

| Groupe culturel du moteur | POP `animist`, phase 2 |
| --- | ---: |
| Africain | 36 824 051 |
| Asie du Sud-Est | 5 001 731 |
| Asie orientale | 4 231 194 |
| Autochtone des Amériques | 4 179 547 |
| Asie du Sud | 2 000 798 |
| Autochtone d’Océanie | 1 767 235 |
| Asie septentrionale | 287 538 |
| Asie centrale | 76 603 |
| Moyen-Orient | 16 039 |
| Européen | 7 595 |

[Détail avant/après des États](ANIMISTE_PAR_ETAT.tsv) · [Relevé de référence de la phase 1](../RAPPORT.md)

## Décisions et dossiers régionaux

| Région | Observation pour 1776 et décision | Confiance actuelle |
| --- | --- | --- |
| Hawaiʻi, Tonga, Tahiti, Micronésie et Mélanésie | Les deux traditions polynésiennes intégrées permettent de distinguer un trait et une famille. La catégorie polynésienne générique mélange des lieux que l’atlas aide à isoler, dont deux fragments micronésiens. L’étude suivante doit distinguer langues, migrations et rites insulaires. Les listes hawaïennes incorporent des prénoms chrétiens venus après la période et demandent un examen nominatif. [Te Ara, généalogies polynésiennes](https://teara.govt.nz/en/whakapapa-genealogy/page-3) | Élevée pour la chronologie missionnaire hawaïenne et les relations citées. Faible pour l’affectation des groupes plus éloignés. |
| Australie et Nouvelle-Zélande | Les neuf patries australiennes déjà positionnées sont des données héritées de 1836. L’arrivée de la First Fleet en 1788 donne un repère pour l’évolution coloniale. Le remplacement par des patries dynamiques doit être testé via les règles de constitution de pays, les migrations et les lois d’acceptation. La documentation de traditions autochtones cherche des aires historiques adaptées à la carte. [Cambridge, premiers établissements coloniaux](https://www.cambridge.org/core/books/abs/cambridge-history-of-australia/early-colonial-presence-17881822/164E0BA456E45C53695836BC2821BCC9) | Élevée pour le repère de 1788. Faible pour le mécanisme dynamique. |
| Chine des Qing | Les inventaires affichent ensemble plus de 191 millions de POP confucéens et 108 millions mahāyāna à l’échelle mondiale, avec de grands regroupements en Chine. Les institutions, les trois enseignements, les cultes des ancêtres et les pratiques populaires s’y recoupent. Trois options sont à examiner. Une religion d’État confucéenne et les valeurs héritées réduisent le coût de transition. Une catégorie chinoise traditionnelle pourrait représenter les pratiques populaires par région. Une nouvelle confession réservée à des communautés documentées limite les changements d’acceptation. Toutes demandent une méthode de ventilation qui respecte une seule religion par POP. Les minorités musulmanes et tibétaines ont leurs propres traditions. [Columbia University, *Living in the Chinese Cosmos*](https://afe.easia.columbia.edu/cosmos/bgov/religion.htm) | Élevée pour la coexistence institutionnelle. Faible pour les proportions. |
| Ryūkyū | Les utaki et le rôle des prêtresses royales justifient l’étude d’une tradition propre. Le scénario utilise une cour confucéenne et le mahāyāna pour une partie de la population. Identifier localement la cour, les sanctuaires, les cultes ancestraux et les fragments de Satsuma avant de donner une attribution aux POP. [UNESCO, dossier Gusuku et propriétés associées, sections sur les sanctuaires](https://whc.unesco.org/uploads/nominations/972.pdf) | Élevée pour les institutions. Faible pour les effectifs par fragment. |
| Japon et Corée | Au Japon, l’enregistrement auprès des temples du bakufu et les cultes des sanctuaires s’exercent dans une même société. Le shintō du jeu est une simplification à préciser. Le néoconfucianisme de cour du Joseon coexiste avec des monastères bouddhistes. Suivre séparément religion d’État, institutions et populations. [Tamamuro, gouvernement Tokugawa et temples](https://www.jstor.org/stable/30234468) · [UNESCO, monastères et cour du Joseon](https://whc.unesco.org/document/168725) | Élevée pour les cadres institutionnels. Faible pour une reventilation à l’échelle du jeu. |
| Tibet et Bhoutan | Le script bhoutanais attribue 112 316 Tibétains au gelugpa par défaut. Drukpa Kagyü, Nyingma, autres écoles Kagyu, Sakya et Bon demandent une distinction régionale. Vérifier la place du Drukpa dans le système du Zhabdrung et du Je Khenpo et les implantations avant de dédoubler la religion. Une nouvelle foi d’État isolée aurait un effet sous Religion d’État sur le bloc qui reste gelugpa. [Cambridge, *Himalayan Asia*](https://www.cambridge.org/core/books/buddhism-and-comparative-constitutional-law/himalayan-asia/10146D1BD089C99893970DAAB4EDD31A) · [*Population and Governance in mid-18th Century Bhutan*](https://himalaya.socanth.cam.ac.uk/collections/journals/jbs/pdf/JBS_02_02_02.pdf) | Élevée pour le rôle du Drukpa. Faible pour la répartition confessionnelle des POP. |
| Inde | Hindous, sikhs, musulmans et bouddhistes sont représentés. Surat et le Gujarat fournissent des pistes pour les réseaux marchands jaïns et parsis. Les sources de présence ne donnent pas la taille d’un bloc compatible avec les groupes existants. Les communautés chrétiennes et les religions régionales demandent la même vérification locale. Regrouper les affinités dharmiques par tradition avant de décider d’une nouvelle entrée. [IGNCA, *Surat in the Seventeenth Century*](https://ignca.gov.in/Asi_data/66267.pdf) · [Encyclopaedia Iranica, histoire des communautés parsies](https://www.iranicaonline.org/articles/parsi-communities-i-early-history/) | Élevée pour l’existence des communautés. Faible pour les proportions de 1776. |
| Afrique de l’Ouest, Sahel et golfe de Guinée | Le vodun est installé dans son premier périmètre. Il reste à distinguer les circulations gbe, les cultes yorùbá des Òrìṣà, les pratiques akan, et les communautés du Sahel où institutions musulmanes et religions locales coexistent. Le classement du vodun ne préattribue aucune parenté aux autres religions traditionnelles. [Cambridge, chapitres sur Dahomey et Oyo](https://www.cambridge.org/core/books/rituals-runaways-and-the-haitian-revolution/homelands-diaspora-and-slave-society/0EFBA3D2C01A5C42F2727A83CC86F1F8) | Élevée pour les distinctions majeures. Moyenne ou faible pour la portée de chaque tradition et l’estimation des groupes. |
| Kongo et bassin central | KON a déjà le catholicisme comme religion d’État, avec des POP bakongo catholiques et `animist`. La documentation décrit une Église congolaise et des formes de pratique qui combinent le christianisme et des traditions locales. La distribution de 1776 demande des sources distinctes sur la cour, les différentes provinces et leurs communautés. La population catholique existante fournit un témoin de comparaison pour ce dossier. [John Thornton, Église catholique du Kongo de 1491 à 1750](https://www.cambridge.org/core/journals/journal-of-african-history/article/abs/the-development-of-an-african-catholic-church-in-the-kingdom-of-kongo-149117501/2FB5AD22282AF36704DE49E593623693) · [John Thornton, syncrétisme afro-chrétien](https://www.cambridge.org/core/journals/journal-of-african-history/article/abs/afrochristian-syncretism-in-the-kingdom-of-kongo/69EF57CF54E05F1654CE75C7F07FDB99) | Élevée pour le rôle du catholicisme. Faible pour la part de chaque pratique. |
| Corne, Afrique orientale, Afrique australe et Madagascar | L’orthodoxie orientale est déjà distinguée pour l’Éthiopie. Les communautés islamiques de la côte et leurs relations à l’intérieur, ainsi que les pratiques courtisanes et ancestrales malgaches, demandent des périmètres précis. L’inventaire permet de localiser les usages génériques de `animist` et d’éviter une catégorie pan-africaine. [Oxford, *Ethiopia 1500–1800*](https://academic.oup.com/book/37224/chapter-abstract/328807676) · [Metropolitan Museum, Afrique orientale 1600–1800](https://www.metmuseum.org/ja/toah/ht/09/afa.html) · [*Cambridge History of Africa*, chapitre Madagascar](https://sahistory.org.za/sites/default/files/archive-files3/john_e._flint_the_cambridge_history_of_africa_vbook4you.pdf) | Moyenne pour les pistes institutionnelles. Faible pour les distributions. |
| Terre-Neuve, Labrador et Amériques | L’aire béothuke s’apprécie à l’échelle de l’île et de ses bassins d’usage. Les sources de pêche française décrivent des passages saisonniers et une autre chronologie de peuplement. Distinguer zones inuit et mi’kmaq. Dans les Amériques, les familles de langue et la christianisation documentée de certaines communautés nahuas justifient des enquêtes locales. [Heritage Newfoundland and Labrador, Mi’kmaq](https://www.heritage.nf.ca/articles/indigenous/mikmaq-history.php) · [Labrador Inuit](https://www.heritage.nf.ca/articles/indigenous/inuit-history.php) · [Pêche et migration françaises](https://www.heritage.nf.ca/articles/society/french-migration.php) · [Newberry, christianisation des Nahuas](https://publications.newberry.org/aztecs/section_3_home.html) | Élevée pour la présence des peuples. Faible à moyenne pour les volumes et localisations fines. |
| Caucase, Asie centrale et Sibérie | Les agrégats de compatibilité représentent 591 979 personnes pour `north_caucasian` et 150 297 pour `siberian`. Ils associent des fragments et des confessions différents. Reconstituer les zones abkhaze, daghestanaise, ossète, tatare de Crimée, turcique caucasienne, tchouktche et evenke à partir de sources propres. Les identifiants vanilla de certaines cultures existent déjà. Les variations de population avec 1836 relèvent d’un mélange de reprises et de substitutions de compatibilité. [Audit de compatibilité #40](../../../compatibility/V1_15_ISSUE40_REMOVED_CULTURES_2026_11_09/REPORT.md) | Élevée pour le constat technique. Faible pour une redistribution universelle. |
| Europe, Ottomans et Russie | L’inventaire situe les confessions juives, orthodoxes, orthodoxes orientales et musulmanes dans les États, et distingue les formes de traitement par les lois. Le système ottoman des millets a une chronologie propre selon les groupes. L’édit russe de 1773 offre un repère pour le traitement du culte musulman. Les actes de tolérance et les pratiques locales s’examinent avec les lois de départ. [Cambridge, histoire du paradigme du millet](https://www.cambridge.org/core/journals/comparative-studies-in-society-and-history/article/millet-paradigm-on-difference-in-the-late-ottoman-empire/0FEB1DF386C3391C70C2B03C42AC24E0) · [Oxford, confessions de l’Empire russe](https://academic.oup.com/book/11102/chapter-abstract/159530834) | Élevée pour les cadres documentés. Faible pour la conclusion mondiale sur les minorités. |

### Fragments français en Algérie

Les 18 instructions totalisent **209 128 personnes nominales** dans les fragments FRA hérités de 1836. Il s’agit de 131 616 dans Alger, 46 032 dans Oran et 31 480 dans Constantine. Le journal de population les associe à FRA, alors que l’histoire des États et la sauvegarde du 1er février 1776 montrent les propriétaires suivants.

| État | Fragments de la campagne neuve | Blocs FRA orphelins |
| --- | --- | ---: |
| Alger | MAS | 6 |
| Oran | MAS, SPA | 6 |
| Constantine | CON, AIT | 6 |

Les blocs ne forment aucun État français dans la partie testée. Leur volume nominal ne sert de justification ni à une suppression démographique ni à un transfert intégral aux propriétaires actuels. Le dossier #69 suit le rapprochement avec les provinces, la juridiction espagnole d’Oran et les sources résidentes. [Étude des relations algéro-espagnoles et de la cession d’Oran](https://asjp.cerist.dz/en/downArticle/256/12/1/257261) · [Preuve native du 1er février](RUNTIME_PHASE_1.json)

## Affinités et lois d’acceptation

Une religion est distincte de son héritage, qui appartient à un groupe. Le jeu compare également les traits culturels et linguistiques exacts avec leurs groupes. La phase 2 conserve les lois. Les colonnes donnent les composantes lues dans les scripts. L’acceptation finale d’un POP dépend aussi de sa culture, du pays et des paramètres de calcul de la partie. [Matrice complète des lois de départ](../LOIS_ACCEPTATION.tsv)

| Loi | Religion d’État | Même héritage | Même groupe seulement | Aucun lien de groupe |
| --- | ---: | ---: | ---: | ---: |
| Religion d’État | +25 | 0 | −10 | −25 |
| Système des millets | +25 | +10 | +10 | −25 |
| Gens du Livre | +25 | +5 | +5 | −25 |
| Liberté de conscience | +20 | +15 | +5 | 0 |
| Séparation totale | +15 | +15 | +15 | +15 |
| Athéisme d’État | +15 | 0 | −5 | −10 |
| Césaropapisme | +25 | 0 | −10 | −25 |

| Loi de citoyenneté | Langue exacte | Groupe de langue | Langue non apparentée | Héritage exact | Groupe d’héritage | Héritage sans lien | Patrie |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Sujétion | +20 | +15 | 0 | +20 | +15 | 0 | +30 |
| Suprématie nationale | +30 | +15 | −5 | +40 | +20 | −10 | Valeur absente de cette loi |

- **Religion identique.** Un POP māori sous une religion d’État māorie utilise le champ correspondant. Sous Liberté de conscience, cette composante vaut +20. Le test inverse peut prendre une foi d’État sans lien.
- **Héritage et groupe distincts.** Catholique et protestant permettent de tester la colonne d’héritage commun. Hawaïen et māori utilisent la colonne du groupe polynésien sous Liberté de conscience. Hawaïen et `animist` générique passent de +5 en phase 1 à 0 en phase 2 pour cette composante.
- **Langue et patrie.** Deux cultures de trait exact utilisent les valeurs de langue exacte. Māori et Polynésien générique passent de +20 à +15 sous Sujétion. Hawaïen et Tagalog passent de +15 à 0. Un POP béothuk sur sa patrie de Terre-Neuve permet d’isoler le +30 de Sujétion en comparant le même groupe hors patrie.
- **Comparaison à lois égales.** Sous Séparation totale les quatre cases religieuses valent +15. Ce cas permet de contrôler que l’affichage s’écarte des différences de religion seulement quand les lois introduisent un écart dans ces champs. Dans l’essai joueur, relever le total et toutes les lignes de l’infobulle.

## Reproduction et suivi

La copie isolée est sur `cultures-religions/phase-2` au point de départ `601685b3`. Les rapports et fichiers de la phase 1 ont été recopiés d’après leurs empreintes. Le vanilla de référence est 1.15.0 sous `C:/Games/Victoria 3/game`. Les campagnes comparatives utilisent l’exécutable Steam 1.15.2, des profils distincts et la même méthode de lancement en observation. L’analyse des fichiers d’origine et des fichiers du jeu est en lecture seule. Le journal des contrôles distingue les structures scriptées des données que le moteur a sérialisées.

```powershell
python -B docs/reports/map/CULTURES_RELIGIONS_1776/AUDIT.py . "C:/Games/Victoria 3/game" "$env:TEMP/aor-p2-audit"
python -B docs/reports/map/CULTURES_RELIGIONS_1776/PHASE_2/GENERER.py "$env:TEMP/aor-p2-audit/mod.json" docs/reports/map/CULTURES_RELIGIONS_1776/PHASE_2
python -B docs/reports/map/CULTURES_RELIGIONS_1776/PHASE_2/LIRE_SAUVEGARDE.py "<profil isolé>" "<sortie JSON>"
```

Le générateur réutilise les trois instantanés et les deux fonds géographiques de la phase 1. Il régénère les données de la phase courante à partir des fichiers passés à l’audit. Une modification de la géométrie des États exige un nouveau fond. La couche de religion d’État représente les attributions actuelles pondérées par l’effectif de chaque fragment propriétaire. Les libellés d’affinité techniques restent consultables dans les fichiers tabulaires. Les chiffres bruts et les empreintes des 16 chemins de jeu sont consignés dans le reçu statique. [Validation statique et fichiers](VALIDATION_STATIQUE.json) · [Validation et performances](VALIDATION_EN_JEU.md) · [Procédure de mesure](mesures/README.md)

Les investigations régionales disposent de cinq tickets publics sous le projet de carte #18. [Afrique #65](https://github.com/Malzars-sys/1776-Age-of-Revolutions/issues/65) · [Asie #66](https://github.com/Malzars-sys/1776-Age-of-Revolutions/issues/66) · [Terre-Neuve et Océanie #67](https://github.com/Malzars-sys/1776-Age-of-Revolutions/issues/67) · [Caucase et Sibérie #68](https://github.com/Malzars-sys/1776-Age-of-Revolutions/issues/68) · [Algérie #69](https://github.com/Malzars-sys/1776-Age-of-Revolutions/issues/69)

### Fichiers de jeu de la phase 2

- Cultures et religions — `common/cultures/zz_1776_phase2_cultural_atlas.txt`, `common/religions/zz_1776_phase2_cultural_atlas.txt`.
- Pays — `common/country_definitions/01_pacific_and_australasia.txt`, `common/country_definitions/1776_map2h_countries.txt`, `common/country_definitions/zz_1776_phase2_cultural_atlas.txt`.
- Traits et groupes — `common/discrimination_traits/zz_1776_cultural_atlas.txt`, `common/discrimination_traits/zz_1776_phase2_cultural_atlas.txt`, `common/discrimination_trait_groups/zz_1776_phase2_cultural_atlas.txt`.
- POP — `common/history/pops/04_subsaharan_africa.txt`, `common/history/pops/12_indonesia.txt`, `common/history/pops/13_australasia.txt`.
- Événement — `events/agitators_events/land_ownership_law_events.txt`.
- Modificateurs — `common/modifier_type_definitions/zz_1776_phase2_cultural_atlas.txt`, `common/static_modifiers/zz_1776_phase2_cultural_atlas.txt`.
- Localisations — `localization/english/1776_phase2_cultural_atlas_l_english.yml`, `localization/french/1776_phase2_cultural_atlas_l_french.yml`.
