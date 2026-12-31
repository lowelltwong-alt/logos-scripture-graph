"""Acts routed items for the end-of-campaign review, part 1 (R178 and the confirm ruling of 2026-12-22 07:08Z). Writes, create-only, into OUTDIR:
  routed_items.r178.v1.jsonl: the readers' 73 end-review questions (RF 40, RS 33). The list (decision_trail/r178/r178_questions.all_books.v1.jsonl) is used only to
    locate each one: its words are taken byte for byte from the reader's own file, at the one /end_review/N/what whose string equals the list's words, after the
    reader file's sha256 is checked against the list. decision_ids as the list gives them; each must be a row of ROWS.
  routed_items.confirm.v1.jsonl: ruling items 4 (row 068, citation_sweep cause) and 5 (row 052), with the confirm reader's words byte for byte from its verdicts file.
Nothing is typed from memory: no Greek, no reader words. usage, from sp_durable: build_routed_r178.py ROWS.jsonl OUTDIR"""
import hashlib, json, sys
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8"); rows_p, out = sys.argv[1:3]; M8 = Path.cwd().parent; LIST = "Acts/decision_trail/r178/r178_questions.all_books.v1.jsonl"
CR2 = "Acts/fix_pass/confirm/landing/CR2/verdicts.jsonl"; RULING = "coordinating session's ruling of 2026-12-22T07:08Z on questions_for_orchestrator/Acts_2026-12-22T0656Z_confirm_flags.md"
ids = {json.loads(l)["decision_id"] for l in Path(rows_p).read_text(encoding="utf-8").splitlines() if l.strip()}
sha = lambda b: hashlib.sha256(b).hexdigest()  # noqa: E731
lb = Path(LIST).read_bytes(); lst = [r for r in map(json.loads, lb.decode("utf-8").splitlines()) if r and r["book"] == "Acts"]
if len(lst) != 73: raise SystemExit("REFUSED: %d Acts rows in the list, not 73" % len(lst))
cache, items = {}, []
for r in lst:
    f = r["reader_file"]
    if f not in cache:
        b = (M8 / f).read_bytes(); cache[f] = (sha(b), json.loads(b.decode("utf-8")))
    h, d = cache[f]
    if h != r["reader_sha256"]: raise SystemExit("REFUSED: %s sha256 is not the list's" % f)
    hits = [i for i, e in enumerate(d["end_review"]) if isinstance(e, dict) and e.get("what") == r["words"]]
    if len(hits) != 1: raise SystemExit("REFUSED: %s question %s found %d times" % (f, r["question"], len(hits)))
    if not r["decision_ids"] or set(r["decision_ids"]) - ids: raise SystemExit("REFUSED: %s question %s decision_ids not rows: %r" % (f, r["question"], r["decision_ids"]))
    rd = f.split("/")[-2]
    items.append({"id": "Acts-R178-%s-%02d" % (rd, r["question"]), "book": "Acts", "kind": "reader_end_review_question", "what": d["end_review"][hits[0]]["what"],
                  "verse": r["verse"], "decision_ids": r["decision_ids"], "source": {"reader": rd, "file": f, "sha256": h, "path": "/end_review/%d/what" % hits[0]},
                  "parse_difference_in_prose_only": r["parse_difference_in_prose_only"], "routed_by": "R178", "located_with": {"file": "sp_durable/" + LIST, "sha256": sha(lb)}})
cb = Path(CR2).read_bytes(); cv = {v["item"]: v for v in map(json.loads, cb.decode("utf-8").splitlines()) if v}
src = {"reader": "CR2 (confirm lane, acts_confirm_CR2_a1#e1)", "file": "sp_durable/" + CR2, "sha256": sha(cb)}
i4, i5 = cv["I069"], cv["I053"]
if (i4["row"], i4["verdict"], i5["row"], i5["verdict"]) != ("M8-Acts-068", "FLAG", "M8-Acts-052", "FLAG"): raise SystemExit("REFUSED: CR2 items are not the flags expected")
conf = [{"id": "Acts-CONFIRM-I069", "book": "Acts", "kind": "wording", "decision_ids": ["M8-Acts-068"], "verse": "13:20", "field": i4["field"],
         "what": "Wording item, left as it is by the " + RULING + " (item 4, option a): in M8-Acts-068 device_notes, at 13:20, a verse tag stands with no quotation "
                 "before it, just before the quotation of that verse. Cause: the fix round's tag pass (fix_pass/tools/retag_quotes_acts.py) added the tag so that "
                 "citation_sweep, which binds quotations to tags by sentence, would bind a quotation that holds a sentence end. The claim is true; the wording is clumsy. "
                 "The confirm reader's words are in reader_words.", "reader_words": {"sentence": i4["sentence"], "reason": i4["reason"]}, "source": src, "routed_by": "OW-40 byte-error route; wording to the end review"},
        {"id": "Acts-CONFIRM-I053", "book": "Acts", "kind": "wording", "decision_ids": ["M8-Acts-052"], "verse": "10:23", "field": i5["field"], "what": i5["reason"],
         "reader_words": {"sentence": i5["sentence"], "reason": i5["reason"]}, "note": "Left as ruled by the " + RULING + " (item 5): the field's definition governs "
         "(its opening words); the confirm reader's remark goes to the end review byte for byte.", "source": src, "routed_by": "R178 form, by the same ruling"}]
o = Path(out); o.mkdir(parents=True, exist_ok=False)
for n, its in (("routed_items.r178.v1.jsonl", items), ("routed_items.confirm.v1.jsonl", conf)):
    with open(o / n, "xb") as fh: fh.write(("\n".join(json.dumps(x, ensure_ascii=False) for x in its) + "\n").encode("utf-8"))
print(json.dumps({"r178": len(items), "RF": sum(x["source"]["reader"] == "RF" for x in items), "RS": sum(x["source"]["reader"] == "RS" for x in items),
                  "prose_only": sum(x["parse_difference_in_prose_only"] for x in items), "confirm": len(conf),
                  "seam_rows": sorted({u for x in items for u in x["decision_ids"] if u in ("M8-Acts-133", "M8-Acts-151", "M8-Acts-153")})}))
