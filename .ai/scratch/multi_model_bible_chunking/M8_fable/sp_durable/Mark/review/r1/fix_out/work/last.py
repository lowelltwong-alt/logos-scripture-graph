import json
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Mark" + "\\"
OUT = r"C:\Users\lowel\AppData\Local\Temp\claude\s\811667503927\scratchpad\mark_rv\fix" + "\\"
L = json.load(open(SP + r"review\r1\FIX_LIST.json", encoding="utf-8")); items = L["items"] if isinstance(L, dict) else L
for i in items:
    s = json.dumps(i, ensure_ascii=False)
    if i.get("n") in (1, 2) or "W3-010" in s or "W11-011" in s: print("ITEM", s[:1500], "\n")
print("kinds", {k: sum(1 for i in items if i.get("kind") == k) for k in set(i.get("kind") for i in items)})
g = json.load(open(OUT + "FIX_LOG.json", encoding="utf-8"))["items"]
print("log", len(g), "done", sum(x["status"] == "done" for x in g))
for x in g:
    if x["note"]: print("NOTE", x["n"], list(x["rows"]), x["note"][:300])
for i, l in enumerate(open(SP + r"writer_lanes\BRIEF_W9.md", encoding="utf-8"), 1):
    if 149 <= i <= 426 and "frontier" in l: print("W9:%d %s" % (i, l.strip()[:300]))
