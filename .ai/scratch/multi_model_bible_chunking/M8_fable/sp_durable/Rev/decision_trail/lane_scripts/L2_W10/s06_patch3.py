# -*- coding: utf-8 -*-
# Third one-shot patch of my own build script (work/s06_build.py): wording only; exact replacements, LF bytes.
import sys
PATH = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_L2_W10\work\s06_build.py"
src = open(PATH, encoding="utf-8").read()
if "s06_patch3.py" in src:
    print("already patched"); sys.exit(0)
N = [0]
def rep(old, new, count=1):
    global src
    n = src.count(old)
    if n != count:
        print("PATCH ABORT: count", n, "expected", count, "for", old[:70]); sys.exit(1)
    src = src.replace(old, new); N[0] += n
rep(r'''carry different lemma fields (lexeme keys %s against %s):''', r'''carry lemma fields that differ after NFC (script test: %s) under the same lexeme key (%s and %s):''')
rep(r'''% (lex("rp:22.11:7"), lexkeys(words[twin("rp:22.11:7")]) if twin("rp:22.11:7") else None),''',
    r'''% (nfc_lemma("rp:22.11:7") != unicodedata.normalize("NFC", (words[twin("rp:22.11:7")].get("lemma") or {}).get("value") or ""), lex("rp:22.11:7"), lexkeys(words[twin("rp:22.11:7")])),''')
rep(r'''("no bare list; the difference at %s is shown by quoting both wordings" % fmt(exp_d))''', r'''("none as a bare list: the difference at %s is shown by quoting both wordings" % fmt(exp_d))''')
rep(r'''on a sentence that carries a grammatical label: '%s' ''', r'''on a sentence that carries a grammatical label or a lemma identification: '%s' ''')
rep(r'''sentence(s) carry a grammatical label under the tier word EXTRACTED or MEASURED''', r'''sentence(s) carry a grammatical label or a lemma identification under the tier word EXTRACTED or MEASURED''')
rep(r'''Nothing was written outside OUT; no git, no receipt and no registry was touched.''',
    r'''Nothing was written outside OUT by this lane's tools or scripts; the harness itself saved three oversized command outputs in its own tool-results folder, which this lane did not open. No git, no receipt and no registry was touched.''')
rep(r'''"work/s06_patch.py, then work/s06_patch2.py"''', r'''"work/s06_patch.py, work/s06_patch2.py, work/s06_patch3.py"''')
rep(r'''(7 sites and a spot-check block; then 12 sites and a second spot-check block)''', r'''(7 sites and a spot-check block; 14 sites and a second spot-check block; 9 wording sites and a third spot-check block)''')
rep(r'''second run: 119 runs, 0 misses); the final run built this deliverable;''', r'''second run: 119 runs, 0 misses; third run: 121 runs, 0 misses; the runs differ only by the patches named above); the final run built this deliverable;''')
src = src.replace(r'''"run 3 times (first run:''', r'''"run 4 times (first run:''')
src += r'''
SP3 = []
SP3.append("W10-007 c8 tail: " + back["rows_checked"][6]["checks"][7]["result"][-560:])
SP3.append("W10-010 c2 mid: " + back["rows_checked"][9]["checks"][1]["result"][150:330])
SP3.append("E19: " + back["e19_selfreport"])
SP3.append("TOOL -2: " + back["tool_runs"][-2]["result"])
SP3.append("TOOL -1: " + cut(back["tool_runs"][-1]["result"], 640))
SP3.append("T1.ev1: " + cut(back["target_answers"][0]["evidence"][1], 620))
SP3.append("NOT IN LIST present: %s | summary %s | findings %d | rows_checked %d | layer records %d" % ("NOT IN LIST" in b.decode("utf-8"), json.dumps(back["summary"]), len(back["findings"]), len(back["rows_checked"]), sum(len(x["layer_recheck"]) for x in back["rows_checked"])))
open(WORK + r"\s06_spot3.txt", "w", encoding="utf-8", newline="\n").write("\n".join(SP3) + "\n")
'''
open(PATH, "w", encoding="utf-8", newline="\n").write(src)
print("patched sites:", N[0])
