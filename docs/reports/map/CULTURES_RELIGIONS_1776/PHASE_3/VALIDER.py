"""Check Phase 3 against audited Phase 2 before manual engine validation."""
import argparse
from collections import Counter
import hashlib
import json
from pathlib import Path
import re
import subprocess
import sys

ROOT = Path(__file__).resolve().parent
REPO = ROOT.parents[4]
sys.path.insert(0,str(REPO/"tools/compatibility"))
from issue24_map_dlc_audit import Audit, plain

FILE = "zz_1776_phase3_cultural_atlas.txt"
EXPECTED_COUNTRIES = {"OYO", "ASH", "AHI", "AVR", "MAD", "BHU", "RYU", "PLY", "TNG", "FRS"}
EXPECTED_MOVES = {"STATE_ALGIERS": 130486}
RELIGION_FIELDS = {
    "state_religion": "country_acceptance_state_religion_add",
    "same_heritage": "country_acceptance_shared_religious_trait_add",
    "same_group": "country_acceptance_shared_religious_trait_group_add",
    "unrelated": "country_acceptance_no_shared_religious_trait_add",
}
CULTURE_FIELDS = {
    "same_language": "country_acceptance_shared_language_trait_add",
    "same_language_group": "country_acceptance_shared_language_trait_group_add",
    "unrelated_language": "country_acceptance_no_shared_language_trait_add",
    "same_heritage": "country_acceptance_shared_heritage_trait_add",
    "same_heritage_group": "country_acceptance_shared_heritage_trait_group_add",
    "unrelated_heritage": "country_acceptance_no_shared_heritage_trait_add",
    "same_tradition": "country_acceptance_shared_tradition_trait_add",
    "unrelated_tradition": "country_acceptance_no_shared_tradition_trait_add",
    "homeland": "country_acceptance_homeland_add",
    "primary_culture": "country_acceptance_primary_culture_add",
}


def read(path):
    return json.loads(path.read_text(encoding="utf-8-sig"))


def compact(p):
    return (p["state"],p["owner"],p["culture"],p["religion"],p["size"],p["pop_type"],p["conditional"])


def totals(model):
    owner_pairs = set(map(tuple,model["owners"]))
    return {
        "cultures":len(model["cultures"]),
        "religions":len(model["religions"]),
        "instructions":len(model["pops"]),
        "peoples_nominal":sum(p["size"] for p in model["pops"]),
        "states_populated":len({p["state"] for p in model["pops"] if p["size"]}),
        "animist_nominal":sum(p["size"] for p in model["pops"] if p["religion"]=="animist"),
        "animist_states":len({p["state"] for p in model["pops"] if p["religion"]=="animist" and p["size"]}),
        "orphan_instructions":sum((p["state"],p["owner"]) not in owner_pairs for p in model["pops"]),
        "orphan_people_nominal":sum(p["size"] for p in model["pops"] if (p["state"],p["owner"]) not in owner_pairs),
        "homelands":len(model["homelands"]),
    }


def country_faith(model):
    result={}
    for tag,c in model["countries"].items():
        culture=model["cultures"].get(next(iter(c["cultures"]),""),{})
        result[tag]=c["declared_religion"] or culture.get("religion")
    for row in model["country_history"]:
        if row["action"]=="set_state_religion" and not row["conditional"]:
            result[row["country"]]=row["value"].removeprefix("rel:")
    return result


def add_dependencies(model, game, changed, before):
    audit=Audit(REPO,game,False)
    gates=("events/agitators_events/land_ownership_law_events.txt","common/decrees/00_decree.txt")
    for name in changed:
        path=REPO/name
        if path.suffix==".txt":
            audit.read(path)
    assert not audit.errors,audit.errors
    assert all((game/r["icon"]).is_file() for k,r in model["religions"].items() if k not in before["religions"])
    for folder in ("static_modifiers","modifier_type_definitions","religions","cultures","discrimination_traits",
                   "discrimination_trait_groups","country_definitions"):
        index=audit.load(folder,f"common/{folder}")
        for key,entries in index.items():
            new=[(node,path,raw) for node,path,raw in entries if path.endswith(FILE)]
            if not new:
                continue
            assert len(new)==1,(folder,key)
            node,path,raw=new[0]
            if folder!="country_definitions":
                assert len(entries)==1,(folder,key)
            if folder=="static_modifiers":
                assert (game/plain(node.one("icon"))).is_file(),key
    assert not audit.errors,audit.errors
    for label,c in model["cultures"].items():
        if label in before["cultures"] and c==before["cultures"][label] and label not in {"circassian","chukchi","micronesian"}:
            continue
        assert c["religion"] in model["religions"]
        assert model["traits"][c["language"]]["type"]=="language"
        assert model["traits"][c["heritage"]]["type"]=="heritage"
        for t in c["traditions"]:
            assert t in model["traits"],(label,t)
        assert c["fr"]!=label and c["en"]!=label
    for label,r in model["religions"].items():
        if label in before["religions"]:
            continue
        assert model["traits"][r["heritage"]]["type"]=="heritage"
        assert model["groups"][r["group"]]["type"]=="heritage"
        assert r["fr"]!=label and r["en"]!=label
    fr_en={}
    for lang in ("french","english"):
        f=REPO/f"localization/{lang}/1776_phase3_cultural_atlas_l_{lang}.yml"
        assert f.read_bytes().startswith(b"\xef\xbb\xbf")
        lines=f.read_text(encoding="utf-8-sig").splitlines()
        keys=[re.fullmatch(r' ([a-zA-Z0-9_]+):0 "[^"]+"',line)[1] for line in lines[1:]]
        assert lines[0]=="l_"+lang+":" and len(keys)==len(set(keys))
        fr_en[lang]=set(keys)
    assert fr_en["french"]==fr_en["english"]
    must_preserve={"aor1776_yoruba_orisha","aor1776_akan_religion","aor1776_imerina_religion",
                   "aor1776_tahitian_religion","aor1776_tongan_religion","aor1776_formosan_religion"}
    for gate in gates:
        content=(REPO/gate).read_text(encoding="utf-8-sig")
        for faith in must_preserve:
            assert content.count("country_has_state_religion = rel:"+faith)==1,(gate,faith)
    return len(fr_en["french"])


