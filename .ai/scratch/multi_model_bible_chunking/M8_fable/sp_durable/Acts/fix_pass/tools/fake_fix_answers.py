"""Fake answers for testing apply_fix_acts.py on a pack. Mode good: every item LEAVE (SPAN as SPAN, SIGN_NEAR with kind_found), and the first
SIGN_LEFT item with a sentence FIXed by putting its first signed word after the verse. Mode bad: as good, plus Greek not in the verse, a lost verse,
and an uncovered item. usage: fake_fix_answers.py PACK.jsonl MODE OUT.jsonl"""
import json, sys
from pathlib import Path
P = [json.loads(l) for l in Path(sys.argv[1]).read_text(encoding="utf-8").splitlines()]; mode = sys.argv[2]; out, fixed = [], False
for e in P:
    if e["kind"] == "SPAN": continue
    if not fixed and e["kind"] == "SIGN_LEFT" and e.get("sentence") and e.get("sblgnt_signed_words") and e["description"] in e["sentence"]:
        w = e["sentence"].replace(e["description"], "«%s» (sbl:Acts.%s)" % (e["sblgnt_signed_words"][0], e["verse"].replace(":", ".")), 1)
        out.append({"ns": [x["n"] for x in P if x.get("sentence") == e["sentence"] and x["row"] == e["row"]], "way": "FIX", "row": e["row"], "field": e["field"], "old": e["sentence"], "new": w, "why": "test", "kind_found": "OTHER"}); fixed = True; continue
    if any(e["n"] in x["ns"] for x in out): continue
    out.append({"ns": [e["n"]], "way": "LEAVE", "why": "test", **({"kind_found": "OTHER"} if e["kind"] == "SIGN_NEAR" else {})})
sp = [e["n"] for e in P if e["kind"] == "SPAN"]
if sp: out.append({"ns": sp, "way": "SPAN", "spans": {"M8-Acts-027": "Acts.6.8-Acts.6.15", "M8-Acts-028": "Acts.7.1-Acts.7.8"}, "why": "test"})
if mode == "bad":
    out.pop(0)
    e = next(e for e in P if e.get("sentence") and e["kind"] != "SPAN" and not any(e["n"] in x["ns"] for x in out if x["way"] == "FIX"))
    for x in out:
        if e["n"] in x["ns"]: x.update({"way": "FIX", "row": e["row"], "field": e["field"], "old": e["sentence"], "new": "«λόγος ἀληθής» 99:99 removed [MEASURED].", "why": "test"})
Path(sys.argv[3]).write_text("".join(json.dumps(x, ensure_ascii=False) + "\n" for x in out), encoding="utf-8", newline="\n"); print(len(out), "answers")
