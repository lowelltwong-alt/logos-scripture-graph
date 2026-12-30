"""Tests of check_fix_pass.py, mk_confirm_packet.py and assemble_confirm.py on real rows with made-up fixes; nothing is written
outside WORKDIR. usage: test_fix_tools.py SP BOOK ROWS.jsonl WORKDIR SPLIT_ID MID   (SPLIT_ID: a row of two or more verses,
split after verse MID, e.g. W9-007 13:2)"""
import copy, hashlib, json, shutil, subprocess, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE)); sys.dont_write_bytecode = True
import check_fix_pass as c  # noqa: E402
sp, book, rowsf, wd, sid, mid = sys.argv[1], sys.argv[2], Path(sys.argv[3]), Path(sys.argv[4]), sys.argv[5], sys.argv[6]; wd = wd / "t"; shutil.rmtree(wd, ignore_errors=True); wd.mkdir(parents=True)
B = c.rows(rowsf); h = c.sha(rowsf); n = 0; bad = []; pos = [r["decision_id"] for r in B].index(sid); far, near = B[0], B[pos + 3]; quiet = B[40]["decision_id"]; s, e = B[pos]["span"].split("-"); ch, v = map(int, mid.split(":"))
sp1, sp2 = "%s-%s.%d.%d" % (s, book, ch, v), "%s.%d.%d-%s" % (book, ch, v + 1, e)


def ok(name, cond, got=""):
    global n; n += 1; print("PASS" if cond else "FAIL", name, "" if cond else str(got)[:400])
    if not cond: bad.append(name)


def made():
    A = copy.deepcopy(B); A[0]["boundary_rationale"] += " Tested."; A[pos + 3]["device_notes"] = "changed note"; a1, a2 = copy.deepcopy(A[pos]), copy.deepcopy(A[pos])
    a1["span"], a2["span"], a2["decision_id"] = sp1, sp2, sid + "b"; a1["boundary_rationale"] = "first half"; a2["boundary_rationale"] = "second half"; A[pos:pos + 1] = [a1, a2]
    for i, r in enumerate(A, 1): r[c.IDX] = i
    I = [{"n": 1, "rows": [far["decision_id"]], "kind": "fact", "wrong": "w", "evidence": "e", "should_stand": "s"}, {"n": 2, "rows": [sid], "kind": "boundary", "wrong": "w", "evidence": "e", "should_stand": "two rows", "new_rows": [{"decision_id": sid, "span": sp1}, {"decision_id": sid + "b", "span": sp2}]},
         {"n": 3, "rows": [near["decision_id"]], "kind": "form", "wrong": "w", "evidence": "e", "should_stand": "s"}, {"n": 4, "rows": [far["decision_id"]], "kind": "form", "wrong": "w", "evidence": "e", "should_stand": "s"}]
    G = [{"n": 1, "status": "done", "rows": {far["decision_id"]: ["boundary_rationale"]}}, {"n": 2, "status": "done", "rows": {sid: ["boundary_rationale", "span"], sid + "b": ["boundary_rationale"]}}, {"n": 3, "status": "done", "rows": {near["decision_id"]: ["device_notes"]}}, {"n": 4, "status": "nothing_to_change", "rows": {}, "note": "the row already says this plainly"}]
    I.append({"n": 5, "rows": [quiet], "kind": "ruled_no_change", "wrong": "w", "evidence": "e", "should_stand": "two rows", "ruled_by": "a test ruler", "reason": "the question at 4:40 needs the storm of 4:37 before it, so the scene stays whole"})
    return A, {"book": book, "rows_sha256": h, "items": I}, {"items": G}


def errs(f):
    A, L, G = made(); f(A, L, G); return c.check(B, A, L, G, h)["errors"]


