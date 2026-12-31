# -*- coding: utf-8 -*-
# One-shot patch of my own build script (work/s06_build.py): exact single-occurrence replacements, LF bytes.
import sys
PATH = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_L2_W10\work\s06_build.py"
src = open(PATH, encoding="utf-8").read()
if "SL = open(" in src:
    print("already patched"); sys.exit(0)
REPL = [
(r'''BR = open(SP + r"\Rev\review\BRIEF_L2_W10.md", encoding="utf-8").read()
''',
r'''BR = open(SP + r"\Rev\review\BRIEF_L2_W10.md", encoding="utf-8").read()
SL = open(SP + r"\Rev\book_strategy_Rev.md", encoding="utf-8").read().split("\n")
if "PANTOKRATOR_TITLE" not in SL[63] or "21:22" not in SL[63]: diag("STRAT L64 unexpected", SL[63][:80])
mw = re.search(r"Who speaks[^.]*\.", SL[257]); WHO = mw.group(0) if mw else ""
if not WHO: diag("WHO sentence not found")
SG = []
for i_, l_ in enumerate(SL, 1):
    for part_ in re.split(r"(?<=[.;]) ", l_):
        if "guide" in part_ and re.search(r"\bturns?\b", part_): SG.append((i_, part_.strip()))
'''),
(r'''    "The denial holds for 21:15 and fails for 21:22, the verse after the row."],''',
r'''    "book_strategy_Rev.md line 64, the device matrix row of this family: '%s'" % SL[63].strip(),
    "The denial holds for 21:15 and fails for 21:22, the verse after the row."],'''),
(r'''follows a connective (%s, rp:Rev.22.7) and at 22:12 it opens the verse with none (%s, rp:Rev.22.12); both stand with no speech formula of their own after a formula whose subject is unexpressed. The Greek contradicts neither naming." % (W(rp, 22, 7, 0, 1), W(rp, 22, 12, 0, 1))]},''',
r'''follows a connective, %s (rp:Rev.22.7), and at 22:12 it opens the verse with none, %s (rp:Rev.22.12); both stand with no speech formula of their own after a formula whose subject is unexpressed. The Greek contradicts neither naming." % (W(rp, 22, 7, 0, 1), W(rp, 22, 12, 0, 1)),
    "The strategy's own list of contested verses has 22:7 and not 22:12 (book_strategy_Rev.md line 258): '%s'" % WHO]},'''),
(r'''tier REPORTED. STRATNOTE", "why_it_matters"''', r'''tier REPORTED. %s" % STRATNOTE, "why_it_matters"'''),
(r'''not flag by flag. TRIAGENOTE", "why_it_matters"''', r'''not flag by flag: %s" % TRIAGENOTE, "why_it_matters"'''),
(r'''unresolved = [''',
r'''STRATNOTE = ("A script search of the strategy for a sentence holding both 'guide' and 'turn' finds line %d: '%s'" % (SG[0][0], SG[0][1][:600])) if SG else "A script search of the strategy for a sentence holding both 'guide' and 'turn' found none, so this lens does not confirm the citation."
REP = json.load(open(WORK + r"\W10_rows.jsonl.validator_report.json", encoding="utf-8"))
def findk0(o, name, d=0):
    if isinstance(o, dict):
        if name in o: return o[name]
        if d < 3:
            for v in o.values():
                x = findk0(v, name, d + 1)
                if x is not None: return x
    return None
REG = findk0(REP, "register") or {}; UNI = findk0(REP, "universals") or {}; RM = findk0(REP, "refs_mirror") or {}
UNIW = collections.Counter(str(x.get("claim")) for x in (UNI.get("flags") or []) if isinstance(x, dict))
TRIAGENOTE = "register %s flags (%s); universals %s flags (claim words: %s); refs_mirror worklist %d citations, all in-span." % (REG.get("flag_count"), ", ".join("%s %d" % kv for kv in sorted((REG.get("by_class") or {}).items())), UNI.get("flag_count"), ", ".join("%s %d" % kv for kv in sorted(UNIW.items())), len(RM.get("worklist_citations") or []))
unresolved = ['''),
(r'''P("=== DIAG (%d)" % len(DIAG))''',
r'''for i_, p_ in SG[:3]: P("SG L%d: %s" % (i_, p_[:520]))
P("WHO:", WHO[:300], "| greek in WHO:", bool(RUN.search(WHO)))
k = 0
for i, l in enumerate(SL, 1):
    if re.search(r"hymn", l, re.I) and len(re.findall(r"\d+:\d+", l)) >= 8 and k < 1: P("HL L%d: %s" % (i, l[:420])); k += 1
P("UNIV:", dict(UNIW))
P("=== DIAG (%d)" % len(DIAG))'''),
]
for old, new in REPL:
    n = src.count(old)
    if n != 1:
        print("PATCH ABORT: count", n, "for", old[:60]); sys.exit(1)
    src = src.replace(old, new)
src += r'''
def cut(s, n=420): return s if len(s) <= n else s[:n] + "..."
F = back["findings"]; SPOT = []
SPOT.append("F1.new[1]: " + back["findings"][0]["exact_correction"]["new"][1])
SPOT.append("F4.ev2: " + cut(F[3]["evidence"][2], 470))
SPOT.append("F10.ev0: " + cut(F[9]["evidence"][0], 430))
SPOT.append("END0: " + cut(back["end_review"][0]["what"], 380))
SPOT.append("W10-005 c4: " + cut(back["rows_checked"][4]["checks"][3]["result"], 430))
SPOT.append("LR: " + cut(json.dumps(back["rows_checked"][8]["layer_recheck"][7], ensure_ascii=False), 520))
SPOT.append("UNRES0: " + cut(back["unresolved_uncertainty"][0]["what"], 520))
SPOT.append("UNRES2: " + cut(back["unresolved_uncertainty"][2]["what"], 330))
SPOT.append("T1.ev3: " + cut(back["target_answers"][0]["evidence"][3], 430))
open(WORK + r"\s06_spot.txt", "w", encoding="utf-8", newline="\n").write("\n".join(SPOT) + "\n")
'''
open(PATH, "w", encoding="utf-8", newline="\n").write(src)
print("patched", len(REPL), "sites + spot block")
