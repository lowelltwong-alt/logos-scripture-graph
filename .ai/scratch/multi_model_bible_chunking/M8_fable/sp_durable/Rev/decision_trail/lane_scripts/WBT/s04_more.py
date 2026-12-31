import json, re, unicodedata
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
OUT = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_p0\lane_WBT\work"
def J(name):
    with open(SP + "\\Rev\\" + name, "rb") as f:
        return json.loads(f.read().decode("utf-8"))
def norm(s):
    m = re.search(r"(\d+)[.:](\d+)", s)
    return m.group(1) + ":" + m.group(2)
def load(name):
    d = {}
    with open(SP + "\\Rev\\" + name, "rb") as f:
        for ln in f.read().decode("utf-8").split("\n"):
            if "\t" in ln:
                k, t = ln.split("\t", 1)
                d[norm(k)] = t
    return d
def skel(s):
    s = unicodedata.normalize("NFD", s)
    return "".join(c for c in s if unicodedata.category(c).startswith("L")).lower().replace("ς", "σ")
rp = load("Rev_rp.txt"); sbl = load("Rev_sbl.txt")
pm = J("pmarks_Rev.json"); plan = J("strategy_plan_Rev.json")
print("RP PILCROWS (%d):" % len(pm["rp_paragraph_starts"]), " ".join(norm(x) for x in pm["rp_paragraph_starts"]))
mv = pm["rp_paragraph_midverse"]
print("RP MIDVERSE:", " ".join(norm(x) for x in (mv.keys() if isinstance(mv, dict) else mv)))
print("CAL_NO_ONSET (%d):" % len(plan["cal_no_onset"]["verses_web"]), " ".join(norm(x) for x in plan["cal_no_onset"]["verses_web"]))
print("cal rule:", plan["cal_no_onset"]["rule"][:400].encode("ascii", "backslashreplace").decode())
t = skel(rp["22:1"].split()[1])
print("form of rp 22:1 word 1 by skeleton stands in:", " ".join(v for v, s in rp.items() if t in [skel(w) for w in s.split()]))
for v in ("11:12", "12:10", "14:2", "18:4", "21:3"):
    print("rp", v, " ".join(rp[v].split()[:6]), "|| sbl", " ".join(sbl[v].split()[:6]))
with open(OUT + "\\draft_book.copy.jsonl", "rb") as f:
    rows = {}
    for l in f.read().decode("utf-8").splitlines():
        if l.strip():
            r = json.loads(l); rows[r["decision_id"]] = r
def txt(r):
    return json.dumps(r, ensure_ascii=False)
def sents(rid, needle, n=3):
    out = []
    for k, v in rows[rid].items():
        s = json.dumps(v, ensure_ascii=False)
        for m in re.finditer(re.escape(needle), s):
            out.append("%s: ...%s..." % (k, s[max(0, m.start() - 110):m.end() + 110]))
    return out[:n]
for rid, needles in [("W5-001", ["pilcrow"]), ("W5-002", ["pilcrow"]), ("W5-003", ["pilcrow"]), ("W7-012", ["sbl:Rev.16.8", "τέταρτος"]), ("W10-008", ["erchou", "SEAL", "septet"]), ("W6-003", ["AUDITION", "12:10"]), ("W7-001", ["14:2"]), ("W5-006", ["one-verse", "candidates"]), ("W10-008", ["22:17"]), ("W9-008", ["pilcrow"]), ("W5-010", ["pilcrow"]), ("W5-012", ["pilcrow"]), ("W5-013", ["pilcrow"])]:
    for nd in needles:
        ss = sents(rid, nd, 2)
        print("ROW %s [%s] hits=%d" % (rid, nd, len(re.findall(re.escape(nd), txt(rows[rid])))))
        for s in ss:
            print("    ", s)
