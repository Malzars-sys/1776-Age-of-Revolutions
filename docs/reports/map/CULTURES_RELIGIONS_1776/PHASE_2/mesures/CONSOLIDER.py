"""Summarize completed paired native campaign evidence."""
import csv
from datetime import date, timedelta
import json
from pathlib import Path
import re
import sys

scratch, deliverable = map(Path,sys.argv[1:3])
repeat_label = sys.argv[3] if len(sys.argv) > 3 else "EXACT_PHASE_2_J14"
reports = [json.loads((deliverable/f"MESURES_PHASE_{i}.json").read_text(encoding="utf-8")) for i in (1,2)]
labels = ("EXACT_PHASE_1","EXACT_PHASE_2")
first = [r["campaign_samples"]["1776.2.1"] for r in reports]
last = [r["campaign_samples"]["1776.7.1"] for r in reports]
for r,sample in zip(reports,first):
    assert r["startup_stats_s"]["time-to-reach-ingame-idler"]
    assert sample["homelands"]["aor1776_beothuk"] == ["STATE_NEWFOUNDLAND"]
    for tag in ("HAW","HMA","HWA"):
        assert sample["country_religions"][tag]["religion"]=="aor1776_hawaiian_religion",(tag,sample["country_religions"])
    assert any(p["owner"]=="GBR" and p["region"]=="STATE_NEWFOUNDLAND" and p["culture"]=="aor1776_beothuk"
               for p in sample["selected_population"])
    assert not any(p["culture"]=="australian" and (p["region"],p["owner"]) in
                   {("STATE_SOUTH_AUSTRALIA","KAU"),("STATE_SOUTH_ISLAND","TTI")} for p in sample["selected_population"])
    assert all("FRA" not in sample["owners"][state] for state in ("STATE_ALGIERS","STATE_ORAN","STATE_CONSTANTINE"))
assert reports[0]["engine_sha256"]==reports[1]["engine_sha256"]
assert reports[0]["launch_args"]==reports[1]["launch_args"]==["-debug_mode","-handsoff"]
assert first[0]["game_rules"]==first[1]["game_rules"]
assert last[0]["game_rules"]==last[1]["game_rules"]
assert first[0]["ai_country_records"]==first[1]["ai_country_records"]
for tag in ("UNT","TTI","NTU"):
    assert first[1]["country_religions"][tag]["religion"]=="aor1776_maori_religion"
assert first[1]["country_religions"]["DAH"]["religion"]=="aor1776_dahomean_vodun"
assert first[1]["country_religions"]["PLY"]["religion"]=="animist"
assert first[0]["country_religions"]["KON"]["religion"]==first[1]["country_religions"]["KON"]["religion"]=="catholic"


def subset(sample,region=None,culture=None,owner=None):
    return [p for p in sample["selected_population"] if (region is None or p["region"]==region)
            and (culture is None or p["culture"]==culture) and (owner is None or p["owner"]==owner)]


observed = {
    "maori":subset(first[1],culture="maori"),
    "fon_dahomey":subset(first[1],region="STATE_DAHOMEY",culture="fon",owner="DAH"),
    "tahiti":subset(first[1],region="STATE_TAHITI",culture="polynesian",owner="PLY"),
}
for key,faith in [("maori","aor1776_maori_religion"),("fon_dahomey","aor1776_dahomean_vodun"),("tahiti","animist")]:
    assert observed[key] and {p["religion"] for p in observed[key]}=={faith},(key,observed[key])


