"""Build the Phase 8 atlas and tables from before/after script audits."""

import argparse
from collections import Counter, defaultdict
import csv
import gzip
import importlib.util
import json
from pathlib import Path
import re

from APPLIQUER_PHASE_8 import HERE, PLAN, PREFIX, ROOT, location, read_model, select_pops

PHASE7 = HERE.parent / "PHASE_7"
spec = importlib.util.spec_from_file_location("phase7_atlas", PHASE7 / "GENERER.py")
p7 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(p7)
p2, p3, p4 = p7.p2, p7.p3, p7.p4
REVUE = json.loads((HERE / "REVUE_CIBLES.json").read_text(encoding="utf-8"))
FILTERS = {
    "p8": "Toutes les révisions 7 → 8",
    "p8_central": "Nouvelles religions d’Amérique centrale et des Caraïbes",
    "p8_south": "Nouvelles religions d’Amérique du Sud",
    "p8_north": "Nouvelles religions d’Amérique du Nord",
    "p8_cultures": "Cultures autochtones révisées",
    "p8_cherokee": "Implantations cherokee corrigées",
    "p8_homeland": "Patries corrigées",
    "p8_middle_east": "Minorités religieuses du Moyen-Orient",
    "p8_zaydi": "Populations zaydites révisées",
    "p8_major": "Attributions religieuses majeures corrigées",
    "p8_default": "Religions culturelles par défaut révisées",
    "p8_resolved": "Anomalies historiques résolues ou confirmées",
    "p8_pending": "Anomalies historiques à instruire",
}
SUMMARY_EXPECTED = dict(cultures=336, religions=53, active_religions=51, states=677,
                        blocks=6797, nominal=837295986, animist=49706636,
                        orphan_blocks=13, orphan_people=78642)


def summary(model):
    owners = set(map(tuple, model["owners"]))
    orphans = [p for p in model["pops"] if (p["state"], p["owner"]) not in owners]
    counts = Counter()
    for pop in model["pops"]:
        counts[pop["religion"]] += pop["size"]
    return dict(cultures=len(model["cultures"]), religions=len(model["religions"]),
                active_religions=sum(n > 0 for n in counts.values()),
                states=len({p["state"] for p in model["pops"]}), blocks=len(model["pops"]),
                nominal=sum(counts.values()), animist=counts["animist"], orphan_blocks=len(orphans),
                orphan_people=sum(p["size"] for p in orphans))


def population_delta(before, after):
    rules = select_pops(before)
    actual = {}
    invariant = ("state", "owner", "size", "pop_type", "conditional", "source")
    default_cases = {"aor1776_guna": "AM-GUN", "aor1776_garifuna": "AM-GAR"}
    for a, b in zip(before["pops"], after["pops"], strict=True):
        assert all(a[k] == b[k] for k in invariant), (a, b)
        rule = rules.get(location(a))
        _, code, new_culture, new_faith = rule or (None, "", None, None)
        culture = new_culture or a["culture"]
        declared = new_faith or a["declared_religion"]
        inherited = after["cultures"][culture]["religion"]
        effective = declared.removeprefix("rel:") if declared else inherited
        assert (b["culture"], b["declared_religion"], b["religion"]) == (culture, declared, effective), (a, b)
        if a["culture"] != culture or a["religion"] != effective or a["declared_religion"] != declared:
            actual[location(a)] = a, b, code or default_cases[culture]
    assert rules.keys() <= actual.keys()
    return actual


