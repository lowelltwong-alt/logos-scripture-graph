from pathlib import Path
N = Path(r"C:\Users\lowel\AppData\Roaming\Claude\side-session-notes\local_f077ec81-ff5c-48f2-8473-8241f49e34e1\M8_DECISION_TRAIL_RULE.md"); t = N.read_text(encoding="utf-8"); a = "## Do now\n"; assert t.count(a) == 1
t = t.replace(a, '''## The reasons must be real and easy to find
Lowell, 2026-12-14: "make sure those reason are real and easy to find. not thin check the box answers".
A reason is real when it could only be about this passage:
- It names the words or event at the actual seam, quoted exactly from the source at that verse.
- It names the rival boundary by verse, gives the rival's best argument, and says what defeats it. "No shared word with 17:7" alone is thin.
- An objection states its evidence. A ruling says why, not only "upheld" or "dismissed". An open point says what would settle it.
- If the confidence is not high, it says what the doubt is.
How it is tested before a book closes:
1. A script refuses missing evidence, quotations not found at the cited verse, sentences reused across units, a rival without a verse, and a ruling without a reason.
2. A fresh reader who did not write or rule on the book reads the record of every hard decision and a random tenth of the rest, and grades each real, thin or false against the Bible text.
3. A fresh session, given only the index and the question "what was hardest in this book and why", must reach the right decision, its reason and its evidence in three steps or fewer.
Do not pad a thin old reason to make it pass. Mark it THIN and put it on the after-chunking list; anything added later is labelled RECONSTRUCTED.

''' + a); N.write_text(t, encoding="utf-8", newline="\n")
p = Path(r"C:\Users\lowel\.claude\projects\C--Users-lowel-OneDrive-Desktop-Git-Projects\memory\m8-decision-trail-mandatory.md"); s = p.read_text(encoding="utf-8"); b = "**Old Testament and other closed books, later step:**"; assert s.count(b) == 1
s = s.replace(b, '''**Real reasons, not box-ticking:** Lowell, same day: "make sure those reason are real and easy to find. not thin check the box answers". A reason must be specific to the passage: exact words at the seam, the rival by verse with its best argument and what defeats it, a ruling with its why. Test with a script, then a fresh reader grading real / thin / false, then a find-it-in-three-steps test. Never pad an old thin reason; mark it THIN. Measured 2026-12-14 over 5,154 units in 55 closed books: no reason under 20 words, 8 mostly copied, 65 thin rivals (all Proverbs, one-verse sayings); word counts are not proof of quality.

''' + b); p.write_text(s, encoding="utf-8", newline="\n"); print("rule and memory updated")
