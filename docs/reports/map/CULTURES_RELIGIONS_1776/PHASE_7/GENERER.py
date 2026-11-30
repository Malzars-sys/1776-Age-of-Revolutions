"""Generate the Phase 7 atlas, worldwide audit and bilingual inventories."""

import argparse
from collections import Counter, defaultdict
from hashlib import sha256
import importlib.util
import json
from pathlib import Path
import re

from APPLIQUER import HERE, PLAN, PREFIX, ROOT, read_model, select

PHASE6 = HERE.parent / "PHASE_6"
spec = importlib.util.spec_from_file_location("phase6_atlas", PHASE6 / "GENERER.py")
p6 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(p6)
p2, p3, p4 = p6.p2, p6.p3, p6.p4
MAJOR_CHRISTIAN = {"catholic", "protestant", "orthodox", "oriental_orthodox",
                   "aor1776_coptic_orthodox", "aor1776_armenian_apostolic", "aor1776_tewahedo"}
ISLAM = {"sunni", "shiite", "ibadi", "aor1776_zaydi"}
FILTERS = {
    "p7": "Phase 6 locale → phase 7",
    "p7_names": "Noms révisés",
    "p7_inherited": "Affiliations héritées de 1836 corrigées",
    "p7_protestant": "Groupes protestants corrigés",
    "p7_catholic": "Corrections catholiques",
    "p7_orthodox": "Groupes orthodoxes corrigés",
    "p7_islam": "Corrections sunnites et chiites (POP ou État)",
    "p7_indigenous": "Religions autochtones d’Amérique du Nord",
    "p7_new": "Religions créées",
    "p7_default": "Religions culturelles par défaut révisées",
    "p7_pending": "Anomalies historiques à instruire",
}


def location(pop):
    return pop["source"], pop["line"]


def changed_cases(before, after):
    explicit = select(before)
    owners = set(map(tuple, before["owners"]))
    cases = []
    invariant = ("state", "owner", "culture", "size", "pop_type", "conditional", "source")
    for left, right in zip(before["pops"], after["pops"], strict=True):
        assert all(left[key] == right[key] for key in invariant), (left, right)
        rule = explicit.get(location(left))
        default = PLAN["defaults"].get(left["culture"])
        expected = left["declared_religion"]
        if rule:
            expected = rule["after"]
        effective = expected or (default[1] if default else left["religion"])
        assert right["declared_religion"] == expected and right["religion"] == effective, (left, right, rule)
        if left["religion"] != effective:
            assert (left["state"], left["owner"]) in owners
            code = rule["id"] if rule else ("CHE" if left["culture"] == "cherokee" else "MKS")
            cases.append((left, right, code))
    assert len(explicit) == sum(rule["blocks"] for rule in PLAN["rules"])
    return cases


def evaluate(pop, model, corrections, name_edits, owners):
    state, owner, faith, culture = (pop[k] for k in ("state", "owner", "religion", "culture"))
    case = corrections.get(location(pop))
    if case:
        return "corrigé", case
    if (state, owner) not in owners:
        return "à instruire", "Fragment sans propriétaire littéral dans l’historique"
    if faith in name_edits:
        return "libellé seul", "NOMENCLATURE.md"
    group = model["cultures"][culture]["heritage_group"]
    source = pop["source"]
    if faith == "protestant":
        if culture == "moluccan":
            return "retenu", "Communautés protestantes insulaires attestées avant 1776"
        if culture in {"metis", "inuit", "khoisan", "griqua", "aor1776_garifuna", "miskito",
                       "kannada", "malayalam", "tamil", "sinhala", "ugrian"}:
            return "à instruire", "Présence, branche ou effectif protestant à dater localement"
    if faith == "catholic":
        if culture in {"metis", "oodham", "guajiro", "lumad", "malagasy", "marathi", "kavango_bantu"}:
            return "à instruire", "Missions et communautés à distinguer dans le bloc agrégé"
        if culture in {"bakongo", "vietnamese", "visayan", "tagalog", "aor1776_chamorro",
                       "filipino_mestizo", "quechua", "aimara", "nahua", "zapotec", "mayan", "tarascan",
                       "mixtec", "muisca", "guarani", "cariban", "melanesian", "yue", "ilocano"}:
            return "retenu", "Présence chrétienne régionale attestée ou plausible avant 1776"
    if faith == "orthodox" and (
        culture in {"ugrian", "yakut", "mordvin", "chuvash", "udmurt", "mari", "north_caucasian",
                    "abkhazian", "siberian", "tatar", "turkish"} and
        any(mark in source for mark in ("russia", "siberia", "central_asia", "east_asia"))
    ):
        return "à instruire", "Chronologie missionnaire ou agrégat orthodoxe à vérifier"
    if faith in {"oriental_orthodox", "catholic"} and culture in {"assyrian", "mashriqi"}:
        return "à instruire", "Église orientale et périmètre communautaire à préciser"
    if faith == "shiite" and (
        (state == "STATE_YEMEN" and culture == "yemenite") or
        (state in {"STATE_ANKARA", "STATE_ERZURUM", "STATE_LEBANON"} and culture in {"turkish", "mashriqi"})
    ):
        return "à instruire", "Courants chiites et communautés locales non ventilés"
    if faith == "ibadi" and state in {"STATE_ZANZIBAR", "STATE_KENYA", "STATE_TRIPOLI", "STATE_LIBYA", "STATE_LARISTAN", "STATE_SISTAN"}:
        return "à instruire", "Lieux de résidence et communautés ibadites à préciser"
    if faith == "sunni" and group in {"heritage_group_african", "heritage_group_southeast_asian",
                                      "heritage_group_east_asian", "heritage_group_north_asian"}:
        return "à instruire", "Vérifier la chronologie locale et la ventilation de l’islamisation"
    if faith in {"confucian", "mahayana"} and culture in {"han", "yue", "hakka", "min", "wu", "manchu"}:
        return "à instruire", "Coexistence des pratiques chinoises dans une catégorie exclusive"
    if state == "STATE_TAHITI" and culture == "french":
        return "à instruire", "Le fragment français reste à dater"
    return "inventorié", ""


