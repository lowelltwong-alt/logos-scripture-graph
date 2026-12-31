"""Write decision_trail/trail_reader_test.v1.json for Luke: the six readers of the decision record, in three versions, with their own grades, marks and findings; what was changed
after each version, each change tied to a finding; K2's later answer and last word; and the counted find test. It judges nothing and hides nothing: every finding needs an answer on file,
and every value that differs between the version K1 to K3 read and the final record must be listed with the finding or the stated reason that changed it, or the script stops.
usage (from SP): gen_reader_test.py OUT.json"""
import hashlib, json, re, sys
from pathlib import Path
sys.dont_write_bytecode = True; sys.stdout.reconfigure(encoding="utf-8"); sys.path.insert(0, "campaign/decision_index")
import check_minimum_trail as C  # noqa: E402   the check's own way of comparing two versions value by value
B, T = "Luke/", "Luke/decision_trail/"; J = lambda p: json.loads(Path(p).read_text(encoding="utf-8")); sha = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()  # noqa: E731
VER = [T + "disputes.as_read.v1.json", T + "disputes.as_read.v2.json", T + "disputes.as_read.v3.json", T + "disputes.v4.json", B + "disputes.json"]; DOC = [J(p) for p in VER]
ANS = [J(T + "record_answers.v%d.json" % i) for i in (1, 2, 3)] + [{"findings": [], "edits": J(T + "record_fix/edits.v4.json")}]; ROWS = B + "close/rows_final.v6.jsonl"; FT = T + "find_tests/FT5/find_test_FT5.json"; FT_EARLIER = [("luke_find_FT1_a1#e1", T + "find_tests/FT1/find_test_FT1.json", "The first find test, before the record was finished (its disputes digest reads none yet). It reached M8-Luke-100 in 12 lookups by its own record."), ("luke_find_FT2_a1#e1", T + "find_tests/FT2/find_test_FT2.json", "Kept on the coordinating session's ruling. On record version 4 it reached M8-Luke-100 but took 8 lookups by its own record: two were lost to the console cutting off output, and three passages tied at the top. FT3 then ran with one added line in its brief (write the tool output to a file under work and read it there), the bar unchanged."), ("luke_find_FT3_a1#e1", T + "find_tests/FT3/find_test_FT3.json", "Kept on the coordinating session's ruling. On record version 5 it reached M8-Luke-100 but took 7 lookups by its own record: the index's hardest order was not total, three passages tied on every key and the tool listed them by verse, so it opened all three pages and their trails. The shared tool then got a tie-break and a header that names it (show_decision.py 0937afa4707a), and FT4 ran with the same brief otherwise."), ("luke_find_FT4_a1#e1", T + "find_tests/FT4/find_test_FT4.json", "Withdrawn from Lowell on the coordinating session's ruling of 2026-12-22 05:25Z. It reached M8-Luke-100, first on that index's tie-break, in 4 lookups by its own record: the list, the page of 100, then the pages of 122 and 142 to compare.")]
IN_FORCE, EARLY = [("K1", 1), ("K3", 1), ("K4", 2), ("K5", 2), ("K6", 3)], [("K2", 1)]
REP = {k: J(T + "record_check_%s.json" % k) for k, _ in IN_FORCE + EARLY}; bad = []
STEP_NAME = {1: "record version 2 (after K1 to K3)", 2: "record version 3 (after K4 and K5)", 3: "record version 4 (after K6)", 4: "record version 5, the final one (two story sentences after check_before.py)"}


def reader(k, v):
    d, m = REP[k], J(B + "review/r1/record_readers/%s/measure.json" % k)
    if not m.get("accepted") or m.get("least_share") is None or m["least_share"] < 0.99: bad.append("%s: its reading was not measured whole" % k)
    if d["disputes_sha256"] != sha(VER[v - 1]): bad.append("%s: its report names another version than %s" % (k, VER[v - 1]))
    return {"run": d["attempt_id"] + "#e1", "reader": k, "model_ordered": d["reviewer_model"], "record": T + "record_check_%s.json" % k, "record_sha256": sha(T + "record_check_%s.json" % k),
            "read_disputes": VER[v - 1], "read_disputes_sha256": sha(VER[v - 1]), "version_read": "record version %d" % v, "own_verdict": d["verdict"], "counts": d["counts"],
            "passages_graded": sorted(g["decision_id"] for g in d["grades"]), "measured_reading": {"least_share_of_a_packet_file_shown": m["least_share"],
            "graded_the_reasons_before_it_opened_the_records": m.get("all_grades_before_the_records"), "file": B + "review/r1/record_readers/%s/measure.json" % k}}


