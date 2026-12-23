"""W2 lane: print the plan entries relevant to W2 (read-only)."""
import json, sys
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8")
SPH = Path(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Heb")
p = json.loads((SPH / "strategy_plan_Heb.json").read_text(encoding="utf-8"))
print("top:", list(p.keys()))
for x in p["parents"]:
    if x["id"] in ("P04", "P05", "P06", "P07"):
        print(json.dumps(x, ensure_ascii=False))
for x in p["parts"]:
    if x["id"] == "W2":
        print(json.dumps(x, ensure_ascii=False))
print("cal_no_onset keys:", list(p["cal_no_onset"].keys()))
for k in p:
    if k not in ("parents", "parts", "cal_no_onset"):
        s = json.dumps(p[k], ensure_ascii=False)
        if any(t in s for t in ("3:", "4:1", "W2", "P05", "P06")):
            print("--", k, s[:1500])
