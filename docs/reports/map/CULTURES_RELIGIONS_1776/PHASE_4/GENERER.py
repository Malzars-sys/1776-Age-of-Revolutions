"""Build the six-scenario atlas from the Phase 3 atlas and current game audits."""
import argparse
from collections import Counter
import importlib.util
import json
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent
P3 = ROOT.parent / "PHASE_3"
spec = importlib.util.spec_from_file_location("phase3_atlas", P3 / "GENERER.py")
p3 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(p3)
p2 = p3.p2

FILTERS = {
    "p4": "Toutes les révisions 3 → 4",
    "names_only": "Libellés seuls",
    "new_religion": "Religions introduites",
    "new_culture": "Cultures introduites ou réemployées",
    "distribution": "Répartitions des POP",
    "affinity": "Affinités",
    "state_religion": "Religions d’État",
    "homelands": "Patries",
    "resolved": "Anomalies corrigées",
}


def labels(before, after):
    return {code: {"old": [old["fr"], old["en"]], "new": [new["fr"], new["en"]]}
            for table in ("religions", "cultures") for code, old in before[table].items()
            if (new := after[table].get(code)) and (old["fr"], old["en"]) != (new["fr"], new["en"])}


def compare(before, after, old, new, left, right, names):
    diffs = p3.state_comparison(old, new, left, right)
    for state, row in new["states"].items():
        old_row = old["states"][state]
        pops = set(dict(row["religion"])) | set(dict(old_row["religion"]))
        cultural = set(dict(row["culture"])) | set(dict(old_row["culture"]))
        state_faiths = {scenario["countries"][tag]["religion"]
                        for tag in row["owners"] for scenario in (old, new)}
        changed_names = sorted((pops | cultural | state_faiths) & names.keys())
        primary = [[tag, before["countries"][tag]["cultures"], after["countries"][tag]["cultures"]]
                   for tag in row["owners"] if before["countries"][tag]["cultures"] != after["countries"][tag]["cultures"]]
        resolved = bool(old_row["anomaly"] and not row["anomaly"])
        diff = diffs.get(state)
        if not (diff or changed_names or primary or resolved):
            continue
        if not diff:
            diff = diffs[state] = {"kinds": [], "rows": [], "faith": [], "added": [], "removed": []}
        facets = []
        kinds = set(diff["kinds"])
        if not kinds and not primary and not resolved and changed_names:
            facets.append("names_only")
        if pops & (after["religions"].keys() - before["religions"].keys()):
            facets.append("new_religion")
        if any(c not in before["cultures"] or (c == "abkhazian" and c not in dict(old_row["culture"]))
               for c in dict(row["culture"])):
            facets.append("new_culture")
        if kinds & {"culture", "religion", "fragment"}:
            facets.append("distribution")
        if primary or kinds & {"language", "language_group", "cultural_heritage", "heritage", "religious_group", "religious_heritage"}:
            facets.append("affinity")
        if diff["faith"]:
            facets.append("state_religion")
        if "homeland" in kinds:
            facets.append("homelands")
        if resolved:
            facets.append("resolved")
        diff.update(facets=facets, names=changed_names, primary=primary)
    return diffs