# every finding of every reader, with the answer on file -------------------------------------------------------------------------------------------------------------------------
FA = {f["id"]: (i + 1, f) for i, a in enumerate(ANS) for f in a["findings"]}
FIND = []
for k, _ in IN_FORCE + EARLY:
    for f in REP[k]["findings"]:
        if f["id"] not in FA: bad.append("%s has no answer on file" % f["id"]); continue
        i, a = FA[f["id"]]
        FIND.append({"id": f["id"], "reader": k, "decision_id": f["decision_id"], "where": f["where"], "kind": f["kind"], "text": f.get("text"), "why": f.get("why"), "answer": a["answer"],
                     **{q: a[q] for q in ("how", "reason", "source", "packet") if a.get(q)}, "answered_in": "decision_trail/record_answers.v%d.json" % i})
for n, (p, a) in enumerate(zip(REP["K5"]["page_faults"] + REP["K5"]["missing_from_list"], ANS[1]["on_the_front_page_and_the_list"]), 1):
    FIND.append({"id": "K5-P%d" % n, "reader": "K5", **({"decision_id": p["decision_id"]} if p.get("decision_id") else {}), "where": "the list of hard decisions" if p.get("decision_id") else "the front page",
                 "kind": "missing" if p.get("decision_id") else "false", "text": p.get("text"), "why": p["why"], "answer": a["answer"], "how": a["how"], **({"what_stays": a["what_stays"]} if a.get("what_stays") else {}),
                 "answered_in": "decision_trail/record_answers.v2.json, on_the_front_page_and_the_list"})
if len(REP["K5"]["page_faults"] + REP["K5"]["missing_from_list"]) != len(ANS[1]["on_the_front_page_and_the_list"]): bad.append("K5's page faults and the answers to them don't pair")
if any(w["verdict"] != "true" for w in REP["K5"]["words"] + REP["K5"]["others"]): bad.append("K5 called a word or another correction not true, and this script has no place for it")
FR = ANS[2]["full_reading_of_the_absence_claim"]
for u, said in FR["result"].items():
    if said.startswith("found, as a question"):
        FIND.append({"id": "FR-" + u[-3:], "reader": "the orchestrating session, reading by eye on the coordinating session's order", "decision_id": u, "where": "would_change_it", "kind": "false",
                     "why": FR["why"], "text": said, "answer": "followed", "answered_in": "decision_trail/record_answers.v3.json, full_reading_of_the_absence_claim"})

# what changed, step by step, and why ---------------------------------------------------------------------------------------------------------------------------------------------
(V1, _), (VF, _) = C.leaves(DOC[0]), C.leaves(DOC[4]); ALL = {k for k in V1.keys() | VF.keys() if k not in V1 or k not in VF or V1[k] != VF[k] or type(V1[k]) is not type(VF[k])}
CH, RULES, KID = [], {}, re.compile(r"\b(K\d-\d\d)\b")
BYID = {f["id"]: f for f in FIND}


def rule(step, why, units):
    key = (step, why); r = RULES.setdefault(key, {"id": "R%d-%02d" % (step, 1 + sum(1 for s, _ in RULES if s == step)), "step": step, "why": why, "decision_ids": set()}); r["decision_ids"] |= units; return r["id"]