def atlas(template, before, after, edited, decisions):
    data = json.loads(p2.EMBED.search(template)[2])
    archive = data["scenarios"]["phase6"]
    p2.ANOMALIES.clear()
    p2.ANOMALIES.update((s, r["anomaly"]) for s, r in archive["states"].items() if r["anomaly"])
    p2.LABELS.update(p3.LABELS)
    properties = ("language", "language_group", "cultural_heritage", "religious_heritage", "religious_group")
    for field in properties:
        p2.LABELS.update({key: value["fr"] for key, value in archive[field].items()})
    old = p2.current(before, archive)
    p2.morph(old)
    for path in sorted((ROOT / "localization/french").glob("1776_phase*_cultural_atlas_l_french.yml")):
        p2.LABELS.update(re.findall(r'^ (aor1776_(?:heritage|religious_group|language)_\w+):0 "([^"]+)"$',
                                   path.read_text(encoding="utf-8-sig"), re.M))
    notes = defaultdict(set)
    for a, (_, status, reason) in zip(before["pops"], decisions, strict=True):
        if status == "à instruire":
            notes[a["state"]].add(reason)
    for state, reasons in notes.items():
        p2.ANOMALIES[state] = " · ".join(sorted(reasons | ({p2.ANOMALIES[state]} if state in p2.ANOMALIES else set())))
    current = p2.current(after, archive)
    p2.morph(current)
    names = p4.labels(before, after)
    changes = p4.compare(before, after, old, current, p3.fragments(before), p3.fragments(after), names)

    def state_diff(state):
        return changes.setdefault(state, {"kinds": [], "rows": [], "faith": [], "added": [], "removed": [], "facets": []})

    new_religions = set(after["religions"]) - set(before["religions"])
    tracked = defaultdict(list)
    for a, b, code in edited:
        tracked[a["state"]].append([a["owner"], a["culture"], a["religion"], b["religion"], a["size"], a["pop_type"], code])
        diff = state_diff(a["state"])
        facets = set(diff["facets"])
        facets.add("p7_inherited" if a["religion"] in (MAJOR_CHRISTIAN | ISLAM) else "distribution")
        if a["religion"] in {"protestant", "catholic", "orthodox"}:
            facets.add("p7_" + a["religion"])
        if a["religion"] in ISLAM:
            facets.add("p7_islam")
        if b["religion"] in new_religions and b["religion"] != PREFIX + "zaydi":
            facets.add("p7_indigenous")
        if a["culture"] in PLAN["defaults"]:
            facets.add("p7_default")
        diff["facets"] = sorted(facets)
    for state, row in current["states"].items():
        faiths = {current["countries"][tag]["religion"] for tag in row["owners"]}
        new_counts = new_religions & (set(dict(row["religion"])) | faiths)
        if new_counts:
            diff = state_diff(state)
            diff["facets"].append("p7_new")
            if PREFIX + "zaydi" in new_counts:
                diff["facets"].append("p7_islam")
        if state in notes:
            state_diff(state)["facets"].append("p7_pending")
        if state in changes and changes[state].get("names"):
            changes[state]["facets"].append("p7_names")

    phase7_changed = [state for state, d in changes.items()
                      if d["rows"] or d["faith"] or d.get("names") or d.get("primary")]
    for state in phase7_changed:
        changes[state]["facets"].append("p7")
    for state, rows in tracked.items():
        changes[state]["exact"] = rows
    data.update(changes7=changes, names7=names, filters7=FILTERS)
    data["scenarios"].update(phase6local=old, phase7=current)
    template = p3.replace(template, '<option value="phase6" selected>1776 · phase 6</option>',
                          '<option value="phase7" selected>1776 · phase 7</option>'
                          '<option value="phase6local">1776 · base locale</option>'
                          '<option value="phase6">1776 · phase 6</option>')
    filters = "".join(f'<option value="{key}">{label} ({sum(key in d["facets"] for d in changes.values())})</option>'
                      for key, label in FILTERS.items())
    option = '<option value="p6">Toutes les révisions 5 → 6</option>'
    template = p3.replace(template, option, filters + option)
    template = p3.replace(template, '  const filter=changeMode.value;',
                          '  const filter=changeMode.value;\n'
                          '  if(Object.hasOwn(data.filters7,filter)) return data.changes7[key]?.facets.includes(filter)??false;')
    template = p3.replace(template, '  if(Object.hasOwn(data.filters6,changeMode.value)) period.value="phase6";',
                          '  if(Object.hasOwn(data.filters6,changeMode.value)) period.value="phase6";\n'
                          '  if(Object.hasOwn(data.filters7,changeMode.value)) period.value="phase7";')
    template = p3.replace(template, '    phase6:["phase5","phase6",data.changes6,data.names6,"Phase 5 → phase 6"]',
                          '    phase6:["phase5","phase6",data.changes6,data.names6,"Phase 5 → phase 6"],\n'
                          '    phase6local:["phase6local","phase7",data.changes7,data.names7,"Base locale → phase 7"],\n'
                          '    phase7:["phase6local","phase7",data.changes7,data.names7,"Base locale → phase 7"]')
    template = p3.replace(template, '  makeLine(delta.kinds.map(key=>data.changeLabels[key]).join(" · "));',
                          '  if(delta.kinds.length) makeLine(delta.kinds.map(key=>data.changeLabels[key]).join(" · "));')
    template = p3.replace(template, '  for (const [tag,culture,religion,oldCount,newCount] of delta.rows){',
                          '''  for (const [tag,culture,oldFaith,newFaith,count,profession,code] of delta.exact||[]){
    makeLine(tag+" · "+cult(culture)+" · "+format.format(count)+" · "+faith(oldFaith)+" → "+faith(newFaith)
       +(profession?" · "+profession:"")+" · "+code);
  }
  if(delta.facets?.includes("p7_pending")) makeLine(data.scenarios.phase7.states[selected].anomaly);
  for (const [tag,culture,religion,oldCount,newCount] of (delta.exact?[]:delta.rows)){''')
    html, count = p2.EMBED.subn(lambda match: match[1] + json.dumps(data, ensure_ascii=False,
                                 separators=(",", ":")).replace("<", "\\u003c") + match[3], template)
    assert count == 1
    return html, old, current


