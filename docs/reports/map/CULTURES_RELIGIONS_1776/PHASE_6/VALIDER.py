"""Static sign-off of the final 1776 culture and religion revision."""
import argparse
from collections import Counter
import csv
from hashlib import sha256
import importlib.util
import json
from pathlib import Path
import re
import subprocess

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[4]
spec = importlib.util.spec_from_file_location("phase3_validator", HERE.parent / "PHASE_3/VALIDER.py")
p3 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(p3)


def key(name):
    return "aor1776_" + name


locations = {
    ("STATE_GONDER", "ETH", "amhara", "jewish"): "beta_israel",
    ("STATE_PANAMA", "K81", "cariban", "animist"): "guna",
    ("STATE_WEST_INDIES", "C81", "afro_caribbean", "protestant"): "garifuna",
    ("STATE_WEST_MICRONESIA", "PHI", "micronesian", "catholic"): "chamorro",
    ("STATE_WEST_MICRONESIA", "PHI", "micronesian", "animist"): "chamorro",
    ("STATE_NENETSIA", "NNT", "ugrian", "animist"): "nenets",
    ("STATE_NORTHERN_TERRITORY", "ARR", "aborigine", "animist"): "arrernte",
    ("STATE_NORTHERN_TERRITORY", "YGU", "aborigine", "animist"): "yolngu",
    ("STATE_YEMEN", "ZAI", "sephardic", "jewish"): "yemenite_jewish",
    ("STATE_YEMEN", "LAH", "sephardic", "jewish"): "yemenite_jewish",
    ("STATE_UZBEKIA", "BUK", "sephardic", "jewish"): "bukharan_jewish",
}
armenian_owners = {"TUR", "PER", "ARM", "NAK", "AZB", "SRV", "TAL", "GJA", "KRB", "SHK", "GEO", "IMR"}
ethiopian_fragments = {
    ("STATE_GONDER", "ETH"), ("STATE_GONDER", "TGR"), ("STATE_GONDER", "GJM"),
    ("STATE_OROMIA", "SHW"), ("STATE_ERITREA", "TGR"),
}

def classify(pop):
    state, owner, culture, faith = (pop[k] for k in ("state", "owner", "culture", "religion"))
    lookup = locations.get((state, owner, culture, faith))
    if lookup:
        return key(lookup), faith
    if faith == "oriental_orthodox":
        if culture == "misri" and owner == "EGY":
            return culture, key("coptic_orthodox")
        if culture == "armenian" and owner in armenian_owners:
            return culture, key("armenian_apostolic")
        if culture in {"amhara", "tigray"} and (state, owner) in ethiopian_fragments:
            return culture, key("tewahedo")
    if faith == "animist":
        if state == "STATE_HOKKAIDO" and culture == "ainu" and owner in {"AIN", "EZO"}:
            return culture, key("ainu_religion")
        if (state, owner, culture) == ("STATE_BENIN", "BEN", "edo"):
            return culture, key("edo_religion")
    return culture, faith
CULTURES = {key(culture) for culture in locations.values()}
CHURCHES = {key(name) for name in ("armenian_apostolic","coptic_orthodox","tewahedo")}
ANIMISMS = {key(name) for name in ("ainu_religion","edo_religion")}
RELIGIONS = CHURCHES | ANIMISMS
STATE_FAITH = {"AIN":key("ainu_religion"),"BEN":key("edo_religion"),"LAD":key("drukpa_kagyu"),
               **dict.fromkeys(("ETH","GJM","SHW","TGR"),key("tewahedo"))}
COUNTRY_CULTURES = {
    "ARR": [key("arrernte"), "aborigine"], "NNT": [key("nenets"), "ugrian"],
    "YGU": [key("yolngu")], "K81": [key("guna")], "C81": [key("garifuna")],
}
HOMELANDS = {
    ("STATE_PANAMA",key("guna")), ("STATE_WEST_INDIES",key("garifuna")), ("STATE_NENETSIA",key("nenets")),
    ("STATE_WEST_MICRONESIA",key("chamorro")), ("STATE_NORTHERN_TERRITORY",key("arrernte")),
    ("STATE_NORTHERN_TERRITORY",key("yolngu")),
}
REMOVED = {(f"STATE_{part}_ISLAND","australian") for part in ("NORTH","SOUTH")}
COUNTS = {
    "beta_israel":(2,14204), "guna":(1,2881), "garifuna":(1,5000), "chamorro":(3,3053), "nenets":(1,3008), "arrernte":(1,13840),
    "yolngu":(1,1000), "yemenite_jewish":(3,17003), "bukharan_jewish":(1,4001),
    "coptic_orthodox":(6,295536), "armenian_apostolic":(34,1234384), "tewahedo":(23,1329953),
    "ainu_religion":(2,25169),"edo_religion":(1,464164),
}


