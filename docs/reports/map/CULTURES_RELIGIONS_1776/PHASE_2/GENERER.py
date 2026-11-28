"""Regenerate the Phase 2 atlas and tables from the Phase 1 snapshot and AUDIT.py."""
import argparse
from collections import Counter, defaultdict
import csv
import json
from pathlib import Path
import re

PHASE_ONE = Path(__file__).resolve().parent.parent
EMBED = re.compile(r'(<script id="dataset" type="application/json">)(.*?)(</script>)', re.S)
LAYERS = {
    "language": "Langue principale",
    "language_group": "Groupe linguistique principal",
    "cultural_heritage": "Héritage culturel principal",
    "religious_heritage": "Héritage religieux principal",
    "religious_group": "Groupe religieux principal",
    "state_faith": "Religion d’État majoritaire par population",
}
LABELS = {
    "aor1776_language_maori": "Māori",
    "aor1776_language_hawaiian": "Hawaïen",
    "language_polynesian": "Polynésien",
    "aor1776_language_group_polynesian": "Langues polynésiennes",
    "aor1776_heritage_group_polynesian_religions": "Traditions religieuses polynésiennes",
    "aor1776_heritage_group_gbe_religions": "Traditions religieuses gbe",
    "aor1776_heritage_maori_religion": "Tradition religieuse māorie",
    "aor1776_heritage_hawaiian_religion": "Tradition religieuse hawaïenne",
    "aor1776_heritage_dahomean_vodun": "Tradition vodun du Dahomey",
}
ANOMALIES = {
    "STATE_TAHITI": "121 personnes réattribuées et religion d’État révisée. Le groupe français de 301 personnes reste à dater.",
    "STATE_NORTH_ISLAND": "Religion et langue māories révisées. Effectifs repris du scénario.",
    "STATE_SOUTH_ISLAND": "Religion et langue māories révisées. Effectifs repris du scénario.",
    "STATE_DAHOMEY": "Le vodun représente le groupe fon modélisé dans le fragment DAH. Les proportions historiques restent inconnues.",
    "STATE_EASTERN_HIMALAYAS": "Attribution institutionnelle du Bhoutan à affiner par l’analyse des sources et des communautés.",
    "STATE_NEWFOUNDLAND": "La répartition des populations entre île, Labrador et pêche saisonnière reste à préciser.",
    "STATE_ALGIERS": "Fragments français hérités de 1836 à recadrer.",
    "STATE_ORAN": "Fragments français hérités de 1836 et situation d’Oran espagnole à instruire.",
    "STATE_CONSTANTINE": "Fragments français hérités de 1836 à recadrer.",
}


def table(path, header, rows):
    with path.open("w", encoding="utf-8", newline="") as out:
        writer = csv.writer(out, delimiter="\t", lineterminator="\n")
        writer.writerow(header)
        writer.writerows(rows)


def read_population(path):
    with path.open(encoding="utf-8-sig", newline="") as src:
        for row in csv.DictReader(src, delimiter="\t"):
            row["effectif"] = int(row["effectif"])
            yield row


def morph(data):
    records = {
        "language": ("culture","cultures","language"),
        "language_group": ("culture","cultures","language_group"),
        "cultural_heritage": ("culture","cultures","heritage"),
        "religious_heritage": ("religion","religions","heritage"),
        "religious_group": ("religion","religions","group"),
    }
    for layer,(population,definitions,attribute) in records.items():
        data[layer] = {}
        for state in data["states"].values():
            groups = Counter()
            for key, persons in state[population]:
                item = data[definitions][key].get(attribute)
                if item:
                    groups[item] += persons
                    label = LABELS.get(item,item.replace("_"," ").capitalize())
                    data[layer][item] = {"fr":label,"used":True}
            state[layer] = groups.most_common()


