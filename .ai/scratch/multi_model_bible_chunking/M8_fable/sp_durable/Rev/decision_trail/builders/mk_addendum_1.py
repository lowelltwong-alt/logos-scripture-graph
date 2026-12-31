"""Write Rev/fable_end_review/routed_items.addendum_1.jsonl: R6c's four completeness findings, word for word, and one item on the corrected credits.
usage: mk_addendum_1.py SP CHANGES_JSON INPUTS_JSON OUT"""
import hashlib, json, sys
from pathlib import Path
SP, chg, inp, out = Path(sys.argv[1]), json.load(open(sys.argv[2], encoding="utf-8")), json.load(open(sys.argv[3], encoding="utf-8")), sys.argv[4]
RUL = ('the coordinator\'s order of 2026-12-22 for the one R6c read (R199): "If it finds a further factual error, fix it by script and record it; anything about '
       'wording or completeness goes to fable_end_review."')
D = {e["decision_id"]: e for e in json.load(open(SP / "Rev/disputes.json", encoding="utf-8"))["entries"]}
v1 = {json.loads(x)["id"] for x in open(SP / "Rev/fable_end_review/routed_items.v1.jsonl", encoding="utf-8")}
def src(rel): return hashlib.sha256((SP / rel).read_bytes()).hexdigest()
rows = []
for rel in ("Rev/decision_trail/readers/R6c/E01.json", "Rev/decision_trail/readers/R6c/E02.json"):
    for i, f in enumerate(json.load(open(SP / rel, encoding="utf-8"))["findings"], 1):
        if f["kind"] != "missing": continue
        u = f["decision_id"]
        it = {"id": "REV-FE-" + f["id"].upper(), "book": "Rev", "from": "rev_record_check_r6c_a1#e1", "ruling": RUL, "verses": D[u]["spans"] if isinstance(D[u]["spans"], str) else ", ".join(D[u]["spans"]),
              "verses_from": "the entry's spans", "source": {"path": rel, "sha256": src(rel), "list": "findings", "position": i},
              "what": "%s, the entry's %s leaves something out. The reader's words: %s The record: %s" % (u, f["where"].replace("_", " "), f["why"], f["record"]),
              "why": "Proposed by the reader: " + "; ".join('"%s" becomes "%s"' % (x["old"], x["new"]) for x in f["fixes"]),
              "status": "open", "tier": "TRANSCRIBED: the reader's words", "decision_ids": [u]}
        if f["id"] == "R6c-05":
            it["why"] += (". The question itself stays off the routed list by the coordinator's answer of 2026-12-22, 13:29Z (R193): \"Routed list unchanged; entry and story say where the finding lives and that it is not on "
                          "the end-review list; coordinator carries it on the after-chunking list\". This item asks only whether the entry's Still open should say so too.")
        rows.append(it)
ids = sorted({c["where"].split("/")[0] for c in chg}); rel = "Rev/review/coverage/corrections_26.json"
fx = json.load(open(sys.argv[3], encoding="utf-8"))["fixes"]
rows.append({"id": "REV-FE-ORCH-18", "book": "Rev", "from": "orchestrator", "ruling": RUL, "verses": ", ".join(D[u]["spans"] if isinstance(D[u]["spans"], str) else ", ".join(D[u]["spans"]) for u in ids),
  "verses_from": "the entries' spans", "source": {"path": rel, "sha256": src(rel), "list": "corrections", "position": 2},
  "what": ("The disputes record named the wrong author for nine of the 26 numbered corrections (C2 to C5 and C7 to C11) and for one byte fix: it credited them to 'the whole-book rulings'. By the source each correction carries in corrections_26.json, C1 to C10 came "
           "from the second judge of part 4 (comparison_PBRW4_amendment1.json, comparison_PBRW4B.json) and C11 from the judge who read the step notes of part 6 (notes_WBN6.json); only C12 to C26 came from the judge of the whole book. The rewording in "
           "W9-008's notes was the orchestrator's byte fix V7 (validator_fixes.v3.json). R6c showed the fault in W4-005 (findings R6c-03 and R6c-04); a search of every entry found it in %s as well. A script then corrected these fields: %s. "
           "No reader has read the corrected words since. Question: does each corrected sentence now name the right judge?" %
           (", ".join(u for u in ids if u != "W4-005"), ", ".join(c["where"] for c in chg))),
  "why": "Shown by: " + " ".join("%s %s: %s" % (f["decision_id"], f["field"].replace("_", " "), f["shown_by"]) for f in fx) + " The generator wrote the phrase for every correction in the list, whatever its source.",
  "status": "open", "tier": "MEASURED: each correction's source, the entries that carried the phrase and the fields changed", "decision_ids": ids})
assert not v1 & {r["id"] for r in rows} and len({r["id"] for r in rows}) == len(rows) == 5
Path(out).write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in rows), encoding="utf-8", newline="\n")
print(len(rows), [(r["id"], r["verses"], r["decision_ids"]) for r in rows], hashlib.sha256(Path(out).read_bytes()).hexdigest()[:12])
