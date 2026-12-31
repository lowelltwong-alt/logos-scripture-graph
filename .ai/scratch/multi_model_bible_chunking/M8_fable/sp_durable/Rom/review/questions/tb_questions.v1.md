# Romans class boss (TB): questions from the orchestrator, 2026-12-09

Rule each question once, at class level, in the precedent of OW-30 P2: release or drop when the question is
class-level. Do not rule row by row, and do not rule on a part: the batched part bosses (PBB A and B) apply your class
rulings to their rows later.

Your evidence is the nine installed L1 lens files: 118 findings, 32 DEFECT and 86 CONCERN. The counts were measured by
the orchestrator's script, by kind and tier:
- DEFECT: byte 4, row 15, tier 9, wording 4;
- CONCERN: byte 1, row 44, tier 29, wording 12.
The finding ids below are POINTERS (INFERRED from the lanes' summaries and a keyword script). Verify each one in the
files before you rely on it.

For every class, give:
- `rule_text`: the rule, short enough to quote in a FIXUP brief and a validator docstring;
- `scope`: "all rows", or a list of row ids;
- `fixup_instruction`: what a FIXUP lane does to a row under the rule, or "none";
- `validator_change`: what the part validator should check, or null.
Where you cannot rule without a source that is not staged, say UNAVAILABLE and what would settle it.

## Class questions

**C1. Device-onset rows with no listed closure.**
- Strategy §2 requires a listed closure kind on the near side before a row opens at a device-onset verse. The plan's
  own parent seams graded A open at such verses with no listed closure before them: 1:13, 3:21, 5:12, 5:18, 6:1,
  6:15, 7:1, 7:7, 8:31, 15:30 and 16:17.
- The writer rows also open mid-sentence at 2:6 and at 5:18. At 5:18 the row falsely claims a plan seam.
- The part validator passes a row that names every closure kind only to deny it.
- Pointers: L1-W3-001 (W3-012, 5:18), L1-W4-001 (6:15), L1-W5 (8:30/8:31), L1-W9-002 (15:30), W1-009 (2:6).
- Rule: does §2's closure requirement bind the plan's own A-graded parent seams? If yes, what replaces the closure at
  those seams? If no, which seams are exempt, and on what textual ground? And what must the validator test, so that a
  negated mention can no longer pass?

**T. The tier boundary for readings.**
- Rows tag as EXTRACTED or MEASURED claims that are readings or inferences. Examples:
  - where a quotation ends (3:4);
  - that "me genoito closes the exchange";
  - that a second person plural "begins" at 6:11, when 6:3 has one;
  - grammatical and literary labels;
  - an aorist count;
  - "no participle ending" at 12:14-15.
- 38 findings carry tier "tier".
- Pointers: L1-W2-004, L1-W2-005, L1-W2-011, L1-W3-002, L1-W4-002, L1-W7-004, L1-W8-016.
- Rule: where do MEASURED, EXTRACTED and INFERRED divide for:
  - (a) a count or presence/absence claim;
  - (b) a boundary-of-quotation or closure claim;
  - (c) a label (grammatical, literary, unit type)?
  And should a mixed claim carry one tier word or split?

**R. Reception and divided readings with no staged source.**
- Rows say divided readings are "attributed to their traditions" but name none, or tag reception REPORTED or ASSUMED
  with no staged source. This appears in eight of nine parts: 1:27, 3:24-26, eph' ho at 5:12, the 'I' of chapter 7,
  election in chapter 9, 'all Israel' at 11:26-32, 14:5-6, 14:14, 16:1-2 and 16:7.
- No reception source is staged for Romans.
- Rule: what must a row say where §8 rule 7 asks for a tradition and none is staged? Must it state UNAVAILABLE, drop the
  claim, or keep it at some tier? And what tier, if any, may unstaged reception knowledge carry?

**A. The mandated attribution line.**
- The writer template requires a licence attribution line verbatim in every row.
- The part validator's C8 check warns on it in every row, because it carries no tier word.
- One lane reports that the template's line drops a §3 clause ("their attribution terms travel with any quotation").
- The book-wide ngram7 check is RED on 24 grams. Kind 1 is this mandated line; kind 2 is disclosure boilerplate.
  Rom/tools/ngram7.py breaks segments only on the two licence names.
- Pointers: L1-W6 (template note), L1-W8 and L1-W9 C8 notes; Rom/writer/combined_checks.v1.json.
- Rule:
  - Is the line exempt from C8 and ngram7, or must it change?
  - If it changes, give the exact line once for all rows.
  - Is ngram7's kind-1 RED a tool question (exempt the mandated line) or a row question?

**S6. Strategy-internal conflicts.** Rule each, and say which text governs:
- (a) §2 against §7 at 1:25/1:26: the doxology inside a row, or a refrain seam;
- (b) §2's closure list against §6's subject-change test at 7:3/7:4;
- (c) §6's one-verse limit (doxology, benediction or thesis only) against §6's own split at 16:16;
- (d) §6's over-split warning for 12:9-21 against the 12:16/12:17 seam;
- (e) 16:20 inside a closing_appeal row, against §6's 16:17-19 example;
- (f) 4:3/4:4: a citation in one row and its exposition in the next, against §2 ruling 2.

**N. "Near side" and "far side".** The rows and the strategy use these words in opposite senses (pointers: L1-W3-010,
L1-W3-011). Fix one sense for all rows.

## Tooling questions

**Item 1.** For Fable lanes (TB, PBB, PB, PB2, BB), the builder replaces the one OW-25 model sentence with a Fable boss
line. That sentence sits inside the OW-36 AUTHORITY paragraph, so a Fable message alters that paragraph. The OW-36
grant elements (the six-book list, the owner's verbatim answer and the authorization_ref) stay byte-identical, and the
shared launch check returns MATCH.
- Revelation does the same under OW-42, which applies to Revelation only. Romans is not under OW-42.
- Rule: does this placement stand for Romans, or must the Fable line sit outside the OW-36 paragraph?

**Item 3.** `campaign/grader_models.v1.json`'s receipt_rule requires `grader_fallback` on every completion row while the
fallback is in force. A completion row for a lane that actually ran on Fable is not a fallback.
- Revelation's Fable completion rows omit the field. Revelation will apply this ruling to its own rows as an addendum.
- Rule: must a Fable lane's completion row carry `grader_fallback`, and with what value? If the rule's text and this
  case conflict, which governs at the close gate?

## Notes you may give the part bosses

Anything the PBB lanes should apply uniformly, for example how to treat a lane's exact_correction that a class ruling
supersedes.
