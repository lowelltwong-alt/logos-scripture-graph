import sys, json
sys.dont_write_bytecode = True
sys.stdout.reconfigure(encoding="utf-8")
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
sys.path.insert(0, SP + r"\Rom\tools")
import rom_lib as R
W = R.load_witnesses(); RPT, SBT, WEB = W["rp"], W["sbl"], W["web"]


def _sl(src, c, v, i, j):
    words = src[(c, v)].split()
    s = " ".join(words[i:j]).strip(" ,.·;·")
    assert s and s in src[(c, v)], (c, v, i, j, s)
    return s


def rp(c, v, i, j=None): return "\x01rp:Rom.%d.%d\x02" % (c, v) + _sl(RPT, c, v, i, j)
def sb(c, v, i, j=None): return "\x01sbl:Rom.%d.%d\x02" % (c, v) + _sl(SBT, c, v, i, j)


ATTR = ("Greek witnesses: Robinson-Pierpont Byzantine Textform (Unlicense), primary; SBLGNT (CC BY 4.0), secondary; "
        "their attribution terms travel with any quotation (EXTRACTED, rom_device_inventory.json attribution). "
        "English: World English Bible (WEB); its attribution terms travel with any quotation (EXTRACTED).")
ATT = "rom_writer_W7_a1"
rows = []


import re
TIERFIX = re.compile(r"\((MEASURED|EXTRACTED|TRANSCRIBED|REPORTED|INFERRED|ASSUMED|UNAVAILABLE)(?:,|;|:| )\s*([^()]*)\)")


TAGQ = re.compile("'\x01([^\x02]+)\x02([^']*)'")


def _tag(s):
    s = TAGQ.sub(lambda m: "'%s' (%s)" % (m.group(2), m.group(1)), s)
    s = re.sub(r"\(((?:rp|sbl):Rom\.\d+\.\d+)\) \(\1\)", r"(\1)", s)
    assert "\x01" not in s and "\x02" not in s, s[:200]
    return s


def _fix(s):
    s = _tag(s)
    return TIERFIX.sub(lambda m: "(%s) [%s]" % (m.group(1), m.group(2).replace(";", ",")), s)


def row(span, parent, ut, conf, lit, rat, refs, alt, signals, notes, frontier):
    rat, alt, notes = _fix(rat), _fix(alt), _fix(notes)
    refs = [_fix(x).replace(";", ",") for x in refs]
    signals = [_fix(x) for x in signals]
    n = len(rows) + 1
    rows.append({"decision_id": "W7-%03d" % n, "book": "Rom", "model_id": "M8_fable", "chunk_index_in_book": n,
                 "span": span, "boundary_rationale": rat, "boundary_evidence_refs": refs,
                 "strongest_rejected_alternative": alt, "literature_type_guess": lit, "confidence": conf,
                 "strong_or_hebrew_tags_used": [], "wj_or_red_letter_considered": False,
                 "frontier_flag_considered": frontier, "non_authorizing": True, "review_status": "pending",
                 "parent_collection": parent, "unit_type": ut, "writer_part": "W7", "writer_decision_id": "W7-%d" % n,
                 "writer_attempt_id": ATT, "observed_substrate_signals": signals, "device_notes": notes,
                 "language": "G"})


