# W9-002, 19:17-19:21: what the first judge decided on this row

finding: L1-W9-001
by: L1
kind: DEFECT
field: boundary_rationale
objection:
  - W9-002 boundary_rationale says a speech begins at 19:17 (its own quote καὶ ἔκραξεν φωνῇ μεγάλῃ, λέγων, rp:Rev.19.17, byte-found by check_w9.py) and names no signal where that speech ends.
  - Rev_rp.txt rp:Rev.19.19 opens Καὶ εἶδον τὸ θηρίον, a first-person narrative verb inside this row (check_w9.py F: kai eidon at 19:19 in RP and SBLGNT).
  - book_strategy_Rev.md §8 rule 6 (binding): 'A speech's end is argued from these signals, each named in the row where it stands'; the signal at 19:19 stands in this row. W9-001 does name the narrative verb at 19:11 as the end of the 19:10 speech, and W9-008 names the end of the 21:3-21:4 speech.
disposition: correction
reason: Upheld. W9-002 opens a speech at 19:17 with the participle of saying and never said where it ends; strategy §8 rule 6 asks that the end signal be named in the row where it stands. The deciding byte is the head of 19:19, the first-person aorist of seeing (rp:Rev.19.19:1, V-2AAI-1S, REPORTED), which is rule 6's first signal, a narrative verb in the first person. Strongest point the other way: the row already quoted that formula and any reader sees the speech end, so nothing was misjudged. But the unstated end is also the place where the row's own rejected rival cuts, so the omission kept a fact for that rival out of sight. L1's sentence is installed as written, its one Greek word sliced by script from Rev_rp.txt 19:17.

finding: L1F-W9-002
by: L1F
kind: CONCERN
field: boundary_rationale
objection:
  - Row W9-002 reads the kai eidon of 19:19 as row-internal 'because the armies it shows ... answer the summons', and closes that sentence with (MEASURED).
  - Rev_rp.txt Rev.19.17: the summons συνάχθητε is addressed to πᾶσιν τοῖς ὀρνέοις; Rev_rp.txt Rev.19.19: συνηγμένα is said of the beast, the kings and their armies, gathered ποιῆσαι πόλεμον. The addressees of the summons and the subjects of the participle differ.
  - s3_check.py stems (accent-stripped RP, 19:11-21:8): gather stem in 19:17, 19:19, 20:8. What is measured is the recurrence of the stem; that the armies 'answer' a summons spoken to the birds is a reading (INFERRED), and the third hit at 20:8 lies outside the row, on the side of the recorded rival 19:19-20:10.
disposition: correction
reason: Upheld. The row closed with MEASURED a sentence saying that the armies of 19:19 'answer the summons' of 19:17. The summons is spoken to the birds, and the gathered ones of 19:19 are the beast, the kings and their armies, so 'answer' is a reading and not a measurement. What is measured is that the gather stem stands in 19:17, 19:19 and 20:8 (RP and SBLGNT alike). Strongest point the other way: the kings of 19:19 are among those whose flesh the summons names in 19:18, so the two verses are tied in matter; that tie is real and is now stated in the rival paragraph (correction 4) under INFERRED, where it belongs. The third stem hit, 20:8, lies outside the row on the side of the recorded rival, and the row already says so.

finding: L1F-W9-003
by: L1F
kind: CONCERN
field: device_notes
objection:
  - pmarks_Rev.json rp_paragraph_starts in 19:9-21:10 (s3_check.py marks): Rev.19.11, Rev.19.17, Rev.19.19, Rev.20.4, Rev.20.7, Rev.20.11, Rev.21.9. Row W9-002 discloses the onset pilcrow at 19:17 and the interior pilcrow at 19:19 and concludes from both in one sentence, 'The pilcrows inform and decide nothing (INFERRED).'
  - Strategy §8 rule 9: 'say what you conclude from each separately'. The interior pilcrow at 19:19 stands at the seam of the row's own rejected rival (two rows cut at 19:18/19:19), and the rival paragraph does not name it.
  - Row W9-001 device_notes carries the same collective sentence for 19:11 and 19:17; there neither mark stands at a rejected interior seam.
disposition: correction
reason: Upheld, and ruled as a row finding and not as wording. §8 rule 9 says to state what is concluded from each mark separately, and the RP pilcrow at 19:19 (pmarks_Rev.json rp_paragraph_starts) stands exactly where the row's rejected two-row rival would cut; the joint sentence about 'the pilcrows' hid that. Strongest point the other way: the conclusion is the same for both marks, that they decide nothing, which is why the lens called it wording. But which seam a mark stands at is a fact about the evidence for a rival, and it is now stated. L1F's two sentences are installed with one change of punctuation, because the part validator's C9 arm read the half before a semicolon as a mark claim without a tier word.

finding: L1F-W9-004
by: L1F
kind: CONCERN
field: strongest_rejected_alternative
objection:
  - Rev_rp.txt Rev.19.17: a speech opens with καὶ ἔκραξεν φωνῇ μεγάλῃ, λέγων and runs through Rev.19.18; Rev_rp.txt Rev.19.19 opens Καὶ εἶδον, a narrative verb in the first person, which is the first end signal of strategy §8 rule 6.
  - Row W9-002 names no end for the angel's speech anywhere (boundary_rationale, strongest_rejected_alternative, device_notes read whole). Its rival at 19:18/19:19 is credited only with the VISION formula and new participants; the end of the speech and the RP pilcrow fall at the same verse and go unweighed.
  - Four signals coincide at 19:19 (speech end, first-person narrative verb, VISION pair, RP pilcrow) against one stated ground for keeping the row whole; the row's medium_low rests on the C grade of 19:21/20:1, not on this interior rival.
disposition: correction
reason: Upheld as to the weighing; the row is not split. Four signals fall together at 19:19: the angel's speech ends, the seer's first-person verb of seeing follows (rp:Rev.19.19:1), the vision formula brings new participants, and an RP pilcrow stands there. The row had credited its rival with the formula alone. Against the cut stands a frame of words that crosses it: the summons to the birds in 19:17-19:18 has its outcome at 19:21 (bird stem in 19:17 and 19:21 and nowhere else in 19:11-21:9; flesh stem in 19:18 and 19:21 and nowhere else), and the kings whose flesh 19:18 names stand in 19:19. I keep the row whole because that frame is the one signal that binds verses across the proposed cut, because the strategy's own VISION entry says most hits of the formula are row onsets or row-internal, and because a pilcrow decides nothing under rule 9. The evidence is close: a two-row reading is defensible, and I rate the choice moderate, not strong. The rival paragraph now states all of this (correction 4), and the full weighing is in seam_decision_19_18__19_19.
