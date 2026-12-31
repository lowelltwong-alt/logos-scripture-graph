import json, os, re, sys
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
W = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_PB_W5\work"
rows = [json.loads(l) for l in open(os.path.join(W, "W5_rows.jsonl"), encoding="utf-8").read().split("\n") if l.strip()]
out = []
for r in rows:
    out.append("=== %s %s conf=%s type=%s parent=%s" % (r["decision_id"], r["span"], r["confidence"], r["unit_type"], r["parent_collection"]))
    out.append("LIT: " + r["literature_type_guess"])
    out.append("RAT: " + r["boundary_rationale"])
    for i, e in enumerate(r["boundary_evidence_refs"]):
        out.append("REF[%d]: %s" % (i, e))
    out.append("ALT: " + r["strongest_rejected_alternative"])
    out.append("SIG: " + json.dumps(r["observed_substrate_signals"], ensure_ascii=False))
    out.append("DEV: " + r["device_notes"])
    out.append("")
open(os.path.join(W, "rows_dump.txt"), "w", encoding="utf-8", newline="\n").write("\n".join(out) + "\n")

fx = []
def load(rel):
    return json.load(open(os.path.join(SP, rel), encoding="utf-8"))
def wit(rel):
    d = {}
    for l in open(os.path.join(SP, rel), encoding="utf-8").read().split("\n"):
        if "\t" in l:
            k, v = l.split("\t", 1); d[k] = v
    return d
rp = wit(r"Rev\Rev_rp.txt"); sbl = wit(r"Rev\Rev_sbl.txt"); web = wit(r"Rev\Rev_web_clean.txt")
for v in ["Rev.8.7", "Rev.8.9", "Rev.9.20", "Rev.10.4", "Rev.10.9", "Rev.10.10", "Rev.11.6", "Rev.11.9", "Rev.11.11", "Rev.11.12", "Rev.11.7", "Rev.11.3", "Rev.9.12", "Rev.11.14", "Rev.8.6"]:
    fx.append("RP  %s %s" % (v, rp[v])); fx.append("SBL %s %s" % (v, sbl[v]))
for v in ["Rev.8.7", "Rev.11.1", "Rev.11.12"]:
    fx.append("WEB %s %s" % (v, web.get(v, "KEYS:%s" % list(web.keys())[:3])))
wraw = open(os.path.join(SP, r"Rev\Rev_web_clean.txt"), encoding="utf-8").read().split("\n")
fx.append("WEB first lines: %r" % wraw[:2])
for l in wraw:
    if re.match(r"\D*(8[.: ]7|11[.: ]1|11[.: ]12)\b", l[:14]):
        fx.append("WEBLINE " + l[:400])
pm = load(r"Rev\pmarks_Rev.json")
fx.append("pmarks keys: %s" % {k: (len(v) if hasattr(v, "__len__") else v) for k, v in pm.items()})
ps = pm.get("rp_paragraph_starts")
def refs_of(x):
    o = []
    for e in (x if isinstance(x, list) else list(x.keys()) if isinstance(x, dict) else []):
        o.append(e if isinstance(e, str) else (e.get("ref") or e.get("verse") or json.dumps(e, ensure_ascii=False)))
    return o
pr = refs_of(ps)
fx.append("rp_paragraph_starts n=%d chapter-first=%d ; ch8-11: %s" % (len(pr), sum(1 for x in pr if x.endswith(".1") and x.count(".") == 2), [x for x in pr if re.match(r"Rev\.(8|9|10|11)\.", x)]))
fx.append("first entry sample: %s" % json.dumps(ps[0] if isinstance(ps, list) else list(ps.items())[0], ensure_ascii=False)[:300])
for k in pm:
    if "sbl" in k or "diff" in k:
        rr = refs_of(pm[k])
        fx.append("%s ch8-11: %s" % (k, [x for x in rr if re.match(r"Rev\.(8|9|10|11)\.", str(x))]))
dep = load(r"Rev\rev_web_departures.v1.json")
fx.append("departures keys: %s" % list(dep.keys()))
for e in dep.get("departure_list", []):
    if e.get("ref") in ("Rev.8.7", "Rev.11.1"):
        fx.append("DEPARTURE: " + json.dumps(e, ensure_ascii=False))
fx.append("departure refs: %s" % [e.get("ref") for e in dep.get("departure_list", [])])
inv = load(r"Rev\rev_device_inventory.json")
fx.append("inventory keys: %s" % list(inv.keys()))
csc = inv.get("citation_sweep_constants", {})
fx.append("csc keys: %s" % list(csc.keys()))
fx.append("family_role: %s" % json.dumps(csc.get("family_role"), ensure_ascii=False))
for k, v in csc.items():
    if k.endswith("_PAIRS"):
        hit = [p for p in v if (p[0] if isinstance(p, list) else 0) in (8, 9, 10, 11)] if isinstance(v, list) else v
        fx.append("%s: %s" % (k, json.dumps(hit, ensure_ascii=False)))
fm = inv.get("formulae", {})
fx.append("formulae type %s n=%d" % (type(fm).__name__, len(fm)))
items = fm.items() if isinstance(fm, dict) else [(f.get("key"), f) for f in fm]
for k, f in items:
    vr = [x for x in f.get("verses_rp", []) if re.match(r"Rev\.(8|9|10|11)\.", x)]
    vs = [x for x in f.get("verses_sbl", []) if re.match(r"Rev\.(8|9|10|11)\.", x)]
    if vr or vs:
        fx.append("F %s family=%s rp=%s%s wd=%s" % (k, f.get("family"), vr, "" if vr == vs else " sbl=%s" % vs, json.dumps(f.get("witness_disagreements"), ensure_ascii=False)[:200]))
fx.append("how_these_are_used: " + json.dumps(inv.get("how_these_are_used"), ensure_ascii=False)[:1500])
plan = load(r"Rev\strategy_plan_Rev.json")
fx.append("plan keys: %s" % list(plan.keys()))
cal = plan.get("cal_no_onset")
if cal:
    fx.append("cal_no_onset keys: %s; verses_web ch8-11: %s" % (list(cal.keys()) if isinstance(cal, dict) else type(cal), [x for x in (cal.get("verses_web", []) if isinstance(cal, dict) else []) if re.match(r"(Rev\.)?(8|9|10|11)[.:]", x)]))
st = open(os.path.join(SP, r"Rev\book_strategy_Rev.md"), encoding="utf-8").read().split("\n")
for i, l in enumerate(st, 1):
    if re.search(r"one-verse|septet formula opens|9:1|8:13|8:6|10:11/11:1|unit_type|vision_report|notice", l, re.I) and not l.startswith("| C"):
        fx.append("STRAT %d: %s" % (i, l[:900]))
open(os.path.join(W, "facts_dump.txt"), "w", encoding="utf-8", newline="\n").write("\n".join(fx) + "\n")
print("rows_dump lines", len(out), "facts lines", len(fx))