# ---------- W7-001 11:33-11:36 ----------
row("Rom.11.33-Rom.11.36", "P25 (Doxology on the depth of God)", "doxology", "high",
    "hymnic doxology with unformulated scriptural questions",
    ("Onset, near side: 11:32 closes the mystery argument on a purpose clause, RP '%s' (rp:Rom.11.32), a summary that leaves no clause open (INFERRED). "
     "Onset, far side: 11:33 opens with the exclamation RP '%s' and no connective (rp:Rom.11.33), a change from argument to praise addressed to no reader (INFERRED); an RP pilcrow stands at 11:33 (EXTRACTED, pmarks_Rom.json rp_paragraph_starts) and informs only (EXTRACTED). "
     "11:33 is an RP/SBLGNT difference verse (EXTRACTED, pmarks_Rom.json): RP '%s', SBLGNT reads '%s' at 11:33, a spelling difference on which no seam rests (MEASURED by slicing). "
     "Interior: 11:34 and 11:35 are questions that carry no citation formula (EXTRACTED: no CITATION family verse in 11:33-36, rom_device_inventory.json), opened by gar at 11:34, so they ground the exclamation and stay with it (INFERRED). "
     "Close: 11:36 carries DOXOLOGY (the auto he doxa and eis tous aionas formulae) and DOXOLOGY_AMEN, RP '%s' and '%s' (EXTRACTED, rom_device_inventory.json), a closing_candidate family on the last verse of the unit (EXTRACTED). "
     "Far side of the close: 12:1 opens on the APPEAL formula with VOCATIVE, RP '%s' (EXTRACTED), so both sides of 11:36/12:1 agree (INFERRED).")
    % (rp(11, 32, -4), rp(11, 33, 0, 2), rp(11, 33, 9, 10), sb(11, 33, 9, 10), rp(11, 36, 11, 14), rp(11, 36, 17, 18), rp(12, 1, 0, 4)),
    ["rp:Rom.11.32 (purpose-clause summary closes P24) (INFERRED)",
     "rp:Rom.11.33 (exclamation onset without connective; RP pilcrow informs only) (EXTRACTED)",
     "sbl:Rom.11.33 (SBLGNT spelling difference at 11:33 disclosed; no seam rests on it) (EXTRACTED)",
     "rp:Rom.11.36 (DOXOLOGY and DOXOLOGY_AMEN close the unit) (EXTRACTED)",
     "rp:Rom.12.1 (APPEAL formula with VOCATIVE on the far side) (EXTRACTED)"],
    ("Rejected: a seam at 11:35/11:36, setting the two questions apart from the doxology proper (INFERRED). Why rejected: 11:36 opens with hoti, which grounds the questions, so 11:36 answers 11:34-35 rather than opening a unit (INFERRED); and a one-verse doxology row would cut a question from its answer (INFERRED). "
     "Also rejected: joining 11:33-36 to the 11:25-32 argument, which the parent seam 11:32/11:33 forbids (EXTRACTED, strategy_plan_Rom.json parents)."),
    ["DOXOLOGY 11:36 (EXTRACTED)", "DOXOLOGY_AMEN 11:36 (EXTRACTED)", "RP pilcrow 11:33 (EXTRACTED)",
     "rp_sbl_differences 11:33 (EXTRACTED)", "APPEAL 12:1 on the far side (EXTRACTED)"],
    ("SBLGNT reads '%s' at 11:33 where RP has '%s' (MEASURED by slicing); 11:33 is a difference verse, not a sign site (EXTRACTED, pmarks_Rom.json). No sign verse lies in 11:33-36 (EXTRACTED, pmarks_Rom.json sbl_variant_sites). "
     "The sources of the scriptural wording in 11:34-35 are not staged and no formula marks them (UNAVAILABLE). "
     "WEB paragraph starts at 11:33 and 11:36 are recorded and drive nothing (EXTRACTED). " + ATTR) % (sb(11, 33, 9, 10), rp(11, 33, 9, 10)),
    False)

# ---------- W7-002 12:1-12:2 ----------
row("Rom.12.1-Rom.12.2", "P26 (The appeal and the gifts)", "paraenesis", "medium_low", "programmatic appeal (exhortation)",
    ("Onset, near side: the row before closes on the doxology and amen at 11:36, the DOXOLOGY_AMEN family (EXTRACTED), so the device-onset rule's closure is met (EXTRACTED, strategy_plan_Rom.json cal_no_onset lists 12:1). "
     "Onset, far side: 12:1 opens with the APPEAL formula and VOCATIVE, RP '%s' (EXTRACTED, rom_device_inventory.json appeal_parakalo_oun_hymas, adelphoi_any); no RP pilcrow stands at 12:1 (EXTRACTED). "
     "Interior: 12:2 opens with kai and, in RP, two infinitives, '%s' and '%s', which continue the infinitive governed by the appeal verb of 12:1 (INFERRED); SBLGNT reads '%s' and '%s' at 12:2, imperatives that stand on their own (MEASURED by slicing; mood labels INFERRED), so in SBLGNT the tie of 12:2 to 12:1 is coordination rather than dependence (INFERRED). Either way 12:2 completes the appeal (INFERRED). "
     "Close: 12:2 ends on the threefold description of what the reader is to test, a closed purpose phrase (INFERRED). Far side: 12:3 opens '%s' with an RP pilcrow (EXTRACTED) and a first-person statement that turns to the measure of each one's thinking (INFERRED); the gar links 12:3 to 12:1-2 as grounds, which is evidence against this seam (INFERRED).")
    % (rp(12, 1, 0, 4), rp(12, 2, 1, 3), rp(12, 2, 6, 8), sb(12, 2, 1, 3), sb(12, 2, 6, 8), rp(12, 3, 0, 2)),
    ["rp:Rom.11.36 (doxology and amen close the row before) (EXTRACTED)",
     "rp:Rom.12.1 (APPEAL formula with VOCATIVE; device onset after a closure) (EXTRACTED)",
     "rp:Rom.12.2 (infinitives dependent on the appeal verb) (INFERRED)",
     "sbl:Rom.12.2 (SBLGNT imperatives at 12:2 disclosed) (EXTRACTED)",
     "rp:Rom.12.3 (lego gar with RP pilcrow; gar is evidence against the seam) (EXTRACTED)"],
    ("Rejected: one row 12:1-12:8, the whole parent (INFERRED). For it: 12:3 opens with gar and so grounds the appeal, and the body stem of 12:1 returns at 12:4 and 12:5 (MEASURED by this lane's stem sweep over RP). Against it: 12:3 turns to a first-person statement about measured thinking and gifts, and 12:3-8 holds the body analogy and the list of gifts as its own subject (INFERRED). "
     "The rival seam 12:2/12:3 is the one §5 records (EXTRACTED, book_strategy_Rom.md), and §7 expects low or medium_low here (EXTRACTED); this row holds medium_low rather than force the seam (INFERRED)."),
    ["APPEAL 12:1 (EXTRACTED)", "VOCATIVE 12:1 (EXTRACTED)", "DOXOLOGY_AMEN 11:36 on the near side (EXTRACTED)",
     "RP pilcrow 12:3 on the far side (EXTRACTED)", "rp_sbl_differences 12:2 (EXTRACTED)",
     "sbl_variant_sites 12:1, 12:2 (EXTRACTED)"],
    ("Sign verses of the span: 12:1, 12:2 (EXTRACTED, pmarks_Rom.json sbl_variant_sites). At 12:1 SBLGNT sets '%s' inside a sign span (MEASURED by slicing); 12:1 is a sign site, not a difference verse (EXTRACTED). "
     "12:2 is a difference verse (EXTRACTED): SBLGNT reads '%s' and '%s' at 12:2 where RP has '%s' and '%s' (MEASURED by slicing). The argument for the unity of 12:1-2 is stated on both readings (INFERRED). "
     "The cultic vocabulary of 12:1 (sacrifice, spiritual service) carries divided reception (INFERRED); it is reported, not adjudicated, and moves no seam (INFERRED). "
     "WEB paragraph starts at 12:1 and 12:3 are recorded and drive nothing (EXTRACTED). " + ATTR)
    % (sb(12, 1, 16, 19), sb(12, 2, 1, 3), sb(12, 2, 6, 8), rp(12, 2, 1, 3), rp(12, 2, 6, 8)),
    True)

