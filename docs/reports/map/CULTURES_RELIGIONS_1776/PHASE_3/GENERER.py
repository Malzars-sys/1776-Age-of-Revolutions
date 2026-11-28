"""Rebuild the Phase 3 atlas and inventories from repository snapshots and audits."""
import argparse
from collections import Counter, defaultdict
import importlib.util
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
P2 = ROOT.parent / "PHASE_2"
spec = importlib.util.spec_from_file_location("phase2_atlas", P2 / "GENERER.py")
p2 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(p2)

ANOMALIES = {
    "STATE_ALGIERS": "1 130 personnes restent dans un fragment FRA absent. Voir ANOMALIES_TERRITORIALES.tsv.",
    "STATE_ORAN": "Les 46 032 personnes du fragment FRA de 1836 restent à arbitrer entre le port espagnol et son arrière-pays.",
    "STATE_CONSTANTINE": "Les 31 480 personnes du fragment FRA restent à distinguer des concessions de La Calle et des territoires locaux.",
    "STATE_TAHITI": "301 Français catholiques hérités du scénario restent à dater. L’attribution tahitienne suit la résolution du bloc de carte.",
    "STATE_EASTERN_HIMALAYAS": "Le bloc bhoutanais représente la tradition dominante. Les communautés nyingma ne sont pas isolées dans les données.",
    "STATE_FORMOSA": "Les pratiques autochtones et chinoises restent agrégées par bloc et exigent un examen à l’échelle des communautés.",
    "STATE_NEWFOUNDLAND": "Le Labrador, la pêche saisonnière et les implantations mi’kmaq demandent une résolution géographique plus fine.",
    "STATE_SOUTH_AUSTRALIA": "Patries coloniales de base à réévaluer avec la formation et les migrations.",
    "STATE_TOGO": "L’attribution locale des communautés akan de ce fragment et les deux blocs fon semblables demandent une vérification.",
    "STATE_NORTH_MADAGASCAR": "Les petites minorités chrétiennes et musulmanes modélisées dans les fragments de l’Imerina demandent une datation.",
    "STATE_DAGESTAN": "Les agrégats nord-caucasiens mélangent des aires linguistiques et politiques qui exigent des sources locales.",
    "STATE_AMUR": "Le bloc sibérien du Qing demande une ventilation historiquement documentée.",
    "STATE_GUJARAT": "Blocs parsis identifiés par commentaire. Effectifs et implantation précise des communautés restent à établir.",
}
LABELS = {
    "aor1776_language_tongan": "Tongien",
    "aor1776_religious_group_yoruba": "Traditions yorùbá",
    "aor1776_religious_group_akan": "Traditions akan",
    "aor1776_religious_group_imerina": "Traditions de l’Imerina",
    "aor1776_religious_group_ryukyuan": "Traditions des Ryūkyū",
    "aor1776_religious_group_iranian": "Traditions religieuses iraniennes",
    "aor1776_religious_group_formosan": "Traditions autochtones de Formose",
    "heritage_group_eastern": "Groupe religieux oriental du moteur",
}
KEYS = {
    "culture": "Cultures des POP",
    "religion": "Religions des POP",
    "language": "Traits linguistiques",
    "language_group": "Groupes linguistiques",
    "cultural_heritage": "Héritages culturels",
    "heritage": "Groupes d’héritage culturel",
    "religious_heritage": "Héritages religieux",
    "religious_group": "Groupes religieux",
    "homeland": "Patries",
    "state_faith": "Religions d’État",
    "fragment": "Attributions par propriétaire",
}


def load(path):
    return json.loads(path.read_text(encoding="utf-8-sig"))


def fragments(model):
    rows = defaultdict(Counter)
    for pop in model["pops"]:
        rows[pop["state"]][pop["owner"], pop["culture"], pop["religion"]] += pop["size"]
    return rows


def state_comparison(before, after, left, right):
    changes = {}
    for state, new in after["states"].items():
        old = before["states"][state]
        kinds = []
        for key in KEYS.keys() - {"fragment", "homeland"}:
            if dict(old[key]) != dict(new[key]):
                kinds.append(key)
        if old["homeland"] != new["homeland"]:
            kinds.append("homeland")
        if left[state] != right[state]:
            kinds.append("fragment")
        if kinds:
            rows = [[*k, left[state][k], right[state][k]]
                    for k in sorted(left[state].keys() | right[state].keys())
                    if left[state][k] != right[state][k]]
            faith = [[tag, before["countries"][tag]["religion"], after["countries"][tag]["religion"]]
                     for tag in new["owners"] if before["countries"][tag]["religion"] != after["countries"][tag]["religion"]]
            changes[state] = {"kinds": [k for k in KEYS if k in kinds], "rows": rows, "faith": faith,
                              "added": sorted(set(new["homeland"]) - set(old["homeland"])),
                              "removed": sorted(set(old["homeland"]) - set(new["homeland"]))}
    return changes


