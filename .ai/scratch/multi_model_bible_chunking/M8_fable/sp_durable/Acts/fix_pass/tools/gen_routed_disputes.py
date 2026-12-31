"""Build Acts/fable_end_review/routed_items.disputes.v1.jsonl: the two wording items the coordinating session routed in its answer to
questions_for_orchestrator/Acts_2026-12-22T0918Z_confirm_cost_and_five_rulings.md (items 3 and 4). The 27:8 sign words are copied from
the sign check's own output file, never retyped.
usage (from sp_durable): gen_routed_disputes.py SIGN_OUTPUT.txt RULING_UTC OUT.jsonl"""
import json, sys
sys.stdout.reconfigure(encoding="utf-8")
sp, when, op = sys.argv[1:4]
L = open(sp, encoding="utf-8").read().splitlines()
head = [x for x in L if x.startswith("file ")]; v = [x for x in L if x.startswith("27:8 ")]
assert len(head) == 1 and len(v) == 1 and "signed 3:" in v[0], (head, v)
words = v[0].split("signed 3: ", 1)[1]
Q = "questions_for_orchestrator/Acts_2026-12-22T0918Z_confirm_cost_and_five_rulings.md"
I = [
    {"id": "Acts-DISPUTES-I142", "book": "Acts", "kind": "wording", "decision_ids": ["M8-Acts-142"], "verse": "27:8", "field": "device_notes",
     "what": f"Wording item, routed by the coordinating session's answer (received {when}) to {Q}, item 3: in M8-Acts-142 device_notes the sentence that SBLGNT's critical signs fall in four verses of this stretch quotes the marked words at 27:2, 27:3 and 27:6 but names 27:8 only as (the town of Lasea), without its marked words. A script found SBLGNT signs at 27:8, so the statement is true but unquoted.",
     "check": {"script": "sp_durable/Acts/fix_pass/tools/sign_tokens.py 27:2 27:3 27:6 27:8", "words_file": head[0], "result_27_8": v[0], "signed_words_27_8": words}},
    {"id": "Acts-DISPUTES-I120", "book": "Acts", "kind": "wording", "decision_ids": ["M8-Acts-120", "M8-Acts-121"], "verse": "21:39/21:40", "field": "story",
     "what": f"Wording item, routed by the coordinating session's answer (received {when}) to {Q}, item 4: the stories of M8-Acts-120 and M8-Acts-121 give the judge's ruling and its reasons but omit that the judge's own first division did not cut at 21:39/21:40 and marked the place unsure. The judge's position in each entry, copied by script, records it; no follow-up writer sitting was run, by that ruling."},
]
with open(op, "x", encoding="utf-8", newline="\n") as fh:
    for it in I: fh.write(json.dumps(it, ensure_ascii=False) + "\n")
print("items", len(I), "27:8 words", words)
