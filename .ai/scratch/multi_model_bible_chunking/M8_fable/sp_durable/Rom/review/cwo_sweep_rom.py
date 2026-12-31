#!/usr/bin/env python3
"""The class-wide orders of Romans, run over the whole book (E-18), for campaign/_cwo_parity.py. Reads rulings; judges nothing.

Romans had no sweep order of the kind a controlling ruling gives; its class orders are the class ruling TB (with N-3 and NG2) and the
row orders and 'no seam' answers of the whole-book ruling BB. Each key below lists the places that BREAK the order; an empty list is
parity. NARROWER than the rulings: these are the orders a whole-book file can show. The arms C1, T, R, S6-a to S6-f and the tag senses of
N-3 are run per part by the part validator and by the suite's role_tokens member; the BOSS record holds those runs.
usage: python -B cwo_sweep_rom.py <rows.jsonl> --out FILE
"""
import hashlib
import json
import re
import sys
from pathlib import Path

sys.dont_write_bytecode = True
BK = Path(__file__).resolve().parents[1]
L = BK / "review" / "landed"


def js(p):
    return json.loads(p.read_bytes().decode("utf-8"))


def main():
    if len(sys.argv) != 4 or sys.argv[2] != "--out":
        raise SystemExit("usage: cwo_sweep_rom.py <rows.jsonl> --out FILE")
    src = Path(sys.argv[1])
    b = src.read_bytes()
    rows = [json.loads(x) for x in b.decode("utf-8").split("\n") if x.strip()]
    by = {r["decision_id"]: r for r in rows}
    line = js(BK / "rom_device_inventory.json")["attribution"]["greek"]
    greek = re.compile("[\\u0370-\\u03ff\\u1f00-\\u1fff]")
    h = {k: [] for k in ("CWO-ROM-TB-A1", "CWO-ROM-TB-S6E", "CWO-ROM-TB-NG2", "CWO-ROM-BB-ROWS", "CWO-ROM-BB-SEAMS")}
    for r in rows:
        t = json.dumps(r, ensure_ascii=False)
        if greek.search(t) and t.count(line) != 1:
            h["CWO-ROM-TB-A1"].append({"row": r["decision_id"], "attribution_lines": t.count(line)})
        for s in js(L / "ruling_TB_BOOK_NG2_amendment.json")["row_rule"]["steps"]:
            if s["old"] in r["device_notes"]:
                h["CWO-ROM-TB-NG2"].append({"row": r["decision_id"], "old": s["old"]})
        if "16.20" in r["span"] and not (r["span"] == "Rom.16.20-Rom.16.20" and r["unit_type"] == "benediction"):
            h["CWO-ROM-TB-S6E"].append({"row": r["decision_id"], "span": r["span"], "unit_type": r["unit_type"]})
    bb, am = js(L / "ruling_BB_BOOK.json"), js(L / "ruling_BB_BOOK_BQ6_amendment.json")
    for c in bb["row_changes_requested"] + am["row_changes_requested"]:
        v = by.get(c["row_id"], {}).get(c["field"], "")
        v = v if isinstance(v, str) else "\n".join(v)
        if v.count(c["new"]) != 1 or (c["old"] not in c["new"] and c["old"] in v):
            h["CWO-ROM-BB-ROWS"].append({"row": c["row_id"], "field": c["field"], "question": c["question_id"]})
    starts = {tuple(re.match(r"Rom\.(\d+)\.(\d+)", r["span"]).groups()): r["decision_id"] for r in rows}
    for s in bb["seams_re_ruled"]:
        e = tuple(s["seam"].split("/")[1].split(":"))
        if e in starts:
            h["CWO-ROM-BB-SEAMS"].append({"row": starts[e], "seam": s["seam"]})
    doc = {"schema": "rom_cwo_sweep.v1", "corpus_sha256": hashlib.sha256(b).hexdigest(), "rows_scanned": len(rows), **h}
    Path(sys.argv[4 - 1]).write_bytes((json.dumps(doc, ensure_ascii=False, indent=1) + "\n").encode("utf-8"))


if __name__ == "__main__":
    main()
