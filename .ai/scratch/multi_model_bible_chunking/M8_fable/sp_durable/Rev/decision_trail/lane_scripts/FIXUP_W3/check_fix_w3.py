"""check_fix_w3.py ROWS: collation, quotation counts, diff against the landed rows by span, exact spans of the orders."""
import json, re, sys
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Rev"
W = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_FIXUP_W3\work"
sys.path.insert(0, SP + r"\tools")
import rev_lib
def load(fn):
    d = {}
    for l in open(SP + "\\" + fn, encoding="utf-8"):
        if "\t" in l:
            k, t = l.rstrip("\n").split("\t", 1); d[k] = t
    return d
T = {"rp": load("Rev_rp.txt"), "sbl": load("Rev_sbl.txt")}
WEB = rev_lib.load_web_clean()
old = [json.loads(l) for l in open(W + r"\landed_copy.jsonl", encoding="utf-8")]
raw = open(sys.argv[1], "rb").read()
new = [json.loads(l) for l in raw.decode("utf-8").splitlines()]
G = "\u0370-\u03ff\u1f00-\u1fff\u2e00-\u2e03\u0300-\u036f\u2019\u02bc"
QRUN = re.compile("[%s]+(?:[ ,.;\u00b7\u0387]+[%s]+)*" % (G, G))
def strs(r):
    for k, v in r.items():
        for i, x in enumerate(v if isinstance(v, list) else [v]):
            if isinstance(x, str): yield k, i, x
res = {"cr": raw.count(b"\r"), "rows": len(new), "bad_greek": [], "bad_cited": [], "bad_web": [], "counts": {}}
oldq = {q for r in old for _, _, x in strs(r) for q in QRUN.findall(x)}
newq = set()
for r in new:
    g = w = 0
    for k, i, x in strs(r):
        lead = re.match(r"(rp|sbl):(Rev\.\d+\.\d+)", x) if k == "boundary_evidence_refs" else None
        for mm in QRUN.finditer(x):
            q = mm.group(0); g += 1
            if q not in oldq: newq.add(q)
            if not any(q in t for d in T.values() for t in d.values()): res["bad_greek"].append((r["decision_id"], k, i, q))
            tok = re.match(r"[,.;\u00b7]? \((rp|sbl):(Rev\.\d+\.\d+)\)", x[mm.end():])
            f, v = tok.groups() if tok else (lead.groups() if lead else (None, None))
            if f is None or q not in T[f][v]: res["bad_cited"].append((r["decision_id"], k, i, q, f, v))
        for mm in re.finditer("\u201c([^\u201d]*)\u201d(?: \\(web:Rev\\.(\\d+)\\.(\\d+)\\))?", x):
            w += 1
            if not mm.group(2) or not rev_lib.web_quote_found(mm.group(1), [WEB[(int(mm.group(2)), int(mm.group(3)))]]): res["bad_web"].append((r["decision_id"], mm.group(0)))
    said = re.findall(r"Quotation check: (\d+) Greek and (\d+) WEB", r["device_notes"])
    res["counts"][r["span"]] = {"measured": [g, w], "said": [int(a) for a in said[0]], "ok": [int(a) for a in said[0]] == [g, w]}
res["new_quotes"] = sorted(newq)
# diff by span
osp = {r["span"]: r for r in old}
idf = {"decision_id", "chunk_index_in_book", "writer_decision_id"}
named = {"Rev.5.1-Rev.5.10": {"boundary_evidence_refs", "device_notes", "strongest_rejected_alternative"}, "Rev.5.11-Rev.5.14": {"boundary_rationale", "boundary_evidence_refs", "strongest_rejected_alternative"}}
merged_named = {"span", "boundary_rationale", "boundary_evidence_refs", "strongest_rejected_alternative", "device_notes", "observed_substrate_signals", "literature_type_guess", "confidence"}
diff = {}; illegal = []
for r in new:
    o = osp.get(r["span"], old[0]); ch = [k for k in o if o[k] != r[k]]
    assert list(o) == list(r) and len(r) == 23
    ok = (merged_named if r["span"] not in osp else named[r["span"]]) | (idf if r["span"] in osp else set())
    diff[r["span"]] = ch; illegal += [(r["span"], k) for k in ch if k not in ok]
for s, ix in (("Rev.5.1-Rev.5.10", {7, 8, 11}), ("Rev.5.11-Rev.5.14", {7})):
    a, b = osp[s]["boundary_evidence_refs"], next(r for r in new if r["span"] == s)["boundary_evidence_refs"]
    assert len(a) == len(b); illegal += [(s, "ref", i) for i in range(len(a)) if a[i] != b[i] and i not in ix]
m = new[0]; inh = [k for k in old[0] if k not in merged_named | idf]
illegal += [("merged-inherit", k) for k in inh if not (m[k] == old[0][k] == old[1][k])]
res["diff"] = diff; res["illegal"] = illegal
orders = json.load(open(SP + r"\review\landed\ruling_PB_W3.json", encoding="utf-8"))["fixup_orders"]
res["spans_still_present"] = [(o["id"], s[:60]) for o in orders for s in o["exact_spans"] for r in new for k, i, x in strs(r) if s in x]
print(json.dumps(res, ensure_ascii=False, indent=0 if len(sys.argv) < 3 else None))
