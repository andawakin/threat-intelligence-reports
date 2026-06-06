#!/usr/bin/env python3
import csv, sys
from pathlib import Path
required={"indicator","type","description","confidence","source","tlp","notes"}
valid_conf={"High","Medium","Low","N/A"}
valid_tlp={"CLEAR","GREEN","AMBER","RED","N/A"}
errors=0
for p in sys.argv[1:]:
    with Path(p).open(newline="", encoding="utf-8") as f:
        r=csv.DictReader(f)
        missing=required-set(r.fieldnames or [])
        if missing:
            print(f"{p}: missing columns {sorted(missing)}"); errors+=1; continue
        for i,row in enumerate(r,2):
            if row["confidence"] not in valid_conf: print(f"{p}:{i}: invalid confidence"); errors+=1
            if row["tlp"] not in valid_tlp: print(f"{p}:{i}: invalid tlp"); errors+=1
print("IOC validation passed." if errors==0 else f"Validation errors: {errors}")
raise SystemExit(1 if errors else 0)
