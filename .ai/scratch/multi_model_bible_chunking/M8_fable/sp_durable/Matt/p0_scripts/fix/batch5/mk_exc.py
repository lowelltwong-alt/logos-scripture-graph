"""The two records of Lowell's yes for the row checks: ruled_closures.v2.json (19:1-2 as a fourth closure) and owner_exception_13_53.v1.json.
usage: mk_exc.py ANSWERS.md RULING.json RULED_V1.json OUTDIR   (create-only; every word of the owner and the judge is copied from the files)"""
import hashlib, json, re, sys
from pathlib import Path
ans, rul, v1, o = map(Path, sys.argv[1:5]); A = ans.read_text(encoding="utf-8"); sha = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()  # noqa: E731
q = re.search(r'"(Matthew \(item 5\): .*?as unsure\.)"="([^"]+)"', A); desc = re.search(r"\*\*CHOSEN\*\* (Yes, both \(Recommended\)): (Follows [^\n]+)", A); at = re.search(r"2026-12-21T19:48:50\.024Z", A)
q = q or re.search(r'"(Matthew \(item 5\): .*?as unsure\.)"="(Yes[^"]*)"', A); assert q and desc and at and q[2] == desc[1]
own = {"question": q[1], "words": "%s: %s" % (desc[1], desc[2]), "at": at[0], "source": "the coordinating session's record of the question tool's result, %s, sha256 %s" % (ans.name, sha(ans))}
fx = json.loads(rul.read_text(encoding="utf-8"))["formula_exceptions"]; w = re.search(r"13:53 is the one place where the rule joins the formula to the scene after it, and .*?no subject of its own\.", fx)[0]
def put(n, d): (o / n).open("xb").write((json.dumps(d, ensure_ascii=False, indent=1) + "\n").encode("utf-8")); print(n, sha(o / n)[:12])
put("owner_exception_13_53.v1.json", {"schema": "m8_matt_owner_exception.v1", "row": {"decision_id": "M8-Matt-089", "writer_decision_id": "W05-17", "from": "13:53", "to": "13:58", "unit_type": "narrative_scene", "section": "P30"}, "rules_not_applied_to_this_row": ["C1 opening at 13:53", "C7 closure 13:53", "SEAMS before 13:54"], "owner": own, "judge": {"file": "Matt/decision_trail/judge/RULING.json", "sha256": sha(rul), "words": w}, "approved_design": "matt_exception_13_53.md, approved by the coordinating session on 2026-12-21, to be built only on Lowell's yes"})
d = json.loads(v1.read_text(encoding="utf-8")); d["closures_as_rows"].insert(2, {"from": "19:1", "to": "19:2"}); d["ordered_by"] += "; 19:1-19:2: Lowell, %s, \"%s\"" % (own["at"], own["words"]); d["owner_for_19_1"] = own; d["earlier"] = {"file": v1.name, "sha256": sha(v1)}; put("ruled_closures.v2.json", d)
