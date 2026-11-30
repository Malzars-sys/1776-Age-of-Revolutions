"""Verify that the Phase 5 scripts make only the documented changes to the audited world."""
import argparse
from collections import Counter
import hashlib
import importlib.util
import json
from pathlib import Path
import re
import subprocess

ROOT = Path(__file__).resolve().parent
REPO = ROOT.parents[4]
spec = importlib.util.spec_from_file_location("phase3_validator", ROOT.parent / "PHASE_3/VALIDER.py")
p3 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(p3)

PARSI = "aor1776_parsi"
NYINGMA = "aor1776_nyingma"
LUBA = "aor1776_luba_religion"
LUNDA = "aor1776_lunda_religion"
RELIGIONS = {NYINGMA, LUBA, LUNDA}
ZOROASTRIAN = "aor1776_zoroastrian"
POP_DELTA = (
    ("STATE_GUJARAT", "BHV", "persian", ZOROASTRIAN, 4393, PARSI, ZOROASTRIAN),
    ("STATE_GUJARAT", "BER", "persian", ZOROASTRIAN, 1460, PARSI, ZOROASTRIAN),
    ("STATE_BOMBAY", "BIC", "persian", ZOROASTRIAN, 151, PARSI, ZOROASTRIAN),
    ("STATE_BOMBAY", "MARATH", "persian", ZOROASTRIAN, 10035, PARSI, ZOROASTRIAN),
    ("STATE_EASTERN_HIMALAYAS", "SIK", "tibetan", "gelugpa", 48241, "tibetan", NYINGMA),
    ("STATE_KATANGA", "LBA", "luba", "animist", 7284, "luba", LUBA),
    ("STATE_KATANGA", "LBA", "luba", "animist", 10704, "luba", LUBA),
    ("STATE_KATANGA", "LND", "lunda", "animist", 256610, "lunda", LUNDA),
    ("STATE_KATANGA", "LND", "lunda", "animist", 11602, "lunda", LUNDA),
)
COUNTRY_RELIGIONS = {"SIK": NYINGMA, "LBA": LUBA, "LND": LUNDA}
GATES = ("common/decrees/00_decree.txt", "events/agitators_events/land_ownership_law_events.txt")
CHARACTERS = ("common/character_templates/country_bic.txt",
              "common/history/characters/cleanup2c1 - non europe rulers 1776.txt")
EVENTS = (
    "agitators_events/agitators_election_events.txt", "agitators_events/revolution_events_02.txt",
    "election_events/election_other_parties_events.txt", "ig_petitions.txt", "law_events/education_laws.txt",
    "law_events/state_atheism.txt", "law_events/theocracy.txt", "law_events/welfare_laws_events.txt",
    "neighbor_events.txt", "soi_events/00_lobbies_events_04.txt", "standard_of_living_events.txt", "vampire_panic_events.txt",
)


def verify_world(before, after):
    expected = Counter(map(p3.compact, before["pops"]))
    for state, tag, culture, faith, size, new_culture, new_faith in POP_DELTA:
        original = state, tag, culture, faith, size
        candidates = [entry for entry in expected if entry[:5] == original and expected[entry] > 0]
        assert len(candidates) == 1, original
        key = candidates[0]
        expected[key] -= 1
        expected[state, tag, new_culture, new_faith, size, *key[5:]] += 1
    assert Counter(map(p3.compact, after["pops"])) == +expected
    for dimension, new_keys in (("cultures", {PARSI}), ("religions", RELIGIONS)):
        assert after[dimension].keys() - before[dimension].keys() == new_keys
        assert all(after[dimension][key] == value for key, value in before[dimension].items())
    for dimension in ("states", "homelands", "owners", "country_history", "laws", "replace_paths", "duplicate", "errors"):
        assert before[dimension] == after[dimension], dimension
    expected = {tag: dict(country) for tag, country in before["countries"].items()}
    for tag, faith in COUNTRY_RELIGIONS.items():
        expected[tag]["declared_religion"] = faith
    assert after["countries"] == expected
    old_faiths = p3.country_faith(before)
    changes = {tag: [old_faiths[tag], religion] for tag, religion in p3.country_faith(after).items()
               if old_faiths.get(tag) != religion}
    assert {tag: pair[1] for tag, pair in changes.items()} == COUNTRY_RELIGIONS
    for pop in after["pops"]:
        assert pop["culture"] in after["cultures"] and pop["religion"] in after["religions"], pop
    return changes


