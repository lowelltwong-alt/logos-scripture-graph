import json
from pathlib import Path
SP = Path(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable")


def sh(x, n=200):
    s = json.dumps(x, ensure_ascii=False)
    return s if len(s) <= n else s[:n] + "..."


dv = json.loads((SP / "Rev/rev_device_inventory.json").read_text(encoding="utf-8"))
print("devinv top:", [(k, type(v).__name__, len(v) if hasattr(v, "__len__") else "") for k, v in dv.items()])
# find formula container
for k, v in dv.items():
    if isinstance(v, dict) and len(v) > 50:
        fk = next(iter(v))
        print("bigdict", k, "first key", fk, "->", sh(v[fk], 700))
    if isinstance(v, list) and len(v) > 50:
        print("biglist", k, sh(v[0], 700))
print("attribution:", sh(dv.get("attribution"), 400))
dp = json.loads((SP / "Rev/rev_web_departures.v1.json").read_text(encoding="utf-8"))
print("depart top:", [(k, type(v).__name__, len(v) if hasattr(v, "__len__") else "") for k, v in dp.items()])
for k, v in dp.items():
    if isinstance(v, list) and v:
        print("deplist", k, sh(v[0], 500))
pl = json.loads((SP / "Rev/strategy_plan_Rev.json").read_text(encoding="utf-8"))
print("plan top:", [(k, type(v).__name__, len(v) if hasattr(v, "__len__") else "") for k, v in pl.items()])
for k, v in pl.items():
    if isinstance(v, list) and v and isinstance(v[0], dict):
        print("planlist", k, sh(v[0], 400))
pm = json.loads((SP / "Rev/pmarks_Rev.json").read_text(encoding="utf-8"))
print("pm sbl site sample", sh(pm["sbl_variant_sites"].get("Rev.6.2")), "rpsbl sample", sh(pm["rp_sbl_differences"][:2]),
      "fn sample", sh(next(iter(pm["web_footnote_verses"].items()))), "webmid", sh(pm["web_paragraph_midverse"][:2]))
