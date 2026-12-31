import json, re, sys, difflib
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
W = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_L2_W5\work"
sys.path.insert(0, SP + r"\Rev\tools")
import rev_lib
wit = rev_lib.load_witnesses()
RP, SBL, WEB = wit["rp"], wit["sbl"], wit["web"]
skel = rev_lib.skeleton
pm = json.load(open(SP + r"\Rev\pmarks_Rev.json", encoding="utf-8"))
dep = json.load(open(SP + r"\Rev\rev_web_departures.v1.json", encoding="utf-8"))
inv = json.load(open(SP + r"\Rev\rev_device_inventory.json", encoding="utf-8"))
plan = json.load(open(SP + r"\Rev\strategy_plan_Rev.json", encoding="utf-8"))
rows = [json.loads(l) for l in open(W + r"\W5_rows.jsonl", encoding="utf-8").read().split("\n") if l.strip()]
out = []
P = out.append
def k(r):
    m = re.match(r"Rev\.(\d+)\.(\d+)$", r); return (int(m.group(1)), int(m.group(2)))
ORDER = sorted(RP.keys())
IDX = {v: i for i, v in enumerate(ORDER)}
def vr(a, b): return ORDER[IDX[a]:IDX[b] + 1]
rp_starts = set(k(r) for r in pm["rp_paragraph_starts"])
web_starts = set(k(r) for r in pm["web_paragraph_starts"])
sbl_sites = {k(r): v for r, v in pm["sbl_variant_sites"].items()}
diffs = set(k(r) if isinstance(r, str) else k(r.get("ref")) for r in pm["rp_sbl_differences"])
mid = {k(r): v for r, v in pm["rp_paragraph_midverse_offsets"].items()}
G = "\u0370-\u03ff\u1f00-\u1fff"
RUN = re.compile("[%s](?:[%s\\s,.;\u00b7\u0387\u2019\u02bc\u1fbd\u2e00-\u2e05]*[%s])?" % (G, G, G))
TOK = re.compile(r"\(?\b(rp|sbl|web):Rev\.(\d+)\.(\d+)\)?")
SIG = "\u2e00\u2e01\u2e02\u2e03\u2e04\u2e05"
def sbl_fit(q, v):
    """is q's skeleton contiguous in SBL verse v; do the matched SBL words carry a sign; is the match inside a span"""
    qs = skel(q).split(); words = SBL[v].split(); ws = [skel(w).strip() for w in words]
    pairs = [(i, s) for i, w in enumerate(ws) for s in w.split()]
    seq = [s for _, s in pairs]
    for a in range(len(seq) - len(qs) + 1):
        if seq[a:a + len(qs)] == qs:
            wi = sorted(set(i for i, _ in pairs[a:a + len(qs)]))
            signs = [words[i] for i in wi if any(c in SIG for c in words[i])]
            before = " ".join(words[:wi[0]])
            depth = before.count("\u2e02") - before.count("\u2e03")
            return True, len(signs), depth > 0, (wi[0], wi[-1])
    return False, 0, False, None
allstr = 0; bad = 0
P("## DEPARTURES in part: " + json.dumps([d for d in dep["departure_list"] if (8, 6) <= k(d["ref"]) <= (11, 14)], ensure_ascii=False))
P("## PLAN keys: " + str(list(plan.keys())))
for key in plan:
    s = json.dumps(plan[key], ensure_ascii=False)
    if any(t in s for t in ("P16", "P17", "P18", "P19")) and key not in ("parts",):
        if isinstance(plan[key], list):
            for it in plan[key]:
                s2 = json.dumps(it, ensure_ascii=False)
                if any(t in s2 for t in ("P16", "P17", "P18", "P19")): P("PLAN %s: %s" % (key, s2[:900]))
        else: P("PLAN %s: %s" % (key, s[:600]))
