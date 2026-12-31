"""Join the confirm record of Acts from the readers' own files, for the lean closer (rulings R8 and R9; form of Matt/close/mk_confirm_final_matt.py).
It judges nothing: every verdict is copied from the file of the reader who gave it, and it refuses if the files don't tie together.
The verdict is "pass" only when ALLOW.json quotes both rulings it needs (R285 for the 19 neighbours, R288 for row 083) and each quoted text stands in that ruling's section of the rulings file; otherwise it is written as "waiting", and the closer refuses it.
usage (from sp_durable): mk_confirm_final_acts.py OUT.json REVIEW.json ALLOW.json RULINGS.md [--base DIR]
  ALLOW.json: a list of {"ruling": "R...", "words": "<copied from that ruling>"} (made by mk_allow_acts.py), or []. --base DIR: read a file from DIR when it is there (for the damage tests)."""
import argparse, collections, glob, hashlib, json, re, sys
from pathlib import Path
ap = argparse.ArgumentParser(); [ap.add_argument(x) for x in ("out", "review", "allow", "rulings")]; ap.add_argument("--base"); a = ap.parse_args(); E = []
at = lambda p: Path(a.base) / p if a.base and (Path(a.base) / p).exists() else Path(p)     # noqa: E731
J = lambda p: json.loads(at(p).read_text(encoding="utf-8"))                                # noqa: E731
sha = lambda p: hashlib.sha256(at(p).read_bytes()).hexdigest()                             # noqa: E731
raw = lambda p: {json.loads(x)["decision_id"]: x for x in at(p).read_bytes().split(b"\n") if x.strip()}   # noqa: E731
L = lambda p: [json.loads(x) for x in at(p).read_text(encoding="utf-8").splitlines() if x.strip()]   # noqa: E731
ref = lambda p: {"path": p, "sha256": sha(p)}                                              # noqa: E731
def need(ok, why):
    if not ok: E.append(why)
FINAL, READ = "Acts/fix_pass/applied/rows_after_fix_lanes.v3.jsonl", "Acts/review/r1/reviewed_rows.jsonl"
F, O = L(FINAL), {r["decision_id"]: r for r in L(READ)}; FR = {r["decision_id"]: r for r in F}; ids = [r["decision_id"] for r in F]; fs, rs = sha(FINAL), sha(READ)
need(len(F) == len(O) == 154 and ids == sorted(O), "the two rows files don't hold the same 154 decisions in order")
fields = {d: sorted(k for k in {*FR[d], *O[d]} if FR[d].get(k) != O[d].get(k)) for d in ids if d in O}; changed = [d for d in ids if fields.get(d)]; rf, ro = raw(FINAL), raw(READ); need(changed == [d for d in ids if rf[d] != ro.get(d)], "a row that holds the same fields isn't byte for byte the same"); ci = {ids.index(d) for d in changed}
wants = [ids[i] for i in range(len(ids)) if {i - 1, i, i + 1} & ci]; same = [d for d in wants if d not in changed]
WRITERS = {"claude-opus-5-5", "claude-opus-5-6"}
# step 1: the two full readers
rev = J(a.review); full = {}
need(rev["rows_sha256"] == rs and rev["book"] == "Acts", "the review isn't of the rows the full readers read")
for k, p in (("RS", "Acts/decision_trail/readers/RS/review_sonnet.json"), ("RF", "Acts/decision_trail/readers/RF/review_fable.json")):
    d = J(p); full[k] = {r["decision_id"]: r for r in d["rows"]}; full[k, "m"], full[k, "p"] = d["reviewer_model"], p
    need(d["rows_sha256"] == rs and sorted(full[k]) == sorted(ids), f"{k} didn't read those rows, all of them"); need(d["reviewer_model"] not in WRITERS, f"{k} is a writer's model")
    need(any(s.get("sha256") == sha(p) for s in (rev["sources"].values() if isinstance(rev["sources"], dict) else rev["sources"])), f"the review doesn't name {k}'s file as it is")
    for x in same: need(full[k][x]["verdict"] == "keep" and full[k][x]["boundary"] == "right" and not full[k][x]["claims_wrong"], f"{k} found a fault in {x}, which did not change")
