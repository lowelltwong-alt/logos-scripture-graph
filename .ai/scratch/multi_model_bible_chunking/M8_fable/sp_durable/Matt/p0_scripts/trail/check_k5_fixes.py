"""Second, differently built check of the K5 fixes (P13, P14), for the orchestrating session. Read-only.
A (P13 class): from the fix log's per-row field record, not the change list's rows: (1) every change item an entry lists must have changed a field of that entry, or be a boundary item;
  (2) every item that changed a field of an entry's row must be listed under it.
B (P14 class): its own tokenizer (colon or dot, hyphen or en dash, C:V-V, C:V-C:V, Matt.C.V) reads every verse each blind reader's end-review question names; a question should stand in an
  entry's escalation if its filed verse is inside the passage or beside an edge, or a verse or range it names (same chapter, at most 40 verses, as the generator's rule) meets the passage.
usage: check_k5_fixes.py SP DISPUTES OUT.json (create-only)"""
import json, re, sys
from pathlib import Path
SP, out = Path(sys.argv[1]), sys.argv[3]; M = SP / "Matt"; D = json.loads(Path(sys.argv[2]).read_text(encoding="utf-8"))["entries"]; E = {e["decision_id"]: e for e in D}
J = lambda p: json.loads((M / p).read_text(encoding="utf-8"))  # noqa: E731
FL = {x["n"]: x for x in J("review/r1/FIX_LOG.b1-b6.json")["items"]}; FI = {x["n"]: x for x in J("review/r1/FIX_LIST.b1-b6.json")["items"]}
A1, A2 = [], []
for d, e in E.items():
    listed = {z["n"] for z in e["before_after"].get("fix_list_items") or []}
    for n in sorted(listed):
        if not (FL[n].get("rows") or {}).get(d) and FI[n]["kind"] != "boundary": A1.append({"entry": d[-3:], "item": n, "kind": FI[n]["kind"], "list_rows": [r[-3:] for r in FI[n]["rows"]], "log_rows": {r[-3:]: f for r, f in (FL[n].get("rows") or {}).items()}})
    for n, x in FL.items():
        if (x.get("rows") or {}).get(d) and n not in listed: A2.append({"entry": d[-3:], "item": n, "kind": FI[n]["kind"], "log_fields": x["rows"][d]})
R = [json.loads(l) for l in (M / "review/r1/rows_fixed.b6.jsonl").read_text(encoding="utf-8").split("\n") if l.strip()]
vk = lambda s: tuple(int(x) for x in s.split(".")[-2:])  # noqa: E731
span = {r["decision_id"]: tuple(vk(x) for x in r["span"].split("-")) for r in R}; order = [r["decision_id"] for r in R]
allv = sorted({(c, v) for l in (M / "Matt_rp.txt").read_text(encoding="utf-8").split("\n") if l.startswith("Matt.") for c, v in [vk(l.split("\t")[0])]})
nxt = {a: b for a, b in zip(allv, allv[1:])}; prv = {b: a for a, b in zip(allv, allv[1:])}
TOK = re.compile(r"(?:Matt\.)?(\d{1,2})[:.](\d{1,2})(?:\s*[-\u2013]\s*(?:(\d{1,2})[:.])?(\d{1,2}))?")
def named(t):
    s = set()
    for m in TOK.finditer(t):
        c1, v1 = int(m.group(1)), int(m.group(2)); c2, v2 = int(m.group(3) or c1), int(m.group(4) or v1)
        if not (1 <= c1 <= 28) or (c2, v2) < (c1, v1): continue
        s.add(("pt", (c1, v1))); s.add(("pt", (c2, v2)))
        if c1 == c2 and v2 - v1 <= 40: s.add(("rg", (c1, v1), (c2, v2)))
    return s
B = []; nq = 0
for w, nm in (("RS", "Sonnet"), ("RF", "Fable")):
    for q in json.loads((M / "decision_trail/readers" / w / ("review_%s.json" % w)).read_text(encoding="utf-8"))["end_review"]:
        nq += 1; fv = [(int(a), int(b)) for a, b in re.findall(r"(\d+):(\d+)", str(q["verse"]))]; ns = named(q["what"])
        for d in order:
            if d not in E: continue
            a0, b0 = span[d]; inside = lambda p: a0 <= p <= b0  # noqa: E731
            want = any(inside(p) or p == prv.get(a0) or p == nxt.get(b0) for p in fv) or any(inside(x[1]) for x in ns if x[0] == "pt") or any(x[1] <= b0 and a0 <= x[2] for x in ns if x[0] == "rg")
            has = q["what"] in E[d]["escalation"]
            if want and not has: B.append({"entry": d[-3:], "reader": nm, "filed_at": q["verse"], "question": q["what"][:160]})
json.dump({"A1_listed_but_not_changed": A1, "A2_changed_but_not_listed": A2, "B_questions_dropped": B, "questions": nq, "entries": len(E)}, open(out, "x", encoding="utf-8", newline="\n"), indent=1, ensure_ascii=False)
print({"A1": len(A1), "A2": len(A2), "B": len(B), "questions": nq}); [print("A1", x) for x in A1]; [print("A2", x) for x in A2]; [print("B", x) for x in B]