# ---------- W7-003 12:3-12:8 ----------
row("Rom.12.3-Rom.12.8", "P26 (The appeal and the gifts)", "paraenesis", "medium_low",
    "exhortation with body analogy and list of gifts",
    ("Onset, near side: 12:2 completes the appeal of 12:1 on its purpose phrase (INFERRED). Onset, far side: 12:3 opens '%s' (rp:Rom.12.3), a first-person statement on the grace given to Paul that addresses each one among the readers and turns to sober thinking measured by faith (INFERRED); an RP pilcrow stands at 12:3 (EXTRACTED) and informs only (EXTRACTED). The gar ties 12:3 back to 12:1-2 (INFERRED), so the seam is weak (INFERRED). "
     "Interior: 12:4 opens '%s', grounding 12:3 with the body analogy (INFERRED); the body stem and the member stem both run 12:4-12:5 (MEASURED, this lane's stem sweep); 12:6 opens '%s', a participle that carries the analogy into the gifts, and the grace stem of 12:3 returns at 12:6 (MEASURED), a link that binds 12:3-8 (INFERRED). "
     "Close: 12:8 ends the list of gifts, RP '%s' (rp:Rom.12.8) (EXTRACTED); its last items are verbless pairs and nothing follows in the list (INFERRED). Far side: 12:9 opens '%s', an asyndetic verbless maxim on a new subject, love (INFERRED), at the parent seam 12:8/12:9 (EXTRACTED, strategy_plan_Rom.json).")
    % (rp(12, 3, 0, 2), rp(12, 4, 0, 2), rp(12, 6, 0, 3), rp(12, 8, -4), rp(12, 9, 0, 3)),
    ["rp:Rom.12.3 (lego gar onset; RP pilcrow informs only) (EXTRACTED)",
     "rp:Rom.12.4-Rom.12.5 (body analogy grounding 12:3) (INFERRED)",
     "sbl:Rom.12.4-Rom.12.5 (SBLGNT readings at 12:4 and 12:5 disclosed) (EXTRACTED)",
     "rp:Rom.12.6 (grace stem of 12:3 returns; list of gifts) (MEASURED)",
     "rp:Rom.12.8 (list of gifts ends) (INFERRED)",
     "rp:Rom.12.9 (asyndetic maxim on love opens the next parent) (INFERRED)"],
    ("Rejected: a seam at 12:5/12:6, giving the body analogy (12:3-5) and the gifts (12:6-8) their own rows (INFERRED). Why rejected: 12:6 opens with a participle and de and has no finite verb of its own in RP (INFERRED, no morphology layer staged), so it hangs on 12:5 and cannot open a unit (INFERRED). "
     "Also rejected: one row 12:1-12:8 (see W7-002) (INFERRED); the gar at 12:3 is the evidence for it and holds this row at medium_low (INFERRED)."),
    ["RP pilcrow 12:3 (EXTRACTED)", "rp_sbl_differences 12:4, 12:5 (EXTRACTED)", "sbl_variant_sites 12:4, 12:5 (EXTRACTED)",
     "parakalo_any substring-only hit at 12:8 (EXTRACTED)", "body and member stems 12:4-12:5 (MEASURED)"],
    ("Sign verses of the span: 12:4, 12:5 (EXTRACTED, pmarks_Rom.json sbl_variant_sites). Difference verses: 12:4 and 12:5 (EXTRACTED). SBLGNT reads '%s' at 12:4 where RP has '%s' (MEASURED) [word order, by slicing], and SBLGNT reads '%s' at 12:5 where RP has '%s' (MEASURED by slicing). No seam rests on either (INFERRED). "
     "The inventory's parakalo_any formula hits 12:8 only as a substring, the participle naming the gift of exhorting, not the appeal formula (EXTRACTED, rom_device_inventory.json substring_only_verses). " + ATTR)
    % (sb(12, 4, 5, 7), rp(12, 4, 5, 7), sb(12, 5, 8, 10), rp(12, 5, 8, 10)),
    True)