def exports(out, before, after, old, current, edited, decisions):
    table = p2.table
    for name, field, props in (
        ("CULTURES", "cultures", ("heritage", "heritage_group", "language", "language_group", "religion")),
        ("RELIGIONS", "religions", ("heritage", "group", "icon")),
    ):
        key = field.removesuffix("s")
        totals = [Counter() for _ in range(2)]
        for model, counts in zip((before, after), totals, strict=True):
            for pop in model["pops"]:
                counts[pop[key]] += pop["size"]
        columns = ("identifiant", "fr_phase_6", "en_phase_6", "fr_phase_7", "en_phase_7", *props,
                   "phase_6_locale", "phase_7", "écart", "fournisseur")
        extra_header = ("religion_par_défaut_6",) if field == "cultures" else ()
        table(out / f"{name}.tsv", (*columns, *extra_header),
              ([i, before[field].get(i, {}).get("fr"), before[field].get(i, {}).get("en"),
                d["fr"], d["en"], *(d.get(p) for p in props), totals[0][i], totals[1][i],
                totals[1][i] - totals[0][i], d["source"], *([before[field][i]["religion"]] if extra_header else [])]
               for i, d in sorted(after[field].items())))

    table(out / "AFFINITES.tsv", ("catégorie", "identifiant", "type", "groupe", "fournisseur", "nouveau"),
          ([kind, key, row["type"], row.get("group"), row["source"], key not in before[kind]]
           for kind in ("traits", "groups") for key, row in sorted(after[kind].items())))
    table(out / "ETATS_ET_RELIGIONS.tsv", ("état", "TAG", "pays", "religion_6_locale", "religion_7",
                                           "religion_explicitement_définie_7", "effectif_du_fragment"),
          ([s, tag, current["countries"][tag]["fr"], old["countries"][tag]["religion"],
            current["countries"][tag]["religion"], after["countries"][tag]["declared_religion"], total]
           for (s, tag), total in sorted(fragment_counts(after).items()) if tag in current["states"][s]["owners"]))
    table(out / "IMPLANTATIONS.tsv", ("état", "TAG", "culture", "religion", "religion_explicitement_assignée",
                                      "population", "profession", "conditionnel", "fichier", "ligne"),
          ([p[k] for k in ("state", "owner", "culture", "religion", "declared_religion", "size",
                          "pop_type", "conditional", "source", "line")] for p in after["pops"]))
    table(out / "CHANGEMENTS.tsv", ("état", "TAG", "culture", "effectif", "religion_6_locale", "religion_7", "dossier",
                                     "profession", "religion_explicitement_assignée_7", "fichier", "ligne_7"),
          ([a["state"], a["owner"], a["culture"], a["size"], a["religion"], b["religion"], code,
            b["pop_type"], b["declared_religion"], b["source"], b["line"]] for a, b, code in edited))

    header = ("état", "nom_état", "TAG", "pays", "culture", "groupe_culturel", "effectif", "profession",
              "conditionnel", "religion_6_locale", "religion_explicite_6", "mode_6", "religion_7",
              "religion_explicite_7", "mode_7", "correspondance_propriétaire", "statut", "dossier_ou_motif",
              "fichier", "ligne_6", "ligne_7")
    table(out / "AUDIT_RELIGIONS_MAJEURES.tsv", header, (row for row, _, _ in decisions))
    native = "heritage_group_indigenous_american"
    table(out / "POP_CHRETIENS_AUTOCHTONES.tsv", header,
          (row for row, _, _ in decisions
           if (row[5] == native or row[4] == "aor1776_garifuna") and row[9] in MAJOR_CHRISTIAN))
    totals = Counter(b["state"] for b in after["pops"])
    changes = Counter(a["state"] for a, _, _ in edited)
    pending = Counter(row[0] for row, status, _ in decisions if status == "à instruire")
    table(out / "REVUE_MONDE.tsv", ("état", "nom", "instructions", "instructions_modifiées", "instructions_signalées"),
          ([s, after["states"][s]["fr"], n, changes[s], pending[s]] for s, n in sorted(totals.items())))
    table(out / "ICONES_PROVISOIRES.tsv", ("religion", "fr", "en", "icône"),
          ([k, v["fr"], v["en"], v["icon"]] for k, v in sorted(after["religions"].items()) if k.startswith(PREFIX)))


