"""Preserve milestone rows despite the native game's rotating diagnostic logs."""
from pathlib import Path
import sys
import time

profiles=Path(sys.argv[1])
active=[profiles/arm for arm in ("EXACT_PHASE_2","EXACT_PHASE_1")]
seen={p:set() for p in active}
stamps={}
deadline=time.monotonic()+2000
while time.monotonic()<deadline:
    for profile in active:
        if not (profile/"witnesses").exists():
            continue
        for path in (profile/"logs").glob("debug*.log"):
            try:
                stat=path.stat()
                stamp=stat.st_size,stat.st_mtime_ns
                if stamps.get(path)==stamp:
                    continue
                data=path.read_bytes()
            except OSError:
                continue
            new=[]
            for line in data.splitlines():
                if b"AOR1776P2|DAY|" not in line:
                    continue
                if line in seen[profile]:
                    continue
                seen[profile].add(line)
                new.append(line)
                print(profile.name,line.decode("utf-8",errors="replace"),flush=True)
            if new:
                with (profile/"witnesses/RECOVERED_MILESTONES.txt").open("ab") as f:
                    f.write(b"\n".join(new)+b"\n")
            stamps[path]=stamp
    if all((p/"witnesses/EXIT.json").exists() for p in active):
        break
    time.sleep(.7)
