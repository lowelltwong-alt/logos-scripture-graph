"""Brief and launch message for NOTES_N1, the fresh reader of Acts' NOTES draft, made from E2's filed ones so the fixed parts keep their exact words.
usage (from sp_durable): mk_n1.py PACKET_DIR_REL OUTDIR"""
import hashlib, re, sys
from pathlib import Path
H = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()
rel, D = sys.argv[1], Path(sys.argv[2]); p1, p2 = rel + '/packet_N1_1.md', rel + '/packet_N1_2.md'
B = Path('Acts/review/BRIEF_EDIT_E2.md').read_text(encoding='utf-8'); M = Path('Acts/review/launch_message_EDIT_E2.txt').read_text(encoding='utf-8')
def one(t, a, b):
    if t.count(a) != 1: sys.exit('REFUSED: %d times: %s' % (t.count(a), a[:80]))
    return t.replace(a, b)
def cut(t, a, z, new):
    i = t.index(a); return t[:i] + new + t[t.index(z, i):]
w = lambda p: p.replace('/', '\\')
B = one(B, '# EDIT CHECK BRIEF: are nine changed notes in the Acts record right?', '# NOTES CHECK BRIEF: do the notes for Acts say only what the record bears out?')
B = cut(B, 'Acts was divided into passages', 'Attempt `acts_edit_E2_a1`', 'Acts was divided into 154 passages. Its notes tell later readers how that was done, what was checked, what failed and what is still open. You check those notes against the records they speak of. You wrote none of it.\n')
B = cut(B, 'This is a check of nine texts only', 'This brief is binding.', "This is a check of the notes only: you give no grade, and you don't judge whether a passage is divided well. ")
B = cut(B, "| `SP\\Acts\\review\\record_check\\edit_v2\\packet_E2.md`", '| `SP\\campaign\\grader_models', ''.join('| `SP\\%s` | `%s` |\n' % (w(p), H(p)) for p in (p1, p2)))
B = cut(B, '- `SP\\Acts\\review\\record_check\\edit_v2\\packet_E2.md`: READ whole', '- `SP\\campaign\\grader_models', '- `SP\\%s`: READ whole, with the Read tool; the notes, line by line, and the records A to D.\n- `SP\\%s`: READ whole, with the Read tool; the records E to Q.\n  Each packet file is about 51,000 bytes. If the Read tool cuts one short, read the rest by line range until you have seen its last line, before you answer. The shell cuts its output, so never print them there.\n' % (w(p1), w(p2)))
B = one(B, 'then the packet whole, then go on', 'then both packet files whole, then go on')
B = cut(B, 'About four replies are enough', '## THE FILE YOU WRITE', '''About five replies are enough: the brief; all the inputs together in one reply; the rest of any file that was cut short; your answer file; your final message.

Go through Part 1, the notes, line by line, and ask of each statement:
1. Is it true by the records? Check every number, verse, passage, name, model and "both", "all", "none" or "only" that a record in Part 2 speaks of. Check that a list and its count agree.
2. Does it say more than the record says, or leave out something that makes it read better than it was? The notes must not make a check look passed that was not passed.
3. Would someone who has never seen this project read it wrongly?
4. Do two places in the notes contradict each other?
5. Is a word used that a later reader could not know and that the notes do not explain?
A line in square brackets that begins with "at the close" is filled in later; leave it. What the records given to you do not cover goes under `not_covered`, with the line number: do not guess, and do not call it false. Report only what is wrong. Do not ask for a change of taste.

''')
i = B.index('```\n{"schema"'); z = B.index('```\n', i + 4)
B = B[:i] + '''```
{"schema": "m8_acts_notes_check.v1", "attempt_id": "acts_edit_E2_a1", "reviewer_model": "claude-sonnet-5-6", "packet_sha256": ["<the digest you measured of packet_N1_1.md>", "<of packet_N1_2.md>"], "last_line_read": ["<the last line of packet_N1_1.md, its first 60 characters>", "<of packet_N1_2.md>"],
 "checked": ["<one line for each section of the notes: its heading, and the letters of Part 2 that bear it out>"],
 "faults": [{"n": 1, "line": 0, "kind": "not_true | says_too_much | leaves_out | misleading | unclear | contradiction", "text": "<the exact words at fault>", "why": "<what the record says, with its letter>", "new": "<the words that should stand there>"}],
 "not_covered": [{"line": 0, "text": "<the statement>"}]}
''' + B[z:]
B = one(B, '"texts_read": 0, "faults": 0', '"faults": 0, "not_covered": 0')
M = one(M, "checking nine changed notes in the saved record of why each candidate passage of the book was divided as it was", "checking the notes on how the book was divided into candidate passages against the saved records")
sw = lambda s: s.replace('EDIT_E2', 'NOTES_N1').replace('acts_edit_E2', 'acts_notes_N1').replace('edit_check_E2', 'notes_check_N1')
B, M = sw(B), sw(M)
for d in re.findall(r'`SP\\([^`]+)` \| `([0-9a-f]{64})`', B):
    if H(d[0].replace('\\', '/')) != d[1]: sys.exit('REFUSED: pin of %s' % d[0])
for word in ('E2', 'nine'):
    if word in B or word in M: sys.exit('REFUSED: a trace of E2 is left: ' + word)
f = D / 'BRIEF_NOTES_N1.md'; f.write_bytes(B.encode('utf-8')); m0 = re.search(r'(BRIEF_NOTES_N1\.md sha256 )[0-9a-f]{64}', M); M = M.replace(m0[0], m0[1] + H(f))
g = D / 'launch_message_NOTES_N1.txt'; g.write_bytes(M.encode('utf-8')); print(f.name, H(f)[:12], len(B), g.name, H(g)[:12], len(M))
