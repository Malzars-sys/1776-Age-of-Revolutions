"""Refresh the final 1776 culture and religion atlas from paired audit files."""
import argparse
from collections import Counter
import importlib.util
import json
from pathlib import Path
import re

HERE = Path(__file__).resolve().parent
PHASE5 = HERE.parent / "PHASE_5"
spec = importlib.util.spec_from_file_location("phase5_atlas", PHASE5 / "GENERER.py")
p5 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(p5)
p4, p2, p3 = p5.p4, p5.p2, p5.p3

FILTERS = {
    "p6": "Toutes les révisions 5 → 6",
    "p6_culture": "Nouvelles cultures",
    "p6_religion": "Nouvelles religions des POP",
    "p6_country": "Religions d’État modifiées",
    "p6_homelands": "Patries ajoutées ou retirées",
}
FACETS = dict(p6_culture="new_culture", p6_religion="new_religion",
              p6_country="state_religion", p6_homelands="homelands")


def render(template, dataset):
    replace = p3.replace
    template = replace(template, '<option value="phase5" selected>1776 · phase 5</option>',
                       '<option value="phase6" selected>1776 · phase 6</option><option value="phase5">1776 · phase 5</option>')
    option = '<option value="p5">Toutes les révisions 4 → 5</option>'
    new_options = "".join(f'<option value="{key}">{title}</option>' for key, title in FILTERS.items())
    template = replace(template, option, new_options + option)
    template = replace(template, '  const filter=changeMode.value;', '''  const filter=changeMode.value;
  if (filter==="p6") return Object.hasOwn(data.changes6,key);
  if (Object.hasOwn(data.filters6,filter)) return data.changes6[key]?.facets.includes(data.facets6[filter])??false;''')
    template = replace(template, '  if(Object.hasOwn(data.filters5,changeMode.value)) period.value="phase5";',
                       '''  if(Object.hasOwn(data.filters5,changeMode.value)) period.value="phase5";
  if(Object.hasOwn(data.filters6,changeMode.value)) period.value="phase6";''')
    template = replace(template, '''  const oldComparison=changeMode.value==="delta"||period.value==="current"||
    (period.value==="phase3"&&!Object.hasOwn(data.filters4,changeMode.value));
  const phase5=period.value==="phase5"&&!oldComparison&&!Object.hasOwn(data.filters4,changeMode.value);
  if (!["current","phase3","phase4","phase5"].includes(period.value)) return;
  const delta=(phase5?data.changes5:oldComparison?data.changes:data.changes4)[selected];''',
                       '''  const comparisons={
    current:["current","phase3",data.changes,{},"Phase 2 → phase 3"],
    phase3:["current","phase3",data.changes,{},"Phase 2 → phase 3"],
    phase4:["phase3","phase4",data.changes4,data.names4,"Phase 3 → phase 4"],
    phase5:["phase4","phase5",data.changes5,data.names5,"Phase 4 → phase 5"],
    phase6:["phase5","phase6",data.changes6,data.names6,"Phase 5 → phase 6"]
  };
  const comparison=comparisons[period.value];
  if (!comparison) return;
  const [left,right,changes,names,title]=comparison;
  const delta=changes[selected];''')
    template = replace(template, '  heading.textContent=phase5?"Phase 4 → phase 5":oldComparison?"Phase 2 → phase 3":"Phase 3 → phase 4";',
                       '  heading.textContent=title;')
    template = replace(template, '  const now=data.scenarios[phase5?"phase5":oldComparison?"phase3":"phase4"];',
                       '  const now=data.scenarios[right];')
    template = replace(template, '  const previous=data.scenarios[phase5?"phase4":oldComparison?"current":"phase3"];',
                       '  const previous=data.scenarios[left];')
    template = replace(template, '    const names=(phase5?data.names5:data.names4)[code];\n    makeLine("Libellé · "+names.old[0]+" → "+names.new[0]);',
                       '    const labelChange=names[code];\n    makeLine("Libellé · "+labelChange.old[0]+" → "+labelChange.new[0]);')
    result, count = p2.EMBED.subn(
        lambda m: m[1]+json.dumps(dataset, ensure_ascii=False, separators=(",",":")).replace("<","\\u003c")+m[3],
        template)
    assert count == 1
    return result


