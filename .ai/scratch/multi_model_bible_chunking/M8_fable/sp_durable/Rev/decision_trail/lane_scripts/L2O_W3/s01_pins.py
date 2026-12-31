import hashlib, json, shutil, re, sys
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
W = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_L2O_W3\work"
brief = open(SP + r"\Rev\review\BRIEF_L2O_W3.md", encoding="utf-8").read()
pins = re.findall(r"^\| `(SP\\[^`]+)` \| `([0-9a-f]{64})` \|$", brief, re.M)
bad = 0
out = {}
for p, d in pins:
    rp = p.replace("SP\\..\\", SP.rsplit("\\", 1)[0] + "\\", 1) if p.startswith("SP\\..\\") else SP + p[2:]
    h = hashlib.sha256(open(rp, "rb").read()).hexdigest()
    out[p] = {"path": rp, "pinned": d, "read": h, "match": h == d}
    if h != d:
        bad += 1
        print("MISMATCH", p, h)
print("pins", len(pins), "matched", len(pins) - bad, "bad", bad)
open(W + r"\pins.json", "w", encoding="utf-8", newline="\n").write(json.dumps(out, indent=1))
b = open(SP + r"\Rev\writer_landed\W3\W3_rows.jsonl", "rb").read()
open(W + r"\W3_rows.jsonl", "wb").write(b)
rows = [json.loads(l) for l in b.decode("utf-8").splitlines() if l.strip()]
for r in rows:
    print(r.get("decision_id"), r.get("span"), r.get("unit_type"), len(json.dumps(r, ensure_ascii=False)))
print(list(rows[0].keys()))
for k in rows[0]:
    print(k, [len(json.dumps(r[k], ensure_ascii=False)) for r in rows])
