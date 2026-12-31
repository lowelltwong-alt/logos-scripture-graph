"""Two tests of landed rows, asked for by the M8 parent on 2026-12-21 (Luke put a sign on the wrong word; Matthew counted one form of a phrase
as if it were all forms). Reads only; a person reads every hit; it refuses nothing by itself.
 SIGNS   a sentence about SBLGNT signs: each verse it names, with the words that describe the place, against the words that stand inside a
         sign of that verse (the word after U+2E00/U+2E01, or all words between U+2E02 and U+2E03).
   NO SIGN   the verse has no sign
   ON        said to stand on, over, around or before something, and no word of that fits a signed word, or a word on which the editions differ
   SOME      only signed words are named, fewer than the verse has signs, and the sentence does not say that it names some
   ok, the scene   the row says what the verse tells ("in", "with", "for", "(...)"): allowed
 FORMS   a count, "only" or "nowhere else" said of a quoted Greek run or a Strong's number:
   FORM      the run counted by dictionary form, without articles, gives another number than the run as spelled, and the sentence does not say
             that it means one form            EDITION   RP and SBLGNT give different numbers and the sentence names no edition
usage: check_signs_and_forms_acts.py SP ROWS.jsonl [...] | SP --selftest"""
import json, re, sys
from collections import Counter, defaultdict
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8"); SP = Path(sys.argv[1]); sys.path.insert(0, str(SP / "Acts/p0_scripts"))
import check_place_claims_acts as C                                                                     # noqa: E402
W = defaultdict(lambda: {"rp": [], "sbl": []})
for l in open(SP / "Acts/lexical/acts_words.v1.jsonl", encoding="utf-8"):
    r = json.loads(l); k = [x for x in (r.get("lexeme_keys") or (r.get("strongs") or {}).get("value") or [])]
    W[tuple(map(int, r["ref"].split(".")[-2:]))][r["witness"]].append((r["token"], C.nz(r["token"]).strip(), k, ((r.get("lemma") or {}).get("value") or ""), json.dumps((r.get("parse_decoded") or {}).get("value") or {}, ensure_ascii=False)))
LEX = {}
for l in open(SP / "Acts/lexical/acts_lemmas.v1.jsonl", encoding="utf-8"):
    r = json.loads(l); LEX[r["key"]] = r.get("lexicon") or {}
def gloss(keys, full=False):
    """the short gloss of the Tyndale lexicon; with full, also its bold senses and Abbott-Smith's glosses"""
    out = []
    for k in keys:
        for e in LEX.get(k, {}).get("tbesg") or []:
            f = e["text"].split("\t"); out.append(f[6] if len(f) > 6 else "")
            if full: out += re.findall(r"<b>([^<]*)</b>", e["text"])
        if full:
            for e in LEX.get(k, {}).get("abbott_smith") or []: out += re.findall(r"<gloss>([^<]*)</gloss>", e["text"])
    return "; ".join(x for x in out if x)
def groups(v):
    out, cur = [], None
    for w in W[v]["sbl"]:
        if "⸂" in w[0]: cur = []
        if cur is not None:
            cur.append(w)
            if "⸃" in w[0]: out.append(cur); cur = None
        elif "⸀" in w[0] or "⸁" in w[0]: out.append([w])
    return out
def differing(v):
    a, b = Counter(w[1] for w in W[v]["rp"]), Counter(w[1] for w in W[v]["sbl"]); return [w for w in W[v]["rp"] if w[1] in a - b] + [w for w in W[v]["sbl"] if w[1] in b - a]
