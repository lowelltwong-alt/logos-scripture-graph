from pathlib import Path
M = Path(r"C:\Users\lowel\.claude\projects\C--Users-lowel-OneDrive-Desktop-Git-Projects\memory"); p = M / "m8-decision-trail-mandatory.md"; t = p.read_text(encoding="utf-8")
a = "**Why:** future auditability."; assert t.count(a) == 1
t = t.replace(a, '''**This is chunking version 1; there will be more attempts.** Lowell, same day: "the goal is if their is a mistake or decision made a future ai or person can easly understand why it was done this way ve another way . and perhaps it can be improved over time. there will br more atempts by us to chunk this is jsut chunk v 1" and "so next tiem we chunk we need to remember this too".

**Why:** future auditability, and improvement from one version to the next.''')
b = "**How to apply:** "; assert t.count(b) == 1
t = t.replace(b, "**How to apply:** before any new chunking attempt, read the v1 index and its hardest decisions, and plan which ones to re-examine; compare versions by verse boundary, never by unit id (ids renumber); add corrections as new entries that point to the old one, never overwrite; keep blind reviewers of a new version from seeing the old decisions until they have given their own. Also, ")
p.write_text(t, encoding="utf-8", newline="\n"); i = M / "MEMORY.md"; s = i.read_text(encoding="utf-8"); c = "- [M8 decision trail is mandatory](m8-decision-trail-mandatory.md) — 2026-12-14:"; assert s.count(c) == 1
i.write_text(s.replace(c, "- [M8 decision trail is mandatory (chunking v1, more versions to come)](m8-decision-trail-mandatory.md) — **read before ANY new chunking attempt.** 2026-12-14:"), encoding="utf-8", newline="\n"); print("updated")
