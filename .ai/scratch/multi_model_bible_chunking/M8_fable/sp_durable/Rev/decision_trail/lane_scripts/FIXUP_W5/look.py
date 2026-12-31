import json, re, sys
W = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_FIXUP_W5\work"
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
rows = [json.loads(l) for l in open(W + r"\landed_W5_rows.jsonl", encoding="utf-8") if l.strip()]
raw = open(W + r"\landed_W5_rows.jsonl", "rb").read()
print("CR bytes", raw.count(b"\r"), "ends LF", raw.endswith(b"\n"))
by = {r["decision_id"]: r for r in rows}
for r in rows:
    print(r["decision_id"], r["writer_decision_id"], r["chunk_index_in_book"], r["span"], r["unit_type"], r["confidence"])
# cross references to other rows by id
for r in rows:
    for f, v in r.items():
        if f in ("decision_id", "writer_decision_id"):
            continue
        s = json.dumps(v, ensure_ascii=False)
        for m in re.finditer(r"W5-\d+", s):
            print("XREF", r["decision_id"], f, s[max(0, m.start()-60):m.end()+60])
for i in ("W5-001", "W5-002", "W5-013"):
    print("=====", json.dumps(by[i], ensure_ascii=False, indent=1))
def verses(p, refs):
    for l in open(p, encoding="utf-8"):
        if l.split("\t")[0] in refs:
            print(l.rstrip("\n"))
for f in ("Rev_rp.txt", "Rev_sbl.txt", "Rev_web_clean.txt"):
    print("--", f)
    verses(SP + "\\Rev\\" + f, {"Rev.8.2", "Rev.8.5", "Rev.8.6", "Rev.8.7", "Rev.8.8"})
# orders' exact spans: occurrence counts
brief = open(SP + r"\Rev\review\landed\ruling_PB_W5.json", encoding="utf-8").read()
for o in json.loads(brief)["fixup_orders"]:
    r = by[o["row_id"]]
    for e in o["exact_spans"]:
        c = {f: json.dumps(r[f], ensure_ascii=False).count(json.dumps(e, ensure_ascii=False)[1:-1]) for f in o["fields"]}
        print(o["id"], o["row_id"], c, e[:50])
