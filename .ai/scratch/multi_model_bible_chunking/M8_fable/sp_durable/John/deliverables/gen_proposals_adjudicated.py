#!/usr/bin/env python3
"""Join John's five method-change proposals to their adjudications (close-gate item 23).

Port of 1Cor/deliverables/gen_proposals_adjudicated.py. Reads the proposer's candidate file and the adjudicator's record,
both landed and both pinned here by sha256, and writes method_change_proposals.John.adjudicated.jsonl beside this tool:
each proposal row unchanged except that `adjudication` is filled from the adjudicator's record and `landed_in_version`
names the method version that carries an adopted text. The proposer's bytes and the adjudicator's bytes are not modified.

John's record differs in form from 1 Corinthians': the execution id is in `adjudicator`, the model note is inside `model`,
and the record carries its own `adopted_text_differs` (TRANSCRIBED here as `adopted_text_differs_note`); the boolean
`adopted_text_differs_from_proposal` is still measured here against the proposal's `change`.

Usage: gen_proposals_adjudicated.py [--check]
"""
import hashlib
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
BOOK = HERE.parent
CAND = BOOK / "close" / "landed" / "D3_e1" / "method_change_proposals.John.candidate.jsonl"
CAND_SHA = "2d5a6140d87eef51fc64e61831ac42ad6c95a9bdc30f878dd553046bbb866b05"
ADJ = BOOK / "close" / "landed" / "D5_e1" / "method_change_adjudications.John.v1.json"
ADJ_SHA = "fd569b4425611273a520edefacd8212a8074d44920b529b6022fbbf158d4eb14"
OUT = HERE / "method_change_proposals.John.adjudicated.jsonl"
VERSION = "v9"
# the time the D5 landing receipt was recorded (receipts file, execution john_close_adjudicator_a1#e1)
LANDED_AT = "2026-12-08T03:23:50Z"


def sha(b):
    return hashlib.sha256(b).hexdigest()


def build():
    cb, ab = CAND.read_bytes(), ADJ.read_bytes()
    if sha(cb) != CAND_SHA or sha(ab) != ADJ_SHA:
        sys.exit("FAIL: an input is not the bytes this tool pins")
    d = json.loads(ab.decode("utf-8"))
    adj = {a["proposal_id"]: a for a in d["adjudications"]}
    rows = [json.loads(ln) for ln in cb.decode("utf-8").splitlines() if ln.strip()]
    if [r["proposal_id"] for r in rows] != list(adj) or len(rows) != d["rates"]["proposed"]:
        sys.exit("FAIL: the proposals and the adjudications do not pair one to one in order")
    out = []
    for r in rows:
        if r["adjudication"] is not None or r["landed_in_version"] is not None:
            sys.exit("FAIL: %s was not unadjudicated in the candidate file" % r["proposal_id"])
        a = adj[r["proposal_id"]]
        r["adjudication"] = {
            "verdict": a["verdict"], "rating": a["rating"], "by": d["adjudicator"], "at": LANDED_AT,
            "at_is": "the time the landing receipt was recorded; the adjudicator's record carries no time",
            "reasons": a["reasons"], "admissible": a["admissible"],
            "adopted_text_differs_from_proposal": a["adopted_text"].strip() != r["change"].strip(),
            "adopted_text_differs_note": a.get("adopted_text_differs"),
            "target_section_as_adopted": a["target_section"] if a["verdict"] == "ADOPT" else None,
            "defer_waits_on": a["defer_waits_on"],
            "model": d["model"], "grader_fallback": "OW-25",
            "record": "sp_durable/John/close/landed/D5_e1/method_change_adjudications.John.v1.json",
            "record_sha256": ADJ_SHA,
        }
        r["landed_in_version"] = VERSION if a["verdict"] == "ADOPT" else None
        out.append(json.dumps(r, ensure_ascii=False))
    return ("\n".join(out) + "\n").encode("utf-8")


def main():
    data = build()
    if "--check" in sys.argv:
        ok = OUT.is_file() and sha(OUT.read_bytes()) == sha(data)
        print("%s %s: %s" % (OUT.name, sha(data)[:16], "MATCH" if ok else "DIFFER"))
        sys.exit(0 if ok else 1)
    if OUT.is_file() and sha(OUT.read_bytes()) != sha(data):
        sys.exit("REFUSED: %s exists with other bytes" % OUT.name)
    OUT.write_bytes(data)
    print("%s sha256 %s rows %d" % (OUT.name, sha(data), data.count(b"\n")))


if __name__ == "__main__":
    main()
