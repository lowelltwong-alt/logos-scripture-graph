"""finalize.py: edit the last four phrases, or (with 'write') write the two deliverables, items.jsonl and cursor.json."""
import json, sys, hashlib
OUT = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_FIXUP_W3"; W = OUT + r"\work"
if sys.argv[1] == "edit":
    p = W + r"\build_w3.py"; s = open(p, encoding="utf-8").read()
    for a, b in [
        ("is the narrative verb with a new subject that the rule names, so the end", "is a narrative verb with a new subject in its sense, so the end"),
        ("opens no row in this part either (INFERRED)", "opens no row either (INFERRED)"),
        ("to open a row when the row before it has closed, as by", "to open a row when what stands ahead of it has closed, as by"),
        ("is heard, so the rule allows the seam, though it does not decide it (INFERRED)", "is heard, so the seam is open to this row under that rule, which permits it and does not decide it (INFERRED)"),
    ]:
        assert s.count(a) == 1, a
        s = s.replace(a, b)
    open(p, "w", encoding="utf-8", newline="\n").write(s); print("ok"); sys.exit()
sha = lambda p: hashlib.sha256(open(p, "rb").read()).hexdigest()
old = [json.loads(l) for l in open(W + r"\landed_copy.jsonl", encoding="utf-8")]
data = open(W + r"\new_rows.jsonl", "rb").read(); new = [json.loads(l) for l in data.decode("utf-8").splitlines()]
pc = json.load(open(W + r"\part_changes.json", encoding="utf-8"))["changes"]
m = new[0]; A, B = old[0], old[1]
ev = "build_w3.py builds the value and slices each quotation by word index from the witness files; check_fix_w3.py: 0 Greek runs off the bytes, 0 quotations off their cited verse, counts 73 Greek and 1 WEB; "
also = {"span": [], "boundary_rationale": ["FX-W3-03", "FX-W3-05"], "boundary_evidence_refs": ["FX-W3-03"], "strongest_rejected_alternative": ["FX-W3-03", "FX-W3-04", "FX-W3-05"], "literature_type_guess": [], "observed_substrate_signals": [], "device_notes": ["FX-W3-02", "FX-W3-05"]}
why = {"span": ("EXTRACTED", "check_tiling.py: 25 of 25 verses, GREEN; strategy_plan_Rev.json P11 is 4:1-4:11"),
 "boundary_rationale": ("INFERRED", ev + "measure_w3.py: no legein form in 4:9 ([] in both witnesses), one at word 28 of 4:10 in both; strategy lines 87 and 229 read"),
 "boundary_evidence_refs": ("INFERRED", ev + "each reading stands in an entry of its own at INFERRED, each quotation and device hit at EXTRACTED; measure_w3.py: family pairs at 4:9 ['DOXOLOGY'], 4:11 ['HYMN_AXIOS'], 5:1 ['VISION']"),
 "strongest_rejected_alternative": ("INFERRED", ev + "measure_w3.py: 12 named onset families, 0 pairs in 4:2-4:11; 4:9 not among the 67 verses_web; 5:8 no family pair; the adverb of 4:2 stands in both witnesses"),
 "literature_type_guess": ("INFERRED", "the two landed labels joined in one"),
 "observed_substrate_signals": ("EXTRACTED", "measure_w3.py: family pairs of 3:22, 4:1-4:11 and 5:1 from rev_device_inventory.json; 8 sign verses in pmarks_Rev.json; no RP pilcrow at 4:1-5:1"),
 "device_notes": ("INFERRED", ev + "measure_w3.py: full stops at word -1 in RP 4:1 and at word -3 in SBLGNT 4:1, the last five words alike without pointing, 0 signs in SBLGNT 4:1; cap_sweep member of the suite GREEN")}
ch = []
for f in also:
    assert m[f] != A[f]
    ch.append({"row_id": "W3-001", "merged_from": ["W3-001", "W3-002"], "field": f, "order": "FX-W3-01", "also_orders": also[f], "before": A[f], "before_W3-002": B[f], "after": m[f], "tier": why[f][0], "evidence": why[f][1]})
ch.append({"row_id": "W3-002", "field": "(whole row)", "order": "FX-W3-01", "before": "landed row W3-002, span Rev.4.9-Rev.4.11; its ordered fields stand above under before_W3-002", "after": "no row of its own: its verses stand in the merged row Rev.4.1-Rev.4.11", "tier": "EXTRACTED", "evidence": "check_tiling.py GREEN on 3 rows"})
for o, n in ((old[2], new[1]), (old[3], new[2])):
    assert o["span"] == n["span"]
    for f in ("decision_id", "chunk_index_in_book", "writer_decision_id"):
        ch.append({"row_id": o["decision_id"], "field": f, "order": "FX-W3-01", "before": o[f], "after": n[f], "tier": "EXTRACTED", "evidence": "BRIEF_W3.md output schema: numbered in span order; orchestrator's clarification of the numbering after the merge"})