def exports(out, before, after, previous, current, changes):
    table = p2.table
    for category, field, properties in (
        ("cultures","culture",("heritage","heritage_group","language","language_group","religion")),
        ("religions","religion",("heritage","group","icon")),
    ):
        counts = [Counter(), Counter()]
        for model, total in zip((before, after), counts):
            for pop in model["pops"]:
                total[pop[field]] += pop["size"]
        table(out / f"{category.upper()}.tsv", (field,"fr","en",*properties,"phase_5","phase_6","fournisseur"),
              ([key,row["fr"],row["en"],*(row.get(prop) for prop in properties),counts[0][key],counts[1][key],row["source"]]
               for key,row in sorted(after[category].items())))
    unchanged_fields = ("state","owner","size","pop_type","conditional","source")
    edited_pops = []
    for a,b in zip(before["pops"], after["pops"], strict=True):
        assert all(a[field] == b[field] for field in unchanged_fields), (a,b)
        if (a["culture"], a["religion"]) != (b["culture"], b["religion"]):
            edited_pops.append((a,b))
    table(out / "CHANGEMENTS.tsv",
          ("état","TAG","effectif","profession","culture_5","culture_6","religion_5","religion_6","fichier","ligne_6"),
          ([a["state"],a["owner"],a["size"],a["pop_type"],a["culture"],b["culture"],a["religion"],b["religion"],
            b["source"],b["line"]] for a,b in edited_pops))
    table(out / "AFFINITES.tsv", ("catégorie","identifiant","type","groupe","fournisseur"),
          ([kind,key,entry["type"],entry.get("group"),entry["source"]]
           for kind in ("traits","groups") for key,entry in sorted(after[kind].items())))
    table(out / "ETATS_ET_RELIGIONS.tsv", ("état","TAG","pays","religion_5","religion_6"),
          ([s,tag,current["countries"][tag]["fr"],previous["countries"][tag]["religion"],current["countries"][tag]["religion"]]
           for s,row in sorted(current["states"].items()) for tag in row["owners"]))
    table(out / "PATRIES.tsv", ("état","phase_5","phase_6"),
          ([s,", ".join(previous["states"][s]["homeland"]),", ".join(row["homeland"])]
           for s,row in sorted(current["states"].items()) if row["homeland"] or previous["states"][s]["homeland"]))
    table(out / "IMPLANTATIONS.tsv", ("état","TAG","culture","religion","effectif","fichier","ligne"),
          ([p[k] for k in ("state","owner","culture","religion","size","source","line")] for p in after["pops"]))
    changed_count = Counter(a["state"] for a,_ in edited_pops)
    pop_count = Counter(p["state"] for p in after["pops"])
    table(out / "REVUE_MONDE.tsv",
          ("état","nom","fichier_carte","instructions_pop","instructions_modifiées","animisme_5","animisme_6","autres_révisions"),
          ([s,row["fr"],after["states"][s]["source"],pop_count[s],changed_count[s],
            dict(previous["states"][s]["religion"]).get("animist",0),dict(row["religion"]).get("animist",0),
            ", ".join(key for key in changes.get(s,{}).get("facets",[]) if key in {"state_religion","homelands"})]
           for s,row in sorted(current["states"].items())))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("before", type=Path)
    parser.add_argument("after", type=Path)
    parser.add_argument("--output", type=Path, default=HERE)
    args = parser.parse_args()
    before, after = p3.load(args.before), p3.load(args.after)
    template = (PHASE5 / "ATLAS.html").read_text(encoding="utf-8")
    dataset = json.loads(p2.EMBED.search(template)[2])
    previous = dataset["scenarios"]["phase5"]
    p2.ANOMALIES.clear()
    p2.ANOMALIES.update({s: r["anomaly"] for s,r in previous["states"].items() if r["anomaly"]})
    p2.LABELS.update(p3.LABELS)
    for dimension in ("language","language_group","cultural_heritage","religious_heritage","religious_group"):
        p2.LABELS.update({key:row["fr"] for key,row in previous[dimension].items()})
    labels = HERE.parents[4] / "localization/french/1776_phase6_cultural_atlas_l_french.yml"
    p2.LABELS.update(re.findall(r'^ (aor1776_(?:heritage|language)_\w+):0 "([^"]+)"$',
                                labels.read_text(encoding="utf-8-sig"), re.M))
    current = p2.current(after, previous)
    p2.morph(current)
    names = p4.labels(before,after)
    changes = p4.compare(before, after, previous, current, p3.fragments(before), p3.fragments(after), names)
    dataset.update(changes6=changes, names6=names, filters6=FILTERS, facets6=FACETS)
    dataset["scenarios"]["phase6"] = current
    args.output.mkdir(parents=True, exist_ok=True)
    (args.output / "ATLAS.html").write_text(render(template,dataset),encoding="utf-8",newline="\n")
    exports(args.output, before, after, previous, current, changes)


if __name__ == "__main__":
    main()
