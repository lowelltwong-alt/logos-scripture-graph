"""Brief and launch message for CR5, the confirm sitting on two neighbour rows (M8-Acts-035, M8-Acts-083), made from NOTES_N1's filed ones so the fixed parts keep their exact words.
usage (from sp_durable): mk_cr5.py VIEW_REL OUTDIR"""
import hashlib, re, sys
from pathlib import Path
H = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()
rel, D = sys.argv[1], Path(sys.argv[2])
B = Path('Acts/review/BRIEF_NOTES_N1.md').read_text(encoding='utf-8'); M = Path('Acts/review/launch_message_NOTES_N1.txt').read_text(encoding='utf-8')
def one(t, a, b):
    if t.count(a) != 1: sys.exit('REFUSED: %d times: %s' % (t.count(a), a[:80]))
    return t.replace(a, b)
def cut(t, a, z, new):
    i = t.index(a); return t[:i] + new + t[t.index(z, i):]
w = rel.replace('/', '\\')
B = one(B, '# NOTES CHECK BRIEF: do the notes for Acts say only what the record bears out?', '# CONFIRM BRIEF: two passages of Acts, every statement and both edges')
B = cut(B, 'Acts was divided into 154 passages.', 'Attempt `acts_notes_N1_a1`', 'Acts was divided into 154 passages. Each passage has a row that says where it begins and ends, and why. You check two of those rows whole against the texts: M8-Acts-035 (7:51-53) and M8-Acts-083 (15:36-41). You wrote none of it.\n')
B = cut(B, 'This is a check of the notes only', 'This brief is binding.', 'You check and you never edit a row. ')
B = one(B, 'then both packet files whole, then go on', 'then the view whole, then go on')
B = cut(B, '| `SP\\Acts\\review\\record_check\\notes_v1\\packet_N1_1.md`', '| `SP\\campaign\\grader_models', '| `SP\\%s` | `%s` |\n' % (w, H(rel)))
B = cut(B, '- `SP\\Acts\\review\\record_check\\notes_v1\\packet_N1_1.md`: READ whole', '- `SP\\campaign\\grader_models', '''- `SP\\%s`: READ whole, with the Read tool; the two rows with every statement numbered, the verses, the layout marks and the word counts.
  It is about 47,000 bytes. If the Read tool cuts it short, read the rest by line range until you have seen its last line, before you answer. The shell cuts its output, so never print it there.
''' % w)
B = cut(B, 'About five replies are enough', '## THE FILE YOU WRITE', '''About five replies are enough: the brief; all the inputs together in one reply; the rest of any file that was cut short; your answer file; your final message.

Part 1 of the view numbers every statement of the two rows, S001 to S091. Give each number one verdict.

For a statement in words:
1. Every quotation stands in the edition its tag names, at that verse, letter for letter, SBLGNT's signs included.
2. What it says about a verse is true of that verse: who acts, what happens, which words stand there. Every verse number is the verse meant.
3. Every count, and every "both", "all", "only", "first", "last" or "none", is right by the verses, the marks and the counts in the view.
4. The word in brackets at its end fits: [MEASURED], [EXTRACTED] or [REPORTED] for what can be read off a text, a list or a dictionary; [INFERRED] for a judgment; [ASSUMED] for a working assumption.
5. A judgment is one the texts can bear. Do not call it false because you would have weighed it otherwise; call it false when the texts speak against it.

For the four edges (S001, S002 and the two of the second row), read the verses on both sides and say whether that is a right place to begin or end a passage. The row names its strongest rival and says why it was refused: weigh that rival for yourself, and say in your reason what decides it.

The verdicts: `TRUE`; `FALSE` (quote the exact words at fault and say what the text shows); `UNSURE` (say what you would need); `NOT_COVERED` (the view does not hold what is needed; do not guess). A real fault found is worth more than a careful `TRUE`; a fault that is not there costs a repair. Do not state what a church, tradition or school teaches. Do not ask for a change of taste.

''')
i = B.index('```\n{"schema"'); z = B.index('```\n', i + 4)
B = B[:i] + '''```
{"schema": "m8_acts_neighbour_confirm.v1", "attempt_id": "acts_confirm_CR5_a1", "reviewer_model": "claude-sonnet-5-6", "view_sha256": "<the digest you measured of view_CR5.md>", "last_line_read": "<the last line of view_CR5.md>",
 "statements": [{"n": "S001", "verdict": "TRUE | FALSE | UNSURE | NOT_COVERED", "words": "<the exact words at fault, else empty>", "reason": "<one short sentence; name the verse, mark or count that settles it>"}],
 "edges": [{"row": "M8-Acts-035", "begins": "RIGHT | WRONG | UNSURE", "ends": "RIGHT | WRONG | UNSURE", "rival": "<the rival, and what decides against it or for it>"}, {"row": "M8-Acts-083", "begins": "", "ends": "", "rival": ""}],
 "anything_else": ["<a fault you saw that no number covers, else leave the list empty>"]}
''' + B[z:]
B = one(B, 'No fault found is a good answer; so is a list of them. ', 'All 91 numbers need a verdict and a reason, in order. No fault found is a good answer; so is a list of them. ')
B = one(B, '"faults": 0, "not_covered": 0', '"statements": 91, "true": 0, "false": 0, "unsure": 0, "not_covered": 0, "edges_right": 0')
M = one(M, 'checking the notes on how the book was divided into candidate passages against the saved records', 'checking two candidate passages of the book, every statement and both edges, against the texts')
# The lane sentence of a confirm lane is not a reader's with the role changed: take it from the launch check's own builder.
import importlib.util
sp = importlib.util.spec_from_file_location('lmc', 'campaign/_launch_message_check.py'); lmc = importlib.util.module_from_spec(sp); sp.loader.exec_module(lmc)
M = one(M, lmc.lane_sentence('Acts', 'reader', 'claude-sonnet-5-6'), lmc.lane_sentence('Acts', 'confirm', 'claude-sonnet-5-6'))
sw = lambda s: s.replace('NOTES_N1', 'CR5').replace('acts_notes_N1', 'acts_confirm_CR5').replace('notes_check_N1', 'confirm_CR5')
B, M = sw(B), sw(M)
for d in re.findall(r'`SP\\([^`]+)` \| `([0-9a-f]{64})`', B):
    if H(d[0].replace('\\', '/')) != d[1]: sys.exit('REFUSED: pin of %s' % d[0])
for word in ('N1', 'packet', 'the notes', 'nine'):
    if word in B or word in M: sys.exit('REFUSED: a trace of N1 is left: ' + word)
f = D / 'BRIEF_CR5.md'; f.write_bytes(B.encode('utf-8')); m0 = re.search(r'(BRIEF_CR5\.md sha256 )[0-9a-f]{64}', M); M = M.replace(m0[0], m0[1] + H(f))
g = D / 'launch_message_CR5.txt'; g.write_bytes(M.encode('utf-8')); print(f.name, H(f)[:12], len(B), g.name, H(g)[:12], len(M))