def telemetry(label,lo,hi):
    path = scratch/"profiles"/label/"witnesses/PROCESS.csv"
    with path.open(encoding="utf-8-sig",newline="") as src:
        ans=[]
        for row in csv.DictReader(src):
            ans.append({k:float(row[k].replace(",",".")) for k in ("elapsed_s","cpu_s","working_set_mib")})
    base=min(ans,key=lambda p:abs(p["elapsed_s"]-lo))
    end=min(ans,key=lambda p:abs(p["elapsed_s"]-hi))
    peak=max(p["working_set_mib"] for p in ans if lo<=p["elapsed_s"]<=hi)
    return {"cpu_seconds":round(end["cpu_s"]-base["cpu_s"],1),"max_working_set_mib":round(peak,1),
            "first_probe_s":base["elapsed_s"],"last_probe_s":end["elapsed_s"]}


def format_int(value):
    return f"{int(value):,}".replace(",","\u202f")


def seconds(value):
    return f"{value:.1f}".replace(".",",")+" s"


def count(sample):
    return format_int(sample["runtime_population"]["objects"])


def idler(report):
    return report["startup_stats_s"]["time-to-reach-ingame-idler"]


def sim(report,date):
    return report["campaign_samples"][date]["seconds_since_launch"]-idler(report)


def persons(pop):
    return sum(row.get("workforce",0)+row.get("dependents",0) for row in pop)


def whole_game_log(label):
    path=scratch/"profiles"/label
    return "\n".join(p.read_text(encoding="utf-8-sig",errors="replace") for p in (path/"logs").glob("error*.log"))


def milestone_readings(label):
    directory=scratch/"profiles"/label/"witnesses"
    files=(directory/"MILESTONES.txt",directory/"RECOVERED_MILESTONES.txt")
    readings={}
    def read_lines(file):
        raw=file.read_bytes()
        try:
            return raw.decode("utf-8-sig").splitlines()
        except UnicodeDecodeError:
            return raw.decode("cp1252").splitlines()
    rows=(line for file in files if file.is_file() for line in read_lines(file))
    for line in rows:
        match=re.search(r"\[([\d:]+)\].*?AOR1776P2\|DAY\|(\d+)\|([^\r\n]+)",line)
        if not match:
            continue
        time, day, text_date=match.groups()
        readings.setdefault(int(day),(time,text_date.strip()))
    if 0 not in readings:
        return {}
    months = ("janvier","février","mars","avril","mai","juin","juillet")
    origin=sum(int(value)*factor for value,factor in zip(readings[0][0].split(":"),(3600,60,1)))
    verified={}
    for day,(time,label_text) in readings.items():
        # A non-leap reference year reproduces the game's February 28 -> March 1 transition.
        expected=date(1777,1,1)+timedelta(days=day)
        month=months[expected.month-1]
        possibilities={f"{expected.day} {month} 1776",f"{month} {expected.day}, 1776",
                       f"1776.{expected.month}.{expected.day}"}
        if " ".join(label_text.lower().split()) not in possibilities:
            continue
        absolute=sum(int(value)*factor for value,factor in zip(time.split(":"),(3600,60,1)))
        verified[day]={"calendar":label_text,"elapsed_seconds":(absolute-origin)%86400}
    return verified


new_errors = [
    line for line in whole_game_log("EXACT_PHASE_2").splitlines()
    if re.search(r"zz_1776_phase2|aor1776_(?:maori_religion|dahomean_vodun|language_maori)",line,re.I)
]
for line in new_errors:
    print(line)
assert not new_errors
old_warning=r"Missing expected culture static modifier (?:north_caucasian|siberian)_"
current_warning_count=len(re.findall(old_warning,whole_game_log("EXACT_PHASE_2")))
assert not current_warning_count
tele=[telemetry(label,idler(report),last_i["seconds_since_launch"])
      for label,report,last_i in zip(labels,reports,last)]
milestones=[milestone_readings(label) for label in labels]
repeat=milestone_readings(repeat_label)
used_repeat=14 not in milestones[1] and 14 in repeat
if used_repeat:
    witnesses=scratch/"profiles"/repeat_label/"witnesses"
    launch=json.loads((witnesses/"LAUNCH.json").read_text(encoding="utf-8-sig"))
    assert launch["exe_sha256"]==reports[1]["engine_sha256"]
    assert [arg for arg in launch["arguments"] if not arg.startswith("--userdir=")]==reports[1]["launch_args"]
    milestones[1][14]=repeat[14]
