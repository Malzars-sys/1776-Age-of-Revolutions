# Cultures et religions en 1776 · Phase 5

Ce lot est intégré dans les fichiers locaux de `integration/next-update`, à la suite de la phase 4. Il ajoute la culture parsie et distingue trois affiliations religieuses dans quatre régions. Les contrôles statiques ont réussi. La lecture du démarrage et des infobulles par le moteur reste à faire.

| État et fragment | Phase 4 | Phase 5 | Effectif nominal |
| --- | --- | --- | ---: |
| Gujarat · Bhavnagar `BHV` | Persan, Zoroastrisme | Parsi, Zoroastrisme | 4 393 |
| Gujarat · Baroda `BER` | Persan, Zoroastrisme | Parsi, Zoroastrisme | 1 460 |
| Bombay · Compagnie des Indes orientales `BIC` | Persan, Zoroastrisme | Parsi, Zoroastrisme | 151 |
| Bombay · Marathes `MARATH` | Persan, Zoroastrisme | Parsi, Zoroastrisme | 10 035 |
| Himalaya oriental · Sikkim `SIK` | Tibétain, Gelugpa | Tibétain, Nyingma | 48 241 |
| Katanga · Luba `LBA` | Luba, Animisme | Luba, Traditions luba | 17 988 |
| Katanga · Lunda `LND` | Lunda, Animisme | Lunda, Traditions lunda | 268 212 |

## Justification et affinités

- **Parsi.** Les quatre blocs étaient déjà identifiés comme parsis dans les commentaires des fichiers de population. Navsari, Surat et Bombay font partie de l’histoire documentée de ces communautés. La culture partage le trait linguistique indo-aryen occidental du gujarati et reprend l’héritage iranien utilisé par la culture persane. Les liens avec ces deux cultures empruntent ainsi des traits différents. Le Zoroastrisme existe déjà dans le mod. Les modèles de Jamsetji Tata et de Dadabhai Naoroji utilisent aussi cette culture et cette religion, avec leurs dates et conditions d’apparition d’origine. L’implantation de la diaspora est représentée par les POP. Aucune patrie n’a été attribuée faute d’une justification pour des régions de cette taille.
- **Nyingma.** Pemayangtse, réorganisé sous Chhagdor Namgyal en 1705, documente le lien institutionnel entre la cour du Sikkim et l’école Nyingma. La religion devient celle de l’État et de Phuntsog Namgyal II dans le scénario. Le bloc tibétain de `SIK` adopte cette affiliation comme approximation. L’héritage propre Nyingma appartient au groupe religieux oriental déjà utilisé par Gelugpa et Drukpa Kagyu. Les blocs tibétains sous le Bhoutan et le Tibet et le bloc hindou népalais du Sikkim conservent leurs entrées.
- **Traditions luba et Traditions lunda.** L’influence luba sur la royauté sacrée lunda justifie un groupe religieux commun, avec deux héritages distincts. Les deux affiliations deviennent les religions d’État de `LBA` et `LND`. Les reclassements se limitent à leurs noyaux documentés au Katanga. Les blocs lunda de l’Angola oriental, les blocs luba du Kasaï et les autres populations des fragments concernés conservent leurs affiliations d’origine. L’atlas affiche aussi la nouvelle religion d’État du Lunda sur son fragment en Angola oriental.

Les sources, la revue bilingue et les termes examinés figurent dans la [nomenclature](NOMENCLATURE.md). Les chiffres viennent des scripts du mod. Les sources documentent les communautés et les institutions religieuses, avec une précision moindre pour la répartition démographique de 1776.

## Effets dans le mod et contrôles

| Indicateur | Phase 4 | Phase 5 |
| --- | ---: | ---: |
| Cultures définies | 326 | 327 |
| Religions définies | 32 | 35 |
| Instructions de population | 6 795 | 6 795 |
| Population nominale | 837 290 986 | 837 290 986 |
| POP classés sous Animisme générique | 51 008 694 | 50 722 494 |
| Patries déclarées | 1 356 | 1 356 |

Les neuf instructions révisées représentent 350 480 personnes. Le contrôle compare chaque instruction, y compris la taille, le métier et le propriétaire, aux données de départ de la phase 4. Les lois, la géométrie des États et les propriétaires correspondent à la référence. Les 13 instructions orphelines déjà relevées totalisent toujours 78 642 personnes nominales.

Les règles existantes d’acceptation utilisent les affinités des nouveaux traits. Les deux règles scriptées qui testaient la religion d’État « Animisme » ont été complétées pour les Luba et les Lunda. Les filtres d’illustrations d’événements associés au bouddhisme tibétain ont été étendus à Nyingma. Les trois religions ont des icônes vanilla provisoires et des couleurs distinctes. Les 32 clés de localisation ajoutées concordent entre le français et l’anglais.

Le lot repose sur les corrections locales de la phase 4. Les contrôles statiques couvrent les définitions, les références, les localisations, les nombres et les différences de scripts. Ils laissent à la validation joueur l’initialisation, les valeurs d’acceptation affichées, les interfaces et la relecture de sauvegarde.

## Livrables

- [Atlas comparatif interactif](ATLAS.html) avec les filtres de la phase 5 et les six versions précédentes.
- [Protocole de validation en jeu](PROTOCOLE_VALIDATION_JOUEUR.md) et [résultat des contrôles statiques](VALIDATION_STATIQUE.json).
- [Changements](CHANGEMENTS.tsv), [cultures](CULTURES.tsv), [religions](RELIGIONS.tsv), [affinités](AFFINITES.tsv), [religions d’État](ETATS_ET_RELIGIONS.tsv), [implantations](IMPLANTATIONS.tsv) et [icônes provisoires](ICONES_PROVISOIRES.tsv).
- [Générateur](GENERER.py) et [validateur](VALIDER.py). Les deux prennent en entrée les `mod.json` produits par [AUDIT.py](../AUDIT.py) sur les arbres de jeu de la phase 4 et de la phase 5. La somme SHA-256 de chaque audit figure dans le résultat statique. Le générateur réutilise le fond de carte et les versions précédentes de l’atlas de la phase 4.
