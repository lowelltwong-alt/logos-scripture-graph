"""R55 (M8 parent, 2026-12-21): check every statement of the rows that a word stands at certain verses, only there, or so many times.
What a rule can settle is settled here (verdict "holds"); the rest is printed with the measured places beside it, for reading.
A word is named by its Strong's number (from the word layer, RP and SBLGNT apart) or by quoted Greek (searched in both texts, by form and by lexeme).
usage: check_place_lists.py LUKE_DIR OUT.json [--print G|greek|eng]"""
import collections, json, re, sys, unicodedata
from pathlib import Path
L = Path(sys.argv[1]); show = sys.argv[sys.argv.index("--print") + 1] if "--print" in sys.argv else None
key = lambda t: "".join(c for c in unicodedata.normalize("NFD", t).lower().replace("ς", "σ") if "\u0370" <= c <= "\u03ff" and not unicodedata.combining(c))
occ = {"rp": collections.defaultdict(collections.Counter), "sbl": collections.defaultdict(collections.Counter)}; form = collections.defaultdict(set); text = {"rp": {}, "sbl": {}}
for l in open(L / "lexical/luke_words.v1.jsonl", encoding="utf-8"):
    r = json.loads(l); v = tuple(map(int, r["ref"].split(".")[1:])); w = r["witness"]
    text[w].setdefault(v, []).append(key(r["token"]))
    for g in r.get("lexeme_keys") or []: occ[w][g][v] += 1; form[key(r["token"])].add(g)
R = [json.loads(l) for l in (L / "close/rows_final.v1.jsonl").read_text(encoding="utf-8").split("\n") if l]
REF = re.compile(r"(?<![\d:.])(\d{1,2})[:.](\d{1,3})(?:-(?:(\d{1,2}):)?(\d{1,3}))?(?![\d:])")
LIST = r"\b(?:stands?|occurs?|found|finds|appears?|comes?|has|have|used|recurs?|returns?|names?|named|repeat\w*|again)\b[^.]*\d+:\d+(?:,| and| to|;)[^.]*\d+:\d+"
ONLY = r"\bonly\b|nowhere|no other|never|not again|not before|not until|\bfirst\b|\blast\b|nothing|none|\bnot\b.{0,30}\d+:\d+"
CNT = r"\b(?:once|twice|thrice|\d+ (?:times|places|verses|hits|words)|(?:two|three|four|five|six|seven|eight|nine|ten|eleven|twelve) (?:times|places|verses|hits))\b"
MARK = r"pilcrow|paragraph|\bsigns?\b|WEB (?:starts|opens|has a)"
fmt = lambda c: " ".join("%d:%d%s" % (v + ("" if n == 1 else "x%d" % n,)) for v, n in sorted(c.items()))
def refs(s):
    o = []
    for m in REF.finditer(s):
        c, a = int(m[1]), int(m[2])
        if m[4]: o.append(((c, a), (int(m[3] or c), int(m[4]))))
        else: o.append(((c, a), (c, a)))
    return o
out = []
for r in R:
    a, b = re.findall(r"\.(\d+)\.(\d+)", r["span"]); a, b = tuple(map(int, a)), tuple(map(int, b))
    for f, v in r.items():
        if f in ("decision_id", "span", "boundary_evidence_refs") or f.startswith("writer"): continue
        for s in ([str(x) for x in v] if isinstance(v, list) else re.split(r"(?<=[.)])\s+(?=[A-Z\d“])", v) if isinstance(v, str) else []):
            k = [n for n, p in (("list", LIST), ("only", ONLY), ("count", CNT)) if re.search(p, s)]
            G = list(dict.fromkeys(re.findall(r"\bG\d{4}[A-Z]?", s))); gk = re.findall(r"(?:[\u0370-\u03ff\u1f00-\u1fff\u0300-\u036f’᾽,·;⸀⸂⸃]+\s?)+", s); gk = [g.strip(" ,·;") for g in gk if len(key(g)) > 1]
            if not k or (not refs(s) and "count" not in k): continue
            e = {"id": r["decision_id"], "field": f, "says": s, "kinds": k, "by": "G" if G else "greek" if gk else "eng", "verdict": "read", "measured": {}}
            if re.search(MARK, s) and not G: e["verdict"] = "marks: checked by check_mark_claims.py"
            for g in G: e["measured"][g] = {"rp": fmt(occ["rp"][g]) if len(occ["rp"][g]) < 26 else "%d verses; in the passage: %s" % (len(occ["rp"][g]), fmt({v: n for v, n in occ["rp"][g].items() if a <= v <= b})), "sbl": "same" if occ["sbl"][g] == occ["rp"][g] else "sbl only %s / rp only %s" % (fmt(occ["sbl"][g] - occ["rp"][g]), fmt(occ["rp"][g] - occ["sbl"][g]))}
            if len(G) == 1 and "only" not in k and "count" not in k:
                rs = [x for x, y in refs(s) if x == y]; o = occ["rp"][G[0]]; miss = [x for x in rs if x not in o]; mid = [v for v in o if rs and min(rs) <= v <= max(rs) and v not in rs]
                if rs and not miss and not mid and not any(x != y for x, y in refs(s)): e["verdict"] = "holds: every verse named has it and none between them is left out"
                else: e["why"] = {"named without it": ["%d:%d" % x for x in miss], "has it, not named": ["%d:%d" % x for x in mid]}
            if not G and gk:
                for g in gk[:4]:
                    ks = [key(t) for t in g.split() if key(t)]
                    hit = {w: ["%d:%d" % v for v, t in sorted(text[w].items()) if any(t[i:i + len(ks)] == ks for i in range(len(t)))] for w in text}
                    m = {"rp": " ".join(hit["rp"][:14]), "sbl": "same" if hit["sbl"] == hit["rp"] else " ".join(hit["sbl"][:14])}
                    if len(ks) == 1:
                        for q in sorted(form[ks[0]])[:2]: m[q] = fmt(occ["rp"][q]) if len(occ["rp"][q]) < 26 else "%d verses" % len(occ["rp"][q])
                    e["measured"][g] = m
            out.append(e)
C = collections.Counter((e["by"], e["verdict"].split(":")[0]) for e in out); print(len(out), dict(C))
if show:
    for e in out:
        if e["by"] == show and e["verdict"] == "read":
            t = re.sub(r"\s?\[?(?:rp|sbl|web):Luke\.(\d+)\.(\d+)\]?", r" {\1:\2}", e["says"]); print("%s %s| %s" % (e["id"][-3:], e["field"][:5], t[:330])); [print("    ", g, m["rp"], "| SBL", m["sbl"], *["| %s: %s" % (q, x) for q, x in m.items() if q not in ("rp", "sbl")]) for g, m in e["measured"].items()]
else: Path(sys.argv[2]).write_bytes((json.dumps({"schema": "luke_place_lists.v1", "statements": out}, ensure_ascii=False, indent=1) + "\n").encode("utf-8"))
