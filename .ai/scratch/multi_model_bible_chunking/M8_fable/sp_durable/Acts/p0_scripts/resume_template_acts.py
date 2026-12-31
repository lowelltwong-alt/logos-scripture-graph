"""Template for a writer's second execution: the CURRENT template with the part's filed resume section in front of the book facts.
usage: resume_template_acts.py W01 OUT.md [--write-section FROM.md]   (--write-section cuts the section out of a draft template)"""
import sys
from pathlib import Path
W = Path(__file__).resolve().parents[1] / "writer_lanes"; K = "## CRITICAL BOOK FACTS"; p, out = sys.argv[1], Path(sys.argv[2])
if "--write-section" in sys.argv:
    s = Path(sys.argv[4]).read_text(encoding="utf-8"); x = s[s.index("## RESUMING YOUR OWN RUN"):s.index(K)]
else:
    t = (W / "BRIEF_W.template.md").read_text(encoding="utf-8"); c = (W / ("RESUME_%s.md" % p)).read_text(encoding="utf-8")
    if t.count(K) != 1 or not c.startswith("## RESUMING YOUR OWN RUN") or "#e1" in c: raise SystemExit("REFUSED: template or section")
    x = t.replace(K, c + K)
out.write_bytes(x.encode("utf-8")); print(out.name, x.count("\n"), "lines")