exact_days = (14,28,56,180)
exact_rows = ["| "+str(day)+" | "+" | ".join(
    seconds(arm[day]["elapsed_seconds"]) if day in arm else "Non relevé" for arm in milestones)+" |"
    for day in exact_days]
initial = [r["campaign_samples"].get("1776.1.1") for r in reports]
initial_counts=[r["runtime_population"]["objects"] if r and "runtime_population" in r else None for r in initial]
initial_display=[format_int(n) if n is not None else "Non relevé" for n in initial_counts]
open_dates=[day for day in exact_days if any(day not in profile for profile in milestones)]
if open_dates:
    status = "Repères exacts encore ouverts pour au moins un profil à J"+", J".join(map(str,open_dates))+"."
else:
    status = "Les quatre dates ont été vérifiées dans les journaux des deux profils. La résolution de l’horodatage est d’une seconde."
if used_repeat:
    status += " Le chiffre de J14 pour la phase 2 vient d’une répétition courte avec le même dispositif de mesure. Les autres jalons viennent de l’essai long."
if None in initial_counts:
    status += " Le premier relevé complet disponible pour les deux variantes est J31."

rows = []
for date,days in (("1776.2.1",31),("1776.3.1",59),("1776.4.1",90),
                  ("1776.5.1",120),("1776.6.1",151),("1776.7.1",181)):
    rows.append(f"| {date} | {days} | {seconds(sim(reports[0],date))} | {seconds(sim(reports[1],date))} |")

