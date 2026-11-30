# Validation en jeu · Phase 8

Créer **une nouvelle partie en janvier 1776** sur `integration/next-update`, avec le mod de phase 8. Relever les cases de départ en pause. Ouvrir le fragment du TAG indiqué dans les régions partagées. Les tailles ci-dessous sont nominales. Plusieurs instructions de même culture et religion peuvent apparaître sur une seule ligne dans l’interface. Les icônes sont provisoires.

## Population et cultes d’État

| ID | Pays et région | Population avant → après | Interface et critère PASS |
| --- | --- | --- | --- |
| P8-01 | Caddos `CAD`, `STATE_OKLAHOMA` | 762 Cherokee de religion Cherokee + 120 Caddo Animistes → 882 Caddo de religion Caddo. | Population et fiche pays. Les deux blocs forment ensemble 882 Caddo de religion Caddo. Même religion d’État. |
| P8-02 | Wichitas `WCH`, `STATE_OKLAHOMA` | 20 573 Cherokee + 3 240 Caddoans → 23 813 Wichita Animistes. | Population, culture principale et carte des patries. Wichita doit être visible, et la patrie inclut Oklahoma et Texas. Cherokee cesse d’être une patrie d’Oklahoma. |
| P8-03 | Comanches `COM`, `STATE_OKLAHOMA` | 9 905 Cherokee → 9 905 Comanche Animistes. | Population et carte des patries. Le bloc devient Comanche, la région devient aussi une patrie comanche. |
| P8-04 | Osages `OSG`, `STATE_MISSOURI` | 7 397 Cherokee → 7 397 Osage Animistes. | Population, culture principale et carte des patries. Osage est présent dans les trois vues. |
| P8-05 | Quapaws `QPW`, `STATE_ARKANSAS` | 6 027 Cherokee → 6 027 Quapaw Animistes. | Population, culture principale et carte des patries. Quapaw est présent dans les trois vues. |
| P8-06 | Guna de San Blas `K81`, `STATE_PANAMA` | 2 881 Guna Animistes → 2 881 Guna de religion Guna. | Population et fiche pays. Les deux affichent Guna dans le champ Religion. Le bloc colonial de même effectif reste catholique. |
| P8-07 | Caraïbes de Saint-Vincent `C81`, `STATE_WEST_INDIES` | 5 000 Garifuna Protestants → 5 000 de religion Garifuna. | Population, fiche pays et dirigeant. Les trois affichent Garifuna dans le champ Religion. |
| P8-08 | Mosquitia `MKT`, `STATE_NICARAGUA` | 21 598 Miskito Protestants → 21 598 Animistes. Les 7 200 explicitement protestants restent. | Population. Les deux affiliations apparaissent pour la culture Miskito et leurs effectifs correspondent aux blocs. |
| P8-09 | Wayuu `WYU`, `STATE_ANTIOQUIA` | 7 600 Wayuu Catholiques → 7 600 de religion Wayuu. | Population et fiche pays. Les deux affichent la religion Wayuu. Dans le Zulia colonial `SC2`, les 2 536 Wayuu restent catholiques. |
| P8-10 | Huilliches `H91`, `STATE_ARAUCANIA` et `PAT`, `STATE_LOS_RIOS` | 2 246 et 33 682 Patagoniens Animistes → mêmes effectifs Mapuche de religion Mapuche. | POP, religion d’État de `H91` et patries Mapuche dans les deux régions. Le fragment chilien reste inchangé. |
| P8-11 | Azal `ZAI`, `STATE_YEMEN` | 535 497 + 7 650 Yéménites Chiites → 543 147 Zaydites. | Population. La fiche du pays et le dirigeant restent zaydites. Les blocs yéménites sunnites totalisent toujours 211 649. |
| P8-12 | Perse `PER`, `STATE_URMIA` | 35 753 Assyriens Orthodoxes orientaux → 35 753 de l’Église de l’Orient. Les 1 430 Assyriens catholiques restent. | Population. Les deux affiliations sont distinctes et la religion d’État perse est celle du scénario de phase 7. |
| P8-13 | Travancore `TRA`, `STATE_TRAVANCORE` | 144 366 Malayalam Protestants → 144 366 Chrétiens de saint Thomas. | Population. Comparer les fragments `NET` (17 868) et `COC` (16 268) si l’un des premiers relevés diverge. Les Hollandais protestants de `NET` restent protestants. |
| P8-14 | Imerina `MAD` et Boina `BOI`, `STATE_NORTH_MADAGASCAR` | 376 Malgaches Animistes → Merina chez `MAD`. 1 880 Animistes → Sakalava chez `BOI`. | Population. Vérifier la composante ajoutée à chacune des religions déjà présentes. |
| P8-15 | Cherokee `CHE`, `STATE_TENNESSEE`, puis Peuples du Colorado `S72`, `STATE_ARIZONA` | 4 669 Cherokee de religion Cherokee et 3 000 habitants chez `S72`, avant et après. | Témoins de la phase 7. Pour le Colorado, vérifier l’effectif du fragment. |

Critère FAIL pour chaque ligne si la culture, la religion, la patrie ou le propriétaire attendu diffère des éléments demandés à cette ligne. Si l’affichage agrège des instructions, comparer la somme de la catégorie au départ. Les noms bilingues doivent s’afficher sans clé brute. Les sept nouveaux libellés se vérifient parmi P8-01, P8-06, P8-07, P8-09, P8-10, P8-12 et P8-13.

## Acceptation et déroulement

- **P8-16 · Affinités.** Dans l’infobulle d’acceptation, examiner la composante religieuse de Caddo chez `CAD` et de Zaydite chez `ZAI`. Comparer les chrétiens d’Ourmia et les chrétiens de saint Thomas dans leurs pays. Sous la loi Religion d’État, la composante attendue est +25 pour la même religion et 0 pour un héritage identique avec religions distinctes. Les groupes religieux autochtones nouvellement distincts suivent la composante des groupes séparés, −25 sous cette loi. Suivre la valeur de la loi effective. PASS si l’intitulé et la composante concordent avec la loi du pays et la relation dans [AFFINITES.tsv](AFFINITES.tsv). FAIL pour une relation erronée ou un libellé invalide.
- **P8-17 · Simulation.** Laisser passer 14 jours en jeu depuis la nouvelle partie. PASS si le jeu atteint la date, si les groupes révisés restent visibles et si leurs intitulés sont lisibles. FAIL en cas de blocage reproductible ou de disparition non expliquée par le cours de la partie.
- **P8-18 · Sauvegarde.** Sauvegarder sous un nouveau nom, recharger, puis vérifier un bloc américain, un bloc zaydite et une affiliation chrétienne révisée. PASS si les catégories et les fiches pays persistent. FAIL si l’un des champs revient à son ancienne valeur ou si la sauvegarde ne charge pas.

Pour un écart, noter version du jeu, date, TAG, région et champ observé. Les effectifs peuvent évoluer après le dépausé.
