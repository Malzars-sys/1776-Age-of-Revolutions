"""Verify script, localization, population and atlas invariants on both installed versions."""

import argparse
from collections import Counter
from hashlib import sha256
import json
from pathlib import Path
import re
import subprocess

from APPLIQUER_PHASE_8 import HERE, PLAN, PREFIX, ROOT, STEM, parse, read_model, walk
from GENERER import SUMMARY_EXPECTED, audit, p2, population_delta, summary

BOM = b"\xef\xbb\xbf"
LOC = re.compile(r'^ ([\w]+):0 "((?:[^"\\]|\\.)*)"$')
CANONICAL = Path("C:/Games/Victoria 3/game")
STEAM = Path("C:/Program Files (x86)/Steam/steamapps/common/Victoria 3/game")
EXTRA_FILES = (
    "common/character_templates/1776_world_rulers_r1.txt",
    "common/decrees/00_decree.txt",
    "events/agitators_events/land_ownership_law_events.txt",
)


def verify_world(before, after):
    baseline, current = summary(before), summary(after)
    assert baseline == SUMMARY_EXPECTED
    for key in ("nominal", "blocks", "states", "orphan_blocks", "orphan_people"):
        assert baseline[key] == current[key], key
    assert before["owners"] == after["owners"]
    assert before["country_history"] == after["country_history"]
    assert before["laws"] == after["laws"] and before["states"] == after["states"]
    assert set(before["cultures"]) | set(PLAN["cultures"]) == set(after["cultures"])
    assert set(before["religions"]) | {PREFIX + key for key in PLAN["religions"]} == set(after["religions"])
    assert not after["errors"]
    assert after["duplicate"] == before["duplicate"]
    for key, definition in before["cultures"].items():
        expected = dict(definition)
        if key in PLAN["defaults"]:
            expected["religion"] = PLAN["defaults"][key][1]
        assert after["cultures"][key] == expected, key
    for key, definition in before["countries"].items():
        expected = dict(definition)
        if key in PLAN["states"]:
            _, faith, cultures = PLAN["states"][key]
            expected["declared_religion"] = faith or expected["declared_religion"]
            expected["cultures"] = cultures or expected["cultures"]
        assert after["countries"][key] == expected, key

    def homelands(model):
        return Counter((p["state"], p["culture"], p["action"], p["conditional"], p["source"])
                       for p in model["homelands"])

    old, new = homelands(before), homelands(after)
    source = "mod/common/history/states/00_states.txt"
    for state, rules in PLAN["homelands"].items():
        for action, expected in (("add", 1), ("remove", -1)):
            for key in rules[action]:
                row = state, key, "add_homeland", False, source
                assert new[row] - old[row] == expected
                old[row] += expected
    assert old == new
    return population_delta(before, after)


def verify_definitions(model, game):
    new_faiths = {PREFIX + key for key in PLAN["religions"]}
    new_cultures = set(PLAN["cultures"])
    for key, definition in PLAN["religions"].items():
        fr, en, own, icon, *_ = definition
        faith = model["religions"][PREFIX + key]
        expected_heritage = PREFIX + "heritage_" + key if own else "heritage_christian"
        expected_group = PREFIX + "religious_group_" + own if own else "heritage_group_abrahamic"
        assert (faith["fr"], faith["en"], faith["heritage"], faith["group"]) == (fr, en, expected_heritage, expected_group)
        assert model["traits"][expected_heritage]["group"] == expected_group
        assert model["groups"][expected_group]["type"] == "heritage"
        assert faith["icon"].endswith("/" + icon + ".dds") and (game / faith["icon"]).is_file()
    for key, (fr, en, heritage, language_group, religion, _, _) in PLAN["cultures"].items():
        definition = model["cultures"][key]
        assert (definition["fr"], definition["en"], definition["heritage"], definition["language_group"],
                definition["religion"]) == (fr, en, heritage, language_group, religion)
        assert model["traits"][definition["language"]]["type"] == "language"
        assert model["traits"][heritage]["type"] == "heritage"
        if language_group:
            assert model["groups"][language_group]["type"] == "language"
        assert religion in model["religions"]
    for pop in model["pops"]:
        assert pop["culture"] in model["cultures"] and pop["religion"] in model["religions"]
    for country in model["countries"].values():
        assert set(country["cultures"]) <= model["cultures"].keys()
        assert not country["declared_religion"] or country["declared_religion"] in model["religions"]
    for homeland in model["homelands"]:
        assert homeland["culture"] in model["cultures"]

    custom = new_faiths | new_cultures | {k for k, d in model["traits"].items() if d["source"].endswith(STEM)}
    custom |= {k for k, d in model["groups"].items() if d["source"].endswith(STEM)}
    for faith in new_faiths:
        custom.update((f"modifier_state_{faith}_standard_of_living_add",
                       f"modifier_state_{faith}_standard_of_living_add_desc",
                       f"{faith}_standard_of_living_modifier_positive",
                       f"{faith}_standard_of_living_modifier_negative"))
    for language in ("french", "english"):
        new = ROOT / f"localization/{language}/1776_phase8_cultural_atlas_l_{language}.yml"
        body = new.read_bytes()
        assert body.startswith(BOM) and body.count(BOM) == 1
        heading, *lines = body.decode("utf-8-sig").splitlines()
        assert heading == "l_" + language + ":"
        assert set(LOC.fullmatch(line)[1] for line in lines) == custom and len(lines) == len(custom)
        pattern = re.compile(r"(?m)^\s*([\w]+):")
        for directory in (game / "localization" / language, ROOT / "localization" / language):
            for path in directory.rglob("*.yml"):
                if path != new:
                    assert not custom.intersection(pattern.findall(path.read_text(encoding="utf-8-sig"))), path
        text = (game / f"common/game_concepts/00_game_concepts.txt").read_text(encoding="utf-8-sig")
        concepts = {node.key for node in parse(text)}
        for concept in re.findall(r"\[(concept_\w+)\]", body.decode("utf-8-sig")):
            assert concept in concepts
    return len(custom)