A, L, G = made(); r = c.check(B, A, L, G, h); ok("a good pass", r["status"] == "PASS", r["errors"]); ok("every later row is renumbered only", len(r["renumbered_only"]) >= len(B) - pos - 3, len(r["renumbered_only"])); ok("the open items are listed", r["open_items"] == [4, 5] and r["open_rows"] == [far["decision_id"], quiet], (r["open_items"], r["open_rows"]))
ok("content changes are the four rows", set(r["content_changed"]) == {far["decision_id"], sid, sid + "b", near["decision_id"]}, r["content_changed"])
arms = [("list bound to other rows", lambda A, L, G: L.update(rows_sha256="0"), "not bound"), ("an item unanswered", lambda A, L, G: G["items"].pop(2), "no answer"), ("an item answered twice", lambda A, L, G: G["items"].append(G["items"][0]), "twice"),
        ("an answer to no item", lambda A, L, G: G["items"].append({"n": 9, "status": "done", "rows": {}}), "not on the list"), ("a silent change", lambda A, L, G: A[5].update(device_notes="x"), "no item's log claims"), ("a silent change in a named row", lambda A, L, G: A[0].update(device_notes="x"), "no item's log claims"),
        ("a false claim", lambda A, L, G: A[0].update(boundary_rationale=B[0]["boundary_rationale"]), "did not change"), ("a claim on a row the item does not name", lambda A, L, G: G["items"][0]["rows"].update({B[7]["decision_id"]: ["device_notes"]}), "does not name"),
        ("not done, no reason", lambda A, L, G: G["items"][3].update(note=""), "gives no reason"), ("not done, yet claims", lambda A, L, G: G["items"][3].update(rows={far["decision_id"]: ["boundary_rationale"]}), "claims changes"), ("done, nothing named", lambda A, L, G: G["items"][0].update(rows={}), "names no changed field"),
        ("unknown status", lambda A, L, G: G["items"][0].update(status="ok"), "unknown status"), ("a row dropped", lambda A, L, G: A.pop(9), "differ from the plan"), ("a span moved without a boundary item", lambda A, L, G: A[4].update(span=A[5]["span"]), "differ from the plan"), ("the split put in the wrong place", lambda A, L, G: A[pos].update(span=sp2), "differ from the plan"),
        ("rows swapped", lambda A, L, G: A.__setitem__(slice(2, 4), [A[3], A[2]]), "differ from the plan"), ("numbering not redone", lambda A, L, G: A[-1].update({c.IDX: 1}), "is not 1 to"), ("a frozen field", lambda A, L, G: A[0].update(model_id="x"), "may not change"), ("a frozen field in a new row", lambda A, L, G: A[pos + 1].update(model_id="x"), "another model_id"),
        ("a field added", lambda A, L, G: A[0].update(extra=1), "set of fields"), ("a new row with a field missing", lambda A, L, G: A[pos + 1].pop("device_notes"), "match no other row"), ("new_rows on a fact item", lambda A, L, G: L["items"][0].update(new_rows=[{"decision_id": "q", "span": "q"}]), "not a boundary item"),
        ("a boundary item with no plan", lambda A, L, G: L["items"][1].pop("new_rows"), "no new_rows"), ("an item naming no real row", lambda A, L, G: L["items"][0].update(rows=["nope"]), "do not exist"), ("a doubled id", lambda A, L, G: A[pos + 1].update(decision_id=sid), "used twice"), ("item number twice", lambda A, L, G: L["items"][3].update(n=1), "twice in the list"), ("an empty list", lambda A, L, G: L.update(items=[]), "no item"), ("a ruled item answered by the lane", lambda A, L, G: G["items"].append({"n": 5, "status": "done", "rows": {}}), "may not answer"), ("a ruling with no reason", lambda A, L, G: L["items"][4].update(reason="no"), "without ruled_by"), ("a ruling by nobody", lambda A, L, G: L["items"][4].pop("ruled_by"), "without ruled_by"), ("an unknown kind", lambda A, L, G: L["items"][0].update(kind="style"), "unknown kind"), ("a ruled row changed anyway", lambda A, L, G: A[40].update(device_notes="x"), "no item's log claims")]
