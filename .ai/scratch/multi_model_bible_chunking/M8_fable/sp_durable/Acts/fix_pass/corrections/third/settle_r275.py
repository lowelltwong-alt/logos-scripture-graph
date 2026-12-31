"""R275, points 2 to 4: mark the three list lines that the fix pass settled (two items about 7:1/7:2), and correct their copies and two reader positions in the entries of M8-Acts-027 and M8-Acts-028.
usage (from sp_durable): settle_r275.py OUTDIR UTC_TIME     writes the staged files, record_answers.v3.json and side_by_side.md; the project is only read.
Every value before the change is pinned; a value that is not as expected stops the run."""
import copy, hashlib, json, sys
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8")
out, now = Path(sys.argv[1]), sys.argv[2]; out.mkdir(parents=True, exist_ok=True)
sha = lambda b: hashlib.sha256(b).hexdigest()  # noqa: E731
A, B, D = "Acts/fable_end_review/routed_items.ruling_and_readers.v1.jsonl", "Acts/fable_end_review/routed_items.two_row_c.v1.jsonl", "Acts/disputes.json"
PIN = {A: "52df49d900109045447ff876682a3be9347482c07a55b345c68fa4cd3f23a638", B: "14ae920dab23", D: "26bc55159f2a1750d9ad60e7faa7e4f428afaad897af72cc12994d3b88c34eed"}
FX, READ = "Acts/fix_pass/landing/FX1/answers.jsonl", {1: ("Acts/decision_trail/readers/RF/review_fable.json", "The end of the row at 7:8/7:9 holds."), 2: ("Acts/decision_trail/readers/RS/review_sonnet.json", "The row's back edge at 7:8/7:9 holds.")}
def stop(m): sys.exit("REFUSED: " + m)
raw = {p: Path(p).read_bytes() for p in PIN}
for p, d in PIN.items():
    if not sha(raw[p]).startswith(d): stop("%s is not the expected version" % p)
rows = {r["decision_id"]: r["span"] for r in map(json.loads, Path("Acts/fix_pass/applied/rows_after_fix_lanes.v3.jsonl").read_text(encoding="utf-8").splitlines())}
if (rows["M8-Acts-027"], rows["M8-Acts-028"]) != ("Acts.6.8-Acts.6.15", "Acts.7.1-Acts.7.8"): stop("the rows are not those of the fix pass")
fx = [json.loads(l) for l in Path(FX).read_text(encoding="utf-8").splitlines() if "M8-Acts-028" in l]
if not fx: stop("lane FX1 answered nothing about M8-Acts-028")
BY = {"step": "the fix pass, lane FX1", "path": "sp_durable/" + FX, "sha256": sha(Path(FX).read_bytes()), "marked_by": "ruling R275, point 3, carried out by the orchestrating session", "marked_at": now}
OPEN = " Whether the passage opens better at 7:1 or at 7:2 is another question and stays open, in Acts-R178-RF-06 and Acts-R178-RS-06."
NOW = {"Acts-READERS-NEITHER_DREW-05": "The fix pass settled this. Acts no longer makes a break at 7:2: lane FX1 moved it to 6:15/7:1, as both blind readers had asked and the coordinating session ruled, so 7:1-8 is now one passage." + OPEN,
       "Acts-READERS-BOTH_DREW_WE_LACK-01": "The fix pass settled this. Acts now makes the break at 6:15/7:1 that both blind readers drew: lane FX1 moved it there from 7:1/7:2, as both had asked and the coordinating session ruled." + OPEN}
side, new = [], {}
for p, want in ((A, [(6, "Acts-READERS-NEITHER_DREW-05"), (42, "Acts-READERS-BOTH_DREW_WE_LACK-01")]), (B, [(10, "Acts-READERS-BOTH_DREW_WE_LACK-01")])):
    lines = raw[p].decode("utf-8").split("\n")
    for n, i in want:
        o = json.loads(lines[n - 1])
        if o["id"] != i or "status" in o or "decision" in o: stop("%s line %d is not as expected" % (p, n))
        if json.dumps(o, ensure_ascii=False) != lines[n - 1]: stop("%s line %d does not write back the same" % (p, n))
        lines[n - 1] = json.dumps(dict(o, status="settled_in_the_fix_pass", decision=NOW[i], settled_by=BY), ensure_ascii=False)
        side.append(("%s, line %d, item %s (listed under %s)" % (p.split("/")[-1], n, i, o["decision_ids"][0]), "(no status, so it is shown as: sent to the end review, no answer yet)\n\nThe item's own words, which stay: " + o["what"], "status: settled_in_the_fix_pass\n\ndecision: " + NOW[i]))
    new[p] = "\n".join(lines).encode("utf-8")
d0 = json.loads(raw[D].decode("utf-8")); d = copy.deepcopy(d0)
if (json.dumps(d0, ensure_ascii=False, indent=1) + "\n").encode("utf-8") != raw[D]: stop("disputes.json does not write back the same")
E, ruled = {e["decision_id"]: e for e in d["entries"]}, []
def put(u, field, holder, key, old, val, why):
    if holder[key] != old: stop("%s %s is not as expected" % (u, field))
    holder[key] = val; ruled.append({"n": len(ruled) + 1, "id": u[-3:], "field": field, "old": old, "new": val, "ruling": why})
