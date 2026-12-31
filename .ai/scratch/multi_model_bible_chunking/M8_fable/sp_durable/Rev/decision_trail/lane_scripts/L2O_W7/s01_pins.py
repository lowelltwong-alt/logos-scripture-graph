import re, hashlib, json, os
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
OUT = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_L2O_W7"
brief = open(SP + r"\Rev\review\BRIEF_L2O_W7.md", encoding="utf-8").read()
tab = brief.split("## PINNED INPUTS")[1].split("How you may use each input")[0]
res = []
for m in re.finditer(r"^\| `(SP[^`]+)` \| `([0-9a-f]{64})` \|$", tab, re.M):
    p, d = m.groups()
    real = os.path.normpath(SP + p[2:])
    b = open(real, "rb").read()
    h = hashlib.sha256(b).hexdigest()
    res.append({"path": p, "expected": d, "got": h, "match": h == d, "bytes": len(b), "cr": b.count(b"\r")})
for r in res:
    print("OK " if r["match"] else "BAD", r["bytes"], r["cr"], r["path"])
print("pins", len(res), "matched", sum(r["match"] for r in res))
open(OUT + r"\work\pins.json", "w", encoding="utf-8", newline="\n").write(json.dumps(res, indent=1))
src = SP + r"\Rev\writer_landed\W7\W7_rows.jsonl"
b = open(src, "rb").read()
open(OUT + r"\work\W7_rows.jsonl", "wb").write(b)
rows = [json.loads(l) for l in b.decode("utf-8").split("\n") if l.strip()]
print("rows", len(rows))
print("fields", list(rows[0].keys()))
for r in rows:
    print(r["decision_id"], r.get("span"), r.get("unit_type"), r.get("confidence"), {k: (len(v) if isinstance(v, (str, list, dict)) else v) for k, v in r.items()})