def audit(before, after, edited):
    with (PHASE7 / "AUDIT_RELIGIONS_MAJEURES.tsv").open(encoding="utf-8", newline="") as stream:
        previous = {(r["fichier"], int(r["ligne_7"])): r for r in csv.DictReader(stream, delimiter="\t")}
    assert len(previous) == len(before["pops"])
    assert sum(r["statut"] == "à instruire" for r in previous.values()) == 952
    rows = []
    for a, b in zip(before["pops"], after["pops"], strict=True):
        pos = location(a)
        old = previous[pos]
        assert (old["état"], old["TAG"], old["culture"], old["religion_7"], int(old["effectif"])) == (
            a["state"], a["owner"], a["culture"], a["religion"], a["size"]), (a, old)
        flag = old["statut"] == "à instruire"
        if pos in edited:
            code = edited[pos][2]
            status, reason, url = "corrigé", "Correction sourcée du scénario", REVUE["sources"][code]
        else:
            matched = next((r for r in REVUE["examens"] if all(a[k] in v for k, v in r[1].items())), None)
            code, _, status, reason, url = matched or ("", {}, "reporté" if flag else "hors revue",
                                                        old["dossier_ou_motif"] if flag else "", "")
        if flag:
            priority = 1 if code else 2 if a["religion"] in p7.MAJOR_CHRISTIAN | p7.ISLAM and a["size"] >= 100000 else 3
        else:
            priority = 0
        rows.append((a, b, flag, status, code, reason, url, priority))
    return rows


def atlas(before, after, edited, audit_rows):
    template = (PHASE7 / "ATLAS.html").read_text(encoding="utf-8")
    data = json.loads(p2.EMBED.search(template)[2])
    old = data["scenarios"]["phase7"]
    p2.LABELS.update(p3.LABELS)
    for layer in ("language", "language_group", "cultural_heritage", "religious_heritage", "religious_group"):
        p2.LABELS.update({key: row["fr"] for key, row in old[layer].items()})
    for path in sorted((ROOT / "localization/french").glob("1776_phase*_cultural_atlas_l_french.yml")):
        p2.LABELS.update(re.findall(r'^ (aor1776_(?:heritage|religious_group|language)_\w+):0 "([^"]+)"$',
                                   path.read_text(encoding="utf-8-sig"), re.M))
    data["scenarios"]["phase8"] = current = p2.current(after, old)
    p2.morph(current)
    names = p4.labels(before, after)
    changes = p4.compare(before, after, old, current, p3.fragments(before), p3.fragments(after), names)

    def delta(state):
        return changes.setdefault(state, dict(kinds=[], rows=[], faith=[], added=[], removed=[], facets=[]))

    for state, entry in changes.items():
        if entry["kinds"] or entry.get("primary") or entry.get("names"):
            entry["facets"].append("p8")
        if entry["added"] or entry["removed"]:
            entry["facets"].append("p8_homeland")
        if entry.get("primary"):
            entry["facets"].append("p8_cultures")
        for _, _, faith in entry["faith"]:
            declared = PLAN["religions"].get((faith or "").removeprefix(PREFIX))
            if declared and declared[5] != "india":
                entry["facets"].append("p8_" + declared[5])

    for a, b, code in edited.values():
        row = delta(a["state"])
        row["facets"].append("p8")
        row.setdefault("exact8", []).append([a["owner"], a["culture"], b["culture"], a["religion"], b["religion"],
                                             a["size"], b["pop_type"], code, REVUE["sources"][code]])
        if a["culture"] != b["culture"]:
            row["facets"].append("p8_cultures")
        if a["culture"] == "cherokee" and a["culture"] != b["culture"]:
            row["facets"].append("p8_cherokee")
        if a["religion"] in p7.MAJOR_CHRISTIAN | p7.ISLAM:
            row["facets"].append("p8_major")
        if a["culture"] in PLAN["defaults"]:
            row["facets"].append("p8_default")
        if code == "MO-ZAI":
            row["facets"].extend(("p8_zaydi", "p8_middle_east"))
        declared = PLAN["religions"].get(b["religion"].removeprefix(PREFIX))
        if declared and declared[5] != "india":
            row["facets"].append("p8_" + declared[5])

    pending, decisions = defaultdict(set), defaultdict(dict)
    for a, _, flag, status, code, reason, url, _ in audit_rows:
        state = a["state"]
        if status in ("corrigé", "historiquement plausible") and (flag or code.startswith("NA-")):
            delta(state)["facets"].append("p8_resolved")
        if (flag and status not in ("corrigé", "historiquement plausible")) or code == "NA-CHE-RET":
            pending[state].add(reason)
            delta(state)["facets"].append("p8_pending")
        if url and status not in ("corrigé", "hors revue"):
            decisions[state][code] = [status, reason, url]
    for state, messages in pending.items():
        current["states"][state]["anomaly"] = " · ".join(sorted(messages))
    for state, notes in decisions.items():
        delta(state)["evidence8"] = sorted(notes.values())
    for entry in changes.values():
        entry["facets"] = sorted(set(entry["facets"]))
    data.update(changes8=changes, names8=names, filters8=FILTERS)
    template = p3.replace(template, '<option value="phase7" selected>1776 · phase 7</option>',
                          '<option value="phase8" selected>1776 · phase 8</option><option value="phase7">1776 · phase 7</option>')
    anchor = '<option value="p7">'
    options = "".join(f'<option value="{key}">{name} ({sum(key in d["facets"] for d in changes.values())})</option>'
                      for key, name in FILTERS.items())
    template = p3.replace(template, anchor, options + anchor)
    template = p3.replace(template, '  const filter=changeMode.value;',
                          '  const filter=changeMode.value;\n'
                          '  if(Object.hasOwn(data.filters8,filter)) return data.changes8[key]?.facets.includes(filter)??false;')
    template = p3.replace(template, '  if(Object.hasOwn(data.filters7,changeMode.value)) period.value="phase7";',
                          '  if(Object.hasOwn(data.filters7,changeMode.value)) period.value="phase7";\n'
                          '  if(Object.hasOwn(data.filters8,changeMode.value)) period.value="phase8";')
    old_comparison = '    phase7:["phase6local","phase7",data.changes7,data.names7,"Base locale → phase 7"]'
    template = p3.replace(template, old_comparison, old_comparison + ',\n'
                          '    phase8:["phase7","phase8",data.changes8,data.names8,"Phase 7 → phase 8"]')
    anchor = '  for (const [tag,culture,oldFaith,newFaith,count,profession,code] of delta.exact||[]){'
    template = p3.replace(template, anchor, '''  function addEvidence(title,url){
    const link=document.createElement("a");
    link.textContent=title;
    link.href=url;
    link.target="_blank";
    link.rel="noopener noreferrer";
    const row=document.createElement("li");
    row.append(link);
    list.append(row);
  }
  for(const [tag,from,to,oldFaith,newFaith,count,profession,code,url] of delta.exact8||[]){
    makeLine(tag+" · "+cult(from)+" → "+cult(to)+" · "+faith(oldFaith)+" → "+faith(newFaith)
      +" · "+format.format(count)+(profession?" · "+profession:""));
    addEvidence("Source historique · "+code,url);
  }
  for(const [status,reason,url] of delta.evidence8||[]){
    makeLine(status+" · "+reason);
    addEvidence("Source historique",url);
  }
''' + anchor)
    template = template.replace("(delta.exact?[]:delta.rows)", "(delta.exact||delta.exact8?[]:delta.rows)")
    return p2.EMBED.sub(lambda match: match[1] + json.dumps(data, ensure_ascii=False, separators=(",", ":"))
                        .replace("<", "\\u003c") + match[3], template), old, current


