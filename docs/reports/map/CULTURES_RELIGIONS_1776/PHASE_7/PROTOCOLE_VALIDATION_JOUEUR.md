# Validation en jeu · Cultures et religions · Phase 7

Ouvrir une nouvelle partie en 1776 avec le mod local de la branche `integration/next-update`. Garder le jeu en pause pour les relevés de départ. Les effectifs ci-dessous correspondent aux blocs de départ, qui peuvent être regroupés ou arrondis dans l'interface. Dans un État partagé, ouvrir le fragment du TAG indiqué. Un premier passage en français puis un contrôle des mêmes noms en anglais suffisent pour la localisation.

## 1. Noms révisés

Sur la carte religieuse ou dans la fiche du pays, contrôler les noms suivants. Les symboles restent provisoires. Ces exemples vérifient uniquement la localisation.

| Région d'État | Pays et TAG | Religion FR / EN attendue | Témoin au départ |
| --- | --- | --- | --- |
| Katanga · `STATE_KATANGA` | Luba `LBA` | Luba / Luba | Fragment de 144 774 habitants. |
| Angola oriental · `STATE_EAST_ANGOLA` | Lunda `LND` | Lunda / Lunda | Fragment de 151 824 habitants. |
| Île du Nord · `STATE_NORTH_ISLAND` | Communautés maories du Nord `UNT` | Māori / Māori | 87 000 Māori, en trois blocs de 30 000, 25 000 et 32 000. |
| Côte de l'Or · `STATE_GOLD_COAST` | Ashanti `ASH` | Akan / Akan | Témoin d'un nom déjà établi. Bloc de 410 127 Akan. |

Vérifier les accents du libellé Māori, la traduction du nom d'héritage dans l'infobulle et l'absence de clé de localisation affichée. La [liste bilingue complète](NOMENCLATURE.md) contient les 11 révisions.

## 2. Traditions autochtones d'Amérique du Nord

| Région d'État | Pays et TAG | Culture des POP visées | Attendu au départ |
| --- | --- | --- | --- |
| Tennessee · `STATE_TENNESSEE` | Cherokee `CHE` | `cherokee` | 4 669 Cherokee de religion Cherokee, en deux blocs de 3 455 et 1 214. Religion d'État Cherokee. |
| New York · `STATE_NEW_YORK` | Iroquois `IRO` | `iroquoian` | Les 691 habitants du fragment relèvent de Haudenosaunee. Même religion dans la fiche du pays. |
| Arizona · `STATE_ARIZONA` | Hopis `S73` | `pueblo` | 3 602 Hopis de religion Hopi, en deux blocs de 2 161 et 1 441. Même religion dans la fiche du pays. |
| Arizona · `STATE_ARIZONA` | Navajo `NVJ` | `navajo` | 17 278 Diné dans un fragment de 20 158 habitants. Religion d'État Diné. |
| Arizona · `STATE_ARIZONA` | Peuples du Colorado `S72` | Voir la fiche du fragment | 3 000 habitants. Le contrôle vérifie le chargement du bloc déjà corrigé avant la phase. |

## 3. Protestantisme et catholicisme

| Région d'État | Pays et TAG | Bloc ou groupe | Attendu au départ |
| --- | --- | --- | --- |
| Bombay · `STATE_BOMBAY` | Confédération marathe `MARATH` | Deux blocs kannada de 395 472 et 78 246 | Les 473 718 habitants de ces deux blocs apparaissent Hindous. Des POP kannada déjà hindoues peuvent être agrégées avec eux dans l'interface. |
| Micronésie occidentale · `STATE_WEST_MICRONESIA` | Philippines `PHI` | 1 605 Chamorros dans un fragment de 5 530 personnes | Les Chamorros restent catholiques. Ce témoin couvre une attribution revue et conservée. |

## 4. Orthodoxie

