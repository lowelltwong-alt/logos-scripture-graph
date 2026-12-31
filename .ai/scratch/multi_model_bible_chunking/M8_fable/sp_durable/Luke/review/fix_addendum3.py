"""Second and last fix round, device_notes only: the sentences that say where SBLGNT's signs stand. Exact swaps, each found once in device_notes; list and log extended. usage, from SP: mk_v4.py SWAPS.json OUT_DIR"""
import hashlib, json, re, sys
from pathlib import Path
W = json.load(open(sys.argv[1], encoding="utf-8")); O = Path(sys.argv[2]); O.mkdir(parents=True, exist_ok=True); src = Path("Luke/close/rows_final.v3.jsonl"); raw = src.read_text(encoding="utf-8"); L = json.loads(Path("Luke/review/r1/FIX_LIST.v3.json").read_text(encoding="utf-8")); G = json.loads(Path("Luke/review/r1/fix/FIX_LOG.v3.json").read_text(encoding="utf-8"))
old = [x for x in raw.split("\n") if x]; rows = [json.loads(x) for x in old]; R = {r["decision_id"][-3:]: r for r in rows}; n = len(L["items"]); assert n == 90; assert [json.dumps(r, ensure_ascii=False) for r in rows] == old
by = {}
for d, a, b in W: by.setdefault(d, []).append((a, b))
for r in rows:
    d = r["decision_id"][-3:]
    if d not in by: continue
    for a, b in by[d]:
        if r["device_notes"].count(a) != 1 or a == b or sorted(re.findall(r"\d+:\d+", a)) != sorted(re.findall(r"\d+:\d+", b)): sys.exit("REFUSED %s: %s" % (d, a[:60]))
        r["device_notes"] = r["device_notes"].replace(a, b)
    if d == "149":  # this row was made by boundary item 76, and the check takes a claim on it only there
        i76, g76 = next(i for i in L["items"] if i["n"] == 76), next(i for i in G["items"] if i["n"] == 76); assert any(x["decision_id"] == "M8-Luke-149" for x in i76["new_rows"])
        i76["round_2"] = {"rows": ["M8-Luke-149"], "fields": ["device_notes"], "wrong": " / ".join('device_notes: "%s"' % a for a, _ in by[d]), "stands_now": " / ".join('device_notes: "%s"' % b for _, b in by[d])}; g76["round_2"] = "The sentence on SBLGNT's signs in M8-Luke-149 was edited by the orchestrator, by script."; continue
    n += 1; L["items"].append({"n": n, "rows": [r["decision_id"]], "kind": "fact", "finding": "where SBLGNT's signs stand", "fields": ["device_notes"], "wrong": " / ".join('device_notes: "%s"' % a for a, _ in by[d]), "evidence": "The words named do not all stand inside a sign in Luke_sbl.txt, or not every sign of the verse is named, or the sentence can be read that way.", "should_stand": "Name the signed word, or say in the verses about ...; name every sign of the verse or none.", "source": "orchestrator", "round": 2, "stands_now": " / ".join('device_notes: "%s"' % b for _, b in by[d])} | ({"note": "Confirm sitting 2 passed this row with a remark that the sign in 16:23 stands on the verb for seeing and not on Hades; the orchestrator held the old sentence to be false."} if d == "096" else {}))
    G["items"].append({"n": n, "status": "done", "rows": {r["decision_id"]: ["device_notes"]}, "note": "edited by the orchestrator, by script"})
new = [json.dumps(r, ensure_ascii=False) for r in rows]; ch = sum(x != y for x, y in zip(old, new)); assert ch == len(by), (ch, len(by)); L["extends"] = {"file": "FIX_LIST.v3.json", "sha256": hashlib.sha256(Path("Luke/review/r1/FIX_LIST.v3.json").read_bytes()).hexdigest()}
for f, t in (("rows_fixed.v4.jsonl", "\n".join(new) + "\n"), ("FIX_LIST.v4.json", json.dumps(L, ensure_ascii=False, indent=1) + "\n"), ("FIX_LOG.v4.json", json.dumps(G, ensure_ascii=False, indent=1) + "\n")): (O / f).write_bytes(t.encode("utf-8"))
print(len(W), "swaps in", ch, "rows; items now", n)
