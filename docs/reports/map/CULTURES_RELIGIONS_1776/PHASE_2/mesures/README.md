# Reproduire les jalons du moteur

Les outils préparent des campagnes d’observation sur l’exécutable Steam 1.15.2. Ils prennent deux répertoires de mod complets. Le témoin doit contenir les quatorze fichiers vérifiés de la phase 1. Le candidat est la copie de la phase 2. Prendre comme graine un profil de test isolé du même exécutable avec ses réglages et son cache.

1. Exécuter `PREPARER.py <dossier-test> <mod-phase-1> <mod-phase-2> <jeu-Steam/game> <profil-graine>`. Il crée deux profils neufs et un petit mod de mesure. Celui-ci journalise le 1er janvier et quatre événements différés. Une action d’interface tente une sauvegarde initiale au format texte.
2. Recopier le même cache de shaders dans chacun des profils. Copier `LANCER.ps1` dans `<dossier-test>/runner/` et démarrer `OBSERVER.py <dossier-test>/profiles` avant le premier essai. L’observateur relève les lignes dans les anciens journaux lorsqu’ils sont encore présents.
3. Lancer chaque profil séparément, avec `-Profile <profil> -MaxMinutes 20 -DebugMode -HandsOff`. Le script s’arrête après avoir copié la sauvegarde du 1er juillet 1776. Les sorties sont confinées aux profils préparés.
4. Utiliser [LIRE_SAUVEGARDE.py](../LIRE_SAUVEGARDE.py) pour extraire les identifiants et nombres d’objets. Lire les chronomètres de campagne dans les journaux de chaque profil, et comparer le jour exact à l’événement du 1er janvier. Vérifier les règles et les contrôleurs IA dans les métadonnées avant de comparer les temps.
5. Pour répéter J14, préparer un nouveau profil à partir des mêmes réglages et du même cache. Ajouter `-StopAtDay14` au lancement. Le script conserve les repères J0 et J14 et s’arrête au second.
6. Exécuter [CONSOLIDER.py](CONSOLIDER.py) avec le dossier de test et le dossier de rapport en arguments. Le troisième argument facultatif désigne le nom du profil de répétition J14.

La répétition de la phase 2 a enregistré deux repères séparés de 61 secondes. [Trace native de la répétition J14](J14_PHASE_2.txt)

Le calendrier natif du scénario passe directement du 28 février au 1er mars. Le délai de 180 jours part du 1er janvier et arrive au 30 juin. Les lignes de mesure viennent du moteur et les temps sont relevés sur l’horloge du même poste. [Exemple de chronologie native du même scénario](../../../../performance/INITIAL_SIMULATION_ISSUE56_2026_11_17/runtime/MAIN2_20261117T022325277Z/GAME_DATES.json)

Le moteur a signalé l’absence du champ `id` dans les métadonnées de l’outil de mesure local. Il a ensuite monté ce dossier et chargé les quatre événements dans les deux modèles. Les mesures s’appuient sur les dates effectivement enregistrées. [Validation et résultats](../VALIDATION_EN_JEU.md)