# R285 point 2: both readers were measured to have read everything; no range beside an unchanged neighbour moved; and which of them name a changed neighbour
cover = []
for k in ("RS", "RF"):
    got = {}
    for n in "123":
        p = f"Acts/review/measures/{k[1]}{n}/coverage.json"; c = J(p); got.update(c); cover.append(ref(p)); need(all(x["share_seen"] == 1.0 and not x["rows_with_a_part_unseen"] for x in c.values()), f"{p}: not everything was read")
    need({f"{t}{i:02d}{e}" for i in range(1, 13) for t, e in (("T", ".md"), ("P", "_rows.md"))} <= set(got), f"{k}: a text or rows paper has no measure of its reading")
papers = " ".join(" ".join(at(p.replace("\\", "/")).read_text(encoding="utf-8").split()) for p in sorted(glob.glob("Acts/review/r1/packets/P*_rows.md"))); names = []
NOT_SHOWN = ("writer_decision_id", "model_id", "review_status", "writer_part", "writer_attempt_id", "provenance")     # bookkeeping, and the writer's list of the files used: the readers' papers left them out for every row
span = lambda s: tuple(map(int, (re.findall(r"\d+", s) * 2)[:4]))     # noqa: E731
for d in same:
    i = ids.index(d); near = [ids[j] for j in (i - 1, i + 1) if 0 <= j < len(ids)]
    for x in near: need(FR[x]["span"] == O[x]["span"], f"{d}: the range of {x} beside it moved")
    a4 = span(FR[d]["span"]); need(re.search(rf"## {d} +Acts {a4[0]}:{a4[1]}(-{a4[2]}:{a4[3]})? ", papers), f"{d}: its range isn't in the readers' papers")
    for f, v in FR[d].items():
        if f == "span": continue
        for s in v if isinstance(v, list) else [v]:
            if not isinstance(s, str): continue
            need(f in NOT_SHOWN or " ".join(s.split()) in papers, f"{d} {f}: not whole in the readers' papers")
            for m in re.finditer(r"(?:Acts\.)?(\d+)[:.](\d+)\s*[-\u2013]\s*(?:Acts\.)?(?:(\d+)[:.])?(\d+)|M8-Acts-\d{3}", s):
                hit = [x for x in near if x in changed and (m[0] == x or m[1] and (int(m[1]), int(m[2]), int(m[3] or m[1]), int(m[4])) == span(FR[x]["span"]))]
                if hit: names.append({"decision_id": d, "field": f, "names": hit[0], "as": m[0], "statement": next(y for y in re.split(r"(?<=\])[.;]? (?=[A-Z])", s) if m[0] in y), "still_fits": f"the range of {hit[0]} is the one it had when this was read; only its {', '.join(fields[hit[0]])} changed"})
            need(not re.search(r"M8-Acts-(?!" + d[-3:] + r")\d{3}", s) or f == "decision_id", f"{d} {f}: names another passage by its number")
# step 2: the confirm lanes on the changed fields
cj = J("Acts/review/confirm.json"); need(cj["rows_sha256"] == fs, "the joined confirm record isn't of the final rows"); by, seen, lanes, cr_models = collections.defaultdict(list), collections.Counter(), [], set()
later, flags = {}, []
for p in sorted(glob.glob("Acts/decision_trail/readers/CR/confirm_CR*.json")):
    p = p.replace("\\", "/"); d = J(p); need(d["rows_sha256"] == fs, f"{p} isn't of the final rows"); need(d["reviewer_model"] not in WRITERS, f"{p}: a writer's model"); cr_models.add(d["reviewer_model"])
    n = collections.Counter(r["verdict_as_written"] for r in d["rows"]); seen += n; lanes.append({"lane": d["lane"], "sitting": d["execution_id"], "reader_model": d["reviewer_model"], "record": ref(p), "items": len(d["rows"]), "verdicts": dict(sorted(n.items()))})
    for r in d["rows"]: by[r["decision_id"]].append({"field": r["field"], "item": r["item"], "verdict": r["verdict_as_written"], "lane": d["lane"]})
