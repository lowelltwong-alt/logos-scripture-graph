"""Build Rom/decision_trail/trail_reader_test.v1.json from the project's own files: the eight record readers KR1-KR8 with their marks and findings, every value changed
after they read it, each tied to the finding that asked for it, the row fix, the readers' later answers, and the find test. It judges nothing. What a person had to word
stands in reader_test_notes.v1.json beside it. It stops with REFUSED if a finding has neither a shown correction nor a reason, or a change names no finding.
usage (from sp_durable): python -B Rom/decision_trail/gen_reader_test_rom.py --write | --check | --out FILE"""
import argparse, collections, hashlib, json, os, sys
from pathlib import Path
sys.dont_write_bytecode = True
SP = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(SP / "campaign/decision_index"))
import check_minimum_trail as C  # noqa: E402

DT, KS = "Rom/decision_trail/", range(1, 9)
OUT, NOTES, READ, NOW, CORR = DT + "trail_reader_test.v1.json", DT + "reader_test_notes.v1.json", DT + "version_read_by_KR/disputes.json", "Rom/disputes.json", DT + "record_corrections.v1.json"
FINAL = "Rom/rows_v1_final.jsonl"
RANK = {"grade": ["false", "thin", "real"], "entry": ["false", "incomplete", "true"], "story": ["false", "incomplete", "true"]}


def J(p):
    return json.loads((SP / p).read_text(encoding="utf-8"))


def sha(p):
    return hashlib.sha256((SP / p).read_bytes()).hexdigest()


def rows(p):
    return [json.loads(x) for x in (SP / p).read_text(encoding="utf-8").splitlines() if x.strip()]


