from pathlib import Path
N = Path(r"C:\Users\lowel\AppData\Roaming\Claude\side-session-notes\local_f077ec81-ff5c-48f2-8473-8241f49e34e1\M8_DECISION_TRAIL_RULE.md"); t = N.read_text(encoding="utf-8"); a = "## Do now\n"; assert t.count(a) == 1
t = t.replace(a, '''## Labels as well as the story
Lowell, 2026-12-14: "it shoudl also encode confidense conflict types. it needs it own taxompny for the issues or doube confidense reasons" and "in addition to that prose".
- Each decision also gets labels from one shared list: what is in question, why we doubt it, why we are confident, who or what disagrees, how it was settled, how much it matters, where it stands.
- The draft is `DECISION_TAXONOMY_DRAFT.v0.md` in this folder. The session m8-decision-index tests it and freezes v1. Do not label your book with the draft; wait for v1, and do not invent your own labels.

''' + a); N.write_text(t, encoding="utf-8", newline="\n")
p = Path(r"C:\Users\lowel\.claude\projects\C--Users-lowel-OneDrive-Desktop-Git-Projects\memory\m8-decision-trail-mandatory.md"); s = p.read_text(encoding="utf-8"); b = "**Old Testament and other closed books, later step:**"; assert s.count(b) == 1
s = s.replace(b, '''**Labels in addition to the story:** Lowell, same day: "it shoudl also encode confidense conflict types. it needs it own taxompny for the issues or doube confidense reasons" and "in addition to that prose". One shared, versioned taxonomy for every book and later version (what is in question, why doubt, why confident, who or what disagrees, how settled, how much it matters, status). Draft v0 is in the shared notes (DECISION_TAXONOMY_DRAFT.v0.md); the index session tests it with two blind coders and freezes v1 in `decision_index/`. Use only the frozen version; never invent per-book labels (589 low-confidence rows had 226 different ones).

''' + b); p.write_text(s, encoding="utf-8", newline="\n"); print("rule and memory updated")
