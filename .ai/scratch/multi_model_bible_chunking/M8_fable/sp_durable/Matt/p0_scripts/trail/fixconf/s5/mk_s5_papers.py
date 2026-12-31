"""Make the template and the launch builder of confirm lane FC, sitting 5 (R262: one fresh reader, two items, only the words in force and their verse lines).
Both are the filed ones with exact replacements, each standing exactly once. usage, from SP: mk_s5_papers.py OUTDIR"""
import sys
from pathlib import Path
O = Path(sys.argv[1]); O.mkdir(exist_ok=True)
def rep(src, dst, pairs):
    t = Path(src).read_bytes().decode("utf-8")
    for a, b in pairs:
        if t.count(a) != 1: sys.exit("STOP: %d times: %s" % (t.count(a), a[:80]))
        t = t.replace(a, b)
    with open(O / dst, "xb") as f: f.write(t.encode("utf-8"))
t = Path("Matt/review/BRIEF_FIXCONF.template.md").read_text(encoding="utf-8")
cut = lambda a, b: t[t.index(a):t.index(b)]
rep("Matt/review/BRIEF_FIXCONF.template.md", "BRIEF_FIXCONF.s5.template.md", [
    ("of it. Readers of that record found faults, and the session that ran the work (ORCH, an Opus model) then changed parts of the units, the record, the stories and the\nlist of questions sent on to a review at the end of the campaign. You confirm those changed parts. You did not write them. You are not told what was wrong before, what\nthe old words were or why each part was changed: judge each part only against the lines it rests on.",
     "of it. Readers of that record found faults, and the session that ran the work (ORCH, an Opus model) then changed parts of it. You confirm two of those changed\nparts, both fields of a unit. You did not write them. You are not told what was wrong before, what the old words were or why each part was changed: judge each part\nonly against the lines it rests on."),
    ("4. Open a record file from INPUTS only where an item cannot be judged from its own lines, and open all such files in as few calls as you can, after reading the parts.",
     "4. Where an item cannot be judged from its own lines, look it up in the files under INPUTS, after reading the part, in as few calls as you can (your own script may\n   print the verses or marks you need from them).\n5. Open no other file of this project. This reading counts only if you judged from your part and the files under INPUTS, and what you opened is measured."),
    (cut("- **A** items:", "## Verdicts"), "\n"),
    ("  true of the text? A statement the verse lines cannot settle (a count, a lexicon, an edition's marks) may be checked in the files under INPUTS; otherwise say `cannot_tell`.\n",
     "  true of the text? A statement the verse lines cannot settle (an edition's paragraph marks) may be checked in the files under INPUTS; otherwise say `cannot_tell`.\n"),
    ("  (your notes,", "  (your notes,") if t.count("  (your notes,") == 1 else ("# Matthew: confirm", "# Matthew: confirm")])
rep("Matt/review/build_fixconf_launch.py", "build_fixconf_launch.s5.py", [
    ('"""Build the brief and launch message of one sitting of Matthew\'s ONE blind confirm lane FC (', '"""SITTING 5 (R262): as build_fixconf_launch.py, but the reader is given only its part, the three texts, the paragraph marks and the continuation contract: no file that\nholds older words of the record (made from it by mk_s5_papers.py). Build the brief and launch message of one sitting of Matthew\'s ONE blind confirm lane FC ('),
    ("usage, from SP: build_fixconf_launch.py", "usage, from SP: build_fixconf_launch.s5.py"),
    ('"Matt/review/r1/rows_fixed.b7.jsonl").read_text', '"Matt/review/r1/rows_fixed.b8.jsonl").read_text'),
    (lambda s: (s[s.index('     ("Matt/disputes.json", "the filed record'):s.index('     ("Matt/Matt_rp.txt"')], ""))(Path("Matt/review/build_fixconf_launch.py").read_text(encoding="utf-8")),
    ('("Matt/Matt_web_clean.txt", "the WEB"),', '("Matt/Matt_web_clean.txt", "the WEB, with its paragraph marks"), ("Matt/pmarks_Matt.json", "where each edition begins a paragraph, taken by script from the editions"),'),
    ('"BRIEF_FIXCONF.template.md"', '"BRIEF_FIXCONF.s5.template.md"')])
print("made")
