import json, re
P = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_L1_W7\work\notes.json"
n = json.load(open(P, encoding="utf-8"))
fixed = {"No §5 member; none claimed.": "No seal, trumpet, bowl, woe or sign member of the §5 register stands in 14:14-14:16; the row claims none.",
         "No §5 member in 15:2-15:4.": "No member of the §5 register stands in 15:2-15:4 (the sign is at 15:1, in W7-005); the row claims none."}
per_row = {("W7-012", 4): "Span 16:8-16:9 lies inside P28 (16:1-16:21) and straddles no parent seam (check_tiling.py GREEN); septet_member is in the §6 list; medium on an ungraded member seam, with the 16:8-16:11 rival named.",
           ("W7-013", 4): "Span 16:10-16:11 lies inside P28 (16:1-16:21) and straddles no parent seam (check_tiling.py GREEN); septet_member is in the §6 list; medium on an ungraded member seam, with the 16:8-16:11 rival named."}
for (rid, i), s in per_row.items():
    if n[rid][i] == "Inside P28; septet_member; medium.":
        n[rid][i] = s
per_row = {("W7-012", 4): "Span 16:8-16:9 lies inside P28 (16:1-16:21) and straddles no parent seam (check_tiling.py GREEN); septet_member is in the §6 list; medium on an ungraded member seam, with the 16:8-16:11 rival named.",
           ("W7-013", 4): "Span 16:10-16:11 lies inside P28 (16:1-16:21) and straddles no parent seam (check_tiling.py GREEN); septet_member is in the §6 list; medium on an ungraded member seam, with the 16:8-16:11 rival named."}
for (rid, i), s in per_row.items():
    if n[rid][i] == "Inside P28; septet_member; medium.":
        n[rid][i] = s
for rid, steps in n.items():
    for i, s in enumerate(steps):
        m = re.fullmatch(r"No speech in ([\d:-]+)\.", s)
        if m:
            v = m.group(1)
            steps[i] = f"No AUDITION hit in {v} (check.py) and the row quotes no speech there, so no speech extent or speaker is owed; {v} lies outside the §8 rule 7 speaker spans."
        elif s in fixed:
            steps[i] = fixed[s]
short = [(rid, i, s) for rid, st in n.items() for i, s in enumerate(st) if len(s) < 40]
open(P, "w", encoding="utf-8", newline="\n").write(json.dumps(n, ensure_ascii=False, indent=1) + "\n")
print("remaining short:", short)
