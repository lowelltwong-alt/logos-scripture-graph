"""Repeated wording over ALL landed Matthew parts together (M8 parent, 2026-12-14: Romans, Revelation and Mark each found stock
sentences only at the end). Run after every landing, on every landed part, not only the new one. Read-only. Ported from Luke by port_landing_tools.py; names only.
  RED    a reason sentence stands in two rows (K13 of the part validator, now across parts), or ngram7.py is RED on the pool.
  WATCH  a reason clause with only its verse numbers changed, and every 7-word run that already stands in --watch rows or
         more (default 4; ngram7's own gate is 10), so that a habit is seen while the writers are still running.
usage: python -X utf8 -B check_landed_wording_matt.py ROWS.jsonl [ROWS.jsonl ...] [--watch 4] [--top 12] [--tools DIR]
"""
import json, subprocess, sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.stdout.reconfigure(encoding="utf-8")
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from _validate_writer_part_matt import reused_reasons  # noqa: E402

a, opt, files = sys.argv[1:], {"--watch": "4", "--top": "12", "--tools": str(HERE.parent / "tools")}, []
while a:
    x = a.pop(0)
    if x in opt:
        opt[x] = a.pop(0)
    else:
        files.append(x)
if not files:
    sys.exit("REFUSED: name every landed rows file")
rows = [json.loads(x) for f in files for x in Path(f).read_text(encoding="utf-8").splitlines() if x.strip()]
ids = [r["decision_id"] for r in rows]
if not rows or len(set(ids)) != len(ids):
    sys.exit("REFUSED: no rows, or a decision_id stands twice (is a file named twice?)")
said, frame = reused_reasons(rows, lambda t: t)


def ngram(gate):
    r = subprocess.run([sys.executable, "-B", str(Path(opt["--tools"]) / "ngram7.py"), *files, "--gate", str(gate)],
                       capture_output=True, text=True, encoding="utf-8")
    try:
        return json.loads(r.stdout)
    except ValueError:
        sys.exit("ERROR: ngram7.py gave no verdict: %s" % r.stderr[-300:])


hard, watch = ngram(10), ngram(int(opt["--watch"]))
grams = sorted(((len(g["rows"]) if isinstance(g["rows"], list) else g["rows"], g["gram"]) for g in watch["offending_7grams"]), reverse=True)
red = bool(said) or hard["status"] != "GREEN"
print(json.dumps({"verdict": "RED" if red else "GREEN", "files": len(files), "rows": len(rows),
                  "same_reason_sentence": [{"rows": v, "sentence": k[:140]} for k, v in said.items()],
                  "ngram7_gate_10": hard["status"], "ngram7_offending": [g["gram"] for g in hard["offending_7grams"]][:12],
                  "watch_same_frame": [{"rows": v[:8], "n": len(v), "clause": k[:140]} for k, v in sorted(frame.items(), key=lambda x: -len(x[1]))][:12],
                  "watch_same_frame_total": len(frame),
                  "watch_7_word_runs": [{"rows": n, "run": g} for n, g in grams[:int(opt["--top"])]], "watch_7_word_runs_total": len(grams)},
                 ensure_ascii=False, indent=1))
sys.exit(1 if red else 0)
