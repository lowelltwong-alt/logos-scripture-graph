import json, os, re, sys
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
p = os.path.join(SP, r"Rev\review\extracts\W4_word_study.v1.jsonl")
args = sys.argv[1:]
# usage: tokens (ids like rp:Rev.7.3:2), verse prefixes ending with ':' handled by --verse rp:Rev.7.3, lemma keys via --lemma G4972 [--n 300]
want = set(a for a in args if re.match(r"^(rp|sbl):Rev\.\d+\.\d+:\d+$", a))
verses = set(a for a in args if re.match(r"^(rp|sbl):Rev\.\d+\.\d+$", a))
lem = set(a for a in args if re.match(r"^[GH]\d+[a-zA-Z]?$", a))
N = 260
def val(o, k):
    v = o.get(k)
    if isinstance(v, dict) and "value" in v:
        return v["value"], v.get("tier"), v.get("src")
    return v, None, None
with open(p, encoding="utf-8") as f:
    for i, line in enumerate(f):
        if i == 0 or not line.strip(): continue
        o = json.loads(line)
        oid = o.get("id")
        if isinstance(oid, str) and (oid in want or oid.rsplit(":", 1)[0] in verses):
            pc = val(o, "parse_code"); pd = val(o, "parse_decoded"); lm = val(o, "lemma"); st = val(o, "strongs"); tw = val(o, "twin")
            extra = {k: o[k] for k in o if k not in ("id", "ref", "witness", "index", "token", "aligned", "edition_word", "strongs", "parse_code", "parse_decoded", "lemma", "lexeme_keys", "twin")}
            print(oid, o.get("token"), "| parse", pc[0], pc[1], pc[2], "| dec", json.dumps(pd[0], ensure_ascii=False)[:150], pd[1], pd[2], "| lemma", lm[0], lm[1], "| strongs", st[0], st[1], "| twin", tw[0], "| extra", json.dumps(extra, ensure_ascii=False)[:200] if extra else "")
        elif lem and not (isinstance(oid, str) and re.match(r"^(rp|sbl):", oid)):
            s = [v for v in o.values() if isinstance(v, str)]
            if lem.intersection(s) or (isinstance(o.get("keys"), list) and lem.intersection(o["keys"])):
                print("LEMMAROW", {k: (json.dumps(v, ensure_ascii=False)[:N]) for k, v in o.items()})
