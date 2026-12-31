#!/usr/bin/env python3
"""Own check for part W3 (brief SELF-CHECK step 4): every Greek run in the rows is a byte substring of one verse of
Rev_rp.txt or Rev_sbl.txt (signs kept), every curly-quoted WEB span is a substring of one WEB verse, the departure line
of 5:10 stands verbatim in its row, and the attribution lines stand in every row. Prints counts; exit 1 on any miss."""
import json
import re
import sys
from pathlib import Path

sys.dont_write_bytecode = True
REV = Path(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Rev")
sys.path.insert(0, str(REV / "tools"))
import rev_lib as RL  # noqa: E402

W = RL.load_witnesses()
INV = json.loads((REV / "rev_device_inventory.json").read_text(encoding="utf-8"))
DEP = {e["ref"]: e["disclosure_line"] for e in
       json.loads((REV / "rev_web_departures.v1.json").read_text(encoding="utf-8"))["departure_list"]}
GL = "\u0370-\u03ff\u1f00-\u1fff"
SG = "\u2e00-\u2e0f"
RUN = re.compile(rf"[{GL}{SG}](?:[{GL}{SG}\u0387\u00b7,’ ]*[{GL}])?")
WEBQ = re.compile(r"“([^”]+)”")
rows = [json.loads(l) for l in Path(sys.argv[1]).read_text(encoding="utf-8").splitlines() if l.strip()]
bad, tot_g, tot_w = [], 0, 0


def fields(r):
    for k in ("boundary_rationale", "strongest_rejected_alternative", "device_notes", "literature_type_guess"):
        yield k, r[k]
    for i, x in enumerate(r["boundary_evidence_refs"] + r["observed_substrate_signals"]):
        yield "list%d" % i, x


for r in rows:
    g = w = 0
    for k, s in fields(r):
        for m in RUN.finditer(s):
            run = m.group(0).strip(" ,")
            if len(re.sub(rf"[^{GL}]", "", run)) < 2:
                continue
            g += 1
            if not any(run in t for wit in ("rp", "sbl") for t in W[wit].values()):
                bad.append((r["decision_id"], k, "greek", run))
        for m in WEBQ.finditer(s):
            q = m.group(1)
            if re.search(rf"[{GL}]", q):
                bad.append((r["decision_id"], k, "greek-in-curly", q))
                continue
            w += 1
            if not any(q in t for t in W["web"].values()):
                bad.append((r["decision_id"], k, "web", q))
    for line in (INV["attribution"]["greek"], INV["attribution"]["english"]):
        if line not in r["device_notes"]:
            bad.append((r["decision_id"], "device_notes", "attribution", line[:40]))
    tot_g += g
    tot_w += w
    print(r["decision_id"], r["span"], "greek_runs", g, "web_quotes", w)
row3 = [r for r in rows if r["span"] == "Rev.5.1-Rev.5.10"]
if not row3 or DEP["Rev.5.10"] not in row3[0]["device_notes"]:
    bad.append(("W3-003", "device_notes", "departure", "Rev.5.10"))
print(json.dumps({"rows": len(rows), "greek_runs_checked": tot_g, "web_quotes_checked": tot_w,
                  "departure_5_10_verbatim": not any(x[2] == "departure" for x in bad), "misses": bad},
                 ensure_ascii=False))
sys.exit(1 if bad else 0)
