# -*- coding: utf-8 -*-
# Second one-shot patch of my own build script (work/s06_build.py): exact replacements with expected counts, LF bytes.
import sys
PATH = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_L2_W10\work\s06_build.py"
src = open(PATH, encoding="utf-8").read()
if "STRATEV" in src:
    print("already patched"); sys.exit(0)
N = [0]
def rep(old, new, count=1):
    global src
    n = src.count(old)
    if n != count:
        print("PATCH ABORT: count", n, "expected", count, "for", old[:70]); sys.exit(1)
    src = src.replace(old, new); N[0] += n
# (a) the strategy citation is confirmed by line 231: drop that uncertainty, add the hymn-list one
a = src.index(r'''{"what": "Rows W10-003 and W10-004 cite'''); b = src.index(r'''should confirm it."},''', a) + len(r'''should confirm it."},''')
src = src[:a] + r'''{"what": "The strategy's list of ten hymns (second scrutiny target) was not located by this lane's script search of book_strategy_Rev.md; the hymn half of that answer rests on the part's unit types and on the one closing-family phrase at 22:5.", "why_it_matters": "If one of the ten listed hymns lay inside 21:9-22:21, that row's close would need re-reading against §8 rule 6; no row of the part is typed or argued as a hymn."},''' + src[b:]
N[0] += 1
# (b) strategy line 231 as evidence for the two unit-of-count findings
rep(r'''# rule-9 conclusion scan''', r'''STRATEV = "book_strategy_Rev.md line %d (§6) names the phrase at the two verses, not the verb: '%s'" % (SG[0][0], SG[0][1])
# rule-9 conclusion scan''')
rep(r'''LEMEV, SWEEP,''', r'''LEMEV, SWEEP, STRATEV,''', 2)
# (c)
rep(r'''c7 += " The 2-verse count for the showing verb is MEASURED on the verb form, not on the verb: %s." % FID["F_003_only" if rid == "W10-003" else "F_004_only"]''',
    r'''c7 += " The 2-verse count for the showing verb is MEASURED on the verb form, not on the verb: %s." % FID["F_003_only" if rid == "W10-003" else "F_004_only"] + " The row's citation of §6 for the guide's acts is confirmed: book_strategy_Rev.md line %d names the phrase at 21:10 and 22:1." % SG[0][0]''')
# (d)
rep(r'''universals %s flags (claim words: %s); refs_mirror''', r'''universals %s flags (%d on a denial with 'no', the others on the words %s); refs_mirror''')
rep(r'''", ".join("%s %d" % kv for kv in sorted(UNIW.items()))''', r'''sum(n_ for c_, n_ in UNIW.items() if " no " in " " + c_ + " "), ", ".join(sorted(c_ for c_ in UNIW if " no " not in " " + c_ + " "))''')
# (e)
rep(r'''lexeme keys %s against %s). As a row seam''', r'''lexeme keys %s and %s). As a row seam''')
# (f)
rep(r'''{"target": TARGETS[1], "rows": ["W10-001"], "follows_disposition": True,''', r'''{"target": TARGETS[1], "rows": ["W10-001", "W10-004"], "follows_disposition": True,''')
rep(r'''and no row argues a hymn close; the part offers nothing for the hymn clause to test." % ", ".join("%s %d" % kv for kv in sorted(collections.Counter(r["unit_type"] for r in rows).items()))]},''',
    r'''and no row argues a hymn close. The strategy's list of ten hymns was not located by this lane's script search, so this half of the answer rests on the unit types and on the one closing-family phrase in the part." % ", ".join("%s %d" % kv for kv in sorted(collections.Counter(r["unit_type"] for r in rows).items())),
    "That phrase stands at 22:5, a candidate seam (rev_device_inventory.json lists %s at 22:5). W10-004 does not let it close a unit by itself: '%s'" % (fam_at(22, 5), sent("W10-004", "boundary_rationale", "a member phrase of the DOXOLOGY family")),
    "The strategy's device matrix row for that family (book_strategy_Rev.md line %d): '%s'" % (DOXN, DOXL)]},''')
rep(r'''target_answers = [
''', r'''DOX = [(i_, l_.strip()) for i_, l_ in enumerate(SL, 1) if l_.startswith("| DOXOLOGY")]
DOXN, DOXL = DOX[0] if DOX else (0, "")
if not DOX: diag("DOXOLOGY matrix row not found")
target_answers = [
''')
# (g)
rep(r'''below the EXTRACTED or MEASURED the sentence carries." % (RULE3, STEP7, STEP8))''',
    r'''below the EXTRACTED or MEASURED the sentence carries. The quotations in these sentences are exact (step 1); only the tier word standing over the label is at issue." % (RULE3, STEP7, STEP8))''')
# (h)
rep(r''' {"tool": "work/s06_build.py", "args": "none", "rc": 0, "result": "PLACEHOLDER"}]''',
    r''' {"tool": "work/s06_patch.py, then work/s06_patch2.py", "args": "none", "rc": 0, "result": "exact text replacements, each with its expected count, in this lane's own work/s06_build.py between its runs (7 sites and a spot-check block; then 12 sites and a second spot-check block)"},
 {"tool": "work/s06_build.py", "args": "none", "rc": 0, "result": "PLACEHOLDER"}]''')
rep(r'''tool_runs[-1]["result"] = "built this deliverable; %d Greek runs''',
    r'''tool_runs[-1]["result"] = "run 3 times (first run: 118 runs in the deliverable, 1 miss, a slice in this lane's own prose written without its token in parentheses and so bound to the wrong verse, corrected; second run: 119 runs, 0 misses); the final run built this deliverable; %d Greek runs''')
src += r'''
SP2 = []
for e_ in back["target_answers"][1]["evidence"]: SP2.append("T2: " + cut(e_, 400))
SP2.append("F4.ev3: " + cut(F[3]["evidence"][3], 300))
SP2.append("TIERLAST: " + cut(F[9]["evidence"][-1], 900)[-330:])
for u_ in back["unresolved_uncertainty"]: SP2.append("UNRES: " + cut(u_["what"], 330))
SP2.append("W10-010 c2: " + cut(back["rows_checked"][9]["checks"][1]["result"], 520))
SP2.append("W10-004 c5: " + cut(back["rows_checked"][3]["checks"][4]["result"], 520))
SP2.append("W10-003 c7: " + cut(back["rows_checked"][2]["checks"][6]["result"], 520))
SP2.append("W10-007 c8: " + cut(back["rows_checked"][6]["checks"][7]["result"], 700))
SP2.append("TOOL last: " + cut(back["tool_runs"][-1]["result"], 500))
open(WORK + r"\s06_spot2.txt", "w", encoding="utf-8", newline="\n").write("\n".join(SP2) + "\n")
'''
open(PATH, "w", encoding="utf-8", newline="\n").write(src)
print("patched sites:", N[0])