| Région d'État | Pays et TAG | Bloc ou groupe | Attendu au départ |
| --- | --- | --- | --- |
| Alaska · `STATE_ALASKA` | Athabasca `ATB`, Dena’ina `A75`, Tlingits et Haïdas `A76` | Blocs de culture `athabaskan` de 1 562, 479 et 321 respectivement | Ces 2 362 habitants apparaissent Animistes. |
| Sakhaline · `STATE_SAKHALIN` | Russie `RUS` | Blocs aïnou de 359, `inuit` de 237 et `siberian` de 189. Bloc russe de 319. | Ces trois blocs autochtones apparaissent Animistes. Le bloc russe apparaît Orthodoxe. |

## 5. Zaydisme et témoins islamiques

Dans `STATE_YEMEN`, ouvrir Azal (`ZAI`, 859 690 personnes). Vérifier **Zaydite / Zaydi** dans les fiches du pays et du dirigeant. Les 535 497 et 7 650 Yéménites classés Chiites totalisent 543 147 habitants. Les 187 850 et 23 799 Yéménites classés Sunnites totalisent 211 649 habitants. La part des POP affichées Zaydites est de zéro à l'ouverture. Le choix porte sur l'identification de l'imamat et de son dirigeant. Contrôler à côté que le fragment de Lahej (`LAH`, 62 985 habitants) indique Sunnite comme religion d'État.

## 6. Défauts culturels et religion d'État

Comparer ces trois fragments. La colonne Religion du pays et la religion du groupe de population peuvent différer.

| Région d'État | Pays et TAG | Attendu pour les POP | Religion du pays |
| --- | --- | --- | --- |
| Tennessee · `STATE_TENNESSEE` | Chickasaws `CKS` | Les 2 335 habitants de culture cherokee héritent de Cherokee. | Chickasaw |
| Alabama · `STATE_ALABAMA` | Muscogee `MSC` | Le bloc `muskogean` de 5 522 a l'attribution explicite Muscogee. | Muscogee |
| Floride · `STATE_FLORIDA` | Grande-Bretagne `GBR` | Le bloc `muskogean` de 1 729 hérite d'Animiste. | Voir la religion du pays dans sa fiche. |

## 7. Acceptation religieuse

Inspecter la composante religieuse dans l'infobulle d'acceptation. Tenir compte de la loi en vigueur et des autres composantes de l'acceptation totale. Lorsque **Religion d'État** (`law_state_religion`) est active, la valeur paramétrée dépend de cette relation avec la religion d'État.

| Relation | Exemple | Composante religieuse attendue sous Religion d'État |
| --- | --- | ---: |
| Même religion | Cherokee dans un pays de religion d'État Cherokee | +25 |
| Même héritage | Chiite face à Zaydite | 0 |
| Même groupe et héritages distincts | Cherokee face à Muscogee | −10 |
| Groupes distincts | Cherokee face à Hopi | −25 |

Les 106 habitants de culture et religion Cherokee du fragment chickasaw d'Alabama constituent un témoin local du groupe du Sud-Est. Les comparaisons sans POP correspondante dans le pays se vérifient dans le [tableau des affinités](AFFINITES.tsv).

## 8. Courte simulation et rechargement

1. Créer une sauvegarde au départ avec un pays de test. Relever l'État, le pays, la religion de deux POP et celle d'Azal.
2. Laisser avancer 14 jours. Sauvegarder sous un second nom puis recharger cette seconde sauvegarde.
3. Vérifier que les groupes de population sont toujours visibles dans les fragments relevés, que les valeurs d'acceptation s'affichent et que les nouveaux noms et symboles sont présents. Les effectifs peuvent évoluer pendant ces 14 jours.
4. Pour chaque écart, joindre le numéro de version du jeu, la date dans la partie, le TAG, la région, le détail de l'infobulle et une capture. Le [tableau des changements](CHANGEMENTS.tsv) permet de retrouver le fichier et la ligne du bloc.
