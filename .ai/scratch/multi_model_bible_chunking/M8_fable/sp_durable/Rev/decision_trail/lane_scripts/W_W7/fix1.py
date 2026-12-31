import io
def sub(path, pairs):
    s = open(path, encoding="utf-8").read()
    for a, b, n in pairs:
        c = s.count(a); assert c == n, (path, a, c); s = s.replace(a, b)
    open(path, "w", encoding="utf-8", newline="\n").write(s)
sub("gen_w7.py", [
 ('return "\\u201c%s\\u201d (rp:Rev.%d.%d)" % (t, c, v)', 'return "%s (rp:Rev.%d.%d)" % (t, c, v)', 1),
 ('return "\\u201c%s\\u201d (sbl:Rev.%d.%d)" % (t, c, v)', 'return "%s (sbl:Rev.%d.%d)" % (t, c, v)', 1),
 ('return "\\u201c%s\\u201d" % t', 'return t', 1),
 ("a wording matter with no weight for the seam (EXTRACTED)", "a wording matter, not seam evidence (EXTRACTED)", 1),
 ('"In Rev_sbl.txt the SBLGNT text has no sign at {L} (EXTRACTED)."', '"In Rev_sbl.txt the SBLGNT text lacks a sign at {L} (EXTRACTED)."', 1),
 ('"For {cv} the SBLGNT wording is {S}, as Rev_sbl.txt prints it (EXTRACTED)."', '"For {cv} the SBLGNT wording is {S}, in the file Rev_sbl.txt (EXTRACTED)."', 1),
])
sub("rows_w7.py", [
 ("and the parent P25 in strategy_plan_Rev.json ends at 14:13", "and the parent in strategy_plan_Rev.json ends at 14:13", 1),
 ("as one row for both reapings in P26, since each half has", "as one row for both reapings, since both halves have", 1),
 ("keeps that reading inside P27 (EXTRACTED)", "keeps that reading inside the transition parent (EXTRACTED)", 1),
 ("the rest of P27 that the rivals would join", "the rest of the parent that the rivals would join", 1),
 ("and P27 ends there in strategy_plan_Rev.json", "and the parent ends there in strategy_plan_Rev.json", 1),
 ("14:17 carries no family formula in rev_device_inventory.json", "14:17 shows no family formula in rev_device_inventory.json", 1),
 ("with no ordinal (EXTRACTED)", "and no ordinal (EXTRACTED)", 1),
 ("since 15:2 carries no speech verb to head a hymn row", "since 15:2 lacks a speech verb to head a hymn row", 1),
])
print("ok")