ch += pc
idmap = [{"landed_ids": ["W3-001", "W3-002"], "new_id": "W3-001", "span": new[0]["span"]}, {"landed_ids": ["W3-003"], "new_id": "W3-002", "span": new[1]["span"]}, {"landed_ids": ["W3-004"], "new_id": "W3-003", "span": new[2]["span"]}]
open(OUT + r"\fixup_W3_rows.jsonl", "wb").write(data)
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Rev"
doc = {"attempt_id": "rev_review_fixup_w3_a1", "execution_id": "rev_review_fixup_w3_a1#e1", "book": "Rev", "part": "W3",
 "rows_file_sha256": sha(SP + r"\writer_landed\W3\W3_rows.jsonl"), "ruling_sha256": sha(SP + r"\review\landed\ruling_PB_W3.json"),
 "new_rows_sha256": hashlib.sha256(data).hexdigest(), "id_map": idmap, "changes": ch, "blocked": [],
 "checks": {
  "tiling": "check_tiling.py work/final_copy.jsonl --range Rev.4.1-Rev.5.14: GREEN, 25 of 25 verses, 3 decisions, rc 0",
  "part_validator": "_validate_writer_part_rev.py work/final_copy.jsonl --part W3: GREEN, 0 problems, 2 warnings (11 and 10 verses, above the guidance of three to nine); each is answered by the unit statement in that row's boundary_rationale",
  "suite": "@SUITE@", "greek": "check_fix_w3.py: 183 Greek quotations in the 3 rows (73, 72, 38), each a byte substring of the verse of Rev_rp.txt or Rev_sbl.txt it cites, 0 failures; 5 WEB quotations, 0 failures; the counts stated in each device_notes equal the measured counts",
  "diff": "check_fix_w3.py, rows matched by span: 0 changes outside the fields the orders name and the numbering; refs entries changed in the kept rows are 7, 8 and 11 of 5:1-5:10 and 7 of 5:11-5:14; each exact span of the orders is gone but the departure line, which FX-W3-07 keeps byte for byte",
  "confidence": "medium_low in each landed row and in each new row", "unordered_fields_equal": True}}
doc["checks"]["suite"] = sys.argv[2]
open(OUT + r"\fixup_W3_changes.json", "wb").write((json.dumps(doc, ensure_ascii=False, indent=1) + "\n").encode("utf-8"))
done = {"FX-W3-01": "merged row Rev.4.1-Rev.4.11; seam 4:8/4:9 weighed from both sides in strongest_rejected_alternative; §6 cited whole; cap disclosed; ids renumbered",
 "FX-W3-02": "two ends of the voice of 4:1 named with a signal each, neither chosen; pointing EXTRACTED per witness", "FX-W3-03": "quotations and device hits EXTRACTED, readings INFERRED in sentences and entries of their own",
 "FX-W3-04": "rival 4:1 alone rejected on the adverb both witnesses print; SBLGNT disclosure of 4:2 kept", "FX-W3-05": "no-straddle rule cited to §8 rule 1; cap stated as a disclosure only",
 "FX-W3-06": "refs entries 7, 8, 11 rewritten", "FX-W3-07": "line kept byte for byte, source sentence added", "FX-W3-08": "person label at INFERRED in its own sentence",
 "FX-W3-09": "quotations parted from readings; AMEN alone credited to the inventory", "FX-W3-10": "hymn rules weighed for the rival; 5:11 against 5:6 argued; cap sentence removed; seam kept"}
with open(W + r"\items.jsonl", "w", encoding="utf-8", newline="\n") as f:
    for k, v in done.items(): f.write(json.dumps({"order": k, "status": "carried_out", "record": v, "attempt_id": doc["attempt_id"], "execution_id": doc["execution_id"], "rows_file_sha256": doc["rows_file_sha256"], "ruling_sha256": doc["ruling_sha256"]}, ensure_ascii=False) + "\n")
open(W + r"\cursor.json", "w", encoding="utf-8", newline="\n").write(json.dumps({"next": "DONE", "saved": len(done)}))
print("rows", doc["new_rows_sha256"]); print("changes", sha(OUT + r"\fixup_W3_changes.json"), len(ch), "CR", open(OUT + r"\fixup_W3_changes.json", "rb").read().count(b"\r"))
