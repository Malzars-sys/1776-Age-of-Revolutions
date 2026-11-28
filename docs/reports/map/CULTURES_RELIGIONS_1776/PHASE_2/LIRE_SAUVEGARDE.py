"""Read the isolated native text saves without changing them."""
import argparse
from collections import Counter, defaultdict
from datetime import datetime, timedelta, timezone
import json
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[5]
sys.path.insert(0,str(ROOT/"tools/performance"))
from simperf56_save_state import records, sections

ITEM = re.compile(r"(?m)^(\d+)=\{")
FIELD = re.compile(r'(?m)^\t(\w+)=("[^"\r\n]*"|[^ \t\r\n{]+)$')
DATE = re.compile(r"\bgame_date=([\d.]+)")
TEST_STATES = {"STATE_HAWAIIAN_ISLANDS","STATE_NEWFOUNDLAND","STATE_SOUTH_AUSTRALIA","STATE_SOUTH_ISLAND",
               "STATE_NORTH_ISLAND","STATE_TAHITI","STATE_DAHOMEY","STATE_ALGIERS","STATE_ORAN","STATE_CONSTANTINE"}
TEST_COUNTRIES = {"HAW","HMA","HWA","DAH","UNT","TTI","NTU","PLY","GBR","KON"}
TEST_CULTURES = {"hawaiian","maori","fon","australian","aor1776_beothuk"}


def entries(text, span):
    matches = list(ITEM.finditer(text,*span))
    boundaries = [m.start() for m in matches[1:]]+[span[1]]
    for record,following in zip(matches,boundaries):
        yield record[1],text[record.end():following]


def fields(entry):
    return {key:value.strip('"') for key,value in FIELD.findall(entry)}


def add_individuals(p, rows):
    rows["objects"] += 1
    for key in ("workforce","dependents","num_working_adults","num_dependents"):
        value=p.get(key)
        if value is not None:
            rows[key] += int(value)


def read_save(path):
    text = path.read_text(encoding="utf-8-sig")
    spans = sections(text)
    cultures = {}
    homelands = defaultdict(list)
    for ident,raw in entries(text,spans["cultures"]):
        culture = fields(raw).get("type")
        if culture:
            cultures[ident] = culture
        match = re.search(r"(?m)^\tcore_states=\{([^}]*)\}",raw)
        if match and culture in TEST_CULTURES:
            homelands[culture].extend(match[1].split())
    countries = {}
    country_details = {}
    for ident,country in records(text,spans["country_manager"]):
        tag = str(country.one("definition","")).strip('"')
        if not tag:
            continue
        countries[ident]=tag
        if tag in TEST_COUNTRIES and country.one("dead")!="yes":
            country_details[tag] = {"religion":country.one("religion")}
    states = {}
    selected = defaultdict(list)
    for ident,raw in entries(text,spans["states"]):
        state = fields(raw)
        region = state.get("region")
        if region:
            tag = countries.get(state.get("country"))
            states[ident] = region,tag
            if region in TEST_STATES:
                selected[region].append(tag)
    groups = defaultdict(Counter)
    population = Counter()
    for _,raw in entries(text,spans["pops"]):
        p = fields(raw)
        if not p.get("type"):
            continue
        add_individuals(p,population)
        region,tag = states.get(p.get("location"),(None,None))
        culture = cultures.get(p.get("culture"),p.get("culture"))
        if region in TEST_STATES and culture and p.get("religion"):
            add_individuals(p,groups[region,tag,culture,p["religion"]])
    ai = Counter(fields(raw).get("enabled","unspecified") for _,raw in entries(text,spans["ai"])
                 if re.search(r"(?m)^\tcountry=\d+\s*$",raw))
    rules = re.search(r"\bgame_rules=\{\s*settings=\{([^}]*)\}",text[:4096])
    return {"date":DATE.search(text[:4096])[1],"bytes":path.stat().st_size,
            "game_rules":rules[1].split() if rules else [],
            "runtime_population":dict(population),"ai_country_records":dict(ai),
            "country_religions":country_details,"owners":selected,"homelands":homelands,
            "selected_population":[dict(region=region,owner=tag,culture=culture,religion=religion,**count)
                                   for (region,tag,culture,religion),count in groups.items()]}


def read_profile(path):
    launch = json.loads((path/"witnesses/LAUNCH.json").read_text(encoding="utf-8-sig"))
    start = datetime.fromisoformat(launch["started_utc"])
    stats = (path/"logs/custom_automated_stats.log").read_text(encoding="utf-8-sig")
    engine = {k:float(v) for k,v in re.findall(r"\[AUTOMATION_SINGLE_STAT\]\[([^]]+)\]:\[([\d.]+)\]",stats)}
    samples = {}
    for save in sorted((path/"witnesses").glob("*_*.v3")):
        with save.open("rb") as stream:
            match = DATE.search(stream.read(2048).decode("utf-8",errors="replace"))
        if not match:
            continue
        date = ".".join(match[1].split(".")[:3])
        if date in samples:
            continue
        stamp = int(save.name.split("_",1)[0])
        finish = datetime(1,1,1,tzinfo=timezone.utc)+timedelta(microseconds=stamp//10)
        samples[date] = {"save":save.name,"seconds_since_launch":round((finish-start).total_seconds(),2)}
    for date in ("1776.1.1","1776.2.1","1776.7.1"):
        if date in samples:
            entry=samples[date]
            entry.update(read_save(path/"witnesses"/entry["save"]))
    return {"engine_sha256":launch["exe_sha256"],"startup_stats_s":engine,
            "launch_args":[x for x in launch["arguments"] if not x.startswith("--userdir=")],
            "campaign_samples":samples}


if __name__ == "__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("profile",type=Path)
    parser.add_argument("output",type=Path)
    args=parser.parse_args()
    evidence=read_profile(args.profile)
    args.output.write_text(json.dumps(evidence,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    print(evidence["startup_stats_s"])
    for date,row in evidence["campaign_samples"].items():
        print(date,row["seconds_since_launch"],row.get("runtime_population"))
