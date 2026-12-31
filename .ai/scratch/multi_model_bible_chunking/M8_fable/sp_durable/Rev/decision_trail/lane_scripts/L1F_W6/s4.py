import json, os, re, unicodedata, collections
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
R = os.path.join(SP, "Rev")
WORK = os.path.dirname(os.path.abspath(__file__))
def load(n):
    d = {}
    for l in open(os.path.join(R, n), encoding="utf-8").read().splitlines():
        if "\t" in l:
            k, t = l.split("\t", 1); d[k] = t
    return d
RP, SBL = load("Rev_rp.txt"), load("Rev_sbl.txt")
rows = [json.loads(l) for l in open(os.path.join(WORK, "W6_rows.jsonl"), encoding="utf-8").read().splitlines() if l.strip()]
rw = {r["decision_id"]: r for r in rows}
dp = json.load(open(os.path.join(R, "rev_web_departures.v1.json"), encoding="utf-8"))
def norm(s):
    s = unicodedata.normalize("NFD", s)
    s = "".join(c for c in s if not unicodedata.combining(c) and (c.isalpha() or c == " "))
    return " ".join(s.lower().replace("ς", "σ").split())
# 11:14 head/tail
m = re.search(r"The verse before it ends on the notice (\S.*?) \(rp:Rev\.11\.14\)", rw["W6-001"]["boundary_rationale"]); q = m.group(1)
v = RP["Rev.11.14"]
print("11:14 notice offset", v.find(q), "len(q)", len(q), "len(verse)", len(v), "chars after notice", len(v) - v.find(q) - len(q))
m2 = re.search(r"also announces (\S.*?) \(rp:Rev\.11\.14\)", rw["W6-001"]["device_notes"]); q2 = m2.group(1)
print("11:14 announcement offset", v.find(q2), "ends verse", re.sub(r"[\s.]+$", "", v).endswith(q2))
print("count 'The verse before it ends on the notice' in rationale", rw["W6-001"]["boundary_rationale"].count("The verse before it ends on the notice"))
# 13:15 head
m3 = re.search(r"(\S+ \S+ \S+) στόμα", RP["Rev.13.5"]); f = m3.group(1)
print("13:15 startswith the 13:5 three-word formula", RP["Rev.13.15"].startswith(f), "13:7 too", RP["Rev.13.7"].startswith(f), "13:14 contains", f.lower() in RP["Rev.13.14"].lower())
print("W6-007 mentions KAI_EDOTHE", "KAI_EDOTHE" in json.dumps(rw["W6-007"]), "mentions 13:15", "13:15" in rw["W6-007"]["device_notes"] + rw["W6-007"]["boundary_rationale"])
# departures
for d in dp["departure_list"]:
    if d["ref"] in ("Rev.12.8", "Rev.13.8"):
        print(d["ref"], "disclosure_line has WRA2", "WRA2" in d["disclosure_line"], "read_by", str(d.get("read_by"))[:60], "class", d["class"], d["subclass"])
# uniqueness of correction anchors
chk = [("W6-005", "boundary_rationale", "The onset rests on the vision formula and the new participant (INFERRED)."),
       ("W6-007", "device_notes", "rev_device_inventory.json lists VISION at 13:11 and, after the row, VISION and KAI_IDOU at 14:1 (EXTRACTED)."),
       ("W6-001", "boundary_rationale", "The verse before it ends on the notice")]
for rid, f, s in chk: print(rid, f, "count", rw[rid][f].count(s))
print("W6-005 mentions subject/dragon of 12:17:", [x for x in re.findall(r"[^.]*subject[^.]*\.", json.dumps(rw["W6-005"], ensure_ascii=False))][:3])
print("W6-006 mentions pilcrow at 13:5:", "13:5 (" in rw["W6-006"]["boundary_rationale"] and "pilcrow at 13:5" in json.dumps(rw["W6-006"]), "| W6-001 mentions pilcrow at 12:1:", "pilcrow at 12:1" in json.dumps(rw["W6-001"]))
# C6 approximation: rp-bound quotes not contiguous in SBL (accent/case/punct/sigla folded) and whether row discloses sbl at that verse
G = r"[\u0370-\u03ff\u1f00-\u1fff\u0300-\u036f\u2e00-\u2e05]"
RUN = G + r"(?:[\u0370-\u03ff\u1f00-\u1fff\u0300-\u036f\u2e00-\u2e05 ,;·.’ʼ'\u2019]*" + G + r")?"
BOUND = re.compile(r"(" + RUN + r")\s*\(rp:Rev\.(\d+)\.(\d+)\)")
tot = 0; nonc = []
for r in rows:
    blob = json.dumps(r, ensure_ascii=False)
    for f in ("boundary_rationale", "strongest_rejected_alternative", "device_notes"):
        for g in BOUND.finditer(r[f]):
            tot += 1; ref = "Rev.%s.%s" % (g.group(2), g.group(3))
            if norm(g.group(1)) not in norm(SBL.get(ref, "")):
                nonc.append((r["decision_id"], f[:9], ref, len(g.group(1).split()), ("sbl:" + ref) in blob))
print("rp-bound prose quotes", tot, "not contiguous in SBL after folding:", nonc)
