"""change_table.py LIST OUT_MD: every changed row, field by field, old and new, in book order, for the coordinator to read before the install."""
import json, sys
from pathlib import Path
H = Path(__file__).resolve().parent; L = json.loads((H / sys.argv[1]).read_text(encoding="utf-8"))["corrections"]; R = {}
for l in (H.parent / "whole/rows.jsonl").open(encoding="utf-8"): r = json.loads(l); R[r["decision_id"]] = r
order = list(R); v = lambda s: s.replace("Rev.", "").replace(".", ":"); esc = lambda s: str(s).replace("|", "\\|").replace("\n", " / ")
o = ["# Revelation: every change to an accepted row, before the install", "", "%d changes in %d rows. Each 'old' stands once in the row as accepted, or once after the changes above it. Nothing here moves a boundary." % (len(L), len({c["row_id"] for c in L})), ""]
for d in sorted({c["row_id"] for c in L}, key=order.index):
    o += ["## %s" % v(R[d]["span"]), "", "| Change | Field | Old | New | Why |", "|---|---|---|---|---|"] + ["| %d | %s | %s | %s | %s |" % (c["n"], c["field"], esc(c["old"]), esc(c["new"]), esc(c["reason"])) for c in L if c["row_id"] == d] + [""]
Path(sys.argv[2]).write_text("\n".join(o), encoding="utf-8", newline="\n"); print(len(L), "changes", len({c["row_id"] for c in L}), "rows", sum(map(len, o)), "characters")
