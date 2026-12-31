"""For each corrected text not exactly in a reader's words: the words put in that stand in no reader's new text for that passage, and words taken out that no reader's old text holds.
usage: mine.py PROSE_SET.json FINDINGS.json"""
import json, re, sys
o = json.load(open(sys.argv[1], encoding="utf-8"))["items"]; F = json.load(open(sys.argv[2], encoding="utf-8")); F = F if isinstance(F, list) else F["findings"]
skip = ("reason_written_by", "/item", "/file", "/sha256"); norm = lambda s: re.sub(r"[^\w:]+", " ", s.lower()).strip()
new, old = {}, {}
for f in F:
    for x in f["fixes"]: new[f["decision_id"]] = new.get(f["decision_id"], "") + " | " + norm(x["new"] or ""); old[f["decision_id"]] = old.get(f["decision_id"], "") + " | " + norm(x["old"] or "")
def runs(text, pool):  # the longest-run cover of text by the pool; what is left over
    w = norm(text).split(); i = 0; left = []; cuts = 0
    while i < len(w):
        j = i
        while j < len(w) and " " + " ".join(w[i:j + 1]) + " " in " " + pool + " ": j += 1
        if j - i >= 3 or (j == len(w) and i == 0): i = j; cuts += 1
        else: left.append(w[i]); i += 1
    return " ".join(left), cuts
n = clean = 0
for x in o:
    if not x["own_wording"] or x["field"].endswith(skip) or x["field"].startswith("listed_because") or x["decision_id"][-3:] in ("109", "114"): continue
    n += 1; u = x["decision_id"]; a = [runs(p, new.get(u, "")) for p in x["put_in"]]; b = [runs(p, old.get(u, "")) for p in x["taken_out"]]; A = [p for p, _ in a if p]; B = [p for p, _ in b if p]
    if not A and not B: clean += 1; continue
    print(u[-3:], x["field"], ",".join(x["findings"]), "\n   mine in:", " / ".join(A)[:500], "\n   mine out:", " / ".join(B)[:300])
print("texts", n, "wholly in readers' words:", clean)
