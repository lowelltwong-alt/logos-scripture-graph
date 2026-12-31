"""Claims that a phrase stands only, once, first or so many times, tested once more with the article and small particles left out AND the words in any order: every verse where all content words of the quoted run stand within a short window.
Prints only claims whose sentence does not name such a verse. usage: pc_order.py SP_MATT CLAIMS.json"""
import json, re, sys, unicodedata
from pathlib import Path
M, d = Path(sys.argv[1]), json.load(open(sys.argv[2], encoding="utf-8")); SMALL = {"G3588", "G1161", "G2532", "G1063", "G3767", "G5037", "G3303"}
nz = lambda s: re.sub(r"[^α-ω]", "", "".join(c for c in unicodedata.normalize("NFD", s.lower()) if not unicodedata.combining(c)).replace("ς", "σ"))  # noqa: E731
W, form = {"rp": [], "sbl": []}, {}
for l in (M / "lexical/matt_words.v1.jsonl").open(encoding="utf-8"):
    w = json.loads(l); n = nz(w["token"]); s = frozenset(w["lexeme_keys"] or w["strongs"]["value"] or ())
    if n and s: W[w["witness"]].append((":".join(w["ref"].split(".")[1:]), s)); form.setdefault(n, s)
L = {k: [x for x in W[k] if not x[1] <= SMALL] for k in W}; memo = {}
def find(ks):
    if ks in memo: return memo[ks]
    o = {}
    for k in L:
        h = set()
        for i, (v, s) in enumerate(L[k]):
            if not any(s & q for q in ks): continue
            win = [x[1] for x in L[k][i:i + len(ks) + 1]]
            if all(any(s2 & q for s2 in win) for q in ks): h.add(v)
        o[k] = h
    memo[ks] = o; return o
TOT = re.compile(r"\b(only|once|twice|thrice|nowhere|elsewhere|no other|alone|never|first|last|again|(?:two|three|four|five|six|seven|eight|nine|ten|\d+) (?:times|uses|places|verses|occurrences|instances))\b", re.I); n = 0; key = lambda v: tuple(map(int, v.split(":")))  # noqa: E731
for e in d:
    if not TOT.search(e["sentence"]): continue
    named = set(e["refs"].split()) | {"%s:%s" % x for x in re.findall(r"(\d+)\.(\d+)", e["span"])}
    for q in e["runs"]:
        ks = [form.get(nz(x)) for x in re.split(r"[\s,.;·]+", q["greek"])]; ks = [x for x in ks if x and not x <= SMALL]
        if len(ks) < 2 or len(ks) > 6: continue
        known = set((q["rp"]["loose"] or "").split()) | set((q["sbl"]["loose"] or "").split()); r = find(tuple(ks)); new = (r["rp"] | r["sbl"]) - named - known
        if new and len(new) <= 12: n += 1; t = re.sub(r"\((?:MEASURED|EXTRACTED|INFERRED|REPORTED|ASSUMED)[^)]*\)|\b(rp|sbl|web):Matt\.", "", e["sentence"]); print("%s %s | %s | %s | also, in another order: %s" % (e["row"][-3:], e["field"][:12], " ".join(t.split())[:260], q["greek"][:45], " ".join(sorted(new, key=key))))
print(n, "claims to read; phrases tested", len(memo))
