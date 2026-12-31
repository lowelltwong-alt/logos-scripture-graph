"""Findings a judge rejected or settled against a reviewer, for the parts whose judge was not shown all of the reviewers' step notes (parent's order, 2026-12-21).
The whole-book ruling opens the step notes of the rows listed. Each item: the finding (row, verses, what), the ruling and its reason, and where the notes stand."""
import collections, json, sys
from pathlib import Path
R = Path(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Rev"); J = lambda p: json.loads((R / p).read_text(encoding="utf-8"))
cov = {o["part"]: o for o in J("review/coverage/read_coverage_rev.v1.json") if o["lane"] == "PB"}; out = []; tab = []
for P in ("W3", "W5", "W6", "W8", "W9", "W10"):
    r = J("review/landed/ruling_PB_%s.json" % P); spans = {x["decision_id"]: x["span"] for x in map(json.loads, (R / ("writer_landed/%s/%s_rows.jsonl" % (P, P))).read_text(encoding="utf-8").splitlines())}
    lens = {l: J("review/landed/lens_%s_%s.json" % (l, P)) for l in ("L1", "L1F", "L2", "L2O")}; F = {f["id"]: (l, f) for l, d in lens.items() for f in d["findings"]}; disp = collections.Counter(x["disposition"] for x in r["rulings"])
    items = [(x["finding_id"], x["disposition"], x["reason"], "finding") for x in r["rulings"] if x["disposition"] == "dismissed"]
    lay = [x for x in r.get("layer_rulings", []) if x["ruling"] == "dismissed" or (x["what"] == "DISAGREEMENT" and x["ruling"] != "for_fable_end_review")]
    for fid, d, why, k in items:
        l, f = F.get(fid, (None, {})); out.append({"part": P, "kind": k, "finding_id": fid, "lane": l, "row_id": f.get("row_id"), "verses": spans.get(f.get("row_id")), "finding": f.get("evidence") or f, "ruling": d, "reason": why, "step_notes": "Rev/review/landed/lens_%s_%s.json, rows_checked, row_id %s" % (l, P, f.get("row_id"))})
    for x in lay: out.append({"part": P, "kind": "layer_ruling", "finding_id": x.get("finding_ids"), "lane": x.get("lane"), "row_id": x.get("row_id"), "verses": spans.get(x.get("row_id")), "finding": x.get("claim"), "what": x["what"], "ruling": x["ruling"], "reason": x["reason"], "step_notes": "Rev/review/landed/lens_L2_%s.json and lens_L2O_%s.json, rows_checked, row_id %s" % (P, P, x.get("row_id"))})
    tab.append((P, dict(disp), "dismissed", len(items), "layer settled", len(lay), {k: v for k, v in cov[P].items() if k.startswith("checks_")}))
Path("settled_against.v2.json").write_text(json.dumps({"made_by": "settled_against_v2.py", "why": "R48 follow-up: judges of parts 3, 5, 6, 8, 9 and 10 saw every finding but only part of the reviewers' step notes", "items": out}, ensure_ascii=False, indent=1) + "\n", encoding="utf-8", newline="\n")
for t in tab: print(*t)
print(len(out), "items; no verses:", sum(not o["verses"] for o in out)); [print("  ", o["part"], o["kind"][:7], o["finding_id"], o["verses"], "|", str(o["reason"])[:150]) for o in out[:40]]
