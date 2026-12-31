"""occ_test.py: for every occurrence statement that quotes Greek, find the phrase (a) with accents, marks and case removed and (b) in any grammatical form (same dictionary words in the same order), in both editions, and list verses the sentence does not name."""
import json, re, unicodedata
from collections import defaultdict
from pathlib import Path
H = Path(__file__).parent; f = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Rev\lexical\rev_words.v1.jsonl"
def bare(s): return re.sub(r"[^\u03b1-\u03c9]", "", "".join(c for c in unicodedata.normalize("NFD", s.lower()) if not unicodedata.combining(c)).replace("ς", "σ"))
W = {"rp": defaultdict(list), "sbl": defaultdict(list)}
for l in open(f, encoding="utf-8"):
    d = json.loads(l); b = bare(d["token"])
    if b: W[d["witness"]][d["ref"][4:].replace(".", ":")].append((b, frozenset(d.get("lexeme_keys") or [b])))
def runs(seq, col, w):
    n = len(seq); out = []
    for v, t in W[w].items():
        x = [y[col] for y in t]
        for i in range(len(x) - n + 1):
            if all((a == b) if col == 0 else bool(a & b) for a, b in zip(seq, x[i:i + n])): out.append(v); break
    return out
C = json.load(open(H / "occ_claims.json", encoding="utf-8")); K = []; none = 0
for n, (rid, span, fld, cue, gk, refs, s) in enumerate(C):
    named = set()
    for q in re.findall(r"\b(\d{1,2}):(\d{1,2})(?:-(?:(\d{1,2}):)?(\d{1,2}))?", s):
        c, a = int(q[0]), int(q[1]); named.add("%d:%d" % (c, a))
        if q[3] and (not q[2] or int(q[2]) == c): named |= {"%d:%d" % (c, i) for i in range(a, int(q[3]) + 1)}
    named |= {"%s:%s" % (a, b) for a, b in re.findall(r"(?:rp|sbl|web):Rev\.(\d+)\.(\d+)", s)}
    for g in gk:
        t = [bare(x) for x in g.split()]; t = [x for x in t if x]
        if not t: continue
        res = {}
        for w in ("rp", "sbl"):
            ex = runs(t, 0, w); lx = []
            if ex:
                v = ex[0]; x = W[w][v]; i = next(i for i in range(len(x) - len(t) + 1) if [y[0] for y in x[i:i + len(t)]] == t); lx = runs([y[1] for y in x[i:i + len(t)]], 1, w)
            res[w] = (ex, lx)
        ex, lx = res["rp"] if res["rp"][0] else res["sbl"]
        if not ex: none += 1
        new = [v for v in dict.fromkeys(res["rp"][1] + res["sbl"][1]) if v not in named]; K.append([n, rid, span, fld, cue, g, sorted(named), res["rp"][0], res["sbl"][0], new, s])
json.dump(K, open(H / "occ_test.json", "w", encoding="utf-8"), ensure_ascii=False)
bad = [k for k in K if k[9]]; print(len(K), "quotations tested; not found in either edition:", none, "| standing somewhere the sentence does not name:", len(bad), "in", len({k[0] for k in bad}), "statements")
seen = set()
for k in bad:
    if len(k[9]) <= 14 and k[0] not in seen or (len(k[5].split()) > 2): print("%s %s %s [%s] «%s» named %s | also %s\n      %s" % (k[1], k[2][4:], k[3][:14], k[4], k[5], ",".join(k[6]), ",".join(k[9][:14]), k[10][:260])); seen.add(k[0])
