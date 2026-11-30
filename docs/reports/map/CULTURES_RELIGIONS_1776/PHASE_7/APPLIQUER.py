"""Apply Phase 7's sourced decisions to the verified pre-phase runtime data."""

from argparse import ArgumentParser
from collections import defaultdict
from hashlib import sha256
import gzip
import json
from pathlib import Path
import re
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[4]
sys.path.insert(0, str(ROOT / "tools"))
from validate_diplomacy_ottoman_1776 import parse, walk

PLAN = json.loads((HERE / "PLAN.json").read_text(encoding="utf-8"))
PREFIX = "aor1776_"
STEM = "zz_1776_phase7_cultural_atlas.txt"
NATIVE_ICON = "gfx/interface/icons/religion_icons/"
MARK = b"\xef\xbb\xbf"


def read_model(path):
    if path.suffix == ".gz":
        with gzip.open(path, "rt", encoding="utf-8") as handle:
            return json.load(handle)
    return json.loads(path.read_text(encoding="utf-8"))


def select(model):
    cases = {}
    for rule in PLAN["rules"]:
        candidates = [pop for pop in model["pops"]
                      if pop["culture"] in rule["culture"] and pop["religion"] == rule["before"]
                      and pop["owner"] in rule["owners"] and pop["state"] in rule["states"]]
        assert len(candidates) == rule["blocks"], (rule, candidates)
        assert sum(p["size"] for p in candidates) == rule["persons"], (rule, candidates)
        for pop in candidates:
            identity = (pop["source"], pop["line"])
            assert identity not in cases and not pop["conditional"], (rule, pop)
            cases[identity] = rule
    return cases


def field(raw, node, field_name, value, expected, before_key=None):
    entries = node.children(field_name)
    assert len(entries) <= 1 and node.one(field_name) == expected, (node.key, field_name, expected)
    if entries:
        old = entries[0]
        return old.start, old.end, f"{field_name} = {value}"
    if before_key:
        offset = node.children(before_key)[0].start
        start = raw.rfind("\n", 0, offset) + 1
        prefix = raw[start:offset]
        linebreak = "\r\n" if "\r\n" in raw else "\n"
        separator = linebreak + prefix if not prefix.strip() else " "
        return offset, offset, f"{field_name} = {value}{separator}"
    return node.end - 1, node.end - 1, f" {field_name} = {value} "


def edit(raw, changes):
    for start, end, replacement in sorted(changes, reverse=True):
        raw = raw[:start] + replacement + raw[end:]
    return raw


class Patch:
    def __init__(self, model):
        self.hashes = model["hashes"]
        self.original = {}
        self.updated = {}

    def read(self, rel):
        path = ROOT / rel
        data = path.read_bytes()
        expected = self.hashes.get("mod/" + rel)
        if expected:
            assert sha256(data).hexdigest() == expected, f"{rel} changed since audit"
        self.original[path] = data
        return data.decode("utf-8-sig")

    def stage(self, rel, text):
        path = ROOT / rel
        data = self.original[path]
        encoding = "utf-8-sig" if data.startswith(MARK) else "utf-8"
        self.updated[path] = text.encode(encoding)

    def add(self, rel, text):
        path = ROOT / rel
        assert not path.exists(), path
        self.original[path] = None
        self.updated[path] = text.encode("utf-8-sig")

    def log(self):
        for path in sorted(self.updated):
            yield (path.relative_to(ROOT).as_posix(),
                   sha256(self.original[path]).hexdigest() if self.original[path] is not None else "",
                   sha256(self.updated[path]).hexdigest())

    def apply(self):
        for path, data in self.original.items():
            assert (path.read_bytes() if path.exists() else None) == data, path
        for path, data in self.updated.items():
            path.write_bytes(data)


def patch_pops(patch, model, cases):
    by_source = defaultdict(dict)
    owners = set(map(tuple, model["owners"]))
    for record in model["pops"]:
        source, line = record["source"], record["line"]
        rule = cases.get((source, line))
        if rule:
            assert source.startswith("mod/") and (record["state"], record["owner"]) in owners, record
            assert line not in by_source[source], record
            by_source[source][line] = record, rule
    for source, entries in by_source.items():
        rel = source.removeprefix("mod/")
        raw = patch.read(rel)
        changes = []
        for node in walk(parse(raw)):
            if node.key != "create_pop":
                continue
            line = raw.count("\n", 0, node.start) + 1
            if line in entries:
                record, rule = entries.pop(line)
                assert node.one("culture") == record["culture"] and int(node.one("size")) == record["size"]
                changes.append(field(raw, node, "religion", rule["after"], record["declared_religion"], "size"))
        assert not entries, entries
        patch.stage(rel, edit(raw, changes))


