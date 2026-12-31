"""Independent re-check of a W6 rows file: every Greek run byte-exact in the verse its ref names (RP or SBLGNT);
departure and attribution lines verbatim; LF-only bytes; sha256."""
import sys, json, re, hashlib
sys.dont_write_bytecode = True
SPREV = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Rev"
sys.path.insert(0, SPREV + r"\tools")
import rev_lib as R
W = R.load_witnesses()
INV = json.loads(open(SPREV + r"\rev_device_inventory.json", encoding="utf-8").read())
DEP = {e["ref"]: e["disclosure_line"] for e in json.loads(open(SPREV + r"\rev_web_departures.v1.json", encoding="utf-8").read())["departure_list"]}
GR = re.compile(r"[\u0370-\u03ff\u1f00-\u1fff\u2e00-\u2e05][\u0370-\u03ff\u1f00-\u1fff\u2e00-\u2e05 ,’ʼ·\u0387]*[\u0370-\u03ff\u1f00-\u1fff\u2e00-\u2e05]")
REFP = re.compile(r"\((rp|sbl):Rev\.(\d+)\.(\d+)\)")
ENT = re.compile(r"^(rp|sbl|web):Rev\.(\d+)\.(\d+)")
raw = open(sys.argv[1], "rb").read()
assert b"\r" not in raw, "CR found"
rows = [json.loads(l) for l in raw.decode("utf-8").split("\n") if l]
bad, n_greek, n_eng = [], 0, 0
for r in rows:
    did = r["decision_id"]
    for f in ("boundary_rationale", "strongest_rejected_alternative", "device_notes"):
        s = r[f]
        for m in GR.finditer(s):
            run = m.group(0).rstrip(", ·\u0387")
            if not re.search(r"[\u0370-\u03ff\u1f00-\u1fff]{2}", run): continue
            n_greek += 1
            rm = REFP.search(s, m.end())
            assert rm and rm.start() - m.end() <= 3, (did, run)
            face, c, v = rm.group(1), int(rm.group(2)), int(rm.group(3))
            if run not in W[face][(c, v)]: bad.append((did, f, run))
        for m in re.finditer(r"“([^”]+)” \(web:Rev\.(\d+)\.(\d+)\)", s):
            n_eng += 1
            if m.group(1) not in W["web"][(int(m.group(2)), int(m.group(3)))]: bad.append((did, f, m.group(1)))
    for e in r["boundary_evidence_refs"]:
        em = ENT.match(e)
        for m in GR.finditer(e):
            run = m.group(0).rstrip(", ·\u0387")
            if not re.search(r"[\u0370-\u03ff\u1f00-\u1fff]{2}", run): continue
            n_greek += 1
            if run not in W[em.group(1)][(int(em.group(2)), int(em.group(3)))]: bad.append((did, "refs", run))
    txt = json.dumps(r, ensure_ascii=False)
    if INV["attribution"]["greek"] not in r["device_notes"] or INV["attribution"]["english"] not in r["device_notes"]:
        bad.append((did, "attribution", ""))
dep_hold = {ref: [r["decision_id"] for r in rows if DEP[ref] in r["device_notes"]] for ref in ("Rev.12.8", "Rev.13.8")}
assert dep_hold == {"Rev.12.8": ["W6-003"], "Rev.13.8": ["W6-006"]}, dep_hold
print(json.dumps({"rows": len(rows), "greek_runs_checked": n_greek, "web_quotes_checked": n_eng, "mismatches": bad,
                  "departure_lines": dep_hold, "lf_only": True, "sha256": hashlib.sha256(raw).hexdigest()}, ensure_ascii=False))
