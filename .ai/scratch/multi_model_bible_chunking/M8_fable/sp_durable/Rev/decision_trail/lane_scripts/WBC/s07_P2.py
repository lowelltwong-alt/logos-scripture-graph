import json, os, re, sys
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
WORK = os.path.dirname(os.path.abspath(__file__))
R = os.path.join(SP, "Rev")
rows = [json.loads(l) for l in open(os.path.join(WORK, "draft_book.jsonl"), encoding="utf-8").read().splitlines() if l.strip()]
ci = json.load(open(os.path.join(WORK, "class_ids.v1.json"), encoding="utf-8"))
pm = json.load(open(os.path.join(R, "pmarks_Rev.json"), encoding="utf-8"))
starts = set(pm["rp_paragraph_starts"]); mids = pm["rp_paragraph_midverse_offsets"]
order = [l.split("\t", 1)[0] for l in open(os.path.join(R, "Rev_rp.txt"), encoding="utf-8").read().splitlines() if "\t" in l]
idx = {v: i for i, v in enumerate(order)}
def cv(v): return v.split(".", 1)[1].replace(".", ":")
CONC = re.compile(r"inform|decid|agree|conclud|support|divide|sets? off|against|texture|list item|read it|settl|beside|rest", re.I)
MARK = re.compile(r"pilcrow|\bmarks?\b", re.I)
GR = re.compile(r"[\u0370-\u03ff\u1f00-\u1fff][\u0370-\u03ff\u1f00-\u1fff\u0300-\u036f ,\u2019]*")
def sents(t): return [s.strip() for s in re.split(r"(?<=[.)])\s+(?=[A-Z0-9\u201c])|\n", t) if s.strip()]
pids = {}
for i, c in ci.items():
    if i[0] == "P": pids.setdefault(c["row_id"], []).append((i, c))
mode = sys.argv[1]
for r in rows:
    d = r["decision_id"]
    a, b = r["span"].split("-"); ia, ib = idx[a], idx[b]
    need = [(order[i], "first" if i == ia else "interior") for i in range(ia, ib + 1) if order[i] in starts or order[i] in mids]
    if ib + 1 < len(order) and (order[ib + 1] in starts or order[ib + 1] in mids): need.append((order[ib + 1], "after"))
    text = " ".join([r["boundary_rationale"], r["strongest_rejected_alternative"], r["device_notes"]])
    ss = sents(text)
    generic = [s for s in ss if MARK.search(s) and CONC.search(s) and not re.search(r"[Nn]o RP pilcrow", s) and not re.search(r"\d+:\d+", s)]
    for v, role in need:
        key = cv(v)
        pat = re.compile(r"(?<![\d:])" + re.escape(key) + r"(?!\d)")
        spec = [s for s in ss if pat.search(s) and MARK.search(s) and CONC.search(s)]
        if mode == "found" and (spec or generic) and d.split("-")[0] in ("W1", "W2", "W6", "W8", "W10"):
            s = (spec or generic)[0]
            m = CONC.search(s)
            print(d, key, role, "|", ("G:" if not spec else "") + GR.sub("<q>", s)[max(0, m.start() - 70):m.start() + 60])
        if mode == "lack" and not spec and not generic:
            cand = [(i, c["field"]) for i, c in pids.get(d, []) if pat.search(c["sentence"]) and "pilcrow" in c["sentence"] and not re.search(r"[Nn]o (RP |verse-start )?pilcrow at " + re.escape(key), c["sentence"])]
            print(d, cv(a) + "-" + cv(b), key, role, "| disclosed in", cand, "| unit_type", r["unit_type"], "| conf", r["confidence"])
