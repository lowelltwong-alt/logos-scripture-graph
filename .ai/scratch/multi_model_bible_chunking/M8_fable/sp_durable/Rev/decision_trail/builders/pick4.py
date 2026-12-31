"""pick4.py OLD NEW: of record reader 1's 13 decisions, the four whose entries changed most, counted in words (difflib over the words of
every text value of the entry, old against new). The orchestrator's order of 2026-12-21: at least four go into a later reader's share."""
import difflib, json, re, sys
from pathlib import Path
R1 = ["W1-002", "W1-003", "W1-004", "W2-004", "W2-005", "W2-008", "W3-001", "W3-002", "W3-003", "W4-001", "W4-002", "W4-003", "W4-004"]
def words(e):
    out = []
    def go(v):
        if isinstance(v, str): out.extend(re.findall(r"\S+", v))
        elif isinstance(v, dict): [go(x) for x in v.values()]
        elif isinstance(v, list): [go(x) for x in v]
    go(e); return out
O, N = ({e["decision_id"]: e for e in json.loads(Path(p).read_text(encoding="utf-8"))["entries"]} for p in sys.argv[1:3])
score = {}
for u in R1:
    a, b = words(O[u]), words(N[u]); sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
    score[u] = sum(max(i2 - i1, j2 - j1) for t, i1, i2, j1, j2 in sm.get_opcodes() if t != "equal")
rank = sorted(R1, key=lambda u: (-score[u], u)); print(json.dumps({"changed_words": score, "four": rank[:4]}))
