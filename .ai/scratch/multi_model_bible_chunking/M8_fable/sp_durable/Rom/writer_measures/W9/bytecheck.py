"""Own check: every Greek run (rom_lib.GREEK_RUN, >=2 Greek letters, ends stripped) in every string of the rows file is
a byte substring of Rom_rp.txt or Rom_sbl.txt."""
import sys, json
sys.dont_write_bytecode = True
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Rom"
sys.path.insert(0, SP + r"\tools")
import rom_lib as R
rp = open(SP + r"\Rom_rp.txt", encoding="utf-8", newline="").read()
sb = open(SP + r"\Rom_sbl.txt", encoding="utf-8", newline="").read()
STRIP = " ,.·;·’ʼ;"


def strings(x):
    if isinstance(x, str):
        yield x
    elif isinstance(x, list):
        for y in x:
            yield from strings(y)
    elif isinstance(x, dict):
        for y in x.values():
            yield from strings(y)


n = bad = 0
for line in open(sys.argv[1], encoding="utf-8"):
    r = json.loads(line)
    for s in strings(r):
        for run in R.GREEK_RUN.findall(s):
            q = run.strip(STRIP)
            if sum(1 for ch in q if "\u0370" <= ch <= "\u03ff" or "\u1f00" <= ch <= "\u1fff") < 2:
                continue
            n += 1
            if q not in rp and q not in sb:
                bad += 1
                print("NOT BYTE-EXACT", r["decision_id"], q[:40])
print(json.dumps({"greek_runs_checked": n, "not_byte_exact": bad, "verdict": "PASS" if bad == 0 else "FAIL"}))
