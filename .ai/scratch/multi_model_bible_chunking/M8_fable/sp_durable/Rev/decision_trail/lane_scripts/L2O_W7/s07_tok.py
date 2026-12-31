import json, re, sys
P = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Rev\review\extracts\W7_word_study.v1.jsonl"
words = {}; lem = {}
with open(P, encoding="utf-8") as f:
    for i, l in enumerate(f):
        if i == 0: continue
        o = json.loads(l)
        if "id" in o: words[o["id"]] = o
        else: lem[o["key"]] = o
def g(o, k): return (o.get(k) or {}).get("value")
def show(spec):
    """spec: 'rp:14.4:0,1,4' or 'rp:14.4' whole verse"""
    w, r, *ix = spec.split(":"); ix = ix[0].split(",") if ix else None
    out = []
    for i, o in words.items():
        a, b, c = i.split(":")
        if a == w and b == "Rev." + r and (ix is None or c in ix):
            out.append(f"{c}={o['token']}|{g(o,'parse_code')}|{g(o,'lemma')}|{','.join(g(o,'strongs') or [])}")
    print(spec, " ; ".join(out))
if __name__ == "__main__":
    for s in sys.argv[1].split(): show(s)
    for k in (sys.argv[2].split(",") if len(sys.argv) > 2 else []):
        o = lem.get(k)
        if not o: print("LEMMA", k, "NOT IN EXTRACT"); continue
        tb = o["lexicon"]["tbesg"]
        print("LEMMA", k, g(o, "headwords"), o["kind"], "| rp n", o["book_occurrences"]["rp"]["count"], "| TBESG", [re.sub(r"<[^>]+>", " ", json.dumps({a: b for a, b in e.items() if a in ("gloss", "meaning", "text", "line_text")}, ensure_ascii=False))[:230] for e in tb][:2], "| AS keys", [e.get("key") for e in o["lexicon"]["abbott_smith"]])
