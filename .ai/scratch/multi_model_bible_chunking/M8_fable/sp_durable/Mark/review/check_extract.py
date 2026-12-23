"""Independent check of one reader extract against Mark's own layer and witness texts. Shares no code with the tool.
usage: check_extract.py SP EXTRACT [--show]   (exit 0 = no unexplained difference)
A every word of the range and its two context verses is there, once, equal to the layer's line (one added key allowed);
B the RP and SBLGNT words of each verse, in order, are the words of the witness text itself;
C every lemma row equals the layer's, save the four changes the tool states; a cut text is a prefix and gives its length;
D RP and SBLGNT book counts and contested counts, recounted here from the words file."""
import collections, json, re, sys, unicodedata
from pathlib import Path
sp, ex = Path(sys.argv[1]), Path(sys.argv[2]); show = "--show" in sys.argv; bad = collections.Counter(); ok = collections.Counter(); first = {}


def miss(k, *d):
    bad[k] += 1; first.setdefault(k, json.dumps(d, ensure_ascii=False)[:420])


lines = ex.read_text(encoding="utf-8").split("\n"); h = json.loads(lines[0]); R = [json.loads(x) for x in lines[1:] if x]
nw = h["counts"]["words"]; W, M = R[:nw], R[nw:]
a, b = [tuple(int(x) for x in re.findall(r"\d+", s.split("Mark.")[1])) for s in h["range"].split("-")]
LW = [json.loads(x) for x in (sp / "Mark/lexical/mark_words.v1.jsonl").read_text(encoding="utf-8").split("\n") if x]
LM = {}
for x in (sp / "Mark/lexical/mark_lemmas.v1.jsonl").open(encoding="utf-8"):
    o = json.loads(x); LM[o["key"]] = o
cv = lambda r: tuple(int(x) for x in r["ref"].split(".")[1:])
vs = sorted({cv(r) for r in LW}); i, j = vs.index(a), vs.index(b); want = set(vs[max(0, i - 1):j + 2])
src = [r for r in LW if cv(r) in want]
if [r["id"] for r in src] != [r["id"] for r in W]: miss("A ids", len(src), len(W))
for s, w in zip(src, W):
    w2 = {k: v for k, v in w.items() if k != "editions_parse_differently"}; ok["A word rows equal"] += s == w2
    if s != w2: miss("A row", w["id"])
let = lambda t: "".join(c for c in unicodedata.normalize("NFD", t) if unicodedata.category(c)[0] in "LM").casefold()
for n, f in (("rp", "Mark_rp.txt"), ("sbl", "Mark_sbl.txt")):
    T = {}
    for ln in (sp / "Mark" / f).read_text(encoding="utf-8").split("\n"):
        m = re.match(r"(?:Mark\.|Mark )?(\d+)[.:](\d+)\s+(.*)", ln)
        if m: T[(int(m[1]), int(m[2]))] = [x for x in (let(t) for t in m[3].split()) if x]
    got = collections.defaultdict(list)
    for r in W:
        if r["witness"] == n: got[cv(r)].append(let(r["token"]))
    for v in sorted(want):
        if v not in T and v not in got: continue
        ok["B verses equal to the text " + n] += T.get(v) == got.get(v)
        if T.get(v) != got.get(v): miss("B " + n, v, T.get(v), got.get(v))
need = {k for r in W for f in ("lexeme_keys", "contested_keys") for k in r.get(f, [])}
if need != {m["key"] for m in M}: miss("C keys", sorted(need ^ {m["key"] for m in M})[:5])
cnt = {n: collections.Counter() for n in ("rp", "sbl", "con")}
for r in LW:
    for k in set(r.get("lexeme_keys", [])): cnt[r["witness"]][k] += 1
    for k in set(r.get("contested_keys", [])): cnt["con"][k] += 1


def cmp(p, s, d):
    if s == d: return
    if p == ("nt_occurrences", "B") and isinstance(d, str) and d.startswith("SBLGNT total unreliable"): ok["C B side replaced"] += 1; return
    if p == ("book_occurrences", "sbl", "count") and re.match(r"SBLGNT %d\b" % s, str(d)): ok["C sbl count shown as text"] += 1; return
    if isinstance(s, dict) and isinstance(d, dict):
        for k in sorted(set(s) | set(d)):
            if k not in s and k in ("link_tier", "edition"): ok["C added " + k] += 1; continue
            if k not in s or k not in d: miss("C key " + "/".join(map(str, p + (k,)))[-60:]); continue
            cmp(p + (k,), s[k], d[k])
        return
    if isinstance(s, list) and isinstance(d, list) and len(s) == len(d):
        for n, (x, y) in enumerate(zip(s, d)): cmp(p + (n,), x, y)
        return
    if isinstance(s, str) and isinstance(d, str) and len(s) > 2000 and str(len(s)) in d:
        n = 0
        while n < min(len(s), len(d)) and s[n] == d[n]: n += 1
        if n >= 1500: ok["C text cut, prefix kept, length given"] += 1; return
    miss("C value " + "/".join(str(x) for x in p if not isinstance(x, int))[-60:], p[-2:], str(s)[:120], str(d)[:120])


for m in M:
    k = m["key"]; cmp((), LM[k], m); bo = m["book_occurrences"]
    rp, sb, co = bo["rp"]["count"], int(re.search(r"\d+", bo["sbl"]["count"])[0]), bo["sbl"]["contested"]["count"]
    ok["D counts equal"] += (rp, sb, co) == (cnt["rp"][k], cnt["sbl"][k], cnt["con"][k])
    if (rp, sb, co) != (cnt["rp"][k], cnt["sbl"][k], cnt["con"][k]): miss("D", k, (rp, sb, co), (cnt["rp"][k], cnt["sbl"][k], cnt["con"][k]))
    if co and "+%d contested" % co not in bo["sbl"]["count"]: miss("D contested not shown", k, bo["sbl"]["count"])
print(ex.name, h["range"], "verses", len(want), dict(ok)); print("UNEXPLAINED", dict(bad)); [print("  first", k, v) for k, v in first.items()]
con = [m["key"] for m in M if m["book_occurrences"]["sbl"]["contested"]["count"]]
zero = [m["key"] for m in M if LM[m["key"]]["nt_occurrences"].get("B", {}).get("total") == 0]
print("contested keys", len(con), con[:6], "| set B zero keys", len(zero), zero[:6])
if show:
    rest = [m["key"] for m in M if m["key"] not in con + zero]
    for k in con[:1] + zero[:1] + rest[::max(1, len(rest) // 8)][:8]:
        m = next(x for x in M if x["key"] == k); o = LM[k]; bo = m["book_occurrences"]
        print(k, next(iter(m["headwords"].values()))if isinstance(m["headwords"], dict) else "", "| extract rp", bo["rp"]["count"], "|", bo["sbl"]["count"], "| NT RP", m["nt_occurrences"]["A"]["total"], "| layer rp", o["book_occurrences"]["rp"]["count"], "sbl", o["book_occurrences"]["sbl"]["count"], "contested", o["book_occurrences"]["sbl"]["contested"]["count"], "NT A", o["nt_occurrences"]["A"]["total"], "B", o["nt_occurrences"].get("B", {}).get("total"))
sys.exit(1 if bad else 0)
