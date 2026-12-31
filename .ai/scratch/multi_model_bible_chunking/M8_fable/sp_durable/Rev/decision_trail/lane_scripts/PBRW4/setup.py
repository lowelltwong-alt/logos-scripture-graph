import hashlib, json, re, os, sys
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
OUT = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_p0\lane_PBRW4"
WORK = OUT + "\\work"
brief = open(SP + r"\Rev\phase0_lanes\BRIEF_PBRW4.md", "rb").read().decode("utf-8")
pins = re.findall(r"^\| `(SP\\[^`]+)` \| `([0-9a-f]{64})` \|", brief, re.M)
ok = 0
bad = []
res = {}
for p, d in pins:
    real = os.path.normpath(SP + p[2:])
    h = hashlib.sha256(open(real, "rb").read()).hexdigest()
    res[p] = h
    if h == d:
        ok += 1
    else:
        bad.append((p, d, h))
print("pins", len(pins), "matched", ok, "bad", bad)
with open(WORK + "\\pins.json", "w", encoding="utf-8", newline="\n") as f:
    json.dump(res, f, indent=1)
for part in ("W4", "W2"):
    src = SP + "\\Rev\\writer_landed\\%s\\%s_rows.jsonl" % (part, part)
    b = open(src, "rb").read()
    with open(WORK + "\\%s_rows.jsonl" % part, "wb") as f:
        f.write(b)
    for line in b.decode("utf-8").splitlines():
        r = json.loads(line)
        print(r["decision_id"], r["span"], r["confidence"], r["unit_type"], r["parent_collection"][:4],
              {k: len(v) for k, v in r.items() if isinstance(v, str) and len(v) > 200})
