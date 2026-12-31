import json, subprocess, hashlib, os, sys
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
IDX = SP + r"\Rom\decision_trail\index\decision_index_Rom.v1.jsonl"
OUT = r"C:\Users\lowel\AppData\Local\Temp\claude\s\765481833964\scratchpad\rom_close\rom_close_DTF2"
tool = SP + r"\campaign\decision_index\show_decision.py"
r = subprocess.run([sys.executable, "-B", tool, "--index", IDX, "--unit", "W7-005"], capture_output=True, text=True, encoding="utf-8")
text = r.stdout
quotes = [
 "Romans 12:9-21 is a string of short sayings with almost no joining words, so any break inside it is hard to prove.",
 "a reader who finds the hostility theme a stronger signal than the \"evil\" frame would join 12:14-21.",
 "one Greek word for \"evil\" stands in 12:17 and again in 12:21, and nowhere else in these thirteen verses",
 "The boss corrected the false statement and kept both breaks.",
 "No boundary moved: 12:9-13, 12:14-16 and 12:17-21 stand",
 "Rejected: 12:14-12:21 as one row of 8 verses",
 "Both readings are close (INFERRED); this row is held at low and the seam goes to review (INFERRED).",
 "Sent to the end review, no answer yet: ROM-FE-LATE-08",
 "WHAT WOULD CHANGE IT: no separate record.",
 "Decided. The record names no question about this boundary that was sent on; only the items below still wait.",
]
checks = [{"quote": q, "stands_in_tool_output": q in text} for q in quotes]
def sha(p):
    return hashlib.sha256(open(p, "rb").read()).hexdigest()
idx_sha = sha(IDX)
steps = [
 {"n": 1, "command": "python -B show_decision.py --index <Rom index> --hardest 5 --book Rom",
  "told_me": "Ranked list; #1 is W7-005 (Rom.12.14-Rom.12.16), confidence low, a question sent on and not ruled on, score 8.333, signals confidence, boundary_contested, objections, escalated, language, left_open. #2 W6-010 (11.22-24) is also low, score 6.911. #3-5 are medium_low (W1-008, W4-009, W1-009)."},
 {"n": 2, "command": "python -B show_decision.py --index <Rom index> --unit W7-005",
  "told_me": "One-page story: 12:9-21 cut at 12:14 and 12:17; middle piece least certain; rival is one passage 12:14-21; boss kept both breaks because the Greek word for evil stands at 12:17 and 12:21 only; decided by claude-fable-5-2 as class ruling; still open: low grade, and wording item ROM-FE-LATE-08 sent to end review."},
 {"n": 3, "command": "scripted re-run of step 2 inside build.py, to check each quote stands in the tool output",
  "told_me": "All quotes checked; see quotes_check in this file (script result)."},
]
find = {
 "model": "claude-sonnet-5-5",
 "index_sha256": idx_sha,
 "steps": steps,
 "answer_decision_id": "W7-005",
 "span": "Rom.12.14-Rom.12.16",
 "answer": "The least sure place is passage W7-005, Romans 12:14-16, graded low; the index ranks it number 1 of the hardest. It sits in 12:9-21, a run of short sayings with almost no joining words, which the writer cut at 12:14 and 12:17. The other way was no break at 12:16/12:17, giving one passage of 12:14-21 read as a single series on answering hostility, since the hostility theme opens at 12:14 and returns at 12:17. One reviewer pushed for that reading. It lost because one Greek word for evil stands at 12:17 and again at 12:21 and nowhere else in the 12:9-21 stretch, so it frames 12:17-21; the class ruling required a measured text signal for a seam in this stretch. The writer still says both readings are close.",
 "who_decided": "The judges named in the reason, claude-fable-5-2 (a class ruling on seams in 12:9-21 and the boss ruling), after the writer lane (claude-opus-5-5) proposed the cut and reviewers objected. The index says 'No boundary moved'; the boss corrected one false statement about Greek verb forms and kept both breaks.",
 "still_open": "The low grade stays as the mark of doubt: a reader who weights the hostility theme over the evil frame would join 12:14-21. Wording item ROM-FE-LATE-08 (rp:Rom.12.15 printed twice for one quotation) is sent to the end review with no answer yet. The passage is also listed in the low-confidence register, specialist-review queue and risk feed.",
 "quotes": quotes,
 "quotes_check": checks,
 "could_not_find": ["Names of the individual reviewers and which lane or model each was, beyond 'one reviewer'/'the other reviewer'.", "Any separate record under WHAT WOULD CHANGE IT (index says none).", "The 23 trail steps were not read (--trail not used), so the step-by-step history and the writer's full reason are not seen.", "The date of the boss decision itself; only the story's 2026-12-14 correction date is shown."],
 "hard_to_follow": ["The page says 'Decided' and 'no question about this boundary was sent on', yet the ranking list shows sent-on = yes and the page lists ROM-FE-LATE-08 as sent to the end review. These are reconciled only by reading the item as wording about a duplicate reference, not the boundary.", "'WHO DECIDED' names 'the judges named in the reason' but the reason names one model, claude-fable-5-2, as the class ruling; the boss is not named separately. 'As ordered' is unexplained.", "Heads-up that 'the other reviewer' and 'the writer had said something untrue about the Greek verb forms' is not explained further on the page.", "The glossary explains mainly Revelation terms (parents, W-parts, PB, L1/L2); for Romans, W7, 'class ruling' and 'section 8 rule 3' have no glossary entry.", "The step number in 'step 20/21/22/23' refers to the trail, which is not shown without --trail.", "Some quoted text in the story shows the 'evil' stem 'in both witnesses' without saying which witnesses; the glossary gives RP and SBLGNT but the page does not."],
 "verdict": "found",
}
fp = OUT + r"\find_test_DTF2.json"
with open(fp, "w", encoding="utf-8", newline="\n") as f:
    f.write(json.dumps(find, ensure_ascii=False, indent=1) + "\n")
with open(OUT + r"\work\progress.json", "w", encoding="utf-8", newline="\n") as f:
    f.write(json.dumps({"finished": ["steps 1-3", "find_test_DTF2.json"], "cursor": "write DTF2_result.json"}) + "\n")
print(all(c["stands_in_tool_output"] for c in checks), [c["stands_in_tool_output"] for c in checks], sha(fp), os.path.getsize(fp), idx_sha)
