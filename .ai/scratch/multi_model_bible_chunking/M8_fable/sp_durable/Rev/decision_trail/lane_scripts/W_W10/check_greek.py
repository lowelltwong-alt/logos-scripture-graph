"""Self-check 4 (rev_writer_W10_a1#e1): every Greek run in every string of ROWS is a byte substring of ONE verse of
Rev_rp.txt or Rev_sbl.txt; every 'run (face:Rev.C.V)' pair and every refs-entry run stands in its named verse;
both attribution lines stand in every row. Usage: check_greek.py ROWS.jsonl"""
import json, re, sys
from pathlib import Path
sys.dont_write_bytecode = True
BK = Path(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Rev")
sys.path.insert(0, str(BK / "tools"))
import rev_lib as R
W = R.load_witnesses()
dinv = json.loads((BK / "rev_device_inventory.json").read_text(encoding="utf-8"))
AG, AE = dinv["attribution"]["greek"], dinv["attribution"]["english"]
STRIP = " ,.·;·-\u2019"
rows = [json.loads(l) for l in Path(sys.argv[1]).read_text(encoding="utf-8").splitlines() if l.strip()]
def strings(o):
    if isinstance(o, str): yield o
    elif isinstance(o, list):
        for x in o: yield from strings(x)
    elif isinstance(o, dict):
        for x in o.values(): yield from strings(x)
PAIR = re.compile(r"((?:%s)) \((rp|sbl):Rev\.(\d+)\.(\d+)\)" % R.GREEK_RUN.pattern)
ENTRY = re.compile(r"^(rp|sbl):Rev\.(\d+)\.(\d+) ")
runs = bad = pairs = pbad = ents = ebad = 0
for d in rows:
    for s in strings(d):
        for m in R.GREEK_RUN.finditer(s):
            t = m.group(0).strip(STRIP)
            if len(t) < 2: continue
            runs += 1
            if not any(t in v for face in ("rp", "sbl") for v in W[face].values()):
                bad += 1; print("RUN NOT IN ANY VERSE", d["decision_id"], t)
        for m in PAIR.finditer(s):
            pairs += 1
            t = m.group(1).strip(STRIP); face, c, v = m.group(2), int(m.group(3)), int(m.group(4))
            if t not in W[face].get((c, v), ""):
                pbad += 1; print("PAIR MISMATCH", d["decision_id"], face, c, v, t)
    for e in d["boundary_evidence_refs"]:
        m = ENTRY.match(e)
        if not m: continue
        face, c, v = m.group(1), int(m.group(2)), int(m.group(3))
        for g in R.GREEK_RUN.finditer(e[m.end():]):
            t = g.group(0).strip(STRIP)
            if len(t) < 2: continue
            ents += 1
            if t not in W[face].get((c, v), ""):
                ebad += 1; print("ENTRY RUN NOT IN ITS VERSE", d["decision_id"], face, c, v, t)
    if AG not in d["device_notes"] or AE not in d["device_notes"]:
        print("ATTRIBUTION MISSING", d["decision_id"]); bad += 1
print(json.dumps({"rows": len(rows), "greek_runs": runs, "runs_not_in_one_verse": bad, "pairs": pairs,
                  "pair_mismatch": pbad, "entry_runs": ents, "entry_mismatch": ebad,
                  "departure_lines_in_part": 0,
                  "status": "PASS" if not (bad or pbad or ebad) else "FAIL"}))