# ---------- W7-004 12:9-12:13 ----------
row("Rom.12.9-Rom.12.13", "P27 (Love without hypocrisy: the maxims)", "maxim_series", "medium_low",
    "asyndetic participial maxims",
    ("Onset, near side: 12:8 ends the list of gifts (INFERRED). Onset, far side: 12:9 opens '%s' (rp:Rom.12.9), an asyndetic verbless heading on love, followed by participles (INFERRED); no RP pilcrow at 12:9 (EXTRACTED) and no inventory device (EXTRACTED). "
     "Interior: every verse 12:9-12:13 carries participle-like endings and no finite second-person form, and 12:10-12:13 each open with an article in the dative, as '%s' (MEASURED, this lane's ending sweep over the RP skeleton; the form labels are INFERRED, no morphology layer staged). "
     "Close: 12:13 ends '%s' (rp:Rom.12.13), the last of the dative-headed run (MEASURED). Far side: 12:14 opens '%s', a second-person imperative with a new object, those who persecute (INFERRED); 12:14 and 12:15 carry no participle ending (MEASURED). Against the seam: the pursue stem of 12:13 returns at 12:14 as a catchword (MEASURED), so the two verses are linked (INFERRED).")
    % (rp(12, 9, 0, 3), rp(12, 10, 0, 2), rp(12, 13, -3), rp(12, 14, 0, 4)),
    ["rp:Rom.12.9 (asyndetic verbless maxim onset) (INFERRED)",
     "rp:Rom.12.10-Rom.12.13 (dative-headed participial run) (MEASURED)",
     "rp:Rom.12.14 (imperative with new object; catchword with 12:13 is evidence against) (MEASURED)",
     "sbl:Rom.12.14 (SBLGNT reading at 12:14 disclosed) (EXTRACTED)"],
    ("Rejected: one row for all of 12:9-12:21 (13 verses), reading the maxims as one series framed by the good stem at 12:9 and 12:21 (MEASURED) (INFERRED). Why rejected: §6 asks for a split at a text signal and the change of form at 12:14 is one (MEASURED); the frame is recorded as evidence for the parent, not against these rows (INFERRED). "
     "Also rejected: 12:9-12:16 as one row, since participles resume at 12:16 (MEASURED); the 12:14-15 imperatives and infinitives interrupt the run and are kept apart (INFERRED)."),
    ["asyndeton at 12:9 (INFERRED)", "participle endings 12:9-12:13 (MEASURED)",
     "no inventory device in 12:9-12:13 (EXTRACTED)", "pursue stem 12:13 and 12:14 (MEASURED)"],
    ("No sign verse and no difference verse in 12:9-12:13 (EXTRACTED, pmarks_Rom.json). §7 lists 12:9-12:21 among the regions of asyndetic maxims expected to yield low or medium_low rows (EXTRACTED, book_strategy_Rom.md). "
     "The neighbouring 12:14 is a difference verse: SBLGNT reads '%s' at 12:14 where RP has '%s' (MEASURED by slicing); the catchword argued above stands in both (MEASURED). " + ATTR)
    % (sb(12, 14, 0, 3), rp(12, 14, 0, 4)),
    True)

