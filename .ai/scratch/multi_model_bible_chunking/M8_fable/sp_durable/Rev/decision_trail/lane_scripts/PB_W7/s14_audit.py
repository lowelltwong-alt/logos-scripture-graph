# PB W7: audit that each ruling's statement of which text is installed names the text actually installed.
import json, os, re, sys
sys.argv = sys.argv[:1] + ["none"]
import s07_build as M

L = []
P = lambda *a: L.append(" ".join(str(x) for x in a))
ID = re.compile(r"\bL(?:1F|2O|1|2)-W7-\d{3}\b")
LANE = re.compile(r"\b(L1F|L2O|L1|L2)(?:'s|\b)")
flags = 0
for fr in M.FRAGS:
    rul = {r["finding_id"]: r for r in fr["rulings"]}
    keys = {c["key"]: c for c in fr.get("corrections", [])}
    for r in fr["rulings"]:
        if r["disposition"] == "correction":
            c = keys[r["ref"]]
            if r["finding_id"] not in c["from_findings"]:
                P("REF-MEMBERSHIP", r["finding_id"], "points to", c["key"], "which does not list it")
                flags += 1
    for c in fr.get("corrections", []):
        use = c.get("use")
        for fid in c["from_findings"]:
            for s in re.split(r"(?<=[.;]) ", rul[fid]["reason"]):
                if "install" not in s:
                    continue
                ids = set(ID.findall(s))
                lanes = set(LANE.findall(s))
                bad = False
                if use is None:
                    bad = True          # BOSS text: show every install sentence for reading
                elif ids:
                    bad = use not in ids and not (fid == use and not (ids - {fid}))
                elif lanes:
                    bad = M.F[use][0] not in lanes
                else:
                    bad = fid != use and "not installed" not in s
                if bad:
                    P("CHECK", c["key"], "use=%s" % use, "|", fid, "says:", s)
                    flags += 1
M.wr(os.path.join(M.WORK, "audit.txt"), "\n".join(L) + "\n")
print("wrote audit.txt lines", len(L), "| flagged", flags)
