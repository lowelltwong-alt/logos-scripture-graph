"""Views for the further sitting of the confirm lane on the three byte fixes of the ruling of 2026-12-22 07:08Z (Acts): CR1 on M8-Acts-008, CR3 on M8-Acts-113 and
M8-Acts-120. For each row, every sentence of device_notes that differs between BEFORE (rows_after_fix_lanes.v2.jsonl, what the reader read) and AFTER (v3): the sentence
as the reader read it and as it stands now; then RP, SBLGNT and WEB for every verse those sentences tag. No reasons are given (the ruling: the reader is not told them).
Writes view_CRk.md, items_CRk.json and plan.json (the form build_confirm_launch.py reads) into OUTDIR. Create-only.
usage, from sp_durable: mk_followup_views.py OUTDIR"""
import difflib, hashlib, json, re, sys
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8"); sys.dont_write_bytecode = True
SP = Path.cwd(); sys.path.insert(0, str(SP / "Acts" / "tools")); import acts_lib  # noqa: E402
BEFORE, AFTER = "Acts/fix_pass/applied/rows_after_fix_lanes.v2.jsonl", "Acts/fix_pass/applied/rows_after_fix_lanes.v3.jsonl"
SHARES = {"CR1": ["M8-Acts-008"], "CR3": ["M8-Acts-113", "M8-Acts-120"]}; FIELD = "device_notes"
SPLIT = re.compile(r"(?<=[.!?\]])\s+(?![^«]*»)"); REF = re.compile(r"\((?:rp|sbl|web):Acts\.(\d+)\.(\d+)\)")
rd = lambda p: {r["decision_id"]: r for r in map(json.loads, (SP / p).read_text(encoding="utf-8").splitlines()) if r}  # noqa: E731
b, a = rd(BEFORE), rd(AFTER); W = acts_lib.load_witnesses(); ids = list(a); out = Path(sys.argv[1]); out.mkdir(parents=True, exist_ok=False)
plan, n = {"before": BEFORE, "after": AFTER, "rows_changed": 128, "shares": []}, 170
for sh, rows in SHARES.items():
    parts, items, vs = [], [], set()
    for rid in rows:
        os_, ns_ = SPLIT.split(b[rid][FIELD]), SPLIT.split(a[rid][FIELD]); sm = difflib.SequenceMatcher(None, os_, ns_, autojunk=False)
        pairs = [(" ".join(os_[i1:i2]), " ".join(ns_[j1:j2])) for op, i1, i2, j1, j2 in sm.get_opcodes() if op != "equal"]
        if len(pairs) != 1: raise SystemExit("REFUSED: %s has %d changed sentence groups, not 1" % (rid, len(pairs)))
        n += 1; iid = "I%03d" % n; items.append({"item": iid, "row": rid, "field": FIELD, "kind": "CHANGE"})
        parts.append("=" * 8 + " ROW %s | span %s | row %d of %d\n\nITEM %s | %s | %s\nSENTENCE AS YOU READ IT (OLD): %s\nSENTENCE NOW (NEW): %s"
                     % (rid, a[rid]["span"], ids.index(rid) + 1, len(ids), iid, rid, FIELD, pairs[0][0], pairs[0][1]))
        vs |= {(int(m[1]), int(m[2])) for m in REF.finditer(" ".join(pairs[0]))}
    parts.append("=" * 8 + " WITNESS LINES (RP, SBLGNT, WEB)")
    for v in sorted(vs): parts.append("Acts.%d.%d\n  RP: %s\n  SBLGNT: %s\n  WEB: %s" % (v + (W["rp"].get(v, "(no verse in RP)"), W["sbl"].get(v, "(no verse in SBLGNT)"), W["web"].get(v, "(no verse in WEB)"))))
    t = ("\n\n".join(parts) + "\n").encode("utf-8"); (out / ("view_%s.md" % sh)).write_bytes(t)
    (out / ("items_%s.json" % sh)).write_bytes((json.dumps(items, ensure_ascii=False, indent=1) + "\n").encode("utf-8"))
    plan["shares"].append({"share": sh, "rows": "%s..%s" % (rows[0], rows[-1]), "n_rows": len(rows), "n_items": len(items), "chars": len(t.decode("utf-8")), "view_sha256": hashlib.sha256(t).hexdigest()})
(out / "plan.json").write_bytes((json.dumps(plan, ensure_ascii=False, indent=1) + "\n").encode("utf-8"))
print(json.dumps([(s["share"], s["n_items"], s["chars"]) for s in plan["shares"]]))