# ---------- W7-005 12:14-12:16 ----------
row("Rom.12.14-Rom.12.16", "P27 (Love without hypocrisy: the maxims)", "maxim_series", "low",
    "imperative and infinitive maxims",
    ("Onset: 12:14 opens '%s' (rp:Rom.12.14), a second-person imperative after the participial run 12:9-13 (MEASURED, ending sweep; labels INFERRED), with a new object, persecutors (INFERRED); no RP pilcrow at 12:14 (EXTRACTED). The pursue stem links 12:13 and 12:14 (MEASURED), which weakens the seam (INFERRED). "
     "Interior: 12:15 carries two infinitives, '%s' in RP (rp:Rom.12.15), and SBLGNT reads '%s' at 12:15 without the kai (MEASURED by slicing); 12:16 opens on likemindedness toward one another (INFERRED). "
     "Close: 12:16 ends on the imperative '%s' (rp:Rom.12.16), a second finite imperative that answers the imperatives of 12:14 (INFERRED). Far side: 12:17 opens '%s', an asyndetic prohibition on returning evil, and the evil stem runs from 12:17 to 12:21 and nowhere earlier in P27 (MEASURED), a frame (INFERRED). Against the seam: participles run on from 12:16 into 12:17-12:19 (MEASURED), so form does not mark 12:16/12:17 (INFERRED).")
    % (rp(12, 14, 0, 4), rp(12, 15, 0, 5), sb(12, 15, 0, 4), rp(12, 16, 13, 16), rp(12, 17, 0, 4)),
    ["rp:Rom.12.14 (imperative onset after participial run) (MEASURED)",
     "sbl:Rom.12.14-Rom.12.15 (SBLGNT readings at 12:14 and 12:15 disclosed) (EXTRACTED)",
     "rp:Rom.12.16 (finite imperative closes) (INFERRED)",
     "rp:Rom.12.17 (evil stem opens the 12:17-21 frame) (MEASURED)"],
    ("Rejected: 12:14-12:21 as one row of 8 verses, read as one series on the response to hostility (persecutors at 12:14, evil repaid at 12:17, vengeance at 12:19, the enemy at 12:20) (INFERRED). For it: the hostility theme opens at 12:14 and returns at 12:17, and 12:15-16 interrupt it with in-group maxims (INFERRED). Against it: the evil stem frames 12:17-12:21 exactly (MEASURED). "
     "Both readings are close (INFERRED); this row is held at low and the seam goes to review (INFERRED)."),
    ["imperatives 12:14, 12:16 (MEASURED)", "no participle endings 12:14-12:15 (MEASURED)",
     "sbl_variant_sites 12:14, 12:15 (EXTRACTED)", "rp_sbl_differences 12:14, 12:15 (EXTRACTED)"],
    ("Sign verses of the span: 12:14, 12:15 (EXTRACTED, pmarks_Rom.json sbl_variant_sites). Difference verses: 12:14 and 12:15 (EXTRACTED). At 12:14 SBLGNT reads '%s' and lacks the pronoun RP carries in '%s' (MEASURED by slicing); at 12:15 SBLGNT reads '%s' with no kai before the second infinitive (MEASURED). No seam rests on either (INFERRED). "
     "A WEB paragraph start at 12:14 is recorded and drives nothing (EXTRACTED). " + ATTR)
    % (sb(12, 14, 0, 3), rp(12, 14, 0, 4), sb(12, 15, 0, 4)),
    True)

# ---------- W7-006 12:17-12:21 ----------
row("Rom.12.17-Rom.12.21", "P27 (Love without hypocrisy: the maxims)", "maxim_series", "medium_low",
    "maxims on non-retaliation with scriptural citation",
    ("Onset: 12:17 opens '%s' (rp:Rom.12.17), an asyndetic prohibition on returning evil (INFERRED); no RP pilcrow (EXTRACTED). "
     "Interior: 12:19 carries the vocative '%s' and the CITATION formula '%s', with the quotation closing on '%s' (EXTRACTED, rom_device_inventory.json gegraptai_gar, legei_kyrios); the citation stays in the row of the argument it serves (EXTRACTED, §2 ruling 2). 12:20 opens in RP '%s', and SBLGNT reads '%s' at 12:20 (MEASURED by slicing): RP draws an inference, SBLGNT sets a contrast with 12:19a (INFERRED). "
     "Close: 12:21 returns to the second-person singular imperative in the writer's own voice, '%s' (rp:Rom.12.21), and its evil and good stems answer 12:17 and 12:9 (MEASURED), closing the series on an antithesis (INFERRED). Far side: 13:1 opens '%s', an asyndetic third-person imperative on a new subject, the authorities (INFERRED), at the parent seam 12:21/13:1 (EXTRACTED).")
    % (rp(12, 17, 0, 4), rp(12, 19, 3, 4), rp(12, 19, 9, 11), rp(12, 19, 15, 17), rp(12, 20, 0, 2), sb(12, 20, 0, 2), rp(12, 21, 5, 12), rp(13, 1, 0, 5)),
    ["rp:Rom.12.17 (asyndetic prohibition; evil stem opens) (MEASURED)",
     "rp:Rom.12.19 (CITATION formula gegraptai gar; legei kyrios) (EXTRACTED)",
     "rp:Rom.12.20 (RP inferential connective) (EXTRACTED)",
     "sbl:Rom.12.20 (SBLGNT contrastive connective inside a sign span) (EXTRACTED)",
     "rp:Rom.12.21 (antithesis closes in the writer's own voice) (INFERRED)",
     "rp:Rom.13.1 (asyndetic imperative on a new subject) (INFERRED)"],
    ("Rejected: a seam at 12:19/12:20 or 12:20/12:21, setting the citation apart (INFERRED). Why rejected: a citation stays with the argument it serves (EXTRACTED, §2 ruling 2), and 12:20 continues the scriptural wording of 12:19 with a connective in both witnesses (MEASURED); 12:21 is too short to stand alone and concludes the series (INFERRED). "
     "Also rejected: 12:14-12:21 as one row (see W7-005), held as the rival of this row's opening seam (INFERRED)."),
    ["CITATION 12:19 (EXTRACTED)", "vocative agapetoi 12:19, not a VOCATIVE family member (EXTRACTED)",
     "rp_sbl_differences 12:20 (EXTRACTED)", "sbl_variant_sites 12:20 (EXTRACTED)", "evil stem 12:17 and 12:21 (MEASURED)"],
    ("Sign verse of the span: 12:20 (EXTRACTED, pmarks_Rom.json sbl_variant_sites). Difference verse: 12:20 (EXTRACTED): RP '%s', SBLGNT '%s' inside a sign span (MEASURED by slicing); the strategy names this connective difference among the seam-near differences (EXTRACTED, book_strategy_Rom.md §7). "
     "Voice extent, contested: the quotation formula at 12:19 introduces wording that ends on the speaker formula in 12:19 (EXTRACTED); whether 12:20 is a second scriptural quotation without formula or Paul's application is not measurable here, since its source text is not staged (UNAVAILABLE); the row holds 12:19-20 together either way and decides neither extent (INFERRED). The source of the 12:19 wording is not staged (UNAVAILABLE). "
     "The vocative at 12:19 lies outside the VOCATIVE family's verse list (EXTRACTED) and opens nothing (INFERRED). A WEB paragraph start at 12:21 is recorded and drives nothing (EXTRACTED). " + ATTR)
    % (rp(12, 20, 0, 2), sb(12, 20, 0, 2)),
    True)

