import json, sys, os, hashlib, collections
O = sys.argv[1]
SP = "C:/wt/logos-t423-m8-fable/.ai/scratch/multi_model_bible_chunking/M8_fable/sp_durable/"
P = SP + "Rom/review/rejudge/tf8/packets/"
want = [
 (SP+"Rom/review/BRIEF_TF8.md","bfd71f29"),
 (SP+"campaign/REVIEWER_CONTINUATION_CONTRACT.v1.md","4577a873"),
 (P+"TF8_A_witness.md","b9a303ae"),(P+"TF8_A_rows.md","6eb76be2"),
 (P+"TF8_B_witness.md","124d6c86"),(P+"TF8_B_records_01.md","0c95500e"),
 (P+"TF8_C_witness.md","b21575a9"),(P+"TF8_C_records_02.md","efc91d1f"),
 (P+"TF8_D_witness.md","cc704672"),(P+"TF8_D_records_03.md","b142c7a1"),
 (P+"TF8_E_witness.md","788e4a21"),(P+"TF8_E_records_04.md","b40a646d"),
 (P+"TF8_F_witness.md","60fd8d5f"),(P+"TF8_F_records_05.md","dce11271")]
inputs = []
for path, pre in want:
    h = hashlib.sha256(open(path, "rb").read()).hexdigest()
    inputs.append({"file": path, "sha256": h, "matched": h.startswith(pre)})
changes, review = [], []
for part in "ABCDEF":
    d = json.load(open(os.path.join(O, "part_%s.json" % part), encoding="utf-8"))
    changes += d["changes"]
    n = d.get("for_the_end_review") or []
    review += n if isinstance(n, list) else [n]
order = ["R1", "R2"] + ["C%03d" % i for i in range(1, 100)]
by = {x["c"]: x for x in changes}
assert len(changes) == 101 and set(by) == set(order)
changes = [by[c] for c in order]
fix = {
 "C035": ("'The main rival' is unqualified; this record's rival and story give 5:12-17.", "Write 'The main rival for 5:9-5:11'."),
 "C045": ("'it opens with thus' now follows the 6:12 clause, so 'it' reads as 6:12; 6:11 is the verse that opens so.", "Replace 'it' with '6:11'."),
 "C057": ("The rejection of 'Rival (a)' goes further than the finding, contradicts still_open, tags a reading MEASURED, and '(a)' is undefined.", "Drop the sentence, or say the reasons give nothing that defeats 8:31-39 and the question is open (ROM-FE-LATE-16), with no MEASURED tag."),
 "C060": ("'Rejected because' has no subject and the field names no rival.", "Write 'The break at 9:24/9:25 is rejected because ...'."),
 "C075": ("A space is lost: '2026-12-22.Whether'.", "Add the space."),
 "C077": ("'None of the positions concerns its edges' is false: 11:10/11:11 is an edge of 11:5-10 and the same view opens at 11:11; an editor's note also sits inside the writer's view.", "Say 'none of the positions discusses 11:5-10 itself', outside the writer's view or marked as a note.")}
defects = []
for x in changes:
    c = x["c"]
    if x["verdict"] == "refute":
        defects.append({"c": c, "what_is_wrong": fix[c][0], "evidence": x["evidence"], "smallest_repair": fix[c][1]})
    elif x["verdict"] == "unsettled":
        defects.append({"c": c, "what_is_wrong": "unsettled: could not be checked from the papers", "evidence": x["evidence"], "smallest_repair": "none proposed; supply the missing paper named in evidence"})
out = {"attempt": "rom_kr_rows_confirm_a1", "execution": "rom_kr_rows_confirm_a1#e1", "reviewer": "claude-sonnet-5-6",
       "inputs_verified": inputs, "changes": changes, "defects": defects,
       "for_the_end_review": review, "not_read_whole": []}
json.dump(out, open(os.path.join(O, "confirm_tf8.json"), "w", encoding="utf-8", newline="\n"), ensure_ascii=False, indent=1)
print(collections.Counter(x["verdict"] for x in changes), all(i["matched"] for i in inputs))
print([x["c"] for x in changes if x["verdict"]=="unsettled"])
print([x["c"] for x in changes if x["verdict"]=="refute"])
