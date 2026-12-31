"""Layer lookups through the part's word-study extract (compact output)."""
import json, re, sys
sys.dont_write_bytecode = True
SP = "C:/wt/logos-t423-m8-fable/.ai/scratch/multi_model_bible_chunking/M8_fable/sp_durable"
W = "C:/Users/lowel/AppData/Local/Temp/claude/s/436798171448/scratchpad/rev_r/lane_L2O_W5/work"
sys.path.insert(0, SP + "/Rev/tools")
import rev_lib as R
words, lem = {}, {}
with open(SP + "/Rev/review/extracts/W5_word_study.v1.jsonl", encoding="utf-8") as f:
    next(f)
    for l in f:
        o = json.loads(l)
        (words if "id" in o else lem)[o.get("id", o.get("key"))] = o
def dec(o):
    d = o.get("parse_decoded") or {}
    v = d.get("value")
    return v if isinstance(v, dict) else {}
def short(o):
    d = dec(o)
    return "%s %s [%s|%s] %s/%s lem=%s %s" % (o["id"], o["token"], (o.get("parse_code") or {}).get("value"),
        " ".join(str(x) for x in d.values())[:90], (o.get("parse_code") or {}).get("tier"), (o.get("parse_decoded") or {}).get("tier"),
        (o.get("lemma") or {}).get("value"), ",".join(o["lexeme_keys"] + ["?" + x for x in o.get("contested_keys", [])]))
def sk(s):
    return " ".join(R.skeleton(s).split())
mode = sys.argv[1]
if mode == "tok":
    for spec in sys.argv[2:]:
        ref, idxs = spec.split(":")
        for w in ("rp", "sbl"):
            for i in idxs.split(","):
                o = words.get("%s:Rev.%s:%s" % (w, ref, i))
                if o:
                    print(short(o), "" if w == "sbl" else "tw=" + str((o.get("twin") or {}).get("value")))
elif mode == "verse":
    for ref in sys.argv[2:]:
        for w in ("rp", "sbl"):
            vs = sorted((o for o in words.values() if o["ref"] == "Rev." + ref and o["witness"] == w), key=lambda o: o["index"])
            print(w, ref, " ".join("%d=%s{%s}" % (o["index"], o["token"], (o.get("parse_code") or {}).get("value")) for o in vs))
elif mode == "dis":
    n = same = 0
    tv = []
    for o in words.values():
        if o["witness"] != "rp" or not (o.get("twin") or {}).get("value"):
            continue
        t = words.get(o["twin"]["value"])
        if not t:
            continue
        n += 1
        if sk(o["token"]) != sk(t["token"]):
            continue
        same += 1
        a, b = dec(o), dec(t)
        df = [x for x in ("case", "gender", "number", "person", "mood") if a.get(x) and b.get(x) and str(a[x]).lower() != str(b[x]).lower()]
        if df:
            print("DIS", df, short(o), "||", short(t), "ALT", json.dumps(o.get("parse_alternatives") or o.get("parse_alternative") or o.get("alternative_parse"), ensure_ascii=False))
        ks = [x for x in o if x not in ("id", "ref", "witness", "index", "token", "aligned", "edition_word", "strongs", "parse_code", "parse_decoded", "lemma", "lexeme_keys", "twin", "contested_keys")]
        if ks:
            tv.append((o["id"], ks))
    print("twins in extract", n, "identical skeleton", same, "extra-key rows", len(tv), tv[:6])
    vals = {}
    for o in words.values():
        for a, b in dec(o).items():
            vals.setdefault((o["witness"], a), set()).add(str(b))
    for k in sorted(vals):
        print(k, sorted(vals[k])[:14])
elif mode == "lem":
    for key in sys.argv[2:]:
        o = lem.get(key)
        if not o:
            print(key, "NOT IN EXTRACT"); continue
        print("==", key, o["headwords"].get("value"), o["headwords"].get("tier"), o["headwords"].get("src"))
        for lx in ("abbott_smith", "tbesg", "lsj"):
            for e in o["lexicon"].get(lx, []):
                t = re.sub(r"<[^>]+>", " ", e.get("text", "")); t = re.sub(r"\s+", " ", t)
                print("   ", lx, e.get("tier"), e.get("key"), e.get("src"), "|", t[:330 if lx != "lsj" else 160])
        print("    book", {w: o["book_occurrences"][w]["count"] for w in ("rp", "sbl")}, "see_also", o["see_also"]["keys"][:4])
