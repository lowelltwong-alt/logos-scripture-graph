"""v13 (mk_finish_v13.py): short fields from ns['ns']. R205 A, finishing pass on a judge v8 file (judge_v10.py): re-check only its UNPROVEN values with two rules v10 lacked.
 1. Item numbers by lineage (the generator's pointer names items touching any first-draft row the entry quotes, LATER(S)): an item counts for decision u when its FIX_LIST or
    FIX_LOG rows include u, or a first-draft row whose words the value quotes (a copy from review/r1/reviewed_rows.jsonl, line -> that line's decision id), or, for a boundary
    item, a row whose final span touches u's final span (a row split off by that item, e.g. 208 from 040 by item 8).
 2. A gap may also start inside a whole short string field of a landed file (its end) and end inside one (its start): a field copied whole but cut by the copy beside it.
 --adversarial N --adv-src FILES: rule 2's parse on another book's reader prose.  usage (from SP): finish_v12.py JUDGE_V9.py GAPS_V6.py COVER.json LITERALS.json JUDGE_V8.json OUT.json [--adversarial N --adv-src F...]"""
import collections, hashlib, json, random, re, sys
from pathlib import Path
A = sys.argv; J9P, G6, COV, LITF, J8F, OUT = A[1:7]; ADV = "--adversarial" in A
src = Path(J9P).read_text(encoding="utf-8").split("if ADV:")[0]
sys.argv = [J9P, G6, COV, LITF, J8F, "40", "NUL"]; ns = {"__name__": "j9", "__file__": J9P}; exec(compile(src, J9P, "exec"), ns)
CM, ELEM, TOK, tok_ok, full_tok, punct, SUF, PRE, SMALL, FRB = (ns[k] for k in ("CM", "ELEM", "TOK", "tok_ok", "full_tok", "punct", "SUF", "PRE", "SMALL", "FRB")); short = ns["ns"]["short"]
SB = "\x00" + "\x00".join(sorted(short)) + "\x00"
def parse2(g, val, a):
    n = len(g); reach = [False] * (n + 1); reach[0] = True
    for j in range(1, n + 1):
        if g[:j] in SUF or (g[:j] + "\x00") in SB: reach[j] = True
    for i in range(n):
        if not reach[i]: continue
        if g[i:] in PRE or ("\x00" + g[i:]) in SB: return True
        if punct(g[i]): reach[i + 1] = True
        for e in ELEM.get(g[i:i + 3], ()):
            if g.startswith(e, i): reach[i + len(e)] = True
        for e in SMALL:
            if g.startswith(e, i): reach[i + len(e)] = True
        m = TOK.match(g, i)
        if m and m.end() > i and tok_ok(full_tok(val, a, m) if val is not None and (m.start() == 0 or m.end() == n) else m.group(0)): reach[m.end()] = True
    return reach[n] or g in FRB
if ADV:
    k = int(A[A.index("--adversarial") + 1]); random.seed(7); fs = A[A.index("--adv-src") + 1:]
    prose = [s for f in fs for s in re.findall(r'"([^"\\]{90,})"', Path(f).read_text(encoding="utf-8"))]
    W = [s[i:i + L] for s in random.sample(prose, min(k, len(prose))) for L in [random.randint(30, 90)] for i in [random.randint(0, len(s) - L)]]
    print("adversarial (rule 2) windows", len(W), dict(collections.Counter(parse2(w, None, None) for w in W))); sys.exit(0)
J8 = json.loads(Path(J8F).read_text(encoding="utf-8")); assert J8["record_now"] == hashlib.sha256(Path("Matt/disputes.json").read_bytes()).hexdigest()
now = CM.leaves(json.loads(Path("Matt/disputes.json").read_text(encoding="utf-8")))[0]
FL = {str(i["n"]): i for i in json.loads(Path("Matt/review/r1/FIX_LIST.b1-b8.json").read_text(encoding="utf-8"))["items"]}
LG = {str(i["n"]): i for i in json.loads(Path("Matt/review/r1/FIX_LOG.b1-b8.json").read_text(encoding="utf-8"))["items"]}
RR = [json.loads(l)["decision_id"] for l in Path("Matt/review/r1/reviewed_rows.jsonl").read_text(encoding="utf-8").splitlines() if l.strip()]
SPAN = {json.loads(l)["decision_id"]: json.loads(l)["span"] for l in Path("Matt/review/r1/rows_fixed.b8.jsonl").read_text(encoding="utf-8").splitlines() if l.strip()}
ORDER = {l.split("\t")[0]: i for i, l in enumerate(Path("Matt/Matt_rp.txt").read_text(encoding="utf-8").splitlines()) if l.startswith("Matt.")}
def ends(sp): a, _, b = sp.partition("-"); return ORDER[a], ORDER[b or a]
def touch(x, y):
    if x not in SPAN or y not in SPAN: return False
    (a1, b1), (a2, b2) = ends(SPAN[x]), ends(SPAN[y]); return a2 <= b1 + 1 and a1 <= b2 + 1
def item_ok(n, u, quoted):
    it, lg = FL.get(n) or {}, LG.get(n) or {}; rows = set(it.get("rows") or []) | set(lg.get("rows") or {})
    return bool(rows & ({u} | quoted)) or it.get("kind") == "boundary" and any(touch(u, r) for r in rows)
out, V, notes = [], collections.Counter(), {}
for v in J8["values"]:
    if v["verdict"] != "UNPROVEN": out.append(v); V[v["verdict"]] += 1; continue
    p = v["path"]; u = p.split("/")[0]; val = now[p]
    quoted = {RR[int(re.match(r"line(\d+)", c[4]).group(1)) - 1] for c in v.get("copies", []) if c[2].endswith("reviewed_rows.jsonl") and re.match(r"line\d+", c[4])}
    bad = [n for n in v.get("items_not_listing_it", []) if not item_ok(n, u, quoted)]
    pos, gaps2 = 0, []
    for g, k in v["gaps"]:
        a = val.find(g, pos); pos = a + len(g); gaps2.append([g, k if k != "other" else ("edge_field" if parse2(g, val, a) else "other")])
    ks = {k for g, k in gaps2}; w = dict(v); w["gaps"] = gaps2; w["items_not_listing_it"] = bad; w["quoted_draft_rows"] = sorted(quoted)
    w["verdict"] = "UNPROVEN" if "other" in ks or bad else "PROVEN_TEMPLATE_DATA"; w["finish_v12"] = "item lineage / boundary touch; gap edges inside whole short fields"
    out.append(w); V[w["verdict"]] += 1
rep = dict(J8); rep.update({"schema": "m8_r205a_judge.v9", "finished_by": "finish_v12.py", "from_judge": {"path": J8F, "sha256": hashlib.sha256(Path(J8F).read_bytes()).hexdigest()}, "values": out,
                            "counts": dict(V), "frozen_counts": dict(collections.Counter(o["verdict"] for o in out if o["frozen"]))})
Path(OUT).open("x", encoding="utf-8", newline="\n").write(json.dumps(rep, ensure_ascii=False) + "\n"); print(dict(V), "| frozen", rep["frozen_counts"])
for o in out:
    if o["verdict"] == "UNPROVEN": print("STILL", o["path"], o.get("items_not_listing_it"), [g[:80] for g, k in o["gaps"] if k == "other"])
