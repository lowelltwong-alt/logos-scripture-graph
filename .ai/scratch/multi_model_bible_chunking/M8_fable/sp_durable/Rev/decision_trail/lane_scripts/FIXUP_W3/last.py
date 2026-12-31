import json, re, hashlib, collections
OUT = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_FIXUP_W3"
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Rev"
raw = open(OUT + r"\fixup_W3_changes.json", encoding="utf-8").read(); d = json.loads(raw)
wit = open(SP + r"\Rev_rp.txt", encoding="utf-8").read().split("\n") + open(SP + r"\Rev_sbl.txt", encoding="utf-8").read().split("\n")
G = "\u0370-\u03ff\u1f00-\u1fff\u2e00-\u2e03\u0300-\u036f\u2019\u02bc"
runs = re.findall("[%s]+(?:[ ,.;\u00b7\u0387]+[%s]+)*" % (G, G), raw)
print("greek runs", len(runs), "bad", [q for q in set(runs) if not any(q in l for l in wit)], "placeholders", raw.count("@"))
print(collections.Counter(o for c in d["changes"] for o in [c["order"]] + c.get("also_orders", [])), "blocked", len(d["blocked"]), d["id_map"])
rows = open(OUT + r"\fixup_W3_rows.jsonl", "rb").read()
print(hashlib.sha256(rows).hexdigest() == d["new_rows_sha256"], rows.endswith(b"\n"), [(r["decision_id"], r["span"], len(r), r["confidence"]) for r in map(json.loads, rows.decode("utf-8").splitlines())])
