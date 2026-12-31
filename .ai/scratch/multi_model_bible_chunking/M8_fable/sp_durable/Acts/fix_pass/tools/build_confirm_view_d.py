"""Build the confirm reader's view of Acts' disputes record, per the coordinating session's ruling (a)+(b) of 2026-12-22 (answer to
questions_for_orchestrator/Acts_2026-12-22T0918Z_confirm_cost_and_five_rulings.md):
  - no end_review_items;
  - to check: what the story writers wrote that the merge keeps: ruling.reason where the story writer wrote it, still_open,
    would_change_it where not UNAVAILABLE, story;
  - against compact record fields: positions (who, which names the model, and view; no evidence or source), escalation, ruling (by,
    decision; the reason too where the judge wrote it), outcome; before_after as old and new spans where a boundary moved, and only the
    changed sentences elsewhere. No reasons for any change are given.
Splits the entries, in order, into N shares of near-equal size, N = the fewest shares with none above --max characters.
usage: build_confirm_view_d.py DISPUTES.json OUTDIR [--max 200000] [--writer-conditions ROWS.jsonl] [--reader-evidence]
                               [--only FIRST..LAST --name Dn]   (OUTDIR must not exist; writes view_Dn.md, items_Dn.json and plan.json, LF)"""
import hashlib, json, math, sys
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8")
a = sys.argv[1:]; dp, od = Path(a[0]), Path(a[1]); mx = int(a[a.index("--max") + 1]) if "--max" in a else 200000
raw = dp.read_bytes(); d = json.loads(raw); E = d["entries"]


def block(e):
    r = e["ruling"]; writer_reason = str(r.get("reason_written_by", "")).startswith("the story writer")
    L = [f"## {e['decision_id']} ({', '.join(e['spans'])})", "", "### Written by the story writer (check each sentence against the record below)", ""]
    sel = (lambda f: (e["decision_id"], f) in SEL) if SEL else (lambda f: True)
    if writer_reason and sel("reason"): L.append(f"- reason (in the ruling): {r['reason']}")
    if sel("still_open"): L.append(f"- still_open: {e['still_open']}")
    if e["would_change_it"] != "UNAVAILABLE" and sel("would_change_it"): L.append(f"- would_change_it: {e['would_change_it']}")
    if sel("story"): L.append(f"- story: {e['story']}")
    L += ["", "### The record (compact)", "", "- positions:"]
    for p in e["positions"]:
        L.append(f"  - {p['who']}: {p['view']}")
        ev_ok = ("writer" not in p["who"]) if LEAN else ("reader" in p["who"])
        if READER_EV and ev_ok and str(p.get("evidence") or "").strip(): L.append(f"  - {p['who']} (position evidence): {p['evidence']}")
    if LEAN: return lean_tail(e, L)
    L.append(f"- escalation: {e['escalation']}")
    L.append(f"- ruling: by {r['by']}; decision: {r['decision']}")
    if not writer_reason: L.append(f"- ruling reason ({r.get('reason_written_by')}): {r['reason']}")
    b = e["before_after"]
    if isinstance(b, dict):
        if b["before"] != b["after"]: L.append(f"- before_after: spans before {', '.join(b['before'])}; after {', '.join(b['after'])}")
        if b.get("confidence") and b["confidence"][0] != b["confidence"][-1]: L.append(f"- before_after: confidence before {b['confidence'][0]}; after {b['confidence'][-1]}")
        for c in b["changed"]:
            L.append(f"- before_after, changed in {c['field']}:")
            L.append(f"  - before: {' '.join(c['before'])}")
            L.append(f"  - after: {' '.join(c['after'])}")
        if not b["changed"] and b["before"] == b["after"]: L.append("- before_after: no field changed")
    else: L.append(f"- before_after: {b}")
    L.append(f"- outcome: {e['outcome']}")
    if RUL and any("judge" in p["who"] for p in e["positions"]):
        L.append(f"- the judge's ruling record (ruling.json), still_open: {RUL['still_open']}")
        L.append(f"- the judge's ruling record (ruling.json), what_would_change_it: {RUL['what_would_change_it']}")
    if ROWS and (WALL or e["would_change_it"] != "UNAVAILABLE"):
        r = ROWS[e["decision_id"]]
        L.append(f"- the writer's rival (row field strongest_rejected_alternative): {r.get('strongest_rejected_alternative')}")
        L.append(f"- the writer's counterevidence (row field counterevidence): {r.get('counterevidence')}")
    if ERV:
        for it in e.get("end_review_items", []): L.append(f"- end-review item {it['item']}: {it['words']}")
    return "\n".join(wrap(x) for x in L) + "\n\n"


def lean_tail(e, L):
    """--lean-record: after the positions (every non-writer position's evidence in full), only the judge's ruling.json fields, the writer's
    rival and counterevidence, and the end-review items; no escalation, ruling line, before_after or outcome (the follow-up checks claims
    about what deciders said, drew, listed, weighed, named or decided)."""
    for nm, R in DIV:
        if e["decision_id"] in R: L.append(f"- the {nm} reader's own division before it saw the rows (its review record, my_reading_first; a seam it listed as unsure is not a cut): {R[e['decision_id']]}")
    if RUL and any("judge" in p["who"] for p in e["positions"]):
        L.append(f"- the judge's ruling record (ruling.json), still_open: {RUL['still_open']}")
        L.append(f"- the judge's ruling record (ruling.json), what_would_change_it: {RUL['what_would_change_it']}")
    if ROWS:
        r = ROWS[e["decision_id"]]
        L.append(f"- the writer's rival (row field strongest_rejected_alternative): {r.get('strongest_rejected_alternative')}")
        if "--no-counter" not in a: L.append(f"- the writer's counterevidence (row field counterevidence): {r.get('counterevidence')}")
    if ERV:
        for it in e.get("end_review_items", []): L.append(f"- end-review item {it['item']}: {it['words']}")
    return "\n".join(wrap(x) for x in L) + "\n\n"


