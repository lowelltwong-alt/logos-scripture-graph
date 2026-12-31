# Append finished step records (JSON on stdin: {"next":..., "records":[...]}) to items.jsonl; overwrite cursor.json.
import sys, json
W = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_p0\lane_WBN8\work"
data = json.loads(sys.stdin.buffer.read().decode("utf-8"))
recs = data["records"]
with open(W + r"\items.jsonl", "ab") as f:
    for r in recs:
        r.setdefault("execution_id", "rev_review_wbn8_a1#e1")
        f.write((json.dumps(r, ensure_ascii=False) + "\n").encode("utf-8"))
n = sum(1 for _ in open(W + r"\items.jsonl", "rb"))
with open(W + r"\cursor.json", "wb") as f:
    f.write((json.dumps({"next": data["next"], "saved": n}) + "\n").encode("utf-8"))
print("saved", n, "next", data["next"])
