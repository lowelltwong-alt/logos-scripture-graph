from pathlib import Path
N = Path(r"C:\Users\lowel\AppData\Roaming\Claude\side-session-notes\local_f077ec81-ff5c-48f2-8473-8241f49e34e1\M8_DECISION_TRAIL_RULE.md"); t = N.read_text(encoding="utf-8"); a = "## Do now\n"; assert t.count(a) == 1
story = '''The writer first ended his praise of her at 6:9 and made 6:10 its own passage. Two reviewers objected that nothing changes between those verses: both still speak about her as "she". One also noticed that "awesome as an army with banners" ends both 6:4 and 6:10, and nowhere else in the book, so it frames the praise. The second-level reviewer sent that point up to the boss, who checked the Hebrew and joined the two. The other side's best case was that 6:10 starts with "Who is this?", like 3:6 and 8:5. But those verses also say she is "coming up", and 6:10 doesn't. Still open: whether 6:7 and 6:8 really belong together.'''
t = t.replace(a, '''## Every hard decision gets a short plain story, in every book
Lowell approved this form and length on 2026-12-14: "yes that length is good, do it for every book". The example Lowell approved (Song of Songs 6:4-10):

> ''' + story + '''

- Four to eight sentences: what was at stake, who argued what, the other side's best case, what decided it, and what is still open. No unit ids, lane names or tier words.
- It rests only on recorded steps and points to them. It is labelled as a summary, with its date and model, and a fresh reader checks it against the record.
- Closed books: the session m8-decision-index writes them. Books in progress write their own before they close, hardest first.

''' + a); N.write_text(t, encoding="utf-8", newline="\n")
p = Path(r"C:\Users\lowel\.claude\projects\C--Users-lowel-OneDrive-Desktop-Git-Projects\memory\m8-decision-trail-mandatory.md"); s = p.read_text(encoding="utf-8"); b = "**Old Testament and other closed books, later step:**"; assert s.count(b) == 1
s = s.replace(b, '''**The story form Lowell approved ("yes that length is good, do it for every book", 2026-12-14):** every hard decision in every book gets 4 to 8 plain sentences: what was at stake, who argued what, the other side's best case, what decided it, what is still open; no ids or tier words; resting only on recorded steps. The approved example (Song 6:4-10) is in the shared note M8_DECISION_TRAIL_RULE.md and in the index session's brief.

''' + b); p.write_text(s, encoding="utf-8", newline="\n"); print("rule and memory updated")
