"""Keep only the stories NOT rewritten: filter the first writing's raw merged files and the corrections. usage: keep_raw.py REWRITTEN_IDS.json CORRECTIONS_IN.json CORRECTIONS_OUT.json OUTDIR RAW.json..."""
import json, sys
from pathlib import Path
rw = {x[-3:] for x in json.load(open(sys.argv[1], encoding="utf-8"))}; C = json.load(open(sys.argv[2], encoding="utf-8")); O = Path(sys.argv[4]); O.mkdir()
keep = [c for c in C["corrections"] if c["decision"] not in rw]
json.dump({**C, "schema": C.get("schema"), "why": C.get("why", "") + " Version 5: only the corrections on stories kept from the first writing; the second writing replaced the others.", "corrections": keep}, open(sys.argv[3], "x", encoding="utf-8", newline="\n"), ensure_ascii=False, indent=1)
for p in sys.argv[5:]:
    d = {k: v for k, v in json.load(open(p, encoding="utf-8")).items() if k[-3:] not in rw}; json.dump(d, open(O / Path(p).name, "x", encoding="utf-8", newline="\n"), ensure_ascii=False, indent=1); print(Path(p).name, len(d))
print("corrections kept", len(keep), "of", len(C["corrections"]))
