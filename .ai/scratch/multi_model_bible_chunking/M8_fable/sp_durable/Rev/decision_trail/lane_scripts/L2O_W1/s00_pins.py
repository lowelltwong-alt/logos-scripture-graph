import hashlib, json, re, sys
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
OUT = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_L2O_W1"
BRIEF = SP + r"\Rev\review\BRIEF_L2O_W1.md"
txt = open(BRIEF, encoding="utf-8").read()
pins = re.findall(r"^\| `(SP\\[^`]+)` \| `([0-9a-f]{64})` \|$", txt, re.M)
res = []
for p, d in pins:
    path = p.replace("SP\\..\\", SP.rsplit("\\", 1)[0] + "\\") if p.startswith("SP\\..\\") else SP + p[2:]
    b = open(path, "rb").read()
    h = hashlib.sha256(b).hexdigest()
    res.append({"input": p, "sha256": h, "match": h == d, "bytes": len(b)})
    if p.endswith("W1_rows.jsonl"):
        open(OUT + r"\work\W1_rows_copy.jsonl", "wb").write(b)
open(OUT + r"\work\pins.json", "w", encoding="utf-8", newline="\n").write(json.dumps(res, indent=1))
print(len(pins), "pins;", sum(r["match"] for r in res), "match")
for r in res:
    if not r["match"]:
        print("MISMATCH", r)
rows = [json.loads(l) for l in open(OUT + r"\work\W1_rows_copy.jsonl", encoding="utf-8")]
print(len(rows), "rows;", "fields", len(rows[0]), list(rows[0]))
for r in rows:
    print(r.get("decision_id"), r.get("span"), {k: len(json.dumps(v, ensure_ascii=False)) for k, v in r.items()})
