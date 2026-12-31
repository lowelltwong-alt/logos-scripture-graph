import json, sys
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
W = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_L2O_W6\work"
sys.path.insert(0, SP + r"\Rev\tools")
rows = [json.loads(x) for x in open(W + r"\W6_rows.copy.jsonl", encoding="utf-8") if x.strip()]
out = []
skip = {"book", "model_id", "writer_attempt_id", "writer_part", "non_authorizing", "review_status", "language"}
for r in rows:
    out.append("=" * 20 + " " + r["decision_id"])
    for k, v in r.items():
        if k in skip:
            continue
        if isinstance(v, str):
            # break sentences for reading
            out.append(f"[{k}] " + v.replace(". ", ".\n    "))
        elif isinstance(v, list):
            out.append(f"[{k}]")
            for i, x in enumerate(v):
                out.append(f"   - {x if isinstance(x, str) else json.dumps(x, ensure_ascii=False)}")
        else:
            out.append(f"[{k}] " + json.dumps(v, ensure_ascii=False))
open(W + r"\rows_dump.txt", "w", encoding="utf-8", newline="\n").write("\n".join(out) + "\n")

def vs(a, b):
    return [(11, v) for v in range(a, b)]
keys = [(11, v) for v in range(13, 20)] + [(12, v) for v in range(1, 19)] + [(13, v) for v in range(1, 19)] + [(14, 1), (14, 2)]
w = {}
for name in ("rp", "sbl"):
    d = {}
    for l in open(SP + rf"\Rev\Rev_{name}.txt", encoding="utf-8"):
        l = l.rstrip("\n")
        if "\t" in l:
            a, t = l.split("\t", 1)
            d[a] = t
    w[name] = d
wtxt = open(SP + r"\Rev\Rev_web_clean.txt", encoding="utf-8").read().split("\n")
print("web sample", wtxt[:2], len(wtxt))
web = {}
for l in wtxt:
    if "\t" in l:
        a, t = l.split("\t", 1)
        web[a] = t
o2 = []
for c, v in keys:
    k = f"Rev.{c}.{v}"
    o2.append(f"{k}\n  RP : {w['rp'].get(k)}\n  SBL: {w['sbl'].get(k)}\n  WEB: {web.get(k)}")
open(W + r"\text_dump.txt", "w", encoding="utf-8", newline="\n").write("\n".join(o2) + "\n")
pm = json.load(open(SP + r"\Rev\pmarks_Rev.json", encoding="utf-8"))
print("pmarks keys", {k: (type(v).__name__, len(v) if hasattr(v, "__len__") else v) for k, v in pm.items()})
dep = json.load(open(SP + r"\Rev\rev_web_departures.v1.json", encoding="utf-8"))
print("dep keys", {k: (type(v).__name__, len(v) if hasattr(v, "__len__") else v) for k, v in dep.items()})
for ch in (11, 12, 13):
    pass
dev = json.load(open(SP + r"\Rev\rev_device_inventory.json", encoding="utf-8"))
print("dev keys", {k: (type(v).__name__, len(v) if hasattr(v, "__len__") else v) for k, v in dev.items()})
inv = json.load(open(SP + r"\Rev\verse_inventory.json", encoding="utf-8"))
print("inv", json.dumps(inv, ensure_ascii=False)[:500])
