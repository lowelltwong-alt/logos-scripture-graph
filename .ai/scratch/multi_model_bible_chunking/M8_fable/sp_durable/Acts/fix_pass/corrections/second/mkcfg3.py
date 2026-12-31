"""Write the settings of gen_reader_test_acts_v2.py for the record after the second round of corrections. The rules of the first round are taken as they stood in the settings of the first draft.
usage (from sp_durable): mkcfg2.py OLD_CFG.json WORKER_RUNS ROW_STATEMENTS_V3 OUT_CFG.json [LATER_DIR [FIND_TEST.json]]"""
import hashlib, json, sys
from pathlib import Path
old, wr, rs, out = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8")), sys.argv[2], sys.argv[3], Path(sys.argv[4])
LF = Path(sys.argv[5]) if len(sys.argv) > 5 and sys.argv[5] != "-" else None; FT = sys.argv[6] if len(sys.argv) > 6 else None
sha = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()  # noqa: E731
# R272, points 2 and 3: the limits a reader named itself stand beside its answer, in its own sentences; K6 opened its question file twice.
SAID = {"K17": ("this is not an independent second view",), "K26": ("Two limits apply:",), "K27": ("I am not an independent judge",), "K30": ("this grade depends on reading it with the rest of the entry",), "K32": ("this grade is not an independent check",)}
def LIMITS(p):  # noqa: E302
    import re
    k = p.stem.split("_")[-1]; j = json.loads(p.read_text(encoding="utf-8")); t = ""
    if k in SAID:
        got = [(a["decision_id"], s) for a in j["answers"] for s in re.split(r"(?<=[.!?]) +", a["why"]) if any(w in s for w in SAID[k])]
        if len(got) != 1: raise SystemExit("REFUSED: %s: the limit is found %d times" % (k, len(got)))
        t = ". A limit the reader named itself, on %s: \u201c%s\u201d" % got[0]
    if j.get("also_opened"):
        if [o["command"].split()[0] for o in j["also_opened"]] != ["cat"]: raise SystemExit("REFUSED: %s opened something else" % k)
        t += ". It opened its question file twice, first with a plain cat (the view was cut off) and then whole; it opened nothing else (accepted: ruling R272, point 2)"
    return t
LATER = {} if LF is None else {"Acts/decision_trail/readers/%s/%s" % (p.stem.split("_")[-1], p.name): {"file": p.as_posix(), "note": "the reader's one later answer, asked for after the entry was corrected; the question, the message as sent and the whole reply are in the record" + LIMITS(p)} for p in sorted(LF.glob("later_answer_K*.json"), key=lambda p: int(p.stem.split("_K")[1]))}
V = ["Acts/decision_trail/disputes.as_read.v%d.json" % i for i in (1, 2, 3, 4)]
for p, d in zip(V, ("6516988e8fa0", "40bb93870d48", "547a80cc4373", "86eb0397d3a8")):
    if sha(p)[:12] != d: sys.exit("REFUSED: %s is not %s" % (p, d))
RS = json.loads(Path(rs).read_text(encoding="utf-8")); c = dict(old)
c.update(versions=V, version_paths=V, final="Acts/disputes.json", worker_runs=wr, later_answers=LATER, find_test=FT,
 answers=[{"file": "Acts/decision_trail/record_answers.v%d.json" % i, "path": "Acts/decision_trail/record_answers.v%d.json" % i, "step": s} for i, s in ((1, 3), (2, 4))],
 row_statements={"file": rs, "path": "Acts/fix_pass/row_statements_called_false.v3.json"})
c.pop("answers_path", None)
c["list_answers"] = {"K33/missing_from_list/M8-Acts-109": "The entry was written after this reader had finished (ruling R255, point 1), and a later reader, K34, graded its reason and read its entry and story."}
c["rules"] = [r for r in old["rules"]] + [
 {"id": "R7-01", "step": 4, "fields": r"ruling/reason_written_by", "by": "the orchestrating session, as it put the readers' words into the reasons a second time", "where": "ruling/reason_written_by",
  "why": "A reason that now holds a reader's own words must say so. This field names the reader and the finding whose words were put in; the change to the reason itself is listed under that finding."},
 {"id": "R7-02", "step": 4, "only": ["M8-Acts-" + n for n in "012 036 048 050 051 053 152".split()], "fields": r"listed_because(/.*)?", "by": "the coordinating session's ruling R268 (point 1), carried out by the orchestrating session", "where": "listed_because",
  "why": "Each of these entries holds an item that was sent on to the end review, and its list of reasons for being listed did not say so. The standard line was added at the end of the list; nothing else in the list changed."}]
c["read_version_note"] = "Record version 1 is the version the first readers (P1, K1, K2 and K3) read. K4, K5 and K6 read version 2, K8 and K17 to K33 read version 3, and K34 and the prose readers V1 to V4 read version 4. Each reader below names the version it read. What changed after version 1, and why, stands under changed_since_read."
c["readers_note"] = old["readers_note"] + " The prose readers grade nothing; they stand under prose_readers."
L = ["All the readers are Claude Sonnet models (claude-sonnet-5-5 or claude-sonnet-5-6), so their agreement is not that of independent model families.",
 "The readers read four versions of the record. No reader graded every passage on one version.",
 "K1 and P1 did not keep the order of work in one part each; it is said under each of them.",
 "K4, K5, K6 and K8 were cut short by their own context limit in some parts. Those parts are marked as not standing, and a later reader read them again.",
 "The prose readers V1 and V2 were cut short in the same way in parts 3 and 4. Their findings from those parts are named under findings_set_aside and were not used; V3 and V4 read those passages again (ruling R268, point 3).",
 "The readers put %d marks on %d statements in the closed rows, in %d passages, calling them false. The rows were not changed (ruling R253, point 2); each passage has an item on the end-review list with the reader's words, and the statements are listed in the file named under row_statements_called_false." % (RS["marks"], RS["statements"], RS["passages"]),
 old["limits"][5],
 "The record was corrected twice after it was read: the first round follows the record readers up to K33, the second follows K34 and the prose readers. The texts of the second round were read afterwards only by an outside wording check (E1, claude-sonnet-5-6), which grades nothing. It called six places hard to read, and its own words were put in there; no reader has read those six replacements since."]
if not old["limits"][5].startswith("K25 opened"): sys.exit("REFUSED: the old limits are in another order")
if not LATER: L.append("The readers have not yet been asked again about the reasons they called thin or false.")
if not FT: L.append("No find test has been run yet.")
c["limits"] = L
out.write_bytes((json.dumps(c, ensure_ascii=False, indent=1) + "\n").encode("utf-8")); print("settings written", len(c["rules"]), "rules", len(LATER), "later answers")