def build():
    bad, notes, old, new = [], J(NOTES), J(READ), J(NOW)
    final, was = rows(FINAL), rows(notes["rows_read"]["path"])
    unit_of = {r["span"]: r["decision_id"] for r in final}
    span_of = {v: k for k, v in unit_of.items()}
    title = {e["title"]: C.entry_key(e, new["entries"]) for e in new["entries"]}
    keys = {C.entry_key(e, new["entries"]): e for e in new["entries"]}
    if len(title) != len(new["entries"]):
        bad.append("two entries hold one title")

    # the readers ------------------------------------------------------------------------------------
    readers, finds, marks, later, doubts = [], collections.OrderedDict(), collections.defaultdict(list), [], []
    for k in KS:
        folder, name = f"{DT}readers/KR{k}/", f"KR{k}"
        rec, chk = folder + f"record_check_{name}.json", folder + f"reading_check_{name}.json"
        d, m = J(rec), J(chk)
        if d["disputes_sha256"] != sha(READ) or d["rows_sha256"] != sha(notes["rows_read"]["path"]):
            bad.append(f"{name} read another version of the record or of the rows")
        if m["lowest_share"] < 99:
            bad.append(f"{name}'s reading was measured at {m['lowest_share']}")
        for a, h in d["answers_sha256"].items():
            if sha(folder + a) != h:
                bad.append(f"{name}: {a} is not the file its report was built from")
        readers.append({"run": d["attempt_id"] + "#e1", "reader": name, "model_ordered": d["reviewer_model"], "record": rec, "record_sha256": sha(rec),
                        "read_disputes": READ, "read_disputes_sha256": d["disputes_sha256"], "read_rows_sha256": d["rows_sha256"], "own_verdict": d["verdict"], "counts": d["counts"],
                        "passages_graded": [g["decision_id"] for g in d["grades"]],
                        "measured_reading": {"least_share_of_any_file": m["lowest_share"], "files": len(m["shares"]), "tokens": m["tokens_total"], "check": chk, "check_sha256": sha(chk)}})
        for f in d["findings"]:
            finds[f["id"]] = {"id": f["id"], "reader": name, "decision_id": f["decision_id"], "decision_ids": [], "record_no": f.get("record_no"), "where": f["where"], "kind": f["kind"],
                              "text": f.get("text"), "why": f["why"]}
        for g in d["grades"]:
            marks[g["decision_id"]].append({"reader": name, "grade": g["grade"], "why": g["why"], "finding": g.get("finding")})
        for r in d["records"]:
            marks[r["decision_id"]].append({"reader": name, "record_no": r["record_no"], "record_covers": r["record_covers"], "entry": r["entry"], "story": r["story"], "why": r["note"], "findings": r["findings"]})
        ans = folder + f"later_answer_{name}.json"
        if (SP / ans).exists():
            later.append({"run": d["attempt_id"] + "#e1", "record": ans, "record_sha256": sha(ans)})

    # what changed after the read --------------------------------------------------------------------
    (a, _), (b, _) = C.leaves(old), C.leaves(new)
    diff = sorted(k for k in set(a) | set(b) if (k in a) != (k in b) or a.get(k) != b.get(k))
    changed, hit = [], set()

    def add(where, finding, **more):
        if finding not in finds:
            bad.append(f"{where}: {finding} is no finding of these readers")
            return
        if not any(c["where"] == where and c["finding"] == finding for c in changed):
            changed.append({"where": where, "finding": finding, **more})
        got = {k for k in diff if k == where or k.startswith(where + "/")}
        if not got:
            bad.append(f"{where} is listed as changed for {finding}, but it is the same in both versions")
        hit.update(got)
        u = where.split("/")[0]
        if u in keys and u != finds[finding]["decision_id"] and u not in finds[finding]["decision_ids"]:
            finds[finding]["decision_ids"].append(u)

    asked = collections.defaultdict(list)
    for c in J(CORR)["corrections"]:
        if not str(c["finding"]).startswith("KR"):
            continue
        if c.get("after_owner"):
            own = [title[c["title"]]] if c["title"] in title else []
        else:                                                                    # these were made before the owner's entries were added, so they never mean one of those
            own = [k for k, e in keys.items() if e["decision_id"] == c["entry"] and "earlier_entries" not in e]
        if len(own) != 1:
            bad.append(f"a correction for {c['finding']} fits {len(own)} entries")
            continue
        key = own[0]
        for f in [c["finding"], *(c.get("also_answers") or [])]:
            add(f"{key}/{c['field']}", f)
            asked[key, c["field"].split("/")[0]].append(f)
    for k in [k for k in diff if k not in hit and k.startswith("still_open/")]:       # the record's own list repeats each entry's open question
        own = [t for t in title if new["still_open"][int(k.split("/")[1])].startswith(t + ": ")]
        fs = list(dict.fromkeys(f for t in own for f in asked[title[t], "still_open"]))
        for f in fs:
            add(k, f, note="the record's own list repeats the entry's open question, and the generator writes it from the entry")
        if not fs:                                                                   # a line whose words are the same, moved down by a line that a correction added above it
            line = new["still_open"][int(k.split("/")[1])]
            above = new["still_open"][:int(k.split("/")[1])]
            added = [t for t in title if any(s.startswith(t + ": ") for s in above) and not any(s.startswith(t + ": ") for s in old["still_open"])]
            fs = list(dict.fromkeys(f for t in added for f in asked[title[t], "still_open"])) if line in old["still_open"] and len(above) - old["still_open"].index(line) == len(added) else []
            for f in fs:
                add(k, f, note="this line's words are unchanged; it stands lower in the list because this finding added a line above it")
        if not fs:
            bad.append(f"{k} changed, and no correction explains it")
    for r in notes["record_inputs_changed"]:
        add(r["where"], r["finding"], note=r["note"])
    left = [k for k in diff if k not in hit and k != "rows_sha256"]
    if left:
        bad.append(f"{len(left)} values changed and no finding is named: {left[:5]}")

    # the rows changed after the read -----------------------------------------------------------------
    x, y = ({r["decision_id"]: r for r in t} for t in (was, final))
    rc = notes["rows_change"]
    rows_changed = [{"decision_id": u, "field": f, "before_sha256": sorted(C.value_digests(x[u], f))[0], "after_sha256": sorted(C.value_digests(y[u], f))[0], "raised_by": rc["raised_by"].get(f"{u}/{f}")}
                    for u in y for f in sorted(set(x[u]) | set(y[u])) if x[u].get(f) != y[u].get(f)]
    for r in rows_changed:
        if not r["raised_by"] or any(f not in finds for f in r["raised_by"]):
            bad.append(f"the row change {r['decision_id']}/{r['field']} names no finding")
    since = {"rows_in_force_sha256": sha(FINAL), "rows_read": notes["rows_read"]["path"], "changes": rows_changed, "statement": rc["statement"], "confirm_execution_id": rc["confirm_execution_id"],
             "confirm_record": rc["confirm_record"], "confirm_record_sha256": sha(rc["confirm_record"]),
             "record_changes": [{"where": "rows_sha256", "before_sha256": sorted(C.digests_at(old, "rows_sha256"))[0], "after_sha256": sorted(C.digests_at(new, "rows_sha256"))[0],
                                 "cause": {"rows_change": rc["confirm_execution_id"]}}]}

    # every finding is answered -----------------------------------------------------------------------
    no = {n["finding"]: n for n in notes["not_followed"]}
    for i, f in finds.items():
        w = [c["where"] for c in changed if c["finding"] == i and not c.get("note")]
        w += [f"row {r['decision_id']}/{r['field']}" for r in rows_changed if i in r["raised_by"]]
        f["answer"] = "corrected" if w else "not followed" if i in no else None
        f["answered_in"] = w or None
        if i in no and w:
            bad.append(f"{i} is both corrected and not followed")
        if not f["answer"]:
            bad.append(f"{i} has neither a shown correction nor a reason for not following it")
        if i in no:
            f["reason"] = no[i]["why_not"]

    # the marks, the lowest of any reader --------------------------------------------------------------
    grades = []
    for u in [r["decision_id"] for r in final]:
        ms = marks.pop(u, [])
        if not ms:
            continue
        low = {k: min((m[k] for m in ms if m.get(k)), key=RANK[k].index, default=None) for k in RANK}
        worst = next((m["why"] for m in ms if m.get("grade") == low["grade"] and low["grade"]), None)
        g = {"span": span_of[u], "decision_id": u, **{k: v for k, v in low.items() if v}, "why": worst, "marks": ms}
        own = [f for m in ms for f in [m.get("finding"), *(m.get("findings") or [])] if f]
        if own:
            g["answered"] = [{"finding": f, "answer": finds[f]["answer"]} for f in dict.fromkeys(own)]
        if not low["grade"]:
            bad.append(f"{u} has marks on its entry and no grade of its reason")
        grades.append(g)
    if marks:
        bad.append(f"marks on passages that are not in the final rows: {sorted(marks)}")

    ft = dict(notes["find_test"])
    f = J(ft["record"])
    ft.update(record_sha256=sha(ft["record"]), model_ordered=f["model"], index_read_sha256=f["index_sha256"], answer_decision_id=f["answer_decision_id"], span=f["span"], steps=len(f["steps"]), answer=f["answer"],
              verdict=f["verdict"])
    doc = {"schema": "m8_trail_reader_test.v1", "book": "Rom", "rows_sha256": sha(notes["rows_read"]["path"]), "disputes_sha256": sha(READ),
           "read_version": {"path": READ, "sha256": sha(READ), "note": notes["read_version_note"]}, "readers": readers, "readers_note": notes["readers_note"], "limits": notes["limits"],
           "earlier_reads_note": notes["earlier_reads_note"], "readers_own_doubts": notes["readers_own_doubts"], "later_answers": later, "grades": grades, "findings": list(finds.values()),
           "row_statements_false": [{"reader": f"KR{k}", **s} for k in KS for s in J(f"{DT}readers/KR{k}/record_check_KR{k}.json")["row_statements_false"]], "row_statements_note": notes["row_statements_note"],
           "changed_since_read": sorted(changed, key=lambda c: (c["where"], c["finding"])), "not_followed": notes["not_followed"], "since_read_rows": since, "find_test": ft,
           "final_disputes_sha256": sha(NOW), "notes": {"path": NOTES, "sha256": sha(NOTES)}, "generated_by": DT + "gen_reader_test_rom.py"}
    return doc, bad


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser()
    z = ap.add_mutually_exclusive_group(required=True)
    z.add_argument("--write", action="store_true"), z.add_argument("--check", action="store_true"), z.add_argument("--out")
    z = ap.parse_args()
    doc, bad = build()
    if bad:
        print("REFUSED:", *bad[:40], sep="\n  ")
        sys.exit(1)
    data = (json.dumps(doc, ensure_ascii=False, indent=1) + "\n").encode("utf-8")
    p = Path(z.out) if z.out else SP / OUT
    if z.check:
        same = p.exists() and p.read_bytes() == data
        print("MATCH" if same else "DIFFERS", hashlib.sha256(data).hexdigest())
        sys.exit(0 if same else 1)
    if p.exists():
        print("REFUSED: it already exists; move it aside first:", p)
        sys.exit(1)
    p.write_bytes(data)
    print("WROTE", hashlib.sha256(data).hexdigest(), len(doc["grades"]), "passages,", len(doc["findings"]), "findings,", len(doc["changed_since_read"]), "changes,", len(doc["later_answers"]), "later answers")
