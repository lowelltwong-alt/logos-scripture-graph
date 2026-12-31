#!/usr/bin/env python3
"""routed_items.v4.jsonl: version 3 unchanged, plus the questions that a writer sent to the final review and no list had taken up.

Found 2026-12-14, after the close, by reading every sentence of the nine writer files that sends something to Fable or to the end
review, and looking for each in every ruling and in version 3. Version 3 stays as the list that the close and its packet
were built from. usage (from SP): gen_routed_items_rom_v4.py --write | --check     WRITE SITE: Rom/fable_end_review/routed_items.v4.jsonl"""
import hashlib, json, sys
from pathlib import Path
sys.dont_write_bytecode = True
D = Path(__file__).resolve().parent; SP = D.parents[1]; OLD, OUT = D / "routed_items.v3.jsonl", D / "routed_items.v4.jsonl"; sha = lambda b: hashlib.sha256(b).hexdigest()
ITEMS = [("ROM-FE-LATE-16", "W5", "strongest_rejected_alternative", {"W5-004": "the rival is recorded for Fable", "W5-005": "Rival (a) is the stronger and goes to Fable"}, "Should 8:31-8:39 be one passage? The book has 8:31-8:34 and 8:35-8:39. \"Who\" opens 8:33, 8:34 and 8:35 alike, so the break cuts a chain of questions; the language of the court and \"for us\" end at 8:34."),
 ("ROM-FE-LATE-17", "W5", "strongest_rejected_alternative", {"W5-009": "This is the row's chief uncertainty and is recorded for Fable"}, "Should 9:19-9:29 be one passage? The book has 9:19-9:24 and 9:25-9:29. The quotations prove what 9:24 says, \"called\" runs through 9:24, 9:25 and 9:26, and 9:25 opens with \"as\"; the plan's section 7 names 9:25 as a possible start."),
 ("ROM-FE-LATE-18", "W6", "device_notes", {"W6-010": "carry a question for the end review on whether the olive image should stand as one row"}, "Should 11:16-11:24, the olive tree, be one passage? The book has 11:16-11:21 and 11:22-11:24, the second at low confidence. The branch, root and graft words run through all nine verses; 11:22 draws the conclusion.")]
def build():
    raw = OLD.read_bytes(); out = []
    for i, part, field, said, what in ITEMS:
        rel = "Rom/writer/%s_rows.jsonl" % part; b = (SP / rel).read_bytes(); rows = {x["decision_id"]: x for x in map(json.loads, b.decode("utf-8").splitlines())}
        for k, q in said.items(): assert q in rows[k][field], (k, q)
        out.append(json.dumps({"id": i, "book": "Rom", "from": "the writer of part %s" % part, "ruling": None, "source": {"path": rel, "sha256": sha(b), "list": field, "position": list(said), "source_id": "+".join(said)}, "what": what, "writer_words": said, "why": "The writer sent this to the final review. No ruling answers it and version 3 does not hold it.", "status": "open", "tier": "TRANSCRIBED (the writer's words); INFERRED (the question as put)"}, ensure_ascii=False))
    ids = [json.loads(x)["id"] for x in raw.decode("utf-8").splitlines() + out]; assert len(ids) == len(set(ids)) and raw.endswith(b"\n"); return raw + ("\n".join(out) + "\n").encode("utf-8"), len(ids)
b, n = build()
if sys.argv[1:] == ["--check"]: print("MATCH" if OUT.read_bytes() == b else "DIFFERS")
elif sys.argv[1:] == ["--write"]:
    with open(OUT, "xb") as o: o.write(b)
    print(n, sha(b)[:12])