STOP = set("the a an of on at in to and or by with for before after over around its his her their it is are was were be been one two three four five word words verse verses place places sign signs critical variant sblgnt has have carries carry stand stands where what which who that this these those from as not no but both here there each also another other rp rp's when how whose beside between".split())
PART = {"article": "article", "conjunction": "conjunction", "particle": "particle", "preposition": "preposition", "pronoun": "pronoun", "relative": "relative", "participle": "participle", "infinitive": "infinitive", "adverb": "adverb", "possessive": "pronoun", "name": "", "joining": "conjunction"}
SIGN = re.compile(r"\b(?:signs?|sign verses?|variant marks?|variant sites?)\b", re.I); SAYS_SOME = re.compile(r"\b(?:among|some of|one of|two of|chiefly|mainly|for example|such as|not all|others?|several|more than one|places|more signs?)\b", re.I)
def stem(s):
    s = s.lower(); m = re.fullmatch(r"(.{3,}?)(?:ings?|ed|ers?|es|s)", s); s = m[1] if m else s
    return s[:5]
def described(desc): return [x for x in re.findall(r"[A-Za-z][A-Za-z'’]+", re.sub(r"«[^»]*»|\((?:rp|sbl):[^)]*\)|\[[A-Z]+\]", " ", desc)) if x.lower().replace("’", "'").removesuffix("'s") not in STOP]
STRICT = {"on", "over", "around", "round", "before", "after", "upon", "at the word"}
ANYP = "at the word|on|over|around|round|before|after|upon|in|inside|with|as|for|where|by|beside|at|near|to|of"
def around(v, x):
    """the signed words in brackets, with two words on each side"""
    ws = W[v]["sbl"]; i = ws.index(x[0]); j = ws.index(x[-1]); c = lambda z: " ".join(w[0].strip("⸀⸁⸂⸃,.;·") for w in z)
    return "%s [%s] %s = %s" % (c(ws[max(0, i - 2):i]), c(x), c(ws[j + 1:j + 3]), " + ".join(gloss(w[2])[:16] for w in x[:4]))
def signs(sent):
    """yields (kind, verse, description, detail)"""
    if not SIGN.search(sent) or not re.search(r"SBLGNT|critical|variant|\bIts\b|\bIt prints\b", sent) or re.search(r"\bsigns? and wonders|signs summary\b(?!.*SBLGNT)", sent): return
    ms = [m for m in re.finditer(r"(?<![\d:.])(?:(?:rp|sbl|web):)?(?:Acts\.)?(\d{1,2})[:.](\d{1,3})(?![\d.]*%)", sent)]
    for i, m in enumerate(ms):
        v = (int(m[1]), int(m[2]))
        if v not in W: continue
        if re.search(r"(?:rp|sbl|web):Acts\.$|\($", sent[:m.start()][-10:]) or m[0].startswith(("rp:", "sbl:", "web:")): continue
        d = sent[m.end():(ms[i + 1].start() if i + 1 < len(ms) else len(sent))]; d = re.sub(r"\[[A-Z]+\].*$", "", d).strip(" ,;:.")
        g = groups(v)
        if re.search(r"\b(?:no|without|neither|nor)\b[^,;]{0,30}\bsigns?\b", sent, re.I): yield ("ok" if not g else "HAS SIGN"), v, d, "said to have none"; continue
        if not g: yield "NO SIGN", v, d, ""; continue
        ds = described(d); ctx = " || ".join(around(v, x) for x in g); show = " | ".join(" ".join(w[0].strip("⸀⸁⸂⸃,.;·") for w in x) + " = " + "; ".join(gloss(w[2])[:34] for w in x[:4]) for x in g)
        if not ds: yield "ok", v, d, "verse only"; continue
        inside = [w for x in g for w in x]; near = differing(v)
        def fits(ws, full):
            t = " ".join(gloss(w[2], full) + " " + w[4] for w in ws).lower(); toks = {stem(x) for x in re.findall(r"[a-z]+", t)}
            return [x for x in ds if stem(x.removesuffix("'s").removesuffix("s")) in toks or stem(x) in toks or PART.get(x.lower(), "~") and PART.get(x.lower(), "~") in t]
        segs, prep = [], ""
        for x in re.split(r"\s*(?:,|;|\band\b)\s*(?=(?:%s)\b)|\s+and\s+(?=(?:a|an|the|his|her|its|their)\b)|,\s+" % ANYP, re.sub(r"[()]", " , ", d)):
            x = x.strip(" ,;:."); pm = re.match(r"(%s)\b" % ANYP, x)
            if pm: prep = pm[1]
            if described(x): segs.append((prep, x))
        words = [w for w in W[v]["sbl"]]; nxt = [words[words.index(x[-1]) + 1] for x in g if words.index(x[-1]) + 1 < len(words)]
        def seg_ok(pr, x):
            ds[:] = described(x)
            return bool(fits(inside, True) or (pr not in STRICT and fits(near, True)) or (pr == "before" and fits(nxt + [w for y in g for w in words[words.index(y[-1]) + 1:words.index(y[-1]) + 4]], True)))
        strict = [(pr, x) for pr, x in segs if pr in STRICT]; wrong = [x for pr, x in strict if not seg_ok(pr, x)]
        if wrong: yield "ON", v, " / ".join(wrong), ctx; continue
        if strict and len(strict) == len(segs) and len(strict) < len(g) and not SAYS_SOME.search(sent) and not re.search(r"\b(?:twice|two|three|four|five|six|words|both)\b", d): yield "SOME", v, d, "%d signs: %s" % (len(g), ctx); continue
        yield ("ok, on a word" if strict else "ok, the scene"), v, d, ""
