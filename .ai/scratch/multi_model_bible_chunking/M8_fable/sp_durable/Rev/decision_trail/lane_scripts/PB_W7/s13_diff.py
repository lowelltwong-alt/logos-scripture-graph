# PB W7: for chosen corrections, the word-level change of every source finding's text, and the ruling sentences that say what is installed.
# usage: s13_diff.py OUTNAME key [key ...]
import difflib, json, os, re, sys
sys.argv, ARGS = sys.argv[:1] + ["none"], sys.argv[1:]
import s07_build as M

L = []
P = lambda *a: L.append(" ".join(str(x) for x in a))


def wdiff(a, b):
    A, B = a.split(" "), b.split(" ")
    out = []
    for tag, i1, i2, j1, j2 in difflib.SequenceMatcher(None, A, B, autojunk=False).get_opcodes():
        if tag != "equal":
            out.append("<%s> -> <%s>" % (" ".join(A[i1:i2]), " ".join(B[j1:j2])))
    return "; ".join(out)


res, corr, problems, after = M.apply_all()
bykey = {c["key"]: c for c in corr}
rul = {r["finding_id"]: r for _, r in M.all_rulings()}
for k in ARGS[1:]:
    c = bykey[k]
    P("=====", k, "| installed from:", [f for f in M.FRAGS if f["row_id"] == c["row_id"]][0] and
      [x.get("use", "BOSS text") for fr in M.FRAGS for x in fr.get("corrections", []) if x["key"] == k][0])
    if isinstance(c["old"], str):
        P("  installed change:", wdiff(c["old"], c["new"]))
    for fid in c["from_findings"]:
        ec = M.F[fid][1].get("exact_correction") or {}
        if isinstance(ec.get("old"), str):
            P("  --", fid, "change:", wdiff(ec["old"], ec["new"]))
        else:
            P("  --", fid, "no string text")
        for s in re.split(r"(?<=[.;]) ", rul[fid]["reason"]):
            if re.search(r"install|replacement|text", s):
                P("       says:", s)
M.wr(os.path.join(M.WORK, ARGS[0]), "\n".join(L) + "\n")
print("wrote", ARGS[0], "lines", len(L))