def replace(html, old, new):
    if html.count(old) != 1:
        raise ValueError(f"Unexpected Phase 2 template for {old!r}")
    return html.replace(old, new, 1)


def render(template, dataset):
    template = replace(template, '<option value="current">1776 · phase 2</option>',
                       '<option value="phase3" selected>1776 · phase 3</option><option value="current">1776 · phase 2</option>')
    template = replace(template, '<label>Mettre en évidence',
                       '<label>États à afficher<select id="changes"><option value="">Tous</option>'
                       '<option value="delta">Modifiés entre les phases 2 et 3</option>'
                       '<option value="animist">Avec des POP animistes</option><option value="anomaly">Anomalies ouvertes</option>'
                       '</select></label><label>Mettre en évidence')
    template = replace(template, '<p id="delta"></p>', '<p id="delta"></p><div id="phaseDelta"></div>')
    template = replace(template, '</button></div>\n<div class="layout">', '</button>'
                       '<button data-state="STATE_TONGA">Tonga</button><button data-state="STATE_EASTERN_HIMALAYAS">Bhoutan</button>'
                       '<button data-state="STATE_YORUBA_STATES">Oyo</button><button data-state="STATE_ALGIERS">Alger</button></div>\n<div class="layout">')
    template = replace(template, 'let selected="STATE_HAWAIIAN_ISLANDS"', 'let selected="STATE_TONGA"')
    template = replace(template, 'function stateOptions(){', '''
const changeMode = el("changes");
function visibleState(key, state) {
  if (changeMode.value==="delta") return Object.hasOwn(data.changes, key);
  if (changeMode.value==="animist") return state.religion.some(([id, count])=>id==="animist" && count>0);
  if (changeMode.value==="anomaly") return Boolean(state.anomaly);
  return true;
}
function stateOptions(){''')
    template = replace(template, 'Object.entries(phase().states).sort', 'Object.entries(phase().states).filter(([k,s])=>visibleState(k,s)).sort')
    template = replace(template, 'if(!phase().states[selected]) selected=states[0][0];',
                       'if(!states.some(([key])=>key===selected)) selected=states[0]?.[0]||"";')
    template = replace(template, 'if(!state) continue;', 'if(!state) continue;\n    if(!visibleState(key,state)){colors[i]=none;continue;}')
    template = replace(template, 'if(!phase().states[key]) return;', 'if(!phase().states[key]||!visibleState(key,phase().states[key])) return;')
    template = replace(template, '  el("anomaly").textContent=state.anomaly||"";', '''
  el("anomaly").textContent=state.anomaly||"";
  showPhaseDelta();
''')
    template = replace(template, 'function updateStateFaith(){', '''
function showPhaseDelta(){
  const panel=el("phaseDelta");
  panel.replaceChildren();
  if (!["current","phase3"].includes(period.value)) return;
  const delta=data.changes[selected];
  if(!delta) return;
  const heading=document.createElement("h3");
  heading.textContent="Phase 2 → phase 3";
  const list=document.createElement("ul");
  const makeLine=text=>{const li=document.createElement("li");li.textContent=text;list.append(li);};
  makeLine(delta.kinds.map(key=>data.changeLabels[key]).join(" · "));
  const now=data.scenarios.phase3;
  for (const [tag,culture,religion,oldCount,newCount] of delta.rows){
    makeLine(tag+" · "+now.cultures[culture].fr+" · "+now.religions[religion].fr+" · "+format.format(oldCount)+" → "+format.format(newCount));
  }
  for (const [tag,oldFaith,newFaith] of delta.faith){
    makeLine(tag+" · Religion d’État · "+(now.religions[oldFaith]?.fr||oldFaith)+" → "+(now.religions[newFaith]?.fr||newFaith));
  }
  for (const [codes,action] of [[delta.added,"Patrie ajoutée"],[delta.removed,"Patrie retirée"]]){
    for(const code of codes) makeLine(action+" · "+now.cultures[code].fr);
  }
  panel.append(heading,list);
}
changeMode.addEventListener("change",()=>{
  if(changeMode.value==="delta") period.value="phase3";
  updateStateFaith();filterOptions();stateOptions();draw();
});
function updateStateFaith(){''')
    template = replace(template, 'Les effectifs proviennent des scripts.', 'Les effectifs sont nominaux et proviennent des scripts, fragments orphelins compris.')
    output, n = p2.EMBED.subn(lambda m:m[1]+json.dumps(dataset, ensure_ascii=False, separators=(",", ":")).replace("<","\\u003c")+m[3],template)
    if n != 1:
        raise ValueError("Phase 2 atlas has no unique embedded dataset")
    return output


