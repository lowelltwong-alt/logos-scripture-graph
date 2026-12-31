"""Tests of the ruled changes in the drafted record. It writes only into a temporary folder of its own.
usage (sp_durable): adv_ruled.py CORR_DIR FINDINGS.json"""
import copy, json, re, subprocess, sys, tempfile
from pathlib import Path
W = Path(sys.argv[1]); FND = sys.argv[2]; res = []
def say(name, ok, more=""): res.append(ok); print("HOLDS" if ok else "FAILS", name, more)
new = {n: W / "new" / n for n in ("routed_items.writer_question.v1.jsonl", "routed_items.writer_rows.v1.jsonl")}
files = {p.name: p for p in Path("Acts/fable_end_review").glob("routed_items*.jsonl") if ".pre_" not in p.name}; files.update(new)
rows = [json.loads(l) for l in Path("Acts/fix_pass/applied/rows_after_fix_lanes.v3.jsonl").read_text(encoding="utf-8").splitlines()]; ids = [r["decision_id"] for r in rows]
def sides(d):  # {verse: the two passages of the edge there}
    e = {}
    for a, b in zip(rows, rows[1:]):
        for v in (a["span"].split("-")[1], b["span"].split("-")[0]): e.setdefault(":".join(v.split(".")[1:]), set()).update((a["decision_id"], b["decision_id"]))
    return e
D = json.loads((W / "out/disputes.json").read_text(encoding="utf-8")); E = {e["decision_id"]: e for e in D["entries"]}
want, newitems = {}, []
for n in sorted(files):
    for l in files[n].read_text(encoding="utf-8").splitlines():
        x = json.loads(l); newitems += [x] if n in new else []
        for u in x.get("decision_ids") or [x["decision_id"]]: want.setdefault(u, []).append((x["id"], x["what"], n))
got = {u: [(q["item"], q["words"], q["file"].rsplit("/", 1)[1]) for q in e.get("end_review_items", [])] for u, e in E.items()}
A = json.loads((W / "out/answers.json").read_text(encoding="utf-8")); wed = {("M8-Acts-" + x["id"], x["field"]): x for x in A["edits"] if x["field"].startswith("end_review_items/")}; used = set()
for u, L in want.items():
    for i, (a, b, c) in enumerate(L):
        x = wed.get((u, "end_review_items/%d/words" % i))
        if x and x["old"] == b: L[i] = (a, x["new"], c); used.add((u, i, x["because"]))
print("   items whose words a finding corrected in the entry:", sorted(used)); assert len(used) == len(wed)
off = [u for u in E if got[u] != want.get(u, [])]; say("every entry shows exactly the items filed under it, in file order", not off and set(want) <= set(E), off[:5])
import hashlib
dig = {n: hashlib.sha256(p.read_bytes()).hexdigest() for n, p in files.items()}; off = [u for u, e in E.items() for q in e.get("end_review_items", []) if q["sha256"] != dig[q["file"].rsplit("/", 1)[1]]]; say("every item names the digest of its file", not off, off[:5])
left = {x["item"] for x in json.loads((W / "new/edge_left.v2.json").read_text(encoding="utf-8"))["left"]}; S = sides(rows); off = []
for x in newitems:
    v = x["verse"]; miss = S.get(v, set()) - set(x["decision_ids"]) if v in S and x["id"] not in left else set()
    if miss: off.append((x["id"], v, sorted(miss)))
say("a new item at an edge stands under both passages, or is left with a reason", not off, off)
off = [u for u, e in E.items() if e.get("end_review_items") and re.search(r"[Nn]o question (about this passage )?(was sent|went|sent)|no question sent|nothing .{0,30}sent to the end review", e["still_open"])]; say("no entry with an item says that nothing was sent", not off, [(u, E[u]["still_open"][:400]) for u in off])
lack = [u[8:] for u, e in E.items() if e.get("end_review_items") and "A question about it was sent on to the end review" not in e["listed_because"]]; print("   entries with an item and without the line:", lack)
P = json.loads((W / "plan.json").read_text(encoding="utf-8")); T = Path(tempfile.mkdtemp(prefix="advruled_", dir=W))
def run(name, change, want):
    p = copy.deepcopy(P); change(p["ruled"]); q = T / (name.replace(" ", "_") + ".json"); q.write_text(json.dumps(p, ensure_ascii=False), encoding="utf-8"); o = T / (q.stem + ".out.json")
    r = subprocess.run([sys.executable, str(W / "apply_findings.py"), FND, str(q), str(o), str(o) + ".answers"], capture_output=True, text=True, encoding="utf-8"); t = r.stdout + r.stderr
    say(name, (r.returncode == 0 and o.read_bytes() == (W / "out/disputes.json").read_bytes()) if want is None else (r.returncode != 0 and not o.exists() and want in t), "" if want is None else t.strip()[-110:].replace("\n", " "))
first = lambda L, op: next(c for c in L if c["op"] == op)
run("unchanged plan gives the same record", lambda L: None, None)
run("an item twice is refused", lambda L: L.append(copy.deepcopy(first(L, "add"))), "holds this already")
run("old words that are not there are refused", lambda L: first(L, "replace").update(old="words that stand nowhere"), "doesn't hold the old words once")
run("a replacement twice is refused", lambda L: L.append(copy.deepcopy(first(L, "replace"))), "doesn't hold the old words once")
run("an unknown kind of change is refused", lambda L: first(L, "add").update(op="drop"), "unknown op")
print("ALL HOLD" if all(res) else "SOMETHING FAILS"); sys.exit(0 if all(res) else 1)
