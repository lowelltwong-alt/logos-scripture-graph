"""A row that failed is corrected and read again by a later sitting. join_sittings.py: the last reading counts; the earlier answers are named as replaced; a fail may be replaced only if the row was changed after it. assemble_confirm.py: leaves the replaced answers out of the count and keeps them in the record under read_again.
usage: patch_js.py OLD_JOIN NEW_JOIN OLD_ASSEMBLE NEW_ASSEMBLE"""
import sys
from pathlib import Path
def go(src, dst, E):
    t = Path(src).read_text(encoding="utf-8")
    for a, b in E:
        if t.count(a) != 1: raise SystemExit("REFUSED: %d of %r" % (t.count(a), a[:70]))
        t = t.replace(a, b)
    open(dst, "xb").write(t.encode("utf-8"))
go(sys.argv[1], sys.argv[2], [
 ("A row that several sittings read counts by the last one.", "A row that several sittings read counts by the last one, and so does an asked change that several answered; the earlier answers are listed under `replaced`, and a fail or an unsettled change may be replaced only if one of its rows was changed after it was read."),
 ("got, item_by, parts, seal, answers, src, files, declined, hist = {}, {}, [], [], [], [], {}, {}, {}\n", "got, item_by, parts, seal, answers, src, files, declined, hist, reads = {}, {}, [], [], [], [], {}, {}, {}, {}\n"),
 ('        for k in p["rows"]: got[k] = {"sitting": s, "part": p["part"], "read": RB[k], "near": RN[k]}\n',
  '        for k in p["rows"]:\n            if got.get(k, {}).get("sitting") == s: E.append("%s is in two parts of sitting %d" % (k, s))\n            got[k] = {"sitting": s, "part": p["part"], "read": RB[k], "near": RN[k]}; reads[(p["part"], k)] = RB[k]\n'),
 ('            item_by[n] = {"sitting": s, "part": p["part"]}\n            if LI[n] != FI.get(n): E.append("item %s was worded otherwise when sitting %d answered it" % (n, s))\n',
  '            if item_by.get(n, {}).get("sitting") == s: E.append("item %s is in two parts of sitting %d" % (n, s))\n            item_by[n] = {"sitting": s, "part": p["part"], "same": LI[n] == FI.get(n)}\n'),
 ('''twice = sorted({k for p in parts for k in p["rows"] if sum(k in q["rows"] for q in parts) > 1})
if twice: E.append("rows read in two parts, so the answers cannot be joined as one: %s" % twice[:8])
''', '''E += ["item %s was worded otherwise when sitting %d answered it" % (n, g["sitting"]) for n, g in item_by.items() if not g["same"]]
AN = {p["part"]: j(x) for p, x in zip(parts, answers)}; replaced = {"rows": [], "items": []}
for p in parts:
    said = {r["decision_id"]: r for r in AN[p["part"]].get("rows") or []}; done = {i["n"]: i for i in AN[p["part"]].get("items") or []}
    for k in p["rows"]:
        if got[k]["part"] == p["part"]: continue
        replaced["rows"].append([p["part"], k, got[k]["part"]])
        if said.get(k, {}).get("verdict") != "pass" and reads[(p["part"], k)] == got[k]["read"]: E.append("%s failed in part %d and was not changed before part %d read it again" % (k, p["part"], got[k]["part"]))
    for n in p["items"]:
        if item_by[n]["part"] == p["part"]: continue
        replaced["items"].append([p["part"], n, item_by[n]["part"]])
        if done.get(n, {}).get("settled") is not True and not any(reads.get((p["part"], k)) != got[k]["read"] for k in p["rows"] if k in {q for i in lst["items"] if i["n"] == n for q in i["rows"] + [z["decision_id"] for z in i.get("new_rows") or []]}): E.append("item %s was not settled in part %d and none of its rows was changed before part %d answered it" % (n, p["part"], item_by[n]["part"]))
'''),
 ('"files": files, "parts": parts, "text_first": True}', '"files": files, "parts": parts, "text_first": True, "replaced": replaced}'),
 ('"items": len(lst["items"])}))', '"items": len(lst["items"]), "read_again": len(replaced["rows"]), "answered_again": len(replaced["items"])}))'),
])
go(sys.argv[3], sys.argv[4], [
 ('usage: assemble_confirm.py --todo', 'Where join_sittings.py joined several sittings, todo.json names the answers that a later sitting replaced; they are not counted, and they stay in confirm.json under read_again.\nusage: assemble_confirm.py --todo'),
 ('if T.get("text_first"):\n', '''again = []; rp = T.get("replaced") or {}
if rp:
    RR, RI = ({(p, k): q for p, k, q in rp[x]} for x in ("rows", "items")); keepr, keepi = [], []
    for y, p in zip(Y, T["parts"]):
        for r in y.get("rows") or []: (again.append({"decision_id": r["decision_id"], "part": p["part"], "read_again_in_part": RR[(p["part"], r["decision_id"])], "earlier_verdict": r.get("verdict"), "earlier_kind": r.get("kind"), "earlier_note": r.get("note")}) if (p["part"], r["decision_id"]) in RR else keepr.append(r))
        for i in y.get("items") or []: (again.append({"item": i["n"], "part": p["part"], "answered_again_in_part": RI[(p["part"], i["n"])], "earlier_settled": i.get("settled"), "earlier_note": i.get("note")}) if (p["part"], i["n"]) in RI else keepi.append(i))
    X["rows"] = keepr; X["items"] = sorted(keepi, key=lambda i: T["items"].index(i["n"]) if i["n"] in T["items"] else 10 ** 9)
if T.get("text_first"):
'''),
 ('"assembled_by": "assemble_confirm.py"}', '"assembled_by": "assemble_confirm.py", **({"read_again": again} if again else {})}'),
])
