"""Compare a reader test, mark by mark, with the record reader's own saved report. Refuses if any mark in the test is better than the reader's own, or if a decision the reader marked is left out.
usage: grades_vs_report.py HEB_FOLDER OUT.json TEST.json THE_TESTS_READER=REPORT.json [EARLIER_READER=REPORT.json ...]     grades_vs_report.py --selftest"""
import collections, copy, hashlib, json, sys
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8"); RANK = {"grade": ["false", "thin", "real"], "entry": ["false", "incomplete", "true"], "story": ["false", "incomplete", "true"]}
def compare(test, rep):
    G = {x["decision_id"]: x for x in test["grades"]}; D = {x["decision_id"]: x for x in rep["decisions"]}; assert len(G) == len(test["grades"]) and len(D) == len(rep["decisions"]); bad = [{"decision_id": i, "problem": "left out of the test", "own": {k: D[i].get(k) for k in RANK}} for i in D if i not in G] + [{"decision_id": i, "problem": "in the test, not in the reader's report"} for i in G if i not in D]
    for i in D:
        for k, order in RANK.items():
            a, b = D[i].get(k), (G.get(i) or {}).get(k)
            if i in G and a != b: bad.append({"decision_id": i, "mark": k, "own": a, "test": b, "problem": "the test is better than the reader's own mark" if a in order and b in order and order.index(b) > order.index(a) else "the two differ"})
        if i in G and G[i].get("why") != D[i].get("grade_why"): bad.append({"decision_id": i, "mark": "why", "problem": "the reason isn't in the reader's own words"})
    return bad
marks = lambda rep: {k: dict(collections.Counter(str(x.get(k)) for x in rep["decisions"])) for k in RANK}
if sys.argv[1] == "--selftest":
    r = {"decisions": [{"decision_id": "a", "grade": "false", "entry": "true", "story": "true", "grade_why": "w"}, {"decision_id": "b", "grade": "real", "entry": "false", "story": None, "grade_why": "v"}]}; g = {"grades": [{"decision_id": x["decision_id"], "why": x["grade_why"], **{k: x[k] for k in RANK}} for x in r["decisions"]]}; n = lambda f: (lambda t: (f(t), len(compare(t, r)))[1])(copy.deepcopy(g))
    c = {"same": n(lambda t: None) == 0, "false written as thin": n(lambda t: t["grades"][0].update(grade="thin")) == 1, "passage left out": n(lambda t: t["grades"].pop(0)) == 1, "entry made better": n(lambda t: t["grades"][1].update(entry="incomplete")) == 1, "missing mark filled in": n(lambda t: t["grades"][1].update(story="true")) == 1, "reason reworded": n(lambda t: t["grades"][0].update(why="x")) == 1, "passage added": n(lambda t: t["grades"].append({"decision_id": "c", "why": "", "grade": "real"})) == 1}
    print(c); sys.exit(not all(c.values()))
H = Path(sys.argv[1]); J = lambda p: json.loads((H / p).read_text(encoding="utf-8")); sha = lambda p: hashlib.sha256((H / p).read_bytes()).hexdigest(); t = J(sys.argv[3]); rd = t.get("reader") or {}; out = {"schema": "m8_heb_grades_vs_reports.v1", "test": sys.argv[3], "test_sha256": sha(sys.argv[3]), "readers": {}}; fail = False
for n, a in enumerate(sys.argv[4:]):
    k, p = a.split("=", 1); r = J(p); o = out["readers"][k] = {"report": p, "report_sha256": sha(p), "own_verdict": r["verdict"], "read_disputes_sha256": r["disputes_sha256"], "that_version_is_kept_as": sorted(q.relative_to(H).as_posix() for q in (H / "decision_trail").rglob("*disputes*.json") if sha(q.relative_to(H)) == r["disputes_sha256"]) or "NOT KEPT", "decisions_marked": len(r["decisions"]), "own_marks": marks(r)}
    if n == 0: b = compare(t, r); o["the_test_was_made_from_this_report"] = True; o["the_test_names_it_with_its_digest"] = rd.get("record") == p and rd.get("record_sha256") == sha(p); o["test_marks"] = marks({"decisions": t["grades"]}); o["differences"] = b; o["in_words"] = "None: every grade, every mark on an entry or a story, and every reason in the test is the reader's own, and no decision is left out." if not b else "%d differences" % len(b); fail |= bool(b) or not o["the_test_names_it_with_its_digest"]
    else: o["the_test_was_made_from_this_report"] = False; o["in_words"] = "An earlier reader, who read an earlier version of the record. The test holds none of its marks. They are given here so that they can be found: every reason was graded real; the entries and stories it called incomplete or false are in its report." if o["own_marks"]["grade"] == {"real": len(r["decisions"])} else "An earlier reader, who read an earlier version of the record. NOT every reason was graded real: see its report."
Path(sys.argv[2]).write_bytes((json.dumps(out, ensure_ascii=False, indent=1) + "\n").encode("utf-8")); print(json.dumps({k: {x: v[x] for x in v if x in ("own_marks", "test_marks", "differences", "the_test_names_it_with_its_digest", "own_verdict")} for k, v in out["readers"].items()}, ensure_ascii=False)); sys.exit(fail)
