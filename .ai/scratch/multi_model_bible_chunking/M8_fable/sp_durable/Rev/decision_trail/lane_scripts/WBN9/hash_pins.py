import hashlib, json, re, sys
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
OUT = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_p0\lane_WBN9"
brief = SP + r"\Rev\phase0_lanes\BRIEF_WBN9.md"
txt = open(brief, encoding="utf-8").read()
pins = re.findall(r"^\| `(SP\\[^`]+)` \| `([0-9a-f]{64})` \|$", txt, flags=re.M)
res = {}
bad = []
for p, d in pins:
    real = SP + p[2:]
    real = real.replace(SP + r"\..", SP.rsplit("\\", 1)[0])
    h = hashlib.sha256(open(real, "rb").read()).hexdigest()
    res[p] = h
    if h != d:
        bad.append((p, d, h))
with open(OUT + r"\work\pin_digests.json", "w", encoding="utf-8", newline="\n") as f:
    json.dump(res, f, indent=1)
print("pins", len(pins), "matched", len(pins) - len(bad), "mismatch", bad)
if not bad:
    src = SP + r"\Rev\review\accepted\W9_rows.jsonl"
    b = open(src, "rb").read()
    open(OUT + r"\work\W9_rows.copy.jsonl", "wb").write(b)
    print("copied rows bytes", len(b), "CR", b.count(b"\r"), "lines", b.count(b"\n"))
