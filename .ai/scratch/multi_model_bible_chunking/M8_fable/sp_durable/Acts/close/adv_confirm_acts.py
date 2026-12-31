"""Damages one input at a time and shows that mk_confirm_final_acts.py refuses each; nothing in the project is written.
usage (from sp_durable): adv_confirm_acts.py MAKER REVIEW.json ALLOW.json RULINGS.md WORKDIR   (WORKDIR must not exist)
Each case writes only its damaged file under WORKDIR/tNN and runs the maker with --base there. Needs an exact refusal text for each case, so that a case can't pass for another reason."""
import json, os, subprocess, sys
from pathlib import Path
maker, review, allow, rulings, work = (Path(x).resolve() for x in sys.argv[1:6])
if work.exists(): sys.exit("REFUSED: WORKDIR exists")
FINAL, READ, RD = "Acts/fix_pass/applied/rows_after_fix_lanes.v3.jsonl", "Acts/review/r1/reviewed_rows.jsonl", "Acts/decision_trail/readers/"
def js(p, fn):
    def g(b):
        d = json.loads(Path(p).read_text(encoding="utf-8")); fn(d); q = b / p; q.parent.mkdir(parents=True, exist_ok=True); q.write_bytes(json.dumps(d, ensure_ascii=False).encode("utf-8"))
    return g
def jl(p, key, val, fn):
    def g(b):
        o, n = [], 0
        for x in Path(p).read_bytes().split(b"\n"):
            if x.strip():
                r = json.loads(x)
                if r[key] == val:
                    n += 1; r = fn(r)
                    if r is None: continue
                    x = json.dumps(r, ensure_ascii=False).encode("utf-8")
                o.append(x)
        if not n: sys.exit(f"the case damages nothing: {p} {val}")
        q = b / p; q.parent.mkdir(parents=True, exist_ok=True); q.write_bytes(b"\n".join(o) + b"\n")
    return g
up = lambda **k: lambda r: {**r, **k}            # noqa: E731
A = lambda n: f"M8-Acts-{n}"                      # noqa: E731
def one(rows, d, key="decision_id"): return next(x for x in rows if x[key] == d)
def al(fn):
    def g(b):
        d = json.loads(allow.read_text(encoding="utf-8")); d = fn(d); (b / "allow.json").write_bytes(json.dumps(d, ensure_ascii=False).encode("utf-8"))
    return g
def rv(fn):
    def g(b):
        d = json.loads(review.read_text(encoding="utf-8")); fn(d); (b / "review.json").write_bytes(json.dumps(d, ensure_ascii=False).encode("utf-8"))
    return g
def flag_accept(d):
    x = next(r for r in d["rows"] if r["verdict_as_written"] == "ACCEPT"); x["verdict_as_written"] = "FLAG"
