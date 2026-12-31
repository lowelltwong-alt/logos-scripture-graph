"""Tests for the tag-value narrowing of ngram7.py. Runs the pre-image and the current tool side by side.
usage: _test_ngram7_tags_luke.py PRE_IMAGE CURRENT WORKDIR [ROWS.jsonl]   (exit 0 = every check holds)
ROWS: real rows; every gram the pre-image flags that holds a word other than the bare tag letter g or h must stay flagged,
unless the gram touches the tag field, where the break now ends the segment; those are listed, never passed silently."""
import json, subprocess, sys
from pathlib import Path
old, new, wd = (Path(x).resolve() for x in sys.argv[1:4]); bad = []; n = 0
BASE = {"decision_id": "", "strong_or_hebrew_tags_used": []}


def run(tool, rows, *flags):
    f = wd / "tags_case.jsonl"; f.write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in rows), encoding="utf-8", newline="\n")
    o = subprocess.run([sys.executable, "-B", str(tool), str(f), *flags], capture_output=True, text=True, encoding="utf-8"); f.unlink()
    j = json.loads(o.stdout); return j["status"], {g["gram"]: g["rows"] for g in j["offending_7grams"]}


def check(name, want, got):
    global n; n += 1; print("PASS" if want == got else "FAIL", name, got)
    if want != got: bad.append(name)


def book(make, k=12): return [{"decision_id": "T%02d" % i, **make(i)} for i in range(k)]


uniq = lambda i: " ".join("w" + "abcdefghijkl"[i] * (j + 2) for j in range(9))   # nine words that only row i uses
S7 = "the crowd gathers at the lake again here"; N7 = ["G2532", "G0846", "G3588", "G1161", "G2424", "G3101", "G3793"]
same = book(lambda i: {"device_notes": uniq(i), "strong_or_hebrew_tags_used": N7})
check("seven identical tags in 12 rows: RED before", "RED", run(old, same)[0]); check("seven identical tags in 12 rows: silent now", ("GREEN", {}), run(new, same))
for nm, x in (("H tags alone", ["H%04d" % q for q in range(1, 8)]), ("five-digit tags alone", ["G%05d" % q for q in range(20000, 20007)]), ("one-digit tags alone", ["G%d" % q for q in range(1, 8)])):
    check("%s: seven of them silent" % nm, "GREEN", run(new, book(lambda i: {"strong_or_hebrew_tags_used": x}))[0])
check("Hebrew tags and tags of 1 to 5 digits: silent", "GREEN", run(new, book(lambda i: {"strong_or_hebrew_tags_used": ["H1", "H22", "H333", "H4444", "H55555", "G1", "G22", "H7"]}))[0])
check("a repeated sentence in that field: RED", "RED", run(new, book(lambda i: {"strong_or_hebrew_tags_used": N7 + [S7]}))[0])
check("a repeated sentence in that field given as a string: RED", "RED", run(new, book(lambda i: {"strong_or_hebrew_tags_used": S7}))[0])
for nm, x in (("'G3551 law'", "G3551 law"), ("lower-case 'g3551'", "g3551"), ("'G355100' (six digits)", "G355100"), ("'G3551a'", "G3551a"), ("' G3551' with a space", " G3551"), ("'G3551' with a newline after it", "G3551\n")):
    check("%s counts as prose: seven of them RED" % nm, "RED", run(new, book(lambda i: {"strong_or_hebrew_tags_used": [x] * 7}))[0])
w = "the crowd gathers".split(), "at the lake again".split()
check("text on either side of a tag never joins", "GREEN", run(new, book(lambda i: {"strong_or_hebrew_tags_used": [" ".join(w[0]), "G2532", " ".join(w[1])]}))[0])
check("the same text with no tag between it: RED", "RED", run(new, book(lambda i: {"strong_or_hebrew_tags_used": [" ".join(w[0]), " ".join(w[1])]}))[0])
check("a number in another field still counts", "RED", run(new, book(lambda i: {"observed_substrate_signals": N7}))[0])
check("a tag field nested in another object is not the row's field", "RED", run(new, book(lambda i: {"device_notes": {"strong_or_hebrew_tags_used": N7}}))[0])
check("a repeated sentence in device_notes: RED before and now", ("RED", "RED"), (run(old, book(lambda i: {"device_notes": S7}))[0], run(new, book(lambda i: {"device_notes": S7}))[0]))
check("ten rows is still the gate: nine silent, ten RED", ("GREEN", "RED"), (run(new, book(lambda i: {"device_notes": S7}, 9))[0], run(new, book(lambda i: {"device_notes": S7}, 10))[0]))
check("--no-key-strip is the old reading", run(old, same, "--no-key-strip"), run(new, same, "--no-key-strip"))
if len(sys.argv) > 4:
    R = [json.loads(x) for x in Path(sys.argv[4]).read_text(encoding="utf-8").split("\n") if x]; a, b = run(old, R)[1], run(new, R)[1]
    real = {g: c for g, c in a.items() if not set(g.split()) & {"g", "h"}}; check("real rows: every flagged gram with no tag letter stays, same rows", real, {g: b.get(g) for g in real}); check("real rows: nothing new is flagged", [], sorted(set(b) - set(a)))
    print("real rows: dropped", {g: c for g, c in a.items() if g not in b}, "| kept", len(b))
print("CHECKS", n, "FAILED", len(bad)); sys.exit(1 if bad else 0)
