import json, sys
W = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_L2O_W8\work"
S = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Rev"
o = json.load(open(W + r"\analyze_out.json", encoding="utf-8"))
def d(x):
    if not x: return None
    v = x.get("decoded") or {}
    return f'{x["id"]} {x["token"]} {x["parse"]} [{x["parse_tier"]}/{x["parse_src"]}] dec={json.dumps(v, ensure_ascii=False)} [{x["dec_tier"]}/{x["dec_src"]}] lem={x["lemma"]} [{x["lemma_tier"]}/{x["lemma_src"]}] keys={x["keys"]} cont={x["contested"]} alt={x["alt"]}'
for x in o["layer"]:
    print(d(x)); tp = x.get("twin_parse")
    if tp: print("   TWIN", d(tp))
print("word_row_keys", o["word_row_keys"])
print("porn lemma keys", o["lemma_keys_for_porn"])
# extra tokens by id
want = sys.argv[1:]
f = open(S + r"\review\extracts\W8_word_study.v1.jsonl", encoding="utf-8"); f.readline()
for line in f:
    r = json.loads(line)
    if r.get("ref") in want and r.get("token", "").startswith(("δεύτερον", "ἡμῶν", "Ἀμήν")):
        print("EXTRA", r["id"], r["token"], (r.get("parse_code") or {}).get("value"), json.dumps((r.get("parse_decoded") or {}).get("value"), ensure_ascii=False), (r.get("parse_code") or {}).get("tier"), (r.get("parse_code") or {}).get("src"), (r.get("parse_decoded") or {}).get("src"))
