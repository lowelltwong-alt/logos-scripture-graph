import json, collections
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
OUT = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_PB_W6"
out = open(OUT + r"\work\m04.txt", "w", encoding="utf-8", newline="\n")
def P(*a): out.write(" ".join(str(x) for x in a) + "\n")
allv = collections.Counter()
for ln in ("L2", "L2O"):
    d = json.load(open(SP + r"\Rev\review\landed\lens_%s_W6.json" % ln, encoding="utf-8"))
    for rc in d["rows_checked"]:
        lr = rc["layer_recheck"]
        c = collections.Counter(it["verdict"] for it in lr)
        allv.update((ln, v) for v in c.elements())
        P("==", ln, rc["row_id"], len(lr), dict(c))
        for it in lr:
            toks = ",".join(t.replace("Rev.", "") for t in it.get("tokens", []))
            txt = it["claim"]["text"]
            line = "  [%s] %s | %s | %s | fid=%s" % (it["verdict"], it["claim"]["field"][:12], txt[:110], toks[:90], it.get("finding_id"))
            P(line)
            if it["verdict"] != "HOLDS":
                P("     FULL", json.dumps({k: v for k, v in it.items() if k != "claim"}, ensure_ascii=False)[:1500])
P("TOTAL", dict(allv))
out.close(); print("ok")
