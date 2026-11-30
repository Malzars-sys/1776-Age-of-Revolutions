"""Check the Phase 7 data, dependencies, localization, tables and atlas."""

import argparse
from collections import Counter, defaultdict
import csv
from hashlib import sha256
import json
from pathlib import Path
import re
import subprocess

from APPLIQUER import HERE, MARK, NATIVE_ICON, PLAN, PREFIX, ROOT, STEM, parse, read_model, walk
from GENERER import FILTERS, MAJOR_CHRISTIAN, PHASE6, changed_cases, p2, p4

RENAMES = {"ainu", "edo", "formosan", "imerina", "luba", "lunda", "maori", "ryukyuan",
           "sakalava", "tahitian", "tongan"}
LOC_LINE = re.compile(r'(?m)^ ([\w]+):0 "((?:[^"\r\n\\]|\\.)*)"(?=\r?$)')
GROUP = "heritage_group_indigenous_american"
DEPS = {
    "common/character_templates/1776_world_rulers_r1.txt":
        {"rel:aor1776_cherokee_religion"},
    "common/history/characters/cleanup2c1 - non europe rulers 1776.txt":
        {"rel:aor1776_zaydi"},
    "common/government_types/04_theocracies.txt": {"rel:aor1776_zaydi"},
    "common/interest_groups/00_devout.txt": {"rel:aor1776_zaydi"},
    "events/law_events/state_atheism.txt": {"rel:aor1776_zaydi"},
    **dict.fromkeys(("common/decrees/00_decree.txt", "events/agitators_events/land_ownership_law_events.txt"),
                    {"rel:" + PREFIX + r for r, row in PLAN["religions"].items() if row[2]}),
}


def totals(model):
    pop = model["pops"]
    return dict(states=len({p["state"] for p in pop if p["size"]}), people=sum(p["size"] for p in pop),
                blocks=len(pop), conditional=sum(p["conditional"] for p in pop),
                cultures=len(model["cultures"]), religions=len(model["religions"]),
                animist=sum(p["size"] for p in pop if p["religion"] == "animist"))


def file_list():
    files = set(DEPS)
    files.update("common/history/pops/" + name + ".txt" for name in (
        "04_subsaharan_africa", "05_north_america", "10_india", "11_east_asia", "12_indonesia", "1776_hbc_indigenous",
    ))
    files.update("common/country_definitions/" + name + ".txt" for name in (
        "00_countries", "1776_hbc_indigenous", "1776_northwest_frontiers", "1776_r8_southern_nations",
    ))
    files.update(f"common/{folder}/{STEM}" for folder in (
        "cultures", "religions", "discrimination_traits", "discrimination_trait_groups",
        "modifier_type_definitions", "static_modifiers",
    ))
    files.update(f"localization/{lang}/1776_phase{index}_cultural_atlas_l_{lang}.yml"
                 for lang in ("french", "english") for index in range(2, 8))
    return sorted(files)


def world(before, after):
    assert not before["errors"] and not after["errors"]
    for item in ("states", "owners", "country_history", "laws", "duplicate", "replace_paths", "homelands"):
        assert before[item] == after[item], item
    for key, old in before["cultures"].items():
        new = dict(old)
        if key in PLAN["defaults"]:
            new.update(religion=PLAN["defaults"][key][1], source="mod/common/cultures/" + STEM)
        assert after["cultures"][key] == new, key
        assert new["religion"] in after["religions"]
    assert before["cultures"].keys() == after["cultures"].keys()
    for key, old in before["religions"].items():
        assert all(after["religions"][key][field] == value for field, value in old.items() if field not in {"fr", "en"})
    new = {PREFIX + key for key in PLAN["religions"]}
    assert after["religions"].keys() - before["religions"].keys() == new
    assert set(p4.labels(before, after)) == {PREFIX + key + "_religion" for key in RENAMES}
    for tag, old in before["countries"].items():
        new = dict(old)
        if tag in PLAN["state_faiths"]:
            new["declared_religion"] = PREFIX + PLAN["state_faiths"][tag]
        assert after["countries"][tag] == new, tag
        assert not new["declared_religion"] or new["declared_religion"] in after["religions"], tag
    assert before["countries"].keys() == after["countries"].keys()
    owners = set(map(tuple, after["owners"]))
    unmatched = [(p["state"], p["owner"], p["size"]) for p in after["pops"] if (p["state"], p["owner"]) not in owners]
    assert unmatched == [(p["state"], p["owner"], p["size"]) for p in before["pops"]
                         if (p["state"], p["owner"]) not in owners]
    for pop in after["pops"]:
        assert pop["religion"] in after["religions"] and pop["state"] in after["states"] and pop["owner"] in after["countries"]
    target = totals(after)
    assert target["blocks"] == 6797 and target["people"] == 837295986 and target["states"] == 677
    change = changed_cases(before, after)
    assert len(change) == 95 and sum(a["size"] for a, _, _ in change) == 1285828
    unexpected = [p for p, digest in before["hashes"].items()
                  if after["hashes"].get(p) != digest and p.removeprefix("mod/") not in file_list()]
    assert not unexpected, unexpected
    return change, dict(unmatched_blocks=len(unmatched), unmatched_nominal=sum(row[2] for row in unmatched))


