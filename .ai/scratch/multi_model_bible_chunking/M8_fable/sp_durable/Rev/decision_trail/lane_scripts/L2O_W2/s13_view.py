import json, sys
D = json.load(open(r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_L2O_W2\lens_L2O_W2.json", encoding="utf-8"))
o = []
for f in D["findings"]:
    o.append(f["id"] + " " + f["row_id"] + " " + f["kind"] + "/" + f["tier"])
    for e in f["evidence"]: o.append("   - " + e)
    if f["id"] == "L2O-W2-015": o.append("   NEW[3] " + f["exact_correction"]["new"][3])
for r in D["rows_checked"]:
    o.append("## " + r["row_id"])
    for c in r["checks"]:
        if c["step"][0] in "2458": o.append("  [%s] %s" % (c["step"][:1], c["result"]))
    for x in r["layer_recheck"]: o.append("    LR %s | %s | %s | %s | %s" % (x["claim"]["text"][:90], x["tokens"], [(y["row"], y["tier"], y["src"]) if "lexicon" not in y["field"] else (y["row"], y["field"][-30:], y["tier"]) for y in x["layer_rows"]][:8], x["verdict"], x["finding_id"]))
for e in D["end_review"]: o.append("ER " + e["row_id"] + " " + e["what"])
for e in D["target_answers"][0]["evidence"]: o.append("TA " + e)
open(r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_L2O_W2\work\view_d.txt", "w", encoding="utf-8", newline="\n").write("\n".join(o) + "\n")
