"""Two sentences that counted a phrase in one grammatical form only, found by review/count_claims.py after the fix pass and before the confirm reader (the M8 parent's order of 2026-12-21). Items 89 and 90 of the same fix pass.
Exact sentence swaps, each found once; list and log are extended, so the confirm reader sees them as items. Create-only. usage, from SP: fix_addendum2.py FIXDIR LIST_V2 OUT_DIR"""
import hashlib, json, sys
from pathlib import Path
D, lst, O = map(Path, sys.argv[1:4]); raw = (D / "rows_fixed.v2.jsonl").read_text(encoding="utf-8"); L = json.loads(lst.read_text(encoding="utf-8")); G = json.loads((D / "FIX_LOG.v2.json").read_text(encoding="utf-8")); rows = [json.loads(x) for x in raw.split("\n") if x]; R = {r["decision_id"][-3:]: r for r in rows}
E = [("040", "boundary_rationale", "A script count over both Greek texts finds those words in Luke at 7:12 and 7:15 and nowhere else (MEASURED).",
      "A search of both Greek texts finds them in this form, to his mother, only at 7:12 and 7:15; in other forms the words stand also at 1:15 (without the article), 1:60, 2:34, 2:48 and 2:51, and in RP at 2:33 and 2:43 (MEASURED).",
      "The count took one grammatical form. In every form, his mother (μήτηρ with αὐτοῦ) stands in both editions at 1:15 (without the article), 1:60, 2:34, 2:48 and 2:51 as well, and in RP at 2:33 and 2:43.", "Say that the count is of this form only, and name the other places.", "fact"),
     ("044", "strongest_rejected_alternative", "my script searched Luke in both Greek texts and found that phrase at 8:1 and 8:4 alone (MEASURED).",
      "a search of both Greek texts in every grammatical form finds it at 8:1 and 8:4 and, in the plural, at 13:22 (MEASURED).",
      "13:22 has κατὰ πόλεις καὶ κώμας, the same phrase in the plural, in RP and in SBLGNT.", "Name 13:22 too.", "fact")]
n = len(L["items"]); assert n == 88
for d, f, a, b, ev, sh, kind in E:
    r = R[d]; v = r[f]
    if not isinstance(v, str) or v.count(a) != 1: sys.exit("REFUSED: %s %s: %d" % (d, f, str(v).count(a)))
    r[f] = v.replace(a, b); n += 1
    L["items"].append({"n": n, "rows": [r["decision_id"]], "kind": kind, "finding": "phrase counts in every form", "fields": [f], "wrong": '%s: "%s"' % (f, a), "evidence": ev, "should_stand": sh, "source": "orchestrator"}); G["items"].append({"n": n, "status": "done", "rows": {r["decision_id"]: [f]}, "note": "edited by the orchestrator, by script"})
old = [x for x in raw.split("\n") if x]; new = [json.dumps(r, ensure_ascii=False) for r in rows]; same = sum(x == y for x, y in zip(old, new)); L["extends"] = {"file": lst.name, "sha256": hashlib.sha256(lst.read_bytes()).hexdigest()}
if same != len(old) - 2: sys.exit("REFUSED: %d lines unchanged of %d; 2 rows were to change" % (same, len(old)))
for p, b in ((O / "rows_fixed.v3.jsonl", "\n".join(new) + "\n"), (O / "FIX_LOG.v3.json", json.dumps(G, ensure_ascii=False, indent=1) + "\n"), (O / "FIX_LIST.v3.json", json.dumps(L, ensure_ascii=False, indent=1) + "\n")):
    with open(p, "xb") as fh: fh.write(b.encode("utf-8"))
    print(p.name, hashlib.sha256(p.read_bytes()).hexdigest())
