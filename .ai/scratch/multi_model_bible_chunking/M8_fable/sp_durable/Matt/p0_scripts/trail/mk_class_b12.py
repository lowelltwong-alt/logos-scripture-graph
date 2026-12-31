"""Class instances for the stories after addendum_4, by script (the orchestrating session's ruling of 2026-12-22: class instances go by generator script).
 For every hard decision whose Q facts hold WEBHEAD-01 as its own item and whose still_open cites no Q: one still_open sentence from one template, the chapter's first verse taken from the row by the same rule as gen_addendum_4.py; 'Nothing is open.' is replaced, else the sentence is appended.
usage: mk_class_b12.py STORIES_DIR FACTS ROWS ADDENDUM OUT.json [ID...]   (OUT create-only; IDs: only these decisions)"""
import json, re, sys
from pathlib import Path
M = {}
for p in sorted(Path(sys.argv[1]).glob("b[0-9][0-9].json")): M.update({k[-3:]: v for k, v in json.load(open(p, encoding="utf-8")).items()})
F = {f["decision_id"][-3:]: f["facts"] for f in json.load(open(sys.argv[2], encoding="utf-8"))}
R = {json.loads(l)["decision_id"][-3:]: json.loads(l) for l in open(sys.argv[3], encoding="utf-8")}
A = {json.loads(l)["id"]: json.loads(l)["decision_ids"] for l in open(sys.argv[4], encoding="utf-8") if l.strip()}
only = set(sys.argv[6:]); items = []
T = "Our side sent on to the end review, with the other chapter seams that cite it, whether the paragraph of the English translation at %s, the mark that follows every chapter heading there, counts as evidence at this edge."
for d in sorted(M):
    if only and d not in only: continue
    q = " ".join(str(v.get("text")) for k, v in F[d].items() if k.startswith("Q"))
    if "WEBHEAD-01" not in q or "M8-Matt-" + d not in A["WEBHEAD-01"]: continue
    if any("Q" in z for z in M[d]["sources"]["still_open"]): continue
    r = R[d]; web = sorted({m for k in ("boundary_rationale", "strongest_rejected_alternative", "device_notes", "observed_substrate_signals") for t in ([r.get(k)] if isinstance(r.get(k), str) else (r.get(k) or [])) for m in re.findall(r"WEB[^.;()]{0,80}?\b(\d+:1)\b(?!\d)", str(t))})
    assert len(web) == 1, (d, web); bare = M[d]["still_open"].strip() == "Nothing is open."
    items.append({"decision": d, "field": "still_open", "index": 0 if bare else None, "must_hold": "Nothing is open" if bare else "", "new": T % web[0], "sources": ["Q"], "reason": "WEBHEAD-01 (routed_items.addendum_4) names this passage; still_open did not say a question was sent on.", "finding": "check_stories after addendum_4 (class instance, WEBHEAD-01)"})
Path(sys.argv[5]).open("x", encoding="utf-8", newline="\n").write(json.dumps({"why": "Class instances after addendum_4, by script mk_class_b12.py: still_open names the WEBHEAD-01 question for each passage it names.", "items": items}, ensure_ascii=False, indent=1) + "\n")
print(len(items), [i["decision"] for i in items])