def exports(out, before, after, old, current, rows, edited):
    table = p2.table
    for key, fields in (("cultures", ("heritage", "heritage_group", "language", "language_group", "religion")),
                        ("religions", ("heritage", "group", "icon"))):
        counts = [Counter() for _ in range(2)]
        for model, count in zip((before, after), counts, strict=True):
            for pop in model["pops"]:
                count[pop[key.removesuffix("s")]] += pop["size"]
        table(out / (key.upper() + ".tsv"), ("identifiant", "fr", "en", *fields, "phase_7", "phase_8", "écart", "fournisseur"),
              ([code, d["fr"], d["en"], *(d.get(f) for f in fields), counts[0][code], counts[1][code],
                counts[1][code] - counts[0][code], d["source"]] for code, d in sorted(after[key].items())))
    table(out / "AFFINITES.tsv", ("catégorie", "identifiant", "type", "groupe", "fournisseur", "nouveau"),
          ([k, c, d["type"], d.get("group"), d["source"], c not in before[k]]
           for k in ("traits", "groups") for c, d in sorted(after[k].items())))
    table(out / "ETATS_ET_RELIGIONS.tsv", ("état", "TAG", "pays", "cultures_7", "cultures_8",
          "religion_7", "religion_8", "religion_explicite_8", "effectif"),
          ([state, tag, current["countries"][tag]["fr"], " ".join(before["countries"][tag]["cultures"]),
            " ".join(after["countries"][tag]["cultures"]), old["countries"][tag]["religion"],
            current["countries"][tag]["religion"], after["countries"][tag]["declared_religion"], size]
           for (state, tag), size in sorted(p7.fragment_counts(after).items()) if tag in current["states"][state]["owners"]))
    table(out / "PATRIES.tsv", ("état", "culture", "phase_7", "phase_8", "action"),
          ([state, culture, culture in old["states"][state]["homeland"], culture in current["states"][state]["homeland"],
            "ajout" if culture not in old["states"][state]["homeland"] else
            "retrait" if culture not in current["states"][state]["homeland"] else "conservée"]
           for state in sorted(current["states"])
           for culture in sorted(set(old["states"][state]["homeland"]) | set(current["states"][state]["homeland"]))))
    table(out / "IMPLANTATIONS.tsv", ("état", "TAG", "culture", "religion", "religion_explicite", "population",
                                      "profession", "conditionnel", "fichier", "ligne"),
          ([p[k] for k in ("state", "owner", "culture", "religion", "declared_religion", "size", "pop_type",
                          "conditional", "source", "line")] for p in after["pops"]))
    head = ("état", "TAG", "culture_7", "culture_8", "religion_7", "religion_8", "effectif", "profession",
            "fichier", "ligne_7", "ligne_8", "signalé_phase_7", "statut", "dossier", "motif", "source", "priorité")

    def line(row):
        a, b, flag, status, code, reason, url, priority = row
        return [a["state"], a["owner"], a["culture"], b["culture"], a["religion"], b["religion"], a["size"],
                a["pop_type"], a["source"], a["line"], b["line"], flag, status, code, reason, url, priority]

    table(out / "AUDIT_RELIGIONS_MAJEURES.tsv", head, map(line, rows))
    table(out / "CHANGEMENTS.tsv", head, (line(r) for r in rows if location(r[0]) in edited))
    table(out / "SUIVI_BLOCS_SIGNALES.tsv", head,
          (line(r) for r in sorted((r for r in rows if r[2]), key=lambda r: (r[7], -r[0]["size"], location(r[0])))))
    table(out / "ICONES_PROVISOIRES.tsv", ("religion", "fr", "en", "icône"),
          ([k, v["fr"], v["en"], v["icon"]] for k, v in sorted(after["religions"].items()) if k.startswith(PREFIX)))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("before", type=Path)
    parser.add_argument("after", type=Path)
    parser.add_argument("--output", type=Path, default=HERE)
    parser.add_argument("--archive-baseline", action="store_true")
    parser.add_argument("--steam-baseline", type=Path)
    args = parser.parse_args()
    before, after = read_model(args.before), read_model(args.after)
    assert summary(before) == SUMMARY_EXPECTED
    edited = population_delta(before, after)
    rows = audit(before, after, edited)
    html, old, new = atlas(before, after, edited, rows)
    args.output.mkdir(parents=True, exist_ok=True)
    (args.output / "ATLAS.html").write_text(html, encoding="utf-8", newline="\n")
    exports(args.output, before, after, old, new, rows, edited)
    if args.archive_baseline:
        archived = json.dumps(before, ensure_ascii=False, separators=(",", ":")).encode("utf-8")
        (args.output / "REFERENCE_PHASE_7.json.gz").write_bytes(gzip.compress(archived, mtime=0))
    if args.steam_baseline:
        steam = read_model(args.steam_baseline)
        assert summary(steam) == SUMMARY_EXPECTED
        archived = json.dumps(steam, ensure_ascii=False, separators=(",", ":")).encode("utf-8")
        (args.output / "REFERENCE_PHASE_7_STEAM.json.gz").write_bytes(gzip.compress(archived, mtime=0))
    print(summary(after))
    print("edited", len(edited), sum(a["size"] for a, _, _ in edited.values()))
    print("flagged", Counter(row[3] for row in rows if row[2]))


if __name__ == "__main__":
    main()
