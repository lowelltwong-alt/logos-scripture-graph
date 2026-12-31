"""Append one saved unit file to items.jsonl and overwrite cursor.json.
usage: s02_save.py <unit name without .json> <next cursor>"""
import json, os, sys
WORK = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_p0\lane_WBQ2\work"
name, nxt = sys.argv[1], sys.argv[2]
with open(os.path.join(WORK, name + ".json"), "r", encoding="utf-8") as f:
    rec = json.load(f)
rec["unit"] = name
rec["reviewer_id"] = "WBQ2"
rec["execution_id"] = "rev_review_wbq2_a1#e1"
rec["accepted"] = False
items = os.path.join(WORK, "items.jsonl")
done = []
try:
    with open(items, "r", encoding="utf-8") as f:
        done = [json.loads(l)["unit"] for l in f if l.strip()]
except FileNotFoundError:
    pass
if name in done:
    print("already saved", name)
else:
    with open(items, "a", encoding="utf-8", newline="\n") as f:
        f.write(json.dumps(rec, ensure_ascii=False) + "\n")
    done.append(name)
with open(os.path.join(WORK, "cursor.json"), "w", encoding="utf-8", newline="\n") as f:
    json.dump({"next": nxt, "saved": len(done)}, f)
print("saved", len(done), "next", nxt)
