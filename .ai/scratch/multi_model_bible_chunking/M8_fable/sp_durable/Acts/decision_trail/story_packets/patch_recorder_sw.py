"""Add the story writers SW1..SW5 to Acts/writer_lanes/append_launch_row.py the way the FX lanes were added (PARTS, PRODUCER, CATCHER; DIRS points SW lanes to
decision_trail/story_packets). Refuses unless each anchor occurs exactly once. Create-only. usage: patch_recorder_sw.py IN.py OUT.py"""
import sys
from pathlib import Path
src, dst = sys.argv[1:3]; t = Path(src).read_text(encoding="utf-8")
OLD_DIRS = 'DIRS = {p: (HERE.parent / "fix_pass" / "tools" if p.startswith("FX") else HERE) for p in PARTS}'
NEW = ('# The story writers of the dispute entries (2026-12-22): five lanes write reason, still_open, would_change_it and story for the entries of\n'
       '# decision_trail/story_packets/SHARE_k_facts.md; briefs and messages in decision_trail/story_packets.\n'
       'for _p in ("SW1", "SW2", "SW3", "SW4", "SW5"):\n'
       '    PARTS[_p] = ("acts_story_%s_a1" % _p, "story_%s" % _p, "Acts story writer %s (the dispute entries): write reason, still_open, would_change_it and story for every entry of '
       'decision_trail/story_packets/SHARE_%s_facts.md from its record fields; self-check with check_stories_acts.py. Writes in OUT only" % (_p, _p[2]))\n'
       '    PRODUCER[_p] = "this lane (Acts story writer %s, claude-opus-5-5 on grader_fallback, OW-25)" % _p\n'
       '    CATCHER[_p] = ("check_stories_acts.py re-run by the orchestrator; the orchestrator\'s reading of every entry; the blind confirm reader over every entry against "\n'
       '                   "its own record fields; check_minimum_trail.py; Fable at the campaign-end review (OW-28)")\n'
       'DIRS = {p: (HERE.parent / "fix_pass" / "tools" if p.startswith("FX") else HERE.parent / "decision_trail" / "story_packets" if p.startswith("SW") else HERE) for p in PARTS}')
if t.count(OLD_DIRS) != 1 or '"SW1"' in t: raise SystemExit("REFUSED: anchor count %d or SW already present" % t.count(OLD_DIRS))
with open(dst, "xb") as fh: fh.write(t.replace(OLD_DIRS, NEW).encode("utf-8"))
print("patched")