SET = " The fix round settled this item."
OLD = {"N": "Neither blind reader drew a break at 7:1/7:2; the book made that break before the fix round, which moved it to 6:15/7:1.", "B": "Both blind readers drew a break at 6:15/7:1; the book had no break there before the fix round, and the move to 6:15/7:1 made it.",
       "B27": "Both blind readers drew a break at 7:1, where Acts has none: the place lies inside M8-Acts-028."}
for u, i, p, o, w in (("M8-Acts-027", "Acts-READERS-BOTH_DREW_WE_LACK-01", B, "B27", "B"), ("M8-Acts-028", "Acts-READERS-NEITHER_DREW-05", A, "N", "N"), ("M8-Acts-028", "Acts-READERS-BOTH_DREW_WE_LACK-01", A, "B", "B")):
    k, = [k for k, x in enumerate(E[u]["end_review_items"]) if x["item"] == i]; x = E[u]["end_review_items"][k]
    if x["file"] != "sp_durable/" + p: stop("%s cites another file: %s" % (i, x["file"]))
    put(u, "end_review_items/%d/words" % k, x, "words", OLD[o], OLD[w] + SET, "R275 points 2 and 3"); put(u, "end_review_items/%d/sha256" % k, x, "sha256", sha(raw[p]), sha(new[p]), "R275 point 3: the digest of the list file that now holds the mark")
P = E["M8-Acts-028"]["positions"]
for n, (f, words) in READ.items():
    r, = [r for r in json.loads(Path(f).read_text(encoding="utf-8"))["rows"] if r["decision_id"] == "M8-Acts-028"]
    if words not in r["note"] or "7:1" not in r["note"] or r["proposed"] != ["Acts.6.8-Acts.6.15", "Acts.7.1-Acts.7.8"]: stop("%s does not say so" % f)
    if not P[n]["source"] or f.split("/")[-1] not in json.dumps(P[n]["source"]): stop("position %d has another source" % n)
    v = P[n]["view"]; put("M8-Acts-028", "positions/%d/view" % n, P[n], "view", v, v + " Only that front edge was wrong in its view; of the end it wrote: “%s”" % words, "R275 point 4, from the reader's own report")
q = "Both readers called the boundary very close and listed 7:1/7:2 as unsure in their own divisions."; v = E["M8-Acts-028"]["still_open"]
if v.count(q) != 1 or not v.endswith(q): stop("still_open of M8-Acts-028 does not end as expected")
put("M8-Acts-028", "still_open", E["M8-Acts-028"], "still_open", v, v + " Both asked for a change at the front edge only; each wrote that the end at 7:8/7:9 holds.", "R275 point 4, from the two readers' own reports; the page shows this field, not the positions")
new[D] = (json.dumps(d, ensure_ascii=False, indent=1) + "\n").encode("utf-8")
for r in ruled:
    if not r["field"].endswith("sha256"): side.append(("disputes.json, M8-Acts-%s, %s" % (r["id"], r["field"]), r["old"], r["new"]))
NAME = {A: "ruling_and_readers.jsonl", B: "two_row_c.jsonl", D: "disputes.json"}
for p, b in new.items():
    if b"\r" in b or b.count(b"\n") != raw[p].count(b"\n"): stop("line ends or line count changed in %s" % p)
    (out / NAME[p]).write_bytes(b); print(NAME[p], sha(raw[p])[:12], "->", sha(b)[:12])
ans = {"schema": "m8_record_answers.v1", "book": "Acts", "disputes_read_sha256": sha(raw[D]), "disputes_corrected_sha256": sha(new[D]), "answered_by": "claude-opus-5-6, the orchestrating session",
       "note": "Third correction, on version %s of the record, ordered by ruling R275 after the first find test did not pass. No reader's finding is answered here, so the lists of findings and edits are empty; every change stands under ruled_changes. Two items on the end-review list about 7:1/7:2 were true of the rows before the fix pass and were shown as open afterwards; their lines are now marked as settled, and their copies in the entries of M8-Acts-027 and M8-Acts-028 say so. For M8-Acts-028 two positions now say which edge each reader called wrong, in the reader's own words, and its still_open field says it in short, because the page shows that field and not the positions. No row, break, confidence, reason or story changed." % sha(raw[D])[:12],
       "findings": [], "edits": [], "ruled_changes": ruled}
(out / "record_answers.v3.json").write_bytes((json.dumps(ans, ensure_ascii=False, indent=1) + "\n").encode("utf-8"))
(out / "side_by_side.md").write_bytes(("# Changed texts, old and new\n\n" + "\n\n".join("## %d. %s\n\nOLD: %s\n\nNEW: %s" % (n + 1, t, a, b) for n, (t, a, b) in enumerate(side)) + "\n").encode("utf-8"))
print(len(side), "texts,", len(ruled), "changes in the entries; FX1 answers about 028:", len(fx))
