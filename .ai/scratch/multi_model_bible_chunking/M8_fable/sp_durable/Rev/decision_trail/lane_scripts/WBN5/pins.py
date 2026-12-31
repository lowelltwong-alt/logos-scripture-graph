import hashlib, re, json, sys
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
OUT = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_p0\lane_WBN5"
brief = SP + r"\Rev\phase0_lanes\BRIEF_WBN5.md"
txt = open(brief, encoding="utf-8").read()
pins = re.findall(r"^\| `(SP\\[^`]+)` \| `([0-9a-f]{64})` \|$", txt, re.M)
ok = 0; bad = []; rec = {}
for p, d in pins:
    real = SP + p[2:]
    h = hashlib.sha256(open(real, "rb").read()).hexdigest()
    rec[p] = h
    if h == d: ok += 1
    else: bad.append((p, h))
print("pins", len(pins), "matched", ok, "mismatch", bad)
for part in ("W3", "W5"):
    b = open(SP + r"\Rev\review\accepted\%s_rows.jsonl" % part, "rb").read()
    open(OUT + r"\work\%s_rows.jsonl" % part, "wb").write(b)
    rows = [json.loads(l) for l in b.decode("utf-8").split("\n") if l.strip()]
    print(part, "rows", len(rows), "CR", b.count(b"\r"), [(r.get("row_id") or r.get("id"), r.get("span")) for r in rows])
    if part == "W3": print("fields", sorted(rows[0].keys()))
open(OUT + r"\work\pins_read.json", "w", encoding="utf-8", newline="\n").write(json.dumps(rec, indent=0))