LEAN = "--lean-record" in a
DIV = []                               # --reader-divisions RF.json,RS.json: each reader's my_reading_first (lean record only)
if "--reader-divisions" in a:
    for nm, f in zip(("Fable", "Sonnet"), a[a.index("--reader-divisions") + 1].split(",")):
        DIV.append((nm, {r["decision_id"]: r["my_reading_first"] for r in json.load(open(f, encoding="utf-8"))["rows"]}))
READER_EV = "--reader-evidence" in a   # every reader position's evidence in full (the coordinating session's ruling E2, 2026-12-22)
if "--only" in a:                      # one share of the entries FIRST..LAST inclusive, named by --name (default D1)
    f0, f1 = a[a.index("--only") + 1].split(".."); ids = [e["decision_id"] for e in E]; E = E[ids.index(f0): ids.index(f1) + 1]
SEL = set()                            # --items F1.jsonl,F2.jsonl: only these (entry, field) pairs and their entries (the follow-up sitting, ruling of 2026-12-22)
if "--items" in a:
    for f in a[a.index("--items") + 1].split(","):
        for l in open(f, encoding="utf-8"):
            if l.strip(): o = json.loads(l); SEL.add((o["entry"], o["field"]))
    E = [e for e in E if any(k == e["decision_id"] for k, _ in SEL)]
WALL = "--writer-fields-all" in a      # the writer's rival and counterevidence for every entry, not only those keeping would_change_it
ERV = "--end-review" in a              # the end-review items' words
RUL = None
if "--ruling-file" in a:               # the judge's still_open and what_would_change_it, for entries with a judge position
    rl = json.load(open(a[a.index("--ruling-file") + 1], encoding="utf-8"))["ruling_before_the_rows"]["rulings"]; assert len(rl) == 1, len(rl); RUL = rl[0]
ROWS = {}
if "--writer-conditions" in a:
    for l in open(a[a.index("--writer-conditions") + 1], encoding="utf-8"):
        if l.strip(): o = json.loads(l); ROWS[o["decision_id"]] = o


def wrap(line, w=1800):
    """A line over w characters is broken after a sentence end into continuation lines indented four spaces (the reading tool cuts long lines)."""
    if len(line) <= w: return line
    out, cur = [], ""
    for s in re.split(r"(?<=[.;]) ", line):
        if cur and len(cur) + 1 + len(s) > w: out.append(cur); cur = "    " + s
        else: cur = (cur + " " + s) if cur else s
    out.append(cur); assert all(len(x) <= w + 200 for x in out), [len(x) for x in out]
    return "\n".join(out)


def items(e):
    r = e["ruling"]; f = (["reason"] if str(r.get("reason_written_by", "")).startswith("the story writer") else []) + ["still_open"]
    out = [{"entry": e["decision_id"], "field": x} for x in f + (["would_change_it"] if e["would_change_it"] != "UNAVAILABLE" else []) + ["story"]]
    return [x for x in out if (x["entry"], x["field"]) in SEL] if SEL else out


import re  # noqa: E402
B = [(e["decision_id"], block(e)) for e in E]; tot = sum(len(x) for _, x in B); IT = {e["decision_id"]: items(e) for e in E}
n = math.ceil(tot / mx)
while True:
    tgt, shares, cur = tot / n, [], []
    for k, x in B:
        if cur and sum(len(y) for _, y in cur) + len(x) / 2 > tgt * (len(shares) + 1) - sum(len(y) for s in shares for _, y in s): shares.append(cur); cur = []
        cur.append((k, x))
    shares.append(cur)
    if len(shares) == n and all(sum(len(y) for _, y in s) <= mx for s in shares): break
    n += 1
od.mkdir(parents=False)
plan = {"disputes": dp.as_posix(), "disputes_sha256": hashlib.sha256(raw).hexdigest(), "max_chars": mx, "total_chars": tot, "shares": []}
NAME = a[a.index("--name") + 1] if "--name" in a else None
for i, s in enumerate(shares, 1):
    sid = NAME if NAME and len(shares) == 1 else f"D{i}"; i = int(sid[1:])
    head = f"# Acts disputes record: confirm view, share {sid} ({s[0][0]} to {s[-1][0]}, {len(s)} entries)\n\n"
    t = head + "".join(x for _, x in s); p = od / f"view_D{i}.md"
    with open(p, "x", encoding="utf-8", newline="\n") as fh: fh.write(t)
    its = [x for k, _ in s for x in IT[k]]
    with open(od / f"items_D{i}.json", "x", encoding="utf-8", newline="\n") as fh: fh.write(json.dumps(its, ensure_ascii=False, indent=1) + "\n")
    plan["shares"].append({"share": f"D{i}", "file": p.name, "chars": len(t), "lines": t.count("\n"), "max_line": max(len(x) for x in t.split("\n")), "entries": len(s), "items": len(its),
                           "first": s[0][0], "last": s[-1][0], "sha256": hashlib.sha256(t.encode("utf-8")).hexdigest()})
with open(od / "plan.json", "x", encoding="utf-8", newline="\n") as fh: fh.write(json.dumps(plan, ensure_ascii=False, indent=1) + "\n")
print(json.dumps({"total_chars": tot, "shares": [(x["share"], x["chars"], x["entries"], x["items"], x["lines"], x["max_line"]) for x in plan["shares"]]}))
