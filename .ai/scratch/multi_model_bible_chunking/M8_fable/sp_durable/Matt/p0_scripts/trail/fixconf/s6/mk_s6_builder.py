"""Makes build_fixconf_launch.s6.py from the s5 builder by exact replacements, each standing exactly once (R265: the reader is not told that anything was changed; names in what it opens are neutral).
usage: mk_s6_builder.py S5_BUILDER OUT"""
import os, sys
s = open(sys.argv[1], encoding="utf-8").read()
if os.path.exists(sys.argv[2]): sys.exit("STOPPED: OUT exists")
E = [
 ('"""SITTING 5 (R262): as build_fixconf_launch.py, but the reader is given only its part, the three texts, the paragraph marks and the continuation contract: no file that\nholds older words of the record (made from it by mk_s5_papers.py).',
  '"""SITTING 6 (R265): as build_fixconf_launch.s5.py, but for one field: the reader is given only its part and the continuation contract, is not told that anything was changed, and the names of\nwhat it opens say "check" (made from the s5 builder by mk_s6_builder.py).'),
 ('Matt/review/BRIEF_FIXCONF_FC_s<N>_e<M>.md and launch_message_FIXCONF_FC_s<N>_e<M>.txt', 'Matt/review/BRIEF_CHECK_FC_s<N>_e<M>.md and launch_message_CHECK_FC_s<N>_e<M>.txt'),
 ('build_fixconf_launch.s5.py --packet', 'build_fixconf_launch.s6.py --packet'),
 ('tag = "_FIXCONF_%s_s%d_e%d"', 'tag = "_CHECK_%s_s%d_e%d"'), ('out = rd.OUTS / ("fixconf_%s_s%d_e%d"', 'out = rd.OUTS / ("check_%s_s%d_e%d"'),
 ('rows_fixed.b8.jsonl', 'rows_fixed.b9.jsonl'), ('"part %d of your sitting: read it whole" % i', '"the field and the lines it cites: read it whole"'),
 ('     ("Matt/Matt_rp.txt", "RP, the primary witness"), ("Matt/Matt_sbl.txt", "SBLGNT"), ("Matt/Matt_web_clean.txt", "the WEB, with its paragraph marks"), ("Matt/pmarks_Matt.json", "where each edition begins a paragraph, taken by script from the editions"), ("campaign/REVIEWER_CONTINUATION_CONTRACT.v1.md", "the continuation contract")]',
  '     ("campaign/REVIEWER_CONTINUATION_CONTRACT.v1.md", "the continuation contract; open it only if your context is compacted")]'),
 ('READ lines %d-%d and %d-%d only, if you wish to verify the grant. Other', 'lines %d-%d and %d-%d hold the grant; the check does not need them. Other'),
 ('"BRIEF_FIXCONF.s5.template.md"', '"BRIEF_CHECK.s6.template.md"'),
 ('"{{N_PARTS}}": str(len(parts)), ', '"{{N_PARTS}}": str(len(parts)), "{{N_LINES}}": str(sum(l.startswith("- ") for p in parts for l in p.read_text(encoding="utf-8").split("\\n"))), '),
 (' This run is a confirm reader of the changed parts of the decision record, not a blind reader of the text."', ' This run checks one field of the decision record against the verses it cites; it is not a blind reader of the text."'),
 ("confirming, against the lines they rest on, the parts of the record of the book's hard divisions that were changed after the record readers' check", "checking one field of the record of the book's hard divisions against the verses it cites"),
]
for a, b in E:
    if s.count(a) != 1: sys.exit("STOPPED: %d times: %s" % (s.count(a), a[:70]))
for a, b in E: s = s.replace(a, b)
open(sys.argv[2], "w", encoding="utf-8", newline="\n").write(s); print(len(E), "replacements,", len(s), "characters")
