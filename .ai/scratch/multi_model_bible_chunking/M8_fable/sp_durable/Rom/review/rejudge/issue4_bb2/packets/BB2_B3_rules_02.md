# Rulings that bind all nine parts (2 of 2)

## Amendment N3
amends_ruling_sha256: f204142fba4e8d6fa5291af4c15b1725e16431b7154a694c61fada679724e979
class_id: N
rule: N-3
disposition: replaced
rule_text: N-3 (replaced). The qualifiers :near, :far, :interior and :merge inside a boundary_evidence_refs tag are a closed token vocabulary defined by DEF-A4-ARGUED clause 6 v2 and verified by check_role_tokens.py; they are not prose and N-1 does not govern them. They keep the clause's sense, which is relative to the unit: on WARRANT-onset :near is the row's first verse and :far the verse before it; on WARRANT-close :near is the row's last verse and :far the verse after it; on WARRANT-rival :near is the candidate onset verse and :far the verse behind it. No row's tag is changed to fit N-1. N-1 and N-2 govern prose only. So that one row never carries the two senses side by side, the prose of a row never uses the words 'near side' or 'far side' of its own opening edge or of a rival seam, where the token's sense is the reverse of N-1: there it writes 'the verse before the seam' and 'the verse after the seam' (N-2). For a closing edge the two senses agree and either wording may stand. A row adds no sentence explaining the tags. The validator_change given under class N in the amended ruling is withdrawn: the suite's role_tokens member already verifies the tags.
reason: The first N-3 rested on a stated premise that the tags had no definition and were free to follow N-1. The premise is false. The tags are a defined vocabulary with a face derived by code from the verse and the row's span, the suite treats a mismatch as hard RED, and the same definition serves other books. A tag is a machine-checked token whose meaning is fixed by its definition; a prose word is read by a person in the sense section 2 of the strategy gives it. They are different registers, and one rule for both was a mistake of mine, not a defect in the tool. Keeping N-3 would mean redefining clause 6 v2 and retagging every book that uses it, to remove a clash that exists only where prose and tag meet in one row, and that the prose can avoid by N-2's plain wording at no cost to any reader. The unit-relative sense is also the better one for a token: it lets the face be derived from (verse, span) with no knowledge of which row is speaking. The measured result of applying the first N-3 confirms it broke a working gate and repaired nothing.
- evidence:
  - MEASURED (s8_amend.py): check_role_tokens.py sha256 e3096b09...2596863b matches; its docstring holds the clause's words 'the seam verse inside the unit' for :near and 'the adjacent verse across the seam' for :far; its code derives, for WARRANT-onset, near when the verse is the row's first verse and far when it is the verse before it, and for WARRANT-close, near when it is the last verse and far when it is the verse after it; a rival's candidate onset verse must be :near and the verse behind it :far (lines 4-12, 129-139, 168-170, read)
  - MEASURED (s8_amend.py): run_validator_suite.py sha256 9c3f207f...049ad6ad9e matches and counts role_tokens status FLAGS or ERROR as hard (line 140, read by search)
  - MEASURED (s8_amend.py): the installed ruling sha256 f204142f...9724e979 matches and its class N rule_text holds the first N-3
  - MEASURED (s7_reports.py, s8_amend.py; report digests matched): role_tokens is FLAGS with 22 flags on the swapped W2, FLAGS with 27 on the swapped W4, and GREEN with 0 on the landed W2; every flag on the swapped files is one of: qualifier :far but the verse against the span derives :near; qualifier :near but the verse against the span derives :far; the rival's candidate onset verse is :near and the verse behind it :far - this entry has :far
  - INFERRED from the code read above: on a closing edge the token's sense and N-1 name the same verses (near is the row's last verse, before the seam), and on an opening edge and a rival they are reversed
  - REPORTED by the coordinator, not measured (this lane sees no rows file): 49 tags were swapped in W2 and W4; the part validator stayed GREEN; a trial copy of W3 behaved the same; on the landed rows of all nine parts all 83 onset tags and all 35 rival tags use the tool's sense and all 84 close tags satisfy both
