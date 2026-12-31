#!/usr/bin/env python3
"""Close evidence of Revelation: one value for each gate item due at the close act (DUE_AT_CLOSE items 1, 14, 16, 18, 19, 25).

Ported 2026-12-22 by CK1 (rev_close_kit_build_ck1_a1#e1) from Rom/close/gen_close_evidence_rom.py, by reading. Every file named is
Revelation's own: the repairs are the two fix-up rounds (W3, W5), the late changes the whole-book rulings ordered
(close/reviewed_book_changes.v1.json) and the one blind confirmation of those changes (WBF and its follow-up).
Items 1, 14 and 25 are joined from files: the support sample, the repair and confirmation records, the BOSS record and the two merged
lanes' named_questions.json as landed. Items 16, 18 and 19 are the orchestrator's: it writes them in Rev/close/close_evidence_inputs.v1.json
as {"16": {"what": text, "files": [paths under the M8 root], "tier": text}, ...}; this tool measures the digests. Anything absent is
PENDING with the step of INSTALL_PLAN.md that fills it, and --write and --check refuse while anything is PENDING.
usage: python -B gen_close_evidence_rev.py --draft | --write | --check          WRITE SITE: Rev/close/close_evidence.v1.json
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
DUE = [1, 14, 16, 18, 19, 25]
REPAIRS = ["Rev/review/landed/fixup_W3_changes.json", "Rev/review/landed/fixup_W5_changes.json", "Rev/close/reviewed_book_changes.v1.json"]
CONFIRMS = ["Rev/review/coverage/confirm_WBF.json", "Rev/review/coverage/confirm_WBF_followup.json"]


def ref(rel, root=SP):
    return {"path": rel, "sha256": hashlib.sha256((root / rel).read_bytes()).hexdigest()}


def build():
    wait, vals = [], {}
    corpus = ref("Rev/rows_v1_final.jsonl")["sha256"]
    lanes = []
    try:
        man = json.loads((BK / "merged_close" / "landing_manifest.v1.json").read_text(encoding="utf-8"))
        for k, v in sorted(man["lanes"].items()):
            lanes.append({"lane": k, **ref("Rev/merged_close/" + v["files"]["named_questions.json"]["durable"])})
    except FileNotFoundError:
        wait.append({"items": [1, 14, 25], "needs": "Rev/merged_close/landing_manifest.v1.json", "filled_at_step": 12})
    try:
        sample = ref("Rev/close/support_sample.v1.json")
        sdoc = json.loads((SP / sample["path"]).read_text(encoding="utf-8"))
        if sdoc["corpus"]["sha256"] != corpus:
            raise SystemExit("REFUSED: the support sample is not of this corpus")
    except FileNotFoundError:
        sample, sdoc = None, {}
        wait.append({"items": [1], "needs": "Rev/close/support_sample.v1.json", "filled_at_step": 9})
    if sample:
        vals["1"] = {"what": ("every fifth row of the %d final rows that both first lenses (L1 on claude-opus-5-5, L1F on claude-fable-5-2) "
                              "read and left without a defect: %d rows; both merged lanes audit the sample on the corpus bytes (J1)")
                     % (sdoc["frame_size"], sdoc["sample_size"]),
                     "files": [sample] + lanes, "tier": "MEASURED (the sample and digests); REPORTED (the lanes' findings)"}
    vals["14"] = {"what": ("each repair is bound to the bytes before and after it: the fix-up rounds of W3 and W5 record their rows' digests "
                           "and the ruling they carried out; the late changes the whole-book rulings ordered are joined once with each old "
                           "value's digest; the one blind confirmation (WBF), which is not their author, refuted one change on its first "
                           "round and confirmed the corrected set on its follow-up; both merged lanes read the repaired rows (J2)"),
                  "files": [ref(x) for x in REPAIRS + CONFIRMS] + lanes, "tier": "MEASURED (digests); REPORTED (the lanes' findings)"}
    vals["25"] = {"what": ("two blind first lenses, L1 on claude-opus-5-5 and L1F on claude-fable-5-2, read every part before the part "
                           "rulings; the late changes were read again by the one blind confirmation and by both merged lanes, lane A on "
                           "claude-fable-5-2 and lane B on claude-opus-5-5 (OW-44). All are one provider's model family: decorrelated, "
                           "never cross-provider evidence"), "files": [ref("Rev/review/rev_boss_audit.v1.json")] + lanes, "tier": "REPORTED"}
    try:
        own = json.loads((BK / "close" / "close_evidence_inputs.v1.json").read_text(encoding="utf-8"))
    except FileNotFoundError:
        own = {}
    for k, need in (("16", "the book-close status update"), ("18", "the playbook, learning-log and metrics entries"), ("19", "quality over budget")):
        if not (own.get(k) or {}).get("what"):
            wait.append({"items": [int(k)], "needs": need + ", in Rev/close/close_evidence_inputs.v1.json", "filled_at_step": 14})
            vals[k] = "PENDING"
        else:
            vals[k] = {"what": own[k]["what"], "files": [ref(x, M8) for x in own[k].get("files", [])], "tier": own[k].get("tier", "REPORTED")}
    for k in ("1",):
        vals.setdefault(k, "PENDING")
    return {"schema": "m8_close_evidence.v1", "book": "Rev", "corpus_sha256": corpus, "due_at_close_act": DUE,
            "values": {"item_" + k: v if v == "PENDING" else {"value": v["what"], "tier": v["tier"], "source": v["files"][0],
                                                              "more_sources": v["files"][1:]} for k, v in sorted(vals.items(), key=lambda kv: int(kv[0]))}}, wait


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
