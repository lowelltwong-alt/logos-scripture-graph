"""tok.py <ref> [<ref>...] : for each verse ref (Rev.C.V) print every word row of both witnesses, compactly;
with id args (rp:Rev.C.V:N) print those tokens only. Also 'DIS' lists every twin pair in the part whose decoded
case, gender or number differ."""
import json, sys
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
words = {}
with open(SP + r"\Rev\review\extracts\W10_word_study.v1.jsonl", encoding="utf-8") as f:
    for i, line in enumerate(f):
        if i == 0:
            continue
        j = json.loads(line)
        if "id" in j:
            words[j["id"]] = j
def dec(j):
    v = j.get("parse_decoded", {})
    val = v.get("value")
    if isinstance(val, dict):
        val = ",".join("%s=%s" % (k, x) for k, x in val.items() if x not in (None, "", "-"))
    return "%s [%s] tier=%s" % (j.get("parse_code", {}).get("value"), val, v.get("tier"))
def show(i):
    j = words.get(i)
    if not j:
        print(i, "NOT IN EXTRACT")
        return
    tw = j.get("twin")
    print(i, j["token"], "|", dec(j)[:230], "| twin:", json.dumps(tw, ensure_ascii=False)[:120])
args = sys.argv[1:]
for a in args:
    if a == "DIS":
        for i, j in words.items():
            if j["witness"] != "rp":
                continue
            tw = j.get("twin") or {}
            tid = tw.get("id") or tw.get("value")
            if isinstance(tid, dict):
                tid = tid.get("id")
            o = words.get(tid) if isinstance(tid, str) else None
            if not o:
                continue
            a1 = (j.get("parse_decoded", {}).get("value") or {})
            a2 = (o.get("parse_decoded", {}).get("value") or {})
            if isinstance(a1, dict) and isinstance(a2, dict):
                d = [k for k in ("case", "gender", "number") if a1.get(k) and a2.get(k) and str(a1.get(k)).lower() != str(a2.get(k)).lower()]
                if d:
                    print("DIS", i, j["token"], j["parse_code"]["value"], {k: a1.get(k) for k in d}, "<>", tid, o["parse_code"]["value"], {k: a2.get(k) for k in d})
    elif a.count(":") == 2:
        show(a)
    else:
        for w in ("rp", "sbl"):
            n = 0
            while "%s:%s:%d" % (w, a, n) in words:
                show("%s:%s:%d" % (w, a, n))
                n += 1
