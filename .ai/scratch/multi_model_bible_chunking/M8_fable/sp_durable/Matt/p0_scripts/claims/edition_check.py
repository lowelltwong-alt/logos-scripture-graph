"""Every statement in the rows that the two Greek editions differ or agree, tested against the two printed texts (R55). Per sentence: which kinds of statement it makes, the verdict on each, and what
could not be read by script (left for a person). Nothing is changed. usage: edition_check.py SP_MATT SENTENCES.jsonl OUT.jsonl"""
import collections, json, re, sys, unicodedata
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8"); M = Path(sys.argv[1])
SIG = "⸀⸁⸂⸃⸄⸅⸆⸇⸈⸉⸊⸋⸌⸍"; nfc = lambda s: unicodedata.normalize("NFC", s)
load = lambda f: {k[5:].replace(".", ":"): nfc(v) for k, v in (l.split("\t", 1) for l in (M / f).read_text(encoding="utf-8").split("\n") if "\t" in l)}
RP, SB = load("Matt_rp.txt"), load("Matt_sbl.txt")
def key(s): return [w for w in ("".join(c for c in unicodedata.normalize("NFD", t.lower().replace("ς", "σ")) if "α" <= c <= "ω") for t in re.split(r"[\s—–-]+", s)) if w]
def plain(s): return re.sub(r"\s+", " ", re.sub("[%s\\[\\]]" % SIG, "", s)).strip(" .,;·:—“”\"'").lower()
has = lambda q, v: plain(q) in plain(v) or " ".join(key(q)) in " ".join(key(v))
exact = lambda q, v: plain(q) in re.sub(r"\s+", " ", plain(v))
order = sorted(RP, key=lambda v: tuple(map(int, v.split(":")))); idx = {v: i for i, v in enumerate(order)}
signed = lambda v: any(c in SB.get(v, "") for c in SIG); differ = lambda v: key(RP.get(v, "")) != key(SB.get(v, ""))
def refs(t):
    """verses in a list such as '20:10, 20:12 and 21:1-3'; a bare number after a comma repeats the chapter"""
    out = []; ch = None
    for m in re.finditer(r"(?:(\d+)[:.])?(\d+)(?:-(?:(\d+)[:.])?(\d+))?", t):
        c, v, c2, v2 = m.groups()
        if c is None and ch is None: continue
        ch = c or ch; a = "%s:%s" % (ch, v); b = "%s:%s" % (c2 or ch, v2) if v2 else a; ch = c2 or ch
        if a in idx and b in idx and idx[a] <= idx[b] < idx[a] + 80: out += order[idx[a]:idx[b] + 1]
    return out
L = r"((?:\d+[:.]\d+(?:-(?:\d+[:.])?\d+)?)(?:(?:, and |, | and )(?:at |in )?\d+[:.]\d+(?:-(?:\d+[:.])?\d+)?)*)"
def rangeish(s): return bool(re.search(r"from \d+:\d+ to \d+:\d+|\d+:\d+-(?:\d+:)?\d+", s))
OCC = {"rp": collections.defaultdict(set), "sbl": collections.defaultdict(set)}; FORMS = {"rp": collections.defaultdict(list), "sbl": collections.defaultdict(list)}
for l in (M / "lexical/matt_words.v1.jsonl").open(encoding="utf-8"):
    w = json.loads(l); g = re.findall(r"G\d{4}", json.dumps(w.get("strongs") or w.get("strong") or w, ensure_ascii=False))[:1]; r = w["ref"][5:].replace(".", ":")
    if g and w["witness"] in OCC: OCC[w["witness"]][g[0]].add(r); FORMS[w["witness"]][(r, g[0])] += key(w["token"])
