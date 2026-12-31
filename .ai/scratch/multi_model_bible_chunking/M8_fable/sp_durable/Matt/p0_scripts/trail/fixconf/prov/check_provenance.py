"""Provenance check of the confirm reader's part of disputes entries (course C, the orchestrating session's ruling 2026-12-22), byte for byte against the confirm runs' own files.
For each item, the installed entry's confirm position (same 'who' as the packet item) is consumed piece by piece; every piece must be found in a source file, and nothing but separators may be left:
  - edge notes 'AT: WHY' = an edge record of review/r1/confirm/C*/A*.json; row notes and verdicts ('pass', 'fail, kind K') = that run's rows for this decision;
  - 'AT: a new passage starts there (SURE)[, inside this passage]: WHY' and 'AT: it noted a doubt there: WHY' = a start or doubt of that run's E*.json (saved before it saw our rows);
  - 'Y: marked no start there' = that run has a passage of text covering Y with no start at Y;
  - 'been shown the break at S' = S among that run's shown_places in decision_trail/readers/shown_before.v3.json;
  - 'It was not given this passage to check' = no confirm run has a row for this decision;
  - tags '[the first|second|third confirm reader...]' = the runs in order, and their clauses match whether that run had a row for this decision (and was C5 or later).
usage: check_provenance.v5.py SP_MATT ITEMS.json DISPUTES OUT.json ID..."""
import json, re, sys
from pathlib import Path
B = Path(sys.argv[1]); I = {x["id"]: x for x in json.load(open(sys.argv[2], encoding="utf-8"))}; EN = {e["decision_id"][-3:]: e for e in json.load(open(sys.argv[3], encoding="utf-8"))["entries"]}
J = lambda p: json.load(open(p, encoding="utf-8")); k = lambda v: tuple(map(int, v.split(":"))); RUNS = sorted(p for p in (B / "review/r1/confirm").glob("C[0-9]*") if p.is_dir())
ROWS = {r.name: [(a, x) for a in sorted(r.glob("A[0-9][0-9].json")) for x in J(a).get("rows", [])] for r in RUNS}
EDGES = {r.name: [(a, x) for a in sorted(r.glob("A[0-9][0-9].json")) for x in J(a).get("edges", [])] for r in RUNS}
PAS = {r.name: [(e, g) for e in sorted(r.glob("E[0-9][0-9].json")) for g in J(e)["passages"]] for r in RUNS}
SH = {w.rsplit(" ", 1)[1]: v.get("shown_places", {}) for w, v in J(B / "decision_trail/readers/shown_before.v3.json")["readers"].items() if w.startswith("confirm")}
WAYS = ["a range in the brief's list of packets", "the context marks of a text file it was given", "where a text file or passage it was given began or ended", "a range in something of ours it had opened", "the brief, which named the verse", "the plan's section on the witnesses, which named the verse"]
TAG = r"\[the (first|second|third) confirm reader(, who read it after the last correction|, who judged the edge but was not given this passage to check)?\] "
rel = lambda p: p.relative_to(B).as_posix()
def cands(d):
    c = []
    for r in RUNS:
        n = r.name
        for a, x in ROWS[n]:
            if x.get("decision_id") == "M8-Matt-" + d:
                if x.get("note"): c.append((x["note"], n, rel(a) + " rows[%s].note" % d))
        for a, x in EDGES[n]: c.append(("%s: %s" % (x["at"], x["why"]), n, rel(a) + " edges[at %s]" % x["at"]))
        for e, g in PAS[n]:
            rng = " (in the piece of text %s-%s)" % (g["from"], g["to"])
            for s in g["starts"]:
                for pre in (s["at"], s["at"] + rng):
                    for mid in ("", ", inside this passage"): c.append(("%s: a new passage starts there (%s)%s: %s" % (pre, s["sure"].replace("_", " "), mid, s["why"]), n, rel(e) + " starts[at %s]" % s["at"]))
            for q in g.get("doubts") or []: c.append(("%s: it noted a doubt there: %s" % (q["at"], q["why"]), n, rel(e) + " doubts[at %s]" % q["at"]))
    return sorted(c, key=lambda z: -len(z[0]))
