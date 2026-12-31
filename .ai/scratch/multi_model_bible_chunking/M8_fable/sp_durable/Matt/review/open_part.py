"""The confirm reader judges the text first. For each part it saves its own division of the passages, this tool checks and seals that file, and only then hands over the rows of the part.
open:   refuses if the reader's own file E<n>.json is missing or incomplete, if the part before has no answer file, or if the part was already opened or answered. Then it writes OUT/seal_<n>.json
        (digest of E<n>.json, time) and OUT/P<n>_rows.md, and prints every place where the reader's starts and the rows' starts differ inside the rows of the part.
finish: refuses if a part was answered before it was opened, if E<n>.json changed after its seal, or if a difference has no answer. It writes OUT/own_first.json, which assemble_confirm.py asks for.
E<n>.json: {"part": n, "passages": [{"from": "C:V", "to": "C:V", "starts": [{"at": "C:V", "sure": "clear"|"close", "why": "..."}], "doubts": [{"at": "C:V", "why": "..."}], "none": "why no new unit begins, if starts is empty"}]}
A<n>.json carries besides the verdicts: "edges": [{"at": "C:V", "keep": "row"|"mine", "why": "..."}], one for each difference that open printed.
usage: open_part.py open|finish --todo todo.json --out OUT [--part N]"""
import argparse, datetime, hashlib, json, sys
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8")
sha = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest(); j = lambda p: json.loads(Path(p).read_text(encoding="utf-8")); words = lambda s: len(str(s or "").split()); now = lambda: datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%S.%fZ")  # noqa: E731


def own(p, part):
    """The reader's file against the passages of the part; a list of what is wrong with it."""
    E = []; X = j(p); P = X.get("passages") or []
    if X.get("part") != part["part"]: E.append("it says part %r" % X.get("part"))
    if [(q.get("from"), q.get("to")) for q in P] != [(q["from"], q["to"]) for q in part["passages"]]: return E + ["its passages are not the %d passages of the text file, in order: %s" % (len(part["passages"]), ", ".join("%s-%s" % (q["from"], q["to"]) for q in part["passages"]))]
    for q, g in zip(P, part["passages"]):
        S, D = q.get("starts") or [], q.get("doubts") or []
        for s in S + D:
            if s.get("at") not in g["verses"]: E.append("%s is not a verse of %s-%s" % (s.get("at"), g["from"], g["to"]))
            if words(s.get("why")) < 5: E.append("%s: say why in at least five words" % s.get("at"))
        for s in S:
            if s.get("sure") not in ("clear", "close"): E.append("%s: sure must be clear or close" % s.get("at"))
        at = [s.get("at") for s in S]
        if len(set(at)) != len(at) or set(at) & {s.get("at") for s in D}: E.append("%s-%s: a verse stands twice" % (g["from"], g["to"]))
        if not S and words(q.get("none")) < 5: E.append("%s-%s: no start, so `none` must say why no new unit begins there" % (g["from"], g["to"]))
    return E


def differ(p, part):
    """Places where the two divisions differ, inside the rows of the part and at their edges."""
    mine = {s["at"] for q in j(p)["passages"] for s in q.get("starts") or []}; o = []
    for v in part["edge_zone"]:
        r, m = v in part["row_starts"], v in mine
        if r != m: o.append({"at": v, "who": "row only" if r else "mine only"})
    return o


ap = argparse.ArgumentParser(); ap.add_argument("do", choices=("open", "finish")); ap.add_argument("--todo", required=True); ap.add_argument("--out", required=True); ap.add_argument("--part", type=int); a = ap.parse_args()
T, O = j(a.todo), Path(a.out); N = {p["part"]: p for p in T["parts"]}; f = lambda k, n: O / {"E": "E%02d.json", "A": "A%02d.json", "S": "seal_%02d.json", "R": "P%02d_rows.md"}[k].__mod__(n)  # noqa: E731


def stop(E): print(json.dumps({"status": "REFUSED", "errors": E[:12]}, ensure_ascii=False, indent=1)); sys.exit(2)


