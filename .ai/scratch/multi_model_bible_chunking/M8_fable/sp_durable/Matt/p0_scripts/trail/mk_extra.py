"""The words and row statements the record readers called false, their words copied from their files, with my check. usage: mk_extra.py K1 K2 K3 K4 OUT.json (create-only)"""
import json, sys
K = {json.load(open(f, encoding="utf-8"))["lane"]: json.load(open(f, encoding="utf-8")) for f in sys.argv[1:5]}
CHK = {("K1", "w14"): "True. My reason in gd_judged.json called 10:26 the opening, but 10:26 stands inside 10:24-10:31. Corrected in gd_judged.v2.json; decision_trail/greek_disagreements.v2.json carries the new sentence (only this pair and word 30 differ from v1).",
       ("K2", "w30"): "True. My reason chose a referent for the pronoun that the row leaves open. Corrected in gd_judged.v2.json: the opening rests on the hands phrase, and the row picks neither parse.",
       ("K1", "049"): "The sentence is the Sonnet reader's own, quoted faithfully in the entry as its position; the record reader says so itself. It is that reader's evidence, not ours, and stands as recorded; not corrected.",
       ("K1", "008"): "True: kind E3. The fix log's template said the question was kept on items that were cut. Fixed in the generator for every entry.",
       ("K3", "126"): "True on the text: 19:28 is spoken to them, the disciples, in answer to Peter. A factual slip in the row (device_notes). Under OW-40 that takes a correction and one blind reader for the row; waiting on the orchestrating session's word.",
       ("K4", "162"): "Imprecise rather than false: only the opening command words are shared by 24:42 and 25:13. A point of wording, so under OW-40 it goes to the end review; waiting on the orchestrating session's word. The third story writer T3 noticed the same in the facts of 162 and 165."}
out = []
for lane, k in K.items():
    for w in k.get("words", []):
        if w.get("verdict") == "false": out.append({"id": "word %d (%s)" % (w["n"], w["verse"]), "reader": lane, "part": "the words that two editions parse differently", "text": "the reason given for %s" % w["word"], "why": w["why"], "check": CHK[(lane, "w%d" % w["n"])]})
    for r in k.get("row_statements_false", []):
        d = (r.get("decision_id") or r["record"].split()[0])[-3:]; out.append({"id": d, "reader": lane, "part": "a statement in the row (%s)" % r.get("field", r.get("record")), "text": r["text"], "why": r["why"], "check": CHK[(lane, d)]})
json.dump(out, open(sys.argv[5], "x", encoding="utf-8", newline="\n"), ensure_ascii=False, indent=1); print(len(out), [(o["reader"], o["id"]) for o in out])
