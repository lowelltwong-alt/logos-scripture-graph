"""Statements in landed rows that a word stands at certain verses, only there, or a certain number of times, and statements that the two
Greek editions differ or agree, tested against the installed word file (asked for by the M8 orchestrator, 2026-12-21: Matthew and Luke
each had a row whose list of verses missed one).
  key       a Strong's number, or a quoted Greek run; the verses named after it (up to the next key) belong to it
  PLACE     a verse named for the key does not hold it in RP or SBLGNT
  LIST      "only", "nowhere else", or a list after "stands/occurs/recurs at": the verses named are not all of them in the scope
  COUNT     "once", "twice", "N times": no scope the sentence can mean gives that number (tokens or verses)
  EDITIONS  said to differ where the words are the same letter for letter, or said to agree where they differ
  BY HAND   the wording makes such a claim but no key stands in the sentence: a person looks it up
Scope is the whole book when the sentence says so (in Acts, the book, nowhere else); otherwise the book, the row, a range or a
chapter the sentence names. Each hit prints the true places. A person reads every hit: this tool refuses nothing by itself.
usage: check_place_claims.py --words WORDS.jsonl [--brief] ROWS.jsonl [...]   |   --words WORDS.jsonl --selftest"""
import json, re, sys, unicodedata
from collections import Counter, defaultdict
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8")
NUM = dict(zip("two three four five six seven eight nine ten eleven twelve".split(), range(2, 13)))
VR = r"(?<![\d:.])(?:(?:rp|sbl|web):)?(?:[A-Z]\w+\.)?(\d{1,2})[:.](\d{1,3})(?![\d.]*%|\.\d)"
RNG = re.compile(VR + r"(?:\s*(?:-|\u2013|to|through|until)\s*)(?:(?:[A-Z]\w+\.)?(\d{1,2})[:.])?(\d{1,3})(?!\d|:|\.\d)")
KEY = re.compile(r"\b([GH]\d{1,5})\b|«([^«»]+)»|\"([^\"]*[\u0370-\u03ff\u1f00-\u1fff][^\"]*)\"")
CNT = re.compile(r"(?<!at )(?<![:.\d])\b(once|twice|thrice|(\d+|%s) (?:\w+ )?(?:times|occurrences|places|verses|uses))\b" % "|".join(NUM), re.I)
ONLY = re.compile(r"\b(?:only|nowhere else|no other|nowhere)\b", re.I)
PLACEV = re.compile(r"\b(?:stands?|occurs?|recurs?|returns?|appears?|repeat\w*|found|comes?|used|joins?|links?|shared?|again)\b", re.I)
BOOKW = re.compile(r"\b(?:in|across|over|of) (?:all of |the whole of |the rest of )?(?:RP |RP's |SBLGNT |SBLGNT's )?(?:Acts|Matthew(?:'s)?|Luke|Mark|the (?:whole )?book)\b|nowhere else|\bbook-wide\b", re.I)
OUTSIDE = re.compile(r"\bNew Testament\b|\bNT\b|\bOld Testament\b|\bPaul's letters\b")
MARK = re.compile(r"pilcrow|paragraph|critical sign|sign verse|SBLGNT signs?\b|footnote", re.I)
ED = re.compile(r"\bSBLGNT\b|\b(?:both|two) (?:editions|witnesses|texts)\b|\bthe (?:editions|witnesses)\b|\bboth RP and\b", re.I)
DIFF = re.compile(r"\b(?:differs?|differ in|part(?:s|ed)? (?:at|here|company)|disagree\w*|lacks?|omits?|without|adds?|instead of|where RP|against RP|not in SBLGNT)\b", re.I)
SAME = re.compile(r"\b(?:agrees?|the same (?:words|text|reading|wording)|identical\w*|letter for letter|no difference|do not differ|does not differ|not differ|read alike|alike)\b", re.I)