if a.do == "open":
    n = a.part; first = min(N)
    if n not in N: stop(["part %r is not in this sitting" % n])
    if f("S", n).exists() or f("R", n).exists(): stop(["part %d was opened before; its rows are in %s" % (n, f("R", n))])
    if f("A", n).exists(): stop(["part %d has an answer file, but it was never opened: an answer written before the rows were seen is not a check" % n])
    if n != first and not f("A", n - 1).exists(): stop(["part %d has no answer file yet; finish it first" % (n - 1)])
    if not f("E", n).exists(): stop(["save your own division of part %d as %s first" % (n, f("E", n))])
    E = own(f("E", n), N[n])
    if E: stop(E)
    src = Path(a.todo).parent / N[n]["files"][1]; b = src.read_bytes()
    if hashlib.sha256(b).hexdigest() != T["files"][N[n]["files"][1]]: stop(["the rows file is not at its digest"])
    D = differ(f("E", n), N[n])
    with open(f("S", n), "xb") as h: h.write((json.dumps({"part": n, "own_sha256": sha(f("E", n)), "opened_at": now(), "differences": D}, indent=1) + "\n").encode())
    with open(f("R", n), "xb") as h: h.write(b)
    print(json.dumps({"status": "OPEN", "read_now": str(f("R", n)), "differences_to_answer_in_edges": D}, ensure_ascii=False, indent=1))
else:
    E, rec = [], []; last = None
    for n, p in sorted(N.items()):
        if not all(f(k, n).exists() for k in "EASR"): E.append("part %d: its own division, seal, rows or answer file is missing" % n); continue
        s, y = j(f("S", n)), j(f("A", n)); ed = {x.get("at"): x for x in y.get("edges") or []}; t = {k: f(k, n).stat().st_mtime for k in "EAS"}
        if sha(f("E", n)) != s["own_sha256"]: E.append("part %d: E%02d.json changed after the rows were opened; your own division must stay as it was" % (n, n))
        if not t["E"] <= t["S"] <= t["A"]: E.append("part %d: saved in the wrong order (own division, then the rows, then the answers)" % n)
        if last is not None and s["opened_at"] < last: E.append("part %d was opened before the part before it" % n)
        last = s["opened_at"]
        if sorted(ed) != sorted(x["at"] for x in s["differences"]): E.append("part %d: `edges` must answer exactly these places: %s" % (n, ", ".join(x["at"] for x in s["differences"]) or "none"))
        V = {r.get("decision_id"): r for r in y.get("rows") or []}
        for x in s["differences"]:
            e = ed.get(x["at"]) or {}
            if e.get("keep") not in ("row", "mine") or words(e.get("why")) < 6: E.append("part %d, %s: say whether the row's division or yours stands, and why, from the text" % (n, x["at"])); continue
            near = p["touch"].get(x["at"], [])
            if e["keep"] == "mine" and not any((V.get(k) or {}).get("verdict") == "fail" and V[k].get("kind") == "boundary" for k in near): E.append("part %d, %s: you keep your own division, so one of %s must fail with kind boundary" % (n, x["at"], ", ".join(near)))
        rec.append({"part": n, "own_sha256": s["own_sha256"], "answers_sha256": sha(f("A", n)), "opened_at": s["opened_at"], "own_starts": [z for q in j(f("E", n))["passages"] for z in q.get("starts") or []], "own_doubts": [z for q in j(f("E", n))["passages"] for z in q.get("doubts") or []], "differences": [{**x, **{k: ed[x["at"]].get(k) for k in ("keep", "why")}} for x in s["differences"] if x["at"] in ed]})
    if E: stop(E)
    (O / "own_first.json").write_bytes((json.dumps({"schema": "m8_confirm_own_first.v1", "status": "PASS", "todo_sha256": sha(a.todo), "parts": rec}, ensure_ascii=False, indent=1) + "\n").encode("utf-8")); print(json.dumps({"status": "PASS", "parts": len(rec), "differences": sum(len(r["differences"]) for r in rec), "own_first": str(O / "own_first.json")}))
