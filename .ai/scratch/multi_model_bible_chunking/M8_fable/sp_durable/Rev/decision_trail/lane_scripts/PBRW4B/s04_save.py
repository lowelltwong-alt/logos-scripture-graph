import json, os, sys
W = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_p0\lane_PBRW4B\work"
batch = json.load(open(os.path.join(W, sys.argv[1]), encoding="utf-8"))
nxt = sys.argv[2]
p = os.path.join(W, "items.jsonl")
old = open(p, encoding="utf-8").read() if os.path.exists(p) else ""
done = set(l and json.loads(l).get("_batch") for l in old.split("\n") if l)
if sys.argv[1] in done:
    print("batch already saved"); sys.exit(0)
with open(p, "a", encoding="utf-8", newline="\n") as f:
    for r in batch:
        r["_batch"] = sys.argv[1]; r["_execution"] = "rev_review_pbr_w4b_a1#e1"
        f.write(json.dumps(r, ensure_ascii=False) + "\n")
n = len([l for l in open(p, encoding="utf-8").read().split("\n") if l])
with open(os.path.join(W, "cursor.json"), "w", encoding="utf-8", newline="\n") as f:
    f.write(json.dumps({"next": nxt, "saved": n}) + "\n")
print("saved", len(batch), "total", n, "next", nxt)
