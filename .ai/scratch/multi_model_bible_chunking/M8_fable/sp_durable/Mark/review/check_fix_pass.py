"""Check one fix pass: every asked change was answered, and nothing changed that was not asked for. Works for any lean book.
FIX_LIST.json (the orchestrator writes it): {"book", "rows_sha256": sha of BEFORE, "items": [{"n": 1, "rows": ["W2-001"],
  "kind": "boundary"|"fact"|"form"|"ruled_no_change", "wrong", "evidence", "should_stand",
  "new_rows": [{"decision_id", "span"}]}]}   new_rows only for a boundary item: the rows that replace "rows", in order.
  A ruled_no_change item is a change a reader asked for that a ruling refused: it carries "ruled_by" and "reason", the fix lane
  does not answer it, and the confirm record must list it as declined (lean_close_book.py, gate G5 owed changes).
An item that carries a reader's request has "source": "review". With --review REVIEW.json every row and open sentence end the
  review wants changed must be named by such an item: the closer alone would miss a dropped request on a row that changed for
  another reason.
FIX_LOG.json (the fix lane writes it): {"items": [{"n": 1, "status": "done"|"nothing_to_change"|"not_done",
  "rows": {"W2-001": ["boundary_rationale"]}, "note"}]}   a note is required unless the status is done.
Refuses to pass when: the list is not bound to BEFORE; an item has no answer or two; a changed field is not claimed under an
item that names its row; a claimed field did not change; the rows, spans or order differ from what the boundary items plan;
the numbering is not 1 to n; or a frozen field changed. It does not judge whether a change is right: the confirm pass does.
It also prints the rows lean_close_book.py will want confirmed: it compares whole rows by span, so a new position number
alone makes a row "changed" there; those are listed apart as renumbered_only.
usage: check_fix_pass.py --before F --after F --list F --log F [--review REVIEW.json] --out REPORT.json   (exit 0 = PASS; writes only REPORT)"""
import argparse, hashlib, json, sys
from pathlib import Path
IDX, FROZEN = "chunk_index_in_book", ("book", "model_id")
STATUS = ("done", "nothing_to_change", "not_done")


def rows(p): return [json.loads(x) for x in Path(p).read_text(encoding="utf-8").split("\n") if x.strip()]


def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def plan(before, items):
    """The (id, span) sequence the list asks for."""
    seq, bad = [(r["decision_id"], r["span"]) for r in before], []
    for it in items:
        new = it.get("new_rows")
        if it.get("kind") == "boundary" and not new: bad.append("item %s is a boundary item with no new_rows" % it["n"]); continue
        if new and it.get("kind") != "boundary": bad.append("item %s has new_rows but is not a boundary item" % it["n"]); continue
        if not new: continue
        ids = [a for a, _ in seq]
        if any(r not in ids for r in it["rows"]): bad.append("item %s names a row the rows no longer hold" % it["n"]); continue
        at = [ids.index(r) for r in it["rows"]]
        if at != list(range(at[0], at[0] + len(at))): bad.append("item %s: its rows are not neighbours in order" % it["n"]); continue
        seq[at[0]:at[-1] + 1] = [(x["decision_id"], x["span"]) for x in new]
    return seq, bad


def dropped(review, lst, before, before_sha):
    """Requests in the review that no item with source "review" names."""
    if review.get("rows_sha256") != before_sha: return ["the review is not bound to the rows before the pass"]
    named = {r for i in lst.get("items") or [] if i.get("source") == "review" for r in i["rows"]}; at = {r["span"]: r["decision_id"] for r in before}
    want = [x["decision_id"] for x in review.get("rows", []) if x.get("verdict") == "change"] + [at.get(x["span"], x["span"]) for x in review.get("open_end_rulings", []) if x.get("ruling") == "fix"]
    return ["the review asks for a change to %s and no item with source review names it" % r for r in dict.fromkeys(want) if r not in named]


