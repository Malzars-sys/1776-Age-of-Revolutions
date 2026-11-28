"""Inventory the scripted 1836 and 1776 populations and acceptance inputs."""
from collections import Counter, defaultdict
import csv
from decimal import Decimal
import json
from pathlib import Path
import re
import sys

repo, game, output = map(Path, sys.argv[1:])
sys.path.insert(0,str(repo/"tools/compatibility"))
from issue24_map_dlc_audit import Audit, bare, plain, with_ancestors

folders = {
    "cultures":"common/cultures",
    "religions":"common/religions",
    "traits":"common/discrimination_traits",
    "groups":"common/discrimination_trait_groups",
    "states":"map_data/state_regions",
    "regions":"common/strategic_regions",
    "countries":"common/country_definitions",
    "laws":"common/laws",
}
conditional_keys={"if","else","else_if","switch","trigger_if","trigger_else","limit","random_list","random","first_valid"}
loc_pattern=re.compile(r'^\s*([^\s:#]+):\s*\d*\s*"((?:[^"\\]|\\.)*)"')

def scalar(node,key):
    return plain(node.one(key))

def list_field(node,key):
    return [item for group in node.children(key) for item in bare(group)]

def localisation(locale,needed,native):
    paths={}
    for base in ((game,) if native else (game,repo)):
        for path in (base/"localization"/locale).rglob("*.yml"):
            paths[path.relative_to(base).as_posix().lower()] = (path,base)
    found={}
    for rel,(path,base) in sorted(paths.items(),key=lambda x:("/replace/" in x[0], x[0])):
        for line in path.read_text(encoding="utf-8-sig").splitlines():
            p=loc_pattern.match(line)
            if p and p[1] in needed:
                found[p[1]]=p[2].replace('\\"','"')
    return found

