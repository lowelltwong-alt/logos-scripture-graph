"""The one fix after the last round (OW-40, a factual error found late): one sentence of M8-Luke-018, device_notes. usage, from SP: fix_addendum4.py OUT_DIR"""
import hashlib, json, sys
from pathlib import Path
O = Path(sys.argv[1]); src = Path("Luke/close/rows_final.v4.jsonl"); D = "M8-Luke-018"
A = "Among the names SBLGNT has signs in the words about the age and parentage in 3:23, at the Joseph of 3:26, at Jose in 3:29, at Salmon in 3:32 and at Aram in 3:33 (EXTRACTED)."
B = "Among the names SBLGNT has signs in the verse about the age and parentage of Jesus, 3:23; on Josech in 3:26, where RP has Joseph; on the name Jesus in 3:29, where RP has Jose; on Sala in 3:32, where RP has Salmon; and over three names in 3:33, Aminadab, Admin and Arni, where RP has Aminadab and Aram (EXTRACTED)."
old = [x for x in src.read_text(encoding="utf-8").split("\n") if x]; rows = [json.loads(x) for x in old]; assert [json.dumps(r, ensure_ascii=False) for r in rows] == old
r = next(x for x in rows if x["decision_id"] == D); assert r["device_notes"].count(A) == 1; r["device_notes"] = r["device_notes"].replace(A, B); new = [json.dumps(x, ensure_ascii=False) for x in rows]
# only this row, only this field, only this sentence
diff = [i for i, (x, y) in enumerate(zip(old, new)) if x != y]; assert len(old) == len(new) == 149 and len(diff) == 1 and new[diff[0]].replace(B, A) == old[diff[0]]
L = json.loads(Path("Luke/review/r1/FIX_LIST.v4.json").read_text(encoding="utf-8")); G = json.loads(Path("Luke/review/r1/fix/FIX_LOG.v4.json").read_text(encoding="utf-8")); n = len(L["items"]) + 1; assert n == 157
L["items"].append({"n": n, "rows": [D], "kind": "fact", "finding": "a false statement found after the last round", "fields": ["device_notes"], "wrong": 'device_notes: "%s"' % A,
    "evidence": "SBLGNT prints none of these four names at its signs in 3:26, 3:29, 3:32 and 3:33 (Luke_sbl.txt); they are RP's names for the same places (Luke_rp.txt).", "should_stand": "Name the words SBLGNT prints under its signs, and RP's name beside each.",
    "source": "the last confirm reader", "after_the_last_round": True, "stands_now": 'device_notes: "%s"' % B,
    "note": "The false sentence was there from the start. Confirm sitting 1 passed the row with it. The orchestrator's own script hid it in round 2, because the orchestrator's hand-made table tied RP's names to SBLGNT's signed words. The reader of round 2 found it. The coordinating session allowed this one fix, with one fresh reader after it."})
G["items"].append({"n": n, "status": "done", "rows": {D: ["device_notes"]}, "note": "edited by the orchestrator, by script; the other 148 rows and the rest of this row are byte for byte the same"})
L["extends"] = {"file": "FIX_LIST.v4.json", "sha256": hashlib.sha256(Path("Luke/review/r1/FIX_LIST.v4.json").read_bytes()).hexdigest()}
for f, t in (("rows_fixed.v5.jsonl", "\n".join(new) + "\n"), ("FIX_LIST.v5.json", json.dumps(L, ensure_ascii=False, indent=1) + "\n"), ("FIX_LOG.v5.json", json.dumps(G, ensure_ascii=False, indent=1) + "\n")):
    with open(O / f, "xb") as h: h.write(t.encode("utf-8"))
print("rows", len(new), "changed", len(diff), "items", n, "rows sha256", hashlib.sha256((O / "rows_fixed.v5.jsonl").read_bytes()).hexdigest()[:12])
