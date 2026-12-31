"""v10 (mk_judge_v10.py): route (b) verdicts kept. R205 A, v9: one left-to-right parse (DP) of each gap, replacing v4-v8's split-at-tokens rule, which broke template sentences at words that are both a data token and
template ('pass' in 'The fix pass later changed', 'before' in 'the row before it'). A gap passes when it can be read as: optionally the end of one template fragment, then any
sequence of whole elements (a template fragment of the generator or the shared code it imports, any length; a whole short string field of a landed file; one punctuation
mark; a data token that checks out, as gaps.v6 checks it, whole in the value), then optionally the start of one fragment; or the whole gap is inside one fragment.
TEMPLATE if no data token is needed, else TEMPLATE_DATA. Copies count only from T characters (v8). Item numbers checked against FIX_LIST rows (v8).
--adversarial N --adv-src FILES: the same parse on windows of another book's reader prose. usage (from SP): judge_v9.py GAPS_V6.py COVER.json LITERALS.json JUDGE_V7.json T OUT.json [--adversarial N --adv-src F...]"""
import collections, hashlib, json, random, re, sys
from pathlib import Path
A = sys.argv; G6, COV, LITF, J7F, T, OUT = A[1], A[2], A[3], A[4], int(A[5]), A[6]; ADV = "--adversarial" in A
src = Path(G6).read_text(encoding="utf-8").split('if "--adversarial" in sys.argv:')[0]
sys.argv = [G6, COV, LITF, "NUL"]; ns = {"__name__": "g6", "__file__": G6}; exec(compile(src, G6, "exec"), ns)
CM, C, F, FS, ELEM, TOK, tok_ok, full_tok, punct = ns["CM"], ns["C"], ns["F"], ns["FS"], ns["ELEM"], ns["TOK"], ns["tok_ok"], ns["full_tok"], ns["punct"]
FRB = ns["FRB"]; SMALL = {f for f in FS if 0 < len(f) < 3}
SUF = {f[i:] for f in F for i in range(len(f))}; PRE = {f[:i] for f in F for i in range(1, len(f) + 1)}
def parse(g, val, a, tokens):
    n = len(g); reach = [False] * (n + 1); reach[0] = True
    for j in range(1, n + 1):
        if g[:j] in SUF: reach[j] = True
    for i in range(n):
        if not reach[i]: continue
        if g[i:] in PRE: return True
        if punct(g[i]): reach[i + 1] = True
        for e in ELEM.get(g[i:i + 3], ()):
            if g.startswith(e, i): reach[i + len(e)] = True
        for e in SMALL:
            if g.startswith(e, i): reach[i + len(e)] = True
        if tokens:
            m = TOK.match(g, i)
            if m and m.end() > i and tok_ok(full_tok(val, a, m) if val is not None and (m.start() == 0 or m.end() == n) else m.group(0)): reach[m.end()] = True
    return reach[n] or g in FRB
def judge(g, val=None, a=None):
    if parse(g, val, a, False): return "template"
    return "data" if parse(g, val, a, True) else "other"
if ADV:
    n = int(A[A.index("--adversarial") + 1]); random.seed(7); fs = A[A.index("--adv-src") + 1:]
    prose = [s for f in fs for s in re.findall(r'"([^"\\]{90,})"', Path(f).read_text(encoding="utf-8"))]
    W = [s[i:i + L] for s in random.sample(prose, min(n, len(prose))) for L in [random.randint(30, 90)] for i in [random.randint(0, len(s) - L)]]
    print("adversarial windows", len(W), dict(collections.Counter(judge(w) for w in W))); sys.exit(0)
J7 = json.loads(Path(J7F).read_text(encoding="utf-8")); assert J7["record_now"] == hashlib.sha256(Path("Matt/disputes.json").read_bytes()).hexdigest()
now = CM.leaves(json.loads(Path("Matt/disputes.json").read_text(encoding="utf-8")))[0]
FL = {str(i["n"]): i for i in (lambda x: x.get("items") or x)(json.loads(Path("Matt/review/r1/FIX_LIST.b1-b8.json").read_text(encoding="utf-8")))}
def items_bad(path, val):
    u = path.split("/")[0]
    return [n for m in re.finditer(r"change list items? ([\d][\d, and]*)|FIX_L(?:IST|OG)\.b1-b8\.json(?: and [\w/.-]+)?, items? ([\d][\d, and]*)", val)
            for n in re.findall(r"\d+", m.group(1) or m.group(2)) if u not in (FL.get(n) or {}).get("rows", [])]
cov = {v["path"]: v for v in C["values"]}; out, V = [], collections.Counter()
for v in J7["values"]:
    p = v["path"]; c = cov[p]
    if c.get("kind") != "str" or v["verdict"] in ("PROVEN_RECOMPUTED", "PROVEN_EMPTY"): out.append(v); V[v["verdict"]] += 1; continue
    val = now[p]; keep = [x for x in c["cover"] if x[0] == "as_read" or x[2] >= T]; gaps, pos = [], 0
    for x in sorted(keep, key=lambda x: x[1]):
        if x[1] > pos: gaps.append((pos, val[pos:x[1]]))
        pos = max(pos, x[1] + x[2])
    if pos < len(val): gaps.append((pos, val[pos:]))
    ks = [judge(g, val, a) for a, g in gaps]; bad = items_bad(p, val)
    verdict = "UNPROVEN" if "other" in ks or bad else "PROVEN_TEMPLATE_DATA" if "data" in ks else "PROVEN_TEMPLATE" if ks else "PROVEN_COPY"
    r = {"path": p, "frozen": v["frozen"], "verdict": verdict, "gaps": [[g, k] for (a, g), k in zip(gaps, ks)], "copies": [[x[1], x[2], x[3], C["pool_files"][x[3]], x[4]] for x in keep if x[0] == "copy"]}
    if bad: r["items_not_listing_it"] = bad
    out.append(r); V[verdict] += 1
rep = {"schema": "m8_r205a_judge.v8", "rule": "judge_v10.py", "min_copy": T, "from_judge": {"path": J7F, "sha256": hashlib.sha256(Path(J7F).read_bytes()).hexdigest()}, "record_now": J7["record_now"],
       "read_copy": J7["read_copy"], "literals": J7["literals"], "pool_files": J7["pool_files"], "counts": dict(V), "frozen_counts": dict(collections.Counter(o["verdict"] for o in out if o["frozen"])), "values": out}
Path(OUT).open("x", encoding="utf-8", newline="\n").write(json.dumps(rep, ensure_ascii=False) + "\n"); print("T", T, dict(V), "| frozen", rep["frozen_counts"])
