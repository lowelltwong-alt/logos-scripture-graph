import json, sys, re
from pathlib import Path
SP = Path(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable")
REV = SP / "Rev"
out = Path(sys.argv[1])
L = []
pat = re.compile(r"(?<![\d.:])(4:\d+|5:\d+)(?!\d)|\bP11\b|\bP12\b|\bW3\b|throne|scroll|Rev\.4\.|Rev\.5\.")


def walk(x, path=""):
    if isinstance(x, dict):
        for k, v in x.items():
            yield from walk(v, path + "." + k)
    elif isinstance(x, list):
        for i, v in enumerate(x):
            yield from walk(v, path + "[%d]" % i)
    elif isinstance(x, str):
        yield path, x


for name in ["phase0_landed/SB/strategy_ruling_sb.json", "phase0_landed/T1B/t1_ruling_t1b.json",
             "phase0_landed/T3B/t3_ruling_t3b.json", "phase0_landed/FXB/fx_ruling_fxb.json"]:
    d = json.loads((REV / name).read_text(encoding="utf-8"))
    L.append("##### %s top keys: %s" % (name, sorted(d.keys()) if isinstance(d, dict) else type(d)))
    for p, s in walk(d):
        if pat.search(s):
            L.append("%s: %s" % (p, s[:700]))
# also scan the sb ruling for 'writer' rules
d = json.loads((REV / "phase0_landed/SB/strategy_ruling_sb.json").read_text(encoding="utf-8"))
for p, s in walk(d):
    if re.search(r"writer|brief", s, re.I) and not pat.search(s):
        L.append("SBwriter %s: %s" % (p, s[:400]))
out.write_text("\n".join(L) + "\n", encoding="utf-8")
print("lines", len(L))