def current(data, previous):
    counts = defaultdict(lambda: (Counter(),Counter(),Counter()))
    for p in data["pops"]:
        groups = counts[p["state"]]
        groups[0][p["culture"]] += p["size"]
        groups[1][p["religion"]] += p["size"]
        groups[2][data["cultures"][p["culture"]]["heritage_group"]] += p["size"]
    homelands = defaultdict(set)
    owners = defaultdict(set)
    for row in data["homelands"]:
        if row["action"] == "add_homeland":
            homelands[row["state"]].add(row["culture"])
    for state, tag in data["owners"]:
        owners[state].add(tag)
    history = {p["country"]:p["value"].removeprefix("rel:") for p in data["country_history"]
               if p["action"] == "set_state_religion" and not p["conditional"]}
    countries = {}
    for tag, c in data["countries"].items():
        default = data["cultures"].get(next(iter(c["cultures"]),""),{}).get("religion")
        countries[tag] = {"fr":c["fr"],"religion":history.get(tag,c["declared_religion"] or default)}
    state_faith = defaultdict(Counter)
    for pop in data["pops"]:
        state, tag = pop["state"], pop["owner"]
        faith = countries.get(tag,{}).get("religion")
        if tag in owners[state] and faith in data["religions"]:
            state_faith[state][faith] += pop["size"]
    states = {}
    for state, old in previous["states"].items():
        culture,religion,heritage = counts[state]
        states[state] = {
            "fr":data["states"][state]["fr"],"total":sum(culture.values()),
            "culture":culture.most_common(),"religion":religion.most_common(),
            "heritage":heritage.most_common(),"homeland":sorted(homelands[state]),
            "owners":sorted(tag for tag in owners[state] if tag in countries),
            "state_faith":state_faith[state].most_common(),
            "anomaly":ANOMALIES.get(state,""),
        }
    assert set(counts) <= set(states), "New populated states require rebuilding the geographic mask."
    return {"states":states,"cultures":data["cultures"],"religions":data["religions"],"groups":previous["groups"],
            "state_faith":data["religions"],
            "countries":countries}


def rewrite(html, payload):
    assert html.count('<option value="after">') == 1
    html = html.replace('<option value="after">1776 · après correction</option>',
                        '<option value="current">1776 · phase 2</option><option value="after">1776 · phase 1</option>')
    html = html.replace('<option value="homeland">',
        "".join(f'<option value="{key}">{title}</option>' for key,title in LAYERS.items())+'<option value="homeland">')
    html = html.replace('<div id="identity" class="identity"></div>',
        '<p id="delta"></p><p id="owners"></p><p id="anomaly"></p><div id="identity" class="identity"></div>')
    html = html.replace('function category(mode){return mode===',
        'function category(mode){if(Object.hasOwn(phase(),mode)) return mode; return mode===')
    html = html.replace('period.addEventListener("change",()=>{filterOptions();stateOptions();draw();});',
        '''function updateStateFaith(){
  const option=[...layer.options].find(item=>item.value==="state_faith");
  option.disabled=!phase().state_faith;
  if(option.disabled&&layer.value==="state_faith") layer.value="religion";
}
period.addEventListener("change",()=>{updateStateFaith();filterOptions();stateOptions();draw();});''')
    html = html.replace('const isReligion=mode==="religion";',
        'const isReligion=["religion","religious_heritage","religious_group","state_faith"].includes(mode);').replace(
        'const explicit=mode==="culture"||mode==="homeland"||isReligion;',
        'const explicit=mode==="culture"||mode==="homeland"||mode==="religion"||mode==="state_faith";').replace(
        '||(isReligion?state.religion:state.culture)[0]?.[0];',
        '||(isReligion?(mode==="state_faith"?state.state_faith:state.religion):state.culture)[0]?.[0];')
    html = html.replace('  showAffinities(state);', '''  showAffinities(state);
  const base=data.scenarios.after.states[selected];
  const change=base?state.total-base.total:null;
  el("delta").textContent=period.value==="after"||change===null?"":"Écart avec la phase 1 · "+format.format(change);
  const owners=(state.owners||[]).map(tag=>{
    const entry=phase().countries[tag];
    return entry.fr+" ("+tag+") · "+(entry.religion?label("religion",entry.religion):"religion inconnue");
  });
  el("owners").textContent=owners.join(" / ");
  el("anomaly").textContent=state.anomaly||"";
''')
    html = html.replace('1776 · avant correction','1776 · original').replace(
        'Le sélecteur d\'État couvre aussi les îles trop petites pour la carte.',
        'Le sélecteur d\'État couvre aussi les îles trop petites pour la carte. La couche des religions d’État pondère par les effectifs des fragments propriétaires en phase 2.')
    result, count = EMBED.subn(lambda m:m[1]+json.dumps(payload,ensure_ascii=False,separators=(",",":")).replace("<","\\u003c")+m[3],html)
    assert count == 1
    assert 'value="current"' in result and 'function category(mode){if(' in result and 'id="owners"' in result
    return result


