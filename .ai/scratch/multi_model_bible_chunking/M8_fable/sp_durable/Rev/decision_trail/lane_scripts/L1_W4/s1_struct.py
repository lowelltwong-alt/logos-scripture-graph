"""Structure survey of pinned JSON inputs (read-only). Prints keys, types, lengths, truncated samples."""
import json, sys
from pathlib import Path

SP = Path(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable")
FILES = {
    "pmarks": SP / "Rev" / "pmarks_Rev.json",
    "devinv": SP / "Rev" / "rev_device_inventory.json",
    "depart": SP / "Rev" / "rev_web_departures.v1.json",
    "plan": SP / "Rev" / "strategy_plan_Rev.json",
    "offmap": SP / "Rev" / "web_greek_offset_map.json",
}


def short(x, n=160):
    s = json.dumps(x, ensure_ascii=False)
    return s if len(s) <= n else s[:n] + "..."


def survey(name, obj, depth=0, maxdepth=2, prefix=""):
    pad = "  " * depth
    if isinstance(obj, dict):
        for k, v in obj.items():
            t = type(v).__name__
            ln = len(v) if isinstance(v, (list, dict, str)) else ""
            if isinstance(v, (dict, list)) and depth < maxdepth:
                print(f"{pad}{prefix}{k}: {t}[{ln}]")
                if isinstance(v, dict):
                    survey(name, v, depth + 1, maxdepth)
                else:
                    if v:
                        print(f"{pad}  [0]= {short(v[0])}")
            else:
                print(f"{pad}{prefix}{k}: {t}[{ln}] = {short(v, 120)}")


for name, p in FILES.items():
    print("=====", name)
    d = json.loads(p.read_text(encoding="utf-8"))
    md = 1 if name in ("devinv",) else 2
    survey(name, d, 0, md)

# rulings: only the named keys, sizes
for name, rel, key in (("t1b", "Rev/phase0_landed/T1B/t1_ruling_t1b.json", "writer_brief_rules"),
                       ("t3b", "Rev/phase0_landed/T3B/t3_ruling_t3b.json", "writer_brief_bindings"),
                       ("fxb", "Rev/phase0_landed/FXB/fx_ruling_fxb.json", "writer_brief_bindings")):
    d = json.loads((SP / rel).read_text(encoding="utf-8"))
    v = d.get(key)
    print("=====", name, key, type(v).__name__, len(v) if v is not None else None, "chars", len(json.dumps(v, ensure_ascii=False)))
