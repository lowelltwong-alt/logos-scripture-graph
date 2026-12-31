import json, re, sys
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
OUT = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_L2_W7"
rows = [json.loads(l) for l in open(OUT + r"\work\W7_rows.jsonl", encoding="utf-8").read().split("\n") if l.strip()]
with open(OUT + r"\work\rows_pretty.txt", "w", encoding="utf-8", newline="\n") as f:
    for r in rows:
        f.write("=== %s %s %s %s\n" % (r["decision_id"], r["span"], r["unit_type"], r["confidence"]))
        for k in ("parent_collection", "literature_type_guess", "boundary_rationale", "strongest_rejected_alternative", "device_notes"):
            f.write("[%s] %s\n" % (k, r[k]))
        f.write("[refs] %s\n" % json.dumps(r["boundary_evidence_refs"], ensure_ascii=False))
        f.write("[signals] %s\n" % json.dumps(r["observed_substrate_signals"], ensure_ascii=False))
        f.write("[other] %s\n" % json.dumps({k: r[k] for k in ("book", "model_id", "chunk_index_in_book", "strong_or_hebrew_tags_used", "wj_or_red_letter_considered", "frontier_flag_considered", "non_authorizing", "review_status", "writer_part", "writer_decision_id", "writer_attempt_id", "language")}, ensure_ascii=False))
print("== rev_lib defs")
for l in open(SP + r"\Rev\tools\rev_lib.py", encoding="utf-8").read().split("\n"):
    if re.match(r"(def |class |[A-Z_]+ = )", l): print(l[:150])
pm = json.load(open(SP + r"\Rev\pmarks_Rev.json", encoding="utf-8"))
print("== pmarks keys", {k: (type(v).__name__, len(v) if hasattr(v, "__len__") else v) for k, v in pm.items()})
def show(v, depth=0):
    if isinstance(v, dict):
        for k, x in v.items():
            if isinstance(x, (dict, list)) and depth < 1:
                print("  " * depth, k, ":"); show(x, depth + 1)
            else:
                s = json.dumps(x, ensure_ascii=False)
                hits = re.findall(r'Rev\.1[456]\.\d+[^"\]},]*', s)
                print("  " * depth, k, "len", len(s), "W7:", hits[:80] if len(s) > 300 else s)
    elif isinstance(v, list):
        s = json.dumps(v, ensure_ascii=False)
        print("  " * depth, "list", len(v), "W7 items:", [x for x in v if re.search(r"Rev\.1[456]\.", json.dumps(x))][:80] if len(s) > 300 else s)
show(pm)
dep = json.load(open(SP + r"\Rev\rev_web_departures.v1.json", encoding="utf-8"))
print("== departures"); print(json.dumps(dep, ensure_ascii=False)[:5500])
print("== extract")
n = 0; kinds = {}
with open(SP + r"\Rev\review\extracts\W7_word_study.v1.jsonl", encoding="utf-8") as f:
    for line in f:
        o = json.loads(line); n += 1
        if n == 1:
            print("header keys", list(o.keys())); print(json.dumps(o, ensure_ascii=False)[:1500]); continue
        kind = o.get("kind") or o.get("row_type") or ("word" if "id" in o else "lemma")
        if kind not in kinds:
            kinds[kind] = 0
            print("SAMPLE", kind, {k: (json.dumps(v, ensure_ascii=False)[:260]) for k, v in o.items()})
        kinds[kind] += 1
print(n, kinds)