def nz(s): return "".join(c for c in unicodedata.normalize("NFD", s.lower()) if (c.isalpha() and c != "\u02bc") or c == " ").replace("ς", "σ")   # U+02BC, SBLGNT's apostrophe, is a letter to Python
def kk(s): return s[0] + s[1:].lstrip("0")


class Book:
    def __init__(self, path):
        self.at = {w: defaultdict(list) for w in ("rp", "sbl")}; self.txt = {w: defaultdict(list) for w in ("rp", "sbl")}
        for ln in Path(path).read_text(encoding="utf-8").splitlines():
            r = json.loads(ln); v = tuple(map(int, r["ref"].split(".")[-2:])); w = r["witness"]
            t = nz(r["token"]).strip()
            if t: self.txt[w][v].append(t)
            for k in {kk(x) for x in ((r.get("strongs") or {}).get("value") or []) + (r.get("lexeme_keys") or []) if re.fullmatch(r"[GH]\d+\w?", str(x))}: self.at[w][k].append(v)
        self.verses = sorted(set(self.txt["rp"]) | set(self.txt["sbl"])); self.i = {v: n for n, v in enumerate(self.verses)}
        self.run = {w: {v: " %s " % " ".join(x) for v, x in self.txt[w].items()} for w in self.txt}

    def places(self, key, w):
        if re.fullmatch(r"[GH]\d+", key): return sorted(self.at[w].get(kk(key), []))
        n = " %s " % " ".join(nz(key.replace("…", " ")).split())
        return [v for v in self.verses for _ in range(self.run[w].get(v, "").count(n))] if n.strip() else []

    def rel(self, v):
        a, b = self.txt["rp"].get(v, []), self.txt["sbl"].get(v, [])
        return "same letters" if a == b else "absent in SBLGNT" if not b else "absent in RP" if not a else "differ"


def refs(s): return [(int(a), int(b)) for a, b in re.findall(VR, s)]


def scopes(B, sent, row):
    a, b = row; whole = (B.verses[0], B.verses[-1]); out = []
    if BOOKW.search(sent) and not RNG.search(sent): return [("the book", *whole)]
    out += [("the book", *whole), ("the row", a, b), ("up to the row", whole[0], b), ("from the row on", a, whole[1])]
    for m in RNG.finditer(sent):
        x = (int(m[1]), int(m[2])); y = (int(m[3] or m[1]), int(m[4]))
        if x <= y: out.append(("%d:%d-%d:%d" % (*x, *y), x, y))
    for m in re.finditer(r"chapters? (\d+)(?:(?:-| to | and )(\d+))?", sent): out.append((m[0], (int(m[1]), 0), (int(m[2] or m[1]), 999)))
    out += [("%d:%d" % v, v, v) for v in dict.fromkeys(refs(sent)) if v in B.i]
    for c in {a[0], b[0]}: out.append(("chapter %d" % c, (c, 0), (c, 999)))
    return out


