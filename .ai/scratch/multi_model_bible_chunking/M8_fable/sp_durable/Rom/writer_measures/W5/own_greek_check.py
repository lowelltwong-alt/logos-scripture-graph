"""Own check: every Greek run in every string of the rows file is a byte substring of Rom_rp.txt or Rom_sbl.txt, and
every quotation written '"..." (rp:Rom.C.V)' / '(sbl:Rom.C.V)' stands byte-exact in that verse of that witness."""
import json, re, sys
sys.dont_write_bytecode = True
B = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Rom"
sys.path.insert(0, B + r"\tools")
import rom_lib as R
rp_raw = open(B + r"\Rom_rp.txt", encoding="utf-8").read(); sbl_raw = open(B + r"\Rom_sbl.txt", encoding="utf-8").read()
W = R.load_witnesses()
def strings(x):
    if isinstance(x, str): yield x
    elif isinstance(x, list):
        for y in x: yield from strings(y)
    elif isinstance(x, dict):
        for y in x.values(): yield from strings(y)
bad = runs = quotes = 0
for line in open(sys.argv[1], encoding="utf-8"):
    r = json.loads(line)
    for s in strings(r):
        for run in R.GREEK_RUN.findall(s):
            run = run.strip(" ,.·;·’ʼ;")
            if sum(1 for ch in run if "Ͱ" <= ch <= "Ͽ" or "ἀ" <= ch <= "῿") < 2: continue
            runs += 1
            if run not in rp_raw and run not in sbl_raw: bad += 1; print("NOT BYTE:", r["decision_id"], run)
        for m in re.finditer(r'"([^"]+)" \((rp|sbl):Rom\.(\d+)\.(\d+)\)', s):
            if not R.GREEK_RUN.search(m.group(1)): continue
            quotes += 1
            if m.group(1) not in W[m.group(2)].get((int(m.group(3)), int(m.group(4))), ""):
                bad += 1; print("NOT IN BOUND VERSE:", r["decision_id"], m.group(0)[:80])
print(json.dumps({"greek_runs_checked": runs, "bound_quotes_checked": quotes, "failures": bad, "verdict": "PASS" if bad == 0 else "FAIL"}))