# ---------- W7-007 13:1-13:7 ----------
row("Rom.13.1-Rom.13.7", "P28 (The governing authorities)", "paraenesis", "medium", "exhortation with an inferential chain",
    ("Onset, near side: 12:21 closes the maxims on an antithesis (INFERRED). Onset, far side: 13:1 opens '%s' (rp:Rom.13.1), an asyndetic third-person imperative on a new subject, the authorities (INFERRED); no RP pilcrow at 13:1 (EXTRACTED). The authority stem runs 13:1-13:3 and the subjection stem returns at 13:5 (MEASURED, this lane's stem sweep). "
     "13:1 is a difference verse: RP '%s', SBLGNT reads '%s' at 13:1 (MEASURED by slicing); the onset rests on the opening clause, which both print (MEASURED). "
     "Interior: an inferential chain holds the verses together: '%s' at 13:2, which SBLGNT reads as well at 13:2, the two differing only later in the verse (MEASURED); '%s' at 13:5 (EXTRACTED); the INFERENTIAL dia touto at 13:6, '%s' (EXTRACTED, rom_device_inventory.json dia_touto); each is tested as a conclusion of what precedes and reads as one (INFERRED), so none opens a row (INFERRED). "
     "Close: 13:7 opens in RP '%s', a conclusion that renders to all their dues (INFERRED); SBLGNT reads '%s' at 13:7, with no oun (MEASURED by slicing), so the conclusion is marked by a connective in RP only (MEASURED). Far side: 13:8 opens '%s', an asyndetic prohibition (INFERRED) with an RP pilcrow (EXTRACTED); the debt stem of 13:7 returns at 13:8 (MEASURED), a word link that is evidence against the seam (INFERRED). The seam 13:7/13:8 is graded C (EXTRACTED, book_strategy_Rom.md §5), which caps this row at medium (EXTRACTED, C10).")
    % (rp(13, 1, 0, 5), rp(13, 1, -9, -2), sb(13, 1, -7, -2), rp(13, 2, 0, 1), rp(13, 5, 0, 3), rp(13, 6, 0, 6), rp(13, 7, 0, 5), sb(13, 7, 0, 4), rp(13, 8, 0, 3)),
    ["rp:Rom.13.1 (asyndetic imperative on a new subject) (INFERRED)",
     "sbl:Rom.13.1-Rom.13.3 (SBLGNT readings at 13:1, 13:2 and 13:3 disclosed) (EXTRACTED)",
     "rp:Rom.13.6 (INFERENTIAL dia touto, tested as a conclusion) (EXTRACTED)",
     "rp:Rom.13.7 (RP conclusion with oun) (MEASURED)",
     "sbl:Rom.13.7 (SBLGNT lacks oun at 13:7) (EXTRACTED)",
     "rp:Rom.13.8 (asyndetic prohibition; RP pilcrow informs only; debt-stem link) (EXTRACTED)"],
    ("Rejected: a seam at 13:5/13:6, opening a row on the INFERENTIAL dia touto with the taxes of 13:6-7 (INFERRED). Why rejected: dia touto with gar at 13:6 reads first as a conclusion and grounds what precedes (INFERRED), the cal_no_onset rule asks for a closure of the row before, and 13:5 closes no unit (INFERRED); a two-verse 13:6-7 row would also cut the render-to-all list from its grounds (INFERRED). "
     "Also rejected: carrying 13:8 into this row on the debt stem (MEASURED), forbidden by the parent seam 13:7/13:8 (EXTRACTED); that seam's C grade is why this row holds medium (EXTRACTED)."),
    ["INFERENTIAL 13:6 (EXTRACTED)", "authority stem 13:1-13:3 (MEASURED)", "debt stem 13:7 and 13:8 (MEASURED)",
     "rp_sbl_differences 13:1, 13:2, 13:3, 13:7 (EXTRACTED)", "sbl_variant_sites 13:1, 13:3, 13:7 (EXTRACTED)",
     "RP pilcrow 13:8 on the far side (EXTRACTED)"],
    ("Sign verses of the span: 13:1, 13:3, 13:7 (EXTRACTED, pmarks_Rom.json sbl_variant_sites). Difference verses: 13:1, 13:2, 13:3, 13:7 (EXTRACTED). "
     "At 13:2 RP prints '%s' and SBLGNT reads '%s' (MEASURED) [spelling, by slicing]. At 13:3 RP prints '%s' and SBLGNT reads '%s' inside a sign span (MEASURED by slicing); SBLGNT keeps a Greek question mark in 13:3, which this row does not quote (EXTRACTED, TOOLKIT.md). "
     "13:1-7 carries divided political-theological reception and an interpolation theory (INFERRED); both are metadata, reported and not adjudicated, and move no seam (INFERRED). A WEB paragraph start at 13:1 is recorded and drives nothing (EXTRACTED). " + ATTR)
    % (rp(13, 2, -1), sb(13, 2, -1), rp(13, 3, 5, 9), sb(13, 3, 5, 9)),
    False)

