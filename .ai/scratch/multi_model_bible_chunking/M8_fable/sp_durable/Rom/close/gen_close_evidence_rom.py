#!/usr/bin/env python3
"""Close evidence of Romans: one value for each gate item due at the close act (1, 14, 16, 18, 19, 25).

Items 1, 14 and 25 are joined from files: the support sample, the byte-fix records with TF4, and the two merged lanes' named_questions.json
as landed. Items 16, 18 and 19 are the orchestrator's: it writes them in Rom/close/close_evidence_inputs.v1.json as {"16": {"what": text,
"files": [paths under the M8 root]}, ...}; this tool measures the digests. Anything absent is PENDING with the step that fills it, and --write
refuses while anything is PENDING. usage: python -B gen_close_evidence_rom.py --draft | --write | --check
WRITE SITE: Rom/close/close_evidence.v1.json
"""
import hashlib
import json
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.stdout.reconfigure(encoding="utf-8")
BK = Path(__file__).resolve().parents[1]
SP = BK.parent
M8 = SP.parent
OUT = BK / "close" / "close_evidence.v1.json"


def ref(rel, root=SP):
    return {"path": rel, "sha256": hashlib.sha256((root / rel).read_bytes()).hexdigest()}


def build():
    wait, vals = [], {}
    corpus = ref("Rom/rows_v1_final.jsonl")["sha256"]
    lanes = []
    try:
        man = json.loads((BK / "merged_close" / "landing_manifest.v1.json").read_text(encoding="utf-8"))
        for k, v in sorted(man["lanes"].items()):
            lanes.append({"lane": k, **ref("Rom/merged_close/" + v["files"]["named_questions.json"]["durable"])})
    except FileNotFoundError:
        wait.append({"items": [1, 14, 25], "needs": "Rom/merged_close/landing_manifest.v1.json", "filled_at_step": 5})
    sample = ref("Rom/close/support_sample.v1.json")
    if json.loads((SP / sample["path"]).read_text(encoding="utf-8"))["corpus"]["sha256"] != corpus:
        raise SystemExit("REFUSED: the support sample is not of this corpus")
    fixes = [ref("Rom/review/byte_fix/" + n) for n in ("W1_fix.json", "W2_fix.json", "W3_fix.json", "W4_fix.v2.json", "W7_fix.json", "W8_fix.json", "OT_SOURCE_fix.json", "OT_SOURCE_fix2.json", "CORR_BATCH_2026-12-22_fix.json")] + [ref("Rom/review/owner_joins/owner_joins.v1.json"), ref("Rom/decision_trail/owner_decisions.v1.json"), ref("Rom/review/byte_fix/KR_ROWS_2026-12-26_fix.json")]
    vals["1"] = {"what": "every fifth row that lens L1 read and left without a defect; both merged lanes audited the sample on the corpus bytes (J1)",
                 "files": [sample] + lanes, "tier": "MEASURED (the sample and digests); REPORTED (the lanes' findings)"}
    vals["14"] = {"what": "each repair is bound to the bytes before and after it and to the confirming lane that is not its author; both merged lanes "
                          "read the repaired rows (J2). The three rows changed on Lowell's decision of 2026-12-22 (W5-009, W6-008, W6-009) are not part of this: no boss has ruled on them. Two record readers each, blind to each other, read them on 2026-12-23 (Rom/decision_trail/readers/). They named one false statement in W5-009 and one in W6-009. The one in W5-009 was corrected on 2026-12-26 and checked by one blind lane (Rom/review/byte_fix/KR_ROWS_2026-12-26_confirm.json). The one in W6-009 still stands in that row and is with the end review as ROM-FE-LATE-46 (Rom/fable_end_review/routed_items.v7.jsonl)", "files": fixes + [ref("Rom/phase0_landed/TF4/confirm_tf4.json"), ref("Rom/close/landed/TF5_e1/confirm_tf5.json"), ref("Rom/close/landed/TF6_e1/confirm_tf6.json"), ref("Rom/review/byte_fix/CORR_BATCH_2026-12-22_confirm.v2.json"), ref("Rom/review/rejudge/tf7/landed/confirm_tf7.json"), ref("Rom/review/byte_fix/KR_ROWS_2026-12-26_confirm.json")] + lanes,
                  "tier": "MEASURED (digests); REPORTED (the lanes' findings)"}
    vals["25"] = {"what": "two blind lenses read every part before the BOSS ruled; the repaired rows were read again by one confirming lane and by both "
                          "merged lanes. All are one provider's model family: one voice. The three rows changed on Lowell's decision of 2026-12-22 (W5-009, W6-008, W6-009) are not part of this: no boss has ruled on them. Two record readers each, blind to each other, read them on 2026-12-23 (Rom/decision_trail/readers/). They named one false statement in W5-009 and one in W6-009. The one in W5-009 was corrected on 2026-12-26 and checked by one blind lane (Rom/review/byte_fix/KR_ROWS_2026-12-26_confirm.json). The one in W6-009 still stands in that row and is with the end review as ROM-FE-LATE-46 (Rom/fable_end_review/routed_items.v7.jsonl)", "files": [ref("Rom/review/rom_boss_audit.v1.json")] + lanes,
                  "tier": "REPORTED"}
    try:
        own = json.loads((BK / "close" / "close_evidence_inputs.v1.json").read_text(encoding="utf-8"))
    except FileNotFoundError:
        own = {}
    for k, need in (("16", "the book-close status update"), ("18", "the playbook, learning-log and metrics entries"), ("19", "quality over budget")):
        if not (own.get(k) or {}).get("what"):
            wait.append({"items": [int(k)], "needs": need + ", in Rom/close/close_evidence_inputs.v1.json", "filled_at_step": 6})
            vals[k] = "PENDING"
        else:
            vals[k] = {"what": own[k]["what"], "files": [ref(x, M8) for x in own[k].get("files", [])], "tier": own[k].get("tier", "REPORTED")}
    return {"schema": "m8_close_evidence.v1", "book": "Rom", "corpus_sha256": corpus, "due_at_close_act": [1, 14, 16, 18, 19, 25],
            "values": {"item_" + k: v if v == "PENDING" else {"value": v["what"], "tier": v["tier"], "source": v["files"][0], "more_sources": v["files"][1:]} for k, v in vals.items()}}, wait


def main():
    if sys.argv[1:] not in (["--draft"], ["--write"], ["--check"]):
        raise SystemExit("usage: --draft | --write | --check")
    doc, wait = build()
    b = (json.dumps(doc, ensure_ascii=False, indent=1) + "\n").encode("utf-8")
    print(json.dumps({"sha256": hashlib.sha256(b).hexdigest(), "pending": wait}))
    if sys.argv[1] == "--draft":
        return 0
    if wait:
        raise SystemExit("REFUSED: %d inputs are PENDING" % len(wait))
    if sys.argv[1] == "--check":
        ok = OUT.read_bytes() == b
        print("MATCH" if ok else "MISMATCH")
        return 0 if ok else 1
    with open(OUT, "xb") as fh:
        fh.write(b)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
