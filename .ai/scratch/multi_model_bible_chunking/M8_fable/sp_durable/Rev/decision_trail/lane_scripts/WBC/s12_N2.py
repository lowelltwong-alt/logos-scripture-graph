import json, os, re, sys
WORK = os.path.dirname(os.path.abspath(__file__))
ci = json.load(open(os.path.join(WORK, "class_ids.v1.json"), encoding="utf-8"))
listed = {(c["row_id"], c["sentence"]) for i, c in ci.items() if i[0] == "N"}
n = 0
for l in open(os.path.join(WORK, "draft_book.jsonl"), encoding="utf-8").read().splitlines():
    if not l.strip(): continue
    r = json.loads(l); d = r["decision_id"]
    for f in ("boundary_rationale", "strongest_rejected_alternative", "device_notes"):
        for s in re.split(r"(?<=[.)])\s+(?=[A-Z0-9\u201c])|\n", r[f]):
            s = s.strip()
            if (d, s) in listed or not re.search(r"(near|far) (side|face)|(near|far)-side", s): continue
            if re.match(r"Close,? (near|far) side", s) and d.split("-")[0] not in ("W4", "W8"): continue
            if d.split("-")[0] in ("W4", "W8") or not re.match(r"Close", s):
                n += 1
                m = re.search(r"(near|far)[ -](side|face)", s)
                t = re.sub(r"[\u0370-\u03ff\u1f00-\u1fff\u0300-\u036f\u2019]+", "~", s)
                print(d, r["span"].replace("Rev.", ""), f[:2], "|", t[max(0, m.start() - 45):m.start() + 75])
print("shown", n)
