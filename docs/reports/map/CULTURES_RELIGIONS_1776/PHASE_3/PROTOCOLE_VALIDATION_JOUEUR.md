# Validation joueur · Cultures et religions de 1776

**Branche** `cultures-religions/phase-3` · **Commit des scripts jouables** `c3aacaef44a2024ef5eb33868d4856f19901a673` · **Référence comparative** `3fca20c3` (phase 2)

## Préparer la campagne

1. Dans ton dépôt habituel, importe la branche locale si elle n’y existe pas encore. Depuis cette branche, crée de préférence une copie de test en dehors du dossier de ton mod principal. Le répertoire source déjà prêt contient la branche et les documents. La première commande ci-dessous récupère le ref Git directement depuis cette copie. Elle se contente d’ajouter le ref de phase 3. Lance les commandes depuis la racine de ton dépôt habituel.

   ```powershell
   $source = 'C:/Users/simeo/AppData/Local/Temp/aor-demography-p2/phase2'
   git fetch "$source" refs/heads/cultures-religions/phase-3:refs/heads/cultures-religions/phase-3
   $testMod = "$env:USERPROFILE/Documents/Paradox Interactive/Victoria 3/mod/AOR_Cultures_Religions_P3"
   git worktree add --detach "$testMod" cultures-religions/phase-3
   git -C "$testMod" merge-base --is-ancestor c3aacaef44a2024ef5eb33868d4856f19901a673 HEAD
   ```

2. Dans le dossier `Victoria 3/mod`, une entrée locale séparée peut pointer vers `AOR_Cultures_Religions_P3`. Crée le petit fichier `AOR_Cultures_Religions_P3.mod` avec le contenu ci-dessous. Remplace le chemin par la valeur réelle de `$testMod`, avec des barres obliques `/`. Le nom attendu de cette entrée locale est **1776 - Cultures et religions P3**. Les métadonnées internes du mod portent **Age of revolution /Fork**. Si le lanceur affiche ce libellé interne, vérifie le chemin de l’entrée avant de l’activer. La présentation exacte du lanceur attend confirmation.

   ```text
   name="1776 - Cultures et religions P3"
   path="C:/Users/simeo/Documents/Paradox Interactive/Victoria 3/mod/AOR_Cultures_Religions_P3"
   supported_version="1.15.*"
   tags={ "Total Conversion" }
   ```

3. Crée un playset **1776 · Validation cultures P3**. Active uniquement cette entrée locale. Garde séparés l’abonnement Steam, le mod de production, les surcouches et le playset de bêta d’hibernation. Utilise **Victoria 3 Steam 1.15.2**, la même langue, les mêmes DLC et les règles par défaut pour les deux phases. Sélectionne le départ du **1ᵉʳ janvier 1776**, en solo et hors Ironman.
4. Commence avec **France (FRA)** et garde la campagne **en pause**. Cet itinéraire couvre les cartes en une partie. Fais une sauvegarde distincte `cultures_p3_depart` si tu veux comparer au premier tick. Les tests de base et la simulation courte se font en mode normal. Pour l’acceptation, joue le pays indiqué si l’infobulle renvoie au joueur. Le mode debug reste facultatif pour relever les identifiants et pour un premier essai séparé en observateur. Aucun effet de console n’est requis.
5. Depuis le [rapport de phase 3](RAPPORT.md), ouvre l’[atlas](ATLAS.html) dans un navigateur local. Choisis **Modifiés entre les phases 2 et 3**, puis l’état. Vérifie d’abord que le fragment sélectionné dans le jeu appartient au **TAG** indiqué. Un État partagé a plusieurs propriétaires visibles. Les chiffres des tableaux sont les tailles nominales des scripts au départ. Relève la valeur native détaillée ou le pourcentage si le jeu arrondit ou répartit les blocs par profession.

## Parcours dans l’interface

