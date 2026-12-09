# Lane WRA2 (rev_p0_web_rp_person_wra2_a1#e1): blind Opus check of lane WR, by reading - COMPLETE
Verdict: not_fit (3 DEFECTs stand). Inputs: 20/20 pinned digests match; mirror copies byte-exact under OUT\mirror\M8.
Contract clauses (BRIEF_WR): 18 scored, 16 met, 2 not met (task 1 "never guesses"; task 3 "a fixture per ambiguity rule" that can fail).
Classes: I agree with 13 of the 13 landed classes (2:27 has a note: its added 'them' refers to the nations, not the vessels).
DEFECTs: 3.
- D1, a miss: Rev 13:8. The WEB's singular 'everyone whose name' stands against RP's plural relative pronoun and agrees with SBLGNT's singular relative and pronoun, so it is follows_other_greek in number. It is judgement for the BOSS.
- D2, self-test cases that cannot fail: GR-AMB-THI-IMPV is hard-coded to pass but is counted in GREEN 32/32. The filter case is tautological. The ambiguity fixtures do not check the reading set. It is judgement.
- D3, rules that guess: definite verb readings land on nouns and adverbs ('thunders', 'under', 'death', 'most precious', 'chests'), and GR-AMB-W lacks the 2sg aorist middle (RP 2:13 word 19) and misreads a 3sg imperative (RP 22:17 word 16). MEASURED: no candidate changes. It is judgement.
Departures found that the sweep did not raise: Rev.13.8 (one).
Read: 33 RP/SBLGNT-difference verses (WR's 32 + 11:12), with one departure (13:8); at 11:12 the WEB follows RP's 1sg.
Held sample: 31 'undecidable' verses (first and last per chapter, 18 chapters), with no departure. Standing clause: the WEB follows RP (agree).
For the BOSS: in some places the WEB wording follows SBLGNT and adds or drops a person-marked word: 2:13 'my', 3:3 'upon you', 4:8 'of them', 21:5 'to me'. I applied WR's 3:3 standard and did not count them as departures.
Builder runs: 0 of 2. I relied on the orchestrator's MEASURED re-run, the landed files and my own scripts on the mirror.
sha256 of wr_check_wra2.json: 810ad1b72b84e70ac222464b02ada2ef2b012ea7d4a9b0b93c29eb8526017f50
E-19: I ran no listing and no glob, and no existence test. Grep ran only inside two named mirror files. There was no git, no receipt and no registry write, and I wrote only in OUT.