ART = "G3588"
def lem(ws): return [(w[2][0] if w[2] else w[1]) for w in ws if ART not in w[2]]
def by_form(run, B):
    """the run as spelled, and by dictionary form without articles, in each edition"""
    q = C.nz(run.replace("…", " ")).split(); out = {}
    for w in ("rp", "sbl"):
        P = B.places(run, w); out[w] = len(P)
        if P:
            ws = W[P[0]][w]; f = [x[1] for x in ws]; i = next((i for i in range(len(f)) if f[i:i + len(q)] == q), None)
            if i is not None: out.setdefault("key", lem(ws[i:i + len(q)]))
    k = out.get("key")
    for w in ("rp", "sbl"):
        out[w + "_lem"] = [v for v in B.verses for s in [lem(W[v][w])] for i in range(len(s) - len(k) + 1) if s[i:i + len(k)] == k] if k else []
    return out
ONEFORM = re.compile(r"\b(?:this form|these (?:exact )?words|spelled|in this spelling|as printed|the form|letter for letter|exact words|same words|word for word)\b", re.I)
def forms(sent, B):
    keys = list(C.KEY.finditer(sent))
    for i, m in enumerate(keys):
        key = next(x for x in m.groups() if x); end = keys[i + 1].start() if i + 1 < len(keys) else len(sent); seg = sent[(0 if i == 0 else m.start()):end]
        cm, on = C.CNT.search(seg), C.ONLY.search(seg)
        if cm and re.search(r"\bonce (?:more|again|his|her|their|the|he|she|they|it|a|we)\b", seg[max(0, cm.start() - 1):], re.I) and not on: cm = None
        if not (cm or on): continue
        named = bool(re.search(r"\bRP\b|\bRP's\b|\bSBLGNT\b|\(rp:|\(sbl:", sent))
        if m[1]:
            a, b = B.places(key, "rp"), B.places(key, "sbl")
            if len(a) != len(b) and not re.search(r"\bRP\b|\bSBLGNT\b", sent): yield "EDITION", key, "RP %d, SBLGNT %d" % (len(a), len(b))
            else: yield "ok", key, ""
        elif cm and re.search(r"times|once|twice|thrice|occurrences", cm[1], re.I) or on:
            o = by_form(key, B)
            if not o.get("key"): yield "ok", key, "not counted"; continue
            if (len(o["rp_lem"]), len(o["sbl_lem"])) != (o["rp"], o["sbl"]) and not ONEFORM.search(sent): yield "FORM", key, "as spelled RP %d SBLGNT %d; by dictionary form, no articles, RP %d SBLGNT %d: %s" % (o["rp"], o["sbl"], len(o["rp_lem"]), len(o["sbl_lem"]), " ".join("%d:%d" % v for v in o["rp_lem"][:12]))
            elif o["rp"] != o["sbl"] and not named: yield "EDITION", key, "RP %d, SBLGNT %d" % (o["rp"], o["sbl"])
            else: yield "ok", key, ""
