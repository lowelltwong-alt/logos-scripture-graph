import hashlib, json
OUT = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_close\rev_close_MERGED_B5" + "\\"
SIX = ["postcheck.json", "final_check.json", "items_20_23.json", "named_questions.json", "lane_meta.json", "final_message.md"]


def put(rel, obj):
    b = (json.dumps(obj, ensure_ascii=False, indent=1) + "\n").encode("utf-8")
    open(OUT + rel, "wb").write(b)
    return b


put("work\\progress.json", {
    "attempt_id": "rev_merged_close_lane_b_a5", "execution_id": "rev_merged_close_lane_b_a5#e1",
    "status": "stopped_at_hard_stop_model_identity", "accepted": False,
    "finished": ["brief sha256 verified and brief read whole", "contract sha256 verified and read",
                 "six a4 files hashed against their pins and searched for model ids"],
    "next_cursor": "none of the A5 steps was started; a lane on the LANE-MODEL id starts at A5 step 1"})

deliv = []
for rel in ["work\\progress.json", "work\\a4_model_fields.py", "work\\write_result.py"]:
    b = open(OUT + rel, "rb").read()
    deliv.append({"name": rel.replace("\\", "/"), "sha256": hashlib.sha256(b).hexdigest(), "bytes": len(b)})

res = {
    "attempt_id": "rev_merged_close_lane_b_a5",
    "execution_id": "rev_merged_close_lane_b_a5#e1",
    "verdict": "not_delivered_hard_stop",
    "deliverables": deliv,
    "verification": [
        {"claim": "HARD STOP (brief, J0 and the last hard stop): this lane is not known to run on its LANE-MODEL id.",
         "how": "The brief's LANE-MODEL line says claude-opus-5-5. The environment text given to this session says 'You are powered by the model claude-opus-5-6.' J0 orders: if you know you are a different model, or cannot tell, write what you know and treat it as the last hard stop; hard stops are escalated 'rather than write a verdict'.",
         "result": "Stopped. No verdict on item 21 or on the close was written.", "tier": "EXTRACTED"},
        {"claim": "Model this lane ran on",
         "how": "Read from the environment text only; no independent measure is open to this lane.",
         "result": "claude-opus-5-6 as reported by the environment. The brief asks for claude-opus-5-5 to be named here; it is not named as this lane's model, because that would be untrue on what the lane knows.", "tier": "REPORTED"},
        {"claim": "The six a4 files cannot be copied unchanged by this lane without a false model statement.",
         "how": "work/a4_model_fields.py: hashed all six against the pins and searched them for model ids.",
         "result": "All six digests match. final_check.json $.model and lane_meta.json $.model are claude-opus-5-5, and lane_meta.json $.shared_reader_statement says 'this lane, on claude-opus-5-5'. claude-opus-5-6 occurs in none of the six. A5 step 3 allows no change to the model fields, only to item 21, what follows from it, and the ids.", "tier": "MEASURED"},
        {"claim": "Brief and contract are the pinned bytes.", "how": "sha256sum on both exact paths.",
         "result": "Both match the launch message's digests; brief read whole (521 lines).", "tier": "MEASURED"},
        {"claim": "The six close files of a5 do not come from this run.", "how": "This run issued no write to any of these names: " + ", ".join(SIX) + ".",
         "result": "Not written. The verdict word above is outside the brief's two allowed words on purpose: neither 'delivered' nor 'delivered_with_gaps' is true.", "tier": "EXTRACTED"},
        {"note": "e19_selfreport",
         "text": "Ran no listing, no glob, no recursive search and no existence check. Opened only the brief, the continuation contract and the six a4 files, each by exact path. Read no receipts file, no transcript, no other lane's file; ran no git. Wrote only under OUT (work/tmp created as the brief orders)."}
    ],
    "unresolved_uncertainty": [
        "Item 21 was not graded and its three tool runs were not made: whether gen_method_v11.py --check and check_method_record.py pass on the changed input is unknown from this run.",
        "Whether this launch was meant to run on claude-opus-5-5 and was routed elsewhere, or the pair's model was meant to change, cannot be told from here.",
        "What would clear the stop: either launch a5 again on claude-opus-5-5, or have whoever holds that authority change lane B's model on the record (the brief's LANE-MODEL line, the carrier that names lane B's model, and the A5 rule on which fields may differ) and issue a new brief. This lane does not choose between them.",
        "Not a finding: a4 recorded claude-opus-5-5 as its model. This lane has no evidence for or against that record."
    ]
}
b = put("MERGED_B5_result.json", res)
print(b.decode("utf-8"))
print("RESULT_SHA256", hashlib.sha256(b).hexdigest(), len(b))