def render(template, dataset):
    replace = p3.replace
    template = replace(template, '<option value="phase3" selected>1776 · phase 3</option>',
                       '<option value="phase4" selected>1776 · phase 4</option><option value="phase3">1776 · phase 3</option>')
    options = "".join(f'<option value="{key}">{name}</option>' for key, name in FILTERS.items())
    template = replace(template, '<option value="delta">Modifiés entre les phases 2 et 3</option>',
                       options + '<option value="delta">Modifiés entre les phases 2 et 3</option>')
    template = replace(template, '  if (changeMode.value==="delta") return Object.hasOwn(data.changes, key);',
                       '''  const filter=changeMode.value;
  if (filter==="p4") return Object.hasOwn(data.changes4,key);
  if (Object.hasOwn(data.filters4,filter)) return data.changes4[key]?.facets.includes(filter)??false;
  if (filter==="delta") return Object.hasOwn(data.changes, key);''')
    template = replace(template, '  if (!["current","phase3"].includes(period.value)) return;\n  const delta=data.changes[selected];',
                       '''  const oldComparison=changeMode.value==="delta"||period.value==="current"||
    (period.value==="phase3"&&!Object.hasOwn(data.filters4,changeMode.value));
  if (!["current","phase3","phase4"].includes(period.value)) return;
  const delta=(oldComparison?data.changes:data.changes4)[selected];''')
    template = replace(template, '  heading.textContent="Phase 2 → phase 3";',
                       '  heading.textContent=oldComparison?"Phase 2 → phase 3":"Phase 3 → phase 4";')
    template = replace(template, '  const now=data.scenarios.phase3;',
                       '''  const now=data.scenarios[oldComparison?"phase3":"phase4"];
  const previous=data.scenarios[oldComparison?"current":"phase3"];
  const cult=code=>now.cultures[code]?.fr||previous.cultures[code]?.fr||code;
  const faith=code=>now.religions[code]?.fr||previous.religions[code]?.fr||code;
  for(const code of delta.names||[]){
    const names=data.names4[code];
    makeLine("Libellé · "+names.old[0]+" → "+names.new[0]);
  }
  for(const [tag, before, after] of delta.primary||[]){
    makeLine(tag+" · Cultures principales · "+before.map(cult).join(", ")+" → "+after.map(cult).join(", "));
  }
  if(delta.facets?.includes("resolved")) makeLine("Anomalie corrigée · "+previous.states[selected].anomaly);''')
    template = replace(template, 'now.cultures[culture].fr+" · "+now.religions[religion].fr',
                       'cult(culture)+" · "+faith(religion)')
    template = replace(template, '(now.religions[oldFaith]?.fr||oldFaith)+" → "+(now.religions[newFaith]?.fr||newFaith)',
                       '(previous.religions[oldFaith]?.fr||oldFaith)+" → "+faith(newFaith)')
    template = replace(template, '  if(changeMode.value==="delta") period.value="phase3";',
                       '''  if(changeMode.value==="delta") period.value="phase3";
  if(Object.hasOwn(data.filters4,changeMode.value)) period.value="phase4";''')
    template = replace(template, 'filterOptions();stateOptions();draw().catch', 'updateStateFaith();filterOptions();stateOptions();draw().catch')
    result, count = p2.EMBED.subn(
        lambda m:m[1]+json.dumps(dataset,ensure_ascii=False,separators=(",",":")).replace("<","\\u003c")+m[3],
        template)
    assert count == 1
    return result