for i in range(4):
    (o, _), (n, _) = C.leaves(DOC[i]), C.leaves(DOC[i + 1]); diff = {k for k in o.keys() | n.keys() if o.get(k, "\0") != n.get(k, "\0")}
    keys = sorted({(k.split("/")[0], k.split("/")[1] if "/" in k else "") for k in diff}); step = i + 1
    for u, fld in keys:
        where = u + ("/" + fld if fld else ""); live = any(k == where or k.startswith(where + "/") for k in ALL)
        if not live: continue      # changed in this step and back again later: the same in the version read and the final one
        why = []
        for e in [e for e in ANS[i]["edits"] if "M8-Luke-" + e["id"] == u and e["field"] == fld]:
            ks = [x for x in KID.findall(e["because"]) if x in BYID and BYID[x]["decision_id"] == u]
            why += ks or [rule(step, "Edit %s of %s: %s" % (e["n"], "record_answers.v%d.json" % step if step < 4 else "record_fix/edits.v4.json", e["because"]), {u})]
        why += [f["id"] for f in ANS[i]["findings"] if f.get("decision_id") == u and f["answer"] != "not_followed" and (f["where"].split("/")[0] == fld or fld == "first_marks_limit" and "the limit line" in str(f.get("how"))) and f["id"] not in why]
        if not why:
            why = [rule(step, "REBUILD", {u} if u.startswith("M8-Luke-") else set())]
        CH += [{"where": where, "finding": w, "step": STEP_NAME[step]} for w in dict.fromkeys(why)]
cov = {k for c in CH for k in ALL if k == c["where"] or k.startswith(c["where"] + "/")}
if ALL - cov: bad.append("changed and not listed: %s" % sorted(ALL - cov)[:6])
REBUILD = {1: "Record version 2 was built again from the corrected script and the corrected sources, approved by the coordinating session as 5f2e4a8c97dd and filed as 19b46852d3dc (log 2026-12-21T19:27:09Z). What went into that build besides the edits listed one by one: the script corrections after K1-05, K1-07, K1-17, K1-20, K3-01, K3-02 and K3-09 (a question that names several passages now shows on each of them, and the list says where a reader could go either way); the coordinating session's order to say in each entry what the readers had been shown before their first marks (first_marks_limit, 80 entries, counted by decision_trail/count_shown.py), with its rulings on the briefs' examples; entry M8-Luke-035, added; and the two reasons M8-Luke-149 gained when the campaign's tools of 2026-12-21 were installed. Every value listed under this item changed in that build. This item does not say which of these causes changed which value.",
           2: "Record version 3 was built again after K4 and K5, approved by the coordinating session (log 2026-12-21T20:03:31Z). What went into that build besides the edits listed one by one: the script corrections after K4-02, K4-03, K4-06, K4-07, K4-10, K4-13, K4-14, K4-20 and K5-03; the owner's answer of 2026-12-21T19:48:50Z on bracketed words; the questions RQ-01 to RQ-05 that rows put to the end review and no list carried; the entries M8-Luke-102 and M8-Luke-124, added (K5-P3 asked for 124); and the rows of version 6, where row 072 was corrected (fix list item 158) and its last confirm reader L2 passed it. Every value listed under this item changed in that build. This item does not say which of these causes changed which value.",
           4: "Record version 5, the final one, was built after the two story corrections the coordinating session approved (record_fix/edits.v4.json); the record's list of its own source files and their digests changed with them.",
           3: "Record version 4 was built after K6 from the corrected stories (record_fix/rebuild_v8.sh); the record's list of its own source files and their digests changed with them."}
for r in RULES.values():
    if r["why"] == "REBUILD": r["why"] = REBUILD[r["step"]]
    FIND.append({"id": r["id"], "reader": "not a reader: the orchestrating session's own correction or the record's build, approved by the coordinating session", **({"decision_ids": sorted(r["decision_ids"])} if r["decision_ids"] else {}),
                 "where": "%d values in %s" % (sum(1 for c in CH if c["finding"] == r["id"]), STEP_NAME[r["step"]]), "kind": "missing", "why": r["why"], "answer": "followed"})

# grades: the lowest any reader in force gave; every reader's own marks beside it; K2's apart --------------------------------------------------------------------------------------
W, M = ("false", "thin", "real"), ("false", "incomplete", "true"); G = {}
for k, _ in IN_FORCE + EARLY:
    rec = {r["decision_id"]: r for r in REP[k]["records"]}
    for g in REP[k]["grades"]:
        u = g["decision_id"]; x = G.setdefault(u, {"decision_id": u, "marks": [], "earlier_marks": []}); r = rec.get(u, {})
        x["earlier_marks" if (k, 1) in EARLY else "marks"].append({"reader": k, "grade": g["grade"], "entry": r.get("entry", "not asked"), "story": r.get("story", "not asked"), "why": g["why"], **({"findings": r["findings"]} if r.get("findings") else {})})
