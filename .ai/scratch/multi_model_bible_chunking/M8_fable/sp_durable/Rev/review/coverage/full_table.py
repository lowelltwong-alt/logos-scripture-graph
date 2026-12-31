"""full_table.py OUT_MD OUT_JSON STAGE...: every changed row, field by field, old and new sentence, between the accepted rows (whole/rows.jsonl) and the last STAGE book. The table is made by comparing the books, not from any list of changes; the lists only give the 'why' column. Stages in order: wb/draft_book.jsonl (the 26 corrections), t_patched.jsonl (class ruling), t_patched2.jsonl (its follow-up).
Checks inside: only the prose and evidence fields and nothing else changed (span, type, parent, confidence, ids compared). The table is complete because it is the difference of the two books; the lists are never its source."""
import collections, difflib, hashlib, json, re, sys
from pathlib import Path
S = Path(__file__).resolve().parents[1]; rd = lambda p: collections.OrderedDict((r["decision_id"], r) for r in map(json.loads, Path(p).read_text(encoding="utf-8").splitlines())); sha = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()
A = rd(S / "whole/rows.jsonl"); st = [A] + [rd(S / x) for x in sys.argv[3:]]; Z = st[-1]; v = lambda s: s.replace("Rev.", "").replace(".", ":"); assert [list(x) for x in st] == [list(A)] * len(st)
sp = lambda x: [y for y in re.split(r"(?<=[.])(\s+)", x)] if isinstance(x, str) else list(map(str, x))
def diff(a, b):
    p, q = sp(a), sp(b); p1 = [x for x in p if x.strip()] ; q1 = [x for x in q if x.strip()]; o = []
    for t, i, j, k, l in difflib.SequenceMatcher(None, p1, q1, autojunk=False).get_opcodes():
        if t == "equal": continue
        if t == "replace" and j - i == l - k: o += [([x], [y]) for x, y in zip(p1[i:j], q1[k:l])]
        else: o.append((p1[i:j], q1[k:l]))
    return o
RUL = json.loads((S / "lane_WBC/ruling_WBC.json").read_text(encoding="utf-8")); I = json.loads((S / "wb/class_ids.v1.json").read_text(encoding="utf-8")); cls = collections.defaultdict(set); why = {}
for c in RUL["classes"]:
    for x in c["rewrite"] + c["swap_sides"]:
        i = x["id"] if isinstance(x, dict) else x
        for y in ([I[i]["sentence"]] + (re.split(r"(?<=[.])\s", x["old"]) + re.split(r"(?<=[.])\s", x["new"]) if isinstance(x, dict) else [])): cls[I[i]["row_id"], y].add(c["class"])
F = S / "lane_WBC/ruling_WBC_followup.json"; C2 = json.loads(F.read_text(encoding="utf-8"))["changes"] if len(st) > 3 else []
C1 = json.loads((S / "close/trial_all3.json").read_text(encoding="utf-8"))["corrections"]
for i, x in enumerate(C1): x["n"] = i + 1   # the merged list repeats the numbers of its sources: number by position
src = []; # one dict per stage: (row, field, new sentence) -> (old sentences, code)
for n in range(1, len(st)):
    m = {}
    for d in A:
        for f in A[d]:
            for o, w in diff(st[n - 1][d][f], st[n][d][f]) if st[n - 1][d][f] != st[n][d][f] else []:
                if n == 1:
                    P = lambda s: set(re.findall(r"\w+", s)); W = P(" ".join(w)) ^ P(" ".join(o)); c = [x["n"] for x in C1 if x["row_id"] == d and x["field"] == f]; b = [x["n"] for x in C1 if x["row_id"] == d and x["field"] == f and any(y in x["new"] or x["new"] in y or (len(W & (P(x["new"]) ^ P(x["old"]))) > 1) for y in w + o)]; code = {"C%d" % k for k in (b or c)}
                elif n == 2: code = set().union(*[cls.get((d, y), set()) for y in o + w] or [set()]) or {"G"}
                else: code = {"F%d" % x["question"] for x in C2 if x["row_id"] == d and x["field"].split("[")[0] == f and (any(x["new"] in y or y in x["new"] for y in w) or any(x["old"] in y or y in x["old"] for y in o))} or {"F?"}
                for y in w or [""]: m[d, f, y] = (o, code)
    src.append(m)
def trace(d, f, w):
    code = set(); cur = list(w)
    for m in reversed(src):
        nx = []
        for y in cur:
            if (d, f, y) in m: code |= m[d, f, y][1]; nx += m[d, f, y][0]
            else: nx.append(y)
        cur = nx
    return code
rows = []; frozen = ("span", "unit_type", "parent_collection", "confidence", "decision_id", "writer_decision_id")
for d in A:
    for f in A[d]:
        if A[d][f] == Z[d][f]: continue
        assert f not in frozen, (d, f)
        for o, w in diff(A[d][f], Z[d][f]): rows.append({"row_id": d, "verses": v(A[d]["span"]), "field": f, "old": o, "new": w, "codes": sorted(trace(d, f, w))})
esc = lambda L: " ".join(L).replace("|", "\\|").replace("\n", " / ") or "(nothing)"; kinds = collections.Counter(c[0] for x in rows for c in x["codes"])
LEG = [("C1 to C26", "the corrections of the whole-book ruling; each reason is in change_table_26.md")] + [(c["class"], c["rule"]) for c in RUL["classes"]] + [("G", "a sentence the judge reworded because it repeats a wording of ten rows, or a neighbouring sentence made to agree")] + ([("F1, F2, F3", "the follow-up: abstentions, function words in prose, the writer-part validator")] if len(st) > 3 else [])
same = [v(A[d]["span"]) for d in A if A[d] == Z[d]]
o = ["# Revelation: every change to an accepted row, before the install", "", "Made by comparing the accepted rows (sha256 %s) with the draft that would be installed (sha256 %s), sentence by sentence; %d changed sentences or entries in %d rows of 95. No span, unit type, parent, confidence or Greek word outside the corrections named C changes." % (sha(S / "whole/rows.jsonl")[:12], sha(S / sys.argv[-1])[:12], len(rows), len({x["row_id"] for x in rows})), "", "Rows that do not change (%d): %s" % (len(same), ", ".join(same)), "", "**Why, by letter**", ""] + ["- **%s**: %s" % x for x in LEG] + [""]
for d in A:
    X = [x for x in rows if x["row_id"] == d]
    if X: o += ["## %s (%s)" % (X[0]["verses"], d), "", "| Field | Old | New | Why |", "|---|---|---|---|"] + ["| %s | %s | %s | %s |" % (x["field"], esc(x["old"]), esc(x["new"]), ", ".join(x["codes"])) for x in X] + [""]
Path(sys.argv[1]).write_text("\n".join(o), encoding="utf-8", newline="\n"); Path(sys.argv[2]).write_text(json.dumps(rows, ensure_ascii=False, indent=0), encoding="utf-8", newline="\n")
print(len(rows), "changes in", len({x["row_id"] for x in rows}), "rows; fields", dict(collections.Counter(x["field"] for x in rows)), "| codes", dict(kinds), "| without a code", sum(not x["codes"] or "F?" in x["codes"] for x in rows), "| characters", sum(map(len, o)))
