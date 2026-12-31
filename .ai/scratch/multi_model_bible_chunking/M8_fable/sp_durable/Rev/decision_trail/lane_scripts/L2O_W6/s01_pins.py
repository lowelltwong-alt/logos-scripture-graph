import hashlib, re, shutil, json
M8 = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable"
SP = M8 + r"\sp_durable"
OUT = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_L2O_W6"
brief = open(SP + r"\Rev\review\BRIEF_L2O_W6.md", encoding="utf-8").read()
sec = brief.split("## PINNED INPUTS")[1].split("How you may use each input")[0]
n = bad = 0
res = {}
for p, d in re.findall(r"\| `([^`]+)` \| `([0-9a-f]{64})` \|", sec):
    full = p.replace("SP\\..\\", M8 + "\\").replace("SP\\", SP + "\\") if p.startswith("SP\\..") else p.replace("SP\\", SP + "\\", 1)
    h = hashlib.sha256(open(full, "rb").read()).hexdigest()
    n += 1
    res[p] = h
    if h != d:
        bad += 1
        print("MISMATCH", p, h)
print("pins", n, "mismatch", bad)
json.dump(res, open(OUT + r"\work\pins.json", "w", newline="\n"), indent=1)
b = open(SP + r"\Rev\writer_landed\W6\W6_rows.jsonl", "rb").read()
open(OUT + r"\work\W6_rows.copy.jsonl", "wb").write(b)
rows = [json.loads(x) for x in b.decode("utf-8").splitlines() if x.strip()]
print("rows", len(rows), "fields", len(rows[0]))
for r in rows:
    print(r["decision_id"], r.get("span"), r.get("unit_type"), r.get("confidence"), r.get("parent_id") or r.get("parent"), {k: len(json.dumps(v, ensure_ascii=False)) for k, v in r.items()})
