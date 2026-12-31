import json, re, sys
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
mode = sys.argv[1]
if mode == "strat":
    for i, ln in enumerate(open(SP + r"\Rev\book_strategy_Rev.md", encoding="utf-8").read().split("\n"), 1):
        if any(re.search(p, ln) for p in sys.argv[2:]):
            print(i, ln[:700])
elif mode == "dev":
    dv = json.load(open(SP + r"\Rev\rev_device_inventory.json", encoding="utf-8"))
    c = dv["citation_sweep_constants"]
    for k in sys.argv[2:]:
        v = c.get(k)
        print(k, json.dumps(v, ensure_ascii=False)[:600])
    print("PAIR keys", [k for k in c if k.endswith("_PAIRS")])
elif mode == "words":
    # words <witness> <ref> : numbered words
    f = {"rp": "Rev_rp.txt", "sbl": "Rev_sbl.txt"}[sys.argv[2]]
    for ln in open(SP + "\\Rev\\" + f, encoding="utf-8", newline="").read().split("\n"):
        if "\t" in ln and ln.split("\t", 1)[0] in sys.argv[3:]:
            k, v = ln.split("\t", 1)
            print(k, " ".join("%d:%s" % (i, w) for i, w in enumerate(v.split())))
elif mode == "xprobe":
    n = 0; kinds = {}
    with open(SP + r"\Rev\review\extracts\W2_word_study.v1.jsonl", encoding="utf-8") as f:
        for ln in f:
            n += 1
            o = json.loads(ln)
            sig = tuple(sorted(o.keys()))[:40]
            if sig not in kinds:
                kinds[sig] = 0
                print("LINE", n, "keys", list(o.keys())[:40])
                print("   ", json.dumps(o, ensure_ascii=False)[:700])
            kinds[sig] += 1
    print("lines", n, "kinds", list(kinds.values()))
elif mode == "xtok":
    want = set(sys.argv[2:])
    with open(SP + r"\Rev\review\extracts\W2_word_study.v1.jsonl", encoding="utf-8") as f:
        for ln in f:
            o = json.loads(ln)
            i = o.get("id") or o.get("word_id") or o.get("row_id") or ""
            if i in want:
                small = {k: v for k, v in o.items() if not isinstance(v, (dict, list)) or len(json.dumps(v)) < 300}
                print(json.dumps(small, ensure_ascii=False)[:900])