w2_w4_instruction: Reverse the N-3 swaps in W2 and W4 exactly: every qualifier the sweep changed returns to its landed value, and nothing else in those rows moves because of N-3. Prove it two ways before anything further is built on those files: each restored boundary_evidence_refs entry is byte-equal to the landed entry, and role_tokens returns to GREEN with 0 flags on both parts. Any other change made in the same pass under a different class ruling stands on its own ruling and is not reversed by this one. Discard the trial copy of W3.
orchestrator_sweep_instruction: No tag sweep is run on any part: the sweep the first N-3 allowed is cancelled. The fix-up instruction of class N is narrowed to prose: where a row's prose uses 'near side' or 'far side' of its own opening edge or of a rival seam, replace the words with 'the verse before the seam' or 'the verse after the seam'; that is an exact correction for the part BOSS and needs no writer. The part validator gains no near/far check. The suite, with role_tokens as a hard member, is run on every part after its corrections and must be GREEN before the part is accepted; the part validator's GREEN alone is not enough, as this case showed.
- for_end_review:
  [1]
    question_id: N
    what: Whether the campaign should rename the clause 6 v2 face qualifiers (for instance to words that cannot be read as the strategy's near side and far side) in a later version of the definition and its tool, for all books at once.
    why: The clash is between a campaign-wide token vocabulary and one book's strategy wording. This amendment removes it from the rows by prose wording; renaming the tokens is a change to a shared definition and tool that other books use, and is not a Romans class ruling.
  [2]
    question_id: N
    what: The briefs of the class BOSS and of the part BOSSes did not pin check_role_tokens.py or the suite, and the part validator cannot see a tag fault.
    why: A ruling on tags was made blind to their definition and its damage passed the only validator the ruling named. Whether a boss brief that may rule on a checked field must pin the tool that checks it is a method question.

## Amendment NG2
amends_ruling_sha256: f204142fba4e8d6fa5291af4c15b1725e16431b7154a694c61fada679724e979
- also_amends:
  ruling_TB_BOOK_N3_amendment.json: 2622a16f75b135355c61f9b48d216fabf638bcf0206bebbab43f9626f0396fe4
question: NG2: for each of the six sentence families behind the whole-book ngram7 RED, is it a tool question or a row question, and what exactly is done; and N-3 prose: what is done in accepted rows that use 'near side' or 'far side'.
principle: ngram7 counts templated authored prose. Two things are not that: a statement whose exact words a ruling fixed for every row, and the frame of a row-specific extracted fact or list (apparatus, as the tool already treats citation refs and the attribution line). Those are masked by exact literal, and everything round them is still counted. A sentence that only repeats a campaign rule or explains the validator, the same in every row and carrying nothing of the row, is the thing the gate exists to catch; it is removed from the rows, never masked.
- families:
  [1]
    id: F1 reception
    disposition: tool
    ruling: Mask the exact R-3 statement in ngram7; change no row.
    reason: The words are mine: rule R-3 of the installed ruling told every row holding a rule-7 passage to state exactly this, and the fix-ups carried it out. A row that obeyed a verbatim ruling has not templated its prose. Rewording it row by row to slip under a counter would be salting, and would break the uniform statement the ruling wanted. The mask is the full statement, not its short tail, so the three other forms in the family (W1-008, W3-010, W4-006) stay counted.
    - evidence:
      - MEASURED: the literal stands in 23 rows (s11_look.py); 11 of the 27 offending grams are its grams (installed tool on the private book copy: 27 offenders, worst 24)
      - installed ruling, class R, rule_text R-3 (read in the first execution)
  [2]
    id: F2 bare locations
    disposition: tool
    ruling: Mask the exact label words 'as bare locations' and the exact pointer 'pmarks_Rom.json sbl_variant_sites' in ngram7; change no row.
    reason: The sentence is the frame of a list the writer brief requires in device_notes (the sign verses of the span, as bare C:V) and the part validator's C5 checks; its content, the verses, differs by row. The writers of different parts echoed the brief's words, which is why the cross-part gram exists. The list must stay in every row that has it. Making the 21 forms one form is a wording matter for the end review, not a cure the gate needs.
    - evidence:
      - MEASURED: 'as bare locations' stands in device_notes of 34 rows before and after the row rule; grams of this frame: 18, 13, 13, 13, 13 and 10 rows
      - writer template lines 188-189 and validator C5(b) (read in the first execution)
  [3]
    id: F3 sign only
    disposition: rows
    ruling: Remove the sentence from device_notes in the 16 rows that carry it (9 of W4, 7 of W9); mask nothing.
    reason: It restates strategy section 8 rule 3 (a sign marks a variant site only) in every row of two parts, says nothing of the row, and is not a disclosure the strategy or the brief asks for. That is templated prose, and a mask for it would hide exactly what the gate guards against. The sentence is true; it is removed because it is repetition, not because it is wrong. The sign-site list beside it stays.
    - evidence:
      - MEASURED: W4 form in 9 rows, W9 clause in 7 rows (s11_look.py, s12_proof.py); 5 grams at 16 rows
      - strategy section 8 rule 3; writer template device_notes line (what is to be disclosed)
  [4]
    id: F4 pilcrow
    disposition: tool
    ruling: Mask the exact words 'RP pilcrow stands at' in ngram7; change no row.
    reason: The clause records a mark-layer fact whose verse differs by row, in a form the validator's C8 pilcrow check forces (a pilcrow clause must carry EXTRACTED). It is apparatus inside boundary_rationale. The three words 'and informs only' repeat rule 3 and are true; removing them would not cure the RED (the fact frame with the tier word before it would still be shared) and would touch 24 accepted rationales through seven part amendments for no gain in truth, so they stay and go to the end review as wording.
    - evidence:
      - MEASURED: the literal stands in boundary_rationale of 44 rows; grams at 15, 14 and 11 rows
      - validator lines 395-403 (read in the first execution): a clause naming a pilcrow must carry EXTRACTED
  [5]
    id: F5 licence
    disposition: rows
    ruling: Remove both sentences from device_notes in the 14 rows that carry one (5 of W3, 9 of W4); mask nothing.
    reason: Rule A-2 of the installed ruling already says the attribution line carries no explaining sentence; these should have gone in the class A sweep. Are they still true? Yes, both: in all 86 rows the inventory's line stands once and last in device_notes, in all 14 rows the sentence stands directly before it, and the line carries no tier word. But each explains the validator's behaviour to the reader and says nothing about the text, and the first tiers a classification EXTRACTED. They are removed as superseded, not as false.
    - evidence:
      - MEASURED (s11_look.py): attribution line once and at the end of device_notes in 86 of 86 rows; form 1 in 5 rows and form 2 in 9 rows, each directly before the line; 1 gram at 14 rows
      - installed ruling, class A, rule_text A-2
  [6]
    id: F6 difference
    disposition: tool
    ruling: Mask the exact label 'RP/SBLGNT difference verses in the span' in ngram7; change no row.
    reason: The frame of a row-specific extracted list, as F2. One gram, at exactly the gate (9 rows of W4 and W8-001). The list is useful and true and stays.
    - evidence:
      - MEASURED: the literal stands in device_notes of 10 rows; 1 gram at 10 rows
- row_rule:
  field: device_notes
  applies_to: every row in which the old form occurs; each old form must occur exactly once in the field or the sweep stops
  - steps:
    [1]
      old: The attribution line closing these notes is a licence statement, not a claim (EXTRACTED).
      new: 
      rows: 5
    [2]
      old: The attribution line that follows is a licence statement, not a claim, and its first clause carries no tier word for that reason (INFERRED).
      new: 
      rows: 9
    [3]
      old: A sign marks a variant site only and drives no seam (INFERRED) (rule of strategy §2).
      new: 
      rows: 9
    [4]
      old: ; a sign marks a variant site only and drives no seam here (INFERRED).
      new: .
      rows: 7
  spacing: For the three removals: if the old form is followed by one space, remove the form and that space; otherwise, if it is preceded by one space, remove that space and the form; otherwise remove the form alone. The fourth step is a plain replacement. Nothing else in the field moves.
  result: 21 field changes in 21 rows; the exact old and new field values are in ng2_row_changes.json (sha256 4167e6ef04ae623c47dac70e4838d5630e6a66f55ee7ed0922a2a29cbd9c6be1), made by s12_proof.py from this rule
- tool_rule:
  tool: Rom/tools/ngram7.py
  - what_is_masked:
    - traditions that hold each reading are not named, because no reception source is staged (UNAVAILABLE)
    - as bare locations
    - RP pilcrow stands at
    - RP/SBLGNT difference verses in the span
    - pmarks_Rom.json sbl_variant_sites
  how: Each exact, case-sensitive occurrence of a literal is replaced by a SEGMENT BREAK before grams are built, by the same mechanism and in the same pattern as the device keys, the licence strings and the attribution lines: the literals join the alternation, so no gram touches or bridges one. Nothing is matched by pattern, stem or case-folding. The row-id key, the gate of 10, the excluded fields and every other narrowing stay as they are.
  no_longer_caught: a 7-gram that includes a token of one of the five exact literals
  still_caught: every gram of authored words on either side of a break; any templated sentence of seven or more words that holds no literal; any salted, shortened, re-cased or reworded form of a literal, which is not matched and counts as prose; and the unmasked words of a label together with a neighbour the rows share
  - must_fail:
    [1]
      case: ten rows share a salted R-3 ('The traditions holding each reading are not named here, since no reception source is staged (UNAVAILABLE).')
      - measured:
        status: RED
        offenders: 11
        - worst:
          rows: 10
          gram: traditions holding each reading are not named
    [2]
      case: ten rows share R-3 without its tier word
      - measured:
        status: RED
        offenders: 10
        - worst:
          rows: 10
          gram: traditions that hold each reading are not
    [3]
      case: ten rows share an authored sentence with no literal
      - measured:
        status: RED
        offenders: 10
        - worst:
          rows: 10
          gram: weighed from both sides and rests on
    [4]
      case: ten rows share an authored sentence that ends in the pilcrow literal
      - measured:
        status: RED
        offenders: 9
        - worst:
          rows: 10
          gram: weighed from both sides and rests on
    [5]
      case: ten rows share a reworded sign-site label ('as a bare location list')
      - measured:
        status: RED
        offenders: 11
        - worst:
          rows: 10
          gram: the span given here as a bare
  - must_pass:
    [1]
      case: ten rows whose only shared words are the exact R-3 statement
      - measured:
        status: GREEN
        offenders: 0
        - worst:
          rows: 1
          gram: row jjj speaks of matter vvvv alone
    [2]
      case: ten rows whose only shared words are an exact sign-site label and an exact pilcrow clause
      - measured:
        status: GREEN
        offenders: 0
        - worst:
          rows: 1
          gram: row jjj speaks of matter vvvv alone
  - known_limit:
    case: the six words before 'as bare locations' in one label form, with one shared word before them, still make a gram: ten rows opening the label after the same word are RED
    - measured:
      status: RED
      offenders: 1
      - worst:
        rows: 10
        gram: alone sblgnt sign verses in the span
    why_kept: the mask is deliberately the smallest literal; it was not widened to make this pass
  each_literal_needed: with any one literal left out the changed book is RED again: traditions that hold each reading are no -> RED, 11 offenders; as bare locations -> RED, 4 offenders; RP pilcrow stands at -> RED, 3 offenders; RP/SBLGNT difference verses in the span -> RED, 1 offenders; pmarks_Rom.json sbl_variant_sites -> RED, 1 offenders
  install: through the guarded install with harness arms and one blind confirm, as the coordinator describes; the fixtures above are the arms
- proof:
  method: s12_proof.py on a private copy of the 86-row book (sha256 2c5db2f4...dd804b2b), a private copy of ngram7.py with the five literals added and only its two paths repointed, and a private copy of the suite that runs that ngram7 and every other member from SP unchanged; nothing was written under SP
  - installed_tool_unchanged_book:
    status: RED
    offending_grams: 27
    - worst_reuse:
      rows: 24
      gram: because no reception source is staged unavailable
  - installed_tool_rows_changed_only:
    status: RED
    offending_grams: 21
    - worst_reuse:
      rows: 24
      gram: because no reception source is staged unavailable
  - patched_tool_rows_unchanged:
    status: RED
    offending_grams: 6
    - worst_reuse:
      rows: 16
      gram: variant site only and drives no seam
  - patched_tool_rows_changed:
    status: GREEN
    offending_grams: 0
    - worst_reuse:
      rows: 9
      gram: words of jesus layer applies to this
    - top5:
      [1]
        rows: 9
        gram: words of jesus layer applies to this
      [2]
        rows: 9
        gram: web starts at extracted pmarks rom json
      [3]
        rows: 9
        gram: verse after it extracted disclosure set of
      [4]
        rows: 9
        gram: the verse after it extracted disclosure set
      [5]
        rows: 9
        gram: the row is held at medium low
  - suite_installed_on_unchanged_book:
    hard_status: RED
    - members:
      - citation_sweep:
        - GREEN
        - None
      - greek_normalize_dryrun:
        - None
        - None
      - web_quotes:
        - GREEN
        - 0
      - refs_mirror:
        - FLAGS
        - None
      - mark_symmetry:
        - FLAGS
        - 1
      - universals:
        - FLAGS
        - 387
      - ngram7:
        - RED
        - None
      - cap_sweep:
        - GREEN
        - None
      - register:
        - FLAGS
        - 771
      - role_tokens:
        - GREEN
        - 0
      - placeholders:
        - GREEN
        - None
  - suite_installed_on_changed_rows:
    hard_status: RED
    - members:
      - citation_sweep:
        - GREEN
        - None
      - greek_normalize_dryrun:
        - None
        - None
      - web_quotes:
        - GREEN
        - 0
      - refs_mirror:
        - FLAGS
        - None
      - mark_symmetry:
        - FLAGS
        - 1
      - universals:
        - FLAGS
        - 353
      - ngram7:
        - RED
        - None
      - cap_sweep:
        - GREEN
        - None
      - register:
        - FLAGS
        - 746
      - role_tokens:
        - GREEN
        - 0
      - placeholders:
        - GREEN
        - None
    note: RED on ngram7 alone, as expected while the tool is unchanged
  - suite_with_patched_ngram7_on_changed_rows:
    hard_status: GREEN
    dead_members: (none)
    triage_flags: 1100
    - members:
      - citation_sweep:
        - GREEN
        - None
      - greek_normalize_dryrun:
        - None
        - None
      - web_quotes:
        - GREEN
        - 0
      - refs_mirror:
        - FLAGS
        - None
      - mark_symmetry:
        - FLAGS
        - 1
      - universals:
        - FLAGS
        - 353
      - ngram7:
        - GREEN
        - None
      - cap_sweep:
        - GREEN
        - None
      - register:
        - FLAGS
        - 746
      - role_tokens:
        - GREEN
        - 0
      - placeholders:
        - GREEN
        - None
  nothing_outside_the_rule_changed: every key of every row other than device_notes compares equal before and after (asserted in s12_proof.py); device_notes changed in 21 rows; after the change the attribution line stands once and last in 86 of 86 rows and the sign-site list frame in 34 rows, as before
  changed_book_private_copy_sha256: 2a0ad3daa8e970d22d2c0cbfcbb99620a07424abe58df6dfda3742642ff57ef2
- n3_prose:
  disposition: end_review
  ruling: No accepted row is corrected for its use of 'near side' or 'far side'. The prose clause of the N-3 replacement is narrowed: it binds prose written or rewritten from now on (a fix-up, a later version) and is not grounds to reopen an accepted row. N-1 stays the sense of the words in prose and the tag qualifiers keep clause 6 v2. No row gains an explaining sentence: 86 copies of one would be the very template ngram7 refuses. The two vocabularies are stated once, at book level, by this record.
  reason: Measured on the 345 places: every one that can be tested against its row's span uses N-1's sense, the text before the seam for near and the text after it for far; none uses the tag's reversed sense. So no sentence is false and none misdirects a reader who applies the ruled sense; each is only worded with a word the tag vocabulary also uses, differently, in the same row. That is a wording point, which OW-40 sends to the end review, not a factual byte error. Correcting it now would rewrite some 170 or more sentences in the rationale of all 86 accepted rows through nine part amendments, with a real chance of new byte errors, to remove a clash a reader can resolve from one book-level statement. The clause I wrote in the replacement reached further than the question before me needed; I narrow it here rather than have it carried out on the strength of my wording alone.
  - measured:
    places: 345
    rows: 86
    - by_field:
      boundary_rationale: 268
      boundary_evidence_refs: 48
      observed_substrate_signals: 27
      strongest_rejected_alternative: 1
      device_notes: 1
    n1_sense_confirmed_by_verse_test: 206
    flagged_as_possibly_contrary_by_the_test: 8
    of_those_read_in_full: 7 printed and read (the script's printed test is slightly narrower than its count): all are N-1's sense, the cited verse being the onset verse named in a statement about what stands before it
    not_classifiable_by_the_test: 131
    why: no verse stands within 70 characters after the words, or the verse is interior or outside; the samples of each such group that were printed read as N-1's sense, the rest were not read
  row_rule: null
- for_end_review:
  [1]
    question_id: NG2
    what: One label for the sign-site list and one for the difference-verse list across the book (21 and 6 forms now), and whether 'and informs only' should stay in the pilcrow clauses.
    why: Wording in accepted rows; true as it stands; not needed to cure the gate.
  [2]
    question_id: NG2
    what: Whether ngram7 should carry a general rule for disclosure frames and ruled statements in place of a growing list of literals, for the books still to come.
    why: Each literal narrows a hard member that other books share by port; five more were added here. A method question, not a Romans one.
  [3]
    question_id: NG2
    what: After the cure the worst reuse is 9 rows, one under the gate, on five grams.
    why: Each is a habit of one part's writer; any late change that carries one into a tenth row turns the book RED again.
  [4]
    question_id: N
    what: Whether prose should drop the words 'near side' and 'far side' in a later version, or the tag qualifiers be renamed campaign-wide.
    why: 345 true uses in N-1's sense stand beside tags of the other sense in the same rows.
- not_measured:
  - 131 of the 345 near/far places could not be classified by the verse test and were sampled, not all read.
  - The six families are the orchestrator's keyword sort; I measured the exact sentences and literals on the rows, not every form in families.json.
  - The patched tool was run as a private copy with two paths repointed; the guarded install, its harness and its blind confirm were not run.
  - Other books that port ngram7 were not measured; the five literals are Romans' and mask nothing where they do not occur.
  - The row rule was applied to the joined 86-row file only, not to the nine accepted part files one by one; the part validator was not run on the changed rows (the suite was).
