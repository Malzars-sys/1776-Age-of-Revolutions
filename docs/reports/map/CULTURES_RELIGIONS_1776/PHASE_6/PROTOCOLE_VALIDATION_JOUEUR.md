# Vérification moteur unique · Cultures et religions de 1776

**Préparation.** Utiliser **Victoria 3 Steam 1.15.2**, le playset local de `integration/next-update` et une **nouvelle campagne solo au 1er janvier 1776**. Noter le numéro de version, le checksum de l’écran-titre et la règle d’hibernation. Enregistrer un premier relevé à l’arrêt. Les nombres du tableau sont les tailles nominales des scripts. L’interface peut les arrondir ou les agréger. Dans un État partagé, filtrer le bloc par pays propriétaire.

[Panneaux à retrouver dans l’atlas](ATLAS.html) · [Liste exacte des blocs](CHANGEMENTS.tsv) · [Patries](PATRIES.tsv)

## 1. Phase 6 au démarrage

| Test | Pays et région | Contrôle |
| --- | --- | --- |
| P6-01 | Guna `K81`, Panama `STATE_PANAMA` | **2 881** Guna, Animisme, culture principale et patrie Guna. Trait de langue distinct du caribe et groupe chibchan partagé avec le muisca. |
| P6-02 | Saint-Vincent `C81`, Antilles `STATE_WEST_INDIES` | **5 000** Garifuna, confession protestante du bloc. Religion d’État Animisme. Vérifier la culture de Chatoyer, la patrie et le groupe arawak. Les autres fragments gardent leurs cultures. |
| P6-03 | `PHI` et `MCR`, Micronésie occidentale `STATE_WEST_MICRONESIA` | **2 173** Chamorros catholiques et **880** animistes chez PHI, patrie chamorro. Le fragment MCR reste micronésien. Vérifier la séparation des traits linguistiques. |
| P6-04 | `NNT`, Nénètsie `STATE_NENETSIA` et Ob `STATE_OB` | **3 008** Nénètses en Nénètsie avec leur patrie. **1 771** Ougriens dans le fragment NNT de l’Ob. Groupe ouralien partagé. Les deux cultures restent principales chez NNT. |
| P6-05 | `ARR` et `YGU`, `STATE_NORTHERN_TERRITORY` | **13 840** Arrernte et **1 000** Yolŋu avec leurs patries et traits distincts du groupe pama-nyungan. Les deux blocs restent animistes. Les **1 000** du fragment ARR du Queensland gardent la culture d’origine. |
| P6-06 | `ZAI` / `LAH`, `STATE_YEMEN` · `BUK`, `STATE_UZBEKIA` | **15 302** et **1 701** Juifs yéménites dans les deux fragments. **4 001** Juifs boukhariotes chez BUK. Le Judaïsme reste commun. Vérifier le judéo-arabe yéménite et le judéo-persan. Le bloc séfarade de Fergana `KOK` et la religion d’État Chiite du Yémen servent de témoins. |
| P6-07 | Égypte `EGY`, Basse, Moyenne et Haute-Égypte | **112 314**, **149 695** et **31 654** POP misri coptes orthodoxes dans ces trois régions. Vérifier le maintien de la religion d’État sunnite et du bloc d’autres confessions. |
| P6-08 | `TUR` en Thrace orientale et `PER` à Ispahan | **57 834** et **14 856** Arméniens apostoliques. Au Liban, **3 403** Arméniens catholiques coexistent avec **852** Arméniens apostoliques. Les Assyriens orthodoxes orientaux de Mossoul gardent leur ancienne confession. |
| P6-09 | `ETH`, `TGR`, `GJM`, `SHW` | Tewahedo comme religion d’État. En Gondar, contrôler les **475 816** Amhara et **88 905** Tigréens concernés chez ETH, la religion de Tekle Haymanot II et le groupe des Dévots. En Érythrée, **15 327** Tigréens Tewahedo du côté TGR. Le fragment `BJA` de **20 436** Tigréens orthodoxes orientaux est un témoin conservé. |
| P6-09b | Beta Israel, Gondar `STATE_GONDER` | **14 204** Beta Israel de religion juive chez `ETH`. Vérifier la langue amharique, l’héritage abyssin et la tradition israélite. Les blocs juifs des autres fragments servent de témoins de la limite du lot. |
| P6-10 | Hokkaidō `STATE_HOKKAIDO`, `AIN` et `EZO` | **25 074** et **95** Aïnous de Traditions aïnoues. La religion d’État d’AIN correspond et les **28 676** Japonais du fragment EZO restent Mahāyāna. À Sakhaline, les **13 400** Aïnous du fragment AIN gardent Animisme alors que la fiche pays AIN affiche sa nouvelle religion. |
| P6-11 | Bénin `BEN`, `STATE_BENIN` | **464 164** Edo de Traditions edo. Vérifier la religion du pays et d’Akengbuda. Les autres groupes du fragment gardent leur confession. |
| P6-12 | Ladakh `LAD`, `STATE_KASHMIR` | Religion d’État et souverain Drukpa Kagyu. Les **394 779** Tibétains restent Gelugpa. Vérifier les minorités cachemirie sunnite et pahari hindoue. Observer l’acceptation Gelugpa sous Religion d’État. |
| P6-13 | Nouvelle-Zélande, îles du Nord et du Sud | Patrie māorie sur les deux îles. L’ancienne patrie australienne est absente. Si le panneau de libération est disponible, la liste de Nouvelle-Zélande repose encore sur les deux îles et les patries d’Australie continentale et de Tasmanie sont encore visibles. |