def export(output, data, before_rows, payload):
    countries = payload["scenarios"]["current"]["countries"]
    old = payload["scenarios"]["after"]
    new = payload["scenarios"]["current"]
    by_culture = Counter()
    by_religion = Counter()
    old_culture = Counter()
    old_religion = Counter()
    for row in before_rows:
        old_culture[row["culture"]] += row["effectif"]
        old_religion[row["religion"]] += row["effectif"]
    for row in data["pops"]:
        by_culture[row["culture"]] += row["size"]
        by_religion[row["religion"]] += row["size"]
    table(output/"CULTURES.tsv", ("culture","fr","en","héritage","groupe_héritage","langue","groupe_langue",
          "traditions","religion_par_défaut","phase_1","phase_2","fournisseur"),
          ([k,c["fr"],c["en"],c["heritage"],c["heritage_group"],c["language"],c["language_group"],
            ", ".join(c["traditions"]),c["religion"],old_culture[k],by_culture[k],c["source"]]
           for k,c in sorted(data["cultures"].items())))
    table(output/"RELIGIONS.tsv", ("religion","fr","en","héritage","groupe","phase_1","phase_2",
           "états_peuplés","pays_religion_d_État_paramétrée_ou_déduite","fournisseur"),
          ([k,c["fr"],c["en"],c["heritage"],c["group"],old_religion[k],by_religion[k],
            ", ".join(s for s,entry in new["states"].items() if k in dict(entry["religion"])),
            ", ".join(t for t,i in sorted(countries.items()) if i["religion"]==k),c["source"]]
           for k,c in sorted(data["religions"].items())))
    table(output/"AFFINITES.tsv", ("catégorie","identifiant","type","groupe","fournisseur"),
          ([kind,key,entry["type"],entry.get("group"),entry["source"]]
           for kind in ("traits","groups") for key,entry in sorted(data[kind].items())))
    table(output/"IMPLANTATIONS.tsv", ("scénario","état","pays","culture","religion","effectif","source","ligne"),
          ([label,state,tag,culture,religion,size,source,line] for label,rows in (
               ("phase 1",([p["etat"],p["TAG"],p["culture"],p["religion"],p["effectif"],p["source"],p["ligne"]]
                           for p in before_rows)),
               ("phase 2",([p["state"],p["owner"],p["culture"],p["religion"],p["size"],p["source"],p["line"]]
                           for p in data["pops"])))
           for state,tag,culture,religion,size,source,line in rows))
    animist = []
    for state,item in old["states"].items():
        before = dict(item["religion"]).get("animist",0)
        after = dict(new["states"][state]["religion"]).get("animist",0)
        if before or after:
            animist.append([state,", ".join(data["states"][state]["regions"]),before,after,after-before,new["states"][state]["total"]])
    table(output/"ANIMISTE_PAR_ETAT.tsv",("état","région","phase_1","phase_2","variation","population_phase_2"),animist)
    table(output/"ETATS_ET_RELIGIONS.tsv",("état","TAG","pays","religion_scriptée_ou_déduite"),
          ([state,tag,countries[tag]["fr"],countries[tag]["religion"]]
           for state,i in new["states"].items() for tag in i["owners"]))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("audit",type=Path,help="mod.json generated by Phase 1 AUDIT.py against the current repository")
    parser.add_argument("output",type=Path)
    args = parser.parse_args()
    html = (PHASE_ONE/"ATLAS.html").read_text(encoding="utf-8")
    payload = json.loads(EMBED.search(html)[2])
    data = json.loads(args.audit.read_text(encoding="utf-8"))
    assert not data["errors"], data["errors"]
    payload["scenarios"]["current"] = current(data,payload["scenarios"]["after"])
    for scenario in payload["scenarios"].values():
        morph(scenario)
    args.output.mkdir(parents=True,exist_ok=True)
    (args.output/"ATLAS.html").write_text(rewrite(html,payload),encoding="utf-8")
    previous = [r for r in read_population(PHASE_ONE/"IMPLANTATIONS.tsv") if r["scenario"]=="1776 après"]
    export(args.output,data,previous,payload)
    print("Four atlas scenarios. Updated classification, cultural and religious populations, and state religions.")


if __name__ == "__main__":
    main()
