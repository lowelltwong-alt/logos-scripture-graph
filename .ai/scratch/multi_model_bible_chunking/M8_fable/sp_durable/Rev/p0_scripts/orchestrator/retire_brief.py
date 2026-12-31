import hashlib, os, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from pre_guard import require_clear
# retire_brief.py SP LANE PART: set an UNLAUNCHED, stale brief and its launch message aside (renamed, never deleted)
sp = Path(sys.argv[1]); lane, part = sys.argv[2], sys.argv[3]; rv = sp / "Rev/review"
att = '"rev_review_%s_%s_a1' % (lane.lower(), part.lower())
assert att not in (rv / "rev_review_attempt_receipts.jsonl").read_text(encoding="utf-8"), "REFUSED: a launch row exists"
names = ["BRIEF_%s_%s.md" % (lane, part), "launch_message_%s_%s.txt" % (lane, part)]
require_clear(*["Rev/review/" + n for n in names])
for n in names:
    h = hashlib.sha256((rv / n).read_bytes()).hexdigest()[:12]; t = rv / ("%s.unlaunched_%s" % (n, h)); assert not t.exists()
    os.rename(rv / n, t); print(t.name)
