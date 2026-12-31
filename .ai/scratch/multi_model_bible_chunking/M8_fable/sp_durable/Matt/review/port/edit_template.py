"""Step 3: the reader brief for Matthew, from Luke's v2 as port_names.py left it. Counted edits; the two hand-written blocks are given whole."""
import re
from pathlib import Path
p = Path(__file__).resolve().parent / "BRIEF_READER.template.md"; t = p.read_text(encoding="utf-8")


def sub(old, new, n=1):
    global t
    c = t.count(old)
    if c != n: raise SystemExit("REFUSED: %d not %d of: %s" % (c, n, old[:90]))
    t = t.replace(old, new)


sub("# READER BRIEF: blind full read of Matt's candidate rows", "# READER BRIEF: blind full read of Matthew's candidate rows")
sub("You are one of them. Matt is long, so each reader's", "You are one of them. Matthew is long, so each reader's")
sub("Do not open: any other reader's or sitting's folder; Matt's receipts, its `freeze", "Do not open: any other reader's or sitting's folder; Matthew's receipts, its `freeze")
sub("  folders, its `close\\` folder or any list of open questions outside the files pinned below; any other book's folder; any other\n  model's chunking of Matt (`M1`",
    "  folders, its `decision_trail\\` folder or any list of open questions outside the files pinned below; any other book's folder; any other\n  model's chunking of Matthew (`M1`")
sub("texts). `... rules` prints the rules of use; run it once, before your first claim about a word. They bind you:",
    "texts). `... parsed` lists every word the two editions parse differently, with both parsings: run it once, and where a row leans on such a\n"
    "word, say so in `end_review`. `... rules` prints the rules of use; run it once, before your first claim about a word. They bind you:")
sub("the editions are PARSED DIFFERENTLY, cite both and choose neither. The data files behind it are {{WORDS_MB}} MB in all.\n**Never open one of them**; look words up. The other reader has the same files.",
    "the editions are PARSED DIFFERENTLY, cite both and choose neither. The data file behind it is {{WORDS_MB}} MB unpacked.\n**Never open it**; look words up. The other reader has the same file.")
sub("Mark a seam at the packet's first or last edge too, if you would cut there: a packet's edge is where the files were\ndivided, not a finding.",
    "Mark a seam at the packet's first or last edge too, if you would cut there: a packet's edge is where the files were\ndivided, not a finding. Put every place you doubted on `unsure`, also when you cut there: each one is counted.")
sub("  use the word lookup and say in `claim` what it showed.", "  use the word lookup and say in `claim` what it showed. Where it is a paragraph mark or a sign, test it by script in `SP\\Matt\\pmarks_Matt.json`.")
a, b = t.index("## MATTHEW'S FACTS YOU NEED"), t.index("## THE FILE FOR EACH PACKET"); assert 0 < a < b
t = t[:a] + """## MATTHEW'S FACTS YOU NEED

1. RP (Robinson-Pierpont, Byzantine) is the primary Greek witness. SBLGNT is the second and must be disclosed where the two
   differ and the difference bears on an edge. Verse numbers follow the World English Bible. Paragraph marks of any
   edition inform and never decide. A sign in SBLGNT marks a place where editions vary, not a difference by itself.
2. SBLGNT does not print {{ABSENT}}. That alone is no reason for or against a seam. **At 23:13 the two editions print
   different words under one number:** RP and the WEB have the woe on widows' houses at 23:13 and the woe on shutting the Kingdom at
   23:14; SBLGNT has the woe on shutting the Kingdom at 23:13 and no 23:14. A row that cites each edition by its own number is right.
3. The textual standing of a passage is never a reason for a seam, a grade or a lower confidence.
4. A row's reasons argue from Matthew's own text. Other uses of a word in Scripture may stand in a row's notes, with their
   source; they decide no seam. Let Scripture's own use of a word test what a row says the word means. Never let a disputed
   doctrine move an edge, and never settle one.
5. The tiers in parentheses (EXTRACTED, MEASURED, REPORTED, INFERRED, ASSUMED, UNAVAILABLE) say how a thing is known. A wrong tier
   matters where it makes a claim look better founded than it is.
6. Low confidence, honestly held, is not a fault.

""" + t[b:]
sub('No row of Matt ends inside an English sentence, so `open_end_rulings` stays empty. Write each file',
    'Where a row\'s heading is followed by OPEN SENTENCE END, that packet\'s\n`open_end_rulings` needs one entry for it: `{"span": "Matt.C.V-Matt.C.V", "ruling": "accept", "reason": "..."}`, or `"fix"`. Otherwise it stays\nempty. Write each file')
left = [x for x in re.findall(r".{0,30}(?<![.\w\\/-])Matt(?![.\w\\/-]).{0,20}", t)]
p.write_bytes(t.encode("utf-8")); print(len(t), "bare Matt left:", left)