1. Sélectionne un État sur la carte. Ouvre son onglet **Population**. Les cartes et graphiques de culture et religion se trouvent dans le panneau de population. Les scripts GUI de Victoria 3 exposent `state_culture_piechart` et `state_religion_piechart`. Survole le segment puis ouvre sa fiche via le lien disponible. Une liste POP par profession peut répartir le même bloc en plusieurs lignes. Additionne les lignes pour comparer un total.
2. Dans la fiche culture, relève nom, couleur, héritage, trait de langue, groupe et carte des patries. Dans la fiche religion, relève nom, couleur, icône et héritage. Le jeu peut afficher un libellé différent du code. Les chemins exacts des menus de carte et la visibilité de tous les groupes dans le client 1.15.2 restent à vérifier. Utilise [AFFINITES.tsv](AFFINITES.tsv) pour transcrire les codes et indique les champs non exposés.
3. Ouvre la fiche du pays depuis le fragment ou son drapeau. Relève les cultures principales et la foi d’État, puis les lois en vigueur. Pour les comparaisons d’acceptation, les fiches culture et religion exposent une section **Acceptation dans le pays du joueur** et ses infobulles dans les fichiers GUI. Survole la valeur, puis la composante. Photographier la loi et l’infobulle ensemble permet de distinguer la composante du total.
4. **PASS** si tous les éléments de la ligne correspondent et si l’écart de présentation des chiffres s’explique par l’arrondi ou la ventilation des POP. **FAIL** si un identifiant manque, si la couleur ou l’icône n’apparaît pas, si le propriétaire est différent ou si l’écart détaillé reste inexpliqué. Si un champ est inaccessible, marque **NON VÉRIFIÉ**. Photographier le panneau indiqué suffit pour un écart d’affichage. Ajoute la sauvegarde de départ pour un écart de composition ou de propriétaire.

## 1. Contrôles essentiels en pause

| ID | Pays, TAG · État | Action dans le panneau | Phase 2 → résultat attendu de phase 3 | Preuve utile en cas d’écart |
| --- | --- | --- | --- | --- |
| S01 | Bhoutan `BHU` · Himalaya oriental `STATE_EASTERN_HIMALAYAS` | Lire religion dans Population et fiche pays. | **112 316** Tibétains, **Gelugpa → Drukpa Kagyu**. Foi d’État Drukpa Kagyu. **12 804** Népalais hindous. | Population, fiche pays et chronologie de la partie. |
| S02 | Oyo `OYO` · États yorùbá `STATE_YORUBA_STATES` | Lire le plus grand segment et la religion d’État. | **1 455 127** Yorùbá, **Animisme → Traditions òrìṣà**. État de même foi. **26 317** Fon toujours animistes. | Graphique religieux et fiche d’Oyo. |
| S03 | Tonga `TNG` · Tonga `STATE_TONGA` | Ouvrir fiches culture et religion, carte des patries et pays. | **30 000** Polynésiens animistes → **30 000 Tongiens pratiquant la religion tongienne**. Tongien seul en primaire et patrie. | Fiches culture/religion, carte de patrie. |
| S04 | Tahiti `PLY` · Tahiti `STATE_TAHITI` | Lire le graphique religieux et la foi d’État. | **126 872** Polynésiens animistes → religion tahitienne. Foi d’État tahitienne. **301** Français catholiques déjà présents. | Panneau POP et fiche de Tahiti. |
| S05 | Mascara/Régence d’Alger `MAS` · Alger `STATE_ALGIERS` | Comparer l’effectif de chacun des cinq groupes dans le fragment MAS. | Maghrébins **509 398 → 589 034**, Berbères **661 598 → 699 331**, Turcs **963 → 3 503**, Séfarades **2 451 → 9 830**, Bambara **22 572 → 25 770**. Le fragment visible reste MAS. | Propriétaire, graphiques Population et sauvegarde au départ. |
| S06 | Ryūkyū `RYU` et Japon `JAP` · Îles Ryūkyū `STATE_RYUKYU_ISLANDS` | Sélectionner successivement les deux fragments. | RYU **138 473 mahāyāna → religion ryūkyūane**, foi d’État confucéenne → religion ryūkyūane. Le bloc RYU de **25 671** confucéens persiste. Le fragment JAP conserve notamment **92 420** Ryūkyūans mahāyāna et **4 630** confucéens. | Les deux panneaux et leurs propriétaires. |

## 2. Tour complet et régressions

Continue dans la même partie en pause. Pour les religions nouvelles, vérifie aussi leurs fiches. L’icône de Drukpa Kagyu réutilise l’icône bouddhiste employée pour Gelugpa. Les neuf autres religions nouvelles réutilisent l’icône générique des religions traditionnelles et ont une couleur par définition. Les couleurs des scripts sont consultables dans `common/religions/zz_1776_phase3_cultural_atlas.txt`. La couleur de l’atlas permet de naviguer et suit sa palette propre.

