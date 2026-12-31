# PB W7: peek into one pinned JSON file by basename and key path.  usage: s09_peek.py BASENAME [key ...] [--cap N] [--has TEXT]
import json, os, sys

WORK = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_PB_W7\work"
args = sys.argv[1:]
cap, has = 600, None
if "--has" in args:
    has = args[args.index("--has") + 1]
    args = args[:args.index("--has")] + args[args.index("--has") + 2:]
if "--cap" in args:
    cap = int(args[args.index("--cap") + 1])
    args = args[:args.index("--cap")] + args[args.index("--cap") + 2:]
pins = json.load(open(os.path.join(WORK, "pins.json"), encoding="utf-8"))
path = [p["path"] for p in pins if os.path.basename(p["path"]) == args[0]][0]
node = json.load(open(path, encoding="utf-8"))
for k in args[1:]:
    node = node[int(k)] if isinstance(node, list) else node[k]
if isinstance(node, dict):
    print("dict keys:", list(node)[:80])
    if has is not None:
        for k, v in node.items():
            s = json.dumps(v, ensure_ascii=False)
            print("  ", k, "| holds", repr(has), ":", has in s, "| len", len(s))
elif isinstance(node, list):
    print("list len", len(node), "| holds", repr(has), ":", (has in json.dumps(node, ensure_ascii=False)) if has else None)
s = json.dumps(node, ensure_ascii=True)
print(s[:cap])
