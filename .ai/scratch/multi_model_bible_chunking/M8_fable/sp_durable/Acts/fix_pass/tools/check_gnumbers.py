"""Every Strong's number a row cites, tested against the word layer (Acts/lexical/acts_words.v1.jsonl, the RP and SBLGNT words with their REPORTED numbers). Read-only.
For each sentence of each text field that cites G-numbers:
  AT     each number must stand, in RP or SBLGNT, at a verse the sentence names (C:V, C:V-V, C:V-C:V); a sentence that names no verse is tested against the row's span;
  COUNT  where the sentence says how often the number stands in RP's Acts ("once", "only here", "twice", "N times", "N places", "in N verses"), the claim is set beside RP's
         count of verses and of words that hold it, and reported; a mismatch is flagged when the sentence names one number only, otherwise listed for reading.
A hit is a candidate, not a finding: the sentence may cite a number for another book or for a lexicon. Prints counts and the first hits; writes all to OUT.json.
usage: check_gnumbers.py ROWS.jsonl WORDS.jsonl OUT.json"""
import collections, json, re, sys
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8")
rows = [json.loads(l) for l in Path(sys.argv[1]).read_text(encoding="utf-8").split("\n") if l]
at = collections.defaultdict(set); verses = collections.defaultdict(set); words = collections.Counter(); order = []
for l in open(sys.argv[2], encoding="utf-8"):
    w = json.loads(l); v = tuple(int(x) for x in w["ref"].split(".")[1:])
    if w["witness"] == "rp" and (not order or order[-1] != v): order.append(v)
    for g in (w.get("strongs") or {}).get("value") or []:
        g = re.sub(r"^G0*", "G", g); at[v].add((g, w["witness"]))
        if w["witness"] == "rp": verses[g].add(v); words[g] += 1
ix = {v: i for i, v in enumerate(order)}
def refs(s, span):
    o = set()
    for m in re.finditer(r"(?<![\d:.G])(\d{1,2}):(\d{1,2})(?:\s*[-–]\s*(?:(\d{1,2}):)?(\d{1,2}))?(?![\d:])", s):
        a = (int(m[1]), int(m[2])); b = ((int(m[3]) if m[3] else a[0]), int(m[4])) if m[4] else a
        if a in ix and b in ix and ix[a] <= ix[b] and ix[b] - ix[a] < 200: o |= set(order[ix[a]:ix[b] + 1])
    return o
NUM = {"once": 1, "only here": 1, "only once": 1, "one": 1, "eleven": 11, "twelve": 12, "twice": 2, "two": 2, "three": 3, "four": 4, "five": 5, "six": 6, "seven": 7, "eight": 8, "nine": 9, "ten": 10}
W_ = r"(once|twice|only here|\d+|one|two|three|four|five|six|seven|eight|nine|ten|eleven|twelve)"
CNT = re.compile(r"(?<![\d:–-])(?:\b(?:occurs|stands|is found|found|used|appears|comes)\s+" + W_ + r"(?:\s+times?)?\b|\b(?:of\s+)?its\s+" + W_ + r"\s+(?:places|uses|occurrences)\b|\b" + W_ + r"\s+(?:times|places|uses|occurrences)\s+in\s+(?:RP|both|Acts)|\b(only here|this one place|its one place|its only place)\b)(?![\d:])", re.I)
def scoped(s, g, c, span):
    """True when the claim c does not match: the whole of RP's Acts by default; the chapter of the first verse named with "in this chapter"; None (to be read) for a speech or "in a row"."""
    if re.search(r"in (?:the|this|his|her) speech|in a row|in this (?:row|unit|passage|scene)", s): return None
    if "in this chapter" in s:
        R = sorted(refs(s, span) or span); ch = R[0][0] if R else None
        return c != len({v for v in verses[g] if v[0] == ch})
    return c not in (len(verses[g]), words[g])
def texts(x, path=""):
    if isinstance(x, str): yield path, x
    elif isinstance(x, list):
        for i, y in enumerate(x): yield from texts(y, "%s[%d]" % (path, i))
    elif isinstance(x, dict):
        for k, y in x.items(): yield from texts(y, "%s.%s" % (path, k) if path else k)
