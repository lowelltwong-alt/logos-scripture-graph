"""Damaged-copy tests for gen_disputes_md.py: one file is changed in memory while the script reads it; nothing on disk is touched.
Run from sp_durable: py adv_md.py GENERATOR WEB_MARKS.json OUTDIR CASE   (CASE 'list' prints the names)"""
import builtins, io, json, os, sys, contextlib
from pathlib import Path
sys.dont_write_bytecode = True
GEN, WEB, OUT, CASE = sys.argv[1:5]
def js(f):
    def g(b):
        d = json.loads(b.decode("utf-8")); f(d); return json.dumps(d, ensure_ascii=False).encode("utf-8")
    return g
def lines(f):
    def g(b):
        r = [json.loads(x) for x in b.decode("utf-8").split("\n") if x.strip()]; r = f(r) or r
        return "\n".join(json.dumps(x, ensure_ascii=False) for x in r).encode("utf-8")
    return g
R = "Matt/decision_trail/readers/"; Q5 = "Matt/fable_end_review/routed_items.addendum_5.jsonl"
def two_same(d): d["entries"].append(dict(d["entries"][0]))
def marks(who):
    def f(d): s = d["readers"][who]; n = int(s["marked_all"].split()[0]); s["marked_all"] = s["marked_all"].replace(str(n), str(n + 1), 1)
    return f
def lackn(d): d["readers"]["blind Sonnet reader"]["its_breaks_that_we_lack"] += 1
def nob(d): d["drawn_first_by_no_reader"][0] = "7:28/7:29" if False else "4:25/5:1"
def clause(b): return b.replace("at 13:9 and 13:43 it is not".encode(), "at 13:9 it is not".encode())
CASES = {
 "row_byte": ("Matt/review/r1/rows_fixed.b10.jsonl", lambda b: b + b"\n"),
 "record_other_rows": ("Matt/disputes.json", js(lambda d: d.update(rows_sha256="0" * 64))),
 "entry_twice": ("Matt/disputes.json", js(two_same)),
 "entry_gone": ("Matt/disputes.json", js(lambda d: d["entries"].pop(100))),
 "entry_not_a_passage": ("Matt/disputes.json", js(lambda d: d["entries"][3].update(decision_id="M8-Matt-999"))),
 "clause_gone": ("Matt/review/r1/rows_fixed.b10.jsonl", clause),
 "marks_sonnet": (R + "shown_before.v4.json", js(marks("blind Sonnet reader"))),
 "marks_fable": (R + "shown_before.v4.json", js(marks("blind Fable reader"))),
 "lack_count": (R + "shown_before.v4.json", js(lackn)),
 "no_reader_list": (R + "shown_before.v4.json", js(nob)),
 "end_item_gone": (Q5, lines(lambda r: [x for x in r if x["id"] != "FCROW-01"])),
 "end_item_twice": (Q5, lines(lambda r: r + [dict(r[0])])),
 "end_item_other_passage": (Q5, lines(lambda r: [dict(x, decision_ids=x["decision_ids"] + ["M8-Matt-012"]) if x["id"] == "FCROW-01" else x for x in r])),
 "division_file_missing": ("DIVISION", None),
 "page_there": ("PAGE", None),
 "sound": ("NONE", None)}
if CASE == "list": print("\n".join(CASES)); sys.exit()
want, change = CASES[CASE]; hits = [0]; real = io.open
def patched(file, mode="r", *a, **k):
    name = str(file).replace("\\", "/")
    if change and name.endswith(want) and "w" not in mode and "x" not in mode:
        hits[0] += 1; b = change(real(file, "rb").read())
        return io.BytesIO(b) if "b" in mode else io.TextIOWrapper(io.BytesIO(b), encoding=k.get("encoding") or (a[1] if len(a) > 1 else "utf-8"))
    return real(file, mode, *a, **k)
io.open = builtins.open = patched
if want == "DIVISION":
    g0 = Path.glob
    Path.glob = lambda self, pat, **k: list(g0(self, pat, **k))[:-1] if str(self).replace("\\", "/").endswith("RF/F2") and pat.startswith("S[") else g0(self, pat, **k)
    hits[0] = 1
out = Path(OUT) / ("adv_%s.md" % CASE)
if want == "PAGE":
    out = Path(OUT) / "adv_there.md"; out.exists() or real(out, "xb").write(b"kept"); hits[0] = 1
sys.argv = [GEN, str(out), WEB]; src = real(GEN, encoding="utf-8").read(); buf = io.StringIO(); buf.reconfigure = lambda **k: None; res = "RAN TO THE END"
try:
    with contextlib.redirect_stdout(buf): exec(compile(src, GEN, "exec"), {"__name__": "__main__", "__file__": GEN})
except SystemExit as e: res = str(e.code)
except Exception as e: res = "%s: %s" % (type(e).__name__, e)
ok = (res == "RAN TO THE END") == (CASE == "sound") and (hits[0] > 0 or CASE == "sound") and (res.startswith("STOPPED") or CASE == "sound")
if CASE != "sound" and want != "PAGE": ok = ok and not out.exists()
if want == "PAGE": ok = ok and real(out, "rb").read() == b"kept"
print("%-4s %-24s read %d  %s" % ("ok" if ok else "BAD", CASE, hits[0], res[:150]))