def inventory(native):
    audit=Audit(repo,game,native)
    pools={name:audit.load(name,path) for name,path in folders.items()}
    duplicate={cat:{key:[entry[1] for entry in vals] for key,vals in pool.items() if len(vals)>1}
               for cat,pool in pools.items()}
    primary={label:{key:vals[-1] for key,vals in pool.items()} for label,pool in pools.items()}
    france=localisation("french",set().union(*map(set,primary.values())),native)
    english=localisation("english",set().union(*map(set,primary.values())),native)
    traits={key:{"type":scalar(node,"type"),"group":scalar(node,"trait_group"),"source":source}
            for key,(node,source,_) in primary["traits"].items()}
    groups={key:{"type":scalar(node,"type"),"source":source} for key,(node,source,_) in primary["groups"].items()}
    def labels(key):
        return {"fr":france.get(key,key),"en":english.get(key,key)}

    cultures={}
    religions={}
    for key,(node,source,_) in primary["cultures"].items():
        heritage, language=scalar(node,"heritage"),scalar(node,"language")
        cultures[key]={**labels(key),"heritage":heritage,"heritage_group":traits.get(heritage,{}).get("group"),
                       "language":language,"language_group":traits.get(language,{}).get("group"),
                       "traditions":list_field(node,"traditions"),"religion":scalar(node,"religion"),
                       "source":source}
    for key,(node,source,_) in primary["religions"].items():
        heritage=scalar(node,"heritage")
        religions[key]={**labels(key),"heritage":heritage,"group":traits.get(heritage,{}).get("group"),
                        "taboos":list_field(node,"taboos"),"icon":scalar(node,"icon"),"source":source}
    regions=defaultdict(list)
    for key,(node,_,_) in primary["regions"].items():
        for state in list_field(node,"states"):
            regions[state].append(key)
    states={}
    for key,(node,source,_) in primary["states"].items():
        if not key.startswith("STATE_"):
            continue
        states[key]={**labels(key),"regions":regions[key],"profile":Path(source).name,
                     "provinces":list_field(node,"provinces"),"source":source}
    countries={}
    for key,(node,source,_) in primary["countries"].items():
        if not re.fullmatch(r"[A-Z0-9]{3,8}",key):
            continue
        countries[key]={**labels(key),"cultures":list_field(node,"cultures"),"declared_religion":scalar(node,"religion"),
                        "capital":scalar(node,"capital"),"source":source}
    owners=set()
    homeland=[]
    records=[]
    country_history=[]
    for folder in ("common/history/states","common/history/pops","common/history/population","common/history/countries"):
        for file in audit.paths(folder):
            nodes,raw,source=audit.read(file)
            for node,ancestors in with_ancestors(nodes):
                key=node.key
                if key not in ("create_pop","create_state","add_homeland","remove_homeland","activate_law","set_state_religion"):
                    continue
                scopes=[a.key for a in ancestors]
                state=next((s.removeprefix("s:") for s in reversed(scopes) if s.startswith("s:STATE_")),None)
                tag=next((s.split(":",1)[1] for s in reversed(scopes) if s.startswith("region_state:")),None)
                is_conditional=any(s in conditional_keys for s in scopes)
                line=raw.count("\n",0,node.start)+1
                if key=="create_state" and state:
                    owner=scalar(node,"country")
                    if owner and owner.startswith("c:"):
                        owners.add((state,owner[2:]))
                elif key in ("add_homeland","remove_homeland") and state and isinstance(node.value,str):
                    homeland.append({"state":state,"culture":plain(node.value).removeprefix("cu:"),
                                     "action":key,"conditional":is_conditional,"source":source,"line":line})
                elif key=="create_pop":
                    culture=scalar(node,"culture")
                    declared=scalar(node,"religion")
                    size=scalar(node,"size")
                    try:
                        amount=Decimal(size)
                        if not amount.is_finite():
                            raise ValueError(size)
                        amount=int(amount) if amount==int(amount) else float(amount)
                    except (ValueError,TypeError,ArithmeticError):
                        amount=None
                    religion=(declared.removeprefix("rel:") if declared else cultures.get(culture,{}).get("religion"))
                    records.append({"state":state,"owner":tag,"culture":culture,"declared_religion":declared,
                                    "religion":religion,"size":amount,"conditional":is_conditional,
                                    "pop_type":scalar(node,"pop_type") or scalar(node,"type"),"source":source,"line":line})
                elif folder.endswith("/countries"):
                    country=next((s[2:] for s in reversed(scopes) if s.startswith("c:")),None)
                    value=plain(node.value)
                    if country and value:
                        country_history.append({"country":country,"action":key,"value":value,
                                                "conditional":is_conditional,"source":source,"line":line})
    laws={}
    for key,(node,source,raw) in primary["laws"].items():
        modifiers={n.key:plain(n.value) for n,_ in with_ancestors(node.children()) if n.key.startswith("country_acceptance_")}
        if modifiers:
            laws[key]={**labels(key),"source":source,"line":raw.count("\n",0,node.start)+1,
                       "group":scalar(node,"group"),"modifiers":modifiers}
    return {"native":native,"cultures":cultures,"religions":religions,"traits":traits,"groups":groups,
            "states":states,"countries":countries,"owners":sorted(owners),"homelands":homeland,"pops":records,
            "country_history":country_history,"laws":laws,"errors":audit.errors,
            "duplicate":{name:d for name,d in duplicate.items() if d},
            "replace_paths":audit.replace_paths,"hashes":audit.hashes,"masks":sorted(set(audit.masks))}

def summary(data):
    pops=data["pops"]
    result={"cultures":len(data["cultures"]),"religions":len(data["religions"]),"states":len(data["states"]),
            "pops":len(pops),"persons":sum(p["size"] or 0 for p in pops),
            "active_cultures":len({p["culture"] for p in pops if p["size"]}),
            "active_religions":len({p["religion"] for p in pops if p["size"]}),
            "fallback_religion":sum(p["size"] or 0 for p in pops if not p["declared_religion"]),
            "conditional":sum(p["conditional"] for p in pops),"homelands":len(data["homelands"]),
            "errors":data["errors"],"unresolved":dict(Counter(
                category for p in pops for category,bad in (
                    ("culture",p["culture"] not in data["cultures"]),
                    ("religion",p["religion"] not in data["religions"]),
                    ("state",p["state"] not in data["states"]),
                    ("owner",p["owner"] not in data["countries"]),
                    ("number",p["size"] is None),
                ) if bad))}
    return result

output.mkdir(parents=True,exist_ok=True)
for name,native in (("vanilla",True),("mod",False)):
    data=inventory(native)
    (output/f"{name}.json").write_text(json.dumps(data,ensure_ascii=False),encoding="utf-8")
    print(name,json.dumps(summary(data)))
