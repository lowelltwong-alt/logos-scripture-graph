"""The launch builder and the splitter for a packet read in one sitting: no number that is worked out from our rows, and the sitting's own number. usage: patch_bl.py OLD_BUILDER NEW_BUILDER OLD_SPLIT NEW_SPLIT"""
import sys
from pathlib import Path
def go(src, dst, E):
    t = Path(src).read_text(encoding="utf-8")
    for a, b in E:
        if t.count(a) != 1: raise SystemExit("REFUSED: %d of %r" % (t.count(a), a[:80]))
        t = t.replace(a, b)
    open(dst, "xb").write(t.encode("utf-8"))
go(sys.argv[1], sys.argv[2], [
 ('str(a.calls or 60 + 2 * len(T["judge_rows"]))', 'str(a.calls or 120)'),
 ('T["parts"][-1]["part"])) if a.sitting else ""', 'T["parts"][-1]["part"])) if a.sitting and T["sittings"] > 1 else ""'),
 ('"READ §3 only", "Matthew\'s witness rules"', '"READ §3 only, after your own divisions of all parts are saved", "Matthew\'s witness rules"')])
go(sys.argv[3], sys.argv[4], [
 ('usage: split_confirm_todo.py PACKET 1-5 6-10 11-15"""', 'usage: split_confirm_todo.py PACKET 1-5 6-10 11-15, or PACKET --first 5 30-33 where earlier packets had sittings 1 to 4"""'),
 ('D = Path(sys.argv[1]);', 'K0 = 1\nif "--first" in sys.argv: i = sys.argv.index("--first"); K0 = int(sys.argv[i + 1]); del sys.argv[i:i + 2]\nD = Path(sys.argv[1]);'),
 ('enumerate(S, 1)', 'enumerate(S, K0)')])