for nm, f, want in arms: x = errs(f); ok("refused: " + nm, any(want in y for y in x), x)
rv = {"rows_sha256": h, "rows": [{"decision_id": sid, "verdict": "change"}, {"decision_id": far["decision_id"], "verdict": "change"}, {"decision_id": quiet, "verdict": "change"}, {"decision_id": B[9]["decision_id"], "verdict": "keep"}], "open_end_rulings": [{"span": near["span"], "ruling": "fix"}, {"span": B[9]["span"], "ruling": "accept"}]}; A, L, G = made()
for i in L["items"]: i["source"] = "review"
ok("no request dropped", c.dropped(rv, L, B, h) == [], c.dropped(rv, L, B, h)); L["items"][0]["source"] = L["items"][3]["source"] = "orchestrator"; x = c.dropped(rv, L, B, h); ok("a dropped request on a row changed for another reason is found", len(x) == 1 and far["decision_id"] in x[0], x)
L["items"][2].pop("source"); ok("a dropped open sentence end is found", any(near["decision_id"] in y for y in c.dropped(rv, L, B, h))); ok("a review of other rows is refused", "not bound" in c.dropped({**rv, "rows_sha256": "0"}, L, B, h)[0]); A, L, G = made()
w = lambda p, o: Path(p).write_text("".join(json.dumps(q, ensure_ascii=False) + "\n" for q in o) if isinstance(o, list) else json.dumps(o, ensure_ascii=False), encoding="utf-8", newline="\n")  # noqa: E731
P = {k: str(wd / k) for k in ("after.jsonl", "list.json", "log.json", "report.json", "pk", "ans.json", "confirm.json")}; w(P["after.jsonl"], A); w(P["list.json"], L); w(P["log.json"], G)
run = lambda *a: subprocess.run([sys.executable, "-B", *map(str, a)], capture_output=True, text=True, encoding="utf-8")  # noqa: E731
pk = [HERE / "mk_confirm_packet.py", sp, book, "--before", rowsf, "--after", P["after.jsonl"], "--list", P["list.json"], "--log", P["log.json"], "--report", P["report.json"], "--out", P["pk"]]
q = run(HERE / "check_fix_pass.py", "--before", rowsf, "--after", P["after.jsonl"], "--list", P["list.json"], "--log", P["log.json"], "--out", P["report.json"]); ok("check, command line", q.returncode == 0, q.stdout + q.stderr); q = run(*pk); ok("packet built", q.returncode == 0, q.stdout + q.stderr); print("  ", q.stdout.strip())
T = json.loads((wd / "pk/todo.json").read_text(encoding="utf-8")); tx, rw = ((wd / "pk" / f).read_text(encoding="utf-8") for f in ("CONFIRM_text.md", "CONFIRM_rows.md")); ok("the closer's rows are all in the packet", set(r["closer_needs"]) <= set(T["judge_rows"] + T["renumbered_rows"]), set(r["closer_needs"]) - set(T["judge_rows"] + T["renumbered_rows"]))
ok("every judged row shows whole", all(("### %s " % k) in rw for k in T["judge_rows"]) and rw.count("**The whole row as it stands now**") == len(T["judge_rows"])); ok("before and now shown", B[0]["boundary_rationale"] in rw and "Tested." in rw); ok("the split's verses are in the text", "## %d:%d\n" % (ch, v) in tx and "## %d:%d\n" % (ch, v + 1) in tx); ok("a row whose change was refused is in the packet", quiet in T["judge_rows"] and "a change was asked for" in rw and "a test ruler" in rw); ok("the refused changes are listed", [x["n"] for x in T["not_made"]] == [4, 5], T["not_made"]); ok("no reader is named", not any(x in rw.lower() for x in ("sonnet", "fable", "raised_by")))
q = run(*pk); ok("a second build is refused", q.returncode != 0); w(P["log.json"], {**G, "x": 1}); q = run(*pk[:-1], str(wd / "pk2")); ok("a changed log is refused", "not the file the check passed" in q.stderr, q.stderr)
X = {"reviewer_model": "claude-sonnet-5-5", "rows": [{"decision_id": k, "verdict": "pass", "note": ""} for k in T["judge_rows"]], "items": [{"n": i, "settled": True, "note": "the words at 4:37 and 4:40 bear this out"} for i in T["items"]], "renumbered_table_read": True, "open_end_rulings": []}


