"""Q9: where the four stems stand in both witnesses (accent-stripped search), the reach under which each
row's list is true, and the clause of 20:8 against 16:14."""
import json, os, re, unicodedata
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
WORK = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_p0\lane_WBQ2\work"
def strip(s):
    return "".join(c for c in unicodedata.normalize("NFD", s) if not unicodedata.combining(c)).lower().replace("ς", "σ")
def wit(fn):
    d = {}
    with open(os.path.join(SP, "Rev", fn), "r", encoding="utf-8") as f:
        for line in f:
            m = re.match(r"^Rev\.(\d+)\.(\d+)\t(.*)$", line.rstrip("\n"))
            if m:
                d[(int(m.group(1)), int(m.group(2)))] = m.group(3)
    return d
rp, sbl = wit("Rev_rp.txt"), wit("Rev_sbl.txt")
def toks(s):
    return [strip(t).strip(",.·;:⸀⸁⸂⸃()[]’ʼ'") for t in s.split()]
STEMS = {
 "gather (συναγ- / συνηγ- / συναχθ- / συναξ-)": lambda t: t.startswith(("συναγ", "συνηγ", "συναχθ", "συναξ")),
 "abyss (αβυσσ-)": lambda t: t.startswith("αβυσσ"),
 "seated (καθημ- / καθητ- / καθησ- / εκαθητ-)": lambda t: t.startswith(("καθημ", "καθητ", "καθησ", "εκαθητ")),
 "harlot family (πορν- / επορν- / εκπορν-)": lambda t: t.startswith(("πορν", "επορν", "εκπορν")),
}
def fmt(vs):
    return " ".join("%d:%d" % v for v in vs)
res = {}
for name, pred in STEMS.items():
    for wn, w in (("RP", rp), ("SBL", sbl)):
        vs = [v for v in sorted(w) if any(pred(t) for t in toks(w[v]))]
        res[(name, wn)] = vs
        print(name, wn, len(vs), "verses:", fmt(vs))
def inr(vs, a, b):
    return [v for v in vs if a <= v <= b]
print("-- reach tests (RP then SBL)")
G = "gather (συναγ- / συνηγ- / συναχθ- / συναξ-)"; A = "abyss (αβυσσ-)"; S = "seated (καθημ- / καθητ- / καθησ- / εκαθητ-)"; H = "harlot family (πορν- / επορν- / εκπορν-)"
for label, name, a, b in [("gather in part W9 19:11-21:8", G, (19, 11), (21, 8)), ("gather in 19:11-20:10", G, (19, 11), (20, 10)),
                          ("abyss in part W9 19:11-21:8", A, (19, 11), (21, 8)), ("abyss in 19:11-19:21", A, (19, 11), (19, 21)),
                          ("seated in parent 19:11-19:21", S, (19, 11), (19, 21)), ("seated in part W9 19:11-21:8", S, (19, 11), (21, 8)),
                          ("harlot in row 17:1-17:6", H, (17, 1), (17, 6)), ("harlot in part W8 17:1-19:10", H, (17, 1), (19, 10))]:
    print("  ", label, "| RP:", fmt(inr(res[(name, "RP")], a, b)), "| SBL:", fmt(inr(res[(name, "SBL")], a, b)))
print("-- the clause of 20:8 against 16:14")
for wn, w in (("RP", rp), ("SBL", sbl)):
    raw = w[(20, 8)].split()
    st = toks(w[(20, 8)])
    i = [k for k, t in enumerate(st) if t.startswith("συναγαγ")][0]
    clause = " ".join(raw[i:i + 5]).rstrip(",.·;")
    print("  ", wn, "20:8 five words from the gather verb:", clause, "| exact substring of 16:14:", clause in w[(16, 14)], "| of 19:19:", clause in w[(19, 19)])
    r16 = w[(16, 14)].split(); s16 = toks(w[(16, 14)])
    j = [k for k, t in enumerate(s16) if t.startswith("συναγαγ")]
    print("  ", wn, "16:14 window:", " ".join(r16[j[0]:j[0] + 9]) if j else "no gather verb")
    for v in ((16, 16), (19, 17), (19, 19)):
        sv = toks(w[v]); rv = w[v].split()
        print("  ", wn, "%d:%d gather tokens:" % v, [rv[k] for k, t in enumerate(sv) if STEMS[G](t)])
print("-- the phrases to be replaced, counts in their fields")
CHK = [("W9_rows.jsonl", "W9-002", "boundary_rationale", "the gather stems stand in 19:17, 19:19 and 20:8, measured by measure_w9.py (MEASURED)."),
       ("W9_rows.jsonl", "W9-005", "strongest_rejected_alternative", "and the gather stems in 19:17, 19:19 and 20:8, measured by measure_w9.py (MEASURED)."),
       ("W9_rows.jsonl", "W9-003", "boundary_rationale", "The abyss stem stands in 20:1 and 20:3, measured"),
       ("W9_rows.jsonl", "W9-001", "boundary_rationale", "because the seated stem stands in 19:11, 19:18, 19:19 and 19:21,"),
       ("W8_rows.jsonl", "W8-001", "strongest_rejected_alternative", "m_w8.py finds the stem of the harlot word at 17:1, 17:2, 17:4 and 17:5 (MEASURED).")]
for fn, rid, field, needle in CHK:
    with open(os.path.join(WORK, fn), "r", encoding="utf-8") as f:
        for line in f:
            r = json.loads(line)
            if r["decision_id"] == rid:
                print("  ", rid, field, "count", r[field].count(needle), "| 'gather' mentions in row:", json.dumps(r, ensure_ascii=False).count("gather"))
for fn in ("W8_rows.jsonl", "W9_rows.jsonl"):
    with open(os.path.join(WORK, fn), "r", encoding="utf-8") as f:
        sp = [json.loads(l)["span"] for l in f if l.strip()]
    print("  ", fn, "first", sp[0], "last", sp[-1])
