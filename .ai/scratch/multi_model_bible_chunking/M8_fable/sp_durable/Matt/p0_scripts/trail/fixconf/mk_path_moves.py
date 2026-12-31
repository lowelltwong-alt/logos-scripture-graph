"""path_moves.v1.json for the three FC deliverables renamed so the campaign index stops reading them as confirm records (the orchestrating session's yes, 2026-12-22: mv -n, pin guard first;
records that name an old path stay as they are). Digests are computed here from the files before the move. usage: mk_path_moves.py SP_MATT OUT (create-only)"""
import hashlib, json, sys
from datetime import datetime, timezone
from pathlib import Path
B = Path(sys.argv[1]); moves = []
for n in (1, 2, 3):
    old = "decision_trail/readers/FC/s%d/confirm_FC_s%d.json" % (n, n); new = "decision_trail/readers/FC/s%d/fc_verdicts_FC_s%d.json" % (n, n)
    assert (B / old).is_file() and not (B / new).exists(), n
    moves.append({"old": old, "new": new, "sha256": hashlib.sha256((B / old).read_bytes()).hexdigest()})
named = {"matt_review_attempt_receipts.jsonl": "append-only; its landing rows' outputs name the scratch deliverables confirm_FC_s1.json .. confirm_FC_s3.json (raw bytes, by basename)",
         "p0_scripts/fix/b8.py, review/r1/FIX_LIST.b8.json, review/r1/FIX_LIST.b1-b8.json": "the b8 item's evidence cites decision_trail/readers/FC/s1/confirm_FC_s1.json (item R010): now decision_trail/readers/FC/s1/fc_verdicts_FC_s1.json",
         "review/BRIEF_FIXCONF_FC_s1_e1.md .. BRIEF_FIXCONF_FC_s3_e3.md": "name the deliverable confirm_FC_sN.json in the reader's scratch OUT, not the filed copy",
         "decision_trail/readers/FC/s3/final_message_FC_s3.json": "the reader's own words name its scratch OUT path"}
rec = {"schema": "m8_path_moves.v1", "book": "Matt", "why": "The campaign index (gen_decision_index.RECORDS) reads every decision_trail/readers/**/confirm*.json as a confirm record that must carry rows and left_behind; these files are the confirm lane FC's verdict files, a different shape, so the closing check could not tell which decisions are hard. Renamed with mv -n, contents unchanged (the digests below are of the files before and after the move). Records that name an old path were left as they are; this file leads each old name to its new one.",
       "authorized_by": "the orchestrating session, 2026-12-22 (answer to questions_for_orchestrator/Matt_2026-12-22T0806Z.md)", "moves": moves, "old_names_still_in": named, "written_at": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")}
open(sys.argv[2], "x", encoding="utf-8", newline="\n").write(json.dumps(rec, ensure_ascii=False, indent=1) + "\n"); print(json.dumps([[m["old"].split("/")[-1], m["sha256"][:12]] for m in moves]))