need(dict(seen) == cj["counts_as_written"], f"the six sittings don't add up to the joined record: {dict(seen)}")
for d in changed:
    got = {w for x in by[d] for w in re.findall(r"[a-z_]+", x["field"])}; need(set(fields[d]) <= got, f"{d}: changed fields no confirm reader was given: {sorted(set(fields[d]) - got)}")
fl = {x["item"]: x for x in cj["left_behind"]}; need(sorted(fl) == sorted(x["item"] for v in by.values() for x in v if x["verdict"] == "FLAG"), "the flags of the six sittings aren't the joined record's")
rc = {x["id"]: x for x in L("Acts/fable_end_review/routed_items.confirm.v1.jsonl")}
for k, x in sorted(fl.items()):
    if x["settled"]:
        m = re.search(r"/(I\d+)$", x["settled_by"]); need(bool(m) and any(y["item"] == m[1] and y["verdict"] == "ACCEPT" for y in by[x["decision_id"]]), f"{k}: no reader accepted the fix that settled it")
    else: need(f"Acts-CONFIRM-{k}" in rc and rc[f"Acts-CONFIRM-{k}"]["decision_ids"] == [x["decision_id"]], f"{k}: left as it is and not on the end-review list")
    flags.append({"item": k, "decision_id": x["decision_id"], "field": x["field"], "what_the_reader_said": x["what"], "outcome": f"put right; {x['settled_by']}" if x["settled"] else "left as it is, by ruling", "end_review_item": None if x["settled"] else f"Acts-CONFIRM-{k}"})
# step 3: the record readers, on the final rows
grades, rec, rec_models, called = collections.defaultdict(list), [], set(), 0
for p in sorted(glob.glob("Acts/decision_trail/readers/*/record_check_*.json")):
    p = p.replace("\\", "/"); d = J(p); need(d["rows_sha256"] == fs, f"{p} isn't of the final rows"); need(d["reviewer_model"] not in WRITERS, f"{p}: a writer's model"); need(not d.get("boundary_wrong"), f"{p} calls a boundary wrong"); rec_models.add(d["reviewer_model"])
    rec.append({"reader": d["reader"], "reader_model": d["reviewer_model"], "record": ref(p), "own_verdict": d["verdict"], "passages_graded": len(d["grades"])}); called += len(d.get("row_statements_false") or [])
    for g in d["grades"]: grades[g["decision_id"]].append({"reader": d["reader"], "grade": g["grade"]})
q = J("Acts/fix_pass/row_statements_called_false.v4.json"); need(q["rows_sha256"] == fs and called == q["marks"] == len(q["items"]), f"the list of statements called false doesn't match the reports: {called} against {q['marks']}")
items = {x["id"]: x for n in ("writer_rows", "later_remarks", "confirm_cr5") for x in L(f"Acts/fable_end_review/routed_items.{n}.v1.jsonl")}; low = lambda s: re.sub(r"\W+", " ", s).strip().lower(); left = {}   # noqa: E731
for x in q["items"] + q["also_called_false_in_a_finding"]:
    d, f, s = x["decision_id"], x["row_field"], x["statement"]; it = items.get("Acts-ROWS-" + d[-3:]); need(low(s) in low(str(FR[d][f])), f"{d} {f}: the statement isn't in the final row")
    need(bool(it) and d in it["decision_ids"] and low(s) in low(json.dumps(it, ensure_ascii=False)), f"{d}: no end-review item carries this statement: {s[:60]}")
    left.setdefault((d, f, s), {"decision_id": d, "field": f, "words": s, "called_false_by": [], "verse": x["verse"], "end_review_item": "Acts-ROWS-" + d[-3:]})["called_false_by"].append(x["reader"])
