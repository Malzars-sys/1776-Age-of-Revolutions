"""Static Phase 4 receipt. The audited figures are scripted, not engine counts."""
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
spec = importlib.util.spec_from_file_location("phase3_validator", ROOT.parent/"PHASE_3/VALIDER.py")
p3 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(p3)

POP_RELIGIONS = (
    ("STATE_TOGO","ASH","akan",421118,"aor1776_akan_religion"),
    ("STATE_TOGO","EWE","ewe",334635,"aor1776_dahomean_vodun"),
    ("STATE_TOGO","EWE","ewe",26321,"aor1776_dahomean_vodun"),
    ("STATE_KENYA","ORM","oromo",19740,"aor1776_waaqeffannaa"),
    ("STATE_NORTH_MADAGASCAR","BOI","malagasy",141047,"aor1776_sakalava_religion"),
    ("STATE_NORTH_MADAGASCAR","BOI","malagasy",4700,"aor1776_sakalava_religion"),
    ("STATE_SOUTH_MADAGASCAR","MEB","malagasy",122078,"aor1776_sakalava_religion"),
    ("STATE_SOUTH_MADAGASCAR","MEB","malagasy",2274,"aor1776_sakalava_religion"),
)
NEW = {"aor1776_sakalava_religion","aor1776_waaqeffannaa"}
RENAMED = {"aor1776_hawaiian_religion","aor1776_dahomean_vodun","aor1776_yoruba_orisha","aor1776_akan_religion"}
EXPECTED_COUNTRIES = {"BOI":"aor1776_sakalava_religion","MEB":"aor1776_sakalava_religion",
                      "ORM":"aor1776_waaqeffannaa","EWE":"aor1776_dahomean_vodun"}


def expected_pop_delta(before, after):
    expected = Counter(p3.compact(row) for row in before["pops"])
    rules = [(s,t,c,"animist",n,c,r) for s,t,c,n,r in POP_RELIGIONS]
    rules += [("STATE_GREATER_CAUCASUS","ABK","north_caucasian",r,n,"abkhazian",r)
              for r,n in (("orthodox",10147),("sunni",2718))]
    for state,tag,culture,faith,size,new_c,new_r in rules:
        keys = [key for key in expected if key[:5] == (state,tag,culture,faith,size) and expected[key]]
        assert len(keys) == 1, keys
        key = keys[0]
        expected[key] -= 1
        expected[state,tag,new_c,new_r,size,*key[5:]] += 1
    removed = [key for key in expected if key[:5] == ("STATE_TAHITI","PLY","french","catholic",301)]
    assert len(removed) == 1
    expected[removed[0]] -= 1
    actual = Counter(p3.compact(row) for row in after["pops"])
    assert actual == +expected, (actual-expected, expected-actual)


