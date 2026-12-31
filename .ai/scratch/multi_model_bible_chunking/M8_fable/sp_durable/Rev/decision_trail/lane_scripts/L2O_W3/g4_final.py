from g1_common import *
import copy, hashlib, os, subprocess, sys, collections
env = dict(os.environ, PYTHONDONTWRITEBYTECODE="1", PYTHONUTF8="1", PYTHONIOENCODING="utf-8")
T = SP + "\\Rev"
items = [json.loads(l) for l in open(W + r"\items.jsonl", encoding="utf-8")]
finds = [x for it in items for x in it["findings"]]
# 1. every correction applied to a private copy of the rows, then the pinned tools on that copy
fx = copy.deepcopy(R)
for x in finds:
    e = x["exact_correction"]; row = fx[x["row_id"]]; v = row[e["field"]]
    if isinstance(v, str):
        assert v.count(e["old"]) == 1, ("overlap", x["id"]); row[e["field"]] = v.replace(e["old"], e["new"])
    else:
        assert v == e["old"], x["id"]; row[e["field"]] = e["new"]
GR = re.compile("[Ͱ-Ͽἀ-῿⸀-⸃][Ͱ-Ͽἀ-῿⸀-⸃’ʼ ,·.;]*")
def greek(o):
    if isinstance(o, str):
        for m in GR.finditer(o):
            g = m.group(0).strip(" ,.;·")
            if g: yield g
    elif isinstance(o, dict):
        for k in o: yield from greek(o[k])
    elif isinstance(o, list):
        for k in o: yield from greek(k)
for rid, row in fx.items():
    n = sum(1 for _ in greek(row)); m = re.search(r"Quotation check: (\d+) Greek", row["device_notes"])
    print("recount", rid, m.group(1), "->", n)
    row["device_notes"] = row["device_notes"].replace("Quotation check: %s Greek" % m.group(1), "Quotation check: %d Greek" % n)
CP = W + r"\W3_rows_corrected_test.jsonl"
open(CP, "wb").write(("\n".join(json.dumps(fx[k], ensure_ascii=False) for k in fx) + "\n").encode("utf-8"))
def run(p, *a):
    q = subprocess.run([sys.executable, "-B", p, *a], cwd=W, env=env, capture_output=True, text=True, encoding="utf-8")
    return q.returncode, q.stdout
rc, out = run(T + r"\tools\run_validator_suite.py", CP); j = json.loads(out); print("suite on corrected", rc, j["hard_status"], {k: v for k, v in j["per_check"].items() if v not in ("GREEN",)})
rc2, out2 = run(T + r"\writer_lanes\_validate_writer_part_rev.py", CP, "--part", "W3"); k2 = json.loads(out2); print("part validator on corrected", rc2, k2["verdict"], k2["problems"], k2["warnings"])
rc3, out3 = run(T + r"\tools\citation_sweep.py", CP); k3 = json.loads(out3); print("citation_sweep on corrected", rc3, k3["status"], len(k3["problems"]))
rep = json.load(open(W + r"\W3_rows.jsonl.validator_report.json", encoding="utf-8"))
def reg(o):
    if isinstance(o, dict):
        if "by_class" in o and "flags" in o: yield o
        for v in o.values(): yield from reg(v)
for o in reg(rep):
    for fl in o["flags"]:
        if fl["class"] in ("mark_as_agent", "schema_vocabulary", "launch_assignment_staged_actor"): print("REG", fl["class"], fl["decision_id"], fl["field"], fl["match"], "|", fl["context"][:150])
    break