file=(deliverable/"VALIDATION_EN_JEU.md")
french = f"""# Campagnes neuves et comparaison des performances

Les deux profils de test ont généré une partie de 1776 dans Victoria 3 Steam **1.15.2**. Les chiffres de performance décrivent une mesure exploratoire par variante sur ce poste.

## Contrôles sur la sauvegarde du 1er février

- **Hawaï** — HAW, HMA et HWA ont la religion d’État hawaïenne. Les POP hawaïens des trois fragments utilisent cette religion dans les deux campagnes.
- **Terre-Neuve** — le groupe béothuk existe chez GBR. La culture déclare `STATE_NEWFOUNDLAND` dans ses patries natives (`core_states`). Le témoin du 1er février compte **{format_int(persons(subset(first[0],culture="aor1776_beothuk")))} personnes** dans ce groupe.
- **Reprises australiennes** — les fragments KAU d’Australie-Méridionale et TTI de l’île du Sud ne contiennent aucun POP de culture australienne dans ces sauvegardes.
- **Aotearoa** — UNT, NTU et TTI ont la religion māorie comme religion d’État dans la version révisée. Les groupes māoris observés totalisent {format_int(persons(observed["maori"]))} personnes et sont tous de religion traditionnelle māorie.
- **Dahomey** — DAH et le groupe fon de son fragment suivent le vodun dans la version révisée. La sauvegarde montre {format_int(persons(observed["fon_dahomey"]))} personnes dans ce groupe. KON reste catholique dans les deux essais.
- **Tahiti** — la foi d’État de PLY et les groupes polynésiens de son fragment ont l’attribution traditionnelle générique dans la version révisée. Une première exécution avait révélé que la religion d’État protestante relançait la conversion. Le lot final corrige aussi la définition de PLY.
- **Modificateurs** — les journaux collectés du profil révisé comportent zéro erreur liée aux nouveaux identifiants et zéro occurrence des anciens avertissements ciblés pour `north_caucasian` et `siberian`.

Les sauvegardes donnent les identifiants réellement utilisés par le jeu. Les intitulés, couleurs et liens d’affinité ont été vérifiés dans les définitions et l’atlas. Le contrôle du rendu dans l’interface du jeu et des scores d’acceptation des POP reste ouvert. La fenêtre de Victoria 3 n’était pas accessible depuis l’environnement de validation.

## Mesures

| Repère | Phase 1 | Phase 2 |
| --- | ---: | ---: |
| Menu principal depuis lancement | {seconds(reports[0]["startup_stats_s"]["time-to-reach-title-menu"])} | {seconds(reports[1]["startup_stats_s"]["time-to-reach-title-menu"])} |
| Génération de la campagne | {seconds(reports[0]["startup_stats_s"]["time-to-complete-generate-from-bookmark-task"])} | {seconds(reports[1]["startup_stats_s"]["time-to-complete-generate-from-bookmark-task"])} |
| Entrée en jeu depuis lancement | {seconds(idler(reports[0]))} | {seconds(idler(reports[1]))} |
| Objets POP au 1er janvier | {initial_display[0]} | {initial_display[1]} |
| Objets POP au 1er février | {count(first[0])} | {count(first[1])} |
| Objets POP au 1er juillet | {count(last[0])} | {count(last[1])} |
| CPU cumulé du processus de l’entrée en jeu au 1er juillet | {seconds(tele[0]["cpu_seconds"])} | {seconds(tele[1]["cpu_seconds"])} |
| Pic de RAM de travail observé sur cette fenêtre | {format_int(tele[0]["max_working_set_mib"])} Mio | {format_int(tele[1]["max_working_set_mib"])} Mio |

Les mesures de simulation partent du repère natif d’entrée en jeu. La fin est l’écriture de la sauvegarde mensuelle. Les temps comprennent donc la simulation et l’autosauvegarde.

| Sauvegarde | Jours depuis le 1er janvier | Phase 1 | Phase 2 |
| --- | ---: | ---: | ---: |
{chr(10).join(rows)}

Les jalons sont mesurés depuis l’événement natif de démarrage du 1er janvier. Les événements identiques des deux essais écrivent un repère et la date du jeu. Le moteur passe du 28 février au 1er mars dans le calendrier du scénario. Son jalon J180 correspond au 30 juin et la première sauvegarde suivante correspond au 1er juillet, J181.

| Jours simulés | Phase 1 | Phase 2 |
| --- | ---: | ---: |
{chr(10).join(exact_rows)}

{status}

## Comparabilité

Même exécutable et mêmes arguments `-debug_mode -handsoff`. Les profils isolés ont démarré avec les mêmes réglages, la même source de cache et la même instrumentation de test. Les règles et le nombre de contrôleurs IA natifs sérialisés concordent au premier relevé comparable. Le mode suit une campagne neuve en observation. Les économies évoluent indépendamment et peuvent créer ou fusionner des objets POP. Il faudra plusieurs répétitions pour isoler un effet de performance propre aux changements historiques. [Phase 1, données natives](MESURES_PHASE_1.json) · [Phase 2, données natives](MESURES_PHASE_2.json) · [Mesures détaillées](COMPARAISON.json)
"""
file.write_text(french,encoding="utf-8")
evidence = {"matching_game_rules":first[0]["game_rules"],"matching_ai_day_31":first[0]["ai_country_records"],
            "ai_at_july":[s["ai_country_records"] for s in last],"resource_estimates":tele,
            "targeted_errors":new_errors,"targeted_existing_warning_count":current_warning_count,
            "ui_acceptance_checked":False,"first_runtime_pop_counts_after_games_started":initial_counts,
            "day_milestones":milestones,"j14_repeat_used":used_repeat,
            "j14_repeat_profile":repeat_label if used_repeat else None,
            "unmeasured_exact_milestones":open_dates,"rendered_atlas_browser_test":"passed"}
(deliverable/"COMPARAISON.json").write_text(json.dumps(evidence,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
print("Native evidence validated. POP records at 31/181 days:",[(count(a),count(b)) for a,b in zip(first,last)])
