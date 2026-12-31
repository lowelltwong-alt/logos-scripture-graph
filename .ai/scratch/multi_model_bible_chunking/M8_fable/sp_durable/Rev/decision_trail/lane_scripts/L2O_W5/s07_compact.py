"""Compact parse view: finite verbs, participles, nominatives, first/second-person pronouns, and named tokens."""
import json, re, sys
SP = "C:/wt/logos-t423-m8-fable/.ai/scratch/multi_model_bible_chunking/M8_fable/sp_durable"
words = {}
with open(SP + "/Rev/review/extracts/W5_word_study.v1.jsonl", encoding="utf-8") as f:
    next(f)
    for l in f:
        o = json.loads(l)
        if "id" in o:
            words[o["id"]] = o
for ref in sys.argv[1:]:
    for w in ("rp", "sbl"):
        vs = sorted((o for o in words.values() if o["ref"] == "Rev." + ref and o["witness"] == w), key=lambda o: o["index"])
        out = []
        for o in vs:
            d = (o.get("parse_decoded") or {}).get("value") or {}
            c = (o.get("parse_code") or {}).get("value") or ""
            s = " ".join(str(x) for x in d.values()).lower()
            if c.startswith("V") or ("nominative" in s and "article" not in s) or re.match(r"P-[12]", c) or re.match(r"RP ----.S--", c) or re.search("\u03bf\u03c5\u03c4\u03bf|\u1f41\u03c3\u03ac\u03ba|\u1f45\u03c4\u03b1\u03bd|\u039f\u1f57\u03c4\u03bf", o["token"]):
                out.append("%d=%s{%s}" % (o["index"], o["token"], c.replace("--------", "")))
        print(w, ref, " ".join(out))
