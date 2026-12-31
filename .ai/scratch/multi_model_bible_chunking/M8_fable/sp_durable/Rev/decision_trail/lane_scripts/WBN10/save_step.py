"""Append one step file's records to items.jsonl and overwrite cursor.json.
usage: save_step.py <step_id> <next_cursor>
The step file is work/step_<step_id>.json : a JSON list of records."""
import json, sys, os
W = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_p0\lane_WBN10\work"
step, nxt = sys.argv[1], sys.argv[2]
recs = json.load(open(os.path.join(W, "step_%s.json" % step), encoding="utf-8"))
items = os.path.join(W, "items.jsonl")
have = []
try:
    with open(items, encoding="utf-8") as f:
        have = [json.loads(l) for l in f if l.strip()]
except FileNotFoundError:
    pass
if any(r.get("step_id") == step for r in have):
    print("already saved", step)
    sys.exit(1)
with open(items, "a", encoding="utf-8", newline="\n") as f:
    for r in recs:
        r = dict(r)
        r["step_id"] = step
        r["reviewer_id"] = "WBN10"
        r["execution_id"] = "rev_review_wbn10_a1#e1"
        f.write(json.dumps(r, ensure_ascii=False) + "\n")
n = len(have) + len(recs)
with open(os.path.join(W, "cursor.json"), "w", encoding="utf-8", newline="\n") as f:
    f.write(json.dumps({"next": nxt, "saved": n}) + "\n")
print("saved", step, "records", len(recs), "total", n, "next", nxt)
