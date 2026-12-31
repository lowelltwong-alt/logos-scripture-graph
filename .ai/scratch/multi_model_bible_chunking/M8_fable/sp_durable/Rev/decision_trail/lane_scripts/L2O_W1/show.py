import json, sys
W = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_L2O_W1\work"
rows = [json.loads(l) for l in open(W + r"\W1_rows_copy.jsonl", encoding="utf-8")]
skip = {"book","model_id","chunk_index_in_book","wj_or_red_letter_considered","frontier_flag_considered","non_authorizing","review_status","writer_part","writer_attempt_id","language"}
for r in rows:
    if r["decision_id"] in sys.argv[1:]:
        print("=====", r["decision_id"])
        for k, v in r.items():
            if k not in skip:
                print("##", k, ":", v if isinstance(v, str) else json.dumps(v, ensure_ascii=False))