# ---------- W7-008 13:8-13:10 ----------
row("Rom.13.8-Rom.13.10", "P29 (Love's debt and the time)", "paraenesis", "medium_low",
    "exhortation on love as fulfilment of the law, with commandment citation",
    ("Onset, near side: 13:7 concludes the render-to-all list (INFERRED). Onset, far side: 13:8 opens '%s' (rp:Rom.13.8), an asyndetic prohibition (INFERRED); an RP pilcrow stands at 13:8 (EXTRACTED) and informs only (EXTRACTED). Against the seam: the debt stem of 13:7 returns at 13:8 (MEASURED); the parent seam 13:7/13:8 is graded C (EXTRACTED, book_strategy_Rom.md §5). "
     "13:8 is a difference verse: RP '%s', SBLGNT reads '%s' at 13:8, word order inside a sign span (MEASURED by slicing). "
     "Interior: 13:9 carries a citation form the families do not carry (REPORTED from book_strategy_Rom.md §2 sweep), with the commandments and the summary '%s' (rp:Rom.13.9); SBLGNT reads '%s' at 13:9 where RP has '%s' (MEASURED by slicing). "
     "Close: 13:10 ends '%s' (rp:Rom.13.10), an oun conclusion whose law and fulfilment stems answer the law stem and the verb of fulfilling at 13:8 (MEASURED), an inclusio (INFERRED). Far side: 13:11 opens '%s' with an RP pilcrow (EXTRACTED) and turns to the time and to night and day (INFERRED); kai touto links back, which is evidence against that seam (INFERRED).")
    % (rp(13, 8, 0, 3), rp(13, 8, 5, 8), sb(13, 8, 5, 8), rp(13, 9, 22, 25), sb(13, 9, 15, 20), rp(13, 9, 15, 20), rp(13, 10, 7, 12), rp(13, 11, 0, 5)),
    ["rp:Rom.13.8 (asyndetic prohibition; RP pilcrow informs only; C-graded seam) (EXTRACTED)",
     "sbl:Rom.13.8-Rom.13.9 (SBLGNT readings at 13:8 and 13:9 disclosed) (EXTRACTED)",
     "rp:Rom.13.9 (citation form outside the families, from the strategy sweep) (REPORTED)",
     "rp:Rom.13.10 (oun conclusion; inclusio with 13:8) (MEASURED)",
     "rp:Rom.13.11 (kai touto with RP pilcrow; rival seam) (EXTRACTED)"],
    ("Rejected: one row 13:8-13:14, the whole parent, reading kai touto at 13:11 as a continuation of the love command (INFERRED). For it: kai touto has no verb and refers back (INFERRED). Against it: 13:11-14 changes subject to the time, with its own night-and-day frame (MEASURED, this lane's stem sweep: the day stem at 13:12 and 13:13, the clothing stem at 13:12 and 13:14). "
     "Also rejected: moving 13:8 into 13:1-7 on the debt link (MEASURED), forbidden by the parent seam (EXTRACTED). The C grade of 13:7/13:8 and the rival 13:10/13:11 (EXTRACTED, §5) hold this row at medium_low (INFERRED)."),
    ["RP pilcrow 13:8 (EXTRACTED)", "citation form 13:9 from the strategy sweep (REPORTED)",
     "law stem 13:8 and 13:10 (MEASURED)", "rp_sbl_differences 13:8, 13:9 (EXTRACTED)",
     "sbl_variant_sites 13:8, 13:9 (EXTRACTED)", "RP pilcrow 13:11 on the far side (EXTRACTED)"],
    ("Sign verses of the span: 13:8, 13:9 (EXTRACTED, pmarks_Rom.json sbl_variant_sites). Difference verses: 13:8, 13:9 (EXTRACTED); the readings are stated in the rationale (MEASURED by slicing). "
     "The source texts of the commandments and of the love command quoted at 13:9 are not staged (UNAVAILABLE). 13:9 carries a WEB footnote, which drives nothing (EXTRACTED). A WEB paragraph start at 13:8 is recorded and drives nothing (EXTRACTED). " + ATTR),
    True)

