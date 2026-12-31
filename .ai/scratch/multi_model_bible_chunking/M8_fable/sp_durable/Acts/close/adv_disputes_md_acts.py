"""Damage tests for Acts' page of hard decisions. Run from the folder that holds Acts/.
usage: adv_disputes_md.py GENERATOR.py FIGURES.json WORKDIR   (WORKDIR must not exist; nothing else is written)
Each case changes one input in memory while the generator reads it, runs the generator, and asks for that case's own refusal and for no page."""
import contextlib, io, json, runpy, sys
from pathlib import Path
GEN, FIGS, WD = sys.argv[1], sys.argv[2], Path(sys.argv[3]); WD.mkdir()
sys.path.insert(0, "campaign/decision_index")
DIS, ROWS, FALSE, TEST = "Acts/disputes.json", "Acts/fix_pass/applied/rows_after_fix_lanes.v3.jsonl", "Acts/fix_pass/row_statements_called_false.v4.json", "Acts/decision_trail/trail_reader_test.v1.json"
FIND, CR5 = "Acts/fable_end_review/routed_items.find_test.v1.jsonl", "Acts/fable_end_review/routed_items.confirm_cr5.v1.jsonl"
rb, rt = Path.read_bytes, Path.read_text; norm = lambda p: str(p).replace("\\", "/")
def js(f):
    def g(b): d = json.loads(b); f(d); return json.dumps(d, ensure_ascii=False).encode()
    return g
def ent(k, f): return js(lambda d: f(next(e for e in d["entries"] if e["decision_id"] == "M8-Acts-" + k)))
setk = lambda **kw: (lambda e: e.update(kw))
def drop(k): return js(lambda d: d.__setitem__("entries", [e for e in d["entries"] if e["decision_id"] != "M8-Acts-" + k]))
CASES = [
 ("sound", None, None, None),
 ("a row byte", ROWS, lambda b: b + b"\n", "the disputes are bound to other rows"),
 ("record of other rows", DIS, js(setk(rows_sha256="0" * 64)), "the disputes are bound to other rows"),
 ("record of another book", DIS, js(setk(book="Luke")), "the disputes are of another book"),
 ("entry twice", DIS, js(lambda d: d["entries"].append(d["entries"][0])), "an entry stands twice"),
 ("entry gone", DIS, drop("083"), "the figures count another number of entries"),
 ("entry names no passage", DIS, ent("083", setk(decision_id="M8-Acts-900")), "an entry names no passage"),
 ("entry on another passage", DIS, ent("083", setk(passage="15:36-40")), "M8-Acts-083: its entry names 15:36-40, its row 15:36-41"),
 ("a third moved boundary", DIS, ent("083", lambda e: e["listed_because"].append("The boundary moved")), "other boundaries moved than 7:1's"),
 ("the judge on another passage", DIS, ent("083", lambda e: e["ruling"].update(by="the judge (x)")), "the judge ruled on other passages"),
 ("another story writer", DIS, ent("083", setk(story_by="someone")), "another model wrote a story"),
 ("a question sent on not listed", DIS, ent("083", lambda e: e.update(listed_because=[w for w in e["listed_because"] if "sent on" not in w])), "the passages with a question sent on are not those"),
 ("a run name in a story", DIS, ent("083", lambda e: e.update(story=e["story"] + " See acts_record_K35.")), "an agent id, a run name or an empty value"),
 ("a carriage return in a story", DIS, ent("083", lambda e: e.update(story=e["story"] + "\r\nx")), "a carriage return in the page"),
 ("figures of other rows", FIGS, js(setk(rows_sha256="0" * 64)), "the figures are of other rows"),
 ("old figures", FIGS, js(setk(end_review_lines=202)), "the figures count another number of end-review items"),
 ("end-review item gone", CR5, lambda b: b"", "the figures count another number of end-review items"),
 ("end-review item on another passage", CR5, lambda b: b.replace(b'"M8-Acts-083"', b'"M8-Acts-003"'), "the passages with a question sent on are not those"),
 ("find-test item settled", FIND, js(setk(status="settled")), "the find-test item is missing or not open"),
 ("find-test item renamed", FIND, js(setk(id="X")), "the find-test item is missing or not open"),
 ("find test said to take three", TEST, js(lambda d: d["find_test"].update(steps=3)), "the find tests are not two of four lookups"),
 ("false statement not in the row", FALSE, js(lambda d: d["items"][0].update(statement="no such words")), "the statement called false is not in the row"),
 ("false statement gone", FALSE, js(lambda d: d.update(items=[i for i in d["items"] if i["decision_id"] != "M8-Acts-083"])), "the list of false statements does not count itself right"),
 ("false list of other rows", FALSE, js(setk(rows_sha256="0" * 64)), "the list of false statements is of other rows"),
 ("the page is there", None, "there", "the page is there already"),
]
bad = 0
for n, (name, path, f, want) in enumerate(CASES):
    out = WD / ("t%02d.md" % n); hit = [0]
    if f == "there": out.write_text("old")
    def one(p, b):
        if path and norm(p).endswith(norm(path)): hit[0] += 1; return f(b)
        return b
    Path.read_bytes = lambda p: one(p, rb(p)); Path.read_text = lambda p, encoding=None, errors=None, newline=None: one(p, rb(p)).decode(encoding or "utf-8") if path and norm(p).endswith(norm(path)) else rt(p, encoding, errors)
    argv = sys.argv; sys.argv = [GEN, FIGS, str(out)]; code = 0; buf = io.StringIO()
    try:
        with contextlib.redirect_stdout(buf): runpy.run_path(GEN, run_name="__main__")
    except SystemExit as x: code = x.code
    except BaseException as x: code = "CRASH %s: %s" % (type(x).__name__, x)
    finally: Path.read_bytes, Path.read_text, sys.argv = rb, rt, argv
    if want is None: ok = code == 0 and out.exists()
    else: ok = isinstance(code, str) and code.startswith("REFUSED: ") and want in code and (out.read_text() == "old" if f == "there" else not out.exists())
    if path and not hit[0]: ok = False; code = "the changed file was never read; " + str(code)
    bad += not ok; print("ok " if ok else "BAD", n, name, "|", str(code)[:170])
print("bad: %d of %d" % (bad, len(CASES))); sys.exit(bool(bad))