def main():
    B = C.Book(SP / "Acts/lexical/acts_words.v1.jsonl")
    if "--selftest" in sys.argv: return selftest(B)
    cs, cf, out = Counter(), Counter(), []
    for f in sys.argv[2:]:
        for r in map(json.loads, Path(f).read_text(encoding="utf-8").splitlines()):
            for k, t in C.walk(r):
                if k in ("attribution", "span", "decision_id", "self_assertions", "boundary_label"): continue
                for s in re.split(r"(?<=[a-z\])»”’'\"\d][.;])\s+(?=[A-Z«“(\[a-zΑ-Ωα-ω])", t):
                    for kind, v, d, x in signs(s):
                        cs[kind] += 1
                        if not kind.startswith("ok"): out.append("%s %s %s %d:%d | %s | %s" % (kind, r["decision_id"], k, *v, d[:110], x[:230]))
                    for kind, key, x in forms(s, B):
                        cf[kind] += 1
                        if kind != "ok": out.append("%s %s %s | %s | %s | %s" % (kind, r["decision_id"], k, key, x, s.strip()[:230]))
    print("signs", json.dumps(cs)); print("forms", json.dumps(cf)); print("\n".join(dict.fromkeys(out)) or "every statement tested holds"); return 0
def selftest(B):
    """planted cases, from the text itself: 8:18 has signs on the seeing and on 'spirit'; 8:19 is found to have none or is replaced by the first verse without a sign"""
    none = next(v for v in B.verses if W[v]["sbl"] and not groups(v)); one = [("SBLGNT has signs at 8:18 on the seeing and on the Spirit [EXTRACTED].", []), ("SBLGNT has a sign at 8:18 on the money [EXTRACTED].", ["ON"]), ("SBLGNT has a sign at 8:18 on the Spirit [EXTRACTED].", ["SOME"]),
        ("Among SBLGNT's signs at 8:18 is one on the Spirit [EXTRACTED].", []), ("SBLGNT has a sign at %d:%d on the word [EXTRACTED]." % none, ["NO SIGN"]), ("SBLGNT signs at 8:18 [EXTRACTED].", []), ("SBLGNT has signs at 8:18, in the offer of money [EXTRACTED].", []), ("SBLGNT has signs at 4:12 on the one name [EXTRACTED].", ["ON"]), ("SBLGNT has signs at 8:18 on the seeing and the money [EXTRACTED].", ["ON"]), ("Many signs were done at 5:12.", [])]
    bad = [(s, e, g) for s, e in one for g in [sorted(x[0] for x in signs(s) if not x[0].startswith("ok"))] if g != e]
    o = by_form("ὁ λόγος τοῦ θεοῦ", B); two = [("«ὁ λόγος τοῦ θεοῦ» occurs %d times in RP's Acts." % o["rp"], ["FORM"]), ("In this form «ὁ λόγος τοῦ θεοῦ» occurs %d times in RP's Acts." % o["rp"], []), ("G0657 occurs twice in Acts.", ["EDITION"]), ("G0657 occurs twice in RP's Acts.", [])]
    bad += [(s, e, g) for s, e in two for g in [sorted(x[0] for x in forms(s, B) if x[0] != "ok")] if g != e]
    print("selftest", "FAIL" if bad else "PASS", json.dumps({k: (len(v) if isinstance(v, list) else v) for k, v in o.items()}), bad); return bool(bad)
sys.exit(main())