def verify_assets(after, game):
    audit = p3.Audit(REPO,game,False)
    for folder in ("religions","cultures","country_definitions","discrimination_traits","discrimination_trait_groups",
                   "static_modifiers","modifier_type_definitions"):
        index = audit.load(folder,"common/"+folder)
        for key, entries in index.items():
            targets = [(node,path) for node,path,_ in entries if path.endswith("zz_1776_phase4_cultural_atlas.txt")]
            if targets:
                assert len(targets) == 1 and len(entries) == 1, (folder,key,entries)
            if targets and folder == "static_modifiers":
                node,path = targets[0]
                assert (game/p3.plain(node.one("icon"))).is_file(), (key,path)
    for root, files in (
        ("common/character_templates", ["1776_world_rulers_r1.txt"]),
        ("common/decrees", ["00_decree.txt"]),
        ("events/agitators_events", ["land_ownership_law_events.txt"]),
    ):
        for file in files:
            audit.read(REPO/root/file)
    assert not audit.errors, audit.errors
    for key,r in after["religions"].items():
        if not key.startswith("aor1776_"):
            continue
        assert (game/r["icon"]).is_file(), (key,r["icon"])
        assert after["traits"][r["heritage"]]["type"] == "heritage", r
        assert after["groups"][r["group"]]["type"] == "heritage", r
        assert r["fr"] != key and r["en"] != key, key
    for path in ("common/decrees/00_decree.txt","events/agitators_events/land_ownership_law_events.txt"):
        raw = (REPO/path).read_text(encoding="utf-8-sig")
        for key in NEW | {"aor1776_dahomean_vodun"}:
            assert raw.count("country_has_state_religion = rel:"+key) == 1,(path,key)
    no_locs = {}
    for lang in ("english","french"):
        keys = set()
        for path in sorted((REPO/f"localization/{lang}").glob("1776*cultural_atlas_l_*.yml")):
            assert path.read_bytes().startswith(b"\xef\xbb\xbf"), path
            header,*lines = path.read_text(encoding="utf-8-sig").splitlines()
            assert header == "l_"+lang+":"
            for line in lines:
                if not line.strip():
                    continue
                m = re.fullmatch(r'\s*(\w+):0 "[^"]+"', line)
                assert m and m[1] not in keys,(path,line)
                keys.add(m[1])
        no_locs[lang] = keys
    assert no_locs["french"] == no_locs["english"], no_locs
    for key in NEW:
        stems = [f"{key}_standard_of_living_modifier_positive",f"{key}_standard_of_living_modifier_negative",
                 f"modifier_state_{key}_standard_of_living_add",f"modifier_state_{key}_standard_of_living_add_desc"]
        assert all(stem in no_locs["french"] for stem in stems)
    return len(no_locs["french"])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("before",type=Path)
    parser.add_argument("after",type=Path)
    parser.add_argument("vanilla",type=Path)
    parser.add_argument("--output",type=Path,default=ROOT/"VALIDATION_STATIQUE.json")
    parser.add_argument("--git-base",default="2797bc0c",help="Git baseline for whitespace checking")
    args = parser.parse_args()
    before,after = map(p3.read,(args.before,args.after))
    expected_pop_delta(before,after)
    assert (set(after["religions"])-set(before["religions"])) == NEW
    assert before["cultures"].keys() == after["cultures"].keys()
    assert {k for k,v in before["religions"].items() if (v["fr"],v["en"]) !=
            (after["religions"][k]["fr"],after["religions"][k]["en"])} == RENAMED
    assert before["owners"] == after["owners"]
    assert before["laws"] == after["laws"]
    assert after["countries"]["ABK"]["cultures"] == ["abkhazian"]
    abk = after["cultures"]["abkhazian"]
    assert abk["language"] == "aor1776_language_abkhaz" and abk["language_group"] == "language_group_circassic"
    assert after["religions"]["aor1776_sakalava_religion"]["group"] == after["religions"]["aor1776_imerina_religion"]["group"]
    assert after["religions"]["aor1776_sakalava_religion"]["heritage"] != after["religions"]["aor1776_imerina_religion"]["heritage"]
    home = lambda model: Counter((r["state"],r["culture"],r["action"],r["conditional"]) for r in model["homelands"])
    h = home(before)
    h["STATE_GREATER_CAUCASUS","abkhazian","add_homeland",False] += 1
    assert home(after) == h
    old_faith = p3.country_faith(before)
    changes = {t:r for t,r in p3.country_faith(after).items() if old_faith.get(t)!=r}
    assert changes == EXPECTED_COUNTRIES, changes
    assert not (Counter(map(str,after["errors"]))-Counter(map(str,before["errors"])))
    assert all(set(after["duplicate"].get(k, {})) <= set(before["duplicate"].get(k, {}))
               for k in after["duplicate"])
    for row in after["pops"]:
        assert row["culture"] in after["cultures"] and row["religion"] in after["religions"],row
    count = verify_assets(after,args.vanilla)
    status = subprocess.run(["git","diff","--check",args.git_base], cwd=REPO, check=False)
    assert not status.returncode
    receipt = {
        "status":"IMPLEMENTED_READY_FOR_RUNTIME_VALIDATION",
        "world": {"phase_3":p3.totals(before),"phase_4":p3.totals(after)},
        "reassigned_animist":sum(n for _,_,_,n,_ in POP_RELIGIONS),
        "reassigned_abkhazian":12865,
        "deleted_inherited_tahiti_block":301,
        "renamed_religions":sorted(RENAMED),
        "new_religions":sorted(NEW),
        "changed_state_faiths":{t:[old_faith[t],r] for t,r in changes.items()},
        "localization_keys_per_language":count,
        "existing_warnings":{"parser_errors":len(before["errors"]),
                             "duplicate_objects":{k:len(v) for k,v in before["duplicate"].items()}},
        "new_warnings":{},
        "inputs_sha256":{name:hashlib.sha256(path.read_bytes()).hexdigest()
                         for name,path in (("baseline",args.before),("candidate",args.after))},
    }
    args.output.write_text(json.dumps(receipt,ensure_ascii=False,indent=2)+"\n",encoding="utf-8",newline="\n")
    print(json.dumps(receipt,ensure_ascii=False,indent=2))


if __name__ == "__main__":
    main()
