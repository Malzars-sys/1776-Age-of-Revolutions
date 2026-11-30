# Cultures et religions de 1776 · phase 4

[Atlas interactif](ATLAS.html) · [Nomenclature religieuse](NOMENCLATURE_RELIGIEUSE.md) · [Nomenclature culturelle](NOMENCLATURE_CULTURELLE.md) · [Protocole joueur](PROTOCOLE_VALIDATION_JOUEUR.md) · [Contrôles statiques](VALIDATION_STATIQUE.json)

La phase 4 applique le [point 1j du guide](../../../../../AGENTS.md#1j-nomenclature-culturelle-et-religieuse). Le lot de nomenclature a été établi avant les réattributions. [Standard permanent](STANDARD_NOMENCLATURE.md) Les treize religions antérieures ont été revues en français et en anglais. Quatre libellés changent et neuf sont conservés. Les identifiants restent les mêmes. Les agglomérations de traits, les professions des POP, les lois et la géométrie ont été préservées dans la passe de nomenclature.

| Phase 3 | Phase 4 | Décision |
| --- | --- | --- |
| Religion traditionnelle hawaïenne | Hoʻomana Kahiko | Expression hawaïenne documentée au XIXᵉ siècle pour les croyances plus anciennes, retenue comme libellé rétrospectif. |
| Vodun du Dahomey | Vodun | Forme courte. La révision de cette étiquette est indépendante de l’extension ultérieure au fragment Éwé. |
| Traditions òrìṣà | Ìṣẹ̀ṣe | Désignation yorùbá attestée aujourd’hui pour l’ensemble religieux. Le mot òrìṣà recouvre aussi les divinités. |
| Religion akan | Akan | Raccourci conventionnel et localisé. La documentation d’*akom* consultée porte sur la médiumnité et son clergé. |

Les descriptifs retenus pour les traditions māories, de Tahiti, de Tonga, de Ryūkyū, de l’Imerina et de Formose découlent du périmètre de leurs sources. [Justifications et icônes provisoires](NOMENCLATURE_RELIGIEUSE.md)

## Corrections historiques

| État et fragment | Départ phase 3 | Phase 4 | Justification et portée |
| --- | --- | --- | --- |
| Togo, Ashanti (`STATE_TOGO`, `ASH`) | **421 118** Akan, Animisme | **421 118** Akan, Akan | Même culture et même pouvoir de rattachement que le noyau ashanti d’Akan déjà modélisé. Le reclassement suit ce bloc existant. Les contrôles, alliances et suzerainetés à l’est de la Volta ont varié et la géométrie du mod simplifie ces relations. Aucune extrapolation aux Éwé, aux Fon ou aux Akan des établissements côtiers. Confiance moyenne pour l’extension au bloc. [Étude sur l’Asante](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/2E63632ACFBA70F02AA57B0AB757140D/S0002020600019338a.pdf/order_and_conflict_in_the_asante_empire_a_study_in_interest_group_relations.pdf) · [Akan States: Eighteenth Century](https://api.pageplace.de/preview/DT0400.9781135456702_A23803520/preview-9781135456702_A23803520.pdf) |
| Togo, Éwé (`STATE_TOGO`, `EWE`) | **360 956** Éwé, Animisme | **360 956** Éwé, Vodun, dont **26 321** dans le bloc scripté de type esclaves. Religion d’État Vodun. | Les traditions *Vodu/Tro* d’Adja-Tado fournissent une parenté historique entre communautés éwé et fon. Faute de granularité locale, deux blocs du même fragment sont rattachés à l’entrée de jeu déjà existante. Ce choix ne fusionne ni les peuples ni les panthéons régionaux. Confiance moyenne. [Encyclopedia of World Cultures, Ewe and Fon](https://www.encyclopedia.com/humanities/encyclopedias-almanacs-transcripts-and-maps/ewe-and-fon) |
| Kenya, Orma (`STATE_KENYA`, `ORM`) | **19 740** Oromo, Animisme | **19 740** Oromo, Waaqeffannaa. Religion d’État Waaqeffannaa. | La documentation distingue les pratiques oromo antérieures à l’adoption locale de l’islam. Les Orma de la Tana se rattachent aux mouvements méridionaux des Oromo. Le bloc déjà classé Animisme sert de périmètre. Confiance moyenne pour l’attribution, élevée pour le nom. [The Gadaa System, perspective historique sur les Booranaa](https://www.jstor.org/stable/28016378) · [Irungu, histoire des Orma](https://biometrics.ilri.org/Publication/Full%20Text/Irungu.pdf) |
| Madagascar septentrional, Boina (`STATE_NORTH_MADAGASCAR`, `BOI`) | **145 747** Malgaches, Animisme | **145 747** Malgaches, Traditions sakalava. Religion d’État et religion de la souveraine identiques. | Le système des ancêtres royaux, des reliques et de la médiumnité est attesté à Boina. Reconversion des deux blocs génériques au cœur du fragment. Les groupes sunnites et chrétiens conservent leurs entrées. Confiance élevée sur la cour, moyenne sur l’attribution de l’ensemble du bloc. [Met, Maroserana and Merina](https://www.metmuseum.org/it/essays/kingdoms-of-madagascar-maroserana-and-merina) |
| Madagascar méridional, Menabe (`STATE_SOUTH_MADAGASCAR`, `MEB`) | **124 352** Malgaches, Animisme | **124 352** Malgaches, Traditions sakalava. Religion d’État identique. | Même aire historique des dynasties maroserana et même convention limitée au noyau du fragment. Les petites implantations croisées de Boina et du Menabe dans les deux États gardent leur traitement antérieur. Confiance moyenne. [Met, Malagasy Funerary Arts](https://www.metmuseum.org/ja/essays/kingdoms-of-madagascar-malagasy-funerary-arts) |
| Grand Caucase, Abkhazie (`STATE_GREATER_CAUCASUS`, `ABK`) | **10 147** Nord-Caucasiens orthodoxes et **2 718** sunnites | **12 865** Abkhaziens, avec les mêmes confessions. Culture primaire abkhazienne, patrie ajoutée et langue abkhaze distincte de l’adyguéen. | Réemploi de la culture vanilla. Présence abkhazienne et diversité confessionnelle attestées, effectifs hérités d’une allocation du mod par surface. Le regroupement linguistique nord-ouest caucasien est conservé dans le groupe circassique du moteur. Confiance élevée pour langue et implantation, moyenne pour la portée des blocs. [Iranica, Language Contact](https://www.iranicaonline.org/articles/caucasus-ii/) · [NPLG, contexte politique et culturel](https://dspace.nplg.gov.ge/bitstream/1234/423531/1/On_National_Political_Ethnical_And_Cultural_Identity.pdf) |
| Tahiti (`STATE_TAHITI`, `PLY`) | **301** Français catholiques, plus **126 872** Polynésiens de religion tahitienne | **126 872** Polynésiens de religion tahitienne | La population française provient du bloc vanilla 1836 de **400** personnes, ramené à **301** dans le mod. Le passage français de 1768 est bref. La mission catholique temporaire documentée est espagnole. Aucun de ces épisodes ne justifie un bloc résident français catholique de cette taille au 1ᵉʳ janvier 1776. Retrait ciblé, sans transfert. Confiance élevée pour l’anachronisme du bloc français. [ANU Press, introduction, The Bounty from the Beach](https://press.anu.edu.au/downloads/press/n4467/pdf/book.pdf) · [Direction de la culture, chronologie de Taputapuātea](https://www.service-public.pf/dcp/wp-content/uploads/sites/25/2022/06/Taputapuatea-Cracovie.pdf) |

Le lot correspond à **huit instructions** religieuses réattribuées, **deux instructions** réattribuées culturellement et **une instruction** supprimée. Les chiffres sont des effectifs nominaux des fichiers et les choix portent sur des blocs de jeu existants. La réduction d’Animisme est de **1 071 913**. Le changement net mondial de **−301** s’explique par Tahiti.

## Affinités et conditions de jeu

Le Vodun des fragments DAH et EWE est le **même identifiant** et donc la même religion aux yeux du moteur. Les traditions akan et Ìṣẹ̀ṣe ont des héritages et des groupes distincts. Des échanges historiques et la circulation des cultes dans le golfe de Guinée ne suffisent pas à établir un groupe mécanique commun. L’extension éwé couvre la parenté gbe directement documentée. Les blocs fon du Togo à **60 164** chacun restent à examiner. Un transfert basé sur leur ressemblance risquerait de traiter un doublon non établi comme deux attestations.

Les traditions de l’Imerina et les traditions sakalava ont des héritages **distincts** dans un groupe religieux **commun**. Ce niveau modélise les parentés de pratiques autour des ancêtres et de la sacralité des dynasties. Il ne donne pas le score de même religion. L’identifiant historique du groupe de l’Imerina est conservé et son libellé en jeu devient « Traditions malgaches ». Waaqeffannaa reçoit son propre groupe et ne crée pas de lien par proximité avec des traditions nilotiques ou bantoues.

Dans la loi Liberté de conscience, le composant religieux passe de **0** à **+5** pour une paire intertraditions malgaches par rapport au cas antérieur Imerina/Animisme. Une même religion vaut **+20** pour cette loi. Sous Religion d’État, le rapport même groupe vaut **−10** au lieu de **−25** pour des groupes sans lien. Ce sont des composantes des fichiers, à observer dans les infobulles avec les autres facteurs et les lois du pays. Le trait abkhaze et l’adyguéen sont distincts dans le même groupe linguistique. L’affinité linguistique correspond au niveau du groupe, pas à celle d’une langue identique.

Les quatre nouvelles attributions de religions d’État sont `EWE`, `ORM`, `BOI` et `MEB`. Les déclencheurs d’événement et de décret qui contrôlent explicitement Animisme couvrent les religions introduites dans ce lot. Le décret couvre aussi Vodun pour la continuité des fragments qui utilisaient Animisme. Les lois, les conditions de formation et les tables d’acceptation conservent leurs règles. Les traditions polynésiennes conservent un groupe commun et leurs héritages distincts. Les noms et le groupe religieux oriental du jeu sont évalués à part des affiliations historiques.

## Dossiers ouverts

| Périmètre | Constat et suite |
| --- | --- |
| Sahel et Sénégambie | Les sources attestent une religion sérère et une portée distincte au Sine et au Saloum. Les blocs du mod y sont codés `mande` avec des minorités sunnites. Une attribution sérère exige de retrouver la provenance et la distribution de ces cohortes avant de substituer un ethnonyme. Le Mandé, les Bambara et les Mossi demandent des études de fragments distincts. [Étude de la théogonie seereer](https://afrosciences-antiquity.com/wp-content/uploads/2024/01/Version-integrale-Numero-2-SUNU-XALAAT.pdf) |
| Congo et Afrique australe | Le catholicisme de cour au Kongo et sa pratique locale restent modélisés par la religion commune. Pour Luba et Lunda, la parenté de la royauté sacrée et la mémoire rituelle donnent une piste de groupe. La clientèle des États et leurs populations composites empêchent de traduire directement une institution en distribution des croyances. Kuba, Grands Lacs, Nilotiques, Khoekhoe et San demandent leurs propres sources locales. [Met, Luba and Lunda](https://www.metmuseum.org/de/essays/kingdoms-of-the-savanna-the-luba-and-lunda-empires) · [Dossier de phase 3](../PHASE_3/SOURCES.md) |
| Madagascar | Les populations des chefferies betsimisaraka sont traitées ailleurs dans l’inventaire. Le corpus d’ancêtres royaux sakalava ne suffit pas à leur attribuer cette tradition ni à trancher les minorités chrétiennes et musulmanes. |
| Bouddhismes et Asie de l’Est | Sakya constitue une institution historique distincte. Nyingma, les autres Kagyu et Bön demandent une localisation indépendante dans les blocs qui portent aujourd’hui Gelugpa. La phase 4 propose d’étudier un groupe tibétain et un ensemble dharmique à traits distincts. Le moteur ne donne qu’un groupe par héritage, donc le choix suppose de tester les pertes d’affinité avec les autres bouddhismes, l’hindouisme et le jaïnisme. Pour Qing, garder le confucianisme institutionnel séparé des cultes ancestraux, du taoïsme, du bouddhisme et des rites mandchous dans l’analyse. Les chiffres de la population chinoise ne permettent pas d’en déduire des proportions globales. [University of Virginia, Sakya Polity](https://texts.mandala.library.virginia.edu/text/introduction-sakya-polity) · [Dossier de phase 3](../PHASE_3/SOURCES.md) |
| Inde et Perse | Les quatre blocs parsis explicitement identifiés en jeu gardent leur religion zoroastrienne et leur culture persane comme approximation. Les Parsis d’Inde justifient une culture distincte à étudier avec la langue gujaratie et les listes de noms adaptées. Les communautés de Yazd et Kerman sont attestées, mais leur effectif en 1776 à la résolution du scénario n’est pas isolé. Les implantations jaïnes supplémentaires exigent des blocs documentés. [Iranica, Zoroastrians of Yazd and Kerman](https://www.iranicaonline.org/articles/kerman-13-zoroastrians/) |
| Amériques et Océanie | Tahiti corrige un bloc colonial précis. Les chiffres béothuks, mi’kmaq et inuit de Terre-Neuve/Labrador continuent de nécessiter des sources par territoire et saison. Les traditions des Amériques et d’Australasie, les patries coloniales initiales, la Mélanésie et la Micronésie demandent des données locales et une revue de formation/migration. [Dossier de phase 3](../PHASE_3/SOURCES.md) |
| Caucase et Sibérie | Les populations ossètes, tchétchènes, daghestanaises, evenkes, évènes et nivkhes et les mélanges de l’Amour/Sakhaline nécessitent une correspondance territoriale et linguistique avant découpage. L’identifiant de pays Evenk à Sakhaline ne suffit pas à identifier les **9 729** Sibériens génériques du fragment. |
| Algérie | Les treize instructions orphelines résiduelles restent **78 642** personnes nominales. Alger **1 130**, Oran **46 032**, Constantine **31 480**. Les archives attestent des établissements et personnels consulaires ou commerciaux français, dont La Calle. Leurs chiffres ne valident pas ceux des blocs de 1836 et les juridictions de la concession, de l’enclave espagnole et des territoires locaux restent à préciser. [Archives diplomatiques](https://archivesdiplomatiques.diplomatie.gouv.fr/ark%3A/14366/cpj0zh3gdkbs) · [Inventaire territorial](ANOMALIES_TERRITORIALES.tsv) |

## Contrôles statiques

| Indicateur | Phase 3 | Phase 4 |
| --- | ---: | ---: |
| Définitions culturelles | 326 | 326 |
| Définitions religieuses | 30 | 32 |
| Instructions de création de POP | 6 796 | 6 795 |
| Effectif nominal mondial | 837 291 287 | 837 290 986 |
| Effectif sous Animisme | 52 080 607 | 51 008 694 |
| États peuplés | 677 | 677 |
| Instructions de patrie | 1 355 | 1 356 |
| Effectif nominal des orphelins | 78 642 | 78 642 |

Le contrôle exhaustif compare les blocs de POP par fragment, profession et condition, vérifie les affinités modifiées, la géométrie, les lois, les religions d’État, les portées de script, les icônes installées et les clés bilingues. Les audits de ce périmètre ne signalent ni erreur de parsing ni doublon actif. Les quatorze icônes animistes et l’icône Gelugpa sont provisoires. La comparaison globale de l’intégration avec la branche historique révèle cinq lignes avec des espaces ou tabulations de fin hérités dans `gui/timemanip.gui`. La référence intégrée du contrôle est `6b6b6a7a`. Le delta de la phase 4 passe ce contrôle. Le statut de la phase 4 est **IMPLEMENTED_READY_FOR_RUNTIME_VALIDATION**. Le lancement en jeu, les tests du moteur et les benchmarks restent du ressort du mainteneur.

## Reproduction

Exécuter les audits sur les fichiers du scénario et le vanilla de référence `C:/Games/Victoria 3/game`. Le chemin `<phase-3>` est un checkout à `2797bc0c`. Les deux scripts finaux traitent les JSON issus des audits et se lancent depuis la racine de la phase 4.

```powershell
$d = 'docs/reports/map/CULTURES_RELIGIONS_1776'
$v = 'C:/Games/Victoria 3/game'
python -B "$d/AUDIT.py" '<phase-3>' $v "$env:TEMP/aor-demography-3"
python -B "$d/AUDIT.py" . $v "$env:TEMP/aor-demography-4"
$scope = if ((git branch --show-current) -eq "integration/next-update") { "6b6b6a7a" } else { "2797bc0c" }
python -B "$d/PHASE_4/VALIDER.py" "$env:TEMP/aor-demography-3/mod.json" "$env:TEMP/aor-demography-4/mod.json" $v --git-base $scope
python -B "$d/PHASE_4/GENERER.py" "$env:TEMP/aor-demography-3/mod.json" "$env:TEMP/aor-demography-4/mod.json"
git diff --check $scope
```

- [Cultures](CULTURES.tsv) · [Religions](RELIGIONS.tsv) · [Noms modifiés](NOMS_MODIFIES.tsv) · [Affinités](AFFINITES.tsv)
- [États comparés](COMPARATIF_ETATS.tsv) · [Changements de POP](CHANGEMENTS.tsv) · [Tous les blocs](IMPLANTATIONS.tsv)
- [Religions d’État](ETATS_ET_RELIGIONS.tsv) · [Patries](PATRIES.tsv) · [Animisme](ANIMISTE_PAR_ETAT.tsv)
- [Icônes provisoires](ICONES_PROVISOIRES.tsv) · [Reçu régional phase 3](../PHASE_3/VALIDATION_JOUEUR_RAPPORTÉE.md)
