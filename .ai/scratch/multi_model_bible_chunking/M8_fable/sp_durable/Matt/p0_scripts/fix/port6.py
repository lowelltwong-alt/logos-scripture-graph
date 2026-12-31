"""Sixth step: the confirm brief and its builder say: the text first, your own division saved, then the rows. usage: port6.py KIT_DIR"""
import sys
from pathlib import Path
K = Path(sys.argv[1]); p = K / "BRIEF_CONFIRM.template.md"; t = p.read_text(encoding="utf-8")
def cut(t, a, b, new):
    if t.count(a) != 1 or t.count(b) != 1: raise SystemExit("REFUSED: %d %d of %r" % (t.count(a), t.count(b), a[:60]))
    return t[:t.index(a)] + new + t[t.index(b):]
def one(t, a, b):
    if t.count(a) != 1: raise SystemExit("REFUSED: %d of %r" % (t.count(a), a[:60]))
    return t.replace(a, b)
t = cut(t, "**First**, read `SP", "For every row marked CHANGED:\n", '''**First**, read `SP\\..\\BIBLE_CHUNKING_METHOD.v9.md`, lines {{METHOD_LINES}} and no other part: what a chunk is, and what
evidence licenses a boundary. Then read §3 of `SP\\Matt\\book_strategy_Matt.md`, the witness rules, and no other part of it.

**Then work through your {{N_PARTS}} parts of the packet, {{FIRST}} to {{LAST}}, in order.** In every part the text comes first and our
rows come second. The steps for part {{FIRST}}, and the same for each part after it:

1. **Read `P{{FIRST}}_text.md` whole.** It holds passages of Matthew in RP, SBLGNT and the WEB. Nothing in it shows how we divide the book.
2. **Divide the passages yourself**, and save your division as `{{OUT}}\\E{{FIRST}}.json`: every verse where the text begins a new unit, whether
   that is clear or close, and why; and the verses where you doubt. Judge every passage from its own words. Do it before you know our rows:
   once you have seen them, a judgement of your own is no longer possible.
3. **Open the rows** with `python -B SP\\Matt\\review\\open_part.py open --todo {{TODO}} --out {{OUT}} --part {{FIRST_N}}`. It checks your file, seals it,
   writes `{{OUT}}\\P{{FIRST}}_rows.md` and lists every place where your division and the rows differ. It refuses if your division is not saved. Never change
   `E{{FIRST}}.json` after that, and never open a rows file by another way.
4. **Read `{{OUT}}\\P{{FIRST}}_rows.md` whole**, judge its rows and changes as set out below, and answer every listed difference in `edges`: does the row's
   edge stand, or yours? Go back to the verses for each one. That you drew it otherwise is no reason, and that it stands in the row is none either.
   If you keep your own, the row there fails with kind `boundary`.
5. **Write `{{OUT}}\\A{{FIRST}}.json`.** Only then open the text of the next part.

Open the files themselves, never a filtered or shortened copy. What your tools showed you is measured, separately for the rows and for each of the
three texts, and a part-read is sent back. If a tool cuts a file short, read the rest of it by line range before you judge anything in it. The
order of your steps is measured too. A row stands in one part only; the verses around it stand in the same part.

''')
t = cut(t, "3. **The five closing sentences**", "4. A row's reasons argue", "3. What the rows say about particular places stands at the head of each rows file.\n")
t = one(t, '''{"reviewer_model": "{{MODEL}}",\n "rows": [''', '''{"reviewer_model": "{{MODEL}}",\n "edges": [{"at": "C:V", "keep": "row", "why": "..."}, {"at": "C:V", "keep": "mine", "why": "..."}],\n "rows": [''')
t = one(t, "## THE FILES YOU WRITE\n\n", '''## THE FILES YOU WRITE

For each part, first your own division, `{{OUT}}\\E{{FIRST}}.json` to `{{OUT}}\\E{{LAST}}.json`, with exactly the passages of the text file, in order:

```
{"part": {{FIRST_N}},
 "passages": [{"from": "C:V", "to": "C:V",
   "starts": [{"at": "C:V", "sure": "clear", "why": "..."}, {"at": "C:V", "sure": "close", "why": "..."}],
   "doubts": [{"at": "C:V", "why": "..."}], "none": ""}]}
```

A start is a verse where a new unit begins; do not list the first verse of a passage, since you cannot see what stands before it. If no unit begins inside a passage,
leave `starts` empty and say why in `none`. Then, after the rows:

''')
t = one(t, "Run `python -B SP\\Matt\\review\\assemble_confirm.py", "Run `python -B SP\\Matt\\review\\open_part.py finish --todo {{TODO}} --out {{OUT}}`. It checks the order of your files and that every difference has an answer,\nand writes `own_first.json`. Then run `python -B SP\\Matt\\review\\assemble_confirm.py")
t = one(t, " --out {{OUT}}\\confirm.json`", " --own-first {{OUT}}\\own_first.json --out {{OUT}}\\confirm.json`")
t = one(t, "`SP\\Matt\\review\\assemble_confirm.py`, as named under FINISH,", "`SP\\Matt\\review\\open_part.py`, as named under THE CHECK and FINISH, `SP\\Matt\\review\\assemble_confirm.py`, as named under FINISH,")
t = one(t, "first re-read this brief whole by its exact path, then your own answer files, `{{OUT}}\\A{{FIRST}}.json` and so on, then\ngo on with the first row it lacks.", "first re-read this brief whole by its exact path, then your own files, `{{OUT}}\\E{{FIRST}}.json`, `{{OUT}}\\A{{FIRST}}.json` and so on, then\ngo on with the first step that is missing.")
t = one(t, ' "word_lookups": 0, "confirm_sha256"', ' "differences_from_your_own_division": 0, "of_these_you_kept_your_own": 0,\n "word_lookups": 0, "own_first_sha256": "<sha256 of own_first.json>", "confirm_sha256"')
p.write_bytes(t.encode("utf-8"))
p = K / "build_fix_confirm_launch.py"; s = p.read_text(encoding="utf-8")
s = one(s, '"READ whole, part %d%s" % (p["part"], ", first" if f.endswith("text.md") else ", second")', '("READ whole, part %d, first" if f.endswith("text.md") else "NEVER open it here; open_part.py hands you part %d once your own division is saved") % p["part"]')
s = one(s, '("Matt/review/assemble_confirm.py", "RUN as named under FINISH"', '("Matt/review/open_part.py", "RUN as named under THE CHECK and FINISH", "it seals your own division and hands over the rows of a part"), ("Matt/review/assemble_confirm.py", "RUN as named under FINISH"')
s = one(s, '"{{FORMULA_REST}}": a.formula_rest or sys.exit("REFUSED: say how 13:53 and 19:1-2 stand (--formula-rest)"), ', '"{{FIRST_N}}": str(T["parts"][0]["part"]), '); s = one(s, ' ap.add_argument("--formula-rest");', "")
s = one(s, '("Matt/book_strategy_Matt.md", "READ §3 and §5 to §7", "Matthew\'s witness rules, parents, unit types and hard places")', '("Matt/book_strategy_Matt.md", "READ §3 only", "Matthew\'s witness rules")')
p.write_bytes(s.encode("utf-8"))
print("ok")
