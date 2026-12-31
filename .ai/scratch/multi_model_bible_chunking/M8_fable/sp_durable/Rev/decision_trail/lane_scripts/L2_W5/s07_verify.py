import json, hashlib
OUT = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_L2_W5"
raw = open(OUT + r"\lens_L2_W5.json", "rb").read()
d = json.loads(raw.decode("utf-8"))
print("sha256", hashlib.sha256(raw).hexdigest(), "bytes", len(raw), "CR", raw.count(b"\r"))
print("keys", list(d.keys()))
print("rows_reviewed", len(d["rows_reviewed"]), "rows_checked", len(d["rows_checked"]), "checks/row", sorted(set(len(r["checks"]) for r in d["rows_checked"])), "layer recs", sum(len(r["layer_recheck"]) for r in d["rows_checked"]))
print("summary", d["summary"], "greek", d["greek_collation"]["strings_checked"], d["greek_collation"]["all_found"], "end_review", len(d["end_review"]))
for f in d["findings"]:
    ec = f["exact_correction"]
    print(f["id"], f["row_id"], f["field"], f["kind"], f["tier"], "corr" if ec else "null", ("reason" in "".join(f.keys())) )
    if ec: print("   OLD:", ec["old"][:230]); print("   NEW:", ec["new"][:420])
r7 = [r for r in d["rows_checked"] if r["row_id"] == "W5-007"][0]
print("W5-007 step5:", r7["checks"][4]["result"])
print("W5-007 step2:", r7["checks"][1]["result"][:700])
print("items lines", sum(1 for _ in open(OUT + r"\work\items.jsonl", encoding="utf-8")), open(OUT + r"\work\cursor.json").read().strip())
print("end_review[2]:", json.dumps(d["end_review"][2], ensure_ascii=False)[:500])