def patch_defaults(patch, model, game):
    chunks = []
    for culture, (old, new, blocks, persons) in PLAN["defaults"].items():
        row = model["cultures"][culture]
        assert row["religion"] == old and row["source"].startswith("native/")
        pops = [p for p in model["pops"] if p["culture"] == culture and not p["declared_religion"]]
        assert len(pops) == blocks and sum(p["size"] for p in pops) == persons
        raw = (game / row["source"].removeprefix("native/")).read_bytes().decode("utf-8-sig")
        node, = (entry for entry in parse(raw) if entry.key == culture)
        change = field(raw, node, "religion", new, old)
        offset = node.start
        text = raw[offset:node.end]
        chunk = edit(text, [(change[0] - offset, change[1] - offset, change[2])])
        chunks.append("REPLACE:" + chunk.replace("\r\n", "\n"))
    patch.add("common/cultures/" + STEM, "\n\n".join(chunks) + "\n")


def patch_states(patch, model):
    by_source = defaultdict(dict)
    for tag, religion in PLAN["state_faiths"].items():
        source = model["countries"][tag]["source"]
        assert source.startswith("mod/") and any(owner == tag for _, owner in model["owners"]), tag
        by_source[source][tag] = PREFIX + religion
    for source, entries in by_source.items():
        rel = source.removeprefix("mod/")
        raw = patch.read(rel)
        changes = []
        for node in parse(raw):
            tag = node.key.removeprefix("REPLACE:")
            if tag in entries:
                expected = model["countries"][tag]["declared_religion"]
                if tag == "ZAI":
                    old = "#   religion = Technically Sunni at game start, but if it re-emerges, it should be Shiite"
                    assert old in raw[node.start:node.end] and expected is None
                    offset = raw.index(old, node.start, node.end)
                    changes.append((offset, offset + len(old), f"religion = {entries.pop(tag)}"))
                else:
                    changes.append(field(raw, node, "religion", entries.pop(tag), expected, "capital"))
        assert not entries, entries
        patch.stage(rel, edit(raw, changes))


def change_pattern(patch, rel, pattern, replacement, count):
    raw = patch.read(rel)
    updated, matches = re.subn(pattern, replacement, raw, flags=re.M)
    assert matches == count, (rel, pattern, matches)
    patch.stage(rel, updated)


def patch_dependencies(patch):
    def add_native_faiths(match):
        indent, eol = match.groups()
        extra = "".join(indent + f"country_has_state_religion = rel:{PREFIX}{key}" + eol
                        for key, (_, _, group, _) in PLAN["religions"].items() if group)
        return match[0] + extra

    for rel in ("common/decrees/00_decree.txt", "events/agitators_events/land_ownership_law_events.txt"):
        change_pattern(patch, rel, r"^(\t+)country_has_state_religion = rel:animist(\r?\n)", add_native_faiths, 1)

    shia = "country_has_state_religion = rel:shiite"
    zaidi = "country_has_state_religion = rel:aor1776_zaydi"
    change_pattern(patch, "common/government_types/04_theocracies.txt", rf"^(\t+){shia}(?=\r?$)",
                   lambda m: m[1] + f"OR = {{ {shia} {zaidi} }}", 2)
    change_pattern(patch, "events/law_events/state_atheism.txt", rf"^(\t+){shia}(\r?\n)",
                   lambda m: m[0] + m[1] + zaidi + m[2], 2)

    rel = "common/interest_groups/00_devout.txt"
    raw = patch.read(rel)
    updated, n = re.subn(rf"^(\t{{7}}){shia}(\r?\n)", lambda m: m[0] + m[1] + zaidi + m[2], raw, flags=re.M)
    assert n == 1, n
    updated, n = re.subn(rf"^(\t{{4}}){shia}(?=\r?$)", lambda m: m[1] + f"OR = {{ {shia} {zaidi} }}", updated, flags=re.M)
    assert n == 1, n
    updated, n = re.subn(r"^(\t+)owner\.religion = rel:shiite(\r?\n)",
                         lambda m: m[0] + m[1] + "owner.religion = rel:aor1776_zaydi" + m[2], updated, flags=re.M)
    assert n == 1, n
    patch.stage(rel, updated)

    rel = "common/history/characters/cleanup2c1 - non europe rulers 1776.txt"
    raw = patch.read(rel)
    zai, = (n for n in walk(parse(raw)) if n.key == "c:ZAI")
    character, = zai.children("create_character")
    assert character.one("first_name") == "CLEANUP2C1_NAME_ZAI"
    patch.stage(rel, edit(raw, [field(raw, character, "religion", "rel:aor1776_zaydi", None, "ruler")]))

    rel = "common/character_templates/1776_world_rulers_r1.txt"
    raw = patch.read(rel)
    che, = (n for n in parse(raw) if n.key == "aor1776_wr1_che")
    patch.stage(rel, edit(raw, [field(raw, che, "religion", "rel:aor1776_cherokee_religion", "rel:animist")]))