## 2. Relecture des phases 4 et 5 dans la même campagne

| Test | Contrôle |
| --- | --- |
| P4-01 · Noms | En français, vérifier **Hoʻomana Kahiko** à Hawaï, **Vodun** au Dahomey, **Ìṣẹ̀ṣe** à Oyo et **Akan** chez Ashanti. Ouvrir aussi les noms conservés dans les fiches māorie, de l’Imerina, de Ryūkyū, de Formose, de Tahiti et de Tonga, puis vérifier le Drukpa Kagyu au Bhoutan, le Jaïnisme à Delhi et le Zoroastrisme au Gujarat. L’[ancien tableau](../PHASE_4/PROTOCOLE_VALIDATION_JOUEUR.md) donne les TAG et effectifs de chaque nom. |
| P4-02 · Togo et Kenya | **421 118** Akan chez `ASH` et **360 956** Vodun chez `EWE`, y compris **26 321** dans le bloc d’esclaves. `EWE` et `DAH` partagent la même religion. Chez `ORM`, **19 740** Oromo Waaqeffannaa et religion d’État concordante, avec **28 925** Oromo du bloc générique de `SKY` comme témoins. |
| P4-03 · Madagascar | Traditions sakalava chez `BOI` (**145 747**) et `MEB` (**124 352**), cohérence avec les fiches de pays et la souveraine de Boina. Traditions de l’Imerina chez `MAD`, groupe commun et héritages distincts dans le survol. |
| P4-04 · Caucase, Tahiti, Algérie | En Abkhazie, **10 147** orthodoxes et **2 718** sunnites abkhaziens, culture principale et patrie, langue dans le groupe circassique. En Tahiti, **126 872** Polynésiens et disparition du bloc hérité de **301** Français catholiques. Dans la région d’Alger et aux environs, vérifier les propriétaires d’Alger, d’Oran et de Constantine par rapport au scénario habituel. |
| P5-01 · Parsis | Bhavnagar **4 393**, Baroda **1 460**, Compagnie des Indes à Bombay **151**, Marathes à Bombay **10 035**. Culture Parsi, Zoroastrisme, langue du groupe indo-aryen et héritage iranien. Vérifier l’absence de nouvelle patrie parsie. |
| P5-02 · Sikkim et voisins | Chez `SIK`, **48 241** Tibétains Nyingma. La religion du pays et du souverain concorde. **19 273** Népalais hindous restent présents. Dans le même État, **112 316** Drukpa Kagyu chez `BHU` et **81 606** Gelugpa chez `TIB`. |
| P5-03 · Katanga | **17 988** Luba de Traditions luba et **268 212** Lunda de Traditions lunda. Confessions d’État concordantes, groupe religieux commun et deux héritages. L’Angola oriental de `LND` (**93 760**) et le fragment du Kasaï de `LKS` (**96 330**) restent des témoins POP Animisme. |

## 3. Acceptation, simulation et rechargement

1. **À la pause.** Survoler l’acceptation des nouveaux groupes sous la loi en vigueur. Comparer les trois Églises pour confirmer l’héritage chrétien commun, puis comparer Tewahedo à la foi d’État éthiopienne. Contrôler les groupes luba–lunda et malgache ainsi que les héritages distincts. Ouvrir les infobulles des nouveaux traits linguistiques.
2. **Reprendre à vitesse 2 jusqu’au 8 janvier.** Vérifier la reprise du temps, les Dévots et les religions d’État de Tewahedo, Nyingma et Drukpa Kagyu. Lorsque la règle d’hibernation est activée, constater que l’interface, la pause et le déroulement initial répondent. Les tests spécialisés d’hibernation couverts ailleurs peuvent être consignés à part.
3. **Sauvegarder et recharger.** Rouvrir un exemple de chaque région, notamment Gondar, Ladakh et Saint-Vincent. Confirmer la culture principale, les religions officielles et la persistance de la carte des patries. Si la campagne longue avance jusqu’au 1er juillet, prendre un second relevé des erreurs et noter les anomalies apparues en cours de simulation.
4. **Localisation et événements.** Vérifier les libellés anglais dans la même sauvegarde si possible et relever toute clé brute, coupure ou icône absente. Les icônes peuvent être partagées entre plusieurs nouvelles religions. Un événement du Tanzimat ou une action de mission atteignant une religion révisée peut être consigné si son déclenchement est accessible. Indiquer « non observé » pour ces événements.
5. **Journaux.** Examiner `logs/error.log` après le test. Pour chaque écart, relever le code du test, le TAG et le fragment, la version, le checksum, la date, la loi et la langue si pertinentes. Joindre la capture ou les lignes du journal. Une sauvegarde prise avant l’écart aide à vérifier un problème qui n’apparaît qu’après reprise du temps.
