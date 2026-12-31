# -*- coding: utf-8 -*-
import json, collections
OUT = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_L1F_W4\work"
rep = json.load(open(OUT + r"\W4_rows.jsonl.validator_report.json", encoding="utf-8"))
fl = rep["universals"]["flags"]
print(dict(collections.Counter(f["claim"] for f in fl)))
for f in fl:
    if f["claim"].lower() not in ("first", "second", "third", "fourth", "fifth", "sixth", "seventh"):
        print(f["path"], "|", f["claim"], "|", f["context"][:150].replace("\n", " "))
print(rep["register"]["by_class"])