| ID | Pays, TAG · État | Action | Phase 2 → résultat attendu de phase 3 | Preuve en cas d’écart |
| --- | --- | --- | --- | --- |
| P01 | Ashanti `ASH` · Côte-de-l’Or `STATE_GOLD_COAST` et Togo `STATE_TOGO` | Comparer les fragments ASH, lire le graphique et la foi d’État. | **410 127** Akan animistes → religion akan à la Côte-de-l’Or. Les **421 118** Akan du Togo restent animistes sous le même État qui adopte la religion akan. | Deux panneaux Population et foi d’État. |
| P02 | Ambohidratrimo `AHI`, Ambohimanga `AVR`, Antananarivo `MAD` · Madagascar septentrional `STATE_NORTH_MADAGASCAR` | Sélectionner les trois fragments et les fiches pays. | **29 150**, **29 150**, **29 149** animistes → traditions de l’Imerina. Dans chaque total, un bloc historique de type esclaves de **940**. Les trois pays ont la même nouvelle foi. | Panneaux Population et type de POP. |
| P03 | Qing `CHI` et communautés autochtones `FRS` · Formose `STATE_FORMOSA` | Comparer les fragments et les fiches pays. | **55 833** et **130 277** autochtones animistes → traditions autochtones de Formose. FRS adopte cette foi. CHI garde sa foi d’État et ses groupes confucéens et mahāyāna. | Deux propriétaires, distributions et fiches de religion. |
| P04 | Bhavnagar `BHV`, Baroda `BER` · Gujarat `STATE_GUJARAT`. Inde orientale `BIC`, Confédération marathe `MARATH` · Bombay `STATE_BOMBAY` | Ouvrir les deux États. Dans chaque fragment, repérer le bloc culturel persan. | **4 393**, **1 460**, **151**, **10 035**, respectivement. Les quatre blocs animistes passent au zoroastrisme. | Fiche religieuse et filtre de l’État concerné. |
| P05 | Hindoustan `MUG` · Delhi `STATE_DELHI`. Mysore `MYS` · Mysore `STATE_MYSORE`. Pendjab `PAN`, Patiala `PTA`, Garhwal `GAR` · Pendjab montagneux `STATE_HILL_PUNJAB` | Sélectionner la religion jaïne dans chaque État, lire l’effectif. | Hindouisme → jaïnisme pour **25 787** à Delhi, **21 753** au Mysore, **6 161** chez PAN, **5 621** chez PTA, **65** chez GAR. Les six petits fragments D2B/C/K/M/S/U ont **29/26/52/39/26/26**. | Fiche du jaïnisme et total par propriétaire. |
| P06 | Nauru `NRU` · Nauru `STATE_NAURU` | Ouvrir la culture principale, la patrie et la religion. | **938** Mélanésiens → Micronésiens, Animisme conservé. Trait micronésien, groupe austronésien, patrie micronésienne remplaçant la mélanésienne. | Fiches et carte de patrie. |
| P07 | Communautés tchouktches `CKC` · Tchoukotka `STATE_CHUKOTKA` | Culture principale, part tchouktche et patries. | **9 254** Sibériens → Tchouktches. Culture principale et patrie tchouktches. **1 049** Inuit, avec culture principale et patrie inuit. | Fiche pays, carte et panneau POP. |
| P08 | Circassie `CIR` · Kouban `STATE_KUBAN` et Caucase du Nord `STATE_NORTH_CAUCASUS` | Comparer les deux fragments CIR. | Circassiens sunnites **431 999 → 472 000** et **45 090 → 55 231**. Patrie circassienne déjà présente au Kouban. Les agrégats nord-caucasien et sibérien restent accessibles ailleurs. | Fiche culturelle et deux graphiques. |
| P09 | Espagne `SPA` et Mascara `MAS` · Oran `STATE_ORAN`. Constantine `CON` et Aït Abbas `AIT` · Constantine `STATE_CONSTANTINE` | Vérifier le fragment espagnol et l’absence de fragment FRA visible. | Même géométrie qu’en phase 2. Les **46 032** et **31 480** sont des entrées orphelines dans l’atlas, pas des objectifs d’effectif visible. | Carte des propriétaires et sauvegarde si fragment inattendu. |
| R01 | Hawaï `HAW/HMA/HWA` · `STATE_HAWAIIAN_ISLANDS`. Îles maories `UNT/NTU/TTI` · `STATE_NORTH_ISLAND`, `STATE_SOUTH_ISLAND` | Vérifier noms, couleurs, trait de langue et religion. | Phase 2 reconduite. **101 376** sous religion hawaïenne dans l’ensemble d’Hawaï, **87 000** sous religion maorie au nord, **76 000** au sud. Les deux langues sont distinctes dans le groupe polynésien. | Panneaux de langue, religion et propriétaires. |
| R02 | Dahomey `DAH` · Dahomey `STATE_DAHOMEY` | Vérifier Vodun, sa foi d’État et sa place dans le groupe gbe. | **270 706** Fon sous Vodun, comme en phase 2. Le groupe religieux gbe est distinct du groupe yorùbá. | Panneau religion et fiche Dahomey. |
| R03 | Royaume-Uni `GBR` · Terre-Neuve `STATE_NEWFOUNDLAND` | Ouvrir la fiche des Béothuks et passer à la carte des patries. | **300** Béothuks animistes et patrie de Terre-Neuve, comme en phase 2. **18 143** Inuit restent au relevé régional. | Panneau POP et carte des patries. |
| R04 | Qing `CHI` · Amour `STATE_AMUR`. Tchétchénie `CHC` · Daghestan `STATE_DAGESTAN` | Ouvrir les deux agrégats encore présents et leur langue. | **81 123** Sibériens animistes à l’Amour avec leur trait de compatibilité. **158 399** Nord-Caucasiens sunnites dans le fragment CHC du Daghestan. | Fiche culturelle, groupe et province. |

