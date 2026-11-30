# Vérification moteur · Phases 4 et 5

Utiliser le playset local de `integration/next-update` avec les fichiers du dépôt à jour et **Victoria 3 1.15.2**, la version cible du [protocole précédent](../PHASE_4/PROTOCOLE_VALIDATION_JOUEUR.md). Créer une **nouvelle campagne solo au 1er janvier 1776** et garder la pause pour les relevés de départ. Contrôler les lignes ci-dessous pendant cette même session et conserver le [protocole de la phase 4](../PHASE_4/PROTOCOLE_VALIDATION_JOUEUR.md) pour ses changements propres.

## Population, religion d’État et langue

Les effectifs indiqués sont les tailles nominales des blocs dans les scripts. Relever la valeur détaillée quand l’interface arrondit. Dans un État partagé, sélectionner les POP par fraction de pays. Les pictogrammes vanilla de Nyingma, des Luba et des Lunda sont provisoires.

| Test | Où regarder | Résultat attendu |
| --- | --- | --- |
| P5-01 · Gujarat | Population / Cultures et Religions. Bhavnagar `BHV` et Baroda `BER` dans `STATE_GUJARAT`. | Parsi et Zoroastrisme pour **4 393** et **1 460** personnes, respectivement. Comparer les traits du Parsi à ceux du Gujarati et du Persan. Le trait linguistique correspond au Gujarati et l’héritage au Persan. |
| P5-02 · Bombay | Population / Cultures et Religions. Compagnie des Indes orientales `BIC` et Marathes `MARATH` dans `STATE_BOMBAY`. | Parsi et Zoroastrisme pour **151** et **10 035** personnes, respectivement. Aucun de ces quatre blocs parsis ne porte de nouvelle patrie. |
| P5-03 · Sikkim | Population, fiche pays et fiche de Phuntsog Namgyal II. `SIK` dans `STATE_EASTERN_HIMALAYAS`. | **48 241** Tibétains de religion Nyingma. Nyingma figure aussi comme religion d’État et comme religion du souverain. Les **19 273** Népalais hindous du Sikkim restent visibles. |
| P5-04 · Bhoutan et Tibet | Population des fragments `BHU` et `TIB` dans le même État. | Drukpa Kagyu pour **112 316** personnes du côté bhoutanais et Gelugpa pour **81 606** personnes du côté tibétain. Vérifier la distinction des héritages et le groupe religieux partagé si l’infobulle est disponible. |
| P5-05 · Katanga | Population et fiches pays de `LBA` et `LND` dans `STATE_KATANGA`. | Traditions luba pour **17 988** Luba et Traditions lunda pour **268 212** Lunda. Dans chaque pays, la religion d’État correspond à sa tradition. Survoler l’acceptation religieuse. Le cas Luba ↔ Lunda doit relever du groupe commun et présenter deux héritages distincts. |
| P5-06 · Périmètre lunda et luba | Population `LND` dans `STATE_EAST_ANGOLA` et `LKS` dans `STATE_KASAI`. | Les blocs témoins **93 760** et **96 330** restent sous Animisme. La religion d’État du Lunda s’applique aussi à son fragment d’Angola oriental. |
| P5-07 · Localisation | Fiches et infobulles en français et, si disponible, en anglais. | Parsi / Parsi, Nyingma / Nyingma, Traditions luba / Luba traditions, Traditions lunda / Lunda traditions. Aucune clé brute ou disparition d’icône. |

## Reprise du temps et sauvegarde

1. Après les relevés en pause, avancer au moins jusqu’au **8 janvier 1776** à vitesse 2. Vérifier le calendrier et les commandes de pause et de vitesse. Appliquer le contrôle de démarrage de l’IA du protocole de phase 4 si le playset inclut l’hibernation.
2. Sauvegarder la partie de test, puis la recharger. Ouvrir le Sikkim et l’un des deux pays du Katanga pour confirmer que leur religion d’État est conservée.
3. Consulter `logs/error.log` après la session. Relever les erreurs qui citent `aor1776_parsi`, `aor1776_nyingma`, `aor1776_luba_religion`, `aor1776_lunda_religion` ou un fichier modifié. Les événements rares et les modèles historiques postérieurs au départ restent à contrôler s’ils apparaissent pendant la partie.

Pour chaque écart, noter l’identifiant du test, le pays ou le fragment, la date en jeu, la version du jeu, la langue, la valeur observée et une capture ou les lignes de journal pertinentes. Indiquer « non observé » pour une infobulle ou un événement indisponible.
