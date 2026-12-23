import json,sys
ns=[int(x) for x in sys.argv[1].split(",")]; fs=sys.argv[2].split(",")
for l in open("W4_rows.copy.jsonl",encoding="utf-8"):
    x=json.loads(l)
    if x["chunk_index_in_book"] in ns:
        print("=====",x["decision_id"],x["span"],x["confidence"])
        for f in fs: print("[%s]"%f,x[f])
