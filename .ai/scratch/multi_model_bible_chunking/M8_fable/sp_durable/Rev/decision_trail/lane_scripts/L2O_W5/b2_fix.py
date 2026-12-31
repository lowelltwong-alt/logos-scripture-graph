"""Small exact replacements in b1_findings.py and b2_items.py; each old string must occur once."""
W = "C:/Users/lowel/AppData/Local/Temp/claude/s/436798171448/scratchpad/rev_r/lane_L2O_W5/work"
def sub(name, pairs):
    p = W + "/" + name
    s = open(p, encoding="utf-8").read()
    for a, b in pairs:
        assert s.count(a) == 1, (name, a[:60], s.count(a))
        s = s.replace(a, b)
    open(p, "w", encoding="utf-8", newline="\n").write(s)
sub("b1_findings.py", [('open(W + "/findings.json"', '''# 19
old = cut("W5-008", "strongest_rejected_alternative", "It is set aside because at 10:8 the seer is given a command", "in the narration (INFERRED).")
add(19, "W5-008", "strongest_rejected_alternative", "CONCERN", "row",
    ["Rev_rp.txt Rev.10.4: %s ; Rev_sbl.txt Rev.10.4 has the same words. The same voice from heaven already commands the seer there (extract rows rp:Rev.10.4:15, V-AAM-2S, and rp:Rev.10.4:24, V-AAS-2S)" % g("rp", "10.4", 21, 24),
     "A command laid on the seer is therefore not new at 10:8, and Rev.10.8 itself points back to 10:4 with %s . What is new is that he acts: Rev_rp.txt Rev.10.10 %s , first person in both witnesses (rp:Rev.10.10:1, sbl:Rev.10.10:1). As worded, the reason given against the wider rival is half contradicted by 10:4" % (g("rp", "10.8", 3, 8), g("rp", "10.10", 0, 1))],
    old, "It is set aside because at 10:8 the seer is given a command that he carries out in his own narrated acts, %s, where the same voice's earlier command, %s, is followed by no narrated act of his (INFERRED)." % (rp("10.10", 0, 1), rp("10.4", 15)))
F.sort(key=lambda f: (f["row_id"], f["id"]))
open(W + "/findings.json"''')])
sub("b2_items.py", [
    ("the two 8:6 quotations stop before that word", "the 8:6 quotations stop before that word"),
    ("at 9:6/9:7 only the connective stands.", "at 9:6/9:7 the far side has only the connective and a new topic, with no formula."),
    ("The 10:11 words quoted begin after SBLGNT's sign and are contiguous.", "The 10:11 quotations stand on either side of SBLGNT's sign, never across it, and are contiguous."),
    ("the imperatives addressed to the seer are new. Weakly borne.", "the seer is commanded, as he was at 10:4, and now acts in the first person. Weakly borne."),
    ("At 11:10/11:11 futures give way to aorists in both witnesses,", "At 11:10/11:11 presents and futures give way to aorists in both witnesses,"),
    ("which is the wider rival's evidence, and the row says so.", "which is the wider rival's evidence, and the row says so; its reason against that rival overlooks the command of 10:4 (L2O-W5-019)."),
    ('" First claim\'s verse tokens begin at %s." % (' if False else 'UNAVAILABLE%s. First claim\'s verse tokens begin at %s." % (', 'UNAVAILABLE%s. Verses touched: %s." % ('),
    ('L[rid][0]["tokens"][0])', '", ".join(sorted({t.split(":")[1][4:] for x in L[rid] for t in x["tokens"]}, key=lambda q: tuple(map(int, q.split("."))))))'),
    ('each is an exact substring of the verse its token or entry names, RP or SBLGNT, from %s (work/s05_collate.py, 0 failures)." % (nruns[rid], r["span"])',
     'each is an exact substring of the RP or SBLGNT verse its token or entry names (verses %s; work/s05_collate.py, 0 failures)." % (nruns[rid], ", ".join(sorted({c + "." + v for f, c, v in toks if f != "web"}, key=lambda q: tuple(map(int, q.split("."))))))'),
])
print("patched")
