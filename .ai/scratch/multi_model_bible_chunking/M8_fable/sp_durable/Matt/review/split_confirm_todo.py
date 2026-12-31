"""Split the confirm reader's todo.json into sittings, so that no lane reads more text than a reader's sitting did. Create-only. Each sitting's file holds its parts' rows, items and refusals; the table of rows that only changed
position goes to the sitting that holds the last part. The whole todo.json stays the measure: assemble_confirm.py runs on it again with every answer file. usage: split_confirm_todo.py PACKET 1-5 6-10 11-15, or PACKET --first 5 30-33 where earlier packets had sittings 1 to 4"""
import json, sys
from pathlib import Path
K0 = 1
if "--first" in sys.argv: i = sys.argv.index("--first"); K0 = int(sys.argv[i + 1]); del sys.argv[i:i + 2]
D = Path(sys.argv[1]); T = json.loads((D / "todo.json").read_text(encoding="utf-8")); N = [p["part"] for p in T["parts"]]; S = [tuple(map(int, x.split("-"))) for x in sys.argv[2:]]
if [n for a, b in S for n in range(a, b + 1)] != N: sys.exit("REFUSED: the sittings do not cover parts %d-%d once and in order" % (N[0], N[-1]))
for k, (a, b) in enumerate(S, K0):
    ps = [p for p in T["parts"] if a <= p["part"] <= b]; rows = {r for p in ps for r in p["rows"]}; its = {i for p in ps for i in p["items"]}; fs = {f for p in ps for f in p["files"]}
    t = {**T, "sitting": k, "sittings": len(S), "parts": ps, "judge_rows": [r for r in T["judge_rows"] if r in rows], "items": [i for i in T["items"] if i in its], "not_made": [x for x in T["not_made"] if x["n"] in its], "renumbered_rows": T["renumbered_rows"] if b == N[-1] else [], "files": {f: h for f, h in T["files"].items() if f in fs} if isinstance(T["files"], dict) else [f for f in T["files"] if f in fs]}
    with open(D / ("todo_C%d.json" % k), "xb") as fh: fh.write((json.dumps(t, ensure_ascii=False, indent=1) + "\n").encode("utf-8"))
    print("C%d" % k, "parts", a, b, "rows", len(t["judge_rows"]), "items", len(t["items"]), "table", len(t["renumbered_rows"]), "files", len(t["files"]))
