import json, re
d = json.load(open("disputes_draft.json", encoding="utf-8"))["entries"]; told = "W8-007 W8-008|W6-005 W6-006|W3-001|W5-001 W5-002|W7-005 W7-006|W7-007 W7-008|W7-014|W8-005 W8-006|W8-002 W8-003|W7-003 W7-004".split("|")
g = lambda t: re.sub(r"\s*\((?:EXTRACTED|MEASURED|REPORTED|INFERRED|ASSUMED)[^)]*\)|\(rp:Rev\.([\d.]+)\)|\s*as recorded in \S+|\s*in pmarks_Rev\.json|\s*per pmarks_Rev\.json", "", re.sub(r"book_strategy_Rev\.md|strategy_plan_Rev\.json", "plan", re.sub(r"rev_device_inventory\.json", "INV", str(t))))
n = 0; out = []
for e in d:
    w = int(re.match(r"W(\d+)", e["decision_id"])[1])
    if w > 8 or e["decision_id"] in told: continue
    n += 1; con = "moving the boundary" in " ".join(e["listed_because"])
    out.append("## %s | %s | %s%s" % (e["title"], e["decision_id"], re.findall(r"Confidence[^.]*", e["before_after"])[0], " | CONTESTED" if con else ""))
    out.append("RIVAL " + g(e["rival"])[:300]); out.append("DECIDED " + g(e["ruling"]["reason"])[: 620 if con else 430])
    if con:
        for p in e["positions"][1:]:
            if "touching" in p["view"]: out.append("- %s: %s" % (p["who"].split(",")[0][4:].split(" (")[0], g(p["view"].split("The main one: ")[-1])[:200]))
    if e["still_open"][:7] != "Nothing": out.append("OPEN " + g(e["still_open"])[:200])
open("bp_all.txt", "w", encoding="utf-8", newline="\n").write("\n".join(out)); print(n, len("\n".join(out)))
