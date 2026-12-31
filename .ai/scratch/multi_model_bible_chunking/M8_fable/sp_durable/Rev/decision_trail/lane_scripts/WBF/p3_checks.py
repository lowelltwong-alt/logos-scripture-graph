import sys, re, json, unicodedata
sys.path.insert(0, r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_p0\lane_WBF\work")
from wlib import *
def sk(s): return "".join(c for c in unicodedata.normalize("NFD", s) if not unicodedata.combining(c)).lower().replace("ς", "σ")
def where(stem, lo=None, hi=None, src=RP):
    out = []
    for v, t in src.items():
        c = int(v.split(":")[0])
        if (lo is None or c >= lo) and (hi is None or c <= hi) and re.search(stem, sk(t)): out.append(v)
    return out
def signs(v): return [c for c in SBL[v] if 0x2E00 <= ord(c) <= 0x2E2F]
info("17:1 17:3 17:18 18:1 18:4 18:9 18:11 18:21 19:1 19:5 19:9 19:11 19:17 19:19 20:1 20:4 20:7 20:11 22:1 22:6 22:8 22:9 22:10".split())
print("porn stem ch17:", where("πορν", 17, 17))
print("seated stem ch19:", where("καθημεν", 19, 19), "| whole-book count:", len(where("καθημεν")))
print("gather stems ch19-21:", where(r"συν(αγ|ηγ|αχ|ηχ)", 19, 21), "| whole book:", where(r"συν(αγ|ηγ|αχ|ηχ)"))
print("abyss ch19-21:", where("αβυσσ", 19, 21), "| whole:", where("αβυσσ"))
five = re.search(r"συναγαγεῖν αὐτοὺς εἰς τὸν πόλεμον", RP["20:8"]).group(0)
print("five words in rp:", [v for v, t in RP.items() if five in t], "| in sbl:", [v for v, t in SBL.items() if five in t], "| word count", len(five.split()))
print("showing verb:", where(r"εδειξεν"), "| exact form verses:", [v for v, t in RP.items() if re.search(r"ἔδειξ[έε]ν", t)], "| RP verses", len(RP))
print("22:1 starts:", RP["22:1"][:16])
print("18:22 'en soi eti':", len(re.findall("εν σοι ετι", sk(RP["18:22"]))), "18:23:", len(re.findall("εν σοι ετι", sk(RP["18:23"]))))
print("alleluia verses:", where("αλληλουια"), "| ainei:", where(r"\bαινειτε"))
print("SBL signs 18:9,18:10:", len(signs("18:9")), len(signs("18:10")), "| pmarks keys:", [k for k in PM if "sbl" in k.lower() or "sign" in k.lower()])
for k in PM:
    if "sign" in k.lower() and isinstance(PM[k], list): print(" ", k, len(PM[k]), [x for x in PM[k] if x in ("Rev.18.9", "Rev.18.10")])
par = [(p.get("id"), p.get("span") or p.get("range") or p.get("verses")) for p in PLAN["parents"]]
print("parents near 19-22:", [p for p in par if p[1] and re.match(r"(19|2[0-2])[:.]", str(p[1]))], "| sample keys", list(PLAN["parents"][0].keys()))
for rid in ("W8-010", "W8-011"):
    print(rid, "strong_or_hebrew_tags_used:", row(rid)["strong_or_hebrew_tags_used"], "| before:", row(rid, "before.jsonl")["strong_or_hebrew_tags_used"], "| TBESG mentions after/before:", sum(json.dumps(row(rid), ensure_ascii=False).count(w) for w in ("TBESG",)), json.dumps(row(rid, "before.jsonl"), ensure_ascii=False).count("TBESG"))
print("TBESG rows in AFTER:", [r["decision_id"] for r in rows("after.jsonl") if "TBESG" in json.dumps(r, ensure_ascii=False)], "in BEFORE:", [r["decision_id"] for r in rows("before.jsonl") if "TBESG" in json.dumps(r, ensure_ascii=False)])
ctx("W8-010", "strongest_rejected_alternative", r"one-row|one row|19:1-19:8", 160)
ctx("W7-001", "boundary_rationale", r"14:6 (opens|heads|begins)|formula", 140)
ctx("W10-005", "boundary_rationale", r"self-naming", 120)
strat(r"\| P3[0-9] \||\| P2[89] \|", 60)
strat(r"Abbott|TBESG|lexic|Hebrew", 260)