def check(before, after, lst, log, before_sha):
    E = []; items = lst.get("items") or []; N = [i["n"] for i in items]; B = {r["decision_id"]: r for r in before}; A = {r["decision_id"]: r for r in after}
    if not items: E.append("the list holds no item")
    if lst.get("rows_sha256") != before_sha: E.append("the list is not bound to the rows before the pass")
    ruled = {i["n"] for i in items if i.get("kind") == "ruled_no_change"}
    E += ["item %s is ruled_no_change without ruled_by and a reason" % i["n"] for i in items if i["n"] in ruled and (not i.get("ruled_by") or len(str(i.get("reason") or "").split()) < 12)]
    E += ["item %s: unknown kind %r" % (i["n"], i.get("kind")) for i in items if i.get("kind") not in ("boundary", "fact", "form", "ruled_no_change")]
    if len(set(N)) != len(N): E.append("an item number is used twice in the list")
    if len(A) != len(after): E.append("a decision_id is used twice after the pass")
    if [r.get(IDX) for r in after] != list(range(1, len(after) + 1)): E.append("%s is not 1 to %d" % (IDX, len(after)))
    for i in items:
        miss = [r for r in i["rows"] if r not in B]
        if miss: E.append("item %s names rows that do not exist: %s" % (i["n"], miss))
    want, bad = plan(before, items); E += bad; got = [(r["decision_id"], r["span"]) for r in after]
    if want != got: E.append("rows, spans or order differ from the plan: %s" % [x for x in set(want) ^ set(got)][:6])
    may = {i["n"]: set(i["rows"]) | {x["decision_id"] for x in i.get("new_rows") or []} for i in items}; made = {x["decision_id"] for i in items for x in i.get("new_rows") or []}
    ans = log.get("items") or []; L = {}
    for x in ans:
        if x.get("n") not in may: E.append("the log answers item %s, which is not on the list" % x.get("n")); continue
        if x["n"] in L: E.append("the log answers item %s twice" % x["n"])
        L[x["n"]] = x
        if x.get("status") not in STATUS: E.append("item %s: unknown status %r" % (x["n"], x.get("status")))
        if x.get("status") == "done" and not any((x.get("rows") or {}).values()): E.append("item %s is done but names no changed field" % x["n"])
        if x.get("status") != "done" and len(str(x.get("note") or "").split()) < 4: E.append("item %s is not done and gives no reason" % x["n"])
        if x.get("status") != "done" and any((x.get("rows") or {}).values()): E.append("item %s is not done but claims changes" % x["n"])
        out = set(x.get("rows") or {}) - may[x["n"]]
        if out: E.append("item %s claims rows it does not name: %s" % (x["n"], sorted(out)))
    E += ["item %s has no answer in the log" % n for n in N if n not in L and n not in ruled]; E += ["item %s is ruled, so the log may not answer it" % n for n in N if n in L and n in ruled]
    claim = {(r, f): x["n"] for x in L.values() if x.get("status") == "done" for r, fs in (x.get("rows") or {}).items() if r in may[x["n"]] for f in fs}
    diff = {}
    for k in A:
        if k not in B: diff[k] = ["(new row)"]; continue
        d = sorted(f for f in set(A[k]) | set(B[k]) if f != IDX and A[k].get(f) != B[k].get(f))
        if d: diff[k] = d
        for f in d:
            if f in FROZEN: E.append("%s: %s may not change" % (k, f))
            elif (k, f) not in claim and not (f == "span" and k in made): E.append("%s: %s changed but no item's log claims it" % (k, f))
    for k, r in A.items():
        for f in FROZEN:
            if k not in B and r.get(f) != before[0].get(f): E.append("%s: new row with another %s" % (k, f))
        if k in B and set(r) != set(B[k]): E.append("%s: the set of fields changed: %s" % (k, sorted(set(r) ^ set(B[k]))))
        if k not in B and set(r) != set(before[0]) and not any(set(r) == set(q) for q in before): E.append("%s: a new row whose fields match no other row's" % k)
    for (k, f), n in sorted(claim.items()):
        if k in A and k in B and f not in diff.get(k, []): E.append("item %s claims %s of %s, which did not change" % (n, f, k))
    old = {r["span"]: r for r in before}; ch = [i for i, r in enumerate(after) if old.get(r["span"]) != r]
    need = sorted({j for i in ch for j in (i - 1, i, i + 1) if 0 <= j < len(after)}); ids = [r["decision_id"] for r in after]
    openi = [n for n in N if L.get(n, {}).get("status") != "done"]; asked = {r for i in items if i["n"] in openi for r in i["rows"] if r in A}
    content = [k for k in ids if k in diff]; near = {ids[j] for i, k in enumerate(ids) if k in diff for j in (i - 1, i + 1) if 0 <= j < len(ids)} - set(content)
    return {"status": "FAIL" if E else "PASS", "errors": E, "counts": {"items": len(N), "done": sum(x.get("status") == "done" for x in L.values()), "rows_before": len(before), "rows_after": len(after), "content_changed": len(content)},
            "open_items": openi, "open_rows": [k for k in ids if k in asked], "content_changed": {k: diff[k] for k in content}, "neighbours": [k for k in ids if k in near],
            "renumbered_only": [ids[i] for i in ch if ids[i] not in diff], "closer_needs": [ids[j] for j in need], "spans_changed": want != [(r["decision_id"], r["span"]) for r in before]}


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    for k in ("before", "after", "list", "log", "out"): ap.add_argument("--" + k, required=True)
    ap.add_argument("--review"); a = ap.parse_args(); j = lambda p: json.loads(Path(p).read_text(encoding="utf-8"))
    r = check(rows(a.before), rows(a.after), j(a.list), j(a.log), sha(a.before)); more = dropped(j(a.review), j(a.list), rows(a.before), sha(a.before)) if a.review else []
    r["errors"] += more; r["status"] = "FAIL" if r["errors"] else "PASS"; r["review_sha256"] = sha(a.review) if a.review else None; r = {"schema": "m8_fix_pass_check.v1", "before_sha256": sha(a.before), "after_sha256": sha(a.after), "list_sha256": sha(a.list), "log_sha256": sha(a.log), **r}
    Path(a.out).write_text(json.dumps(r, ensure_ascii=False, indent=1) + "\n", encoding="utf-8", newline="\n"); print(json.dumps({k: r[k] for k in ("status", "counts", "open_items")} | {"errors": r["errors"][:8], "closer_needs": len(r["closer_needs"])}, ensure_ascii=False)); sys.exit(0 if r["status"] == "PASS" else 2)
