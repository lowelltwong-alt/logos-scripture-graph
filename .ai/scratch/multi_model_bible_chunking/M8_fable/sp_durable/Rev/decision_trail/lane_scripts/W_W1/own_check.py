"""Own check (brief self-check 4): every Greek run in every string of the rows file stands byte-exact inside one
verse of Rev_rp.txt or Rev_sbl.txt; 23 fields per row; LF only; generator source holds no Greek codepoint."""
import json, sys, re
sys.dont_write_bytecode = True
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
sys.path.insert(0, SP + r"\Rev\tools")
import rev_lib as R
W = R.load_witnesses()
path = sys.argv[1]
raw = open(path, "rb").read()
assert b"\r" not in raw, "CR found"
rows = [json.loads(l) for l in raw.decode("utf-8").splitlines() if l.strip()]
GR = re.compile(r"[\u0370-\u03ff\u1f00-\u1fff\u2e00-\u2e05][\u0370-\u03ff\u1f00-\u1fff\u2e00-\u2e05\u2019\u00b7\u0387,;. \u2014]*")
TAIL = ",.;: \u00b7\u0387\u2014"
def strings(o):
    if isinstance(o, str): yield o
    elif isinstance(o, list):
        for x in o: yield from strings(x)
    elif isinstance(o, dict):
        for x in o.values(): yield from strings(x)
bad, n = [], 0
for r in rows:
    assert len(r) == 23, (r["decision_id"], len(r))
    for s in strings(r):
        for run in GR.findall(s):
            run = run.strip(TAIL)
            if not run: continue
            n += 1
            if not any(run in v for v in W["rp"].values()) and not any(run in v for v in W["sbl"].values()):
                bad.append((r["decision_id"], run))
gen = open("gen_rows.py", encoding="utf-8").read()
greek_in_gen = len(GR.findall(gen))
print(json.dumps({"rows": len(rows), "greek_runs_checked": n, "runs_not_in_one_verse": bad, "fields_per_row": sorted({len(r) for r in rows}),
                  "cr_bytes": 0, "greek_codepoints_in_generator": greek_in_gen}, ensure_ascii=False))
