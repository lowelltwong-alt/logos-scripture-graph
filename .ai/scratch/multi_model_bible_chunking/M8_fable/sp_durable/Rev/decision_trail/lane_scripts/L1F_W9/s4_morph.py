import json, re
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
path = SP + r"\Rev\review\extracts\W9_word_study.v1.jsonl"
want = {"Rev.19.11": None, "Rev.19.15": None, "Rev.19.16": None, "Rev.20.6": None, "Rev.20.7": None, "Rev.21.3": None}
first = True
with open(path, encoding="utf-8") as fh:
    for i, l in enumerate(fh):
        if i == 0: continue
        r = json.loads(l)
        if r.get("witness") != "rp" or r.get("ref") not in want: continue
        if first:
            print(json.dumps(r, ensure_ascii=False)[:900]); first = False
        pc = r.get("parse_code"); pd = r.get("parse_decoded")
        s = json.dumps(pc, ensure_ascii=False) + " " + json.dumps(pd, ensure_ascii=False)
        if re.search(r"V-|erb", s):
            print(r["id"], r["token"].encode("unicode_escape").decode(), "|", s[:260])