def check(B, sent, row):
    """yields (kind, detail) for one sentence; ('ok', ...) for each statement that holds"""
    keys = list(KEY.finditer(sent)); low = CNT.search(sent) or ONLY.search(sent)
    fmt = lambda ps: ", ".join("%d:%d%s" % (*v, "" if n == 1 else " (x%d)" % n) for v, n in list(Counter(ps).items())[:22]) or "nowhere"  # noqa: E731
    if ED.search(sent) and not (keys and CNT.search(sent) and not DIFF.search(sent)):
        vs = [v for v in dict.fromkeys(refs(sent)) if v in B.i]; d, s = bool(DIFF.search(sent)), bool(SAME.search(sent))
        if vs and d != s:
            for v in vs:
                r = B.rel(v)
                if s and r != "same letters": yield "EDITIONS", "said to agree at %d:%d: %s" % (*v, r)
            if d and all(B.rel(v) == "same letters" for v in vs): yield "EDITIONS", "said to differ, but the same letters at %s" % ", ".join("%d:%d" % v for v in vs)
            elif d or all(B.rel(v) == "same letters" for v in vs): yield "ok", "editions"
        elif vs and d and s: yield "BY HAND", "says both agree and differ: %s" % "; ".join("%d:%d %s" % (*v, B.rel(v)) for v in vs)
    if MARK.search(sent) and not re.search(r"\b[GH]\d{2,5}\b", sent): return
    if not keys:
        if low and not OUTSIDE.search(sent) and re.search(r"\b(?:word|name|verb|noun|phrase|formula|title|term|stands?|occurs?|recurs?|appears?|returns?|found|used|names?|named)\b", sent, re.I): yield "BY HAND", "no key in the sentence"
        return
    for i, m in enumerate(keys):
        key = next(x for x in m.groups() if x); num = bool(m[1])
        seg = sent[(0 if i == 0 else m.start()):(keys[i + 1].start() if i + 1 < len(keys) else len(sent))]
        tail = sent[m.end():(keys[i + 1].start() if i + 1 < len(keys) else len(sent))]
        cm, on = CNT.search(seg), ONLY.search(seg)
        named = [v for v in dict.fromkeys(refs(re.sub(r"^\s*\((?:rp|sbl):[^)]*\)", "", tail) if not num else tail)) if v in B.i]
        if not (cm or on or (PLACEV.search(seg) and named)): continue
        if not num and not (cm or on): continue           # a quoted run with a verb is a quotation; only counts and "only" are claims
        if not num and cm and (cm[2] and not re.search("times|occurrences", cm[1]) or not re.search(PLACEV.pattern + r"|\b(?:in|of) (?:RP|Acts|Matthew|the book)\b", seg, re.I)): cm = None
        if not num and not (cm or on): continue
        w = "sbl" if re.search(r"\bSBLGNT\b", seg) and not re.search(r"\bRP\b", seg) else "rp"
        P = B.places(key, w); alt = B.places(key, "sbl" if w == "rp" else "rp")
        if OUTSIDE.search(seg): yield "BY HAND", "%s: a count outside this book" % key; continue
        if not P and not alt: yield "PLACE", "%s stands nowhere in the word file" % key; continue
        neg = re.search(r"\b(?:not|no|without|never|absent|neither|nor)\b", tail)
        gone = [v for v in named if v not in P and v not in alt]
        if num and gone and not neg: yield "PLACE", "%s is not at %s; it stands at %s" % (key, fmt(gone), fmt(P)); continue
        SC = scopes(B, sent, row); inn = lambda s, ps: [v for v in ps if s[1] <= v <= s[2]]  # noqa: E731
        if cm:
            hit = []
            for cm in CNT.finditer(seg):          # every count in the clause; the first that no scope gives is reported
                n = 1 if cm[1].lower() == "once" else 2 if cm[1].lower() == "twice" else 3 if cm[1].lower() == "thrice" else NUM.get(cm[2].lower()) or int(cm[2])
                hit = [s[0] for s in SC if n in (len(inn(s, P)), len(set(inn(s, P))))]
                if not hit: break
            hit = [s[0] for s in SC if n in (len(inn(s, P)), len(set(inn(s, P))))]
            if not hit and named and n == len(named) and set(named) <= set(P): hit = ["the verses named"] if not on and not BOOKW.search(sent) else []
            if hit: yield "ok", "%s %d in %s" % (key, n, hit[0])
            else: yield "COUNT", "%s said %s; %s: %s" % (key, cm[1], w.upper(), "; ".join("%s %d" % (s[0], len(inn(s, P))) for s in SC[:4]) + "; at " + fmt(P))
        listy = on or (len(named) >= 2 and PLACEV.search(seg) and not (cm and hit))   # a right total beside some of its places is no short list
        if listy and named and not neg:
            spans = [((int(x[1]), int(x[2])), (int(x[3] or x[1]), int(x[4]))) for x in RNG.finditer(seg)]
            have = {v for v in P if v in named or v in refs(seg) or any(x <= v <= y for x, y in spans)}; own = {v for v in P if row[0] <= v <= row[1]}
            good = [s[0] for s in SC if {v for v in inn(s, P)} in (have, have | own)]
            if good: yield "ok", "%s list whole in %s" % (key, good[0])
            else: yield "LIST", "%s named at %s%s; %s has it at %s" % (key, fmt(named), " ONLY" if on else "", w.upper(), fmt(P))