# ---------- W7-009 13:11-13:14 ----------
row("Rom.13.11-Rom.13.14", "P29 (Love's debt and the time)", "paraenesis", "medium_low",
    "eschatological exhortation (night and day)",
    ("Onset, near side: 13:10 closes on an oun conclusion whose stems answer 13:8 (MEASURED), an inclusio (INFERRED). Onset, far side: 13:11 opens '%s' (rp:Rom.13.11), an elliptical kai touto that refers back (INFERRED), then a new subject, the time and waking from sleep (INFERRED); an RP pilcrow stands at 13:11 (EXTRACTED) and informs only (EXTRACTED). "
     "13:11 is a difference verse: RP '%s', SBLGNT reads '%s' at 13:11, a different pronoun and order inside a sign span (MEASURED by slicing). "
     "Interior: 13:12 opens '%s' and draws the first-person plural hortatory '%s' (rp:Rom.13.12) (EXTRACTED); SBLGNT reads '%s' at 13:12 (MEASURED by slicing). 13:13 continues with '%s' (rp:Rom.13.13), and the day stem binds 13:12-13 (MEASURED). "
     "Close: 13:14 opens '%s' (rp:Rom.13.14) and its clothing verb answers the clothing verb of 13:12 (MEASURED), closing the time exhortation (INFERRED); SBLGNT reads '%s' at 13:14, the same words with the elision written out (MEASURED). Far side: 14:1 opens '%s', a new subject, the one weak in faith, with de (INFERRED), at the parent and part seam 13:14/14:1 (EXTRACTED).")
    % (rp(13, 11, 0, 5), rp(13, 11, 6, 9), sb(13, 11, 6, 9), rp(13, 12, 0, 7), rp(13, 12, 7, 9), sb(13, 12, 7, 9), rp(13, 13, 3, 5), rp(13, 14, 0, 2), sb(13, 14, 0, 2), rp(14, 1, 0, 5)),
    ["rp:Rom.13.11 (kai touto; RP pilcrow informs only) (EXTRACTED)",
     "sbl:Rom.13.11-Rom.13.12 (SBLGNT readings at 13:11 and 13:12 disclosed) (EXTRACTED)",
     "rp:Rom.13.12-Rom.13.13 (day stem) (MEASURED)",
     "rp:Rom.13.14 (clothing verb answers 13:12) (MEASURED)",
     "sbl:Rom.13.14 (SBLGNT reading at 13:14 disclosed) (EXTRACTED)",
     "rp:Rom.14.1 (new subject with de opens the next parent) (INFERRED)"],
    ("Rejected: no seam at 13:10/13:11, one row for 13:8-13:14 (see W7-008) (INFERRED); the rival is recorded in §5 (EXTRACTED) and §7 expects 13:8-13:14 to yield low or medium_low rows (EXTRACTED). Why rejected: the time subject and the night-and-day frame (MEASURED stems) give 13:11-14 its own onset and close (INFERRED). "
     "Also rejected: a seam at 13:12/13:13 (INFERRED); the day stem binds 13:12 and 13:13 (MEASURED) and 13:13 continues the hortatory of 13:12 (INFERRED)."),
    ["RP pilcrow 13:11 (EXTRACTED)", "day stem 13:12-13:13 (MEASURED)", "clothing stem 13:12 and 13:14 (MEASURED)",
     "rp_sbl_differences 13:11, 13:12, 13:14 (EXTRACTED)", "sbl_variant_sites 13:11, 13:12 (EXTRACTED)"],
    ("Sign verses of the span: 13:11, 13:12 (EXTRACTED, pmarks_Rom.json sbl_variant_sites). Difference verses: 13:11, 13:12, 13:14 (EXTRACTED); the readings are stated in the rationale (MEASURED by slicing). At 13:12 SBLGNT also reads '%s' where RP has '%s' (MEASURED by slicing). "
     "A WEB paragraph start at 13:11 is recorded and drives nothing (EXTRACTED). " + ATTR)
    % (sb(13, 12, 13, 15), rp(13, 12, 13, 15)),
    True)

out = sys.argv[1] if len(sys.argv) > 1 else "W7_rows.work.jsonl"
with open(out, "w", encoding="utf-8", newline="\n") as f:
    for r in rows:
        f.write(json.dumps(r, ensure_ascii=False) + "\n")
print(len(rows), out)
