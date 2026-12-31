import json, re, collections
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
W = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_L1_W6\work"
out = open(W + r"\s6_report.txt", "w", encoding="utf-8", newline="\n")
def P(*a): print(*a, file=out)
def kk(s):
    m = re.search(r"(\d+)[:.](\d+)$", str(s)); return (int(m[1]), int(m[2])) if m else None
rows = [json.loads(l) for l in open(W + r"\W6_rows.jsonl", encoding="utf-8") if l.strip()]
rep = json.load(open(W + r"\W6_rows.jsonl.validator_report.json", encoding="utf-8"))
P("report keys:", list(rep.keys()))
members = rep.get("members") or rep.get("results") or {}
P("members type", type(members).__name__, list(members)[:20] if isinstance(members, dict) else len(members))
for name in ("universals", "register"):
    m = members.get(name) if isinstance(members, dict) else None
    if m is None: continue
    s = json.dumps(m, ensure_ascii=False)
    P("==", name, "len", len(s), "keys", list(m.keys()) if isinstance(m, dict) else type(m).__name__)
    # find flag lists
    def walk(o, path=""):
        if isinstance(o, dict):
            for k, v in o.items(): walk(v, path + "/" + k)
        elif isinstance(o, list) and o and isinstance(o[0], (dict, str)):
            c = collections.Counter()
            for e in o:
                if isinstance(e, dict):
                    c[str(e.get("rule") or e.get("kind") or e.get("check") or e.get("type") or e.get("code") or list(e.keys())[:3])] += 1
                else: c[str(e)[:80]] += 1
            P("  list", path, len(o), c.most_common(12))
            for e in o[:3]: P("    ex", json.dumps(e, ensure_ascii=False)[:300])
    walk(m)
P("== citation_sweep stdout")
P(open(W + r"\t_csweep.txt", encoding="utf-8", errors="replace").read()[:2924])
dv = json.load(open(SP + r"\Rev\rev_device_inventory.json", encoding="utf-8"))
for key, f in dv["formulae"].items():
    vs = [v for v in f.get("verses_rp", []) if kk(v) and (11, 14) <= kk(v) <= (14, 1)]
    if vs: P("FORM", key, "fam", f.get("family"), vs, "pos", json.dumps({k: v for k, v in (f.get("positions_rp") or {}).items() if kk(k) and (11, 14) <= kk(k) <= (14, 1)}, ensure_ascii=False)[:160] if isinstance(f.get("positions_rp"), dict) else "")
dec = re.compile(r"(?<!Rev\.)(?<![\d.])\d+\.\d+")
for r in rows:
    for fld in ("boundary_rationale", "strongest_rejected_alternative", "device_notes", "literature_type_guess"):
        for m in dec.finditer(r[fld]):
            P("DEC", r["decision_id"], fld, r[fld][max(0, m.start() - 30): m.end() + 10])
    for e in r["boundary_evidence_refs"]:
        if re.match(r"^\w+:Rev\.\d+\.\d+-Rev", e) and re.search("[\u0370-\u03FF\u1F00-\u1FFF]", e):
            P("RANGE_GREEK", r["decision_id"], e[:120])
out.close(); print("done")
