import hashlib, json, shutil, re
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
OUT = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_L2O_W2"
brief = SP + r"\Rev\review\BRIEF_L2O_W2.md"
txt = open(brief, encoding="utf-8").read()
seg = txt.split("## PINNED INPUTS", 1)[1].split("How you may use each input", 1)[0]
pins = re.findall(r"\| `SP\\([^`]+)` \| `([0-9a-f]{64})` \|", seg)
ok = 0
for rel, d in pins:
    p = SP + "\\" + rel
    h = hashlib.sha256(open(p, "rb").read()).hexdigest()
    if h == d:
        ok += 1
    else:
        print("MISMATCH", rel, h, d)
print("pins", len(pins), "matched", ok)
src = SP + r"\Rev\writer_landed\W2\W2_rows.jsonl"
shutil.copyfile(src, OUT + r"\work\W2_rows.jsonl")
rows = [json.loads(l) for l in open(OUT + r"\work\W2_rows.jsonl", encoding="utf-8") if l.strip()]
print(len(rows))
for k in rows[0]:
    print(k, type(rows[0][k]).__name__, [len(json.dumps(r.get(k), ensure_ascii=False)) for r in rows])
for r in rows:
    print(r.get("decision_id"), r.get("span"), r.get("parent_id"), r.get("unit_type"), r.get("confidence"))