def test(s, span):
    v = []; add = lambda k, ok, d: v.append((k, "ok" if ok else "FALSE?", d)); t = re.sub(r"Matt\.(\d+)\.(\d+)", r"\1:\2", s)
    neg = lambda m: bool(re.search(r"\b(?:no|not|nor|never|neither|without)\b[^,;:]{0,25}$", t[:m.start()])) or bool(re.search(r"\b(?:no|not)\b", m.group(0).split(m.group(1))[0]))
    for m in re.finditer(r"SBLGNT(?:'s)? (?:critical )?signs? (?:at|stand(?:s)? in|stand(?:s)? at|fall(?:s)? at|fall(?:s)? in|in|are at|sit(?:s)? at) " + L, t):
        R = refs(m.group(1))
        if neg(m): add("no sign", not any(map(signed, R)), "%s signed: %s" % (m.group(1), [x for x in R if signed(x)])); continue
        if "-" in m.group(1): add("signs at", all(signed(x) for x in R) or any(signed(x) for x in R), "%s -> %s" % (m.group(1), [x for x in R if signed(x)]))
        else: add("signs at", all(signed(x) for x in R), "%s unsigned: %s" % (m.group(1), [x for x in R if not signed(x)]))
    for m in re.finditer(r"SBLGNT (?:sets?|has|prints?|puts?|places?) (?:its |a |the )?(?:critical )?signs? (?:at|in|on|within|inside) " + L, t): R = refs(m.group(1)); add("sets signs", all(signed(x) for x in R) if "-" not in m.group(1) else any(signed(x) for x in R), "%s unsigned: %s" % (m.group(1), [x for x in R if not signed(x)]))
    for m in re.finditer(r"(?:no|without) (?:SBLGNT |critical )*signs? (?:stands? |falls? |is set |is printed )?(?:from|at|in|between|within|on) (\d+:\d+(?:(?: to | and |-)\d+(?::\d+)?)?(?:, \d+:\d+)*)", t):
        x = m.group(1).replace(" to ", "-"); R = refs(x); add("no sign", not any(signed(a) for a in R), "%s signed: %s" % (x, [a for a in R if signed(a)]))
    for m in re.finditer(r"(?:differ(?:s)?(?: from RP)?(?: in (?:the )?(?:wording|words))?|wording differs(?: from RP)?|differences?(?: in wording)?) (?:at|in) " + L, t): R = refs(m.group(1)); neg(m) and add("agree at", not any(map(differ, R)), "%s differ: %s" % (m.group(1), [x for x in R if differ(x)])); bad = [] if neg(m) else [x for x in R if not differ(x)] if "-" not in m.group(1) else ([] if any(map(differ, R)) else R); add("differ at", not bad, "%s same letters: %s" % (m.group(1), bad))
    for m in re.finditer(r"(?:no difference(?: in wording)?|do not differ|agree(?: word for word| in wording)?|same wording|the same words) (?:in both |of the two editions )?(?:at|in|from) (\d+:\d+(?:(?: to | and |-)\d+(?::\d+)?)?(?:, \d+:\d+)*)", t): x = m.group(1).replace(" to ", "-"); R = refs(x); add("agree at", not any(map(differ, R)), "%s differ: %s" % (x, [a for a in R if differ(a)]))
    here = refs(" ".join(re.findall(r"\d+:\d+(?:-(?:\d+:)?\d+)?", t))); c = [refs(x.replace("Matt.", "").replace(".", ":"))[0] for x in span.split("-")]; verses = list(dict.fromkeys(here)) or order[idx[c[0]]:idx[c[-1]] + 1]
    for m in re.finditer(r"\(G(\d{4})\)[^.;]{0,60}?(?:occurs?|stands?|is|recurs?|found|appears?)[^.;]*?" + L + r"[^.;]*", t):
        g = "G" + m.group(1); said = refs(m.group(2)); tail = t[m.end(2):m.end()]; rp, sb = OCC["rp"].get(g, set()), OCC["sbl"].get(g, set()); lk = re.search(r"lacks? " + L, t[m.start(2):]); add("occurs", all(x in rp or x in sb for x in said), "%s said %s; RP %s SBL %s" % (g, said, len(rp), len(sb)))
        if lk:
            for x in refs(lk.group(1)):
                ws = [w for w in FORMS["rp"].get((x, g), [])]; near = [w for w in key(SB.get(x, "")) if any(w[:4] == f[:4] for f in ws)]; add("lacks verse", x not in sb and not near, "%s at %s: RP form %s, nearest in SBL %s, SBL verse %s" % (g, x, ws, near, "empty" if not SB.get(x, "").strip() else "printed"))
    # a quotation credited to one edition: the nearest name before it, or the address after it
    for m in re.finditer(r"[\"“]([^\"”]*[Ͱ-Ͽἀ-῿][^\"”]*)[\"”](?: \((?:rp|sbl):(\d+:\d+))?", t):
        q = m.group(1); left = t[:m.start()]; tail = t[m.end(1) + 1:m.end(1) + 24]; adr = re.match(r",? ?\(?(rp|sbl):(\d+:\d+)", tail) or re.search(r"(rp|sbl):(\d+:\d+)(?:-\d+:\d+)?,? (?:SBLGNT |RP )?$", left)
        parts = [x for x in re.split(r"\s*(?:\.\.\.|…)\s*", q) if x]
        if adr: T, V = (RP, SB)[adr.group(1) == "sbl"], [adr.group(2)]
        else:
            n = [x.group() for x in re.finditer(r"SBLGNT|\bRP\b", left)]
            if not n: continue
            T = SB if n[-1] == "SBLGNT" else RP; near = re.findall(r"\d+:\d+", left); V = [near[-1]] if near else []; V += [x for x in verses if x not in V]
        wo = adr and re.search(r"(?:\bwithout|\blacks?|\bomits?|\bleaves out|\bdrops?|\bhas no|\bprints no|\band no|\bhas not|does not (?:have|print|read))(?: RP's| the| the words?| its| a| second| first)* ?$", left[-46:])
        if wo: add("without", all(has(x, T[V[0]]) for x in parts) and not all(has(x, (RP if T is SB else SB)[V[0]]) for x in parts), "%s in %s %s, not in the other" % (q, adr.group(1), V)); continue
        sw = re.search(r"[\"“]([^\"”]+)[\"”] \(?(sbl|rp):(\d+:\d+)\)?,? (?:for|where|against|in place of|instead of)(?: the)? ?(?:RP|SBLGNT)?(?:'s| has| reads| prints)? ?$", left)
        if adr and sw and sw.group(2) != adr.group(1) and sw.group(3) == adr.group(2): a, b2, V1 = sw.group(1), q, V[0]; A = SB if sw.group(2) == "sbl" else RP; add("X for Y", key(a) != key(b2) and has(a, A[V1]) and has(b2, T[V1]), "%s (%s) / %s @%s" % (a, sw.group(2), b2, V1))
        lacks = re.search(r"(?:lacks?|omits?|without|does not (?:have|print|read)|no longer|not) (?:the \w+ |the words |the word )?$", left[-34:])
        ok = any(all(has(x, T[y]) for x in parts) for y in V if y in T); ex = any(all(exact(x, T[y]) for x in parts) for y in V if y in T); other = RP if T is SB else SB
        if lacks: add("lacks quote", not any(all(has(x, T[y]) for x in parts) for y in V[:1]) , "%s not in %s %s" % (q, "SBL" if T is SB else "RP", V[:1])); continue
        nm = "SBL" if T is SB else "RP"; add("quote " + nm, ok, "%s @%s%s" % (q[:60], V[:4], "" if ex else " (letters only)")) if not ok else v.append(("quote " + nm, "ok" if ex else "spelling", "%s @%s" % (q[:60], V[:3])))
    return v
if __name__ == "__main__":
    out = []; c = collections.Counter(); W = [json.loads(l) for l in Path(sys.argv[2]).read_text(encoding="utf-8").split("\n") if l]
    for o in W: r = test(o["s"], o["span"]); out.append(dict(o, tests=r)); c.update((k, x) for k, x, _ in r); c["no test"] += not r
    Path(sys.argv[3]).write_bytes(("\n".join(json.dumps(o, ensure_ascii=False) for o in out) + "\n").encode("utf-8")); print(len(W), c.most_common()); n = 0
    for o in out:
        for k, x, d in o["tests"]:
            if x == "FALSE?" and n < int(sys.argv[4]): n += 1; print("-", o["id"][-3:], o["field"][:18], k, "|", d[:140], "||", o["s"][:230])
