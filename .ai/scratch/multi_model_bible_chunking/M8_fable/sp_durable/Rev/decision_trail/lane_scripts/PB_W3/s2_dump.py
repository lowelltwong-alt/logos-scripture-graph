import json, sys
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
OUT = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_PB_W3\work"
rows = [json.loads(l) for l in open(OUT + r"\W3_rows.jsonl", encoding="utf-8").read().splitlines() if l.strip()]
with open(OUT + r"\dump_rows.txt", "w", encoding="utf-8", newline="\n") as f:
    for r in rows:
        f.write("=" * 20 + " " + r["decision_id"] + " / " + str(r.get("writer_decision_id")) + "\n")
        for k, v in r.items():
            f.write("[%s] %s\n" % (k, v if isinstance(v, str) else json.dumps(v, ensure_ascii=False)))
def shape(v, depth=0):
    if isinstance(v, dict):
        return {k: (shape(x, depth + 1) if depth < 1 else type(x).__name__) for k, x in v.items()}
    if isinstance(v, list):
        return ["len=%d" % len(v), shape(v[0], depth + 1) if v else None]
    return type(v).__name__
for lane in ("L1", "L1F", "L2", "L2O"):
    d = json.load(open(SP + r"\Rev\review\landed\lens_%s_W3.json" % lane, encoding="utf-8"))
    with open(OUT + r"\dump_%s.txt" % lane, "w", encoding="utf-8", newline="\n") as f:
        for k, v in d.items():
            if k == "rows_checked":
                continue
            if k == "findings":
                for x in v:
                    f.write("--FINDING " + json.dumps(x, ensure_ascii=False) + "\n")
            else:
                f.write("[%s] %s\n" % (k, json.dumps(v, ensure_ascii=False)))
        f.write("ROWS_CHECKED SHAPE " + json.dumps(shape(d["rows_checked"]), ensure_ascii=False) + "\n")
        for rc in d["rows_checked"]:
            lr = rc.get("layer_recheck")
            rest = {k: v for k, v in rc.items() if k != "layer_recheck"}
            f.write("--ROWCHECK " + json.dumps(rest, ensure_ascii=False) + "\n")
            if isinstance(lr, list):
                from collections import Counter
                c = Counter(str(x.get("verdict") or x.get("result") or x.get("status")) for x in lr)
                f.write("  layer_recheck n=%d verdicts=%s\n" % (len(lr), dict(c)))
                for x in lr:
                    s = json.dumps(x, ensure_ascii=False)
                    if "CONFLICT" in s:
                        f.write("  --CONFLICT " + s + "\n")
            elif lr is not None:
                f.write("  layer_recheck(nonlist) " + json.dumps(lr, ensure_ascii=False)[:3000] + "\n")
    import os
    print(lane, os.path.getsize(OUT + r"\dump_%s.txt" % lane))
print("rows", os.path.getsize(OUT + r"\dump_rows.txt"))