def definitions(after, game):
    rels = after["religions"]
    icons = {v["icon"] for v in rels.values()}
    assert all((game / icon).is_file() or (ROOT / icon).is_file() for icon in icons)
    for short, (fr, en, group, color) in PLAN["religions"].items():
        key = PREFIX + short
        r = rels[key]
        assert (r["fr"], r["en"]) == (fr, en)
        heritage = r["heritage"]
        assert heritage in after["traits"] and r["group"] in after["groups"]
        if group:
            assert r["group"] == PREFIX + "religious_group_" + group and r["icon"] == NATIVE_ICON + "animist.dds"
        else:
            assert r["group"] == "heritage_group_abrahamic" and heritage == "heritage_islamic"
            assert set(r["taboos"]) == {"liquor", "wine"}
    assert len({rels[PREFIX + r]["heritage"] for r, v in PLAN["religions"].items() if v[2]}) == 12


def localizations(before, after, files):
    result = {}
    for language, field in (("french", "fr"), ("english", "en")):
        changes = {}
        rels = [name for name in files if name.startswith(f"localization/{language}/")]
        for name in rels:
            raw = (ROOT / name).read_bytes()
            assert raw.startswith(MARK) and raw.count(MARK) == 1, name
            content = raw.decode("utf-8-sig")
            assert content.startswith(f"l_{language}:")
            for key, value in LOC_LINE.findall(content):
                assert key not in changes, (language, key)
                changes[key] = value
        expected = set()
        for key in PLAN["groups"]:
            expected.add(PREFIX + "religious_group_" + key)
        for rel, (_, _, group, _) in PLAN["religions"].items():
            key = PREFIX + rel
            expected.add(key)
            if group:
                expected.add(PREFIX + "heritage_" + rel)
            expected.update((key + "_standard_of_living_modifier_positive", key + "_standard_of_living_modifier_negative",
                             f"modifier_state_{key}_standard_of_living_add", f"modifier_state_{key}_standard_of_living_add_desc"))
            assert changes[key] == after["religions"][key][field]
        for name in RENAMES:
            key = PREFIX + name + "_religion"
            heritage = after["religions"][key]["heritage"]
            assert changes[key] == changes[heritage] == after["religions"][key][field]
            assert changes[key] != before["religions"][key][field]
        assert expected <= changes.keys()
        all_sources = defaultdict(list)
        for path in (ROOT / f"localization/{language}").rglob("*.yml"):
            content = path.read_text(encoding="utf-8-sig")
            for key in re.findall(r"(?m)^\s*([\w]+):", content):
                if key in expected:
                    all_sources[key].append(path)
        assert all(len(all_sources[k]) == 1 for k in expected)
        result[language] = len(expected) + 2 * len(RENAMES)
    return result


def dependency_checks(files, game):
    for name in files:
        if not name.endswith(".txt"):
            continue
        raw = (ROOT / name).read_bytes()
        if name.endswith("/" + STEM):
            assert raw.startswith(MARK), name
        text = raw.decode("utf-8-sig")
        assert "\ufffd" not in text, name
        entries = parse(text)
        if name in DEPS:
            values = {node.value for node in walk(entries) if isinstance(node.value, str)}
            assert DEPS[name] <= values, name
    path = ROOT / f"common/cultures/{STEM}"
    vanilla = {n.key: n for n in parse((game / "common/cultures/00_cultures.txt").read_text(encoding="utf-8-sig"))
               if n.key in PLAN["defaults"]}
    overrides = parse(path.read_text(encoding="utf-8-sig"))
    assert {n.key for n in overrides} == {"REPLACE:" + k for k in vanilla}

    def identity(node):
        return (node.key, node.op, [identity(n) for n in node.children()] if isinstance(node.value, list) else node.value)
    for node in overrides:
        current = node.children()
        old = vanilla[node.key.split(":")[1]].children()
        assert [identity(n) for n in current if n.key != "religion"] == [identity(n) for n in old if n.key != "religion"]


