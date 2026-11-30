"""Apply Phase 8 to the independently audited Phase 7 starting data."""

import argparse
from collections import defaultdict
import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.append(str(HERE.parent / "PHASE_7"))
from APPLIQUER import Patch, ROOT, edit, field, parse, read_model, walk

PLAN = json.loads((HERE / "PLAN.json").read_text(encoding="utf-8"))
PREFIX = "aor1776_"
STEM = "zz_1776_phase8_cultural_atlas.txt"


def location(record):
    return record["source"], record["line"]


def select_pops(model):
    indexed = defaultdict(list)
    for pop in model["pops"]:
        indexed[tuple(pop[key] for key in ("state", "owner", "culture", "size"))].append(pop)
    cases = {}
    owners = set(map(tuple, model["owners"]))
    for code, state, tag, culture, size, new_culture, new_faith in PLAN["pops"]:
        pop, = indexed[state, tag, culture, size]
        assert location(pop) not in cases and not pop["conditional"]
        assert (state, tag) in owners and pop["source"].startswith("mod/")
        cases[location(pop)] = pop, code, new_culture, new_faith
    return cases


def patch_pops(patch, model):
    files = defaultdict(dict)
    for (source, line), case in select_pops(model).items():
        files[source.removeprefix("mod/")][line] = case
    for rel, pending in files.items():
        raw = patch.read(rel)
        changes = []
        for node in walk(parse(raw)):
            if node.key != "create_pop":
                continue
            line = raw.count("\n", 0, node.start) + 1
            if line not in pending:
                continue
            record, _, culture, religion = pending.pop(line)
            assert node.one("culture") == record["culture"] and int(node.one("size")) == record["size"]
            if culture:
                changes.append(field(raw, node, "culture", culture, record["culture"]))
            if religion:
                changes.append(field(raw, node, "religion", religion, record["declared_religion"], "size"))
        assert not pending
        patch.stage(rel, edit(raw, changes))


def patch_defaults(patch, model):
    files = defaultdict(dict)
    for culture, (old, new, count, people) in PLAN["defaults"].items():
        definition = model["cultures"][culture]
        assert definition["religion"] == old and definition["source"].startswith("mod/")
        records = [p for p in model["pops"] if p["culture"] == culture and not p["declared_religion"]]
        assert (len(records), sum(p["size"] for p in records)) == (count, people)
        files[definition["source"].removeprefix("mod/")][culture] = old, new
    for rel, values in files.items():
        raw = patch.read(rel)
        changes = []
        for node in parse(raw):
            if node.key in values:
                old, new = values.pop(node.key)
                changes.append(field(raw, node, "religion", new, old))
        assert not values
        patch.stage(rel, edit(raw, changes))


def patch_countries(patch, model):
    files = defaultdict(dict)
    for tag, rule in PLAN["states"].items():
        country = model["countries"][tag]
        assert country["source"].startswith("mod/") and country["declared_religion"] == rule[0]
        files[country["source"].removeprefix("mod/")][tag] = rule
    for rel, values in files.items():
        raw = patch.read(rel)
        changes = []
        for node in parse(raw):
            tag = node.key.removeprefix("REPLACE:")
            if tag not in values:
                continue
            old, religion, cultures = values.pop(tag)
            if religion:
                changes.append(field(raw, node, "religion", religion, old, "capital"))
            if cultures:
                entry, = node.children("cultures")
                changes.append((entry.start, entry.end, "cultures = { " + " ".join(cultures) + " }"))
        assert not values
        patch.stage(rel, edit(raw, changes))


def patch_homelands(patch, model):
    rel = "common/history/states/00_states.txt"
    raw = patch.read(rel)
    changes = []
    states = {node.key[2:]: node for node in walk(parse(raw)) if node.key.startswith("s:STATE_")}
    for state, rule in PLAN["homelands"].items():
        node = states[state]
        old = {h["culture"] for h in model["homelands"] if
               h["state"] == state and h["action"] == "add_homeland"}
        assert set(rule["remove"]) <= old and not old.intersection(rule["add"])
        anchors = node.children("add_homeland")
        for entry in anchors:
            if entry.value.removeprefix("cu:") in rule["remove"]:
                start = raw.rfind("\n", 0, entry.start) + 1
                end = raw.index("\n", entry.end) + 1
                assert not raw[start:entry.start].strip() and not raw[entry.end:end].strip()
                changes.append((start, end, ""))
        anchor = anchors[-1]
        offset = raw.rfind("\n", 0, anchor.start) + 1
        indent = raw[offset:anchor.start]
        eol = "\r\n" if "\r\n" in raw else "\n"
        addition = "".join(indent + "add_homeland = cu:" + key + eol for key in rule["add"])
        changes.append((offset, offset, addition))
    patch.stage(rel, edit(raw, changes))


