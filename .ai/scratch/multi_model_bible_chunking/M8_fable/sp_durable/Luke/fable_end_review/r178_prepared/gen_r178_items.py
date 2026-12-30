"""R178 (coordinating session, 2026-12-22): every lean blind reader's end-review question stands in the end-review list byte for byte,
source = reader + file digest, the decision(s) under decision_ids. For each question of review_RF.json and review_RS.json: the routed item that
already holds its words byte for byte in any field, or else a new addendum item whose `order` is the question exactly. decision_ids are the
record's own: the entries of disputes.json whose escalation holds the question word for word (refused if none).
If a second argument names the index session's r178_questions.jsonl, each item's decision_ids also take the passages the closing check finds
for that question (its words, file and digest must match), so the check's passages stand inside decision_ids.
usage, from SP: gen_r178_items.py OUT_DIR [R178_QUESTIONS.jsonl]   (writes routed_items.r178.jsonl = the old items unchanged + the addendum, and r178_table.json/.md)"""
import hashlib, json, sys
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8")
O = Path(sys.argv[1]); O.mkdir(parents=True, exist_ok=True); B = Path("Luke"); h = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()  # noqa: E731
RT = B / "fable_end_review/routed_items.v1.jsonl"; DS = B / "disputes.json"
R = [json.loads(l) for l in RT.read_text(encoding="utf-8").splitlines() if l.strip()]; E = json.loads(DS.read_text(encoding="utf-8"))["entries"]
NAME = {"RF": "the Fable blind reader", "RS": "the Sonnet blind reader"}; WORD = {"RF": "Fable reader", "RS": "Sonnet reader"}
TOLD = {}
if len(sys.argv) > 2:
    for l in Path(sys.argv[2]).read_text(encoding="utf-8").splitlines():
        o = json.loads(l) if l.strip() else {}
        if o.get("book") == "Luke": TOLD[(o["reader_file"].split("/")[-1], int(o["question"]))] = o
new, table, bad = [], [], []
for x in ("RF", "RS"):
    f = B / ("decision_trail/readers/%s/review_%s.json" % (x, x)); d = json.loads(f.read_text(encoding="utf-8")); fs = h(f)
    for i, q in enumerate(d["end_review"], 1):
        w = q["what"]; ids = sorted(e["decision_id"] for e in E if w in json.dumps(e.get("escalation"), ensure_ascii=False))
        if not ids: bad.append("%s %d: in no entry's escalation" % (x, i)); continue
        check_ids = []
        if TOLD:
            o = TOLD.get((f.name, i))
            if not o or o["words"] != w or o["reader_sha256"] != fs: bad.append("%s %d: not matched in the check's question list (words or digest)" % (x, i)); continue
            check_ids = list(o["decision_ids"]); ids = sorted(set(ids) | set(check_ids))
        carried = [r["id"] for r in R if any(w in (v if isinstance(v, str) else json.dumps(v, ensure_ascii=False)) for v in r.values())]
        near = [r for r in R if set(r["decision_ids"]) & set(ids)]; named = [r["id"] for r in near if WORD[x] in json.dumps(r, ensure_ascii=False)]
        kind = "carried word for word" if carried else ("same passage, reader named in another field" if named else ("same passage only" if near else "no routed item on its passage"))
        nid = None
        if not carried:
            nid = "%s-Q%02d" % (x, i)
            new.append({"schema": "m8_fable_end_review_item.v1", "book": "Luke", "id": nid,
                        "from": "%s (%s), its end_review item %d: %s sha256 %s" % (NAME[x], d["reviewer_model"], i, f.as_posix(), fs),
                        "source": {"reader": x, "reviewer_model": d["reviewer_model"], "file": "sp_durable/" + f.as_posix(), "sha256": fs, "item": i, "verse": q["verse"], "packet": q["packet"]},
                        "ruling": "route_to_fable (R178: a blind reader's end-review question, carried word for word)",
                        "decision": "Not changed. The question stood in the record (disputes.json, the escalation of %s) but on no end-review list; R178 puts it here in the reader's own words." % ", ".join(ids),
                        "order": w, "status": "open", "decision_ids": ids})
        table.append({"reader": x, "item": i, "verse": q["verse"], "packet": q["packet"], "decision_ids": ids, "check_ids": check_ids, "carried_by": carried, "new_item": nid, "before_r178": kind, "same_passage_items": [r["id"] for r in near], "naming_the_reader": named})
if bad: print("REFUSED:", *bad, sep="\n"); sys.exit(1)
ids_old = {r["id"] for r in R}; assert not ids_old & {n["id"] for n in new}
out = O / "routed_items.r178.jsonl"; out.write_bytes(("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in R + new)).encode("utf-8"))
assert out.read_bytes().startswith(RT.read_bytes()), "the old items must stand unchanged at the head"
for n in new: assert n["order"] in out.read_text(encoding="utf-8")
from collections import Counter
C = Counter(t["before_r178"] for t in table)
meta = {"rule": "R178", "routed_items_before": {"path": RT.as_posix(), "sha256": h(RT), "items": len(R)}, "disputes_sha256": h(DS), "check_question_list": {"file": Path(sys.argv[2]).name, "from": "the index session's R178 check, supporting files", "sha256": h(sys.argv[2])} if TOLD else None, "questions": len(table), "new_items": len(new), "carried_already": sum(1 for t in table if t["carried_by"]), "before_r178": dict(C), "out_sha256": h(out)}
(O / "r178_table.json").write_bytes((json.dumps({"meta": meta, "rows": table}, ensure_ascii=False, indent=1) + "\n").encode("utf-8"))
md = ["# Luke: R178, the blind readers' end-review questions on the end-review list", "", "Made by `gen_r178_items.py` from `%s` (%s), `disputes.json` (%s) and both readers' `review_*.json`. Each question's passages are the entries whose escalation holds its words, together with the passages the closing check finds for it." % (RT.as_posix(), h(RT)[:12], h(DS)[:12]), "",
      "Before R178: " + "; ".join("%s %d" % (k, v) for k, v in sorted(C.items())) + ". Carried already, word for word: %d. New addendum items: %d." % (meta["carried_already"], len(new)), "",
      "| reader | item | verse | decisions | before R178 | same-passage items | now |", "|---|---|---|---|---|---|---|"]
md += ["| %s | %d | %s | %s | %s | %s | %s |" % (t["reader"], t["item"], t["verse"], ", ".join(i[-3:] for i in t["decision_ids"]), t["before_r178"], ", ".join(t["same_passage_items"]) or "-", ", ".join(t["carried_by"]) or t["new_item"]) for t in table]
(O / "r178_table.md").write_bytes(("\n".join(md) + "\n").encode("utf-8"))
print(json.dumps(meta, ensure_ascii=False))