def asm(x, model="claude-sonnet-5-5", rows=None):
    w(P["ans.json"], x); Path(P["confirm.json"]).unlink(missing_ok=True); q = run(HERE / "assemble_confirm.py", "--todo", wd / "pk/todo.json", "--answers", P["ans.json"], "--rows", rows or P["after.jsonl"], "--model", model, "--writer-model", "claude-opus-5-5", "--out", P["confirm.json"]); return q.returncode, q.stdout, json.loads(Path(P["confirm.json"]).read_text(encoding="utf-8")) if Path(P["confirm.json"]).exists() else None


q = asm(X); ok("all pass: verdict pass", q[0] == 0 and q[2]["verdict"] == "pass", q[1]); old = {z["span"]: z for z in B}; cg = [i for i, z in enumerate(A) if old.get(z["span"]) != z]; need = {A[k]["decision_id"] for i in cg for k in (i - 1, i, i + 1) if 0 <= k < len(A)}
ok("the refused changes are declined, with reasons", [x["decision_id"] for x in q[2]["declined"]] == sorted([far["decision_id"], quiet]) and all(len(x["reason"].split()) > 12 for x in q[2]["declined"]), q[2]["declined"]); ok("the closer's own G5 rule is met", need <= set(q[2]["checked_decision_ids"]) and q[2]["rows_sha256"] == hashlib.sha256(Path(P["after.jsonl"]).read_bytes()).hexdigest())
y = copy.deepcopy(X); y["rows"][1].update(verdict="fail", kind="boundary", note="the seam cuts the reply off from its question"); q = asm(y); ok("a boundary fail gives verdict fail", q[2]["verdict"] == "fail" and q[2]["boundary_failures"] == [X["rows"][1]["decision_id"]], q[1]); y = copy.deepcopy(X); y["items"][0].update(settled=False, note="the sentence still says the same wrong thing"); ok("an unsettled item gives verdict fail", asm(y)[2]["verdict"] == "fail")
for nm, f in (("a row unanswered", lambda x: x["rows"].pop()), ("a row answered twice", lambda x: x["rows"].append(x["rows"][0])), ("an item unanswered", lambda x: x["items"].pop()), ("a fail with no note", lambda x: x["rows"][0].update(verdict="fail", kind="fact")), ("a fail with no kind", lambda x: x["rows"][0].update(verdict="fail", note="one two three four five six seven")), ("a refused change settled with no note", lambda x: x["items"][4].update(note="")), ("a verdict of keep", lambda x: x["rows"][0].update(verdict="keep")), ("table not read", lambda x: x.update(renumbered_table_read=False)), ("another model named", lambda x: x.update(reviewer_model="claude-fable-5-2")), ("settled not true or false", lambda x: x["items"][0].update(settled="yes")), ("an open end with no reason", lambda x: x.update(open_end_rulings=[{"span": "s", "ruling": "accept"}]))):
    y = copy.deepcopy(X); f(y); q = asm(y); ok("assembler refuses: " + nm, q[0] == 2 and q[2] is None, q[1])
