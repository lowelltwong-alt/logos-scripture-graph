from pathlib import Path
N = Path(r"C:\Users\lowel\AppData\Roaming\Claude\side-session-notes\local_f077ec81-ff5c-48f2-8473-8241f49e34e1\M8_DECISION_TRAIL_RULE.md")
t = N.read_text(encoding="utf-8"); a = "- Write UNAVAILABLE where a step was not recorded. Never reconstruct a reason afterward.\n"; assert t.count(a) == 1
t = t.replace(a, "- Write UNAVAILABLE where a step was not recorded. Do not fill the gap while your book is being chunked; see the next section.\n")
b = "## Do not\n"; assert t.count(b) == 1
t = t.replace(b, '''## Old Testament and other closed books: rebuild later, as its own step
Lowell, 2026-12-14: "and the old testimate. if it wasnt done we can maybe reconstruct the decisions and figure it out later after the chunking is finished it can be added to the list of what to check".
- This waits until the chunking is finished. The list of what to rebuild is kept with the index (`GAPS.v1.md`).
- First recover what was really recorded (reviews, rulings, receipts, saved transcripts) and point to the file.
- Where nothing survives, a later review may work out a likely reason from the text and the unit. Label it RECONSTRUCTED, with the date, the model and the evidence used. Keep it apart from the original record and never present it as what the first writer or the boss thought.

''' + b)
N.write_text(t, encoding="utf-8", newline="\n"); print("rule note updated")
M = Path(r"C:\Users\lowel\.claude\projects\C--Users-lowel-OneDrive-Desktop-Git-Projects\memory"); p = M / "m8-decision-trail-mandatory.md"; s = p.read_text(encoding="utf-8")
c = "**Why:** future auditability, and improvement from one version to the next."; assert s.count(c) == 1
s = s.replace(c, '''**Old Testament and other closed books, later step:** Lowell, same day: "if it wasnt done we can maybe reconstruct the decisions and figure it out later after the chunking is finished it can be added to the list of what to check". After all books are chunked: recover recorded steps first, then rebuild missing ones, always labelled RECONSTRUCTED and kept apart from the original record. The list lives in `sp_durable/campaign/decision_index/GAPS.v1.md`.

''' + c); p.write_text(s, encoding="utf-8", newline="\n"); print("memory updated")
for q in sorted(M.glob("m8-decision-trail*")): print(q.name, len(q.read_text(encoding="utf-8")))
d = M / "m8-decision-trail-mandatory-2026-12-14.md"; print(d.read_text(encoding="utf-8")[:2600] if d.exists() else "no second note")