# device constants
csc = inv.get("citation_sweep_constants", {})
P("## DEVICE pairs in 8:5..11:15")
for name, val in csc.items():
    if not name.endswith("_PAIRS") or not isinstance(val, list): continue
    hit = [p for p in val if isinstance(p, list) and len(p) == 2 and (8, 5) <= tuple(p) <= (11, 15)]
    if hit: P("  %s: %s" % (name, " ".join("%d:%d" % tuple(p) for p in hit)))
P("  (csc sample types: %s)" % str([(n, type(v).__name__) for n, v in list(csc.items())[:6]]))
# witness diff
P("## RP vs SBL word diffs (raw words with indices), verses 8:5..11:15; signs: " )
for v in vr((8, 5), (11, 15)):
    a, b = RP[v].split(), SBL[v].split()
    sa, sb = [skel(x).strip() for x in a], [skel(x).strip() for x in b]
    ops = [o for o in difflib.SequenceMatcher(None, sa, sb, autojunk=False).get_opcodes() if o[0] != "equal"]
    line = "%d:%d %s rp_par=%s web_par=%s sbl_sites=%s rpN=%d sblN=%d" % (v[0], v[1], "DIFF" if v in diffs else "same", v in rp_starts, v in web_starts, sbl_sites.get(v), len(a), len(b))
    for o in ops:
        line += " || %s rp[%d:%d]=%s ~ sbl[%d:%d]=%s" % (o[0], o[1], o[2], " ".join(a[o[1]:o[2]]), o[3], o[4], " ".join(b[o[3]:o[4]]))
    P(line)
    if bool(ops) != (v in diffs): P("   !! diff-list mismatch at %s" % str(v))
    if v in mid: P("   midverse pilcrow offsets %s" % mid[v])
