import json, sys
OUT = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_L2O_W2"
rows = [json.loads(l) for l in open(OUT + r"\work\W2_rows.jsonl", encoding="utf-8") if l.strip()]
want = sys.argv[1:]
skip = {"book","model_id","chunk_index_in_book","strong_or_hebrew_tags_used","wj_or_red_letter_considered","non_authorizing","review_status","writer_part","writer_decision_id","writer_attempt_id","language"}
for r in rows:
    if r["decision_id"] in want:
        print("=====", r["decision_id"], r["span"])
        for k, v in r.items():
            if k in skip or k in ("decision_id", "span"):
                continue
            if isinstance(v, list):
                print("[%s]" % k)
                for x in v:
                    print("   -", json.dumps(x, ensure_ascii=False))
            else:
                print("[%s] %s" % (k, v))