def verify_world(before, after):
    for category, new in (("cultures",CULTURES),("religions",RELIGIONS)):
        assert set(after[category])-set(before[category]) == new
        assert all(after[category][k] == data for k,data in before[category].items())
    for dimension in ("states","owners","laws","errors","duplicate","replace_paths","groups"):
        assert before[dimension] == after[dimension], dimension
    expected_countries = {k:dict(c) for k,c in before["countries"].items()}
    for tag, cultures in COUNTRY_CULTURES.items():
        expected_countries[tag]["cultures"] = cultures
    expected_countries["AIN"]["declared_religion"] = STATE_FAITH["AIN"]
    assert after["countries"] == expected_countries
    before_faith = p3.country_faith(before)
    diff = {k:[before_faith[k], v] for k,v in p3.country_faith(after).items() if before_faith[k] != v}
    assert {k:v[1] for k,v in diff.items()} == STATE_FAITH, diff
    def histories(model):
        return Counter((r["country"],r["action"],r["conditional"],r["value"],r["source"])
                       for r in model["country_history"])
    old, new = histories(before), histories(after)
    assert {(t,a,c,v) for t,a,c,v,_ in (old-new)} == {("LAD","set_state_religion",False,"rel:mahayana")}
    assert {(t,a,c,v) for t,a,c,v,_ in (new-old)} == {
        (t,"set_state_religion",False,"rel:"+v) for t,v in STATE_FAITH.items() if t != "AIN"}
    def homelands(model):
        return Counter((p["state"],p["culture"],p["action"],p["conditional"]) for p in model["homelands"])
    original, current = homelands(before), homelands(after)
    assert current == original + Counter((s,c,"add_homeland",False) for s,c in HOMELANDS) - Counter(
        (s,c,"add_homeland",False) for s,c in REMOVED)
    counts, people = Counter(), Counter()
    states = set()
    for a,b in zip(before["pops"], after["pops"], strict=True):
        fields = ("state","owner","size","source","conditional","pop_type")
        assert all(a[v] == b[v] for v in fields), (a,b)
        expected = classify(a)
        assert (b["culture"],b["religion"]) == expected, (a,b,expected)
        assert b["culture"] in after["cultures"] and b["religion"] in after["religions"]
        if expected != (a["culture"],a["religion"]):
            label = expected[0] if expected[0] != a["culture"] else expected[1]
            name = label.removeprefix("aor1776_")
            counts[name] += 1
            people[name] += a["size"]
            states.add(a["state"])
    assert {name:(counts[name],people[name]) for name in counts} == COUNTS
    assert len(states) == 43
    return diff, sum(counts.values()), sum(people.values()), len(states)


def check_localization(game):
    keys_by_language = []
    for lang in ("french","english"):
        local = REPO / f"localization/{lang}/1776_phase6_cultural_atlas_l_{lang}.yml"
        assert local.read_bytes().startswith(b"\xef\xbb\xbf")
        header,*lines = local.read_text(encoding="utf-8-sig").splitlines()
        assert header == f"l_{lang}:"
        keys = set()
        for line in lines:
            match = re.fullmatch(r'\s+(\w+):0 "[^"]+"',line)
            assert match and match[1] not in keys, line
            keys.add(match[1])
        assert len(keys) == 120 and CULTURES | RELIGIONS <= keys
        pattern = re.compile(r"^\s*("+"|".join(sorted(keys))+r")\s*:",re.M)
        for directory in (REPO / f"localization/{lang}", game / f"localization/{lang}"):
            for file in directory.rglob("*.yml"):
                if file == local:
                    continue
                duplicate = pattern.search(file.read_text(encoding="utf-8-sig",errors="replace"))
                assert not duplicate, (file,duplicate[1] if duplicate else "")
        keys_by_language.append(keys)
    assert keys_by_language[0] == keys_by_language[1]
    return len(keys_by_language[0])


