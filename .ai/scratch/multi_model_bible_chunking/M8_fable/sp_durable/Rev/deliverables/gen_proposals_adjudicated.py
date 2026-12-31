#!/usr/bin/env python3
"""Join Revelation's seven method-change proposals to their adjudications (close-gate item 23).

Port of Rom/deliverables/gen_proposals_adjudicated.py (itself a port of John's); Revelation's adjudicator is the Fable boss under OW-42. Reads the proposer's candidate file and the adjudicator's record,
both landed and both pinned here by sha256, and writes method_change_proposals.Rev.adjudicated.jsonl beside this tool:
each proposal row unchanged except that `adjudication` is filled from the adjudicator's record and `landed_in_version`
names the method version that carries an adopted text. It was written after the file was first joined by a scratch script;
--check proves that it makes the same bytes. The note on the difference is the record's own text.

Usage: gen_proposals_adjudicated.py [--check]
"""
import hashlib
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
BOOK = HERE.parent
CAND = BOOK / "close" / "landed" / "D3_e1" / "method_change_proposals.Rev.candidate.jsonl"
CAND_SHA = "f268fde38e235c517a66b5cf236f659b292b0d68c2498dd478bdf6f02a1575a4"
ADJ = BOOK / "close" / "landed" / "D5_e1" / "method_change_adjudications.Rev.v1.json"
ADJ_SHA = "6b951665d7c86936c1c8babba3e2b15b98132b74dd7da7fafca25ab54f25ebdb"
OUT = HERE / "method_change_proposals.Rev.adjudicated.jsonl"
VERSION = "v11"
KEYS = ["schema", "proposed_at", "generation", "book", "proposer", "adjudication", "landed_in_version", "proposal_id", "target_section", "change", "evidence_from_this_book", "blast_radius", "cost_to_adopt", "proposer_necessity_estimate"]  # the shared log's field order
# the time the D5 landing receipt was recorded (Rev/review/rev_review_attempt_receipts.jsonl, execution rev_close_adjudicator_a1#e1)
LANDED_AT = "2026-12-22T07:35:55Z"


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
        if r.get("adjudication") is not None or r.get("landed_in_version") is not None:
            sys.exit("FAIL: %s was not unadjudicated in the candidate file" % r["proposal_id"])
        a = adj[r["proposal_id"]]
        r["adjudication"] = {
            "verdict": a["verdict"], "rating": a["rating"], "by": "rev_close_adjudicator_a1#e1", "at": LANDED_AT,
            "at_is": "the time the landing receipt was recorded; the adjudicator's record carries no time",
            "reasons": a["reasons"], "admissible": a["admissible"],
            "adopted_text_differs_from_proposal": a["adopted_text"].strip() != r["change"].strip(),
            "adopted_text_differs_note": a["adopted_text_differs"],
            "pointer_text": a.get("pointer_text"),
            "target_section_as_adopted": a["target_section"] if a["verdict"] == "ADOPT" else None,
            "defer_waits_on": a["defer_waits_on"],
            "model": "claude-fable-5-2", "grader_fallback": None, "role": "the Fable boss under OW-42, which supersedes OW-25 for this book",
            "record": "sp_durable/Rev/close/landed/D5_e1/method_change_adjudications.Rev.v1.json",
            "record_sha256": ADJ_SHA,
        }
        r["landed_in_version"] = VERSION if a["verdict"] == "ADOPT" else None
        out.append(json.dumps({k: r[k] for k in KEYS}, ensure_ascii=False))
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
