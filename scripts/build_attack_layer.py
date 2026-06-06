#!/usr/bin/env python3
import csv, json, sys
from pathlib import Path
def c(s): return "#ffb000" if float(s)>=3 else "#ffe766" if float(s)>=2 else "#fff2b2"
if len(sys.argv)!=3:
    print("Usage: python scripts/build_attack_layer.py input.csv output-layer.json"); raise SystemExit(1)
inp, out = Path(sys.argv[1]), Path(sys.argv[2])
tech=[]
with inp.open(newline="", encoding="utf-8") as f:
    for r in csv.DictReader(f):
        if r.get("technique_id","").strip():
            tech.append({"techniqueID":r["technique_id"],"score":float(r.get("score","1") or 1),"comment":r.get("comment",""),"color":c(r.get("score","1") or 1)})
layer={"versions":{"attack":"16","navigator":"5.1.0","layer":"4.5"},"name":inp.parent.parent.name,"domain":"enterprise-attack","techniques":tech}
out.parent.mkdir(parents=True, exist_ok=True); out.write_text(json.dumps(layer, indent=2), encoding="utf-8")
print(f"Wrote {out}")