def check_scripts(game, after):
    audit = p3.Audit(REPO,game,False)
    expected = {"cultures":9,"religions":5,"discrimination_traits":14,"modifier_type_definitions":32,"static_modifiers":28}
    for folder, count in expected.items():
        index = audit.load(folder,"common/" + folder)
        entries = [(k, group) for k, group in index.items()
                   if any(rel.endswith("zz_1776_phase6_cultural_atlas.txt") for _,rel,_ in group)]
        assert len(entries) == count and all(len(group) == 1 for _,group in entries), folder
        if folder == "static_modifiers":
            assert all((game / p3.plain(group[0][0].one("icon"))).is_file() for _,group in entries)
    for rel in RELIGIONS:
        faith = after["religions"][rel]
        assert (game/faith["icon"]).is_file() and faith["fr"] != rel and faith["en"] != rel
        if rel in CHURCHES:
            assert faith["heritage"] == "heritage_christian" and faith["group"] == "heritage_group_abrahamic"
        else:
            assert faith["heritage"] == rel.replace("aor1776_","aor1776_heritage_")
            assert faith["group"] == "heritage_group_naturalistic"
    beta = after["cultures"][key("beta_israel")]
    assert (beta["language"],beta["heritage"],beta["traditions"],beta["religion"]) == (
        "language_amharic","heritage_abyssinian",["tradition_israelite"],"jewish")
    groups = {
        "guna":"chibchan","garifuna":"arawakan","chamorro":"austronesian","nenets":"uralic",
        "arrernte":"pama_nyungan","yolngu":"pama_nyungan","yemenite_jewish":"semitic","bukharan_jewish":"iranic",
    }
    for name, group in groups.items():
        culture = after["cultures"][key(name)]
        assert culture["language"] == key("language_"+name)
        assert culture["language_group"] == "language_group_"+group
        assert culture["fr"] != key(name) and culture["en"] != key(name)
    with (HERE/"FICHIERS.tsv").open(encoding="utf-8-sig",newline="") as f:
        files = list(csv.DictReader(f,delimiter="\t"))
    assert len(files) == 48
    for row in files:
        path = REPO/row["fichier"]
        sha = sha256(path.read_bytes()).hexdigest()
        assert sha == row["sha256_phase_6"], path
        if path.suffix == ".txt":
            audit.read(path)
    assert not audit.errors, audit.errors
    faith_test = "country_has_state_religion = rel:"
    for path in ("common/decrees/00_decree.txt","events/agitators_events/land_ownership_law_events.txt"):
        raw = (REPO/path).read_text(encoding="utf-8-sig")
        assert all(raw.count(faith_test+name) == 1 for name in ANIMISMS)
    tanzimat = (REPO/"events/tanzimat_events.txt").read_text(encoding="utf-8-sig")
    assert tanzimat.count("religion = rel:oriental_orthodox") == 20
    assert all(tanzimat.count("religion = rel:"+name) == 20 for name in CHURCHES)
    devout_file = "common/interest_groups/00_devout.txt"
    devout = (REPO/devout_file).read_text(encoding="utf-8-sig")
    native = (game/devout_file).read_text(encoding="utf-8-sig")
    new_tests = CHURCHES | {key("drukpa_kagyu"),key("nyingma")}
    assert {name:devout.count(faith_test+name) for name in new_tests} == {
        name:1 if name in CHURCHES else 2 for name in new_tests}
    stripped = devout.split("\n",1)[1]
    for stem, names in (("oriental_orthodox",CHURCHES),("gelugpa",new_tests-CHURCHES)):
        pattern = rf"OR = \{{ ({faith_test}{stem}) ({faith_test}(?:{'|'.join(sorted(names))})\s*){{{len(names)}}}\}}"
        stripped, count = re.subn(pattern,r"\1",stripped)
        assert count == (1 if stem == "oriental_orthodox" else 2), count
    assert stripped == native
    return len(files), sha256((game/devout_file).read_bytes()).hexdigest()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("before",type=Path)
    parser.add_argument("after",type=Path)
    parser.add_argument("vanilla",type=Path)
    parser.add_argument("--steam-audit",type=Path)
    parser.add_argument("--output",type=Path,default=HERE/"VALIDATION_STATIQUE.json")
    args = parser.parse_args()
    before,after = p3.read(args.before),p3.read(args.after)
    diff, blocks, people, states = verify_world(before,after)
    files,devout_hash = check_scripts(args.vanilla,after)
    loc_keys = check_localization(args.vanilla)
    input_hashes = {name:sha256(path.read_bytes()).hexdigest()
                    for name,path in (("phase_5",args.before),("phase_6",args.after))}
    if args.steam_audit:
        runtime_data = p3.read(args.steam_audit)
        for scope in ("states","countries","owners","pops","homelands","country_history",
                      "cultures","religions","traits","groups","laws","duplicate","errors"):
            assert after[scope] == runtime_data[scope],scope
        input_hashes["steam_1_15_2"] = sha256(args.steam_audit.read_bytes()).hexdigest()
    subprocess.run(["git","--no-optional-locks","diff","--check"],cwd=REPO,check=True)
    receipt = {
        "status":"IMPLEMENTED_READY_FOR_RUNTIME_VALIDATION",
        "world":{"phase_5":p3.totals(before), "phase_6":p3.totals(after)},
        "changed_pop_states":states,"changed_pop_instructions":blocks,"changed_people_nominal":people,
        "by_addition":{key(name):{"blocks":count,"people_nominal":population} for name,(count,population) in COUNTS.items()},
        "country_religions":diff,"country_cultures":COUNTRY_CULTURES,
        "homelands_added":sorted(HOMELANDS),"homelands_removed":sorted(REMOVED),
        "script_and_localization_files_reviewed":files,"localization_keys_per_language":loc_keys,
        "vanilla_devout_sha256":devout_hash,"inputs_sha256":input_hashes,
    }
    args.output.write_text(json.dumps(receipt,indent=2,ensure_ascii=False)+"\n",encoding="utf-8",newline="\n")
    print("Static scope passed:",blocks,"POP blocks,",states,"POP regions,",people,"nominal people,",files,"files.")


if __name__ == "__main__":
    main()