need(len(left) == q["statements_with_those_in_findings"] and len({k[0] for k in left}) == q["passages_with_those_in_findings"], "the count of false statements isn't the list's own")
graded = [d for d in ids if grades.get(d)]
TT = "Acts/decision_trail/trail_reader_test.v1.json"; tt = J(TT); need(tt["rows_sha256"] == fs and sorted(x["decision_id"] for x in tt["grades"]) == graded and all((x.get("why_not") or "").strip() for x in tt["not_followed"]), "the reader-test file doesn't grade the same rows, or gives no reason for a finding not followed"); fd = [x for x in tt["findings"] if not x["reader"].startswith("not a reader: ")]; nm = {x["reader"] for x in rec} | {x["reader"] for x in tt["prose_readers"]}; nf2 = [x for x in tt["not_followed"] if x["finding"] in {y["id"] for y in fd}]; need({x["reader"] for x in fd} <= nm and len(nf2) == len(tt["not_followed"]), f"a finding by a reader not named here: {sorted({x['reader'] for x in fd} - nm)}, or one not followed that no reader made")
# step 4: the two neighbours no record reader had seen when the others were counted
P5 = "Acts/fix_pass/confirm/v5_neighbours/CR5/confirm_CR5.json"; c5, vi = J(P5), J("Acts/fix_pass/confirm/v5_neighbours/items_CR5.json"); need(vi["rows_sha256"] == fs and c5["view_sha256"] == vi["view_sha256"] == sha("Acts/fix_pass/confirm/v5_neighbours/view_CR5.md"), "CR5's paper isn't of the final rows, or isn't the one it names")
need([x["n"] for x in c5["statements"]] == [x["n"] for x in vi["items"]], "CR5 didn't answer every statement"); n5 = collections.Counter(x["verdict"] for x in c5["statements"]); two = sorted({x["row"] for x in vi["items"]}); need(not n5.get("FALSE") and c5["reviewer_model"] not in WRITERS, "CR5 called a statement false, or is a writer's model")
need(sorted(x["row"] for x in c5["edges"]) == two and all(x[k] == "RIGHT" for x in c5["edges"] for k in ("begins", "ends")), "CR5 didn't find all four edges right")
unsure = [{"decision_id": i["row"], "field": i["field"], "statement": i["text"], "reader_words": s["reason"]} for s, i in zip(c5["statements"], vi["items"]) if s["verdict"] == "UNSURE"]
some = [d for d in same if by[d]]; rest = [d for d in same if d not in two and d not in some]; need(len(rest) == 19 and all(x["verdict"] == "TRUE" for d in some for x in by[d]) and all(grades[d] for d in some), f"the unchanged neighbours aren't the 19 the ruling counted: {len(rest)}"); byf = collections.defaultdict(list); [byf[v["decision_id"]].append({"field": v["field"], "words": v["words"], "called_false_by": v["called_false_by"], "end_review_item": v["end_review_item"]}) for v in left.values()]
need([d[-3:] for d in rest if byf[d]] == ["130"], "another of the 19 than 130 has a statement called false"); need(all(grades[d] for d in rest), f"an unchanged neighbour no record reader graded: {[d for d in rest if not grades[d]]}"); K = "K35"; need([d[-3:] for d in two] == ["035", "083"] and [d for d in two if grades.get(d)] == two[1:] and [x["reader"] for x in grades[two[1]]] == [K], "of CR5's two, only 083 has a grade, and only K35's")
need([v["called_false_by"] for v in byf[two[1]]] == [[K], [K]] and not byf[two[0]], "row 083 should have two statements called false, both by K35 alone, and 035 none")
s83 = {x["field"] for x in unsure if x["decision_id"] == two[1]}; need(len(unsure) == 2 and s83 == {"boundary_rationale"} and any(v["words"] in x["statement"] for v in byf[two[1]] for x in unsure if x["decision_id"] == two[1]), "what CR5 could not decide isn't one thing in each row, or isn't K35's first statement")
low83 = [s["verdict"] for s, i in zip(c5["statements"], vi["items"]) if i["row"] == two[1] and any(low(v["words"]) in low(i["text"]) for v in byf[two[1]])]; need(sorted(low83) == ["TRUE", "UNSURE"], f"CR5's own verdicts on K35's two statements aren't one TRUE and one UNSURE: {low83}")
for x in unsure: x["outcome"] = "left as it is; on the end-review list" if x["decision_id"] == two[1] else "settled: ruling R285, point 4"; x["end_review_item"] = "Acts-ROWS-083" if x["decision_id"] == two[1] else None
fewest = min(len(full[k][d]["checked"]) for k in ("RS", "RF") for d in rest); need(fewest >= 1, "a full reader checked no statement in one of the 19")
# the six asked changes, and the two not made
asked = [r["decision_id"] for r in rev["rows"] if r["verdict"] == "change"]; R = J("Acts/decision_trail/ruling/ruling.json"); r1 = R["ruling_before_the_rows"]["rulings"]; need(len(r1) == 1 and r1[0]["cut"] is True and R["final_cuts"] == {r1[0]["seam"]: True} and R["after_the_rows"]["ruling_changes"] is False and R["rows_sha256"] == rs, "the judge's ruling isn't what was expected")
join = [d for d in asked if full["RS"][d]["verdict"] == "keep" and full["RF"][d]["boundary"] == "wrong"]; need([d[-3:] for d in asked] == ["027", "028", "112", "113", "120", "121"] and [d[-3:] for d in join] == ["120", "121"], f"the asked changes aren't the six expected: {asked}")
need(FR[asked[0]]["span"] == "Acts.6.8-Acts.6.15" and FR[asked[1]]["span"] == "Acts.7.1-Acts.7.8" and all(FR[d]["span"] == O[d]["span"] for d in ids if d not in asked[:2]), "another break moved than 7:1")
declined = [{"decision_id": d, "span": FR[d]["span"], "asked_by": full["RF", "m"], "asked": "join the two passages into one, 21:37 to 22:5", "kept_by": full["RS", "m"], "decided_by": R["judge_model"], "confidence": r1[0]["confidence"], "reason": r1[0]["ruling_in_plain_words"], "record": ref("Acts/decision_trail/ruling/ruling.json")} for d in join]
A = J(a.allow); rul = Path(a.rulings).read_text(encoding="utf-8"); sec = {}; need(isinstance(A, list), "the allow file isn't a list")
for x in A:
    m = re.search(rf"^## {re.escape(str(x['ruling']))} .*?(?=^## |\Z)", rul, re.S | re.M); sec[x["ruling"]] = m; need(bool(m) and len(x.get("words") or "") > 40 and x["words"] in m[0], f"{x['ruling']} doesn't hold the words quoted from it")