def verify_scripts(after, game):
    audit = p3.Audit(REPO, game, False)
    folders = ("cultures", "religions", "discrimination_traits", "discrimination_trait_groups",
               "modifier_type_definitions", "static_modifiers")
    expected_counts = (1, 3, 3, 1, 6, 12)
    for folder, count in zip(folders, expected_counts):
        index = audit.load(folder, "common/" + folder)
        new_keys = set()
        for key, entries in index.items():
            for node, path, _ in entries:
                if not path.endswith("zz_1776_phase5_cultural_atlas.txt"):
                    continue
                assert len(entries) == 1, (folder, key)
                new_keys.add(key)
                if folder == "static_modifiers":
                    assert (game / p3.plain(node.one("icon"))).is_file(), key
        assert len(new_keys) == count, (folder, new_keys)
    for path in (*CHARACTERS, *GATES, *(f"events/{file}" for file in EVENTS)):
        audit.read(REPO / path)
    assert not audit.errors, audit.errors
    parsi = after["cultures"][PARSI]
    assert parsi["heritage"] == after["cultures"]["persian"]["heritage"] == "heritage_iranian"
    assert parsi["language"] == after["cultures"]["gujarati"]["language"] == "language_western_indic"
    assert parsi["language_group"] == "language_group_indo_aryan" and parsi["religion"] == ZOROASTRIAN
    for key in RELIGIONS:
        religion = after["religions"][key]
        assert (game / religion["icon"]).is_file(), religion
        assert after["traits"][religion["heritage"]]["type"] == "heritage", religion
        assert after["groups"][religion["group"]]["type"] == "heritage", religion
    religions = after["religions"]
    assert religions[NYINGMA]["group"] == religions["gelugpa"]["group"]
    assert religions[LUBA]["group"] == religions[LUNDA]["group"] == "aor1776_religious_group_luba_lunda"
    assert len({religions[key]["heritage"] for key in RELIGIONS | {"gelugpa", "animist"}}) == 5
    for path in GATES:
        content = (REPO / path).read_text(encoding="utf-8-sig")
        for key in {LUBA, LUNDA, "animist"}:
            assert f"country_has_state_religion = rel:{key}" in content, (path, key)
        assert f"country_has_state_religion = rel:{NYINGMA}" not in content, path
    image_selectors = 0
    pattern = re.compile(r"(?:religion|country_has_state_religion) = rel:gelugpa\n[ \t]+(?:religion|country_has_state_religion) = rel:aor1776_nyingma")
    for path in EVENTS:
        content = (REPO / "events" / path).read_text(encoding="utf-8-sig")
        count = content.count("rel:" + NYINGMA)
        assert count == len(pattern.findall(content)) and count > 0, path
        image_selectors += count
    assert image_selectors == 31
    templates, _, _ = audit.read(REPO / CHARACTERS[0])
    by_key = {node.key: node for node in templates}
    for identifier in ("BIC_jamshedji_tata", "BIC_dadabhai_naoroji"):
        node = by_key[identifier]
        assert p3.plain(node.one("culture")) == "cu:" + PARSI, identifier
        assert p3.plain(node.one("religion")) == "rel:" + ZOROASTRIAN, identifier
    _, sikkim, _ = audit.read(REPO / CHARACTERS[1])
    assert sikkim.count(f"religion = rel:{NYINGMA}") == 1
    return image_selectors


def verify_localization():
    by_language = []
    for language in ("french", "english"):
        all_keys = set()
        added_keys = set()
        for path in sorted((REPO / f"localization/{language}").glob("1776*cultural_atlas_l_*.yml")):
            assert path.read_bytes().startswith(b"\xef\xbb\xbf"), path
            header, *lines = path.read_text(encoding="utf-8-sig").splitlines()
            assert header == f"l_{language}:", path
            for line in lines:
                if not line.strip():
                    continue
                match = re.fullmatch(r'\s*(\w+):0 "[^"]+"', line)
                assert match and match[1] not in all_keys, (path, line)
                all_keys.add(match[1])
                if "phase5" in path.name:
                    added_keys.add(match[1])
        assert {PARSI, *RELIGIONS} <= added_keys
        assert len(added_keys) == 32
        by_language.append(added_keys)
    assert by_language[0] == by_language[1]
    return len(by_language[0])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("before", type=Path)
    parser.add_argument("after", type=Path)
    parser.add_argument("vanilla", type=Path)
    parser.add_argument("--output", type=Path, default=ROOT / "VALIDATION_STATIQUE.json")
    args = parser.parse_args()
    before, after = p3.read(args.before), p3.read(args.after)
    changes = verify_world(before, after)
    image_selectors = verify_scripts(after, args.vanilla)
    localization_keys = verify_localization()
    subprocess.run(["git", "--no-optional-locks", "diff", "--check"], cwd=REPO, check=True)
    receipt = {
        "status": "STATIC_PASSED_ENGINE_PENDING",
        "world": {"phase_4": p3.totals(before), "phase_5": p3.totals(after)},
        "changed_pop_instructions": len(POP_DELTA),
        "changed_people_nominal": sum(rule[4] for rule in POP_DELTA),
        "changed_state_faiths": changes,
        "new_culture": PARSI,
        "new_religions": sorted(RELIGIONS),
        "related_video_selectors": image_selectors,
        "new_localization_keys_per_language": localization_keys,
        "input_sha256": {path: hashlib.sha256(value.read_bytes()).hexdigest()
                         for path, value in (("phase_4", args.before), ("phase_5", args.after))},
    }
    args.output.write_text(json.dumps(receipt, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")
    print(json.dumps(receipt, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