for r in rows:
    a, b = r["span"].split("-"); a, b = k(a), k(b)
    span = vr(a, b); prev = ORDER[IDX[a] - 1]; nxt = ORDER[IDX[b] + 1]
    P("\n" + "=" * 100)
    P("ROW %s span %s unit_type=%s conf=%s parent=%s idx=%s wdid=%s att=%s lang=%s status=%s na=%s wj=%s ff=%s tags=%s" % (r["decision_id"], r["span"], r["unit_type"], r["confidence"], r["parent_collection"], r["chunk_index_in_book"], r["writer_decision_id"], r["writer_attempt_id"], r["language"], r["review_status"], r["non_authorizing"], r["wj_or_red_letter_considered"], r["frontier_flag_considered"], r["strong_or_hebrew_tags_used"]))
    P("LIT: " + r["literature_type_guess"])
    P("RATIONALE: " + r["boundary_rationale"])
    for e in r["boundary_evidence_refs"]: P("REF: " + e)
    P("RIVAL: " + r["strongest_rejected_alternative"])
    P("SIGNALS: " + str(r["observed_substrate_signals"]))
    P("NOTES: " + r["device_notes"])
    P("-- TRUTH marks: RP pilcrow starts in [first..last+1]: %s | SBL sign verses in span: %s | next-verse sign: %s | WEB par starts: %s | diff verses in span: %s" % (
        ["%d:%d" % v for v in span + [nxt] if v in rp_starts], ["%d:%d" % v for v in span if v in sbl_sites], nxt in sbl_sites,
        ["%d:%d" % v for v in span + [nxt] if v in web_starts], ["%d:%d" % v for v in span if v in diffs]))
    P("-- SEAM onset: prev %d:%d RP tail: ...%s" % (prev[0], prev[1], RP[prev][-110:]))
    P("   first %d:%d RP head: %s..." % (a[0], a[1], RP[a][:110]))
    P("   first SBL head: %s..." % SBL[a][:110])
    P("-- SEAM close: last %d:%d RP tail: ...%s" % (b[0], b[1], RP[b][-110:]))
    P("   next %d:%d RP head: %s..." % (nxt[0], nxt[1], RP[nxt][:110]))
    # greek runs
    fields = [("boundary_rationale", r["boundary_rationale"]), ("strongest_rejected_alternative", r["strongest_rejected_alternative"]), ("device_notes", r["device_notes"]), ("literature_type_guess", r["literature_type_guess"]), ("parent_collection", r["parent_collection"])]
    fields += [("boundary_evidence_refs[%d]" % i, e) for i, e in enumerate(r["boundary_evidence_refs"])]
    fields += [("observed_substrate_signals[%d]" % i, e) for i, e in enumerate(r["observed_substrate_signals"])]
    n = 0
    for fname, text in fields:
        head = TOK.match(text) if fname.startswith("boundary_evidence_refs") else None
        for m in RUN.finditer(text):
            q = m.group(0); n += 1; allstr += 1
            t = TOK.search(text, m.end(), m.end() + 30)
            if t and text[m.end():t.start()].strip() in ("", ","): space, v = t.group(1), (int(t.group(2)), int(t.group(3)))
            elif head: space, v = head.group(1), (int(head.group(2)), int(head.group(3)))
            else: space, v = None, None
            src = {"rp": RP, "sbl": SBL}.get(space)
            okb = bool(src) and v in src and q in src[v]
            warrant = "WARRANT" in text[:60] if head else False
            note = ""
            if not okb:
                bad += 1
                note = " !!NOT-IN-CITED cited=%s:%s rp_verses=%s sbl_verses=%s" % (space, v, [x for x in ORDER if q in RP[x]][:4], [x for x in sorted(SBL) if q in SBL[x]][:4])
            if space == "rp" and v in SBL and (v in diffs or v in sbl_sites):
                c, s, ins, pos = sbl_fit(q, v)
                dis = ("sbl:Rev.%d.%d" % v) in json.dumps(r, ensure_ascii=False)
                if (not c) or s or ins:
                    note += " [SBL contiguous=%s signs_on_words=%d inside_span=%s sblwords=%s row_has_sbl_token=%s]" % (c, s, ins, pos, dis)
            if note: P("GREEK %s%s %s:%s <%s>%s" % (fname, " W" if warrant else "", space, v, q, note))
    P("-- greek runs in row: %d" % n)
    # web quotes
    for fname, text in fields:
        for m in re.finditer("\u201c([^\u201d]*)\u201d", text):
            q = m.group(1); t = TOK.search(text, m.end(), m.end() + 30)
            v = (int(t.group(2)), int(t.group(3))) if t and t.group(1) == "web" else None
            ok1 = v is not None and (q in WEB[v] or rev_lib.web_quote_found(q, [WEB[v]]))
            exact = v is not None and q in WEB[v]
            P("WEBQ %s web:%s ok=%s exact=%s <%s>" % (fname, v, ok1, exact, q[:120]))
    sblt = sorted(set(m.group(0) for m in re.finditer(r"sbl:Rev\.\d+\.\d+", json.dumps(r, ensure_ascii=False))))
    P("-- sbl tokens in row: %s" % sblt)
P("\n## TOTAL greek runs %d, failures %d" % (allstr, bad))
for name, path, key in (("T1B", SP + r"\Rev\phase0_landed\T1B\t1_ruling_t1b.json", "writer_brief_rules"), ("T3B", SP + r"\Rev\phase0_landed\T3B\t3_ruling_t3b.json", "writer_brief_bindings"), ("FXB", SP + r"\Rev\phase0_landed\FXB\fx_ruling_fxb.json", "writer_brief_bindings")):
    val = json.load(open(path, encoding="utf-8"))[key]
    P("\n## %s %s (%s, %d)" % (name, key, type(val).__name__, len(val)))
    items = val if isinstance(val, list) else list(val.items())
    for it in items: P("  - " + json.dumps(it, ensure_ascii=False)[:700])
open(W + r"\s02_out.txt", "w", encoding="utf-8", newline="\n").write("\n".join(out) + "\n")
print("lines", len(out), "greek runs", allstr, "failures", bad)
