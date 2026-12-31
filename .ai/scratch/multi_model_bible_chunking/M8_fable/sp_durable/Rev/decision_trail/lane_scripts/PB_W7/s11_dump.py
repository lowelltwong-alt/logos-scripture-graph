# PB W7: dump chosen corrections with every source finding's own text and my ruling on it.
# usage: s11_dump.py OUTNAME key [key ...] [--sent ROW FIELD WORD]...
import json, os, re, sys
sys.argv, ARGS = sys.argv[:1] + ["none"], sys.argv[1:]
import s07_build as M

L = []
P = lambda *a: L.append(" ".join(str(x) for x in a))
outname = ARGS[0]
rest = ARGS[1:]
sents = []
while "--sent" in rest:
    i = rest.index("--sent")
    sents.append(rest[i + 1:i + 4])
    rest = rest[:i] + rest[i + 4:]
res, corr, problems, after = M.apply_all()
bykey = {c["key"]: c for c in corr}
rul = {r["finding_id"]: r for _, r in M.all_rulings()}
for k in rest:
    c = bykey[k]
    P("=====", k, c["row_id"], c["field"])
    P("  INSTALLED OLD:", c["old"] if isinstance(c["old"], str) else "(list)")
    P("  INSTALLED NEW:", c["new"] if isinstance(c["new"], str) else "(list)")
    for fid in c["from_findings"]:
        ec = M.F[fid][1].get("exact_correction") or {}
        P("  --", fid, "| old:", ec.get("old") if isinstance(ec.get("old"), str) else type(ec.get("old")).__name__)
        P("     new:", ec.get("new") if isinstance(ec.get("new"), str) else type(ec.get("new")).__name__)
        P("     RULING:", rul[fid]["reason"])
for row, field, word in sents:
    v = after[row][field]
    for s in re.split(r"(?<=[.)]) (?=[A-Z])", v):
        if re.search(r"\b%s\b" % re.escape(word), s):
            P("## SENT", row, field, word, "|", s)
M.wr(os.path.join(M.WORK, outname), "\n".join(L) + "\n")
print("wrote", outname, "lines", len(L))
