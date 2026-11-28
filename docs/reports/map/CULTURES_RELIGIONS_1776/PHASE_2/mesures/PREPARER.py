"""Create isolated, identical milestone instrumentation for both models."""
from pathlib import Path
import json
import re
import sys

lab, baseline, revised, game, seed = map(Path,sys.argv[1:])
fixture = lab/"exact_telemetry"


def write(path,text,bom=False):
    path.parent.mkdir(parents=True,exist_ok=True)
    with path.open("x",encoding="utf-8-sig" if bom else "utf-8") as f:
        f.write(text)


def json_file(path,data):
    write(path,json.dumps(data,indent=2)+"\n")


json_file(fixture/".metadata/metadata.json",{
    "name":"1776 demographic benchmark milestones",
    "version":"1",
    "supported_game_version":"1.15.*",
    "game_custom_data":{"multiplayer_synchronized":True},
})
days=(14,28,56,180)
scope=["on_game_started_after_lobby = { on_actions = { aor1776_culture_probe_start } }",
       "aor1776_culture_probe_start = { effect = {",
       ' debug_log = "AOR1776P2|DAY|0|[TimeKeeper.GetCurrentDate.GetString]"',
       " c:FRA ?= {"]
events=["namespace = aor1776_culture_probe"]
for i,day in enumerate(days,1):
    scope.append(f"  trigger_event = {{ id = aor1776_culture_probe.{i} days = {day} }}")
    events.extend((f"aor1776_culture_probe.{i} = {{"," type = country_event"," hidden = yes",
                  f' immediate = {{ debug_log = "AOR1776P2|DAY|{day}|[TimeKeeper.GetCurrentDate.GetString]" }}',"}"))
write(fixture/"common/on_actions/zz_aor1776_demography_probe.txt","\n".join(scope+[" }","} }",""]),True)
write(fixture/"events/aor1776_demography_probe.txt","\n".join(events+[""]),True)

gui_path = "gui/timemanip.gui"
for root in (baseline,revised):
    assert not (root/gui_path).exists(),root
native = (game/gui_path).read_text(encoding="utf-8-sig")
anchor = r'(?m)^(\s*)name = "timemanip"[^\n]*$'
macro = """
state = {
    name = aor1776_demography_start_save
    trigger_when = "[And(IsInGame, Not(GetVariableSystem.Exists('aor1776_demography_start_saved')))]"
    on_start = "[GetVariableSystem.Set('aor1776_demography_start_saved', 'yes')]"
    on_finish = "[ExecuteConsoleCommand('save aor_demography_day0')]"
    duration = 0
}
"""
gui,n = re.subn(anchor,lambda m:m[0]+"\n"+macro,native)
assert n==1
write(fixture/gui_path,gui,True)

settings=json.loads((seed/"pdx_settings.json").read_text(encoding="utf-8-sig"))
settings["game"]["save_file_format"]="text"
settings["game"]["autosave"]="monthly"
for label,mod in (("EXACT_PHASE_1",baseline),("EXACT_PHASE_2",revised)):
    profile=lab/"profiles"/label
    json_file(profile/"pdx_settings.json",settings)
    json_file(profile/"content_load.json",{
        "enabledUGC":[],"disabledDLC":[],
        "enabledMods":[{"path":mod.as_posix()},{"path":fixture.as_posix()}],
    })