yes = {"R285", "R288"} <= set(sec)
if E: sys.exit("REFUSED:\n  " + "\n  ".join(E))
nf = sum(len(v) for v in fields.values()); short = lambda v: ", ".join(d[-3:] for d in v); opens = sum(1 for x in flags if x["end_review_item"])    # noqa: E731
how = lambda d: ("a confirm reader tested every changed field; the fields that did not change rest on the two full readers" if d in changed else "every statement and both edges tested by CR5" + ("; K35, a reader of the decision record, then called two of its statements false; they were not changed (ruling R288)" if d == two[1] else "") if d in two else "the two full readers of round 1, and the record readers for the three fields they had; " + ("a confirm reader tested one statement of it" if d in some else "no confirm reader tested this row"))    # noqa: E731
fk = lambda k, d: {"reader": k, "reader_model": full[k, "m"], "verdict": full[k][d]["verdict"], "edges": full[k][d]["boundary"], "record_sha256": sha(full[k, "p"])}   # noqa: E731
rows_by = [{"decision_id": d, "changed_fields": fields[d], "rests_on": how(d), "confirm_readers": by[d], "whole_row_read_by": [fk(k, d) for k in ("RS", "RF")], "row_sha256_as_they_read_it": hashlib.sha256(ro[d]).hexdigest(), "row_sha256_now": hashlib.sha256(rf[d]).hexdigest(), "record_readers": grades[d], "called_false_and_left": byf[d]} for d in wants]
note = (f"No single reader checked everything here; this record joins the readers' own files and says which reader checked what. "
        f"Step 1: two readers, {full['RS','m']} and {full['RF','m']}, each read all {len(ids)} rows whole beside the text and judged both edges of every row, before the last fixes. They asked for changes in {len(asked)} rows. "
        f"Step 2: the fixes changed {len(changed)} rows ({nf} fields). {len(lanes)} sittings of {', '.join(sorted(cr_models))} checked every changed field in its final form: {seen['ACCEPT']} accepted, {seen['TRUE']} more statements true, {seen['FLAG']} flagged. Of the flagged, {len(flags) - opens} were put right and accepted by a reader, and {opens} stand as they were and are on the end-review list. These sittings were not asked about edges. "
        f"The edges rest on step 1: one break moved, from 7:1/7:2 to 6:15/7:1, which both readers of step 1 had asked for; every other edge is the one they read. One of the two readers, {full['RF','m']}, also asked that 21:37-39 and 21:40-22:5 be joined; {R['judge_model']} ruled as judge that the break stays, with {r1[0]['confidence']} confidence. "
        f"Step 3: {len(rec)} readers of the decision record ({', '.join(sorted(rec_models))}) tested {len(graded)} rows in their final form, on the three fields they were given: the reason for the break, the rejected rival, and the kind of writing. Every one of these {len(rec)} reports ends in \"fail\", for faults in the entries of the decision record. (Those readers and {len(tt['prose_readers'])} readers of its prose made {len(fd)} findings; {len(nf2)} were not followed, and the reason for each stands in {TT}.) None calls a break wrong. Together they call {len(left)} statements in {len({k[0] for k in left})} rows false. Those statements still stand in the rows: they were found after the last fix round allowed. Each is listed below with its end-review item. (The count comes from a script: {q['marks']} marks in the reports' own lists, and one more statement called false only in a finding.) "
        f"Step 4: {len(same)} rows did not change but stand next to one that did. They are byte for byte the rows both readers of step 1 read, both kept them with no fault, and no range beside them moved. (Those readers' papers held each row whole except five bookkeeping fields and the writer's list of source files used.) For {len(rest)} of them ({short(rest)}) that is the check, with step 3 for the three fields its readers had. No confirm reader tested these {len(rest)}. In each of these {len(rest)}, each reader of step 1 tested at least {fewest} statements one by one, not every one. "
        f"In one of the {len(rest)}, {short([d for d in rest if byf[d]])}, a reader of step 3 calls a statement false, and it still stands: \"{byf[[d for d in rest if byf[d]][0]][0]['words']}\". "
        f"One more ({short(some)}) rests on the same, and a confirm reader also tested one statement in it, which holds. "
        f"The other two ({short(two)}) had then been seen by no reader of step 3, so one more reader (CR5, {c5['reviewer_model']}) checked every statement in them and all four edges: {n5['TRUE']} true, none false, {n5['UNSURE']} it could not decide. It found all four edges right. What it could not decide in {two[0][-3:]}, the kind of passage, is settled (ruling R285). "
        f"Later a reader of step 3 ({K}) read the record's entry for {two[1][-3:]} and called two statements in that row false: \"{byf[two[1]][0]['words']}\", which CR5 could not decide, and \"{byf[two[1]][1]['words']}\", which CR5 had called true. Both still stand in the row, and the end review has them with both readings. "
        f"\"Pass\" covers this and no more: every changed field, and every neighbour, was checked in its final form by a reader of another model than the writer's, in the way just described, and every fault found in a row was put right, was ruled on, or is listed here with its end-review item. It does not say the rows are free of faults, and it does not cover the find test of Acts, which is not met.")
