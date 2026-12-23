import json, sys, hashlib
OUT = r"C:\Users\lowel\AppData\Local\Temp\claude\s\811667503927\scratchpad\mark_rv\find_F1"
IDX = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Mark\decision_trail\index\decision_index_Mark.v1.jsonl"
CMD = 'python -B SP\\campaign\\decision_index\\show_decision.py --index SP\\Mark\\decision_trail\\index\\decision_index_Mark.v1.jsonl '
steps = [
 ("Read SP\\campaign\\decision_index\\README.md (whole)", "How the index is asked: --hardest N --book X lists the hardest, --unit shows one page, --trail every step. It says Mark is not in the main index (it has its own file). Hardness ranks lowest confidence first."),
 (CMD + "--hardest 5 --book Mark", "Five hardest in Mark. Rank 1 is W4-006 (Mark 6:30-6:30), the only one with confidence 'low'; the next four are 'medium_low' (13:3-4, 13:1-2, 4:10-12, 14:51-52)."),
 (CMD + "--unit W4-006", "One-page story for 6:30: decided but something still open; writer's reason, rival seam 6:29/6:30 and why it lost; who decided (two readers, writer was claude-opus-5-5); what would change it: no separate record."),
 (CMD + "--unit W4-006 --trail", "Four recorded steps: two readers (claude-fable-5-2, claude-sonnet-5-5) each agreed 'keep'; a merged step; the disputes record with ruling, escalation ('Not sent to a judge'), still_open ('For the end review'), would_change_it UNAVAILABLE."),
]
quotes = [
 "Whether 6:30 belongs with what precedes or opens the story of the lonely place at 6:31. For the end review.",
 "The rival is not taken because the report completes the sending of 6:7-13, which would otherwise stay open",
 "Confidence is held low because the pronoun addressed at 6:31 finds its group in 6:30, so the far edge is weaker by grammar than the near one (INFERRED).",
 "keep 6:30 as the writer divided it, confidence low",
 "Not sent to a judge: Lowell's order sends a boundary to Fable only when the two readers disagree on it, and after reading the reasons both kept this one.",
 "The rival seam 6:29/6:30 would make this verse the head of the deserted-place story",
]
# check quotes against index strings
strs = []
def walk(o):
    if isinstance(o, str): strs.append(o)
    elif isinstance(o, dict):
        for v in o.values(): walk(v)
    elif isinstance(o, list):
        for v in o: walk(v)
with open(IDX, encoding="utf-8") as f:
    for line in f:
        if line.strip(): walk(json.loads(line))
bad = [q for q in quotes if not any(q in s for s in strs)]
print("quotes missing:", bad)
d = {"schema": "m8_find_test.v1", "book": "Mark", "lane": "F1", "attempt_id": "mark_find_F1_a1", "reviewer_model": "claude-sonnet-5-5",
 "index_sha256": "d66d789f9a40405a122e36f8451c60d705648ac134816b56622840ecf1e4864b",
 "rows_sha256": "4464980a9ae3d984f9157cdb17241e9232332b8c7e9d2cc55a191b02056aa540",
 "disputes_sha256": "6983e29e7fe1009689cc750081b8edb7448b29eb89998e0c0c091b7f9e72f4de",
 "steps": [{"n": i+1, "command": c, "told_me": t} for i, (c, t) in enumerate(steps)],
 "answer_decision_id": "W4-006", "span": "Mark.6.30-Mark.6.30",
 "answer": "The least sure place is the one-verse passage Mark 6:30 (W4-006), the only passage graded confidence low (all others are medium_low or better). At stake was whether 6:30, where the apostles return and report, ends the earlier story of the sending (6:7-13) or opens the next story of the deserted place (6:31). The other way was the seam 6:29/6:30, making 6:30 the head of the deserted-place story, supported by the pronoun addressed at 6:31 finding its group in 6:30, the Byzantine-text pilcrow at 6:30, and the gathering verb that stands at or near the head of a scene in four other places. The writer kept 6:30 as its own passage attached to the sending because the report completes the sending of 6:7-13 and the call to a deserted place at 6:31 starts a movement the report does not foresee; joining 6:30 to 6:21-29 was also refused because the apostles are absent from the story of John's death. Both blind readers could go either way and both called low confidence honest, then agreed to keep it, and a one-verse bridge is allowed by the book's plan.",
 "who_decided": "The writer (claude-opus-5-5) divided it; the two readers claude-fable-5-2 and claude-sonnet-5-5, each on its own, kept it. The disputes record says it was not sent to a judge (no boss ruling); the plain-words reason was written by the coordinating session (claude-opus-5-5).",
 "still_open": "Whether 6:30 belongs with what precedes or opens the story of the lonely place at 6:31; a question about it goes to the end-of-campaign review. What would change it is UNAVAILABLE.",
 "quotes": quotes,
 "could_not_find": ["What would change the decision: the index records it as UNAVAILABLE for this passage.", "Any ruling by a boss or judge: none is recorded, and the entry says it was not sent to one.", "The text of the end-review question itself (it points to a file outside the index, not opened).", "Steps for writer_first_version, cross_check, author_response, escalation, change, final_check, open_items, later_audit: the trail reports no separate step."],
 "hard_to_follow": ["The story says both readers 'drew the break before the verse', while the trail says each 'first saw no break at one of its edges' and 'could go either way'; these read as different.", "The story says 6:31 'doesn't name the people it speaks to' as evidence for the rival; the writer's reason says the pronoun at 6:31 finds its group in 6:30, so it is hard to see which way this evidence cuts at first reading.", "Several trail fields are cut off with '[N more characters in the record]' and the ruling text shown in the trail is itself truncated mid-word.", "'Who decided' names the two readers and the writer, though readers only agreed to keep; there is no separate decider, and the 'decision' text was written afterwards by the coordinating session.", "Hardness ranking puts 13:3-4 (objections and language signals) below 6:30 only because of the confidence word; a newcomer may not see that this is the rule."]}
if bad: sys.exit(1)
p = OUT + "\\find_test_F1.json"
with open(p, "w", encoding="utf-8", newline="\n") as f:
    f.write(json.dumps(d, ensure_ascii=False, indent=1) + "\n")
print(hashlib.sha256(open(p, "rb").read()).hexdigest())