def drop_item(d): d["rows"] = [r for r in d["rows"] if r["decision_id"] != d["rows"][0]["decision_id"]]
def cr5(n, v): return lambda d: one(d["statements"], n, "n").update(verdict=v)
N5 = [x["n"] for x in json.loads(Path("Acts/fix_pass/confirm/v5_neighbours/CR5/confirm_CR5.json").read_text(encoding="utf-8"))["statements"]]
C5 = "Acts/fix_pass/confirm/v5_neighbours/CR5/confirm_CR5.json"; RT = "Acts/fable_end_review/routed_items."; CALLED = "Acts/fix_pass/row_statements_called_false.v4.json"; TT = "Acts/decision_trail/trail_reader_test.v1.json"; RUL = "Acts/decision_trail/ruling/ruling.json"
S57 = next(x for x in N5 if str(x) in ("57", "S057")); S61 = next(x for x in N5 if str(x) in ("61", "S061")); S10 = next(x for x in N5 if str(x) in ("10", "S010"))
T = [("nothing damaged", lambda b: None, None),
 ("one of the 19 changed after the readers read it", jl(FINAL, "decision_id", A("037"), up(boundary_rationale="zz")), "isn't of the final rows"),
 ("the rows the readers read are other rows", jl(READ, "decision_id", A("037"), up(boundary_rationale="zz")), "isn't of the rows the full readers read"),
 ("the range beside an unchanged neighbour moved", jl(READ, "decision_id", A("036"), up(span="Acts.1.1-Acts.1.2")), "beside it moved"),
 ("a full reader did not read everything", js("Acts/review/measures/F2/coverage.json", lambda d: next(iter(d.values())).update(share_seen=0.98)), "not everything was read"),
 ("a paper has no measure of its reading", js("Acts/review/measures/S1/coverage.json", lambda d: d.pop(next(k for k in d if k.startswith("P")))), "has no measure of its reading"),
 ("a full reader found a fault in one of the 19", js(RD + "RF/review_fable.json", lambda d: one(d["rows"], A("044")).update(claims_wrong=["zz"])), "RF found a fault in M8-Acts-044"),
 ("a full reader called an edge of one of the 19 wrong", js(RD + "RS/review_sonnet.json", lambda d: one(d["rows"], A("061")).update(boundary="wrong")), "RS found a fault in M8-Acts-061"),
 ("a full reader left a row out", js(RD + "RS/review_sonnet.json", lambda d: d["rows"].pop(5)), "RS didn't read those rows, all of them"),
 ("a full reader is the writer's model", js(RD + "RF/review_fable.json", lambda d: d.update(reviewer_model="claude-opus-5-5")), "RF is a writer's model"),
 ("the joined review is of other rows", rv(lambda d: d.update(rows_sha256="0" * 64)), "the review isn't of the rows"),
 ("a confirm sitting is of other rows", js(RD + "CR/confirm_CR2.json", lambda d: d.update(rows_sha256="0" * 64)), "confirm_CR2.json isn't of the final rows"),
 ("a changed field no confirm reader was given", js(RD + "CR/confirm_CR4.json", drop_item), "changed fields no confirm reader was given"),
 ("a flag not in the joined record", js(RD + "CR/confirm_CR3.json", flag_accept), "aren't the joined record's"),
 ("the fix that settled a flag was not accepted", js(RD + "CR/confirm_CR1_e2.json", lambda d: d["rows"][0].update(verdict_as_written="TRUE")), "no reader accepted the fix that settled it"),
 ("an open flag is not on the end-review list", jl(RT + "confirm.v1.jsonl", "id", "Acts-CONFIRM-I053", lambda r: None), "I053: left as it is and not on the end-review list"),
 ("a record reader calls a boundary wrong", js(RD + "K19/record_check_K19.json", lambda d: d.update(boundary_wrong=[{"decision_id": A("076")}])), "calls a boundary wrong"),
 ("a record reader's false statement is not on the list", js(RD + "K20/record_check_K20.json", lambda d: d.update(row_statements_false=(d.get("row_statements_false") or []) + [{"decision_id": A("080")}])), "doesn't match the reports"),
 ("a record reader is the writer's model", js(RD + "K21/record_check_K21.json", lambda d: d.update(reviewer_model="claude-opus-5-6")), "a writer's model"),
 ("a false statement is taken off the list", js(CALLED, lambda d: d["items"].pop()), "doesn't match the reports"),
 ("the count of false statements is wrong", js(CALLED, lambda d: d.update(statements_with_those_in_findings=21)), "isn't the list's own"),
 ("a false statement that is not in the row", js(CALLED, lambda d: d["items"][0].update(statement="zz zz zz")), "isn't in the final row"),
 ("130's false statement is not on the end-review list", jl(RT + "writer_rows.v1.jsonl", "id", "Acts-ROWS-130", lambda r: None), "M8-Acts-130: no end-review item"),
 ("083's false statements are not on the end-review list", jl(RT + "confirm_cr5.v1.jsonl", "id", "Acts-ROWS-083", lambda r: None), "M8-Acts-083: no end-review item"),
 ("CR5 calls a statement false", js(C5, cr5(S10, "FALSE")), "CR5 called a statement false"),
 ("CR5 left a statement unanswered", js(C5, lambda d: d["statements"].pop(3)), "CR5 didn't answer every statement"),
 ("CR5 finds an edge wrong", js(C5, lambda d: d["edges"][0].update(ends="WRONG")), "CR5 didn't find all four edges right"),
 ("CR5 read another paper", js(C5, lambda d: d.update(view_sha256="0" * 64)), "CR5's paper isn't of the final rows"),
 ("CR5 is the writer's model", js(C5, lambda d: d.update(reviewer_model="claude-opus-5-6")), "or is a writer's model"),
 ("CR5 had called 083's first statement true", js(C5, cr5(S57, "TRUE")), "isn't one thing in each row"),
 ("CR5 could not decide 083's second statement", js(C5, cr5(S61, "UNSURE")), "aren't one TRUE and one UNSURE"),
 ("K35 gave 083 no grade", js(RD + "K35/record_check_K35.json", lambda d: d.update(grades=[])), "only 083 has a grade"),
 ("another passage of the 19 has no grade", js(RD + "K33/record_check_K33.json", lambda d: d.update(grades=[g for g in d["grades"] if g["decision_id"] != A("048")])), "no record reader graded"),
 ("the judge ruled the other way", js(RUL, lambda d: d["ruling_before_the_rows"]["rulings"][0].update(cut=False)), "the judge's ruling isn't what was expected"),
 ("the reader-test file is of other rows", js(TT, lambda d: d.update(rows_sha256="0" * 64)), "doesn't grade the same rows"),
 ("a finding not followed has no reason", js(TT, lambda d: d["not_followed"][0].update(why_not=" ")), "gives no reason for a finding not followed"),
 ("a finding by a reader nobody knows", js(TT, lambda d: d["findings"][0].update(reader="K99")), "a finding by a reader not named here"),
 ("the words quoted from R285 are not in it", al(lambda d: [{**x, "words": x["words"] + " zz"} if x["ruling"] == "R285" else x for x in d]), "R285 doesn't hold the words"),
 ("a ruling's words are too short to say anything", al(lambda d: [{**x, "words": x["words"][:20]} for x in d]), "doesn't hold the words"),
 ("a ruling that doesn't exist", al(lambda d: d + [{"ruling": "R9999", "words": "x" * 60}]), "R9999 doesn't hold the words")]