def fragment_counts(model):
    counts = Counter({tuple(key): 0 for key in model["owners"]})
    for p in model["pops"]:
        counts[p["state"], p["owner"]] += p["size"]
    return counts


def audit_rows(before, after, edited):
    corrections = {location(a): code for a, _, code in edited}
    names = set(p4.labels(before, after))
    owners = set(map(tuple, before["owners"]))
    decisions = []
    for a, b in zip(before["pops"], after["pops"], strict=True):
        status, reason = evaluate(a, before, corrections, names, owners)
        row = [a["state"], before["states"][a["state"]]["fr"], a["owner"], before["countries"][a["owner"]]["fr"],
               a["culture"], before["cultures"][a["culture"]]["heritage_group"], a["size"], a["pop_type"],
               a["conditional"], a["religion"], a["declared_religion"], "explicite" if a["declared_religion"] else "culture",
               b["religion"], b["declared_religion"], "explicite" if b["declared_religion"] else "culture",
               (a["state"], a["owner"]) in owners, status, reason, a["source"], a["line"], b["line"]]
        decisions.append((row, status, reason))
    return decisions


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("before", type=Path)
    cli.add_argument("after", type=Path)
    cli.add_argument("--output", type=Path, default=HERE)
    args = cli.parse_args()
    before, after = read_model(args.before), read_model(args.after)
    edited = changed_cases(before, after)
    decisions = audit_rows(before, after, edited)
    template = (PHASE6 / "ATLAS.html").read_text(encoding="utf-8")
    html, old, current = atlas(template, before, after, edited, decisions)
    args.output.mkdir(parents=True, exist_ok=True)
    (args.output / "ATLAS.html").write_text(html, encoding="utf-8", newline="\n")
    exports(args.output, before, after, old, current, edited, decisions)
    print(json.dumps({"edited": len(edited), "people": sum(a["size"] for a, _, _ in edited),
                      "decisions": Counter(status for _, status, _ in decisions),
                      "by_case": Counter(code for _, _, code in edited),
                      "atlas_sha256": sha256(html.encode("utf-8")).hexdigest()}, ensure_ascii=False))


if __name__ == "__main__":
    main()
