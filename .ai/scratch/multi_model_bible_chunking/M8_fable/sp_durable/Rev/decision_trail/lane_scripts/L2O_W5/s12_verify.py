"""Independent read-back of the deliverable from disk."""
import hashlib, json
OUT = "C:/Users/lowel/AppData/Local/Temp/claude/s/436798171448/scratchpad/rev_r/lane_L2O_W5"
b = open(OUT + "/lens_L2O_W5.json", "rb").read()
d = json.loads(b.decode("utf-8"))
rows = {json.loads(l)["decision_id"]: json.loads(l) for l in open(OUT + "/work/W5_rows.jsonl", encoding="utf-8")}
print("sha", hashlib.sha256(b).hexdigest(), "CR", b.count(b"\r"), "keys", list(d))
print("rows sha ok", d["rows_file"]["sha256"] == "f560e0294099c67ca861ccc10261d06b06870ee8fd87fba24cb07a005d73e115", len(d["rows_reviewed"]), len(d["rows_checked"]))
bad = 0
for f in d["findings"]:
    c, cur = f["exact_correction"], rows[f["row_id"]][f["field"]]
    bad += not ((cur.count(c["old"]) == 1) if isinstance(cur, str) else cur == c["old"])
print("findings", len(d["findings"]), "bad corrections", bad, d["summary"], {k: d["greek_collation"][k] for k in ("strings_checked", "all_found")})
print(sorted(f["id"] for f in d["findings"]) == ["L2O-W5-%03d" % i for i in range(1, 20)], "end_review", len(d["end_review"]), "uncertainty", len(d["unresolved_uncertainty"]))
pins = json.load(open(OUT + "/work/pins.json", encoding="utf-8"))
print("pins", sum(p["match"] for p in pins), "/", len(pins))
it = open(OUT + "/work/items.jsonl", encoding="utf-8").read().splitlines()
print("items", len(it), open(OUT + "/work/cursor.json", encoding="utf-8").read())
