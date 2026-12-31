import hashlib, json, os, re, sys
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
BRIEF = SP + r"\Rev\phase0_lanes\BRIEF_WBN10.md"
OUT = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_p0\lane_WBN10\work"
txt = open(BRIEF, encoding="utf-8").read()
sec = txt.split("## PINNED INPUTS")[1].split("How you may use each input")[0]
pins = re.findall(r"\| `(SP\\[^`]+)` \| `([0-9a-f]{64})` \|", sec)
res = {}
bad = []
for p, d in pins:
    full = os.path.normpath(SP + p[2:])
    h = hashlib.sha256(open(full, "rb").read()).hexdigest()
    res[p] = {"expected": d, "got": h, "match": h == d}
    if h != d:
        bad.append(p)
with open(OUT + r"\pin_hashes.json", "w", encoding="utf-8", newline="\n") as f:
    json.dump(res, f, indent=1)
print("pins", len(pins), "matched", sum(1 for v in res.values() if v["match"]), "mismatch", bad)