def exports(out, before, after, dataset, left, right):
    old = dataset["scenarios"]["phase3"]
    new = dataset["scenarios"]["phase4"]
    comparison = dataset["changes4"]
    labels4 = dataset["names4"]
    for table, field in (("cultures","culture"),("religions","religion")):
        properties = (("heritage","heritage_group","language","language_group","religion")
                      if table == "cultures" else ("heritage","group","icon"))
        totals = [Counter() for _ in range(2)]
        for model, counts in zip((before,after),totals):
            for pop in model["pops"]:
                counts[pop[field]] += pop["size"]
        p2.table(out/f"{table.upper()}.tsv",(field,"fr","en",*properties,"phase_3","phase_4","fournisseur"),
                 ([key,row["fr"],row["en"],*(row.get(k) for k in properties),totals[0][key],totals[1][key],row["source"]]
                  for key,row in sorted(after[table].items())))
    p2.table(out/"ICONES_PROVISOIRES.tsv",("religion","fr","en","icône_vanilla","statut"),
             ([key,r["fr"],r["en"],r["icon"],"provisoire"] for key,r in sorted(after["religions"].items())
              if key.startswith("aor1776_")))
    p2.table(out/"NOMS_MODIFIES.tsv",("identifiant","fr_phase_3","en_phase_3","fr_phase_4","en_phase_4"),
             ([key,*row["old"],*row["new"]] for key,row in sorted(labels4.items())))
    p2.table(out/"CHANGEMENTS.tsv",("état","TAG","culture","religion","phase_3","phase_4"),
             ([state,*row] for state,diff in sorted(comparison.items()) for row in diff["rows"]))
    p2.table(out/"COMPARATIF_ETATS.tsv",("état","filtres","axes","noms_modifiés","patries_ajoutées","patries_retirées"),
             ([state,",".join(row["facets"]) or "—",",".join(row["kinds"]) or "—",",".join(row["names"]) or "—",
               ",".join(row["added"]) or "—",",".join(row["removed"]) or "—"] for state,row in sorted(comparison.items())))
    p2.table(out/"IMPLANTATIONS.tsv",("phase","état","TAG","culture","religion","effectif","fichier","ligne"),
             ([phase,p["state"],p["owner"],p["culture"],p["religion"],p["size"],p["source"],p["line"]]
              for phase,model in (("phase 3",before),("phase 4",after)) for p in model["pops"]))
    p2.table(out/"ETATS_ET_RELIGIONS.tsv",("état","TAG","pays","religion_phase_3","religion_phase_4"),
             ([s,tag,new["countries"][tag]["fr"],old["countries"][tag]["religion"],new["countries"][tag]["religion"]]
              for s,r in sorted(new["states"].items()) for tag in r["owners"]))
    p2.table(out/"AFFINITES.tsv",("catégorie","identifiant","type","groupe","fournisseur"),
             ([kind,key,entry["type"],entry.get("group"),entry["source"]]
              for kind in ("traits","groups") for key,entry in sorted(after[kind].items())))
    p2.table(out/"PATRIES.tsv",("état","phase_3","phase_4"),
             ([s,", ".join(old["states"][s]["homeland"]),", ".join(r["homeland"])]
              for s,r in sorted(new["states"].items()) if r["homeland"] or old["states"][s]["homeland"]))
    p2.table(out/"ANIMISTE_PAR_ETAT.tsv",("état","phase_3","phase_4"),
             ([s,a,b] for s,r in sorted(new["states"].items())
              for a in [dict(old["states"][s]["religion"]).get("animist",0)]
              for b in [dict(r["religion"]).get("animist",0)] if a or b))
    owners = set(map(tuple,after["owners"]))
    p2.table(out/"ANOMALIES_TERRITORIALES.tsv",("état","TAG_absent","culture","religion","phase_3","phase_4"),
             ([s,*key,left[s][key],right[s][key]] for s in sorted(left.keys()|right.keys())
              for key in sorted(left[s].keys()|right[s].keys()) if (s,key[0]) not in owners))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("before",type=Path)
    parser.add_argument("after",type=Path)
    parser.add_argument("--output",type=Path,default=ROOT)
    options = parser.parse_args()
    before,after = p3.load(options.before),p3.load(options.after)
    template = (P3/"ATLAS.html").read_text(encoding="utf-8")
    dataset = json.loads(p2.EMBED.search(template)[2])
    assert set(dataset["scenarios"]) == {"vanilla","before","after","current","phase3"}
    previous = dataset["scenarios"]["phase3"]
    p2.ANOMALIES.clear()
    p2.ANOMALIES.update({state:row["anomaly"] for state,row in previous["states"].items() if row["anomaly"]})
    p2.ANOMALIES.pop("STATE_TAHITI")
    p2.ANOMALIES["STATE_TOGO"] = "Les deux instructions fon de même taille restent à vérifier. Les blocs akan et éwé ciblés sont reclassés."
    p2.LABELS.update(p3.LABELS)
    p2.LABELS.update({r["heritage"]:r["fr"] for r in after["religions"].values() if r["heritage"]})
    p2.LABELS.update({"aor1776_language_abkhaz":"Abkhaze",
                      "aor1776_religious_group_imerina":"Traditions malgaches",
                      "aor1776_religious_group_oromo":"Traditions oromo"})
    current = p2.current(after,previous)
    p2.morph(current)
    left,right = p3.fragments(before),p3.fragments(after)
    dataset["scenarios"]["phase4"] = current
    dataset["filters4"] = FILTERS
    dataset["names4"] = labels(before,after)
    dataset["changes4"] = compare(before,after,previous,current,left,right,dataset["names4"])
    out = options.output
    out.mkdir(parents=True,exist_ok=True)
    (out/"ATLAS.html").write_text(render(template,dataset),encoding="utf-8",newline="\n")
    exports(out,before,after,dataset,left,right)


if __name__ == "__main__":
    main()