def patch_consumers(patch):
    rel = "common/character_templates/1776_world_rulers_r1.txt"
    raw = patch.read(rel)
    ruler, = (node for node in parse(raw) if node.key == "aor1776_wr1_c81")
    change = field(raw, ruler, "religion", "rel:aor1776_garifuna_religion", "rel:animist")
    patch.stage(rel, edit(raw, [change]))
    # Carry over the existing eligibility when a previously generic Indigenous state faith is specialized.
    for rel in ("common/decrees/00_decree.txt", "events/agitators_events/land_ownership_law_events.txt"):
        raw = patch.read(rel)
        old = "country_has_state_religion = rel:animist"
        assert raw.count(old) == 1
        start = raw.index(old)
        indent = raw[raw.rfind("\n", 0, start) + 1:start]
        eol = "\r\n" if "\r\n" in raw else "\n"
        assert not indent.strip()
        updated = old + "".join(eol + indent + f"country_has_state_religion = rel:{PREFIX}{key}"
                                for key, spec in PLAN["religions"].items() if spec[2])
        patch.stage(rel, raw.replace(old, updated, 1))


def definitions(patch, game):
    files = defaultdict(list)
    labels = {}

    def add(folder, key, content):
        files[folder].append(f"{key} = {{\n{content}\n}}")

    for key, (fr, en, own, icon, color, _, _) in PLAN["religions"].items():
        faith = PREFIX + key
        heritage = PREFIX + "heritage_" + key if own else "heritage_christian"
        if own:
            group = PREFIX + "religious_group_" + own
            add("discrimination_traits", heritage, f"\ttype = heritage\n\ttrait_group = {group}")
            add("discrimination_trait_groups", group, "\ttype = heritage")
            labels[heritage] = labels[group] = fr, en
        icon_path = f"gfx/interface/icons/religion_icons/{icon}.dds"
        assert (game / icon_path).is_file()
        rgb = " ".join(map(str, color))
        add("religions", faith, f'\ticon = "{icon_path}"\n\theritage = {heritage}\n\tcolor = {{ {rgb} }}')
        labels[faith] = fr, en
        modifier = f"state_{faith}_standard_of_living_add"
        add("modifier_type_definitions", modifier, "\tdecimals = 1\n\tcolor = good\n\tgame_data = { ai_value = 0 }")
        living = f"Niveau de vie · {fr}", f"Standard of living · {en}"
        labels["modifier_" + modifier] = living
        labels["modifier_" + modifier + "_desc"] = (
            "Modifie le [concept_sol] des adeptes dans cet [concept_state].",
            "Changes adherents’ [concept_sol] in this [concept_state].",
        )
        for sign, value in (("positive", 1), ("negative", -1)):
            static = f"{faith}_standard_of_living_modifier_{sign}"
            add("static_modifiers", static, f'\ticon = "gfx/interface/icons/timed_modifier_icons/modifier_flag_{sign}.dds"'
                f"\n\t{modifier} = {value}")
            labels[static] = living

    for key, (fr, en, heritage, group, religion, color, names) in PLAN["cultures"].items():
        language = key.replace(PREFIX, PREFIX + "language_", 1)
        text = "\ttype = language" + (f"\n\ttrait_group = {group}" if group else "")
        add("discrimination_traits", language, text)
        rgb = " ".join(map(str, color))
        listed = " ".join(f'"{name}"' for name in names)
        names_field = f"\n\tmale_common_first_names = {{ {listed} }}" if names else ""
        add("cultures", key, f"\tcolor = {{ {rgb} }}\n\treligion = {religion}\n\theritage = {heritage}"
            f"\n\tlanguage = {language}\n\ttraditions = {{ }}{names_field}")
        labels[key] = fr, en
        labels[language] = ("Mapudungun", "Mapudungun") if key == "aor1776_mapuche" else (fr, en)

    for folder, lines in files.items():
        patch.add(f"common/{folder}/{STEM}", "\n\n".join(lines) + "\n")
    for index, language in enumerate(("french", "english")):
        lines = [f"l_{language}:"] + [f' {key}:0 "{values[index]}"' for key, values in labels.items()]
        patch.add(f"localization/{language}/1776_phase8_cultural_atlas_l_{language}.yml", "\n".join(lines) + "\n")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("baseline", type=Path)
    parser.add_argument("--game", type=Path, default=Path("C:/Games/Victoria 3/game"))
    parser.add_argument("--apply", action="store_true")
    args = parser.parse_args()
    model = read_model(args.baseline)
    patch = Patch(model)
    patch_pops(patch, model)
    patch_defaults(patch, model)
    patch_countries(patch, model)
    patch_homelands(patch, model)
    patch_consumers(patch)
    definitions(patch, args.game)
    for path, old, new in patch.log():
        print(path, old, new, sep="\t")
    if args.apply:
        patch.apply()


if __name__ == "__main__":
    main()