out = {"schema": "m8_acts_confirm_final.v1", "book": "Acts", "reviewer_model": " + ".join(sorted({full["RS", "m"], full["RF", "m"], *cr_models, *rec_models, c5["reviewer_model"]})), "writer_models": sorted(WRITERS), "rows_sha256": fs, "checked_decision_ids": wants,
       "verdict": "pass" if yes else "waiting", "verdict_rests_on": [{"ruling": x["ruling"], "words": x["words"], "section_sha256": hashlib.sha256(sec[x["ruling"]][0].encode("utf-8")).hexdigest()} for x in A] if yes else "waiting for the coordinating session's word on the unchanged neighbours of step 4",
       "declined": declined, "open_end_rulings": [], "note": note, "assembled_by": "Acts/close/mk_confirm_final_acts.py (a script; it judges nothing)",
       "step_1": {"rows_sha256": rs, "review": {"path": "Acts/close/review.json", "sha256": sha(a.review)}, "readers": [{"reader": k, "reader_model": full[k, "m"], "record": ref(full[k, "p"]), "verdicts": dict(collections.Counter(r["verdict"] for r in (full[k][d] for d in ids))), "edges": dict(collections.Counter(r["boundary"] for r in (full[k][d] for d in ids)))} for k in ("RS", "RF")]},
       "step_2": {"rows_sha256": fs, "joined_record": ref("Acts/review/confirm.json"), "edges_asked": False, "sittings": lanes, "flags": flags}, "step_3": {"rows_sha256": fs, "what_these_readers_had_of_each_row": "boundary_rationale, strongest_rejected_alternative and literature_type_guess", "readers": rec, "findings": {"file": ref(TT), "findings_of_these_readers_and_the_prose_readers": len(fd), "not_followed": len(nf2)}},
       "step_4": {"rows_sha256": fs, "unchanged_neighbours": same, "rest_on_steps_1_and_3_with_no_confirm_reader": rest, "the_same_and_one_statement_tested_by_a_confirm_reader": some, "how_much_the_readers_of_step_1_read": {"share_seen": 1.0, "measures": cover, "row_fields_not_in_their_papers": NOT_SHOWN}, "ranges_beside_them": "none moved", "name_a_changed_neighbour": names, "checked_statement_by_statement": {"rows": two, "record": ref(P5), "reader_model": c5["reviewer_model"], "verdicts": dict(sorted(n5.items())), "edges": "all four right", "could_not_decide": unsure}},
       "which_reader_checked_which_row": rows_by, "statements_called_false_count": {"marks_in_the_reports_lists": q["marks"], "statements_in_those_lists": q["statements"], "passages_in_those_lists": q["passages"], "statements_with_the_one_in_a_finding": len(left), "passages_with_the_one_in_a_finding": len({k[0] for k in left}), "counted_from": ref("Acts/fix_pass/row_statements_called_false.v4.json")}, "false_and_left_for_the_end_review": [left[k] for k in sorted(left)], "find_test": "NOT MET; not covered by this record (Acts/fable_end_review/routed_items.find_test.v1.jsonl)"}
with open(a.out, "x", encoding="utf-8", newline="\n") as f: f.write(json.dumps(out, ensure_ascii=False, indent=1) + "\n")
print(out["verdict"], "rows", len(wants), "changed", len(changed), "fields", nf, "neighbours", len(same), "by 1+3", len(rest), "false", len(left), hashlib.sha256(Path(a.out).read_bytes()).hexdigest()); print(note)
