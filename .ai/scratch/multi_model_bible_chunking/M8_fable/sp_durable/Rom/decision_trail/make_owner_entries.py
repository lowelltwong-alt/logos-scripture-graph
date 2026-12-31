"""Write owner_entries.v1.json: the 86 passages as they stood before Lowell's two joins, and the two dated entries for them. usage: make_owner_entries.py <final rows of 86>"""
import hashlib, json, sys
from pathlib import Path
b = Path(sys.argv[1]).read_bytes(); K = Path(__file__).parent; D = json.loads((K / "owner_decisions.v1.json").read_text(encoding="utf-8")); assert hashlib.sha256(b).hexdigest() == D["rows_before_sha256"]
R = [json.loads(l) for l in b.decode("utf-8").splitlines()]; assert len(R) == 86
W = "the writer of this part (claude-opus-5-5, as ordered)"; L1 = "the first reviewer (claude-opus-5-5, as ordered)"; L2 = "the second reviewer, who read the Greek (claude-fable-5-2, as ordered)"
J1 = "the first judge of this part (claude-fable-5-2, as ordered)"; J2 = "the second judge of this part (claude-fable-5-2, as ordered)"; BB = "the judge of the whole book (claude-fable-5-2, as ordered)"; LO = "Lowell, the owner"
LG = "Rom/review/rejudge/landed/"; OWN = "Rom/decision_trail/owner_decisions.v1.json; Rom/owner_inputs/owner_words_2026-12-22.md"
OPEN = " The new wording of this passage passed a script check, but it is not yet checked by a second reader."
ASK = " The orchestrating session put it to Lowell, because a break may change only on Lowell's word. Lowell's answer of 2026-12-22 was 'Yes to all four (Recommended)', and the first of the four was the two passage decisions."
E = [{"spans": ["Rom.9.19-Rom.9.29"], "decision_id": "W5-009", "place": "Romans 9:24/9:25", "earlier": ["W5-009", "W5-010"],
  "positions": [
   {"who": W, "view": "Two passages, 9:19-24 and 9:25-29. At 9:25 Paul's own question gives way to quoted divine speech. The writer recorded one passage as the rival and as the chief doubt.", "evidence": "Rom/writer/W5_rows.jsonl"},
   {"who": L1, "view": "Did not ask to move the boundary; asked that the \"as\" of 9:25, which hangs on 9:24, be recorded against the break, and that a ruling decide whether 9:19-29 is one passage.", "evidence": "Rom/review/landed/lens_L1_W5.json"},
   {"who": L2, "view": "Did not ask to move the boundary; asked for the same record, because the Greek tells against the break.", "evidence": "Rom/review/landed/lens_L2_W5.json"},
   {"who": J1, "view": "The break stays, on the condition that the plan names 9:25 as a possible start, which it does; the link to 9:24 is recorded against it.", "evidence": "Rom/review/landed/ruling_PB_W5.json"},
   {"who": J2, "view": "No break at 9:24/9:25. Better 9:19-21 and 9:22-29, with one passage 9:19-29 nearly equal.", "evidence": LG + "J2_W5/ruling.json"},
   {"who": BB, "view": "One passage, 9:19-29: leaning, not certain. The book's rules permit the break that was taken out.", "evidence": LG + "BB2/ruling.json"},
   {"who": LO, "view": "One passage, 9:19-29.", "evidence": OWN}],
  "escalation": "The writer marked it for the final review (ROM-FE-LATE-17), and the first judge of the part ruled only on a condition. On a second look the second judge of the part and the judge of the whole book were asked." + ASK,
  "still_open": "Whether the grade medium_low and the type diatribe_exchange are right: no judge named them, and the orchestrating session chose them." + OPEN,
  "story": "\"You will say then to me\": in 9:19 an objector speaks, and Paul answers with the potter and the clay. Until 2026-12-22 the passage ended at 9:24, and the quotations after it stood alone as 9:25-29. The trouble is that 9:25 opens with a comparison, \"As he says also in Hosea\", which hangs on 9:24, and that the word \"called\" runs on from 9:24 into the first quotation. So the break parted what Paul says about the people God called from the Scripture that proves it. Against that, the plan of the book names 9:25 as a place where a passage may begin, and on that ground the first judge of this part kept the break. A second judge of this part and the judge of the whole book would both take it out, though the second judge leaned to 9:19-21 and 9:22-29 and called one passage nearly as good. Lowell chose one passage on 2026-12-22 and gave no reason beyond the judges' own."},
 {"spans": ["Rom.11.16-Rom.11.24"], "decision_id": "W6-009", "place": "Romans 11:21/11:22", "earlier": ["W6-007"],
  "positions": [
   {"who": W, "view": "Two passages, 11:16-21 and 11:22-24, at low confidence for the second. The warning is complete at 11:21, and 11:22 names two terms that the next verses apply in turn. One passage was the nearest rival and not much weaker.", "evidence": "Rom/writer/W6_rows.jsonl"},
   {"who": L1, "view": "Noted, without objecting, that 11:22 also concludes 11:17-21.", "evidence": "Rom/review/landed/lens_L1_W6.json"},
   {"who": J1, "view": "Recorded the grades and moved nothing; was not asked about the break at 11:22 and gave no answer on it.", "evidence": "Rom/review/landed/ruling_PB_W6.json"},
   {"who": BB, "view": "One passage, 11:16-24. Ruled twice: first by a small margin, then on firmer ground after a script counted where four families of words stand. The second ruling is the one that counts. There is a real turn at 11:22, and two passages is not false.", "evidence": LG + "BB2/ruling.json; " + LG + "BB2/word_table.json"},
   {"who": LO, "view": "One passage, 11:16-24.", "evidence": OWN}],
  "escalation": "The writer sent it to the final review (ROM-FE-LATE-18), and no judge of the part was asked. The judge of the whole book was the first to rule." + ASK,
  "still_open": "Whether the passage opens at 11:16, or 11:16 belongs with 11:11-15; the wording records that as a rival." + OPEN,
  "story": "Paul pictures Israel and the Gentiles as branches of one olive tree. Until 2026-12-22 this stood as two passages, 11:16-21 and 11:22-24, and the second had a low grade. The writer divided it because the warning is complete at 11:21, \"neither will he spare you\", and 11:22 names \"the goodness and severity of God\", which the next verses work out. But the picture is not finished there: the olive tree of 11:17 comes back only in 11:24, and the word \"grafted\" stands in 11:17, 11:19, 11:23 and 11:24. The same single hearer is still addressed, and 11:22 draws the conclusion of the verses before it. No judge of this part was asked about the break; the judge of the whole book ruled for one passage, twice, and added that two passages is not false. Lowell chose one passage on 2026-12-22 and gave no reason beyond the judge's own."}]
COUNTS = ("After the two joins there are 83. The checker's division has 55 of them, and 47 of 73 without the 10 it had been shown; of the 43 for which it had been shown nothing it has 21. The two boundaries that went were not among those it had. "
          "A second division without our passages was made that day by a fresh reader from the bare text alone: it has 54 of the 83, was unsure at 18 and did not draw 11.")
o = {"schema": "rom_owner_entries.v1", "book": "Rom", "date": "2026-12-22", "written_by": "orchestrating session, claude-opus-5-6", "decisions": "Rom/decision_trail/owner_decisions.v1.json",
     "note": "The entries of 2026-12-14 were written for the 86 passages below and stay as they were written. The two entries here are newer and stand first in Rom/disputes.json.",
     "passages_before": {"rows_sha256": D["rows_before_sha256"], "rows": [{k: r[k] for k in ("decision_id", "span", "confidence")} for r in R]}, "counts_after_the_joins": COUNTS, "entries": E}
(K / "owner_entries.v1.json").write_bytes((json.dumps(o, ensure_ascii=False, indent=1) + "\n").encode("utf-8")); print("ok")