GR = []
for u, x in sorted(G.items()):
    if not x["marks"]: bad.append("%s: graded by K2 alone, and no reader in force graded it since" % u); continue
    low = lambda q, o: min((m[q] for m in x["marks"] if m[q] in o), key=o.index, default=None)  # noqa: E731
    worst = min(x["marks"], key=lambda m: W.index(m["grade"]))
    GR.append({"decision_id": u, "grade": low("grade", W), **{q: low(q, M) for q in ("entry", "story") if low(q, M)}, "why": worst["why"], "marks": x["marks"], **({"earlier_marks": x["earlier_marks"]} if x["earlier_marks"] else {})})

# K2: an earlier reader, its later answer and its last word on 072 ----------------------------------------------------------------------------------------------------------------
LA = T + "later_answer_K2.v1.json"; la = J(LA)
K2_072 = {"id": "K2-later-072", "reader": "K2", "run": "luke_record_K2_a1#e1", "decision_id": "M8-Luke-072", "grade": "thin", "where": "the reason (its later answer)", "kind": "thin",
          "why": next(a["why"] for a in la["answers"] if a["decision_id"] == "M8-Luke-072"),
          "corrected_afterwards": "The row and the entry were corrected after K2 answered. Row 072 in rows version 6 (fix list item 158, approved by the coordinating session): boundary_rationale and observed_substrate_signals. Its last confirm reader, L2, passed the corrected row (close/confirm.final.v4.json, step 4). The entry's reason, story and still open were written again from the corrected row in record version 3, and the end-review item WD-16 on the old wording was closed. K6 then graded the reason of 072 real in that version."}
if [a["grade"] for a in la["answers"] if a["decision_id"] == "M8-Luke-072"] != ["thin"]: bad.append("K2's later answer on 072 is not thin")
FIND.append(K2_072)

NF = [{"decision_id": f["decision_id"], "finding": f["id"], "why_not": "%s Source: %s. %s" % (f["reason"][0].upper() + f["reason"][1:], f["source"], f.get("packet", "")) if f.get("reason") and f.get("source") else ""} for f in FIND if f.get("answer") == "not_followed"]
if any(not x["why_not"] for x in NF): bad.append("not followed without a reason: %s" % [x["finding"] for x in NF if not x["why_not"]])
ft = J(FT)
SUP = " It read an index that no longer stands: the index Luke closes with is decision_index_Luke.v1.jsonl ecfb537b657b, after the 67 blind-reader questions were carried under R178 and the hardest order moved."
FTD = {"run": "luke_find_FT5_a1#e1", "model_ordered": ft["reviewer_model"], "record": FT, "record_sha256": sha(FT), "given": ["sp_durable/Luke/decision_trail/index/decision_index_Luke.v1.jsonl", "sp_durable/campaign/decision_index/show_decision.py", "sp_durable/campaign/decision_index/GLOSSARY.v1.md"],
       "given_read_from": "the table of inputs in its brief, Luke/review/BRIEF_FIND_FT5.md; the last file there is the continuation contract, not an input to the lookup", "answer_decision_id": ft["answer_decision_id"], "span": ft["span"],
       "steps": len(ft["steps"]), "steps_counted_from": "the run's own record: %d runs of the lookup script, each with its command: the list of the hardest (M8-Luke-122 first), the page of 122, and its open items. Its other mentions of the script were a sha256sum and --help; its helper work/mk.py read the index only to check its quotes and write its deliverable. Its brief defined a step in these words: \"A step is one run of the lookup script; reading or searching the file that run saved is part of that run. Opening the README or the glossary isn't a step.\"" % len(ft["steps"]),
       "answer": ft["answer"], "who_decided": ft["who_decided"], "still_open": ft["still_open"], "could_not_find": ft["could_not_find"], "hard_to_follow": ft["hard_to_follow"]}
