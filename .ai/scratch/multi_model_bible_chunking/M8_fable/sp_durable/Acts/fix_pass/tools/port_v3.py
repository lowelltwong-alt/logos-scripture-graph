"""The coordinating session's tip after R209 (replies set the cost): make the v3 brief template and launch builder from the installed v2 files by exact
substitutions, each found exactly once. The reader is told to work in few replies, opening several files of the same kind in one reply; the order rule
stays per part (reasons file, then its G file saved, then its records file; never a records file in the same reply as a reasons file); full reads stay.
No limit on replies is set. usage (from SP): port_v3.py OUTDIR"""
import hashlib, sys
from pathlib import Path
out = Path(sys.argv[1]); T = Path("Acts/fix_pass/tools"); sha = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()  # noqa: E731
def port(src, dst, subs, head):
    s = (T / src).read_text(encoding="utf-8")
    for old, new in subs:
        n = s.count(old); assert n == 1, (src, n, old[:90]); s = s.replace(old, new)
    s = head % sha(T / src) + s; assert "\r" not in s; (out / dst).write_bytes(s.encode("utf-8")); print(dst, len(s), hashlib.sha256(s.encode("utf-8")).hexdigest()[:12])
FEW = ("\n\n**Work in few replies.** Every reply you make reads your whole context again, so the number of replies sets the cost. Open several files of the "
       "same kind in one reply: `Q_marks.md` with the reasons files of two or more parts, then save all their G files in one reply, then open their records "
       "files together, then save their E files together. The order rule still holds for each part: its reasons file, then its G file saved, then its records "
       "file. A records file is never opened in the same reply as a reasons file, and every file is read whole. This is not a limit: if you need more replies, take them.")
port("BRIEF_RECORD_ACTS.v2.template.md", "BRIEF_RECORD_ACTS.v3.template.md", [
  ("measured, and a part-read is sent back. If a tool cuts a file short, read the rest by line range first.",
   "measured, and a part-read is sent back. If a tool cuts a file short, read the rest by line range first." + FEW),
  ("whole, in a tool call of its own: never open its records file in the same batch of calls, and not at all until the part's G file is saved.",
   "whole. Never open a records file in the same reply as a reasons file, and never open a part's records file until that part's G file is saved."),
  ("for part {{FIRST}}), and only then open the next part.", "for part {{FIRST}})."),
 ], "<!-- v3 (after R209: few replies), made by port_v3.py from BRIEF_RECORD_ACTS.v2.template.md sha256 %s -->\n")
port("build_record_launch_acts_v2.py", "build_record_launch_acts_v3.py", [
  ('usage: build_record_launch_acts_v2.py', 'usage: build_record_launch_acts_v3.py'),
  ('TEMPLATE = "BRIEF_RECORD_ACTS.v2.template.md"', 'TEMPLATE = "BRIEF_RECORD_ACTS.v3.template.md"'),
 ], "# v3 (few replies), made by port_v3.py from build_record_launch_acts_v2.py sha256 %s\n")
