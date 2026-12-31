"""Make land_story_lane.py from fix_pass/tools/land_fix_lane.py: the same landing, for the story writers SW1..SW5 (attempt acts_story_<lane>_a1, lane story_<lane>).
Each replacement must match exactly once. Create-only. usage: mk_land_story.py IN.py OUT.py"""
import sys
from pathlib import Path
src, dst = sys.argv[1:3]; t = Path(src).read_text(encoding="utf-8")
R = [('"""Land one Acts fix-lane execution:', '"""Land one Acts story-writer execution (SW1..SW5; made from fix_pass/tools/land_fix_lane.py by mk_land_story.py):'),
     ('usage, from sp_durable: land_fix_lane.py --lane FX3 --execution 1', 'usage, from sp_durable: land_story_lane.py --lane SW1 --execution 1'),
     ('--dest fix_pass/landing/FX3/e1', '--dest decision_trail/stories/SW1'),
     ('assert a.lane in ("FX1", "FX2", "FX3"), a.lane', 'assert a.lane in ("SW1", "SW2", "SW3", "SW4", "SW5"), a.lane'),
     ('att = "acts_fix_%s_a1" % a.lane', 'att = "acts_story_%s_a1" % a.lane'), ('"lane": "fix_" + a.lane', '"lane": "story_" + a.lane')]
for o, n in R:
    if t.count(o) != 1: raise SystemExit("REFUSED: %r occurs %d times" % (o, t.count(o)))
    t = t.replace(o, n)
with open(dst, "xb") as fh: fh.write(t.encode("utf-8"))
print("made", dst)