def runtime_files(before, after):
    files = {path.removeprefix("mod/") for path, digest in after["hashes"].items()
             if path.startswith("mod/common/") and before["hashes"].get(path) != digest}
    files.update(EXTRA_FILES)
    for area in ("modifier_type_definitions", "static_modifiers"):
        files.add(f"common/{area}/{STEM}")
    files.update(f"localization/{lang}/1776_phase8_cultural_atlas_l_{lang}.yml" for lang in ("french", "english"))
    for rel in files:
        content = (ROOT / rel).read_bytes()
        text = content.decode("utf-8-sig")
        assert "\ufffd" not in text and "\x00" not in text
        if rel.endswith(".txt"):
            nodes = parse(text)
            assert nodes
            if rel.endswith(STEM):
                assert content.startswith(BOM)
                assert len(nodes) == len({n.key for n in nodes})
    for rel in EXTRA_FILES[1:]:
        values = {n.value for n in walk(parse((ROOT / rel).read_text(encoding="utf-8-sig")))
                  if n.key == "country_has_state_religion"}
        assert {f"rel:{PREFIX}{k}" for k, spec in PLAN["religions"].items() if spec[2]} <= values
    rulers = parse((ROOT / EXTRA_FILES[0]).read_text(encoding="utf-8-sig"))
    c81, = (ruler for ruler in rulers if ruler.key == "aor1776_wr1_c81")
    assert c81.one("religion") == "rel:aor1776_garifuna_religion"
    return sorted(files)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("before", type=Path)
    parser.add_argument("after", type=Path)
    parser.add_argument("steam_before", type=Path)
    parser.add_argument("steam_after", type=Path)
    args = parser.parse_args()
    before, after = read_model(args.before), read_model(args.after)
    steam_before, steam_after = read_model(args.steam_before), read_model(args.steam_after)
    versions = []
    for game, start, end in ((CANONICAL, before, after), (STEAM, steam_before, steam_after)):
        version = json.loads((game.parent / "launcher/launcher-settings.json").read_text(encoding="utf-8-sig"))["rawVersion"]
        changes = verify_world(start, end)
        versions.append(dict(version=version, before=summary(start), after=summary(end),
                             bilingual_keys=verify_definitions(end, game)))
    assert [(k, a["culture"], b["culture"], a["religion"], b["religion"]) for k, (a, b, _) in changes.items()] == [
        (k, a["culture"], b["culture"], a["religion"], b["religion"])
        for k, (a, b, _) in population_delta(before, after).items()]
    tracked = audit(before, after, population_delta(before, after))
    statuses = Counter(r[3] for r in tracked if r[2])
    assert sum(statuses.values()) == 952
    files = runtime_files(before, after)
    atlas = subprocess.check_output(["node", str(HERE / "VERIFIER_ATLAS.cjs"), str(HERE / "ATLAS.html"),
                                     str(HERE.parent / "PHASE_7" / "ATLAS.html")], text=True, cwd=ROOT).strip()
    subprocess.run(["git", "--no-optional-locks", "-c", "core.safecrlf=false", "diff", "--check"], cwd=ROOT, check=True)
    report = dict(status="PASS_STATIC", runtime="NOT_RUN", game_versions=versions,
                  population_blocks_modified=len(changes), affected_population=sum(a["size"] for a, _, _ in changes.values()),
                  flags_phase_7=statuses, atlas=atlas, diff_check="PASS")
    hashes = {rel: sha256((ROOT / rel).read_bytes()).hexdigest() for rel in files}
    documents = sorted(path.relative_to(ROOT).as_posix() for path in HERE.iterdir() if path.is_file()
                       and path.name not in {"VALIDATION_STATIQUE.json", "FICHIERS.tsv"})
    p2.table(HERE / "FICHIERS.tsv", ("fichier", "type", "sha256"),
             [(path, "jeu", digest) for path, digest in hashes.items()] +
             [(path, "documentation", sha256((ROOT / path).read_bytes()).hexdigest()) for path in documents])
    report["game_files_sha256"] = hashes
    (HERE / "VALIDATION_STATIQUE.json").write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n",
                                                  encoding="utf-8", newline="\n")
    print(json.dumps({key: value for key, value in report.items() if key != "game_files_sha256"}, ensure_ascii=False))


if __name__ == "__main__":
    main()
