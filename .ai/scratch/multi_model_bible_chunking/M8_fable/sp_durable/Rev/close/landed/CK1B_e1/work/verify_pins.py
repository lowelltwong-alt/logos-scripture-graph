"""Verify every pin in BRIEF_CK1B.md by exact path. Read-only. Writes OUT/work/pins_verified.json."""
import hashlib, json, os, re, sys
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
OUT = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_p0\lane_CK1B"
brief = os.path.join(SP, "Rev", "phase0_lanes", "BRIEF_CK1B.md")
txt = open(brief, "rb").read().decode("utf-8")
rows = re.findall(r"^\| `SP\\([^`]+)` \| `([0-9a-f]{64})` \|\s*$", txt, flags=re.M)
res = []; bad = 0
for rel, want in rows:
    p = os.path.normpath(os.path.join(SP, rel))
    try:
        b = open(p, "rb").read()
        got = hashlib.sha256(b).hexdigest()
        cr = b.count(b"\r")
    except OSError as e:
        got = "ERR:" + type(e).__name__; cr = -1
    ok = got == want
    bad += (not ok)
    res.append({"path": "SP\\" + rel, "pinned": want, "measured": got, "match": ok, "bytes": len(b) if ok else None, "cr": cr})
    if not ok:
        print("MISMATCH", rel, got)
json.dump(res, open(os.path.join(OUT, "work", "pins_verified.json"), "w", encoding="utf-8", newline="\n"), indent=1)
print("pins", len(rows), "mismatch", bad, "with_cr", sum(1 for r in res if r["cr"] > 0))
for r in res:
    if r["match"] and ("CK1" in r["path"] or "Rev\\close" in r["path"]):
        print(r["bytes"], r["cr"], r["path"][-70:])