def statics(after, before, files, game):
    dependency_checks(files, game)
    loc = localizations(before, after, files)
    check = subprocess.run(["git", "-c", "core.safecrlf=false", "diff", "--check"], capture_output=True, text=True, cwd=ROOT)
    assert check.returncode == 0, (check.stdout, check.stderr)
    return loc


def atlas_and_tables():
    archive = p2.EMBED.search((PHASE6 / "ATLAS.html").read_text(encoding="utf-8"))[2]
    path = HERE / "ATLAS.html"
    text = path.read_text(encoding="utf-8")
    data = json.loads(p2.EMBED.search(text)[2])
    for key, scenario in json.loads(archive)["scenarios"].items():
        assert data["scenarios"][key] == scenario
    assert data["filters7"] == FILTERS
    assert len(data["scenarios"]) == 10
    assert data["scenarios"]["phase6local"]["states"]["STATE_ARIZONA"]["total"] == 38283
    assert data["scenarios"]["phase7"]["states"]["STATE_ARIZONA"]["total"] == 38283
    assert sum(len(row.get("exact", [])) for row in data["changes7"].values()) == 95
    for filter_key in FILTERS:
        assert text.count(f'value="{filter_key}"') == 1
    with (HERE / "AUDIT_RELIGIONS_MAJEURES.tsv").open(encoding="utf-8", newline="") as file:
        rows = list(csv.DictReader(file, delimiter="\t"))
        assert len(rows) == 6797 and len({row["état"] for row in rows}) == 677
    with (HERE / "POP_CHRETIENS_AUTOCHTONES.tsv").open(encoding="utf-8", newline="") as file:
        native = list(csv.DictReader(file, delimiter="\t"))
    assert [row for row in rows if (row["groupe_culturel"] == GROUP or row["culture"] == "aor1776_garifuna")
            and row["religion_6_locale"] in MAJOR_CHRISTIAN] == native

    result = subprocess.run(["node", str(HERE / "VERIFIER_ATLAS.cjs"), str(path)], check=True, capture_output=True, text=True)
    return dict(scenarios=len(data["scenarios"]), javascript=result.stdout.strip(),
                native_christian_blocks=len(native), native_christian_status=dict(Counter(r["statut"] for r in native)))


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("before", type=Path)
    cli.add_argument("after", type=Path)
    cli.add_argument("--game", type=Path, default=Path("C:/Games/Victoria 3/game"))
    cli.add_argument("--steam", type=Path)
    args = cli.parse_args()
    before, after = read_model(args.before), read_model(args.after)
    changed, ownership = world(before, after)
    legacy = json.loads((PHASE6 / "VALIDATION_STATIQUE.json").read_text(encoding="utf-8"))
    assert legacy["status"] == "IMPLEMENTED_READY_FOR_RUNTIME_VALIDATION"
    definitions(after, args.game)
    files = file_list()
    loc = statics(after, before, files, args.game)
    atlas = atlas_and_tables()
    steam = None
    if args.steam:
        alternate = read_model(args.steam)
        for key in ("cultures", "religions", "countries", "owners", "pops", "traits", "groups", "laws"):
            comparable = alternate[key] == after[key]
            assert comparable, ("Steam", key)
        steam = totals(alternate)
    version = json.loads((args.game.parent / "launcher/launcher-settings.json").read_text(encoding="utf-8-sig"))["rawVersion"]
    since = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=ROOT, text=True).strip()
    hashes = {name: sha256((ROOT / name).read_bytes()).hexdigest() for name in files}
    results = dict(status="PASS_STATIC", runtime="NOT_RUN", game=version, head=since, steam=steam,
                   before=totals(before), after=totals(after), ownership=ownership,
                   changed_pops=len(changed), changed_people=sum(a["size"] for a, _, _ in changed),
                   state_religion_overrides=len(PLAN["state_faiths"]), localization=loc,
                   atlas=atlas, game_files_sha256=hashes)
    (HERE / "VALIDATION_STATIQUE.json").write_text(json.dumps(results, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    p2.table(HERE / "FICHIERS.tsv", ("fichier", "SHA256_avant_quand_relevé", "SHA256_après", "nature"),
             ([name, before["hashes"].get("mod/" + name, ""), digest, "données du mod"]
              for name, digest in hashes.items()))
    print(json.dumps({k: v for k, v in results.items() if k != "game_files_sha256"}, ensure_ascii=False))


if __name__ == "__main__":
    main()
