import json, re, sys
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
mode = sys.argv[1]
if mode == "xparse":
    want = set(sys.argv[2:])
    with open(SP + r"\Rev\review\extracts\W2_word_study.v1.jsonl", encoding="utf-8") as f:
        for ln in f:
            o = json.loads(ln)
            if o.get("id") in want:
                pc, pd = o.get("parse_code", {}), o.get("parse_decoded", {})
                print(o["id"], o["token"], "| code", pc.get("value"), pc.get("tier"), pc.get("src"),
                      "| decoded", json.dumps(pd.get("value"), ensure_ascii=False)[:230], pd.get("tier"), pd.get("src"),
                      "| strongs", (o.get("strongs") or {}).get("value"), (o.get("strongs") or {}).get("tier"),
                      "| alt", json.dumps(o.get("alternative_parses"), ensure_ascii=False)[:200] if o.get("alternative_parses") else None,
                      "| twin", json.dumps(o.get("twin"), ensure_ascii=False)[:160])
elif mode == "bind":
    # bind <T1B|T3B|FXB> <regex...>
    p = {"T1B": (r"\Rev\phase0_landed\T1B\t1_ruling_t1b.json", "writer_brief_rules"),
         "T3B": (r"\Rev\phase0_landed\T3B\t3_ruling_t3b.json", "writer_brief_bindings"),
         "FXB": (r"\Rev\phase0_landed\FXB\fx_ruling_fxb.json", "writer_brief_bindings")}[sys.argv[2]]
    v = json.load(open(SP + p[0], encoding="utf-8"))[p[1]]
    items = v if isinstance(v, list) else list(v.items())
    print(sys.argv[2], p[1], type(v).__name__, len(items))
    for i, it in enumerate(items):
        s = json.dumps(it, ensure_ascii=False)
        if any(re.search(rx, s, re.I) for rx in sys.argv[3:]):
            print(i, s[:1500])
