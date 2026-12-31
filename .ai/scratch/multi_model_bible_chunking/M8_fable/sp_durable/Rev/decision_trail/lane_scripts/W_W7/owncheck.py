import sys, json, re
sys.path.insert(0, ".")
from w7_lib import *
f = sys.argv[1]
raw = open(f, "rb").read()
assert b"\r" not in raw, "CR found"
G = r"\u0370-\u03ff\u1f00-\u1fff\u2e00-\u2e03"
RUN = re.compile(r"[%s][%s ,\u00b7\u0387]*" % (G, G))
REFD = re.compile(r"\s*\((rp|sbl):Rev\.(\d+)\.(\d+)\)")
bad, n, bound = [], 0, 0
DEP = {k(d["ref"]): d["disclosure_line"] for d in DEPS["departure_list"]}
for line in raw.decode("utf-8").splitlines():
    r = json.loads(line)
    strs = [(fld, r[fld]) for fld in ("boundary_rationale", "strongest_rejected_alternative", "device_notes", "literature_type_guess")]
    strs += [("refs", e) for e in r["boundary_evidence_refs"]] + [("sig", s) for s in r["observed_substrate_signals"]]
    for fld, s in strs:
        for m in RUN.finditer(s):
            q = m.group(0).rstrip(" ,\u00b7\u0387")
            if sum(1 for ch in q if "\u0370" <= ch <= "\u1fff") < 2: continue
            n += 1
            if not (any(q in v for v in RP.values()) or any(q in v for v in SBL.values())):
                bad.append((r["decision_id"], fld, "not byte-exact", q))
            mm = REFD.match(s, m.end())
            if mm:
                x = (int(mm.group(2)), int(mm.group(3))); src = RP if mm.group(1) == "rp" else SBL
                bound += 1
                if q not in src[x]: bad.append((r["decision_id"], fld, "not in bound ref", q, x))
            elif fld == "refs":
                m2 = re.match(r"(rp|sbl|web):Rev\.(\d+)\.(\d+)", s)
                if m2.group(1) == "web": bad.append((r["decision_id"], "greek in web entry", q))
                else:
                    src = RP if m2.group(1) == "rp" else SBL
                    if q not in src[(int(m2.group(2)), int(m2.group(3)))]: bad.append((r["decision_id"], "refs not in own ref", q))
            else:
                bad.append((r["decision_id"], fld, "unbound prose greek", q))
    a, b = r["span"].split("-")
    for x in rng(k(a), k(b)):
        if x in DEP and DEP[x] not in r["device_notes"]: bad.append((r["decision_id"], "departure line missing", x))
print("greek runs", n, "bound in prose", bound, "problems", len(bad))
for b_ in bad: print(b_)
