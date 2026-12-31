import json, os, re, sys
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
WORK = os.path.dirname(os.path.abspath(__file__))
R = os.path.join(SP, "Rev")
rows = {}
for l in open(os.path.join(WORK, "draft_book.jsonl"), encoding="utf-8").read().splitlines():
    if l.strip():
        r = json.loads(l); rows[r["decision_id"]] = r
GR = re.compile(r"[\u0370-\u03ff\u1f00-\u1fff][\u0370-\u03ff\u1f00-\u1fff\u0300-\u036f ,\u2019]*")
def sents(t): return [s.strip() for s in re.split(r"(?<=[.)])\s+(?=[A-Z0-9\u201c])|\n", t) if s.strip()]
for d in ("W2-002", "W2-001"):
    for f in ("boundary_rationale", "device_notes"):
        for s in sents(rows[d][f]):
            if re.search(r"pilcrow|\bmark", s): print(d, f[:2], "|", GR.sub("<q>", s)[:210])
pm = json.load(open(os.path.join(R, "pmarks_Rev.json"), encoding="utf-8"))
st = set(pm["rp_paragraph_starts"])
chk = ["Rev.16.13", "Rev.16.14", "Rev.16.15", "Rev.16.16", "Rev.16.5", "Rev.16.6", "Rev.16.7", "Rev.7.13", "Rev.8.3", "Rev.8.2", "Rev.22.11", "Rev.22.19"]
print("RP starts among", [c for c in chk if c in st])
print("mid-verse map:", pm["rp_paragraph_midverse_offsets"])
stg = open(os.path.join(R, "book_strategy_Rev.md"), encoding="utf-8").read().splitlines()
sec = ""
for n, l in enumerate(stg, 1):
    if l.startswith("## "): sec = l[:12]
    if re.search(r"chapter's (first|opening) verse", l): print("strategy L%d in %s: %s" % (n, sec, l[:260]))
