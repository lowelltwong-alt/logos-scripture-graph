#!/usr/bin/env python3
"""Merge the three John boss lane records (BOSS_A, BOSS_B, BOSS_C) into the one boss record the close spec pins.

Nothing is reworded: conditions are copied verbatim from BOSS_A (the only lane that tests them); rows, findings,
reported_where_measured, escalations and uncertainties are copied from each lane with the lane named; `overall` and
`verdict` are computed here. Each lane's verdicts are REPORTED by that lane; the merge itself is MEASURED by this script.
It refuses: a lane record that is not at its pinned path, lanes that read different rows bytes, a row id missing or
given twice against the rows file, a row outside its lane's slice, conditions in BOSS_B or BOSS_C, BOSS_A conditions
other than exactly the extract's ids, and an output that exists with different bytes.

usage: merge_boss_john.py [--check]
"""
import hashlib
import json
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
HERE = Path(__file__).resolve().parent
REVIEW = HERE.parent
SP = REVIEW.parents[1]
ROWS = SP / "John" / "fixup" / "draft_rows_fixup6_applied.jsonl"
COND = HERE / "boss_conditions_effective.v1.json"
OUT = REVIEW / "john_boss_audit.v1.json"
LANES = (("BOSS_A", "john_boss_audit_A.json", ("W1", "W2", "W3")),
         ("BOSS_B", "john_boss_audit_B.json", ("W4", "W5", "W6")),
         ("BOSS_C", "john_boss_audit_C.json", ("W7", "W8", "W9")))
sha = lambda b: hashlib.sha256(b).hexdigest()  # noqa: E731


def build():
    rows_raw = ROWS.read_bytes()
    ids = [json.loads(l)["writer_decision_id"] for l in rows_raw.decode("utf-8").splitlines() if l.strip()]
    want = [c["id"] for c in json.loads(COND.read_text(encoding="utf-8"))["conditions"]]
    recs, lane_meta, rows, rwm, esc, unc = {}, [], [], [], [], []
    for lane, name, parts in LANES:
        raw = (REVIEW / name).read_bytes()
        d = json.loads(raw.decode("utf-8"))
        recs[lane] = d
        rf = d.get("rows_file") or {}
        got = rf.get("sha256") or rf.get("digest")
        if got != sha(rows_raw):
            raise SystemExit("REFUSED: %s read rows bytes %r, not the rows file" % (lane, got))
        conds = d.get("conditions") or []
        if lane != "BOSS_A" and conds:
            raise SystemExit("REFUSED: %s gives conditions" % lane)
        if lane == "BOSS_A" and [c.get("id") for c in conds] != want:
            raise SystemExit("REFUSED: BOSS_A conditions are %r, not %r" % ([c.get("id") for c in conds], want))
        for r in d.get("rows") or []:
            if r.get("row", "").split("-")[0] not in parts:
                raise SystemExit("REFUSED: %s gives row %s outside its slice" % (lane, r.get("row")))
            rows.append(dict(r, lane=lane))
        rwm += [{"lane": lane, "item": x} for x in d.get("reported_where_measured") or []]
        esc += [{"lane": lane, "item": x} for x in d.get("escalations") or []]
        unc += [{"lane": lane, "item": x} for x in d.get("unresolved_uncertainty") or []]
        lane_meta.append({"lane": lane, "path": "sp_durable/John/review/" + name, "sha256": sha(raw),
                          "attempt_id": d.get("attempt_id"), "execution_id": d.get("execution_id"),
                          "verdict": d.get("verdict"), "slice": d.get("slice"), "rows": len(d.get("rows") or [])})
    got_ids = [r["row"] for r in rows]
    if sorted(got_ids) != sorted(ids) or len(set(got_ids)) != len(got_ids):
        missing = sorted(set(ids) - set(got_ids))
        raise SystemExit("REFUSED: rows given %d, distinct %d, rows file %d; missing %r"
                         % (len(got_ids), len(set(got_ids)), len(ids), missing[:5]))
    order = {i: n for n, i in enumerate(ids)}
    rows.sort(key=lambda r: order[r["row"]])
    conditions = recs["BOSS_A"]["conditions"]
    met = sum(1 for c in conditions if c.get("verdict") == "MET")
    ret = [r["row"] for r in rows if r.get("verdict") == "RETURN"]
    conf = sum(1 for r in rows if r.get("verdict") == "CONFIRM")
    if conf + len(ret) != len(rows):
        raise SystemExit("REFUSED: a row verdict is neither CONFIRM nor RETURN")
    verdict = "CONFIRM" if met == len(conditions) and not ret else "RETURN"
    sev = {}
    for r in rows:
        for f in r.get("findings") or []:
            sev[f.get("severity")] = sev.get(f.get("severity"), 0) + 1
    d = {"attempt_id": "john_boss_audit_merged_a1", "execution_id": "john_boss_audit_merged_a1#e1", "verdict": verdict,
         "book": "John", "role": "boss_audit",
         "tier": "each lane's verdicts REPORTED by that lane; copied verbatim and computed by John/review/boss/merge_boss_john.py (MEASURED)",
         "rows_file": {"path": "sp_durable/John/fixup/draft_rows_fixup6_applied.jsonl", "sha256": sha(rows_raw)},
         "conditions_file": {"path": "sp_durable/John/review/boss/boss_conditions_effective.v1.json", "sha256": sha(COND.read_bytes())},
         "lane_records": lane_meta, "conditions": conditions, "rows": rows,
         "reported_where_measured": rwm, "escalations": esc,
         "overall": {"verdict": verdict, "conditions_met": met, "conditions_total": len(conditions),
                     "rows_confirm": conf, "rows_return": len(ret), "returned_rows": ret, "findings_by_severity": sev},
         "unresolved_uncertainty": unc}
    return (json.dumps(d, ensure_ascii=False, indent=1) + "\n").encode("utf-8"), d


def main():
    data, d = build()
    if "--check" in sys.argv:
        same = OUT.is_file() and OUT.read_bytes() == data
        print("MATCH" if same else "DIFFERS")
        sys.exit(0 if same else 1)
    if "--dry-run" in sys.argv:
        print(json.dumps(d["overall"], ensure_ascii=False))
        return
    if OUT.exists() and OUT.read_bytes() != data:
        raise SystemExit("REFUSED: %s exists with different bytes" % OUT.name)
    OUT.write_bytes(data)
    print(json.dumps({"sha256": sha(data), "bytes": len(data), "overall": d["overall"]}, ensure_ascii=False))


if __name__ == "__main__":
    main()
