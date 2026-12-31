import hashlib, re, json
OUT = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_FIXUP_W3"
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
brief = open(SP + r"\Rev\review\BRIEF_FIXUP_W3.md", encoding="utf-8").read()
res = []
for m in re.finditer(r"^\| `(SP\\[^`]+)` \| `([0-9a-f]{64})` \|$", brief, re.M):
    p = m.group(1).replace("SP\\..\\", SP.rsplit("\\", 1)[0] + "\\").replace("SP\\", SP + "\\", 1) if not m.group(1).startswith("SP\\..\\") else SP.rsplit("\\", 1)[0] + "\\" + m.group(1)[6:]
    h = hashlib.sha256(open(p, "rb").read()).hexdigest()
    res.append({"path": m.group(1), "pin": m.group(2), "got": h, "ok": h == m.group(2)})
print(len(res), "pins;", sum(r["ok"] for r in res), "match")
for r in res:
    if not r["ok"]:
        print("MISMATCH", r)
open(OUT + r"\work\pins.json", "wb").write(json.dumps(res, indent=1).encode())
b = open(SP + r"\Rev\writer_landed\W3\W3_rows.jsonl", "rb").read()
open(OUT + r"\work\landed_copy.jsonl", "wb").write(b)
print("rows", len(b), "CR", b.count(b"\r"), "ends LF", b.endswith(b"\n"))
