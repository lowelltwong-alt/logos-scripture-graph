import json, os, re, sys
WORK = os.path.dirname(os.path.abspath(__file__))
rows = {}
for l in open(os.path.join(WORK, "draft_book.jsonl"), encoding="utf-8").read().splitlines():
    if l.strip():
        r = json.loads(l); rows[r["decision_id"]] = r
ci = json.load(open(os.path.join(WORK, "class_ids.v1.json"), encoding="utf-8"))
GR = re.compile(r"[\u0370-\u03ff\u1f00-\u1fff][\u0370-\u03ff\u1f00-\u1fff\u0300-\u036f ,\u2019]*")
ids = sys.argv[1].split(",")
for i in ids:
    c = ci[i]; val = rows[c["row_id"]][c["field"]]
    p = val.find(c["sentence"]); after = val[p + len(c["sentence"]):].strip()
    print(i, "|", GR.sub("<q>", after)[:int(sys.argv[2])].replace("\n", " // "))