WAIT = [("only R285 is quoted", al(lambda d: [x for x in d if x["ruling"] == "R285"])), ("only R288 is quoted", al(lambda d: [x for x in d if x["ruling"] == "R288"])), ("no ruling is quoted", al(lambda d: []))]
bad = 0
def run(k, fn):
    b = work / f"t{k:02d}"; b.mkdir(parents=True); fn(b); pick = lambda n, p: str(b / n) if (b / n).exists() else str(p)   # noqa: E731
    r = subprocess.run([sys.executable, "-B", str(maker), str(b / "out.json"), pick("review.json", review), pick("allow.json", allow), str(rulings), "--base", str(b)], capture_output=True, text=True, encoding="utf-8", env={**os.environ, "PYTHONUTF8": "1"}); return r, b / "out.json"
for k, (name, fn, want) in enumerate(T):
    r, out = run(k, fn)
    ok = r.returncode == 0 and json.loads(out.read_text(encoding="utf-8"))["verdict"] == "pass" if want is None else r.returncode != 0 and "REFUSED" in r.stderr and want in r.stderr and not out.exists()
    bad += not ok; print("ok " if ok else "BAD", name, "->", "accepted" if r.returncode == 0 else next((x.strip()[:110] for x in r.stderr.splitlines() if want and want in x), r.stderr.strip()[-300:]))
for k, (name, fn) in enumerate(WAIT, len(T)):
    r, out = run(k, fn); ok = r.returncode == 0 and json.loads(out.read_text(encoding="utf-8"))["verdict"] == "waiting"; bad += not ok; print("ok " if ok else "BAD", name, "->", "written as waiting" if ok else r.stderr.strip()[-300:])
print("bad:", bad, "of", len(T) + len(WAIT)); sys.exit(1 if bad else 0)
