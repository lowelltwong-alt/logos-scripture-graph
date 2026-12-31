"""mk_later.py: later_rulings.v1.json. What judges said about a passage AFTER the judge of its part ruled: the second judges of parts 2 and 4 (boundary by boundary), the judge of the whole book (questions 1 to 6, final after the follow-ups), and the corrections made on their word. Judges' words are copied by key, never retyped; only 'about' is mine."""
import collections, json, re
from pathlib import Path
S = Path(__file__).resolve().parent; C = Path(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Rev\review\coverage"); J = lambda n: json.loads((C / n).read_text(encoding="utf-8")); out = collections.defaultdict(list)
R = {json.loads(l)["decision_id"]: json.loads(l) for l in (S / "whole/rows.jsonl").read_text(encoding="utf-8").splitlines()}; v = lambda s: "%s" % s.replace("Rev.", "").replace(".", ":"); sp = {v(r["span"]): d for d, r in R.items()}; at = lambda a: sp[a if a in sp else a + "-" + a]
def add(d, who, about, decision, why, change, rec, **k): out[d].append(dict({"by": who, "about": about, "decision": decision, "why": why, "would_change_it": change, "record": "Rev/review/coverage/" + rec}, **k))
F = "claude-fable-5-2"
for n, part in (("ruling_PBRW2.json", 2), ("ruling_PBRW4.json", 4), ("ruling_PBRW4B.json", 4)):
    for x in J(n).get("boundary_rulings") or []:
        for d in x["rows"]:
            if d in R: add(d, "a second judge of part %d (%s), who saw the complete packets" % (part, F), "the boundary " + x["boundary"], x["decision"], x["why"], x["would_change_it"], n, case_for=x.get("case_for"), case_against=x.get("case_against"), strength_of_this_edge=x.get("confidence"))
W = "the judge of the whole book (%s)" % F; q = {x["question"]: x for f in ("ruling_WBQ1.json", "ruling_WBQ2.json") for x in J(f)["answers"]}; f1, f2, g = J("ruling_WBQ1_followup.json"), J("ruling_WBQ1_followup2.json"), J("ruling_WBQ2_followup.json")
for k, L, about in (("Q1", ["15:1", "15:2-15:4"], "whether 15:1 is a passage of its own"), ("Q2", ["4:1-4:11", "5:1-5:10", "5:11-5:14"], "when an answer to a hymn is a passage of its own"), ("Q3", ["12:13-12:17", "13:1-13:4"], "the standing clause at the seam 12:17/13:1"), ("Q4", ["11:15-11:19"], "whether 11:19 closes the seventh trumpet"), ("Q6", ["18:21-18:24"], "the unit type of an angel's act")):
    for a in L: add(at(a), W, about, q[k]["ruling"], q[k].get("case_against") or "", q[k]["what_would_change_it"], "ruling_WBQ%d.json" % (1 if k < "Q5" else 2), **({"rule_as_it_stands_after_two_follow_ups": f2["q2_rule_final"]} if k == "Q2" else {}))
s = f2["seam_19:4/19:5"]; u = [x["what"] for x in f2["unresolved_uncertainty"] if "19:1-19:8" in x["what"]][0]
for a in ("19:1-19:4", "19:5-19:8"): add(at(a), W, "the seam 19:4/19:5", "The seam stands, " + s["confidence"] + ".", s["why"], [x["why_it_matters"] for x in f2["unresolved_uncertainty"] if "19:1-19:8" in x["what"]][0], "ruling_WBQ1_followup2.json", the_judges_own_doubt=u)
b = g["reason_from_8:6"]
for a in ("8:1", "8:2-8:5"): add(at(a), W, "which way 8:2 faces", "The seam 8:1/8:2 stands; one reason was replaced.", b["why"], " ".join(y for y in re.split(r"(?<=[.])\s+", q["Q5"]["what_would_change_it"]) if "8:1" in y), "ruling_WBQ2_followup.json")
for a in ("7:9-7:12", "7:13-7:17"): add(at(a), W, "the strength of the edge 7:12/7:13", "strong (the second judge of part 4 calls it medium); 7:9-7:12 stays high", str(g["what_becomes_of_7:9-7:12"]), None, "ruling_WBQ2_followup.json", rule_on_confidence=g["q5_rule_final"])
for c in json.loads((S / "close/trial_all3.json").read_text(encoding="utf-8"))["corrections"]: out[c["row_id"]].append({"by": "a later judge; correction C%d" % c["n"], "about": c["field"], "decision": "wording corrected", "why": c["reason"], "from": c.get("from")})
(S / "later_rulings.v1.json").write_text(json.dumps({"schema": "m8.later_rulings.v1", "book": "Rev", "rulings": {d: out[d] for d in R if d in out}}, ensure_ascii=False, indent=1), encoding="utf-8", newline="\n")
D = json.loads((S / "disputes_draft.json").read_text(encoding="utf-8"))["entries"]; U = [e for e in D if "UNAVAILABLE" in json.dumps(e["would_change_it"])]; ok = lambda e: any(x.get("would_change_it") for d in e["decision_id"].split() for x in out.get(d, []))
print(sum(map(len, out.values())), "rulings and corrections on", len(out), "passages;", "of", len(U), "unanswered,", sum(map(ok, U)), "have a judge's answer:", [e["title"][11:] for e in U if ok(e)]); print("left:", [e["title"][11:] for e in U if not ok(e)])