def main():
    cli=argparse.ArgumentParser(description=__doc__)
    cli.add_argument("before",type=Path)
    cli.add_argument("after",type=Path)
    cli.add_argument("game",type=Path)
    cli.add_argument("--base",default="cultures-religions/phase-2")
    cli.add_argument("--head",default="HEAD")
    cli.add_argument("--output",type=Path,default=ROOT/"VALIDATION_STATIQUE.json")
    args=cli.parse_args()
    before,after=read(args.before),read(args.after)
    assert not before["errors"] and not after["errors"]
    assert before["laws"]==after["laws"],"Out-of-scope law changes"
    assert set(map(tuple,before["owners"]))==set(map(tuple,after["owners"]))
    assert before["states"]==after["states"],"State geometry changed"
    for p in after["pops"]:
        assert p["state"] in after["states"] and p["owner"] in after["countries"]
        assert p["culture"] in after["cultures"] and p["religion"] in after["religions"] and p["size"]>0,p
    assert Counter((p["state"],p["size"],p["pop_type"],p["conditional"]) for p in before["pops"])==Counter(
        (p["state"],p["size"],p["pop_type"],p["conditional"]) for p in after["pops"])
    assert all(before[pool][key]==after[pool][key] for pool in ("cultures","religions","traits","groups") for key in before[pool])
    l,r=map(lambda m:Counter(compact(p) for p in m["pops"]),(before,after))
    old_rows,new_rows=l-r,r-l
    assert old_rows.total()==new_rows.total()
    owners=set(map(tuple,after["owners"]))
    known_old=Counter({k:v for k,v in old_rows.items() if k[:2] in owners})
    moved=Counter()
    for row,count in old_rows.items():
        if (row[0],row[1]) not in owners:
            assert row[0]=="STATE_ALGIERS" and row[1]=="FRA" and row[2]!="french"
            target=(row[0],"MAS",*row[2:])
            assert new_rows[target]==count
            moved[row[0]]+=row[4]*count
    assert moved==EXPECTED_MOVES
    assert all(k[:2] in owners for k in new_rows)
    new_cultures=set(after["cultures"])-set(before["cultures"])
    new_religions=set(after["religions"])-set(before["religions"])
    assert new_cultures=={"aor1776_tongan"} and len(new_religions)==10
    a,b=country_faith(before),country_faith(after)
    faith={tag:[a[tag],v] for tag,v in b.items() if a[tag]!=v}
    assert set(faith)==EXPECTED_COUNTRIES,faith
    changed=subprocess.check_output(["git","diff","--name-only",args.base,args.head,"--","common","events","localization"],
                                    cwd=REPO,text=True).splitlines()
    assert changed,"No Phase 3 playable files in the provided ref"
    subprocess.run(["git","diff","--check",args.base,args.head],cwd=REPO,check=True)
    keys=add_dependencies(after,args.game,changed,before)
    laws={}
    for section,fields in (
        (("state_religion","millet_system","people_of_the_book","freedom_of_conscience","total_separation","state_atheism","caesaropapism"),RELIGION_FIELDS),
        (("subjecthood","national_supremacy"),CULTURE_FIELDS),
    ):
        for key in section:
            modifiers=after["laws"]["law_"+key]["modifiers"]
            laws[key]={name:int(modifiers[k]) if k in modifiers else None for name,k in fields.items()}
    receipt={"status":"IMPLEMENTED_READY_FOR_RUNTIME_VALIDATION","runtime_validation":False,
             "phase_2":totals(before),"phase_3":totals(after),"changed_pop_instructions":new_rows.total(),
             "locally_reclassified_instructions":known_old.total(),"reattached_nominal_by_state":dict(moved),
             "states_with_pop_changes":sorted({k[0] for k in new_rows}),
             "state_religions":faith,"new_cultures":sorted(new_cultures),"new_religions":sorted(new_religions),
             "localisation_keys_per_language":keys,"law_components":laws,
             "game_files":{name:hashlib.sha256((REPO/name).read_bytes()).hexdigest() for name in changed}}
    args.output.write_text(json.dumps(receipt,ensure_ascii=False,indent=2)+"\n",encoding="utf-8",newline="\n")
    print(json.dumps({k:v for k,v in receipt.items() if k not in {"law_components","game_files"}},ensure_ascii=False,indent=2))


if __name__=="__main__":
    main()