def export(out, before, after, dataset, left, right):
    prev, now = dataset["scenarios"]["current"], dataset["scenarios"]["phase3"]
    for kind, key in (("cultures","culture"),("religions","religion")):
        def totals(model):
            counts = Counter()
            for row in model["pops"]:
                counts[row[key]] += row["size"]
            return counts
        old_count, new_count = totals(before), totals(after)
        fields = ("heritage","heritage_group","language","language_group","traditions","religion") if key == "culture" else ("heritage","group","icon","taboos")
        p2.table(out/f"{kind.upper()}.tsv", (key,"fr","en",*fields,"phase_2","phase_3","fournisseur"),
                 ([code,item["fr"],item["en"],*(item.get(field) for field in fields),old_count[code],new_count[code],item["source"]]
                  for code,item in sorted(after[kind].items())))
    p2.table(out/"IMPLANTATIONS.tsv", ("phase","état","TAG","culture","religion","effectif","fichier","ligne"),
             ([label,p["state"],p["owner"],p["culture"],p["religion"],p["size"],p["source"],p["line"]]
              for label,scenario in (("phase 2",before),("phase 3",after)) for p in scenario["pops"]))
    p2.table(out/"CHANGEMENTS.tsv", ("état","TAG","culture","religion","phase_2","phase_3"),
             ([state,*row] for state,change in sorted(dataset["changes"].items()) for row in change["rows"]))
    p2.table(out/"ANIMISTE_PAR_ETAT.tsv", ("état","phase_2","phase_3"),
             ([state,old,new] for state,entry in sorted(now["states"].items())
              for old in [dict(prev["states"][state]["religion"]).get("animist",0)]
              for new in [dict(entry["religion"]).get("animist",0)] if old or new))
    p2.table(out/"ETATS_ET_RELIGIONS.tsv", ("état","TAG","pays","religion_phase_2","religion_phase_3"),
             ([state,tag,now["countries"][tag]["fr"],prev["countries"][tag]["religion"],now["countries"][tag]["religion"]]
              for state,entry in sorted(now["states"].items()) for tag in entry["owners"]))
    p2.table(out/"AFFINITES.tsv", ("catégorie","identifiant","type","groupe","fournisseur"),
             ([kind,key,entry["type"],entry.get("group"),entry["source"]]
              for kind in ("traits","groups") for key,entry in sorted(after[kind].items())))
    p2.table(out/"PATRIES.tsv", ("état","phase_2","phase_3"),
             ([s,", ".join(prev["states"][s]["homeland"]),", ".join(entry["homeland"])]
              for s,entry in sorted(now["states"].items()) if entry["homeland"] or prev["states"][s]["homeland"]))
    owners = set(map(tuple,after["owners"]))
    p2.table(out/"ANOMALIES_TERRITORIALES.tsv", ("état","TAG_absent","culture","religion","phase_2","phase_3"),
             ([s,*key,left[s][key],right[s][key]] for s in sorted(left.keys()|right.keys())
              for key in sorted(left[s].keys()|right[s].keys()) if (s,key[0]) not in owners))


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("before",type=Path,help="Phase 2 mod.json from AUDIT.py")
    parser.add_argument("after",type=Path,help="Phase 3 mod.json from AUDIT.py")
    parser.add_argument("--output",type=Path,default=ROOT)
    options=parser.parse_args()
    before,after=load(options.before),load(options.after)
    source=(P2/"ATLAS.html").read_text(encoding="utf-8")
    dataset=json.loads(p2.EMBED.search(source)[2])
    assert set(dataset["scenarios"])=={"vanilla","before","after","current"}
    p2.LABELS.update(LABELS)
    p2.LABELS.update({item["heritage"]:item["fr"] for key,item in after["religions"].items()
                      if key not in before["religions"]})
    p2.ANOMALIES.update(ANOMALIES)
    old=dataset["scenarios"]["current"]
    now=p2.current(after,old)
    p2.morph(now)
    left,right=fragments(before),fragments(after)
    dataset["scenarios"]["phase3"]=now
    dataset["changeLabels"]=KEYS
    dataset["changes"]=state_comparison(old,now,left,right)
    options.output.mkdir(parents=True,exist_ok=True)
    (options.output/"ATLAS.html").write_text(render(source,dataset),encoding="utf-8",newline="\n")
    export(options.output,before,after,dataset,left,right)


if __name__=="__main__":
    main()