def walk(x, k=""):
    if isinstance(x, str): yield k, x
    elif isinstance(x, (list, dict)):
        for a, y in (x.items() if isinstance(x, dict) else ((k, z) for z in x)): yield from walk(y, a if not k else k)


def main():
    a = sys.argv[1:]; i = a.index("--words"); B = Book(a[i + 1]); del a[i:i + 2]
    if "--selftest" in a: return selftest(B)
    brief = "--brief" in a; a = [x for x in a if x != "--brief"]
    c, out = Counter(), []
    for f in a:
        for r in map(json.loads, Path(f).read_text(encoding="utf-8").splitlines()):
            row = tuple(tuple(map(int, x.split(".")[-2:])) for x in r["span"].split("-"))
            for k, t in walk(r):
                if k in ("attribution", "span", "provenance", "decision_id", "self_assertions", "boundary_label"): continue
                for s in re.split(r"(?<=[a-z\])»”’'\"\d][.;])\s+(?=[A-Z«“(\[a-zΑ-Ωα-ω])", t):
                    for kind, d in check(B, s, row):
                        c[kind] += 1
                        if kind != "ok": out.append("%s %s %s | %s | %s" % (kind, r["decision_id"], k, d, s.strip()[:(150 if brief else 260)]))
    print(json.dumps(c)); print("\n".join(sorted(set(out))) or "every statement tested holds"); return 0


def selftest(B):
    k, n = next((k, len(p)) for k, p in sorted(B.at["rp"].items()) if len(p) == 3 == len(set(p)) and sorted(B.at["sbl"].get(k, [])) == p)
    p = sorted(B.at["rp"][k]); f = "%d:%d"; A, C, D = (f % v for v in p); out = next(v for v in B.verses if v not in p)
    df = next(v for v in B.verses if B.rel(v) == "differ"); sm = next(v for v in B.verses if B.rel(v) == "same letters"); row = (p[0], p[0])
    cases = [("%s occurs 3 times in Acts, at %s, %s and %s [MEASURED]." % (k, A, C, D), []), ("%s occurs twice in Acts, at %s and %s [MEASURED]." % (k, A, C), ["COUNT", "LIST"]), ("%s stands at %s, %s and nowhere else [MEASURED]." % (k, A, C), ["LIST"]),
             ("%s stands at %s and %s [MEASURED]." % (k, A, D), ["LIST"]), ("%s stands at %s [MEASURED]." % (k, f % out), ["PLACE"]), ("%s stands once in this unit [MEASURED]." % k, []), ("%s occurs 7 times in the book [MEASURED]." % k, ["COUNT"]),
             ("RP and SBLGNT differ at %s [EXTRACTED]." % (f % df), []), ("RP and SBLGNT differ at %s [EXTRACTED]." % (f % sm), ["EDITIONS"]), ("Both editions agree at %s [EXTRACTED]." % (f % df), ["EDITIONS"]), ("Both editions agree at %s [EXTRACTED]." % (f % sm), []),
             ("The name stands only here in the book [INFERRED].", ["BY HAND"]), ("No RP pilcrow stands at %s." % A, []), ("He rose at once and went.", [])]
    if (21, 16) in B.i: cases += [("Both editions agree at 21:16 [EXTRACTED].", []), ("RP and SBLGNT differ at 21:16 [EXTRACTED].", ["EDITIONS"])]   # the same words; SBLGNT writes the elision with U+02BC
    bad = [(t, e, g) for t, e in cases for g in [sorted(x[0] for x in check(B, t, row) if x[0] != "ok")] if g != e]
    print("selftest", "FAIL" if bad else "PASS", k, bad); return bool(bad)


if __name__ == "__main__":
    sys.exit(main())
