# Hash every pinned input named in BRIEF_WBN8.md (exact paths, no listing) and compare.
import hashlib, json, re, io
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
BRIEF = SP + r"\Rev\phase0_lanes\BRIEF_WBN8.md"
OUT = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_p0\lane_WBN8\work\pins.json"
text = io.open(BRIEF, encoding="utf-8").read()
rows = re.findall(r"^\| `(SP\\[^`]+)` \| `([0-9a-f]{64})` \|$", text, flags=re.M)
res = []; bad = []
for rel, want in rows:
    p = SP + rel[2:]
    try:
        got = hashlib.sha256(open(p, "rb").read()).hexdigest()
    except Exception as e:
        got = "ERROR:" + type(e).__name__
    res.append({"input": rel, "path": p, "want": want, "got": got, "match": got == want})
    if got != want:
        bad.append(rel)
with open(OUT, "w", encoding="utf-8", newline="\n") as f:
    json.dump(res, f, indent=1)
print("pins", len(res), "matched", sum(r["match"] for r in res), "mismatch", bad)
