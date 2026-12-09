#!/usr/bin/env python3
"""Transcribe the conditions of the John boss audit from the controlling rulings; nothing is reworded.

Ported 2026-12-08 from 1Cor/review/boss/boss_1cor.py. John's rulings r1-r3 name no `gate.boss_conditions`. Their
standing conditions are the `gate.s2_conditions` (r3 words them as the conditions of the next fresh check, S4). PICKS
names each one taken, in ruling order; the rest are left out for a stated reason, and a pick's slot number is its place
in the ruling's list. The picks are the orchestrator's selection, recorded as such; the text is TRANSCRIBED. Each
READ_WITH note is the orchestrator's reading of a phrase the later fix-ups made ambiguous, INFERRED, and is open to the
boss to refute.

usage: boss_john.py [--check]     --check rebuilds in memory and prints MATCH or DIFFERS
"""
import hashlib
import json
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
HERE = Path(__file__).resolve().parent
REVIEW = HERE.parent
OUT = HERE / "boss_conditions_effective.v1.json"
PICKS = (("r1", 1), ("r1", 2), ("r1", 5), ("r1", 6), ("r1", 7),
         ("r3", 4), ("r3", 5), ("r3", 8), ("r3", 9), ("r3", 10))
LEFT_OUT = {
    "r1 slots 3, 4, 8": "re-worded by r3 slots 5 and 9; slot 3's diff clause binds FIXUP-1 only",
    "r1 slots 9-13; r2 slots (b), (g), (j); r3 slots 1, 3, 11": "bind a checking lane's form, reading or readiness record, not the rows",
    "r2 slots (a), (c), (d), (e), (h), (i)": "re-worded by r3 slots 2, 4, 5, 6, 8 and 9",
    "r2 slot (f); r3 slot 7": "bind a tool's selftest, not the rows",
    "r3 slots 2, 6": "bind the FIXUP-3 change and the form of its manifest; the rows' fields fall under r3 slots 8 and 9, "
                     "and the per-part validator runs under r1 slot 2",
}
READ_WITH = {
    ("r1", 1): "r3 slot 5 re-words its suite and role_tokens clauses; this pick is kept for 'dead_members empty'.",
    ("r1", 2): "'the applied combined draft' is read as the rows under audit, John/fixup/draft_rows_fixup6_applied.jsonl "
               "(FIXUP-4, -5 and -6 came after r3 under OW-40 rule 3). The orchestrator's reading, INFERRED.",
    ("r1", 5): "'in every part' is read on the suite run over the rows under audit, summary.worklists.refs_mirror. The "
               "orchestrator's reading, INFERRED.",
    ("r1", 6): "r3 slot 4 re-words the CWO-JOHN-01 to -03 clause together with -04 to -08; this pick is kept for its TF-1 "
               "arm, mark_as_agent hits in W8.",
    ("r3", 8): "The manifest that now names the applied rows is John/fixup/draft_rows_fixup6_applied.manifest.json. The "
               "orchestrator's reading, INFERRED.",
    ("r3", 9): "'Raised' and 'changed' are read against the draft r1 ruled on, John/writer/draft_rows_combined.jsonl "
               "(r1 inputs_ruled_on, EXTRACTED). Frontier routing kept includes every question the primary-round routing "
               "record, John/review/john_primary_round_routing.v1.json, sends to fable_end_review. The orchestrator's "
               "reading, INFERRED.",
}


def build():
    files, conds = {}, []
    for r, slot in PICKS:
        name = "john_controlling_agent_rulings_%s_e1.v1.json" % r
        raw = (REVIEW / name).read_bytes()
        files[r] = {"ruling": r, "path": "sp_durable/John/review/" + name, "sha256": hashlib.sha256(raw).hexdigest()}
        text = json.loads(raw.decode("utf-8"))["gate"]["s2_conditions"][slot - 1]
        conds.append({"id": "B%d" % (len(conds) + 1), "text": text, "source": r, "slot": slot})
        if (r, slot) in READ_WITH:
            conds[-1]["read_with"] = READ_WITH[(r, slot)]
    d = {"schema": "john_boss_conditions_effective.v1", "book": "John",
         "what": "the standing conditions of the rulings, each as the latest ruling that words it leaves it; r3 worded its "
                 "list as the conditions of S4, and the boss tests them as standing conditions on the rows under audit",
         "tier": "TRANSCRIBED by boss_john.py from the ruling files; nothing reworded. The selection and the read_with "
                 "notes are the orchestrator's (INFERRED)",
         "left_out": LEFT_OUT, "ruling_files": list(files.values()), "conditions": conds}
    return (json.dumps(d, ensure_ascii=False, indent=1) + "\n").encode("utf-8"), d


def main():
    data, d = build()
    if "--check" in sys.argv:
        same = OUT.is_file() and OUT.read_bytes() == data
        print("MATCH" if same else "DIFFERS")
        sys.exit(0 if same else 1)
    if "--stdout-sha" in sys.argv:
        print(json.dumps({"conditions": len(d["conditions"]), "sha256": hashlib.sha256(data).hexdigest(), "bytes": len(data)}))
        return
    if OUT.exists() and OUT.read_bytes() != data:
        raise SystemExit("REFUSED: %s exists with different bytes" % OUT.name)
    OUT.write_bytes(data)
    print(json.dumps({"conditions": len(d["conditions"]), "sha256": hashlib.sha256(data).hexdigest(), "bytes": len(data)}))


if __name__ == "__main__":
    main()
