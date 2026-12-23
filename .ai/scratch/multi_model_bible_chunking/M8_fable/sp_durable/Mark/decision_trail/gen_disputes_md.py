"""Write DISPUTES_Mark.md from disputes.json: every hard decision of Mark in plain English, hardest first. It adds nothing: each sentence comes from disputes.json, except the opening, whose numbers are counted here.
usage: gen_disputes_md.py DISPUTES.json ORDER.json OUT.md   (ORDER.json: decision ids, hardest first, from the campaign index's own ranking)"""
import json, re, sys
from pathlib import Path
D, order = (json.loads(Path(p).read_text(encoding="utf-8")) for p in sys.argv[1:3]); E = {e["decision_id"]: e for e in D["entries"]}; order = [k for k in order if k in E]; assert len(order) == len(E) and len(set(order)) == len(E)
moved = [e for e in E.values() if isinstance(e["before_after"], dict) and e["before_after"]["before"] != e["before_after"]["after"]]; op = [e for e in E.values() if "end of the campaign" in str(e["escalation"])]; word = [e for e in E.values() if e.get("wording")]
o = ["# Mark: the hard decisions, and why they went the way they did", "",
     "The Gospel of Mark is divided into 121 passages. Claude Opus 5.5 wrote them. Two reviewers, Claude Fable 5.2 and Claude Sonnet 5.5, then read the whole book without seeing each other's work, and two fresh Sonnet readers checked the corrected text. This page lists the %d passages where the choice was hard: our confidence is low, someone objected, a reviewer first divided the text differently or could go either way, or a question was sent on. They stand hardest first, in the order the campaign's index gives them." % len(E), "",
     "**What moved.** The reviewers disagreed about two boundaries, and Fable decided both, as Lowell had ordered. " + " ".join("%s now stands as one passage; before, the text stood as %s." % (e["passage"], " and ".join(e["before_after"]["before"])) for e in moved), "",
     "**What the reviewers' first marks are worth.** " + D["first_marks_note"], "", "**About the judges.** " + D["judges_note"], "",
     "**What is open.** Questions about %d of these passages go to the review of the whole book at the end of the campaign (`fable_end_review/questions.v1.json`). Four questions about wording go there too (`fable_end_review/open_questions.v1.md`, G to J). %d passages had their wording corrected." % (len(op), len(word)), "",
     "Every side's own words are in `disputes.json`. Where nobody said what would change a decision, that record says UNAVAILABLE.", ""]
for n, k in enumerate(order, 1):
    e = E[k]; b = e["before_after"]; o += ["## %d. %s" % (n, e["passage"]), "", "*%s.*" % (e["about"][0].upper() + e["about"][1:]).rstrip("."), "", e["story"], "", "- **Decided:** %s." % e["ruling"]["decision"].rstrip("."), "- **By:** %s." % e["ruling"]["by"].rstrip("."), "- **Why:** %s" % e["ruling"]["reason"], "- **Still open:** %s" % e["still_open"]]
    m = re.search(r"candidate places\. (.+)$|were shown to them\. (.+)$", e["first_marks_limit"])   # what their own papers had shown them, shown_breaks.py
    if m: o.append("- **About the first marks:** %s" % (m[1] or m[2]))
    if e["would_change_it"] != "UNAVAILABLE": o.append("- **What would change it:** %s" % e["would_change_it"])
    o.append("")
o += ["*Written by claude-opus-5-5, %s, from the records named in `disputes.json`. Made by `decision_trail/gen_disputes_md.py`.*" % max(e["story_date"] for e in E.values()), ""]
open(sys.argv[3], "w", encoding="utf-8", newline="\n").write("\n".join(o)); print(len(order), "decisions,", len("\n".join(o)), "characters; moved", [e["passage"] for e in moved], "open", len(op), "wording", len(word))