if FTD["steps"] != ft.get("steps_count", FTD["steps"]): bad.append("step count")
if bad: print("REFUSED:"); print("\n".join(bad)); sys.exit(1)

LIMITS = ["All six readers graded with the same model, claude-sonnet-5-5. Their agreement counts for less than six independent voices.",
          "The readers read three versions. K1, K2 and K3 read version 1 (%s), each its own part; K4 and K5 version 2 (%s); K6 version 3 (%s); record version 4 was read by no reader of the record (only by the find test FT2), and version 5 is the final one. changed_since_read covers everything from version 1 to the final record, step by step, and each item names the finding or the stated reason behind it." % (sha(VER[0])[:12], sha(VER[1])[:12], sha(VER[2])[:12]),
          "K2 stands under earlier_readers, on the coordinating session's ruling: it called the reason of 072 false at first and thin when asked again, and its last word is carried under findings as K2-later-072 with what was corrected afterwards. K6 read the final version of every passage K2 had graded, and 102 and 124, and graded them all real. K2's own grades stand beside K6's under earlier_marks.",
          "Changes that came from building the record again carry one item per version (R1-.., R2-.., R3-.. with the word build in its reason). Such an item names every cause that went into that build and says that it does not tie each value to one cause.",
          "The counted find test FT5 ran on the index Luke closes with (ecfb537b657b) and reached M8-Luke-122, first in its hardest order, in %d lookups by its own record; the closing check asks for three or fewer. FT1 (12 lookups), FT2 (8), FT3 (7) and FT4 (4) stand under earlier_find_tests: each read an index that no longer stands, and each count is its own. FT4 was withdrawn from Lowell when the index changed, on the coordinating session's ruling." % FTD["steps"]]
OUT = {"schema": "m8_trail_reader_test.v1", "book": "Luke", "rows_sha256": sha(ROWS), "disputes_sha256": sha(VER[0]),
       "read_version": {"path": VER[0], "sha256": sha(VER[0]), "note": "The record as K1, K2 and K3 read it: their reports name this digest. K4 and K5 read %s and K6 read %s; each reader names its own version below." % (VER[1], VER[2])},
       "readers": [reader(k, v) for k, v in IN_FORCE], "earlier_readers": [dict(reader(k, v), note="K2 read record version 1, the version K1 and K3 read. It graded six reasons thin and one false; asked once more, it called 072's reason thin. On the coordinating session's ruling it stands here, and K6 read every passage it graded in version 3.") for k, v in EARLY],
       "later_answers": [{"run": la["run"], "record": LA, "record_sha256": sha(LA), "note": "K2's answer to one more question, about seven passages it had called thin or false. It called 072 thin; its first marks stay in its report."}],
       "readers_note": "Five readers in force and one earlier reader, all fresh Sonnet lanes, in three rounds: K1, K2 and K3 (version 1, 30 passages each); K4 and K5 (version 2, the corrected record: 20 and 7 passages); K6 (version 3: every passage K2 graded, and 102 and 124). Each was shown every packet file whole and graded the reasons before it opened the records (measured, under each reader). Where two readers marked a passage, the lowest mark counts here and both marks stay.",
       "limits": LIMITS, "grades": GR, "findings": FIND, "changed_since_read": CH, "not_followed": NF, "final_disputes_sha256": sha(VER[4]), "find_test": FTD, "earlier_find_tests": [{"run": run, "record": f, "record_sha256": sha(f), "answer_decision_id": J(f)["answer_decision_id"], "steps": len(J(f)["steps"]), "index_read_sha256": J(f)["index_sha256"], "disputes_read_sha256": J(f)["disputes_sha256"], "note": note + SUP} for run, f, note in FT_EARLIER]}
Path(sys.argv[1]).write_bytes((json.dumps(OUT, ensure_ascii=False, indent=1) + "\n").encode("utf-8"))
print(json.dumps({"grades": len(GR), "findings": len(FIND), "changes": len(CH), "values": len(ALL), "rules": len(RULES), "not_followed": len(NF), "sha256": sha(sys.argv[1])}))
