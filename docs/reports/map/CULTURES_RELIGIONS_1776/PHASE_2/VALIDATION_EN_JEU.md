# Campagnes neuves et comparaison des performances

Les deux profils de test ont généré une partie de 1776 dans Victoria 3 Steam **1.15.2**. Les chiffres de performance décrivent une mesure exploratoire par variante sur ce poste.

## Contrôles sur la sauvegarde du 1er février

- **Hawaï** — HAW, HMA et HWA ont la religion d’État hawaïenne. Les POP hawaïens des trois fragments utilisent cette religion dans les deux campagnes.
- **Terre-Neuve** — le groupe béothuk existe chez GBR. La culture déclare `STATE_NEWFOUNDLAND` dans ses patries natives (`core_states`). Le témoin du 1er février compte **300 personnes** dans ce groupe.
- **Reprises australiennes** — les fragments KAU d’Australie-Méridionale et TTI de l’île du Sud ne contiennent aucun POP de culture australienne dans ces sauvegardes.
- **Aotearoa** — UNT, NTU et TTI ont la religion māorie comme religion d’État dans la version révisée. Les groupes māoris observés totalisent 163 429 personnes et sont tous de religion traditionnelle māorie.
- **Dahomey** — DAH et le groupe fon de son fragment suivent le vodun dans la version révisée. La sauvegarde montre 271 119 personnes dans ce groupe. KON reste catholique dans les deux essais.
- **Tahiti** — la foi d’État de PLY et les groupes polynésiens de son fragment ont l’attribution traditionnelle générique dans la version révisée. Une première exécution avait révélé que la religion d’État protestante relançait la conversion. Le lot final corrige aussi la définition de PLY.
- **Modificateurs** — les journaux collectés du profil révisé comportent zéro erreur liée aux nouveaux identifiants et zéro occurrence des anciens avertissements ciblés pour `north_caucasian` et `siberian`.

Les sauvegardes donnent les identifiants réellement utilisés par le jeu. Les intitulés, couleurs et liens d’affinité ont été vérifiés dans les définitions et l’atlas. Le contrôle du rendu dans l’interface du jeu et des scores d’acceptation des POP reste ouvert. La fenêtre de Victoria 3 n’était pas accessible depuis l’environnement de validation.

## Mesures

| Repère | Phase 1 | Phase 2 |
| --- | ---: | ---: |
| Menu principal depuis lancement | 243,5 s | 301,6 s |
| Génération de la campagne | 31,6 s | 29,4 s |
| Entrée en jeu depuis lancement | 280,6 s | 336,2 s |
| Objets POP au 1er janvier | Non relevé | Non relevé |
| Objets POP au 1er février | 20 853 | 20 899 |
| Objets POP au 1er juillet | 26 121 | 26 176 |
| CPU cumulé du processus de l’entrée en jeu au 1er juillet | 1168,9 s | 1156,6 s |
| Pic de RAM de travail observé sur cette fenêtre | 12 902 Mio | 12 498 Mio |

Les mesures de simulation partent du repère natif d’entrée en jeu. La fin est l’écriture de la sauvegarde mensuelle. Les temps comprennent donc la simulation et l’autosauvegarde.

| Sauvegarde | Jours depuis le 1er janvier | Phase 1 | Phase 2 |
| --- | ---: | ---: | ---: |
| 1776.2.1 | 31 | 156,7 s | 145,0 s |
| 1776.3.1 | 59 | 217,5 s | 202,9 s |
| 1776.4.1 | 90 | 256,9 s | 243,0 s |
| 1776.5.1 | 120 | 284,1 s | 273,7 s |
| 1776.6.1 | 151 | 311,0 s | 301,5 s |
| 1776.7.1 | 181 | 336,0 s | 327,8 s |

Les jalons sont mesurés depuis l’événement natif de démarrage du 1er janvier. Les événements identiques des deux essais écrivent un repère et la date du jeu. Le moteur passe du 28 février au 1er mars dans le calendrier du scénario. Son jalon J180 correspond au 30 juin et la première sauvegarde suivante correspond au 1er juillet, J181.

| Jours simulés | Phase 1 | Phase 2 |
| --- | ---: | ---: |
| 14 | 67,0 s | 61,0 s |
| 28 | 106,0 s | 100,0 s |
| 56 | 168,0 s | 162,0 s |
| 180 | 292,0 s | 290,0 s |

Les quatre dates ont été vérifiées dans les journaux des deux profils. La résolution de l’horodatage est d’une seconde. Le chiffre de J14 pour la phase 2 vient d’une répétition courte avec le même dispositif de mesure. Les autres jalons viennent de l’essai long. Le premier relevé complet disponible pour les deux variantes est J31.

## Comparabilité

Même exécutable et mêmes arguments `-debug_mode -handsoff`. Les profils isolés ont démarré avec les mêmes réglages, la même source de cache et la même instrumentation de test. Les règles et le nombre de contrôleurs IA natifs sérialisés concordent au premier relevé comparable. Le mode suit une campagne neuve en observation. Les économies évoluent indépendamment et peuvent créer ou fusionner des objets POP. Il faudra plusieurs répétitions pour isoler un effet de performance propre aux changements historiques. [Phase 1, données natives](MESURES_PHASE_1.json) · [Phase 2, données natives](MESURES_PHASE_2.json) · [Mesures détaillées](COMPARAISON.json)
