import json, os, re, sys
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
WORK = os.path.dirname(os.path.abspath(__file__))
R = os.path.join(SP, "Rev")
rows = [json.loads(l) for l in open(os.path.join(WORK, "draft_book.jsonl"), encoding="utf-8").read().splitlines() if l.strip()]
pm = json.load(open(os.path.join(R, "pmarks_Rev.json"), encoding="utf-8"))
vi = json.load(open(os.path.join(R, "verse_inventory.json"), encoding="utf-8"))
starts = set(pm["rp_paragraph_starts"]); mids = pm["rp_paragraph_midverse_offsets"]
order = [l.split("\t", 1)[0] for l in open(os.path.join(R, "Rev_rp.txt"), encoding="utf-8").read().splitlines() if "\t" in l]
idx = {v: i for i, v in enumerate(order)}
def cv(v): return v.split(".", 1)[1].replace(".", ":")
CONC = re.compile(r"inform|decid|agree|conclud|support|divide|sets? off|against|texture|list item|read it|settl|beside|rest", re.I)
MARK = re.compile(r"pilcrow|\bmarks?\b", re.I)
def sents(t): return [s.strip() for s in re.split(r"(?<=[.)])\s+(?=[A-Z0-9\u201c])|\n", t) if s.strip()]
lack = []; tot = 0
for r in rows:
    a, b = r["span"].split("-")
    ia, ib = idx[a], idx[b]
    need = []
    for i in range(ia, ib + 1):
        v = order[i]
        if v in starts: need.append((v, "first" if i == ia else "interior", "start"))
        if v in mids: need.append((v, "first" if i == ia else "interior", "mid"))
    if ib + 1 < len(order):
        v = order[ib + 1]
        if v in starts: need.append((v, "after", "start"))
        if v in mids and v not in starts: need.append((v, "after", "mid"))
    text = " ".join([r["boundary_rationale"], r["strongest_rejected_alternative"], r["device_notes"]])
    ss = sents(text)
    generic = [s for s in ss if MARK.search(s) and CONC.search(s) and not re.search(r"\bNo RP pilcrow|no RP pilcrow", s) and not re.search(r"\d+:\d+", s)]
    for v, role, kind in need:
        tot += 1
        key = cv(v)
        spec = [s for s in ss if re.search(r"(?<![\d:])" + re.escape(key) + r"(?!\d)", s) and MARK.search(s) and CONC.search(s)]
        if not spec and not generic:
            lack.append((r["decision_id"], r["span"], key, role, kind))
print("marks that rule 9 asks a conclusion for:", tot, "| with no concluding sentence found:", len(lack))
byrow = {}
for d, sp, key, role, kind in lack: byrow.setdefault((d, sp), []).append("%s %s%s" % (key, role, "" if kind == "start" else "/mid"))
for (d, sp), v in byrow.items(): print(" ", d, sp, "|", "; ".join(v))
ci = json.load(open(os.path.join(WORK, "class_ids.v1.json"), encoding="utf-8"))
# chapter-first absences where something is concluded
tk = open(os.path.join(R, "tools", "TOOLKIT.md"), encoding="utf-8").read().splitlines()
print("TOOLKIT L229:", tk[228][:2600])
print("TOOLKIT L57 ctx:", " ".join(tk[54:59])[:900])