# 2. the deliverable
TG = ["4:1-5:14 throne and scroll as one or two", "hymns as unit closers at every candidate seam; the four 'in the Spirit' markers"]
ans = [
 {"target": TG[0], "rows": ["W3-001", "W3-002", "W3-003", "W3-004"], "follows_disposition": True, "evidence": [
   "The rows hold two parents and no row crosses 4:11/5:1: W3-002 ends at 4:11 under P11 and W3-003 opens at 5:1 under P12 (check_tiling.py GREEN, 25 of 25 verses). Both sides are in part W3, and both rows report the seam as graded B and leave one scene or two to Fable.",
   "Greek for the seam, in both witnesses: Rev.4.11 ends a speech in the second person, " + s("rp", "4.11", 23, 30) + ", and Rev.5.1 opens on a first-person verb, " + s("rp", "5.1", 0, 1) + ".",
   "Greek against it: the seated figure goes on from Rev.4.2, " + s("rp", "4.2", 13, 16) + ", to Rev.5.1, " + s("rp", "5.1", 5, 9) + "; W3-002 and W3-003 both name this against the seam."]},
 {"target": TG[1], "rows": ["W3-001", "W3-002", "W3-003", "W3-004"], "follows_disposition": True, "evidence": [
   "Each hymn of the part stands in the same row as its speech introduction: " + s("rp", "4.8", 23) + " at 4:8 (W3-001), " + s("rp", "4.10", 28) + " at 4:10 before 4:11 (W3-002), " + s("rp", "5.9", 4) + " at 5:9 (W3-003), " + s("rp", "5.12", 0) + " at 5:12 and " + s("rp", "5.13", 26) + " at 5:13 (W3-004). No hymn opens a parent, and no row is typed hymn, so convention C2 tests none.",
   "The ends are argued from §8 rule 6 signals the Greek shows: first-person verbs at 5:1 and 5:11, the amen and a new group at 5:14. At 4:8/4:9 the signal named, a narrative verb with a new subject, is a future that answers a temporal clause (L2O-W3-005, L2O-W3-009), and W3-002 reports only one of the two conditions §6 sets for a hymn row (L2O-W3-010, L2O-W3-011). These weigh on the warrant of the seam 4:8/4:9 and not on the disposition.",
   "The marker of 4:2, " + s("rp", "4.2", 2, 4) + ", is the second verse of P11 and of W3-001; the row says it opens nothing by itself, and no seam rests on it. SBLGNT prints the same words."]}]
def both(a, b):
    return "%s: %s (%s, %s) %s; %s: %s (%s, %s) %s. The editions disagree on the case; neither is chosen, and no claim of the row rests on it." % (
        a, WORD[a]["parse_code"]["value"], WORD[a]["parse_code"]["tier"], WORD[a]["parse_code"]["src"], WORD[a]["parse_decoded"]["value"]["case"],
        b, WORD[b]["parse_code"]["value"], WORD[b]["parse_code"]["tier"], WORD[b]["parse_code"]["src"], WORD[b]["parse_decoded"]["value"]["case"])
