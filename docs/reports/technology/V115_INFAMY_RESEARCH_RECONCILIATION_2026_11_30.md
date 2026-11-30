# Formation de l’infamie · Technologies sociétaires · 30 novembre 2026

| Bonus vanilla | Valeur | Attribution dans le mod |
| --- | ---: | --- |
| Empirisme | −5 % | Transféré sur Nationalisme (`nationalism`), ère VII. |
| Psychiatrie | −5 % | Transféré sur Propagande de masse (`mass_propaganda`), ère XI. |
| Pragmatisme philosophique | −5 % | Rétabli sur `philosophical_pragmatism`, ère VIII. |
| Psychanalyse | −5 % | Rétabli sur `psychoanalysis`, ère X. |
| Comportementalisme | −5 % | Rétabli sur `behaviorism`, ère XI. |
| Alliances multilatérales | −25 % | Bonus déjà présent sur `multilateral_alliances`, ère X. |

Le cumul du mod passe de −25 % à −40 % avec les trois premiers rétablissements, puis à −50 % après les deux transferts. La référence vanilla donne −50 % en 1.15.0 et 1.15.2. Le tableau porte sur le modificateur général `country_infamy_generation_mult`.

Le mainteneur a retenu Nationalisme et Propagande de masse pour les deux paliers d’Empirisme et de Psychiatrie, dont les identifiants sont des alias non recherchables. Les 646 profils de départ actifs comptent zéro attribution initiale ou conditionnelle des cinq technologies corrigées.

## Contrôle statique

La lecture des définitions effectives via `Audit.load("tech", "common/technology/technologies")` confirme les valeurs dans chacune des deux installations et l’absence de doubles définitions. Le parcours vérifie 29 technologies en incluant les prérequis des six technologies qui portent le modificateur. Le relevé des profils de départ utilise `collect_snapshot()` de `tools/validate_starting_technology_1776.py`. `git diff --check` passe.

- Fichier du mod `common/technology/technologies/90_tech3a_vanilla_post1836_compatibility.txt`.
- SHA-256 avant `7d1493b2f428942a22119bb1ebe35776ebf5b71513202a2d5d475d7b41c6c59c`.
- SHA-256 après les trois premiers rétablissements `0b01fd3331f475cbec66c0a2677cfc4c8fd5132a418ee44398b547a0370021b8`.
- SHA-256 après les deux transferts `b28e8fdf16db2e862e2e2c6c640f3ead2b1ce120c68dba5b9e3c5967b717571e`.
- Fichier de référence `common/technology/technologies/30_society.txt` dans les données vanilla 1.15.0 et 1.15.2.

En jeu, ouvrir les cinq infobulles de recherche dans l’arbre sociétaire et vérifier la ligne Formation de l’infamie à −5 % pour chacune.
