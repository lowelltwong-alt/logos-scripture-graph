#!/usr/bin/env python3
"""The book-wide orders of Revelation, run over the whole book (E-18), for campaign/_cwo_parity.py. Reads rulings; judges nothing.

Each key lists the places that BREAK an order; an empty list is parity. NARROWER than the rulings: these are the orders a whole-book
file can show. ROWS: every field the whole-book rulings changed has the value they gave it. SEAMS: every boundary that a later judge was
asked about and kept is a boundary of the book, and every row has the span the part rulings accepted. SIDES: in an onset or close tag, or in a sentence
that opens a row's own edge ('Onset, near side of ...'), 'near' names a verse inside the row and 'far' one outside it (class N).
ATTRIBUTION: a row with Greek carries the source line once. Not here, and named in the parameters' limits: the class of paragraph marks,
where seven marks have no conclusion of their own (end review).
usage: python -B cwo_sweep_rev.py <rows.jsonl> --out FILE"""
import hashlib, json, re, sys
from pathlib import Path
sys.dont_write_bytecode = True; BK = Path(__file__).resolve().parents[1]; js = lambda p: json.loads(p.read_bytes().decode("utf-8"))
if __name__ == "__main__":
    if len(sys.argv) != 4 or sys.argv[2] != "--out": raise SystemExit("usage: cwo_sweep_rev.py <rows.jsonl> --out FILE")
    b = Path(sys.argv[1]).read_bytes(); rows = [json.loads(x) for x in b.decode("utf-8").split("\n") if x.strip()]; by = {r["decision_id"]: r for r in rows}; h = {k: [] for k in ("CWO-REV-ROWS", "CWO-REV-SEAMS", "CWO-REV-SIDES", "CWO-REV-ATTRIBUTION")}
    for c in js(BK / "close/reviewed_book_changes.v1.json")["changes"]:
        if by.get(c["row_id"], {}).get(c["field"]) != c["new_value"]: h["CWO-REV-ROWS"].append({"row": c["row_id"], "field": c["field"]})
    P = lambda s: tuple(map(int, re.match(r"Rev\.(\d+)\.(\d+)$", s).groups())); edges = {tuple(map(P, r["span"].split("-"))) for r in rows}; first = {a for a, _ in edges}; last = {z for _, z in edges}
    for f in ("ruling_PBRW2.json", "ruling_PBRW4.json", "ruling_PBRW4B.json"):
        for x in js(BK / "review/coverage" / f)["boundary_rulings"]:
            a, z = [tuple(map(int, q.split(":"))) for q in x["boundary"].split("/")]
            if x["decision"] != "holds" or a not in last or z not in first: h["CWO-REV-SEAMS"].append({"seam": x["boundary"], "ruling": f, "decision": x["decision"]})
    for k in range(1, 11):
        for l in (BK / ("review/accepted/W%d_rows.jsonl" % k)).read_text(encoding="utf-8").splitlines():
            r = json.loads(l)
            if by.get(r["decision_id"], {}).get("span") != r["span"]: h["CWO-REV-SEAMS"].append({"row": r["decision_id"], "span": r["span"]})
    line = js(BK / "rev_device_inventory.json")["attribution"]["greek"]; gk = re.compile("[\\u0370-\\u03ff\\u1f00-\\u1fff]")
    for i, r in by.items():
        a, z = map(P, r["span"].split("-")); t = json.dumps(r, ensure_ascii=False)
        if gk.search(t) and t.count(line) != 1: h["CWO-REV-ATTRIBUTION"].append({"row": i, "attribution_lines": t.count(line)})
        for f, v in r.items():
            for s in [v] if isinstance(v, str) else [x for x in v if isinstance(x, str)] if isinstance(v, list) else []:
                m = re.match(r"(?:rp|sbl|web):Rev\.(\d+)\.(\d+)\S* \[WARRANT-(?:onset|close):(near|far)\]", s); hit = [((int(m[1]), int(m[2])), m[3], m[0])] if m else []
                for m in re.finditer(r"(?:^|(?<=[.)] ))(?:Onset|Close|Opening edge|Closing edge)[^.:;]{0,40}?\b(near|far) side\b", s):
                    q = re.search(r"\b(\d{1,2})[:.](\d{1,2})\b(?!/)", re.sub(r"\d{1,2}:\d{1,2}/\d{1,2}:\d{1,2}", "", re.split(r"\((?:EXTRACTED|INFERRED|MEASURED|REPORTED)\)\. ", s[m.end():m.end() + 400])[0]))
                    if q: hit.append(((int(q[1]), int(q[2])), m[1], s[m.start():m.end() + 60]))
                for w, side, words in hit:
                    if (a <= w <= z) != (side == "near"): h["CWO-REV-SIDES"].append({"row": i, "field": f, "words": words})
    Path(sys.argv[3]).write_bytes((json.dumps({"schema": "rev_cwo_sweep.v1", "corpus_sha256": hashlib.sha256(b).hexdigest(), "rows_scanned": len(rows), **h}, ensure_ascii=False, indent=1) + "\n").encode("utf-8"))