res, bad = [], 0
for i in sys.argv[5:]:
    x = I[i]; d = x["decision"]; who = json.loads(re.match(r'\{"who": ("(?:[^"\\]|\\.)*")', x["now"]).group(1)); P = [p for p in EN[d]["positions"] if p.get("who") == who]; assert len(P) == 1, i
    T = P[0].get("view", "") + " ##EV## " + P[0].get("evidence", ""); found, checks, tags = [], [], []; has_row = {r.name: any(z.get("decision_id") == "M8-Matt-" + d for _, z in ROWS[r.name]) for r in RUNS}
    def take(m0, m1, run):  # consume T[m0:m1] and a tag right before it
        global T
        t = re.search("(" + TAG + r")$", T[:m0]); 
        if t: tags.append((t.group(2), t.group(3) or "", run)); m0 = t.start(1)
        T = T[:m0] + "\x00" * (m1 - m0) + T[m1:]
    for s, n, src in cands(d):
        while s in T: p = T.index(s); found.append({"piece": s[:90], "run": n, "source": src}); take(p, p + len(s), n)
    for m in list(re.finditer(r"(\d+:\d+)(?: \(in the piece of text (\d+:\d+)-(\d+:\d+)\))?: marked no start there", T)):
        y = m.group(1); pre = re.search("(" + TAG + r")$", T[:m.start()]); ok = [n for n in PAS if any(k(g["from"]) < k(y) <= k(g["to"]) and (not m.group(2) or (g["from"], g["to"]) == (m.group(2), m.group(3))) and not any(s["at"] == y for s in g["starts"]) for _, g in PAS[n])]
        checks.append({"claim": m.group(0), "true_for_runs": ok}); bad += not ok; take(m.start(), m.end(), ok[0] if len(ok) == 1 else None)
    m = re.search(r" \(it had, though, been shown (.*?) beforehand\)", T)
    if m:
        for part in m.group(1).split("; "):
            t = re.match("(?:" + TAG + r")?the break at (\S+), by (.+)$", part); places = []
            ok = bool(t) and all(w in WAYS for w in t.group(4).split(", ")); runs_ok = [n for n in SH if t and t.group(3) in SH[n]] if t else []
            checks.append({"claim": part[:120], "shown_in_runs": runs_ok, "ways_known": ok}); bad += not (ok and runs_ok)
            if t and t.group(1): tags.append((t.group(1), t.group(2) or "", runs_ok[0] if len(runs_ok) == 1 else None))
        T = T[:m.start()] + "\x00" + T[m.end():]
    m = re.search(r"After it read the row: (.*?)\.(?= ##EV##)", T)
    if m:
        for part in m.group(1).split("; "):
            t = re.match("(?:" + TAG + r")?(pass|fail)(?:, kind (.+))?$", part); ok = [n for n in has_row if t and any(z.get("decision_id") == "M8-Matt-" + d and z.get("verdict") == t.group(3) and (z.get("kind") == t.group(4) if t.group(4) else True) for _, z in ROWS[n])]
            checks.append({"claim": "after it read the row: " + part[:80], "true_for_runs": ok}); bad += not ok
            if t and t.group(1): tags.append((t.group(1), t.group(2) or "", ok[0] if len(ok) == 1 else None))
        T = T[:m.start()] + "\x00" + T[m.end():]
    if "It was not given this passage to check after it read our rows." in T:
        ok = not any(has_row.values()); checks.append({"claim": "It was not given this passage to check", "true": ok}); bad += not ok; T = T.replace("It was not given this passage to check after it read our rows.", "\x00")
    for ph in ("Before it saw any of our rows", "no judgement of these two edges is saved", "it wrote no note", "##EV##"): T = T.replace(ph, "\x00")
    runs = sorted({n for _, _, n in tags if n}); ords = ("first", "second", "third")
    for o, cl, n in tags:
        if not n: continue
        want = ", who read it after the last correction" if n >= "C5" and has_row[n] else (", who judged the edge but was not given this passage to check" if not has_row[n] else "")
        ok = runs.index(n) < 3 and o == ords[runs.index(n)] and cl == want; checks.append({"claim": "tag [the %s confirm reader%s] on run %s" % (o, cl, n), "true": ok}); bad += not ok
    left = re.sub(r"[\x00;.:,|()\s]+", " ", T).strip(); bad += bool(left)
    res.append({"id": i, "decision": d, "pieces_found": found, "checks": checks, "left_unmatched": left[:400]})
rep = {"schema": "m8_fc_provenance_check.v2", "rule": __doc__.split("usage:")[0].strip(), "items": res, "failures": bad, "verdict": "PASS" if not bad else "FAIL"}
open(sys.argv[4], "x", encoding="utf-8", newline="\n").write(json.dumps(rep, ensure_ascii=False, indent=1) + "\n")
print(rep["verdict"], "failures", bad); [print(" ", r["id"], r["decision"], "pieces", len(r["pieces_found"]), "checks", sum(1 for c in r["checks"] if c.get("true", True) and c.get("true_for_runs", [1]) and c.get("shown_in_runs", [1]) and c.get("ways_known", True)), "/", len(r["checks"]), "| left:", r["left_unmatched"][:150]) for r in res]
