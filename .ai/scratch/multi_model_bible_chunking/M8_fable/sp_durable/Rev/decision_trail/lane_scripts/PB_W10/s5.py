import json, os
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
p = os.path.join(SP, "Rev", "review", "extracts", "W10_word_study.v1.jsonl")
T = ["rp:Rev.22.1:1", "sbl:Rev.22.1:1", "rp:Rev.21.10:11", "sbl:Rev.21.10:11", "rp:Rev.21.9:24", "rp:Rev.22.6:21", "rp:Rev.22.8:20", "sbl:Rev.22.8:20",
     "rp:Rev.22.6:1", "sbl:Rev.22.6:1", "rp:Rev.22.9:1", "sbl:Rev.22.9:1",
     "rp:Rev.22.14:2", "sbl:Rev.22.14:2", "rp:Rev.22.14:7", "rp:Rev.22.14:19",
     "rp:Rev.21.15:8", "sbl:Rev.21.15:8", "rp:Rev.22.19:29", "sbl:Rev.22.19:29", "rp:Rev.22.19:30", "sbl:Rev.22.19:30",
     "rp:Rev.22.16:0", "rp:Rev.22.18:0", "rp:Rev.22.8:0"]
def short(v, n=160):
    s = json.dumps(v, ensure_ascii=False)
    return s if len(s) <= n else s[:n] + "..."
n = 0; kinds = {}; found = {}; shown = set(); verb22_21 = []
with open(p, encoding="utf-8") as f:
    for line in f:
        line = line.rstrip("\n")
        if not line: continue
        r = json.loads(line); n += 1
        if n == 1:
            print("HEADER keys", list(r.keys())); print("  ", short({k: v for k, v in r.items() if not isinstance(v, (list, dict))}, 500)); continue
        kind = r.get("kind") or r.get("row_type") or r.get("type") or ("lemma" if "lexicon" in r else "word")
        kinds[kind] = kinds.get(kind, 0) + 1
        if kind not in shown:
            shown.add(kind); print("FIRST", kind, list(r.keys()))
        ids = [v for v in r.values() if isinstance(v, str)]
        for t in T:
            if t in ids: found[t] = r
        if "G1166" in ids and "book_occurrences" in r:
            print("G1166 lemma row id-fields", [k for k, v in r.items() if v == "G1166"], "book_occurrences", short(r["book_occurrences"], 900))
        if any(isinstance(v, str) and v.startswith("rp:Rev.22.21:") for v in r.values()):
            verb22_21.append(short(r.get("parse_code"), 30))
print("rows", n, kinds)
for t in T:
    r = found.get(t)
    if r is None: print("MISSING", t); continue
    g = lambda k: (r.get(k) or {}).get("value") if isinstance(r.get(k), dict) else r.get(k)
    print("T", t, g("parse_code"), g("lemma"), r.get("lexeme_keys"), (r.get("strongs") or {}).get("tier"))
print("rp 22:21 parse codes", verb22_21)
