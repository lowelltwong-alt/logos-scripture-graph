import json, os, re, sys
WORK = os.path.dirname(os.path.abspath(__file__))
GR = re.compile(r"[\u0370-\u03ff\u1f00-\u1fff][\u0370-\u03ff\u1f00-\u1fff\u0300-\u036f ,\u2019]*")
def sents(t): return [s.strip() for s in re.split(r"(?<=[.)])\s+(?=[A-Z0-9\u201c])|\n", t) if s.strip()]
want = sys.argv[1].split(",")
n = 0
for l in open(os.path.join(WORK, "draft_book.jsonl"), encoding="utf-8").read().splitlines():
    if not l.strip(): continue
    r = json.loads(l); d = r["decision_id"]
    if d.split("-")[0] not in want and d not in want: continue
    for f in ("boundary_rationale", "strongest_rejected_alternative", "device_notes"):
        for s in sents(r[f]):
            if re.search(r"paragraph|layout|\binform|\bagree|decid|\bmarks?\b|That gap|break", s) and not re.search(r"WEB paragraph|agree on the skeleton", s):
                n += 1
                print(d, f[:2], "|", GR.sub("<q>", s)[:int(sys.argv[2])])
print("sentences", n)
