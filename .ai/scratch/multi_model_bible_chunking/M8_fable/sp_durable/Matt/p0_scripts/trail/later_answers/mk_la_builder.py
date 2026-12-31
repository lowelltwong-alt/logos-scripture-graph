"""Makes build_later_answers_launch.py from the s6 builder by counted replacements (each old text must stand exactly once). usage: mk_la_builder.py S6_BUILDER OUT"""
import sys
from pathlib import Path
t = Path(sys.argv[1]).read_text(encoding="utf-8")
i, j = t.index('"""SITTING 6 (R265)'), t.index('import argparse')
t = t[:i] + '''"""The one reader of R279 point 1: old and new record of the end-review questions that the fix round overtook. Made from build_fixconf_launch.s6.py by mk_la_builder.py: the same efficiency block,
launch-message form and launch check; Sonnet, a reader who did not write the script. Writes, create-only: Matt/review/BRIEF_CHECK_LA_s<N>_e<M>.md and launch_message_CHECK_LA_s<N>_e<M>.txt.
usage, from SP: build_later_answers_launch.py --packet REL --sitting N --execution M [--calls N] [--dry-run]   (REL: the packet folder mk_la_packet.py made, under SP)"""
''' + t[j:]
R = [('LANE = "FC"', 'LANE = "LA"'), ('att = "matt_fixconf_%s_a1" % LANE', 'att = "matt_later_answers_%s_a1" % LANE'), ("the field and the lines it cites: read it whole", "questions, old and new record, the division then and now, and the verses: read it whole"),
     ("BRIEF_CHECK.s6.template.md", "BRIEF_CHECK.la.template.md"), ('"role": "fixconf"', '"role": "later_answers"'),
     (" This run checks one field of the decision record against the verses it cites; it is not a blind reader of the text.", " This run checks whether open questions about the division were answered by later changes; it is not a blind reader of the text."),
     ("checking one field of the record of the book's hard divisions against the verses it cites", "checking whether open questions about the book's division were answered by later changes")]
for a, b in R:
    assert t.count(a) == 1, (t.count(a), a); t = t.replace(a, b)
Path(sys.argv[2]).write_text(t, encoding="utf-8", newline="\n"); print(len(R), "replacements")