er = [{"rule": "parse_disagreement", "row_id": "W3-003", "tokens": ["rp:Rev.5.6:%d" % n, "sbl:Rev.5.6:%d" % n], "layer_rows": ["rp:Rev.5.6:%d" % n, "sbl:Rev.5.6:%d" % n], "what": both("rp:Rev.5.6:%d" % n, "sbl:Rev.5.6:%d" % n)} for n in (15, 16, 18)]
kinds = collections.Counter(x["kind"] for x in finds); tiers = collections.Counter(x["tier"] for x in finds)
dig = hashlib.sha256(open(W + r"\W3_rows.jsonl", "rb").read()).hexdigest()
assert dig == "026d5f8865e28e02c89b8eddc38308326c2cc8df827d373447a05a98fd77ad32"
runs = [
 {"tool": "work/s01_pins.py", "args": "", "rc": 0, "result": "26 pins of the brief hashed, 26 matched, 0 mismatched; rows copied to work/W3_rows.jsonl"},
 {"tool": "work/s03_witness.py, s04_context.py, s05_rules.py", "args": "", "rc": 0, "result": "witness lines of 3:21-6:2, mark and departure files, strategy lines and the three ruling keys printed to work/*.txt and read"},
 {"tool": "work/s06_layer.py, s08_twins.py, s09_lex.py", "args": "", "rc": 0, "result": "extract: 1269 word rows, 179 lemma rows; 3 twin pairs differ in case (Rev.5.6, tokens 15, 16, 18), none in gender, number, person or mood"},
 {"tool": "work/s07_collate.py", "args": "", "rc": 0, "result": "185 Greek strings of the four rows checked against the verse each cites: 185 found, 0 bad (41, 34, 72, 38); 5 WEB quotations found; sign and difference lists equal pmarks_Rev.json in every row"},
 {"tool": "SP/Rev/tools/run_validator_suite.py", "args": "work/W3_rows.jsonl", "rc": 0, "result": "hard_status GREEN; 11 members, 0 dead; register FLAGS (379 triage flags, file and strategy names almost all), the rest GREEN"},
 {"tool": "SP/Rev/tools/check_tiling.py", "args": "work/W3_rows.jsonl --range Rev.4.1-Rev.5.14", "rc": 0, "result": "GREEN; 25 of 25 verses, 4 decisions, 0 problems"},
 {"tool": "SP/Rev/tools/citation_sweep.py", "args": "work/W3_rows.jsonl", "rc": 0, "result": "GREEN; 0 problems, 0 zone warnings"},
 {"tool": "SP/Rev/tools/check_marks.py", "args": "work/W3_rows.jsonl", "rc": 0, "result": "GREEN; 4 rows, 0 flags, 0 warnings"},
 {"tool": "SP/Rev/writer_lanes/_validate_writer_part_rev.py", "args": "work/W3_rows.jsonl --part W3", "rc": 0, "result": "GREEN; tiling EXACT; 0 problems; 1 warning (W3-003 has ten verses)"},
 {"tool": "work/g2_rows12.py, g3_rows34.py, g4_final.py (with g1_common.py, p5_patch.py)", "args": "", "rc": 0, "result": "row records saved to work/items.jsonl, corrections applied to a test copy, deliverable written; a first draft of the correction of L2O-W3-001 made the part validator RED (C9, a tier word parted from its sentence), was reworded and passes"},
 {"tool": "inline python -B on standard input (one run)", "args": "work/W3_rows.jsonl.validator_report.json", "rc": 0, "result": "printed the register counts; read only. The brief asks for scripts written with the file tool, so this one run departed from its form"},
 {"tool": "SP/Rev/tools/run_validator_suite.py", "args": "work/W3_rows_corrected_test.jsonl (all exact corrections applied, quotation counts recounted)", "rc": rc, "result": "hard_status %s; members not GREEN: %s" % (j["hard_status"], {k: v for k, v in j["per_check"].items() if v != "GREEN"})},
 {"tool": "SP/Rev/writer_lanes/_validate_writer_part_rev.py", "args": "work/W3_rows_corrected_test.jsonl --part W3", "rc": rc2, "result": "%s; problems %d; warnings %d" % (k2["verdict"], len(k2["problems"]), len(k2["warnings"]))},
 {"tool": "SP/Rev/tools/citation_sweep.py", "args": "work/W3_rows_corrected_test.jsonl", "rc": rc3, "result": "%s; problems %d" % (k3["status"], len(k3["problems"]))}]
un = [
 {"what": "Whether a future that answers a temporal clause (4:9-4:10) is a 'narrative verb' under §8 rule 6. The strategy does not define the term, and the layer has no such category.", "why_it_matters": "It is one of the two signals on which the seam 4:8/4:9 rests; the other, a response by another group, stands either way."},
 {"what": "Which twelve families the rows mean by 'a sweep of 12 onset families'. rev_device_inventory.json labels fourteen families onset_candidate and the plan's rule lists ten; gen_rows_w3.py is not pinned to this lane.", "why_it_matters": "The result stands on any of the counts, since the only family at 4:9 is DOXOLOGY, a closing one; a reader cannot rebuild the number twelve from the row."},
 {"what": "sbl:Rev.5.10:10 is coded future in the layer (MorphGNT, REPORTED), but SBLGNT's printed form, " + s("sbl", "5.10", 10) + ", lacks the sigma that RP's " + s("rp", "5.10", 10) + " has before its ending. The form looks present, by this lane's reading (INFERRED).", "why_it_matters": "No claim of these rows rests on the tense, but a later step should not cite the layer for 'both witnesses have the future' at 5:10."},
 {"what": "W3-001 says that no morphology layer is staged, as §8 rule 3 and TOOLKIT.md do. The layer has since been installed.", "why_it_matters": "The row follows the binding text, so no finding is filed; the sentence is out of date once the strategy's next version names the layer."},
 {"what": "The parse of 6:1 (W3-004's far side) lies outside the part's extract, and " + s("rp", "4.1", 4) + " at 4:1, 4:2 and 5:5 is coded a verb in one scheme and a particle in the other, with its number contested.", "why_it_matters": "The first is UNAVAILABLE here and is testable in W4's extract; no claim of the rows rests on the second, so it is not listed in end_review."}]
