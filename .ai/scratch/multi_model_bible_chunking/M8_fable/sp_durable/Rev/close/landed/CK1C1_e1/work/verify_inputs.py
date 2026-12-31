import hashlib, json, re, sys, os
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
OUT = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_p0\lane_CK1C1"
brief = os.path.join(SP, "Rev", "phase0_lanes", "BRIEF_CK1C1.md")
txt = open(brief, encoding="utf-8").read()
rows = re.findall(r"^\| `SP\\([^`]+)` \| `([0-9a-f]{64})` \|$", txt, re.M)
res = []
bad = 0
for rel, sha in rows:
    p = os.path.normpath(os.path.join(SP, rel))
    try:
        b = open(p, "rb").read()
        got = hashlib.sha256(b).hexdigest()
        e = {"path": "SP\\" + rel, "abs": p, "sha256": got, "ok": got == sha, "bytes": len(b),
             "lines": b.count(b"\n"), "cr": b.count(b"\r")}
    except Exception as ex:
        e = {"path": "SP\\" + rel, "abs": p, "ok": False, "error": repr(ex)}
    if not e["ok"]:
        bad += 1
        e["expected"] = sha
    res.append(e)
json.dump({"n": len(res), "bad": bad, "inputs": res}, open(os.path.join(OUT, "work", "inputs_verified.json"), "w", encoding="utf-8"), indent=1)
print("n", len(res), "bad", bad)
for e in res:
    if not e["ok"]:
        print("BAD", e)
    else:
        print(e["lines"], e["bytes"], e["cr"], e["path"])
