from pathlib import Path
N = Path(r"C:\Users\lowel\AppData\Roaming\Claude\side-session-notes\local_f077ec81-ff5c-48f2-8473-8241f49e34e1\M8_DECISION_TRAIL_RULE.md"); t = N.read_text(encoding="utf-8"); a = "## Do now\n"; assert t.count(a) == 1
t = t.replace(a, '''## No book closes without it, full process or lean
Lowell, 2026-12-14: "why did it stop recording dispites?" and "dont let tha thappen agian in this m8".
- What happened (measured that day on main): the record was ordered on 2026-09-15 (OW-17) and checked by the full closing script. `LEAN_BOOK_PROCESS.v1.md` (2026-12-09) moved it to "once per batch" of five books, and `checks/lean_close_book.py` never checks for it. 26 lean books closed and none has the record.
- So the batch line in the lean process does not count as permission to skip it. Each book writes its own disputes record before it closes, even if the closing script does not ask for it yet.

''' + a); N.write_text(t, encoding="utf-8", newline="\n")
p = Path(r"C:\Users\lowel\.claude\projects\C--Users-lowel-OneDrive-Desktop-Git-Projects\memory\m8-decision-trail-mandatory.md"); s = p.read_text(encoding="utf-8"); b = "**Old Testament and other closed books, later step:**"; assert s.count(b) == 1
s = s.replace(b, '''**Why it had stopped (measured 2026-12-14):** OW-17 ordered the record on 2026-09-15 and the full closing script checks it, but the lean process of 2026-12-09 moved it to a batch step every five books and `checks/lean_close_book.py` never checks it, so 26 lean books closed on main without one. Lowell: "dont let tha thappen agian in this m8". Lesson: a mandatory record moved out of a per-book closing check stops being made; never move one into a batch promise without a check that blocks.

''' + b); p.write_text(s, encoding="utf-8", newline="\n"); print("rule and memory updated")