# GLOSS: in the same sentence as the number there must be a stem of one of its glosses (acts_lemmas.v1.jsonl, every "gloss" value) or a quoted Greek word that carries it.
LEM = Path(sys.argv[2]).with_name("acts_lemmas.v1.jsonl"); GL = {}
for l in open(LEM, encoding="utf-8"):
    e = json.loads(l); k = re.sub(r"^G0*", "G", e.get("key", ""))
    GL[k] = sorted({w[:5].lower() for g in re.findall(r'"gloss":\s*"([^"]*)"', l) for w in re.findall(r"[A-Za-z]{3,}", g) if w.lower() not in ("the", "and", "for", "with", "from", "that", "one", "who", "make", "made", "have", "been", "being", "into", "upon", "out")})
tok = collections.defaultdict(set)
for l in open(sys.argv[2], encoding="utf-8"):
    w = json.loads(l)
    for g in (w.get("strongs") or {}).get("value") or []: tok[re.sub(r"^G0*", "G", g)].add(re.sub(r"[^\w]", "", w["token"]).lower())
def gloss_miss(s, g):
    for m in re.finditer(r"\bG0*%s\b" % g[1:], s):
        win = s; low = win.lower()  # the whole sentence
        if any(st in low for st in GL.get(g, [])): return False
        if any(re.sub(r"[^\w]", "", q).lower() in tok[g] for q in re.findall(r"[\u0370-\u03ff\u1f00-\u1fff]+", win)): return False
    return bool(GL.get(g))
hits, counts, n, glossm = [], [], 0, []
for r in rows:
    a, b = (tuple(int(x) for x in s.split(".")[1:]) for s in r["span"].split("-")); span = set(order[ix[a]:ix[b] + 1])
    for f, t in texts({k: v for k, v in r.items() if k not in ("decision_id", "span", "provenance")}):
        for s in re.split(r"(?<=[.;!?])\s+(?=[A-Z«(\[])", t):
            gs = sorted(set(re.sub(r"^G0*", "G", g) for g in re.findall(r"\bG\d{2,5}\b", s)))
            if not gs: continue
            n += len(gs); R = refs(s, span) or span; named = bool(refs(s, span))
            for g in gs:
                if gloss_miss(s, g) and not re.fullmatch(r"\s*G\d+\s*", s): glossm.append({"row": r["decision_id"], "field": f, "g": g, "glosses": GL.get(g, [])[:6], "sentence": s[:400]})
                if not any((g, wt) in at[v] for v in R for wt in ("rp", "sbl")):
                    hits.append({"row": r["decision_id"], "field": f, "g": g, "verses_named": named, "rp_verses_with_it": len(verses[g]), "sentence": s[:400]})
            for m in CNT.finditer(s):
                k = next(x for x in m.groups() if x).lower(); k = {"this one place": "once", "its one place": "once", "its only place": "once"}.get(k, k); c = NUM.get(k, int(k) if k.isdigit() else None)
                if c is None or c > 400: continue
                counts.append({"row": r["decision_id"], "field": f, "claim": m[0], "numbers": gs, "rp_verses": {g: len(verses[g]) for g in gs}, "rp_words": {g: words[g] for g in gs},
                               "flag": len(gs) == 1 and scoped(s, gs[0], c, span), "sentence": s[:400]})
Path(sys.argv[3]).write_text(json.dumps({"cited": n, "not_at_the_verses": hits, "count_claims": counts, "gloss_not_near": glossm}, ensure_ascii=False, indent=1) + "\n", encoding="utf-8", newline="\n")
print(json.dumps({"numbers_cited": n, "not_at_the_verses": len(hits), "with_a_verse_named": sum(h["verses_named"] for h in hits), "count_claims": len(counts), "count_flags": sum(c["flag"] is True for c in counts), "count_to_read": sum(c["flag"] is None for c in counts), "gloss_not_near": len(glossm)}))
for h in hits[:25]: print("AT", h["row"][-3:], h["field"][:28], h["g"], "named" if h["verses_named"] else "span", "|", h["sentence"][:170])
for c in [c for c in counts if c["flag"] is not False][:25]: print("COUNT", c["row"][-3:], c["claim"], c["rp_verses"], c["rp_words"], "|", c["sentence"][:150])
for x in glossm[:40]: print("GLOSS", x["row"][-3:], x["g"], x["glosses"][:4], "|", x["sentence"][:150])
