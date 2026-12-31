"""Join the confirm reader's sittings, read from several packets, into one index and one seal for assemble_confirm.py, and prove row by row that what each sitting read is what stands in the final rows.
A sitting is given as PACKET_TODO,ROWS_FILE,LIST,OWN_FIRST,ANSWER[,ANSWER...]; ROWS_FILE and LIST are the ones the packet was made from. A row that several sittings read counts by the last one, and so does an asked change that several answered; the earlier answers are listed under `replaced`, and a fail or an unsettled change may be replaced only if one of its rows was changed after it was read.
Refuses when: a row that must be confirmed was read by no sitting; a field other than the position number differs between the rows a sitting read and the final rows; the row before or after it has another span now, unless a later sitting read it; an item of the final list was answered by no sitting, or by one whose list worded it otherwise; a seal is missing or answers other files.
usage: join_sittings.py --final ROWS --list FINAL_LIST --report FINAL_REPORT --sitting S1 --sitting S2 ... --out DIR   (writes todo_joined.json, own_first_joined.json, answers_joined.json, rows_read.v1.json)"""
import argparse, hashlib, json, sys
from pathlib import Path
ap = argparse.ArgumentParser(); ap.add_argument("--sitting", action="append", required=True)
for k in ("final", "list", "report", "out"): ap.add_argument("--" + k, required=True)
a = ap.parse_args(); IDX = "chunk_index_in_book"; j = lambda p: json.loads(Path(p).read_text(encoding="utf-8")); sha = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest(); rows = lambda p: [json.loads(x) for x in Path(p).read_text(encoding="utf-8").split("\n") if x.strip()]  # noqa: E731
body = lambda r: hashlib.sha256(json.dumps({k: v for k, v in r.items() if k != IDX}, sort_keys=True, ensure_ascii=False).encode("utf-8")).hexdigest()  # noqa: E731
def near(R):
    o = {}
    for i, r in enumerate(R): o[r["decision_id"]] = (R[i - 1]["span"] if i else None, R[i + 1]["span"] if i + 1 < len(R) else None)
    return o
F = rows(a.final); FB, FN, rep, lst, E = {r["decision_id"]: body(r) for r in F}, near(F), j(a.report), j(a.list), []
if rep.get("status") != "PASS" or rep["after_sha256"] != sha(a.final) or rep["list_sha256"] != sha(a.list): sys.exit("REFUSED: the report is not a passed check of these rows and this list")
need = [r["decision_id"] for r in F if r["decision_id"] in rep["content_changed"] or r["decision_id"] in rep["neighbours"] or r["decision_id"] in rep["open_rows"]]
got, item_by, parts, seal, answers, src, files, declined, hist, reads = {}, {}, [], [], [], [], {}, {}, {}, {}
for s, spec in enumerate(a.sitting, 1):
    todo, rf, lf, own, *ans = spec.split(","); T, O = j(todo), j(own); src.append({"sitting": s, "packet_index_sha256": sha(todo), "rows_sha256": sha(rf), "own_first_sha256": sha(own)})
    if T["rows_sha256"] != sha(rf) or T["fix_list_sha256"] != sha(lf): E.append("sitting %d: its packet was made from other rows or another list" % s); continue
    if O.get("status") != "PASS" or [p["answers_sha256"] for p in O["parts"]] != [sha(x) for x in ans] or [p["part"] for p in O["parts"]] != [p["part"] for p in T["parts"]]: E.append("sitting %d: the seal does not cover its parts and answers" % s)
    R = rows(rf); RB, RN = {r["decision_id"]: body(r) for r in R}, near(R); LI, FI = ({i["n"]: [i["rows"], i["kind"], i["wrong"], i["evidence"], i["should_stand"], i.get("new_rows")] for i in q["items"]} for q in (j(lf), lst))
    for p in T["parts"]:
        for k in p["rows"]:
            if got.get(k, {}).get("sitting") == s: E.append("%s is in two parts of sitting %d" % (k, s))
            got[k] = {"sitting": s, "part": p["part"], "read": RB[k], "near": RN[k]}; reads[(p["part"], k)] = RB[k]
        for n in p["items"]:
            if item_by.get(n, {}).get("sitting") == s: E.append("item %s is in two parts of sitting %d" % (n, s))
            item_by[n] = {"sitting": s, "part": p["part"], "same": LI[n] == FI.get(n)}
    for x in T["not_made"]: declined[x["n"]] = x
    parts += T["parts"]; seal += O["parts"]; answers += ans; files.update(T["files"]); hist[s] = T
if len({p["part"] for p in parts}) != len(parts): E.append("two sittings share a part number: build the later packet with --first-part")
E += ["item %s was worded otherwise when sitting %d answered it" % (n, g["sitting"]) for n, g in item_by.items() if not g["same"]]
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
E += ["%s must be confirmed and no sitting read it" % k for k in need if k not in got]; E += ["%s was read and is not in the final rows" % k for k in got if k not in FB]
for k, g in got.items():
    if k not in FB: continue
    if g["read"] != FB[k]: E.append("%s is not the row that sitting %d read" % (k, g["sitting"]))
    if g["near"] != list(FN[k]) and tuple(g["near"]) != FN[k]: E.append("%s: a row beside it has another span than when sitting %d read it" % (k, g["sitting"]))
E += ["item %s was answered by no sitting" % i["n"] for i in lst["items"] if i["n"] not in item_by]; E += ["item %s was answered and is not on the final list" % n for n in item_by if n not in {i["n"] for i in lst["items"]}]
if E: print(json.dumps({"status": "REFUSED", "errors": E[:12], "count": len(E)}, ensure_ascii=False)); sys.exit(2)
judge = [r["decision_id"] for r in F if r["decision_id"] in got]; ren = [k for k in rep["closer_needs"] if k not in got]; tab = [s for s, T in hist.items() if set(ren) <= set(T["renumbered_rows"]) | set(got)]
if ren and not tab: print(json.dumps({"status": "REFUSED", "errors": ["no sitting saw the table of the rows that only moved"]})); sys.exit(2)
O = Path(a.out); O.mkdir(parents=True, exist_ok=True); put = lambda n, x: open(O / n, "xb").write((json.dumps(x, ensure_ascii=False, indent=1) + "\n").encode("utf-8"))  # noqa: E731
put("todo_joined.json", {"book": hist[1]["book"], "joined_from": src, "rows_sha256": sha(a.final), "fix_list_sha256": sha(a.list), "judge_rows": judge, "renumbered_rows": ren, "items": [i["n"] for i in lst["items"]], "not_made": sorted(declined.values(), key=lambda x: x["n"]), "files": files, "parts": parts, "text_first": True, "replaced": replaced})
put("own_first_joined.json", {"status": "PASS", "joined_from": src, "parts": seal}); put("answers_joined.json", answers)
put("rows_read.v1.json", {"schema": "m8_rows_read.v1", "how": "MEASURED by join_sittings.py: the digest of every field but the position number, in the rows the sitting read and in the final rows", "final_rows_sha256": sha(a.final), "sittings": src, "rows": {k: {"sitting": got[k]["sitting"], "part": got[k]["part"], "as_read": got[k]["read"], "final": FB[k], "same": got[k]["read"] == FB[k]} for k in judge}})
print(json.dumps({"status": "JOINED", "sittings": len(src), "parts": len(parts), "rows": len(judge), "all_same": all(got[k]["read"] == FB[k] for k in judge), "moved_only": len(ren), "items": len(lst["items"]), "read_again": len(replaced["rows"]), "answered_again": len(replaced["items"])}))
