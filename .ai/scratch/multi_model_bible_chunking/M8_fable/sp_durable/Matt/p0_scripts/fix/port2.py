"""Second step of the port: Matthew's own edits to the fix kit, each asserted once. usage: port2.py KIT_DIR"""
import sys
from pathlib import Path
K = Path(sys.argv[1])
SPECIAL = '''## WHAT IS SPECIAL TO THIS PASS

- **Rule D1 gives way at exactly three places.** The strategy says that a discourse closure never opens a row (§2 D1, §10 C1
  and C7). A ruling lets three closures stand as rows of their own, inside their speech's parent: 7:28-29, 11:1 and 26:1-2.
  `SP\\Matt\\review\\r1\\ruled_closures.v1.json` names them. D1 still holds at 13:53 and 19:1-2.
- **Rows you may not change:** 087, 088, 089, 120, 121 and 122. They wait for a decision. If a correction elsewhere makes one of
  them stale, say so in `stale_neighbours`.
- **The number after a division.** Joined rows keep the first row's id. A row split off takes a new id at the end of the
  book's numbers (208, 209), so every old number still points to the right words. Rows stand in the order of the text.
- **The grade is given.** `new_rows` names the confidence of each new row. "Clear" gives `medium` and "close" gives
  `medium_low`, and never more than §7 of the strategy expects for that passage. Write the reason for the grade from the text.
- **The strongest case against.** A changed division keeps it: `strongest_case_against` gives the best rivals. Weigh them in
  `strongest_rejected_alternative` in your own words, and name the verse of each seam.
- **What a row may say.** A row argues from the text. It never mentions this list, a ruling, a judge, a reader of the rows, or
  what was here before. Do not copy sentences out of `evidence`: write your own, and check each fact in the text first.
- **An item whose `finding` is "R40"** takes away a claim about what churches, traditions, scholars or readers hold. Your
  own sentences may not bring one back, in any row.

## THE WORK
'''
E = {"build_fix_confirm_launch.py": [('"luke_%s%s_a1"', '"matt_%s%s_a1"'), ("Matt/(Luke_(rp|", "Matt/(Matt_(rp|"), ("\"Matt's witness rules, parents, unit types, ceilings, hard places and wording rules\"", "\"Matthew's witness rules, parents, unit types, hard places and wording rules\""),
        ("\"Matt's witness rules, parents, unit types, ceilings and hard places\"", "\"Matthew's witness rules, parents, unit types and hard places\""),
        ('("Matt/review/check_fix_pass.py", "RUN as named under SELF-CHECK", "the check that every change was asked for and every item answered"),', '("Matt/review/check_fix_pass.py", "RUN as named under SELF-CHECK", "the check that every change was asked for and every item answered"), ("Matt/review/r1/ruled_closures.v1.json", "READ", "the three closures that stand as rows of their own"), ("Matt/review/check_final_rows.py", "RUN as named under SELF-CHECK", "the writers\' validator over all twelve parts"), ("Matt/writer_lanes/_validate_writer_part_matt.py", "started by check_final_rows.py; READ its opening text if a problem needs explaining", "the validator"),')],
     "BRIEF_FIX.template.md": [("(27:32-28:20)", "(27:27-28:20)"), ("## THE WORK\n", SPECIAL), ("4. Your own script: every Greek run you added", "4. `python -B SP\\Matt\\review\\check_final_rows.py --rows {{OUT}}\\rows_fixed.jsonl --work {{OUT}}\\work\\final_<n>\n   --ruled SP\\Matt\\review\\r1\\ruled_closures.v1.json --out {{OUT}}\\work\\final_check.json`: every part must be GREEN. It runs the\n   writers' own validator on the whole book. Give `--work` a new folder name each time.\n5. Your own script: every Greek run you added"),
        ('"fix_check": "PASS | FAIL",', '"fix_check": "PASS | FAIL", "final_rows_check": "GREEN | RED",'), ("`python -B SP\\Matt\\review\\word_lookup.py", "`python -B SP\\Matt\\review\\word_lookup.py")],
     "BRIEF_CONFIRM.template.md": [("M8-Matthew-050", "M8-Matt-050"), ("M8-Matthew-051", "M8-Matt-051")]}
for f, L in E.items():
    t = (K / f).read_text(encoding="utf-8")
    for a, b in L:
        if t.count(a) != 1: raise SystemExit("REFUSED: %s: %d of %r" % (f, t.count(a), a[:70]))
        t = t.replace(a, b)
    (K / f).write_bytes(t.encode("utf-8"))
print("ok")
