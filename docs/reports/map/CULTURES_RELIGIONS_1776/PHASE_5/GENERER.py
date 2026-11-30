"""Build the Phase 5 atlas from the archived Phase 4 atlas and two game audits."""
import argparse
from collections import Counter
import importlib.util
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
PHASE4 = HERE.parent / "PHASE_4"
spec = importlib.util.spec_from_file_location("phase4_atlas", PHASE4 / "GENERER.py")
p4 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(p4)
p2, p3 = p4.p2, p4.p3

FILTERS = {
    "p5": "Toutes les révisions 4 → 5",
    "p5_culture": "Culture parsie",
    "p5_religion": "Nyingma, Luba et Lunda",
    "p5_country": "Religions d’État de la phase 5",
}
FACETS = {"p5_culture": "new_culture", "p5_religion": "new_religion", "p5_country": "state_religion"}


def render(template, dataset):
    replace = p3.replace
    template = replace(template, '<option value="phase4" selected>1776 · phase 4</option>',
                       '<option value="phase5" selected>1776 · phase 5</option><option value="phase4">1776 · phase 4</option>')
    old_option = '<option value="p4">Toutes les révisions 3 → 4</option>'
    new_options = "".join(f'<option value="{key}">{label}</option>' for key,label in FILTERS.items())
    template = replace(template, old_option, new_options + old_option)
    template = replace(template, '  const filter=changeMode.value;',
                       '''  const filter=changeMode.value;
  if (filter==="p5") return Object.hasOwn(data.changes5,key);
  if (Object.hasOwn(data.filters5,filter)) return data.changes5[key]?.facets.includes(data.facets5[filter])??false;''')
    template = replace(template, '  if (!["current","phase3","phase4"].includes(period.value)) return;',
                       '''  const phase5=period.value==="phase5"&&!oldComparison&&!Object.hasOwn(data.filters4,changeMode.value);
  if (!["current","phase3","phase4","phase5"].includes(period.value)) return;''')
    template = replace(template, '  const delta=(oldComparison?data.changes:data.changes4)[selected];',
                       '  const delta=(phase5?data.changes5:oldComparison?data.changes:data.changes4)[selected];')
    template = replace(template, '  heading.textContent=oldComparison?"Phase 2 → phase 3":"Phase 3 → phase 4";',
                       '  heading.textContent=phase5?"Phase 4 → phase 5":oldComparison?"Phase 2 → phase 3":"Phase 3 → phase 4";')
    template = replace(template, '  const now=data.scenarios[oldComparison?"phase3":"phase4"];',
                       '  const now=data.scenarios[phase5?"phase5":oldComparison?"phase3":"phase4"];')
    template = replace(template, '  const previous=data.scenarios[oldComparison?"current":"phase3"];',
                       '  const previous=data.scenarios[phase5?"phase4":oldComparison?"current":"phase3"];')
    template = replace(template, '    const names=data.names4[code];',
                       '    const names=(phase5?data.names5:data.names4)[code];')
    template = replace(template, '  if(Object.hasOwn(data.filters4,changeMode.value)) period.value="phase4";',
                       '''  if(Object.hasOwn(data.filters4,changeMode.value)) period.value="phase4";
  if(Object.hasOwn(data.filters5,changeMode.value)) period.value="phase5";''')
    result, count = p2.EMBED.subn(
        lambda m:m[1]+json.dumps(dataset,ensure_ascii=False,separators=(",",":")).replace("<","\\u003c")+m[3], template)
    assert count == 1
    return result


def exports(out, before, after, changes, previous, current):
    for category, field, properties in (
        ("cultures","culture",("heritage","heritage_group","language","language_group","religion")),
        ("religions","religion",("heritage","group","icon")),
    ):
        def counts(model):
            totals = Counter()
            for item in model["pops"]:
                totals[item[field]] += item["size"]
            return totals
        old,new = counts(before),counts(after)
        p2.table(out/f"{category.upper()}.tsv",
                 (field,"fr","en",*properties,"phase_4","phase_5","fournisseur"),
                 ([key,item["fr"],item["en"],*(item.get(k) for k in properties),old[key],new[key],item["source"]]
                  for key,item in sorted(after[category].items())))
    p2.table(out/"CHANGEMENTS.tsv",("état","TAG","culture","religion","phase_4","phase_5"),
             ([state,*row] for state,diff in sorted(changes.items()) for row in diff["rows"]))
    p2.table(out/"IMPLANTATIONS.tsv",("phase","état","TAG","culture","religion","effectif","fichier","ligne"),
             ([phase,row["state"],row["owner"],row["culture"],row["religion"],row["size"],row["source"],row["line"]]
              for phase,model in (("phase 4",before),("phase 5",after)) for row in model["pops"]))
    p2.table(out/"AFFINITES.tsv",("catégorie","identifiant","type","groupe","fournisseur"),
             ([kind,key,row["type"],row.get("group"),row["source"]]
              for kind in ("traits","groups") for key,row in sorted(after[kind].items())))
    p2.table(out/"ETATS_ET_RELIGIONS.tsv",("état","TAG","pays","religion_phase_4","religion_phase_5"),
             ([state,tag,current["countries"][tag]["fr"],previous["countries"][tag]["religion"],
               current["countries"][tag]["religion"] or "—"]
              for state,row in sorted(current["states"].items()) for tag in row["owners"]))
    p2.table(out/"ICONES_PROVISOIRES.tsv",("religion","fr","en","icône_vanilla","statut"),
             ([key,row["fr"],row["en"],row["icon"],"provisoire"] for key,row in sorted(after["religions"].items())
              if key.startswith("aor1776_")))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("before",type=Path)
    parser.add_argument("after",type=Path)
    parser.add_argument("--output",type=Path,default=HERE)
    args = parser.parse_args()
    before,after = p3.load(args.before),p3.load(args.after)
    template = (PHASE4 / "ATLAS.html").read_text(encoding="utf-8")
    dataset = json.loads(p2.EMBED.search(template)[2])
    assert set(dataset["scenarios"]) == {"vanilla","before","after","current","phase3","phase4"}
    previous = dataset["scenarios"]["phase4"]
    p2.ANOMALIES.clear()
    p2.ANOMALIES.update({key:row["anomaly"] for key,row in previous["states"].items() if row["anomaly"]})
    p2.LABELS.update(p3.LABELS)
    for dimension in ("language","language_group","cultural_heritage","religious_heritage","religious_group"):
        p2.LABELS.update({key:row["fr"] for key,row in previous[dimension].items()})
    p2.LABELS.update({row["heritage"]:row["fr"] for row in after["religions"].values() if row["heritage"]})
    p2.LABELS["aor1776_religious_group_luba_lunda"] = "Traditions luba et lunda"
    current = p2.current(after,previous)
    p2.morph(current)
    names = p4.labels(before,after)
    changes = p4.compare(before,after,previous,current,p3.fragments(before),p3.fragments(after),names)
    dataset.update(changes5=changes,names5=names,filters5=FILTERS,facets5=FACETS)
    dataset["scenarios"]["phase5"] = current
    args.output.mkdir(parents=True,exist_ok=True)
    (args.output/"ATLAS.html").write_text(render(template,dataset),encoding="utf-8",newline="\n")
    exports(args.output,before,after,changes,previous,current)


if __name__ == "__main__":
    main()
