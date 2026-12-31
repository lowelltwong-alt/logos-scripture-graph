#!/usr/bin/env python3
"""routed_items.v7.jsonl: version 6 unchanged, plus five items. One of 2026-12-26: a label in the notes of 11:16-24 that a record reader found false and that
stands in the row until the end review. Four of 2026-12-29: two reasons a record reader still grades thin after the corrections (Lowell's OW-40 sends them
here), one reader's remark beside a later answer, and the small remarks of the six second-check readers. Words are taken by script from the files named; nothing is retyped except the proposed new label.
usage (from SP): gen_routed_items_rom_v7.py --write | --check | --dry
WRITE SITE: Rom/fable_end_review/routed_items.v7.jsonl"""
import hashlib, json, sys
from pathlib import Path
sys.dont_write_bytecode = True
D = Path(__file__).resolve().parent; SP = D.parents[1]; OLD, OUT = D / "routed_items.v6.jsonl", D / "routed_items.v7.jsonl"; sha = lambda b: hashlib.sha256(b).hexdigest()
KR6 = "Rom/decision_trail/readers/KR6/record_check_KR6.json"; I = "ROM-FE-LATE-46"
rd = lambda r: (SP / r).read_bytes(); ref = lambda r: {"path": r, "sha256": sha(rd(r))}
def answer(n, u):
    p = "Rom/decision_trail/readers/KR%d/later_answer_KR%d.json" % (n, n); a, = [a for a in json.loads(rd(p))["answers"] if a["decision_id"] == u]
    return a, {"group": "what the record readers answered when asked again", "from": "record reader KR%d (record check of 2026-12-23), asked again on 2026-12-29 with the standard's neutral question" % n, "ruling": None,
               "source": {**ref(p), "key": "answers"}, "later_answer": a["why"], "later_answer_file": p, "later_answer_sha256": ref(p)["sha256"], "later_grade": a["grade"], "routed_by": "the orchestrating session, 2026-12-29", "status": "open"}
def later_items():
    out = []
    for i, u, name in (("ROM-FE-LATE-47", "W9-005", "16:17-19"), ("ROM-FE-LATE-48", "W9-006", "16:20")):
        a, x = answer(8, u); assert a["grade"] == "thin"
        out.append({"id": i, "book": "Rom", **x, "passage": u, "decision_ids": [u], "what": "Is there a ground in the text for the break at 16:19/16:20, or does the reason for %s rest on the book plan alone?" % name,
                    "why": "The reader still grades the reason thin after the corrections. Its answer stands under later_answer, word for word.",
                    "routed_because": "Lowell's OW-40 sends a reason still in doubt after the second round of corrections to the end review. Nothing was changed by hand to lift the grade, and the passage stands as it is.", "tier": "EXTRACTED (the reader's grade and words)"})
    a, x = answer(5, "W5-005"); q = "the passage's own rejected-rival text was not listed as changed, so read alone it would still be thin"; assert a["grade"] == "real" and q in a["why"]
    out.append({"id": "ROM-FE-LATE-49", "book": "Rom", **x, "passage": "W5-005", "decision_ids": ["W5-005"], "what": "Should the passage's own note on its rejected rival (8:35-39) say what the entry in the decision record now says?",
                "why": "The reader grades the reason real because of the entry, and adds of the row: \"%s\"." % q, "routed_because": "It asks for a change of wording in a row whose reason already holds, so it waits for the end review.", "tier": "EXTRACTED (the reader's grade and words)"})
    return out
def remarks():
    ps = ["Rom/review/rejudge/tf%d/landed/confirm_tf%d.json" % (n, n) for n in range(8, 14)]; notes = [{**ref(p), "key": "for_the_end_review", "remarks": json.loads(rd(p))["for_the_end_review"]} for p in ps]
    n = [len(x["remarks"]) for x in notes]; assert n == [21, 4, 10, 4, 2, 4]
    return {"id": "ROM-FE-LATE-50", "book": "Rom", "group": "small remarks of the second-check readers", "from": "the six readers who compared the corrected record entries with their sources, 2026-12-27 to 2026-12-29", "ruling": None, "source": notes,
            "decision_ids": [], "what": "Does any of these %d remarks on wording call for a change?" % sum(n), "why": "Each reader could leave remarks for the end review beside its verdicts. They stand here word for word under source. The numbers C001 and D001 onward are those of the readers' own papers.",
            "routed_because": "The readers gave these beside their verdicts, not as grounds to refuse a correction, and Lowell's OW-40 sends matters of wording to the end review once the rounds of correction are used.", "routed_by": "the orchestrating session, 2026-12-29", "status": "open", "tier": "EXTRACTED (the readers' words)"}
def build():
    raw = OLD.read_bytes(); assert sha(raw).startswith("5877731b2a2e") and raw.endswith(b"\n"); old = [json.loads(x) for x in raw.decode("utf-8").splitlines()]
    row = next(r for r in map(json.loads, rd("Rom/rows_v1_final.jsonl").decode("utf-8").splitlines()) if r["decision_id"] == "W6-009"); assert row["span"] == "Rom.11.16-Rom.11.24"
    k = json.loads(rd(KR6)); f, = k["row_statements_false"]; assert f["decision_id"] == "W6-009" and f["verse"] == "11:21"
    at, = [i for i, x in enumerate(row["boundary_evidence_refs"]) if x.startswith(f["text"])]; now = row["boundary_evidence_refs"][at]; tail = now[len(f["text"]):]; assert tail == " (INFERRED)"
    new = "rp:Rom.11.21 (threat giving the ground of the warning in 11:20, row-internal)" + tail
    item = {"id": I, "book": "Rom", "group": "what the record readers found in the rows", "from": "record reader KR6 (record check of 2026-12-23)", "ruling": None, "source": {**ref(KR6), "key": "row_statements_false"},
            "passage": "W6-009", "decision_ids": ["W6-009"], "field": "boundary_evidence_refs[%d]" % at, "old": now, "proposed_new": new, "why_proposed": f["why"],
            "what": "A label in the notes of 11:16-24 calls 11:21 a close. The passage closes at 11:24. Should the label be changed as proposed? The passage and its breaks are not in question.",
            "routed_because": "The label is a factual error, and Lowell's OW-40 would have the orchestrator correct it with one blind confirm read. The trail check allows no change to a field about a boundary once the record readers have read the row (T10, R184), so the row stands as it is and the correction waits here.",
            "routed_by": "the orchestrating session, 2026-12-26", "status": "open", "tier": "EXTRACTED (the label and the reason); PROPOSED (the new label)", "old_stands_in_final_rows": 1, "hold": "%s stays held: the old label stands in the final rows until the end review rules on it." % I}
    items = [item] + later_items() + [remarks()]; ids = [x["id"] for x in old + items]; assert len(ids) == len(set(ids)) == 170
    return raw + "".join(json.dumps(x, ensure_ascii=False) + "\n" for x in items).encode("utf-8"), len(ids), len(items)
b, n, new = build()
if sys.argv[1:] == ["--check"]: print("MATCH" if OUT.read_bytes() == b else "DIFFERS"); sys.exit(OUT.read_bytes() != b)
elif sys.argv[1:] == ["--dry"]: print({"items": n, "new": new, "sha256": sha(b)[:12]})
elif sys.argv[1:] == ["--write"]:
    with open(OUT, "xb") as f: f.write(b)
    print(n, new, sha(b)[:12])
else: raise SystemExit("usage: --write | --check | --dry")
