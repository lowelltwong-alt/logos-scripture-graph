"""story_absence2.py: wider than story_absence.py: for each 'no reviewer asked' story, every finding, target answer, end-review item, row check and doubt of the four reviews that is about that row AND speaks of a span change, a merge, a split, a rival being the better one, or puts the choice to the boss."""
import json, re
R = "C:/wt/logos-t423-m8-fable/.ai/scratch/multi_model_bible_chunking/M8_fable/sp_durable/Rev/review/landed/"; LID = json.load(open("landed_ids.json")); D = json.load(open("disputes_draft.json", encoding="utf-8"))
def t(e): return " ".join(t(x) for x in (e.values() if isinstance(e, dict) else e)) if isinstance(e, (list, dict)) else str(e)
P = re.compile(r"merg|span change|change of span|if the BOSS|BOSS (?:takes|decides|weigh|may|should)|one[- ]row rival|rival[^.;]{0,60}(?:has|gets|deserves|is owed|stronger|better|fits|natural)|(?:argues|speaks|tells|counts) (?:for|against) (?:the|a) (?:rival|seam|cut|row)|tells against|does not bear|not bear it|over-split|under-split|field span|SPLIT|JOIN\b|should (?:start|open|end|close|stand)|re-?seam|reseam", re.I)
n = 0
for e in D["entries"]:
    if "o reviewer asked" not in e["story"]: continue
    i = e["decision_id"]; J = LID[i]; sp = e["spans"][0]; print("\n%s %s landed %s" % (sp.replace("Rev.", ""), i, J))
    for l in ("L1", "L1F", "L2", "L2O"):
        d = json.load(open(R + "lens_%s_%s.json" % (l, i.split("-")[0]), encoding="utf-8"))
        for g in ("findings", "end_review", "rows_checked", "unresolved_uncertainty", "target_answers"):
            for f in d.get(g, []):
                s = t(f)
                if any(re.search(r"%s(?!\d)" % j, s) for j in J):
                    q = [m.group(0) for x in re.split(r"(?<=[.;])\s+", s) for m in [P.search(x)] if m]; h = [x for x in re.split(r"(?<=[.;])\s+", s) if P.search(x) and (g in ("findings", "end_review") or g == "rows_checked" and re.search(r"tells against|not bear|BOSS|merge", x, re.I))]
                    for x in h[:2]: n += 1; print("  %s %s %s | %s" % (l, g[:8], f.get("id", ""), x.replace("\n", " ")[:300]))
print("\n", n)