def new_definitions(patch, game):
    religions, traits, groups, modifiers, static = [], [], [], [], []
    loc = {"french": ["l_french:"], "english": ["l_english:"]}
    for key, (fr, en) in PLAN["groups"].items():
        group = PREFIX + "religious_group_" + key
        groups.append(f"{group} = {{\n\ttype = heritage\n}}")
        for target, label in zip(loc.values(), (fr, en), strict=True):
            target.append(f' {group}:0 "{label}"')
    for key, (fr, en, group, color) in PLAN["religions"].items():
        name = PREFIX + key
        heritage = PREFIX + "heritage_" + key if group else "heritage_islamic"
        if group:
            traits.append(f"{heritage} = {{\n\ttype = heritage\n\ttrait_group = {PREFIX}religious_group_{group}\n}}")
        icon = NATIVE_ICON + ("animist.dds" if group else "shiite.dds")
        assert (game / icon).is_file()
        color = " ".join(f"{component:.2f}" for component in color)
        taboo = "\n\ttaboos = { liquor wine }" if not group else ""
        religions.append(f'{name} = {{\n\ticon = "{icon}"\n\theritage = {heritage}\n\tcolor = {{ {color} }}{taboo}\n}}')
        mod = f"state_{name}_standard_of_living_add"
        modifiers.append(f"{mod} = {{\n\tdecimals = 1\n\tcolor = good\n\tgame_data = {{ ai_value = 0 }}\n}}")
        for sign, value in (("positive", 1), ("negative", -1)):
            static.append(f'{name}_standard_of_living_modifier_{sign} = {{\n'
                          f'\ticon = "gfx/interface/icons/timed_modifier_icons/modifier_flag_{sign}.dds"\n'
                          f'\t{mod} = {value}\n}}')
        for index, (target, label) in enumerate(zip(loc.values(), (fr, en), strict=True)):
            living = "Niveau de vie" if index == 0 else "Standard of living"
            desc = ("Modifie le niveau de vie des adeptes dans cet État." if index == 0
                    else "Changes adherents’ standard of living in this state.")
            for label_key in [name] + ([heritage] if group else []):
                target.append(f' {label_key}:0 "{label}"')
            for sign in ("positive", "negative"):
                target.append(f' {name}_standard_of_living_modifier_{sign}:0 "{living} · {label}"')
            target.extend((f' modifier_{mod}:0 "{living} · {label}"', f' modifier_{mod}_desc:0 "{desc}"'))
    for folder, entries in {
        "religions": religions, "discrimination_traits": traits,
        "discrimination_trait_groups": groups, "modifier_type_definitions": modifiers,
        "static_modifiers": static,
    }.items():
        patch.add(f"common/{folder}/{STEM}", "\n\n".join(entries) + "\n")
    for language, entries in loc.items():
        patch.add(f"localization/{language}/1776_phase7_cultural_atlas_l_{language}.yml",
                  "\n".join(entries) + "\n")


def main():
    cli = ArgumentParser(description=__doc__)
    cli.add_argument("baseline", type=Path)
    cli.add_argument("--game", type=Path, default=Path("C:/Games/Victoria 3/game"))
    cli.add_argument("--apply", action="store_true")
    args = cli.parse_args()
    before = read_model(args.baseline)
    patch = Patch(before)
    patch_pops(patch, before, select(before))
    patch_defaults(patch, before, args.game)
    patch_states(patch, before)
    patch_dependencies(patch)
    new_definitions(patch, args.game)
    for row in patch.log():
        print("\t".join(row))
    if args.apply:
        patch.apply()


if __name__ == "__main__":
    main()