### Premier tick

**S07** · Bhoutan `BHU` et Tonga `TNG`, `STATE_EASTERN_HIMALAYAS` et `STATE_TONGA`. Pause, relève les nombres de S01 et S03, puis avance à vitesse 1 jusqu’au **8 janvier 1776** au plus tard. Vérifie les mêmes religions et cultures et un ordre de grandeur voisin après ventilation et croissance. PASSE si les nouvelles fiches et attributions persistent. ÉCHEC si le gros bloc est immédiatement remplacé par Gelugpa ou Animisme, ou si une erreur nouvelle surgit dans `error.log`. Garde une sauvegarde avant et une après et relève le premier jour de l’écart. Comparaison phase 2 dans S01/S03.

## 3. Contrôles d’acceptation avancés

Si possible, observe d’abord la colonne sans avancer le temps. Quand la loi de départ est différente, compare à la colonne correspondante du [rapport](RAPPORT.md#lois-existantes-et-essais) ou procède à l’adoption par l’interface **Politique → Lois** dans une sauvegarde séparée. La disponibilité d’une loi dépend du pays. Si tu ne peux pas la modifier, note la loi effective et la partie que tu as pu lire. Les valeurs qui suivent sont des **composantes du script**, et la fiche du jeu fournit le total à relever séparément.

| ID | Pays / État / cible | Composante à chercher | Phase 2 → phase 3 sous une loi de référence |
| --- | --- | --- | --- |
| A01 | Bhoutan `BHU` · `STATE_EASTERN_HIMALAYAS` · Gelugpa, Drukpa Kagyu et hindouisme | Religion officielle, même groupe et même héritage | Sous Liberté de conscience, Gelugpa **+20 → +5**, Drukpa Kagyu **absent → +20**, hindouisme **+15 → +5**. |
| A02 | Tahiti `PLY` · `STATE_TAHITI` · Animisme, religion tongienne, maorie et hawaïenne | Religion officielle et même groupe | Sous Liberté de conscience, Animisme **+20 → 0**, les religions maorie et hawaïenne **0 → +5** quand la cible est visible, et la tradition tongienne **absente → +5**. La religion tahitienne donne **+20** en phase 3. |
| A03 | Oyo `OYO` · `STATE_YORUBA_STATES` · Fon animistes et Òrìṣà. Ashanti `ASH` · `STATE_GOLD_COAST` · Akan et animistes. Imerina `AHI/AVR/MAD` · `STATE_NORTH_MADAGASCAR` · traditions locales et animistes. | Foi officielle et absence de lien, dont vodun voisin | Sous Religion d’État, Animisme **+25 → −25**, foi nouvellement officielle **absente → +25**. Le vodun conserve une composante sans lien **−25** avec Òrìṣà et religion akan. |
| A04 | Ryūkyū `RYU` · `STATE_RYUKYU_ISLANDS` · POP confucéen. Formose `FRS` · `STATE_FORMOSA` · traditions autochtones. | Religion officielle et absence de lien | Sous Liberté de conscience, confucianisme à RYU et Animisme à FRS **+20 → 0**. Chaque nouvelle foi d’État **absente → +20** chez le pays concerné. |
| A05 | Confédération marathe `MARATH` · `STATE_BOMBAY` et un État hindou de `STATE_HILL_PUNJAB` · Parsi zoroastrien et Jaïn | Sans lien pour le zoroastrisme, même groupe seul pour le jaïnisme | Sous Liberté de conscience et foi hindoue, le bloc parsi garde **0**. Un bloc auparavant hindou **+20 → +5** après attribution jaïne. |
| A06 | Tonga `TNG` · `STATE_TONGA` · Polynésien générique, Maori et Hawaïen | Langue apparentée, héritage exact et patrie | Sous Sujétion, comparaison avec le polynésien générique **+20 → +15** pour la langue. Héritage polynésien exact **+20**. Le tongien en patrie tongienne donne la composante de patrie **+30**. |
| A07 | Nauru `NRU` · `STATE_NAURU` · Micronésien, Mélanésien | Langue et héritage | Sous Sujétion, un Mélanésien de comparaison passe de langue exacte et héritage exact (**+20**, **+20**) à groupe seul (**+15**, **+15**). |
| A08 | Circassie `CIR` et Tchoukotka `CKC` · `STATE_KUBAN`, `STATE_CHUKOTKA` · anciens agrégats et blocs réattribués | Langue, héritage et culture principale | Sous Sujétion, à héritage culturel inchangé **+20**, le bloc circassien réattribué passe de langue sans lien **0** à langue exacte **+20**. Le bloc tchouktche garde la langue exacte vis-à-vis de sa culture principale et change de trait de référence. Le sibérien de comparaison passe de langue exacte **+20** à sans lien **0**. |

**Critère** · PASS quand la composante affichée et la loi concordent, à périmètre égal. FAIL si une paire est classée dans une autre catégorie ou que sa composante diffère à loi identique. Si la population cible est absente du pays ou si la ligne est masquée, ce contrôle reste **NON VÉRIFIÉ**. Pour un désaccord, note toutes les autres lignes, la religion, les cultures principales et le statut de patrie.

## 4. Comparaison facultative des performances

Deux départs neufs, mêmes DLC, pays, réglages, sauvegarde initiale et point de mesure. Compare d’abord les deux phases à vitesse 5 sur les **56 premiers jours**, puis répète à vitesse 4 si le coût est acceptable. Garde le même écran, ferme les overlays et recommence en inversant l’ordre. Note le temps réel, la version du jeu, le commit, la vitesse, la date atteinte et les écarts d’animation. La phase 2 sert de témoin. Ce test facultatif sert à documenter le coût d’une nouvelle répartition des POP dans le moteur.

## Résultats à renvoyer

Commence par S01–S06 et S07. Cela représente environ **12 sélections de panneaux**, puis un seul dépausé. Le tour complet ajoute **environ 20 sélections d’États ou de fragments**. Les infobulles avancées sont à faire après les deux premiers niveaux.

```text
Test :
Résultat : PASS / FAIL / NON VÉRIFIÉ
Pays (TAG) et État (ID) :
Date de la partie :
Attendu :
Observé :
Loi et composante (si test d’acceptation) :
Capture :
Sauvegarde (si nécessaire) :
Lignes de error.log / observations :
```

Si besoin, joins l’extrait de `Documents/Paradox Interactive/Victoria 3/logs/error.log` de cette session et le fichier de sauvegarde de test. Ensemble, la capture du panneau, le TAG, la date et la version du jeu permettent de distinguer un défaut des scripts d’une difficulté de lecture de l’interface.