ok("assembler refuses the writer's model", asm({**X, "reviewer_model": "claude-opus-5-5"}, "claude-opus-5-5")[0] == 2); ok("assembler refuses other rows", asm(X, rows=rowsf)[0] == 2)
w(P["log.json"], G); q = run(*pk[:-1], str(wd / "pp"), "--part-kb", "12"); ok("a packet in parts is built", q.returncode == 0, q.stdout + q.stderr); print("  ", q.stdout.strip()); M = json.loads((wd / "pp/todo.json").read_text(encoding="utf-8")); PT = M["parts"]; one = {k: v for k, v in M.items() if k not in ("files", "parts")}
ok("parts: more than one, and together the same rows and items", len(PT) > 1 and [k for p in PT for k in p["rows"]] == T["judge_rows"] and sorted(i for p in PT for i in p["items"]) == sorted(T["items"]) and one == {k: v for k, v in T.items() if k != "files"})
F = {f: (wd / "pp" / f).read_text(encoding="utf-8") for f in M["files"]}; ok("parts: files at their digests", all(hashlib.sha256(F[f].encode("utf-8")).hexdigest() == x for f, x in M["files"].items()))
ok("parts: each row whole once, with its verses in the same part", all(sum(("### %s " % k) in F[p["files"][1]] for p in PT) == 1 for k in T["judge_rows"]) and all("## %s:%s\n" % tuple(z["span"].split("-")[e_].split(".")[1:]) in F[p["files"][0]] for p in PT for k in p["rows"] for z in A if z["decision_id"] == k for e_ in (0, -1)))
st = lambda z: "%s:%s" % tuple(z["span"].split("-")[0].split(".")[1:]); at_ = {z["decision_id"]: n_ for n_, z in enumerate(A)}  # noqa: E731
ok("parts: the text files mark no verse and name no row, item or change", not any(x in F[p["files"][0]] for p in PT for x in ("(context)", "M8-", "CHANGED", "Item ")))
ok("parts: every edge of a judged row is on its part's list, and the list holds as many other places", all(st(z) in p["places"] or at_[z["decision_id"]] == 0 for p in PT for k in p["rows"] for z in A[at_[k]:at_[k] + 2]) and all(abs(len(p["places"]) - 2 * sum(v_ in {st(z) for z in A} for v_ in p["places"])) <= 1 for p in PT))
ok("parts: the list says which is which nowhere", all(", ".join(p["places"]) in F[p["files"][0]] and "does not say which" in F[p["files"][0]] for p in PT))
ok("parts: every item stands with a row it names", all(set(it["rows"] + [x["decision_id"] for x in it.get("new_rows") or []]) & set(p["rows"]) for p in PT for it in L["items"] if it["n"] in p["items"])); ok("parts: the table comes once, at the end", [("## Part 3" in F[p["files"][1]]) for p in PT] == [False] * (len(PT) - 1) + [bool(T["renumbered_rows"])])


def firsts():
    o = []
    for p_ in PT: o.append(str(wd / ("D%02d.json" % p_["part"]))); w(o[-1], {"part": p_["part"], "reviewer_model": "claude-sonnet-5-5", "places": [{"at": v_, "turn": "yes", "why": "made up for tests"} for v_ in p_["places"]], "elsewhere": []})
    return o


def pasm(f=lambda Y: None):
    Y = [{"reviewer_model": X["reviewer_model"], "rows": [r for r in X["rows"] if r["decision_id"] in p["rows"]], "items": [i for i in X["items"] if i["n"] in p["items"]], "renumbered_table_read": p is PT[-1], "open_end_rulings": []} for p in PT]; Y = copy.deepcopy(Y); f(Y); fs = []
    for i, y in enumerate(Y, 1): fs.append(str(wd / ("A%02d.json" % i))); w(fs[-1], y)
    Path(P["confirm.json"]).unlink(missing_ok=True); q = run(HERE / "assemble_confirm.py", "--todo", wd / "pp/todo.json", "--first", *firsts(), "--answers", *fs, "--rows", P["after.jsonl"], "--model", "claude-sonnet-5-5", "--writer-model", "claude-opus-5-5", "--out", P["confirm.json"]); return q.returncode, q.stdout + q.stderr, json.loads(Path(P["confirm.json"]).read_text(encoding="utf-8")) if Path(P["confirm.json"]).exists() else None


g1, g2 = asm(X)[2], pasm(); drop = ("answers_sha256", "first_judgements"); ok("parts: the same confirm record as one file gives", g2[0] == 0 and {k: v for k, v in g1.items() if k not in drop} == {k: v for k, v in g2[2].items() if k not in drop}, g2[1])
for nm, f in (("a part's row answered in another part", lambda Y: Y[1]["rows"].append(Y[0]["rows"].pop())), ("a part missing", lambda Y: Y.pop()), ("a part by another model", lambda Y: Y[0].update(reviewer_model="claude-opus-5-5")), ("the table unread", lambda Y: Y[-1].update(renumbered_table_read=False)) if T["renumbered_rows"] else ("a row dropped", lambda Y: Y[0]["rows"].pop())):
    q = pasm(f); ok("assembler refuses: " + nm, q[0] == 2 and q[2] is None, q[1])
print("CHECKS", n, "FAILED", len(bad), bad); sys.exit(1 if bad else 0)
