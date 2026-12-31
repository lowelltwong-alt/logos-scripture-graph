import json, os, sys
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
OUT = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_PB_W10"
mode = sys.argv[1]
for lane in sys.argv[2:]:
    d = json.load(open(os.path.join(SP, "Rev", "review", "landed", "lens_%s_W10.json" % lane), encoding="utf-8"))
    if mode == "shape":
        print("==", lane)
        for k, v in d.items():
            if k in ("findings", "rows_checked"):
                print(k, len(json.dumps(v, ensure_ascii=False)), "keys0", list(v[0].keys()))
                if k == "rows_checked":
                    for kk, vv in v[0].items():
                        s = json.dumps(vv, ensure_ascii=False)
                        print("   ", kk, len(s), s[:300])
            else:
                s = json.dumps(v, ensure_ascii=False)
                print(k, len(s))
    elif mode == "findings":
        print("==", lane)
        for f in d["findings"]:
            print(json.dumps(f, ensure_ascii=False))
            print()
    elif mode == "rest":
        print("==", lane)
        for k in ("target_answers", "end_review", "summary", "unresolved_uncertainty", "greek_collation", "model_ordered"):
            if k in d:
                print("--", k)
                print(json.dumps(d[k], ensure_ascii=False))
    elif mode == "rows":
        print("==", lane)
        for r in d["rows_checked"]:
            print(json.dumps(r, ensure_ascii=False))
            print()
