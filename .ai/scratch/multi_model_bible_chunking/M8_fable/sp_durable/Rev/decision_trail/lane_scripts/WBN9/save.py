import sys, json, hashlib
OUT = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_p0\lane_WBN9\work"
raw = sys.stdin.buffer.read().decode("utf-8").replace("\r", "")
d = json.loads(raw)
recs = d["records"]
with open(OUT + r"\items.jsonl", "ab") as f:
    for r in recs:
        r["reviewer_id"] = "WBN9"
        r["execution_id"] = "rev_review_wbn9_a1#e1"
        r["accepted"] = False
        f.write((json.dumps(r, ensure_ascii=False) + "\n").encode("utf-8"))
b = open(OUT + r"\items.jsonl", "rb").read()
n = b.count(b"\n")
with open(OUT + r"\cursor.json", "wb") as f:
    f.write((json.dumps({"next": d["next"], "saved": n}) + "\n").encode("utf-8"))
print("saved", n, "next", d["next"], "items_sha", hashlib.sha256(b).hexdigest()[:12], "CR", b.count(b"\r"))
