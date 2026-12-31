"""The hard decisions of Matthew on a given rows file, as the campaign's own check finds them. usage, from SP: want.py ROWS OUT.json"""
import collections, json, re, sys
from pathlib import Path
sys.path.insert(0, "campaign/decision_index")
import check_minimum_trail as C  # noqa: E402
G = C.G; m8 = Path("..").resolve(); tree = G.Tree(m8); bk = G.Book(tree, "Matt", final="sp_durable/" + sys.argv[1], lean=True); rk, _ = bk.rows(); rd = G.rank(bk, rk); want = C.hard(rk, True, rd)
Path(sys.argv[2]).write_bytes((json.dumps(want, ensure_ascii=False, indent=1) + "\n").encode("utf-8")); print("rows", len(rk), "hard", len(want), "gaps", rd.gaps[:4])
c = collections.Counter(re.sub(r"\d+[:.]\d+[^ ]*|M8-Matt-\d+", "#", w)[:110] for v in want.values() for w in v)
for x, n in c.most_common(25): print(n, x)
print("sets of reasons:", collections.Counter(len(v) for v in want.values()).most_common(6))
