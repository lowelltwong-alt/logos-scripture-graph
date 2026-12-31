"""Test the lean viewer against v2 on some decisions: per part, lines and chars of each; longest v3 line; whether v3's text, with continuation marks joined back, equals v2's minus the
bookkeeping lines of `reasons` only. usage: test_v3.py SP V3 DEC..."""
import re, subprocess, sys
from pathlib import Path
SP, V3 = Path(sys.argv[1]), Path(sys.argv[2]); M = SP / "Matt"; T = V3.parent / "_pinned"; T.mkdir(exist_ok=True)
def pin(src, name):
    t = Path(src).read_text(encoding="utf-8"); old = "B = Path(__file__).resolve().parents[2]"; assert t.count(old) == 1
    p = T / name; p.write_text(t.replace(old, "B = Path(%r)" % str(M)), encoding="utf-8", newline="\n"); return p
v2, v3 = pin(M / "p0_scripts/trail/rc_view.v2.py", "v2.py"), pin(V3, "v3.py")
META = re.compile(r"^  (book|model_id|chunk_index\w*|review_status|language|parent_collection|writer_\w*|non_authorizing\w*|strong_or_hebrew_tags_used|wj_or\w*)(\[\d+\])?: ")
run = lambda v, c, d: subprocess.run([sys.executable, "-B", str(v), c, d], cwd=str(SP), capture_output=True, text=True, encoding="utf-8").stdout  # noqa: E731
for d in sys.argv[3:]:
    for c in ("text", "reasons", "readers", "changes", "endreview", "entry", "story"):
        a, b = run(v2, c, d), run(v3, c, d); joined = re.sub(r"\n    \.\.\. ", "", b)
        want = "".join(l + "\n" for l in a.split("\n")[:-1] if not (c == "reasons" and META.match(l)))
        print(d, c, "v2 %d lines %d chars | v3 %d lines %d chars, longest %d | same text: %s | dropped: %s" % (a.count("\n"), len(a), b.count("\n"), len(b), max(map(len, b.split("\n"))), joined == want,
              sorted({META.match(l)[1] for l in a.split("\n") if c == "reasons" and META.match(l)})))
