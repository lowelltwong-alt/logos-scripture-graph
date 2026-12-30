import json, re, hashlib, sys
sys.path.insert(0, ".")
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Mark" + "\\"
OUT = r"C:\Users\lowel\AppData\Local\Temp\claude\s\811667503927\scratchpad\mark_rv\fix" + "\\"
rp = open(SP + "Mark_rp.txt", encoding="utf-8", newline="").read(); sb = open(SP + "Mark_sbl.txt", encoding="utf-8", newline="").read()
from wi import T
load = lambda p: [json.loads(x) for x in open(p, encoding="utf-8", newline="").read().split("\n") if x]
b = load(SP + r"review\r1\reviewed_rows.jsonl"); a = load(OUT + "rows_fixed.jsonl"); B = {r["decision_id"]: r for r in b}
data = open(OUT + "rows_fixed.jsonl", "rb").read(); print("CR", data.count(b"\r"), "ends LF", data.endswith(b"\n"), "sha", hashlib.sha256(data).hexdigest())
# 1. every Greek run in every changed field is in a pinned witness; a tagged run is in its own verse
G = re.compile(r"[\u0370-\u03ff\u1f00-\u1fff\u2e00-\u2e0f\u27e6\u27e7\u2019\u02bc\u0300-\u036f]+(?:[ ,.;·]+[\u0370-\u03ff\u1f00-\u1fff\u2e00-\u2e0f\u27e6\u27e7][\u0370-\u03ff\u1f00-\u1fff\u2e00-\u2e0f\u27e6\u27e7\u2019\u02bc\u0300-\u036f]*)*")
n = bad = tagged = 0
for r in a:
    o = B.get(r["decision_id"], {})
    for f, v in r.items():
        if v == o.get(f): continue
        for s in (v if isinstance(v, list) else [v]):
            if not isinstance(s, str): continue
            for m in G.finditer(s):
                g = m.group(0).strip(" ,.;·"); 
                if not re.search(r"[\u0370-\u03ff\u1f00-\u1fff]", g): continue
                n += 1
                if g not in rp and g not in sb: bad += 1; print("NOT IN WITNESS", r["decision_id"], f, g)
                t = re.match(r'[”"]? \((rp|sbl):Mark\.(\d+\.\d+)\)', s[m.end():])
                if t:
                    tagged += 1
                    if g not in T["R" if t.group(1) == "rp" else "S", t.group(2)]: bad += 1; print("NOT IN ITS VERSE", r["decision_id"], f, g, t.group(0))
                else: print("untagged", r["decision_id"], f, g)
print("greek runs in changed fields", n, "tagged", tagged, "bad", bad)
sp = json.load(open("spliced.json", encoding="utf-8")); print("spliced", len(sp), "bad", sum(1 for w, v, g in sp if g.encode() not in (rp if w == "R" else sb).encode()))
# 2. word lists: each added number stands in the row's verses or in a neighbour verse the text names
D = json.load(open("idx.json", encoding="utf-8")); W = {}
for w, c, v, i, tok, lem, nums, con, summ in D:
    for g in nums: W.setdefault(g, set()).add((c, v))
order = [tuple(map(int, l.split("\t")[0][5:].split("."))) for l in rp.split("\n") if "\t" in l]
for r in a:
    o = B.get(r["decision_id"], {}); add = [g for g in r["strong_or_hebrew_tags_used"] if g not in o.get("strong_or_hebrew_tags_used", [])] if r["decision_id"] != "W9-014" else r["strong_or_hebrew_tags_used"]
    if not add: continue
    s, e = [tuple(map(int, x[5:].split("."))) for x in r["span"].split("-")]; i, j = order.index(s), order.index(e); own = set(order[i:j + 1])
    txt = " ".join([r["boundary_rationale"], r["strongest_rejected_alternative"], r["device_notes"]] + r["boundary_evidence_refs"]); named = set(tuple(map(int, x)) for x in re.findall(r"(\d+)[:.](\d+)", txt)) & set(order)
    for g in add:
        if not (W.get(g, set()) & own):
            k = sorted(W.get(g, set()) & named); print(r["decision_id"], g, "not in own verses; in named", ["%d:%d" % x for x in k][:4] or "NONE")
# 3. old seams named in rows
ids = [r["decision_id"] for r in a]
pat = re.compile(r"11:1-7|11:8-11\b|11:7/11:8|11:1-11:7|11:8-11:11|Mark\.11\.8-|11:7 and 11:8|13:1-4|13:2/13:3|13:1-13:4|13:1-2\b|13:3-4\b|W8-002")
for r in a:
    for f, v in r.items():
        for s in (v if isinstance(v, list) else [v]):
            if isinstance(s, str) and pat.search(s) and r["decision_id"] not in ("W8-001", "W9-007", "W9-014"):
                for m in pat.finditer(s): print("SEAM", r["decision_id"], f, "...", s[max(0, m.start() - 90):m.end() + 90])
print([r["span"] for r in a if re.search(r"Mark\.(7\.(16|17)|9\.(27|28)|10\.(9|10))\b", r["span"])])
