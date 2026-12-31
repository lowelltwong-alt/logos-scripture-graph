import hashlib, json, sys
from pathlib import Path
M = Path(sys.argv[1]); H = Path(__file__).parent; sha = lambda p: hashlib.sha256(p.read_bytes()).hexdigest(); n = lambda f: sum(1 for l in (H / f).read_text(encoding="utf-8").split("\n") if l)
A = lambda i, field, says, true, kind, new, fix: {"decision_id": "M8-Matt-" + i, "field": field, "says": says, "true": true, "kind": kind, "first_found_here": new, "proposed_fix": fix}
d = {"schema": "m8_matt_claims_check.v1", "rows_sha256": sha(M / "review/r1/reviewed_rows.jsonl"), "asked_by": "the M8 orchestrator (R55), 2026-12-21", "row_changes_made": 0,
 "what_was_tested": {"sentences_on_the_two_editions": n("edition.jsonl"), "method": "edition_check.py and residual.py: credited quotations, sign places, lists of sign verses for completeness, verses said to differ or agree, 'X for Y', 'without X', verses said to be lacking; parse_check.py: every sentence on a parsing difference (25)",
  "word_and_place_statements": "occ_check.py (297 with one Strong's number, 32 with several), only_check.py (219 with only / nowhere / once / a number of places; 493 numbers with a verse list), full_check.py (377 lists that say 'stands at'), phrase_check.py (551)", "how_SBLGNT_was_counted": "by its own dictionary word, not by the layer's link to a Strong's number"},
 "how_the_flags_were_settled": "each flag was read against the verses by the orchestrator (claude-opus-5-5); a flag that was only the script misreading the sentence is not listed",
 "false_or_too_wide": [
  A("114", "boundary_rationale", "the same two words recur at 18:31", "18:31 has the verb and not the word for 'and' before it", "false", False, "say that the verb and the adverb recur"),
  A("126", "boundary_evidence_refs", "SBLGNT lacks G1605 at 13:54", "SBLGNT prints the verb at 13:54, spelled with sigma; it stands at all four verses in both editions", "false; the layer's link missed the other spelling", False, "4 places in both"),
  A("148", "boundary_rationale", "at 23:8 the grammar shifts to the second person", "the second person already stands at 23:3", "false", False, "name the emphatic pronoun and the direct address to the hearers as the change"),
  A("154", "boundary_rationale", "the city name occurs twice in RP Matthew, both times in this verse", "that spelling does; the other spelling stands in 11 more verses", "false as worded", False, "say 'in this spelling'"),
  A("180", "boundary_rationale", "the full name of the olive mountain stands at 21:1, 26:30", "also at 24:3, in the genitive", "false", False, "three places"),
  A("186", "device_notes", "the seated participle of 26:58", "an imperfect indicative", "false", False, "imperfect"),
  A("207", "boundary_rationale and device_notes", "the end-of-the-age phrase stands at 24:3 and 28:20 only", "in the genitive; the nominative or dative stands at 13:39, 13:40 and 13:49", "false as worded; the same row lists all five elsewhere", False, "say 'in the genitive'"),
  A("116", "boundary_rationale", "the comparative stands in Matthew at 11:11, 18:1, 18:4, 23:11 and 23:17", "that form does; the neuter form stands at 12:6, 13:32, 20:31 and 23:19", "too wide", True, "say 'in this form'"),
  A("122", "boundary_rationale", "the testing participle appears at 16:1 and 19:3", "the plural does; the singular stands at 4:3 and 22:35", "too wide", True, "say 'in the plural'"),
  A("199", "device_notes", "at 27:46 SBLGNT has its verb of crying out 'for RP's', as if the word differed", "the two editions print the same verb; SBLGNT only signs it", "misleading", True, "say that the sign stands on a word both editions share")],
 "what_no_script_tested": ["what a critical sign stands on, where the row describes it in English", "lexicon glosses", "whether a repeated word matters for the boundary"], "scripts": {f: sha(H / f) for f in ("edition_check.py", "residual.py", "parse_check.py", "occ_check.py", "phrase_check.py", "only_check.py", "full_check.py", "exact.py")}}
Path(sys.argv[2]).write_bytes((json.dumps(d, ensure_ascii=False, indent=1) + "\n").encode("utf-8")); print(len(d["false_or_too_wide"]), "defects")
