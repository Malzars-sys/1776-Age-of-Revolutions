# Pactes de sujétion rompus au départ de 1776

29 novembre 2026 · `IMPLEMENTED_READY_FOR_RUNTIME_VALIDATION` · Victoria 3 1.15.0 · HEAD `6b6b6a7a`

## Diagnostic

Le `error.log` du lancement joueur signale à 00:38:25, lignes 2129–2132, trois pactes de sujétion qui ne peuvent être maintenus. La rotation `error.1.log`, lignes 3241–3244, signale les mêmes couples à 00:31:03. Une sauvegarde de référence du 1er janvier prise avant simulation contient encore les deux pactes tributaires. Son enregistrement initial et l'avertissement du moteur sont compatibles avec une rupture peu après l'initialisation.

| Pays | Pacte signalé | Cause trouvée dans les règles | Pacte installé |
|---|---|---|---|
| Fezzan (`FZN`) | Tribut de `FZN` à `TRI` | `TRI` est fantoche de `TUR`, et `subject_type_puppet` fixe `can_have_subjects = no`. | Tributaire direct de `TUR` |
| Nubie ottomane (`NUB`) | Tribut de `NUB` à `EGY` | `EGY` est fantoche de `TUR` et relève de la même restriction. | Tributaire direct de `TUR` |
| Bahreïn (`BHN`) | Fantoche de `PER` | La Perse est non reconnue. Le type `puppet` exige un suzerain reconnu, colonial ou compagnie. | Vassal direct de `PER` |

Le `tributary` du mod admet les suzerains reconnus. Le Fezzan et la Nubie gardent l'autonomie de niveau 2 et le taux de base de 20 %. Le tribut, le lien diplomatique et ses effets vont désormais à l'Empire ottoman. Les relations avec Tripoli et l'Égypte restent le contexte historique de ces deux représentations. [Kahraman, « Fîzan », TDV, 1996](https://islamansiklopedisi.org.tr/fizan) · [SAHEL-06-07, sources et limites](../map/WORLD_1776_CLOSURE/SAHEL-06-07/SOURCES.md)

Le type `vassal` du mod admet la Perse et conserve le faible degré d'autonomie et le taux de base de 30 % voulus par ARABIA-01. La substitution emploie les autres paramètres de l'action `vassal` vanilla, dont son plafond d'implication de 5 000 et sa liste de modificateurs. Le rattachement perse représente le gouvernorat de l'île en 1776. [Kechichian, « Bahrain III », *Encyclopaedia Iranica*, p. 508–510](https://www.iranicaonline.org/articles/bahrain-all/bahrain-iii-history-of-political-relations-with-iran/)

Le moteur signale également le pacte Siam–Luang Prabang. Son action de départ est `alliance`. Ce cas distinct est consigné pour l'audit des alliances.

## Contrôles

- Le croisement des fichiers effectifs avec le parseur de `tools/validate_diplomacy_ottoman_1776.py` a suivi `create_diplomatic_pact` → `pact.subject_type` → règles du type de sujet. Il a vérifié les titulaires de territoires, l'unicité du suzerain et les listes de `country_type` autorisées. Les fichiers vanilla de `common/history/diplomacy` sont écartés conformément à `replace_paths`. Le seul appel de création de pacte dans l'historique vanilla hors de ce dossier est un embargo dans le profil ottoman, remplacé par le profil du mod.
- 91 déclarations de sujétion au total, dont 87 couples présents sur la carte. Le nombre de chaînes bloquées par `can_have_subjects` passe de deux à zéro. Les six autres chaînes ont un intermédiaire autorisé à conserver des sujets. Le seul conflit de reconnaissance était `PER` → `BHN`. Après correction, le contrôle ne relève aucun conflit de ces deux familles et la comparaison avant/après des pactes isole les trois changements du tableau.
- `git diff --check -- common/history/diplomacy/1776_world_m03_fezzan.txt common/history/diplomacy/1776_world_sahel0607.txt common/history/diplomacy/1776_arabia01.txt` réussit.

| Fichier modifié | SHA-256 après correction |
|---|---|
| `1776_world_m03_fezzan.txt` | `e4fb6420e1d464beae47eea53f9c5e982c19439d53cc8fa9306146d8a2e9c2bc` |
| `1776_world_sahel0607.txt` | `5d3dca601aa30f820b98e2f10a94748008c5278f6545b8ca5884ced54cffef83` |
| `1776_arabia01.txt` | `3a7575b47fa2b0ec8e92351af5309a07690ea3cc7c408c6731bc37947719f5a3` |

Sauvegarde antérieure consultée en lecture seule dans le profil `MAIN3`, date `1776.1.1`, SHA-256 `387a363748cecd677229d4d03e98c6699830a1da471416491fb6233184d93ed2`. Les pactes `56`, `61`, `99` et `104` correspondent à TUR–EGY, TUR–TRI, TRI–FZN et EGY–NUB.

Pour la validation en jeu, créer une partie au 1er janvier 1776 avec le mod corrigé. Vérifier les trois liens dans les fiches au départ, après une semaine et après sauvegarde/rechargement. L'Égypte et la Tripolitaine servent de témoins pour les fantoches ottomans. Vérifier aussi l'absence d'avertissement de rupture pour les trois nouveaux couples dans le journal du lancement. Ce contrôle moteur après correction reste à faire.
