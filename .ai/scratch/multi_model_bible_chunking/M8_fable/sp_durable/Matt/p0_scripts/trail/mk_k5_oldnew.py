"""The old/new file after K5, for the orchestrating session, before anything is installed. Every old and new text is taken from the records here.
usage: mk_k5_oldnew.py OLD_DISPUTES NEW6 NEW7 P15_STATS.json OUT.md (create-only)"""
import hashlib, json, sys
from pathlib import Path
O, N6, N7 = ({e["decision_id"][-3:]: e for e in json.load(open(p, encoding="utf-8"))["entries"]} for p in sys.argv[1:4]); ST = json.load(open(sys.argv[4], encoding="utf-8"))
sha = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()[:12]  # noqa: E731
q = lambda s: "> " + s.replace("\n", "\n> ")  # noqa: E731
its = lambda e: [z["n"] for z in e["before_after"].get("fix_list_items") or []]  # noqa: E731
src = lambda e: [s for s in json.dumps(e["sources"], ensure_ascii=False).split('"') if "FIX_LIST" in s]  # noqa: E731
L = ["# Matthew: K5 (the one blind confirm lane after the third writing), old and new", "",
     "Nothing below is installed. `Matt/disputes.json` is still %s, the record K5 read." % sha(sys.argv[1]),
     "- New record without P15: `S/matt_trail/dsp/disputes_new6.json` %s (generator `S/matt_trail/gen_disputes.v_k10.py` %s)." % (sha(sys.argv[2]), sha(Path(sys.argv[2]).parents[1] / "gen_disputes.v_k10.py")),
     "- New record with P15: `S/matt_trail/dsp/disputes_new7.json` %s (generator `S/matt_trail/gen_disputes.v_k11.py` %s)." % (sha(sys.argv[3]), sha(Path(sys.argv[3]).parents[1] / "gen_disputes.v_k11.py")),
     "- Both are built from the story files `S/matt_trail/bfiles5/b01-b03.json` (only 014 and 049 differ from the filed `decision_trail/stories/third_writing`), and both carry the K2-D7 citation of greek_lib.py reported earlier. Both: check_record 0 failures; the stories FORM GREEN for all 190 (`review/check_stories.py`, facts `S/matt_trail/dsp/facts_v13.json`).",
     "- On install the story files and corrections.v11 are filed and the record is rebuilt from the filed folder, as before.", "",
     "## K5's result", "",
     "Part 1 (units 125-127, against RP, SBLGNT and the WEB): 108 statements, none false. Part 2: 72 decisions, all graded real. Verdict fail on six points, below. Each was checked against the records; all six stand.",
     "Shown: 99.54% of the 12,483 work-file lines of 25 or more characters appear in its tool results (`p0_scripts/trail/file_shown2.py`); for 125-127 every statement line of the reasons and the texts was shown (only the tag lists and the writer ids were not). It reports two `ls` slips of its own under E-19 (`/dev/null` and its own work folder). Filed in `decision_trail/readers/K5/`; receipts lines 61-62.", "",
     "## 1. Entries 155 and 156 false: a change item listed under the wrong passage (fixed in the generator, P13)", "",
     "Item 105 names only row 155 (signs at 24:1 and 24:2) and item 106 only row 156 (24:3, 24:6, 24:7), in the change list and in the fix log alike. The generator listed every item whose rows met the entry's old rows, and the old 155 (24:1-24:3) feeds both new passages since the edge moved. P13: an item belongs to an entry only if the entry is among its own rows or its fix-log rows (boundary items as before). A script over all 190 entries finds four such pairs; K5 found two. No story cites or repeats the stray items.", ""]
for d in ("088", "155", "156", "173"):
    L += ["- **%s**: items old %s, new %s." % (d, its(O[d]), its(N6[d]))] + (["  - sources old: `%s`; new: `%s`" % (src(O[d])[0], src(N6[d])[0])] if src(O[d]) and src(O[d]) != src(N6[d]) else [])
L += ["", "## 2. Entry and story 014 incomplete: the Fable reader's question at 4:1 left out (generator P14, one story sentence by hand)", "",
      "The Fable reader filed it at 4:1: \"Three scenes or one episode for 4:1-4:11: ... Rows 013-015 stand or fall together.\" The verse pattern refused \"4:11\" because a colon follows it, so 014 (4:5-4:7) never matched; 013 and 015 got it by other routes. P14: a colon ends a reference unless a digit follows. It changes the escalation of 014 only.", "",
      "Escalation, old:", "", q(O["014"]["escalation"]), "", "Escalation, new:", "", q(N6["014"]["escalation"]), "",
      "Story still_open, old:", "", q(O["014"]["still_open"]), "", "Story still_open, new (corrections.v11, sources S3, F3, Q):", "", q(N6["014"]["still_open"]), "",
      "## 3. Story 049 false: the Sonnet reader's claim that the WEB marks 9:10 passed on without saying it does not (one sentence added by hand)", "",
      "Section 1, point 6, kept that reader's words as its position, and they stay. MEASURED in `Matt/Matt_web_clean.txt`: the WEB's paragraph marks in 9:9-9:15 stand before 9:9, 9:12, 9:14 and 9:15, none before 9:10. The row's own device_notes (N) say RP marks 9:9, 9:10 and 9:14 and the WEB 9:9, 9:12 and 9:14. One sentence is added, from N.", "",
      "Story still_open, old:", "", q(O["049"]["still_open"]), "", "Story still_open, new:", "", q(N6["049"]["still_open"]), "",
      "## 4. Entry 004 incomplete: the readers' questions at 1:17 attached without saying they stand just before the passage (P15: your choice)", "",
      "The story already says \"a question at 1:17, just before this passage\"; the entry does not. The same holds wherever a reader's question filed outside a passage is attached to it (beside an edge, or by a range that covers it). P15 adds where it was filed, as \"Sonnet asked (filed at 1:17, just before this passage): ...\". MEASURED: it changes the escalation of %d entries with %d notes (%s); removing the notes gives the old text exactly, and every note's verse lies outside its passage on the side it names (`p15_check.py`, 0 faults). No story changes." % (ST["entries_changed"], ST["notes"], ", ".join("%d %s" % (v, k) for k, v in ST["places"].items())), "",
      "004 escalation with P15:", "", q(N7["004"]["escalation"]), "",
      "**Options:** (a) **P15 in** (Recommended): install new7; every attached question filed outside its passage says so, checked by script, no reader judgement in it. (b) **P15 out**: install new6, and 004 goes to the end review as a wording point under OW-40.", "",
      "## What I ask", "", "Your word on (a) or (b). Then I file corrections.v11 and the story files, rebuild from the filed folder, check that it matches the chosen preview apart from the stories path, install, and go on to K4 asked again on 158, 159, 167 and 171."]
Path(sys.argv[5]).open("x", encoding="utf-8", newline="\n").write("\n".join(L) + "\n"); print("ok", len(L))
