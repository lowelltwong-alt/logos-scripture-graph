"""Makes build_fixconf_launch.s7.py and BRIEF_CHECK.s7.template.md from the s6 ones by exact replacements, each standing exactly once (R284: one reader for the one changed field of row 150, at most
200,000 tokens; so the reader works in two messages: one that opens the paper, one that gives the verdict. The verdict is its final message; a script saves it).
usage: mk_s7_papers.py S6_BUILDER S6_TEMPLATE OUTDIR"""
import os, sys
B, T, O = sys.argv[1:4]
def make(src, out, E):
    s = open(src, encoding="utf-8").read(); out = os.path.join(O, out)
    if os.path.exists(out): sys.exit("STOPPED: %s exists" % out)
    for a, b in E:
        if s.count(a) != 1: sys.exit("STOPPED: %d times: %s" % (s.count(a), a[:80]))
    for a, b in E: s = s.replace(a, b)
    open(out, "w", encoding="utf-8", newline="\n").write(s); print(os.path.basename(out), len(E), "replacements,", len(s), "characters")
make(B, "build_fixconf_launch.s7.py", [
 ('"""SITTING 6 (R265): as build_fixconf_launch.s5.py, but for one field:', '"""SITTING 7 (R284): as build_fixconf_launch.s6.py (made from it by mk_s7_papers.py), but the launch message also gives the part\'s digest and asks for two messages in all, and the verdict is the\nfinal message. SITTING 6 (R265): as build_fixconf_launch.s5.py, but for one field:'),
 ('build_fixconf_launch.s6.py --packet', 'build_fixconf_launch.s7.py --packet'),
 ('rows_fixed.b9.jsonl', 'rows_fixed.b10.jsonl'), ('"BRIEF_CHECK.s6.template.md"', '"BRIEF_CHECK.s7.template.md"'),
 ('efficiency=eff, out=str(out)).encode("utf-8"))', 'efficiency=eff, out=str(out)).rstrip("\\n").encode("utf-8") + two.encode("utf-8"))'),
 ('w.write_once(msgf, w.MESSAGE', 'if len(parts) != 1: raise SystemExit("REFUSED: this message form is for one part")\nf = lambda p: str(p).replace("\\\\", "/")  # noqa: E731\ntwo = """\n\nTWO MESSAGES IN ALL. The paper is small, so this run has a small limit, and every message you send costs the whole context again.\nYour first message holds these three calls together, and no other call:\n1. Bash: sha256sum "%s" "%s"\n2. Read, whole: %s\n3. Read, whole: %s\nThe first file is the brief, with the digest above. The second is the paper, sha256 %s. If either digest differs, say so and stop.\nYour second message is your final message: the JSON the brief asks for. Write no file and make no other call.\n""" % (f(brief), f(parts[0]), brief, parts[0], digest(parts[0].relative_to(SP).as_posix()))\nw.write_once(msgf, w.MESSAGE'),
])
make(T, "BRIEF_CHECK.s7.template.md", [
 ('Matthew is divided into {{N_ROWS}} reading units, and for each unit a record is kept. One of its fields says which other division was argued for most strongly and why it lost. You\ncheck one such field, of one unit (passage 093, Matthew 14:13-14:21).',
  'Matthew is divided into {{N_ROWS}} reading units, and for each unit a record is kept. One of its fields holds notes on the wording: repeated words, counts, places where the editions differ,\nand where each statement comes from. You check one such field, of one unit (passage 150, Matthew 23:13-23:15).'),
 ('- Your OUT directory is `{{OUT}}`. It already exists, and so does `{{OUT}}\\work\\`. Write your deliverable to `{{OUT}}\\check_{{LANE}}_s{{SITTING}}.json`. Write nowhere else. Never run git, never write a receipt.',
  '- Your OUT directory is `{{OUT}}`. It already exists, and you need not write anything into it: the verdict is your final message, and a script saves it. The paper is one unit, so there is nothing to save on the way. Write nowhere else. Never run git, never write a receipt.'),
 ('## Budget: {{CALLS}} tool calls, one pass\n\nThis is a small paper: one field and {{N_LINES}} lines. Use one call to verify the digest of the part, one to read it whole (send both in the same message), one to write the deliverable and one\nto take its digest. Everything needed for the judgment stands in the part. Open no other file of this project: what you opened is measured.',
  '## Budget: {{CALLS}} tool calls, two messages\n\nThis is a small paper: one field and {{N_LINES}} lines. The launch message names the calls: the digests of this brief and of the part, this brief, and the part, all in your first message. Your second\nmessage is your final message with the verdict. Everything needed for the judgment stands in the part. Open no other file of this project: what you opened is measured.'),
 ('Robinson-Pierpont Byzantine text), SBLGNT and the WEB, and where the WEB begins its paragraphs around the opening.',
  'Robinson-Pierpont Byzantine text), SBLGNT and the WEB. `[fn]` in a WEB line stands where the WEB attaches a note. The last three lines list every place in Matthew where two of the Greek words\nstand, and how one word is parsed.'),
 ('and every claim about who does what, where and when. Tags such as (EXTRACTED) and (INFERRED) say what kind of statement stands before them: taken from the\ntext, or reasoned from it. An inference is false only if the lines contradict it.',
  'and every count. `rp:Matt.<chapter>.<verse>` and `sbl:Matt.<chapter>.<verse>` after a quotation name the edition and the verse it is taken from: check that the quoted words stand there. Tags\nsuch as (MEASURED: ...), (EXTRACTED: ...) and (REPORTED: ...) say where the statement before them comes from: counted by a script, taken from the texts, or reported by another source. The tools\nnamed in them are not shown to you: say in `note` what you could not check for that reason, and judge the statement by the lines.'),
 ('## YOUR DELIVERABLE: `{{OUT}}\\check_{{LANE}}_s{{SITTING}}.json`\n\n```\n', '## YOUR FINAL MESSAGE IS THE VERDICT\n\nJSON only, in this form, with nothing before or after it:\n\n```\n'),
 ('"note": "<what you did not check, and anything a later reader should know>"}\n```\n\n`verdict` is `pass` only if the item is `true`.\n\n## YOUR FINAL MESSAGE\n\nJSON only: `{"lane": "{{LANE}}", "sitting": {{SITTING}}, "deliverable_sha256": "...", "verdict": "pass|fail", "counts": {"true": 0, "false": 0, "incomplete": 0, "cannot_tell": 0},\n"false": ["<ids>"], "incomplete": ["<ids>"], "cannot_tell": ["<ids>"], "e19_selfreport": "<say that you ran no listing and no glob>", "limit": "a summary of results, not independent proof"}`',
  '"note": "<what you did not check, and anything a later reader should know>",\n "e19_selfreport": "<say that you ran no listing and no glob>", "limit": "a check of one field against printed lines, not independent proof"}\n```\n\n`verdict` is `pass` only if the item is `true`.\n'),
])
