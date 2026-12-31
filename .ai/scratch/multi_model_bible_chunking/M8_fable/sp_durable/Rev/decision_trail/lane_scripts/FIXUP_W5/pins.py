import hashlib, json, re
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
W = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_FIXUP_W5\work"
brief = open(SP + r"\Rev\review\BRIEF_FIXUP_W5.md", encoding="utf-8").read()
pins = re.findall(r"^\| `(SP\\[^`]+)` \| `([0-9a-f]{64})` \|$", brief, re.M)
ok, bad, rec = 0, [], {}
for p, d in pins:
    full = SP + p[2:]
    b = open(full, "rb").read()
    h = hashlib.sha256(b).hexdigest()
    rec[p] = {"pinned": d, "read": h, "bytes": len(b)}
    if h == d:
        ok += 1
    else:
        bad.append(p)
open(W + r"\pins_checked.json", "w", encoding="utf-8", newline="\n").write(json.dumps(rec, indent=1))
b = open(SP + r"\Rev\writer_landed\W5\W5_rows.jsonl", "rb").read()
open(W + r"\landed_W5_rows.jsonl", "wb").write(b)
print("pins", len(pins), "ok", ok, "bad", bad)
for k in (r"SP\Rev\writer_lanes\BRIEF_W5.md", r"SP\Rev\review\landed\ruling_PB_W5.json", r"SP\Rev\tools\TOOLKIT.md", r"SP\Rev\tools\rev_lib.py", r"SP\Rev\writer_lanes\_validate_writer_part_rev.py", r"SP\Rev\book_strategy_Rev.md"):
    print(k, rec[k]["bytes"])