D = {"attempt_id": "rev_review_l2o_w3_a1", "execution_id": "rev_review_l2o_w3_a1#e1", "book": "Rev", "lane": "L2O", "part": "W3", "model_ordered": "claude-opus-5-5",
 "rows_file": {"path": "Rev/writer_landed/W3/W3_rows.jsonl", "sha256": dig}, "rows_reviewed": [x["decision_id"] for x in ROWS],
 "findings": finds, "rows_checked": [it["rows_checked"] for it in items], "target_answers": ans, "tool_runs": runs,
 "greek_collation": {"strings_checked": 0, "all_found": True, "method": ""}, "end_review": er,
 "summary": {"defects": kinds["DEFECT"], "concerns": kinds["CONCERN"], "by_tier": {t: tiers[t] for t in ("byte", "row", "tier", "wording")}},
 "unresolved_uncertainty": un,
 "e19_selfreport": "This lane ran no listing, no glob, no recursive search and no existence check. Every file was opened by the exact path the brief names; every write is under its own OUT.",
 "limit": "one lens; candidate-only, non-authorizing research review"}
def collate(o):
    n = 0; miss = []
    for g in greek(o):
        n += 1
        if not any(g in t for w in WIT.values() for t in w.values()): miss.append(g)
    return n, miss
n, miss = collate(D); print("collation", n, "missing", miss[:10])
D["greek_collation"] = {"strings_checked": n, "all_found": not miss, "method": "work/g4_final.py: every Greek-script run of this file, outer punctuation dropped, looked for as an exact substring of one verse line of Rev_rp.txt or Rev_sbl.txt; every string written by this lane was sliced from the verse it cites by work/g1_common.py, and row text was copied from the landed rows, whose strings work/s07_collate.py bound each to its own cited verse"}
b = json.dumps(D, ensure_ascii=False, indent=1).encode("utf-8"); assert b"\r" not in b
# 3. schema
FK = set(ROWS[0])
for x in finds:
    assert x["field"] in FK and x["evidence"] and (("no_correction_reason" in x) == (x["exact_correction"] is None))
assert len({x["id"] for x in finds}) == len(finds)
for rc_ in D["rows_checked"]:
    assert len(rc_["checks"]) == 8
    for q in rc_["layer_recheck"]: assert q["finding_id"] is None or q["finding_id"] in {x["id"] for x in finds}; assert q["verdict"] in ("HOLDS", "CONFLICTS", "UNAVAILABLE")
assert not miss
open(OUT + r"\lens_L2O_W3.json", "wb").write(b)
json.loads(open(OUT + r"\lens_L2O_W3.json", encoding="utf-8").read())
print("written", len(b), hashlib.sha256(b).hexdigest(), D["summary"])
with open(W + r"\review_dump.txt", "wb") as h:
    for x in finds: h.write(("%s %s %s %s/%s\n NEW %s\n" % (x["id"], x["row_id"], x["field"], x["kind"], x["tier"], x["exact_correction"]["new"] if isinstance(x["exact_correction"]["new"], str) else [a for a, z in zip(x["exact_correction"]["new"], x["exact_correction"]["old"]) if a != z])).encode("utf-8"))
    for rr in D["rows_checked"]:
        for q in rr["checks"]: h.write(("%s | %s | %s\n" % (rr["row_id"], q["step"][:12], q["result"])).encode("utf-8"))
    for a in ans + er + un: h.write((json.dumps(a, ensure_ascii=False) + "\n").encode("utf-8"))
