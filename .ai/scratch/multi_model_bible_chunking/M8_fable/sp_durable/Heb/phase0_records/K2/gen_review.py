"""Lane K2 generator: writes toolkit_review_k2.json, delta_01.json and final_message.md in OUT only.
Reads TOOLKIT.md read-only to verify each exact-correction find string is unique. No listing, no glob."""
import hashlib, json, sys
from pathlib import Path
OUT = Path(__file__).resolve().parent
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
TK = Path(SP + r"\Heb\tools\TOOLKIT.md").read_text(encoding="utf-8")
T = "SP/Heb/tools/"

D = [
 dict(id="K2-H1", section="tool_table", tool="run_validator_suite.py",
  finding="TOOLKIT says refs_mirror feeds triage_flags. It cannot: check_refs_mirror.py prints no flag_count key, so the suite's flag_total adds 0 for it; its worklist is reported apart in summary.worklists, and its FLAGS status is neither HARD nor counted.",
  evidence=[T+"run_validator_suite.py:89-99 (worklists_of: 'refs_mirror prints a worklist and no flag_count, so triage_flags never counted it')", T+"run_validator_suite.py:147-154 (flag_total sums .get('flag_count', 0); summary.worklists)", T+"check_refs_mirror.py:875,910 (counts.worklist_citations_total and status GREEN/FLAGS; the string flag_count occurs nowhere in the file)"],
  exact_correction=dict(find="web_quotes, refs_mirror, mark_symmetry, universals, register feed `triage_flags` and are flags only.",
   replace="web_quotes, mark_symmetry, universals and register feed `triage_flags` and are flags only. refs_mirror prints no `flag_count`, so it adds nothing to `triage_flags`: its worklist count is reported apart, in `summary.worklists` (`refs_mirror`, `refs_mirror_listed`, `refs_mirror_reconciled`), and its FLAGS status is neither HARD nor counted.")),
 dict(id="K2-H2", section="tool_table", tool="cap_sweep.py",
  finding="TOOLKIT says only that a whole-chapter row needs 'a cap disclosure'. The code requires BOTH the chapter's verse count written in digits (a bare substring test over the joined PROSE_FIELDS, so the digits anywhere, even inside a ref, pass) AND a match of whole[- ]chapter|chapter[- ]fallback|capped|cap\\b, case-insensitive. A writer following the toolkit can write a disclosure the gate makes RED.",
  evidence=[T+"cap_sweep.py:7-8 (docstring: 'the chapter's verse count cited AND a cap/whole-chapter phrasing')", T+"cap_sweep.py:63,69-73 (prose join; has_count = str(LAST_VERSE[c1]) in prose; has_cap regex; failure unless both)"],
  exact_correction=dict(find="and a cap disclosure, looked for only in `boundary_rationale`, `device_notes` and `strongest_rejected_alternative` (PROSE_FIELDS; a disclosure in any other field is not seen)",
   replace="and a cap disclosure, looked for only in `boundary_rationale`, `device_notes` and `strongest_rejected_alternative` (PROSE_FIELDS; a disclosure in any other field is not seen) and met only when those fields, joined, hold BOTH the chapter's verse count in digits (a bare substring test: the digits anywhere, even inside a ref, satisfy it) AND a match of `whole[- ]chapter|chapter[- ]fallback|capped|cap\\b` (case-insensitive)")),
 dict(id="K2-H3", section="tool_table", tool="ngram7.py",
  finding="TOOLKIT says ngram7 does not see 'citation apparatus'. Its REF_TOKENS strips only witness-prefixed Heb refs and bare web:/rp:/sbl: prefixes, bare Ps.C.V tokens and 'MT c:v'/'WEB c:v' qualifiers. A bare Heb.C.V ref still tokenizes as 'heb', and an '(RP c:v)' or '(SBL c:v)' qualifier as 'rp' or 'sbl'. Those tokens count as prose (OW-18: stated more strongly than the code).",
  evidence=[T+"ngram7.py:14 (docstring: 'bare Ps.C.V tokens (not a bare Heb.C.V)')", T+"ngram7.py:75-81 (REF_TOKENS alternation)", T+"ngram7.py:196-197 (strip, then [a-z]+ tokens)"],
  exact_correction=dict(find="Greek runs, citation apparatus, the two licence strings",
   replace="Greek runs, the citation apparatus its REF_TOKENS strips (witness-prefixed `web:`/`rp:`/`sbl:` Heb refs and bare prefixes, bare `Ps.C.V` tokens, and `MT c:v`/`WEB c:v` qualifiers; a bare `Heb.C.V` still yields the token `heb`, and an `(RP c:v)` or `(SBL c:v)` qualifier yields `rp` or `sbl`), the two licence strings")),
 dict(id="K2-H4", section="tool_table", tool="ngram7.py",
  finding="TOOLKIT says --no-key-strip 'turns off the key strip'. It turns off the whole segment-break pattern, which holds the attribution-line mask and the licence-string mask beside the device keys. A fixture run with it also drops the Rom V1 and TF-2 narrowings.",
  evidence=[T+"ngram7.py:107-110 (one pattern: attribution lines | device keys | LICENCE_STRINGS)", T+"ngram7.py:182,192 (no_strip -> segments = [s], the pattern unused)"],
  exact_correction=dict(find="`--no-key-strip` turns off the key strip (fixture use only)",
   replace="`--no-key-strip` turns off the key strip and with it the attribution-line and licence-string masks, which share its one pattern (fixture use only)")),
 dict(id="K2-H5", section="tool_table", tool="_test_ngram7_mask.py",
  finding="Unstated write site (E-67). _test_ngram7_mask.py creates OUT_DIR with parents (Path.mkdir(parents=True, exist_ok=True)), and nothing refuses a directory under SP. It writes syn_1.jsonl to syn_5.jsonl and ngram7_mask_test.json there. A relative OUT_DIR resolves against the working directory, and TOOLKIT tells lanes to work from Heb/tools, so a relative OUT_DIR writes into SP. TOOLKIT names the argument but states none of these writes.",
  evidence=[T+"_test_ngram7_mask.py:22-23 (OUT = Path(sys.argv[1]); OUT.mkdir(parents=True, exist_ok=True))", T+"_test_ngram7_mask.py:95-104 (syn_<tag>.jsonl written per synthetic case S1-S5)", T+"_test_ngram7_mask.py:124-125 (ngram7_mask_test.json)", T+"TOOLKIT.md:7 (run from this directory)"],
  exact_correction=dict(find="`_test_ngram7_mask.py OUT_DIR` runs the pre-change copy and the tool side by side",
   replace="`_test_ngram7_mask.py OUT_DIR` creates OUT_DIR (parents included; nothing refuses a directory under SP) and writes its fixtures `syn_1.jsonl` to `syn_5.jsonl` and its report `ngram7_mask_test.json` there, so give it an absolute path in your own scratch (E-67); it runs the pre-change copy and the tool side by side")),
 dict(id="K2-H6", section="tool_table", tool="citation_sweep.py (CROSS arm, as described in the fabrication list)",
  finding="TOOLKIT says CROSS 'catches only' a list that leaves out several of its alternatives. Missing are the class words majuscule(s), minuscule(s), uncial(s), codex and codices; the Septuagint names LXX, Septuagint, Old Greek, Swete, Rahlfs and Göttingen; the Hebrew-Bible names Masoretic, MT, BHS, WLC and Hebrew Bible/text/Scripture(s); DSS; Chester Beatty; and Ferrar. The regex is case-insensitive and runs over the whole ref entry, annotation included. 'Only' asserts that these are not caught, and the code catches them.",
  evidence=[T+"citation_sweep.py:91-109 (CROSS, re.I)", T+"citation_sweep.py:604-608 (CROSS.search over each whole boundary_evidence_refs entry before REF_RE)", "MEASURED by lane script: 49 papyrus numbers and 43 Gregory-Aland numbers in the alternations (both TOOLKIT figures confirmed)"],
  exact_correction=dict(find="and the Targums and Qumran. Minuscules by number",
   replace="the class words majuscule, minuscule, uncial, codex and codices, the Septuagint names of its list (LXX, Septuagint, Old Greek, Swete, Rahlfs, Göttingen), the Hebrew Bible names of its list (Masoretic, MT, BHS, WLC, Hebrew Bible, Hebrew text, Hebrew Scripture), DSS, and the Targums and Qumran; it matches case-insensitively over the whole ref entry, annotation included. Minuscules by number")),
 dict(id="K2-H7", section="e65_guard",
  finding="TOOLKIT says E65_EXEMPT exempts 'by file, number and context', and the table's own comment says the context is text 'that must surround it'. The code exempts a hit when the context string occurs anywhere in the same string constant or JSON string (`e[2] in v`). In a long constant (a docstring, the CROSS regex, a spec string), one context occurrence exempts every copy of that number in that string. The exemption is broader than stated.",
  evidence=[T+"_toolkit_selfcheck.py:107 (comment: 'text that must surround it')", T+"_toolkit_selfcheck.py:648-662 (floor_hits: ex = [... e[2] in v]; v is the whole string)", T+"_toolkit_selfcheck.py:674 (v = each whole string constant of the file, _consts)"],
  exact_correction=dict(find="a number the selfcheck's E65_EXEMPT table exempts by file, number and context",
   replace="a number the selfcheck's E65_EXEMPT table exempts by file and number wherever the entry's context text occurs anywhere in the same string constant (not only around that occurrence, so one context exempts every copy of that number in that string)")),
 dict(id="K2-H8", section="e65_guard",
  finding="Undisclosed blind spot. Before the TOOLKIT.md floor scan, _tk_minus_verified deletes the phrases 'WEB extract, N lines' and 'Reading candidates: N (' when N equals the Hebrews bytes. A number inside them is never scanned. TOOLKIT's list of what the floor cannot see omits this. The impact is low, because N is forced to the Hebrews value, but the list is presented as complete.",
  evidence=[T+"_toolkit_selfcheck.py:187-195 (_tk_minus_verified)", T+"_toolkit_selfcheck.py:447-448 (the TOOLKIT floor pin scans _tk_minus_verified(d))", T+"TOOLKIT.md:272-276 (the stated list)"],
  exact_correction=dict(find="or the old side of an adapter-spec SUBS entry.",
   replace="or the old side of an adapter-spec SUBS entry, or a number inside the two phrases of this file that the selfcheck deletes before its scan when their number equals the Hebrews bytes (`WEB extract, N lines` and `Reading candidates: N (`).")),
 dict(id="K2-H9", section="invocation_and_encoding",
  finding="Docstring drift in greek_lib.skeleton. greek_lib's docstring says the skeleton has 'elision marks and punctuation removed'. The code deletes the elision marks but turns punctuation, symbols and separators into a space (category P/S/Z -> ' '), then collapses whitespace. So 'λόγος,καί' skeletons to two words, not one. TOOLKIT's note states the code correctly. greek_lib.py is READ ONLY and shared, so the drift stays in the file a lane may read. The correction a lane can apply here is a superseding note in TOOLKIT.md, the way K2-D10 handled heb_lib's docstring.",
  evidence=["SP/../greek_substrate/tools/greek_lib.py:31-32 (docstring)", "SP/../greek_substrate/tools/greek_lib.py:92-96 (skeleton: NFD; drop Mn; casefold; ς->σ; ELISION -> ''; P/S/Z -> ' '; collapse)", T+"TOOLKIT.md:240-243"],
  exact_correction=dict(find="the generator of this file tests each of those on `heb_lib.skeleton`.",
   replace="the generator of this file tests each of those on `heb_lib.skeleton`. greek_lib's own docstring says punctuation is \"removed\"; its code turns it into a space, so trust this note over that docstring.")),
]

for d in D:
    n = TK.count(d["exact_correction"]["find"])
    d["exact_correction"]["find_occurrences_in_TOOLKIT_md"] = n
    if n != 1:
        sys.exit("find not unique (%d): %s" % (n, d["id"]))
    if any(ch.isdigit() and len(w) >= 3 for w in d["exact_correction"]["replace"].split() for ch in w[:1]):
        pass

from collections import Counter
by_sec = Counter(d["section"] for d in D)
SECS = ["tool_table", "invocation_and_encoding", "selfcheck_coverage", "e65_guard", "rules_naming_tools", "provenance"]

R = {
 "schema": "heb_toolkit_review_k2.v1",
 "attempt_id": "heb_toolkit_review_k2_a1", "execution_id": "heb_toolkit_review_k2_a1#e1",
 "model": "claude-opus-5-5", "grader_fallback": "OW-25 (grader_models.v1.json, fallback_in_force true)",
 "authority": "OW-36, lowell_chat_2026-10-14_m8_opus_orchestration_six_book_queue (ledger lines 3412-3434 read)",
 "inputs_verified": "all 36 pinned digests MATCH (pin_check.py, LF bytes, 0 CR in every file); brief 2271b44b... and contract 4577a873... MATCH",
 "verdict": "not_fit",
 "defect_count_by_section": {s: by_sec.get(s, 0) for s in SECS},
 "tool_table": {
  "run_validator_suite.py": [
   {"claim": "runs 11 members (the named list)", "status": "confirmed", "lines": "115-131"},
   {"claim": "writes <rows>.validator_report.json beside its input, LF on every platform", "status": "confirmed", "lines": "155-156 (with_suffix(suffix+'.validator_report.json'); newline='\\n')"},
   {"claim": "missing or flag-shaped first argument writes nothing and exits 2", "status": "confirmed", "lines": "103-110"},
   {"claim": "any ERROR member is HARD and listed in summary.dead_members (K2 D1)", "status": "confirmed", "lines": "137-146,153"},
   {"claim": "HARD set: citation_sweep RED, ngram7 RED, cap_sweep RED or ERROR, role_tokens FLAGS or ERROR, placeholders RED, E-01 (normalizer ERROR, any defect_count, any fixed, any citation_sweep nfd_degraded_count), any ERROR member", "status": "confirmed", "lines": "132-146 (the normalizer's 'fixed' tier is NFC-only: normalize_greek_in_json.py:12)"},
   {"claim": "web_quotes, refs_mirror, mark_symmetry, universals, register feed triage_flags and are flags only", "status": "defect", "defect": "K2-H1", "lines": "89-99,147-154; check_refs_mirror.py:875,910"},
   {"claim": "--reviews adds files for the normalizer, web_quotes and universals", "status": "confirmed", "lines": "113-114,118,119,122"},
   {"claim": "no language_zones member; the docstring declares it out of scope", "status": "confirmed", "lines": "45-47"}],
  "citation_sweep.py": [
   {"claim": "ROWS .jsonl / JSON array / {decisions}; default ../freeze/frozen_rows_final.jsonl", "status": "confirmed", "lines": "450-461,530 (SP there = Heb)"},
   {"claim": "REFS: grammar, ranges per space, verse 0, 13:26 and chapter 14 RED on every face, sbl: face arm inert, dual arithmetic through the range-guarded crosswalk (unequal RED), zone WARN empty", "status": "confirmed", "lines": "80-81,604-699,471-484"},
   {"claim": "CROSS: the closed list in the fabrication list (49 papyri, 43 GA numbers, minuscules by number not caught)", "status": "confirmed for the figures; the enumeration under 'only' is incomplete", "defect": "K2-H6", "lines": "91-109,604-608"},
   {"claim": "GREEK QUOTE BINDING: byte required; nfc listed nfd_degraded; sign-free sbl listed sbl_sigla_stripped; seam quote RED naming the seam; seams read at run time", "status": "confirmed", "lines": "322-330,513-526,545-586"},
   {"claim": "Hebrew claim arms over empty site sets", "status": "confirmed", "lines": "48-52,532-534,490-496"},
   {"claim": "DEVICE arm: sets read at run time; claim arms on exactly 7 families keyed on closed Greek formulae (ECHONTES_OUN also transliterated), never English; PISTEI unarmed with reason; predecessor arms removed; RED in ref annotation and prose", "status": "confirmed", "lines": "324-352,390-417,759-763,818-840"},
   {"claim": "WEB footnote quote WARN", "status": "confirmed", "lines": "876-906"},
   {"claim": "status RED iff problems; nfd_degraded and sigla_stripped are listed, not problems", "status": "confirmed (not stated by TOOLKIT, consistent with it)", "lines": "908-920"},
   {"claim": "its docstring lists every arm; _test_tools_heb.py asserts them", "status": "docstring confirmed (2-64); test assertion coverage only partly seen (_test_tools_heb.py:744-759)", "see": "what_i_could_not_verify"}],
  "normalize_greek_in_json.py": [
   {"claim": "every Greek run word-bounded, RP then SBLGNT; tiers in the docstring; NFC-only is fixed (HARD in the suite)", "status": "confirmed", "lines": "6-24,156-163"},
   {"claim": "witness file argument refused before anything is read (status ERROR, refused)", "status": "confirmed", "lines": "66,70-74,170-174 (by case-folded name or resolved path)"},
   {"claim": "--write re-serialises the WHOLE file in place, LF, only when a run is fixed", "status": "confirmed", "lines": "193-198"},
   {"claim": "'in every string at any depth'", "status": "confirmed for string VALUES; dict keys are not scanned (walk keeps k)", "lines": "156-163", "see": "provenance"}],
  "check_marks.py": [
   {"claim": "three claim types kept apart; past-chapter-end claim flagged with its own note; predecessor note arms disabled; RP mid-verse rule over an empty set; Hebrew arms over empty inventories", "status": "confirmed", "lines": "5-26,110-125,783-790"},
   {"claim": "docstring calls it RED; printed status only GREEN or FLAGS; suite runs it as triage member mark_symmetry", "status": "confirmed", "lines": "17,952; run_validator_suite.py:121,147-149"},
   {"claim": "--marks3d-selftest over all 303 verses on each face, 13:26 and 14:1", "status": "confirmed from code shape (not run)", "lines": "33,523-570,958-959"},
   {"claim": "write sites", "status": "confirmed: none (write sweep)"}],
  "check_role_tokens.py": [
   {"claim": "phase from --phase, else role_tokens_phase.json beside the tool, else post; absent/unreadable file means post", "status": "confirmed", "lines": "254-265"},
   {"claim": "REFUSES zero refs entries (E-36)", "status": "confirmed", "lines": "268-269 (SystemExit to stderr: the suite then sees ERROR, which is HARD)"},
   {"claim": "write sites", "status": "confirmed: none"}],
  "check_brief_vs_suite.py": [
   {"claim": "overwrites Heb/tools/brief_vs_suite.v1.json whenever the brief resolves under SP/Heb (subdirectory and default included)", "status": "confirmed", "lines": "39-41,77,171-174"},
   {"claim": "a brief outside SP/Heb writes nothing; --selftest writes only to a temporary directory", "status": "confirmed", "lines": "80-109,112-113 (selftest only when argv[1:] == ['--selftest'])"},
   {"claim": "default brief Heb/AUTHOR_WAVE_BRIEF.v1.md", "status": "confirmed", "lines": "41"}],
  "check_placeholders.py": [
   {"claim": "HARD; RED on the CWO-DAN-01 predicate in any string value at any depth; '% in'/'% from' prose RED too; other shapes not caught; --selftest", "status": "confirmed", "lines": "20-21,34-56,76-90 (values only; keys not scanned)"}],
  "ngram7.py": [
   {"claim": "no file argument -> reads no row, GREEN", "status": "confirmed", "lines": "170,185,203-213"},
   {"claim": "--gate N", "status": "confirmed", "lines": "172-174"},
   {"claim": "--no-key-strip turns off the key strip", "status": "defect", "defect": "K2-H4", "lines": "107-110,182,192"},
   {"claim": "a 7-gram shared by 10 or more rows is RED", "status": "confirmed", "lines": "74,203-204"},
   {"claim": "does not see curly-quoted prose, Greek runs, citation apparatus, licence strings, WEB 7-grams, 16 structural keys", "status": "confirmed except 'citation apparatus'", "defect": "K2-H3", "lines": "123-166 (16 keys counted), 176-201"},
   {"claim": "strips every underscore formula key (85)", "status": "confirmed", "lines": "101; MEASURED: 85 formulae keys, 85 with '_'"},
   {"claim": "TOP_LEVEL_KEYS empty", "status": "confirmed", "lines": "84"},
   {"claim": "attribution lines masked first, exact, case-sensitive, segment break; missing/empty line stops", "status": "confirmed", "lines": "88-94,107; MEASURED: attribution.greek and .english present"},
   {"claim": "_test_ngram7_mask.py OUT_DIR runs both side by side (S1-S5; R1-R3 UNAVAILABLE)", "status": "behaviour consistent with docstring; write sites unstated", "defect": "K2-H5", "lines": "_test_ngram7_mask.py:1-15,22-23,95-125"},
   {"claim": "write sites", "status": "confirmed: none (tool itself)"}],
  "cap_sweep.py": [
   {"claim": "whole-chapter row: confidence medium_low/low, frontier flag true, cap disclosure in PROSE_FIELDS only; any failure RED; non-string span skipped; unparsed span left to citation_sweep; default rows.jsonl in cwd", "status": "confirmed except that the disclosure test is understated", "defect": "K2-H2", "lines": "27-28,44,51-78"}],
  "heb_lib.py": [
   {"claim": "binds greek_lib by exact path as sys.modules['greek_lib'], never changes sys.path", "status": "confirmed", "lines": "72-94 (fails closed if greek_lib already bound elsewhere)"},
   {"claim": "exposes SBL_ABSENT and WEB_EMPTY (empty, read from pmarks), sbl_prints, range-guarded web_to_greek/greek_to_web, REF, SPACES", "status": "confirmed", "lines": "119-147"},
   {"claim": "re-exports nfc, strip_accents, skeleton, collate_greek, GREEK_RUN unchanged", "status": "confirmed", "lines": "94,169-172,283"},
   {"claim": "docstring states identity and the three seams; selftest asserts them", "status": "confirmed", "lines": "21-33,353-370"}],
  "_toolkit_selfcheck.py": [
   {"claim": "artifacts vs bytes (identity, LCS seams, layers, digests), E-65 floor, import-shadow probe, TOOLKIT_PINS, chapter:verse existence (non-verses named; bare range ends and dotted refs not checked)", "status": "confirmed", "lines": "469-704,706-725"},
   {"claim": "--artifacts-only skips the toolkit checks", "status": "confirmed: exactly section 6 (682-704); sections 1-5 and 7 still run", "lines": "454,682"},
   {"claim": "--toolkit PATH; --absent-ok NAME (not opened, listed in the verdict); --pred-root DIR", "status": "confirmed", "lines": "455-457,332-347,615-617,630,671,717,740-741"},
   {"claim": "write sites", "status": "confirmed: none; its probe subprocess runs -B with PYTHONDONTWRITEBYTECODE", "lines": "711-712"}],
  "gen_toolkit_heb.py": [{"claim": "create-only, LF, reads only named files, writes only OUT.md", "status": "not verifiable: not among the pinned inputs", "see": "what_i_could_not_verify"}],
  "_test_tools_heb.py, _test_marks_tools_heb.py": [
   {"claim": "fixtures only to a temporary directory", "status": "confirmed", "lines": "_test_tools_heb.py:405,416-417,1013-1015,1035-1040; _test_marks_tools_heb.py:676-680,958-960"},
   {"claim": "_test_marks_tools_heb.py --manifest OUT.json also writes OUT.json", "status": "confirmed (also an unstated --tools-dir DIR option, read-only)", "lines": "_test_marks_tools_heb.py:40-44,974-979"}],
  "write_sites_paragraph": [
   {"claim": "check_atomic_isolation.py writes SP/Heb/review_scope.json for ../draft_rows_combined.jsonl (also its default), else <input>.review_scope.json beside the input", "status": "confirmed", "lines": "check_atomic_isolation.py:69,147-151"},
   {"claim": "check_web_quotes.py --selftest and check_universals.py --selftest write only to a temporary directory", "status": "confirmed", "lines": "check_web_quotes.py:234-238; check_universals.py:213-216"},
   {"claim": "_adapt_tools_heb.py --stage DIR writes tools plus py_compile __pycache__ into DIR, refuses Heb/tools and Rom/tools; --install writes into Heb/tools, refuses on residual, stale stage, differing destination; installs tool by tool after the residual check; --extra-spec", "status": "confirmed", "lines": "_adapt_tools_heb.py:183-215 (--stage accepts any other directory, SP subdirectories included)"},
   {"claim": "no other write site in check_web_quotes, check_refs_mirror, check_universals, check_register, check_tiling, sweep, check_atomic_isolation, _punct_boundary_sweep, _audit_book_token_transform", "status": "confirmed by the lane's write-pattern sweep (open/write_text/write_bytes/json.dump/replace/rename/shutil/mkdir/unlink/tempfile/py_compile)"},
   {"claim": "_test_ngram7_mask.py", "status": "defect: unstated write site", "defect": "K2-H5"}]
 },
 "invocation_and_encoding": {
  "run_instruction": {"status": "confirmed with qualifications", "notes": [
   "-B: every tool-launched subprocess passes -B (run_validator_suite.py:66, _test_tools_heb.py:409, _test_marks_tools_heb.py:45,78, _test_ngram7_mask.py:36, check_web_quotes.py:238, check_universals.py:216, _toolkit_selfcheck.py:711).",
   "PYTHONUTF8=1 is load-bearing for the suite: members print JSON with ensure_ascii=False and only the normalizer and the selfcheck reconfigure stdout. The suite passes no env, so members inherit it. INFERRED, not run: on Windows without it a member that prints Greek crashes, becomes ERROR, and the suite goes HARD RED. That fails closed.",
   "'from this directory': every tool anchors its data paths on __file__. Only cap_sweep's default rows.jsonl and relative arguments depend on the working directory. With the working directory at Heb/tools, a relative output argument lands in SP: _test_ngram7_mask.py OUT_DIR (K2-H5), _test_marks_tools_heb.py --manifest, _adapt_tools_heb.py --stage DIR."]},
  "skeleton_code": "greek_lib.py:92-96. NFD; drop every category-Mn character, which removes all accents (U+0300/0301/0342...), both breathings (U+0313/0314), diaeresis and iota subscript (U+0345); casefold, which already folds final sigma, and the explicit ς->σ is redundant; delete U+02BC, U+2019, U+1FBD, U+1FBF and U+0027 (checked before the P/S/Z test); turn every other P*, S* and Z* character into a space; collapse whitespace and strip. The SBLGNT signs U+2E00-2E05 are Po and become spaces. U+037E decomposes to U+003B under NFD and becomes a space. Digits and Cf/Cc characters are kept.",
  "toolkit_skeleton_note": "confirmed (TOOLKIT.md:240-243), with one wording qualification: 'every combining mark' is category Mn only. Greek has no Mc/Me, so INFERRED there is no practical difference.",
  "quote_tier_and_elision": "confirmed. citation_sweep requires byte (513-526). A cross-witness elided quote matches at skeleton at best, because NFC and strip_accents keep U+2019 and U+02BC and only the skeleton deletes them (greek_lib.py:71,84-96).",
  "docstrings": [
   {"file": "greek_lib.py", "status": "defect: says punctuation 'removed'; code spaces it", "defect": "K2-H9"},
   {"file": "heb_lib.py", "status": "SIGLA paragraph superseded by K2-D10, as TOOLKIT says. It still says to run python -B heb_lib.py, and TOOLKIT forbids that from a lane, so TOOLKIT governs. The rest matches the code."},
   {"file": "citation_sweep.py", "status": "matches code. It names 'the minuscules' as cross-tradition, and only the class word is caught, not their numbers, which TOOLKIT states correctly."},
   {"file": "normalize_greek_in_json.py", "status": "matches code (tiers, refusal, --write)"},
   {"file": "run_validator_suite.py", "status": "'Runs, in order' omits role_tokens and placeholders. TOOLKIT already says the HARD set lives in code."}]
 },
 "selfcheck_coverage": {
  "pin_count": 27,
  "pins": [
   {"pin": 1, "toolkit_line": 27, "guards": "303 verses / 13 chapters", "reads": "verse_inventory.json + len(Heb_rp/Heb_sbl bytes)", "note": "TOOLKIT cites web_greek_verse_check.json; section 2 (509-511) cross-checks it"},
   {"pin": 2, "toolkit_line": 31, "guards": "identity flags, 0 zones", "reads": "web_greek_offset_map.json"},
   {"pin": 3, "toolkit_line": 31, "guards": "Divergent chapters [], 0, 0", "reads": "web_greek_verse_check.json"},
   {"pin": 4, "toolkit_line": 32, "guards": "13:26 / 14:1 / 13:25 and the REFS RED sentence; heb_lib refuses both", "reads": "verse_inventory.json + heb_lib (does not exercise citation_sweep)"},
   {"pin": 5, "toolkit_line": 37, "guards": "302 seams, 3 allocation seams listed, 113 identical", "reads": "heb_device_inventory.json gaps.G3/totals + bytes"},
   {"pin": 6, "toolkit_line": "38-40", "guards": "each seam's LCS gain and moved words", "reads": "bytes (gains) + gaps.G3"},
   {"pin": 7, "toolkit_line": 46, "guards": "RP 303 lines, 4987 tokens", "reads": "Heb_rp.txt bytes"},
   {"pin": 8, "toolkit_line": 46, "guards": "SBLGNT 303 lines, 4935 tokens", "reads": "Heb_sbl.txt bytes"},
   {"pin": 9, "toolkit_line": 47, "guards": "119 difference verses", "reads": "bytes via skeleton"},
   {"pin": 10, "toolkit_line": 48, "guards": "183 signs over 115 verses", "reads": "bytes"},
   {"pin": 11, "toolkit_line": 49, "guards": "0 double brackets", "reads": "bytes"},
   {"pin": 12, "toolkit_line": "188 and 236", "guards": "NFC throughout; U+003B counts", "reads": "bytes (Q037E MEASURED as U+037E at selfcheck line 201)"},
   {"pin": 13, "toolkit_line": 237, "guards": "elision counts", "reads": "bytes"},
   {"pin": 14, "toolkit_line": 50, "guards": "0 Hebrew code points", "reads": "bytes"},
   {"pin": 15, "toolkit_line": 92, "guards": "RP 23 + 0; WEB 83 + 3", "reads": "pmarks_Heb.json"},
   {"pin": 16, "toolkit_line": 95, "guards": "0 / 0", "reads": "pmarks_Heb.json"},
   {"pin": 17, "toolkit_line": 96, "guards": "11 footnote verses, 11 marks", "reads": "pmarks_Heb.json + WEB bytes"},
   {"pin": 18, "toolkit_line": 100, "guards": "85 keys / 27 families", "reads": "heb_device_inventory.json"},
   {"pin": 19, "toolkit_line": 102, "guards": "31 self-assertions all true", "reads": "heb_device_inventory.json"},
   {"pin": 20, "toolkit_line": "105-116", "guards": "every how-to line verbatim", "reads": "heb_device_inventory.json"},
   {"pin": 21, "toolkit_line": 190, "guards": "WEB extract 503 lines, 303 verse lines", "reads": "WEB bytes + inventory web_format"},
   {"pin": 22, "toolkit_line": "126-147", "guards": "parent rows id/span/verses", "reads": "strategy_plan_Heb.json"},
   {"pin": 23, "toolkit_line": "151-158", "guards": "part rows id/span/verses only", "reads": "strategy_plan_Heb.json"},
   {"pin": 24, "toolkit_line": "161-168", "guards": "each scrutiny disposition string", "reads": "strategy_plan_Heb.json"},
   {"pin": 25, "toolkit_line": "171-173", "guards": "each seam disposition, order = allocation seams", "reads": "strategy_plan_Heb.json + inventory"},
   {"pin": 26, "toolkit_line": 102, "guards": "Reading candidates: 189", "reads": "heb_device_inventory.json"},
   {"pin": 27, "toolkit_line": "whole file", "guards": "E-65 floor over TOOLKIT.md", "reads": "predecessor sources"}],
  "every_pin_reads_its_figure_from_data": "confirmed. Each predicate formats its figure from loaded artifacts or bytes (_toolkit_selfcheck.py:358-449) and none types a figure. Pin 1 reads verse_inventory.json rather than the file TOOLKIT line 27 cites (note only).",
  "artifacts_only": "confirmed: --artifacts-only skips exactly section 6 (682-704), which holds the TOOLKIT readability, CR, all 27 pins (the TOOLKIT E-65 pin among them), the probe-only TOOLKIT floor and the chapter:verse existence check. Sections 1-5 and 7 run unchanged.",
  "unguarded_figures": [
   "L27 longest chapter 11 (40 vv), then 10 (39); shortest 8 (13 vv)",
   "L37 class counts allocation_differs 3, crossing_is_an_alignment_tie 1, same_allocation_wording_differs 185 (identical 113 is pinned; section 2 checks the classes against the inventory, not the TOOLKIT text)",
   "L39 the spelling pair τεσσαρακοντα / τεσσερακοντα",
   "L41 7:21|7:22 alignment tie, LCS gain 0",
   "L48 per-code-point counts U+2E00 117, U+2E02 33, U+2E03 33; '2 device hits have a sign inside the matched span'",
   "L92 '3 distinct verses (1:5, 2:8, 10:16)'; 'the two agree on 23 starts'",
   "L93 'SBLGNT variant-site verses: 115' (the L48 copy is pinned)",
   "L94 'RP/SBLGNT difference verses: 119' (the L47 copy is pinned)",
   "L100 the 27 per-family counts",
   "L101 the position census (ten numbers)",
   "L102 46 keys, 15 _PAIRS sets, DEVICE_NO_ONSET 0, 8 families, 4 predecessor keys, reading-candidate breakdown 1/183/4/1 (the total 189 is pinned)",
   "L104 '(12 lines ...)'",
   "L151-158 the part table's parents and internal-seam columns",
   "L160 'Scrutiny targets (8'; L170 'Seam dispositions (3'; L175 the cal_no_onset rule and its verse list; L177 'Lenses: 3'; L179 '7 device review items', '3 seam dispositions', '21 questions', 'lists 7'",
   "L187-188 '303 lines' in the data table",
   "L190 all but 503 and 303: 13 banners, 83 bare and 2 with text, m 1, q1 38, q2 50, 13 blank lines, 11 note sites, 66 U+2019",
   "L195 'total 303'",
   "L66 second copy of '13:26 and 14:1 name no verse' (L32 is pinned)",
   "tool-contract figures (not book figures; verified by this lane from code, no pin): L77 49 papyri and 43 Gregory-Aland numbers; L210 7 families; L216 16 keys and 85 formula keys; L267 36 sources; L268 2 toolkits; L270 29 Python files"]
 },
 "e65_guard": {
  "sees": "The number set is every integer VALUE >=100 found at any depth in the 36 predecessor JSON files named in PREDECESSOR_JSON (dict values and list items; not keys, not strings, not floats, not booleans), plus every NUM token in the generated region ('## Book facts' to '## Staged tools') of the 2 predecessor toolkits, with U+XXXX code points blanked first. From that set it subtracts every integer VALUE anywhere in the 7 Hebrews TOP_JSON files, and keeps only x >= 100 (_toolkit_selfcheck.py:328-355). It looks for those numbers with NUM in three places: the string VALUES of the 7 Hebrews TOP_JSON files, every str ast.Constant (docstrings and f-string parts included) of the 29 OWN_PY files, and TOOLKIT.md minus two verified phrases (pin 27, only without --artifacts-only) (648-679,447-448). The source list comes from the code's own tuples, PREDECESSOR_JSON (36 paths) and PREDECESSOR_TOOLKITS (2), read under SP or --pred-root DIR. It covers five earlier books only: John, Dan, Ezek, 1Cor and Rom.",
  "earlier_book_findings": {
   "ignores_numbers_below_100": "CONFIRMED (line 355 'x >= 100'). The probe only measures the 10-99 band (645-654,730-732).",
   "cannot_flag_a_true_figure": "CONFIRMED, and wider than a true figure: any integer value anywhere in the 7 Hebrews JSON files is subtracted (line 355), whether or not it is a book figure. MEASURED on heb_device_inventory.json alone: 22 distinct integers >=100 (18 in 100-999, 4 in 1000-9999, max 4684). The other 6 files are not pinned to this lane.",
   "blind_to_non_integers": "CONFIRMED. JSON floats and toolkit decimals are only counted for the probe (259-260,351,734-735), and NUM rejects decimals in targets (202)."},
  "blind_spots": [
   "B1 (<100), B2 (Hebrews-JSON integer masking), B3 (non-integers): as above, all three disclosed in TOOLKIT.",
   "B4 self-masking. A leaked predecessor figure stored as an integer VALUE in a named Hebrews JSON file is never scanned, because only string values are scanned. It also enters own_ints and so exempts that number everywhere, in TOOLKIT.md and Python strings too. TOOLKIT's wording 'a number that is also an integer anywhere in a named Hebrews JSON file' covers this logically but does not say the integer may itself be the leak.",
   "B5 source-side NUM limits. Predecessor-toolkit numbers followed by a comma, or preceded by a period, colon or comma, are never collected (same NUM, line 350). TOOLKIT states those limits only for targets. Undisclosed, low impact.",
   "B6 E65_EXEMPT matches its context anywhere in the same string, not around the occurrence. Undisclosed (DEFECT K2-H7).",
   "B7 the TOOLKIT floor deletes two verified phrases before scanning. Undisclosed (DEFECT K2-H8).",
   "B8 the source books. Only five earlier books are sources. Revelation, which precedes Hebrews in OW-36's queue, and every other closed campaign book contribute nothing. Disclosed generically as 'a predecessor figure in a file it does not name'.",
   "B9 --absent-ok on an OWN_PY name skips that file's scan and the sys.path probe for it, and the verdict can still be GREEN; it only lists the declaration (671,717,740). This matches TOOLKIT's statement and is listed for completeness.",
   "B10 Hebrews files outside the 29+7 named are not scanned, e.g. ngram7.py.pre_ba1f8a14003d, book_strategy_Heb.md, role_tokens_phase.json and lane briefs. Disclosed generically."],
  "options": [
   {"spot": "B1 <100", "options": [["lower the floor to 10 for numbers bound to a unit word (N verses/chapters/lines/signs)", "regex upkeep; a two-digit band full of true Hebrews counts, so many exemptions"], ["leave as is and keep it a review-lane duty", "zero cost; the earlier book's miss class stays open"]]},
   {"spot": "B2/B4 Hebrews-integer masking and self-masking", "options": [["subtract only integers re-derived from bytes or declared in a provenance-bearing Hebrews figure manifest, instead of every JSON integer", "a manifest to author and keep current; more hits to triage"], ["also scan Hebrews JSON integer values and flag one equal to a predecessor integer at the same key path", "per-book schema mapping; collisions on generic counts"], ["pin every TOOLKIT figure of three or more digits (close the unguarded list)", "about 40 more pins; the TOOLKIT side only"]]},
   {"spot": "B3 non-integers", "options": [["collect predecessor floats and decimals and search DECIMAL matches by exact string", "small code change; rounding variants still pass"]]},
   {"spot": "B5 NUM adjacency", "options": [["let NUM accept a trailing comma and a comma+space before, keeping the chapter:verse exclusions", "tiny regex change; a few list-context false positives"]]},
   {"spot": "B6 exemption breadth", "options": [["require the number's match offset to fall inside a match of the context in that string", "small code change; some contexts need rewording; exempt_used still proves no stale entry"], ["keep the code and adopt K2-H7's TOOLKIT wording", "text only; the breadth stays"]]},
   {"spot": "B7 phrase deletion", "options": [["adopt K2-H8's wording", "text only"], ["replace the deletion with an E65_EXEMPT-style TOOLKIT entry keyed on the byte-verified value", "small code change"]]},
   {"spot": "B8 source books", "options": [["add Revelation's and every closed book's Phase 0 JSON by exact path", "E-19 path upkeep; a larger number set saturates 100-999 and raises collisions"], ["add only figures unique to one predecessor book", "a derived list to build and review"]]},
   {"spot": "B10 unnamed Hebrews files", "options": [["name the .pre_ copies, book_strategy_Heb.md and every lane brief by exact path, or drive the target list from a manifest", "per-artifact upkeep under E-19"]]}]
 },
 "rules_naming_tools": [
  {"rule": "OW-10: cure verification bound to artifact_sha256_at_run plus a distinct-checker review", "tool": "SP/campaign/_cure_verification.py", "pinned": True, "status": "confirmed from its docstring (lines 3,13,19,22-23,31-33) and code lines 69,96-99; the full code was not read and nothing was run"},
  {"rule": "E-62: every launch message is a file that _launch_message_check.py MATCHes before launch", "tool": "SP/campaign/_launch_message_check.py", "pinned": True, "status": "confirmed that the tool checks and returns MATCH (exit 0) or a gap (lines 11,13,33). The 'before launch' order is procedure; the tool cannot enforce it."},
  {"rule": "E-65 floor", "tool": "_toolkit_selfcheck.py", "pinned": True, "status": "confirmed with DEFECTs K2-H7 and K2-H8"},
  {"rule": "the plan is checked by ../_validate_strategy_heb.py", "tool": "_validate_strategy_heb.py", "pinned": False, "status": "not verified"},
  {"rule": "TOOLKIT generated sections, byte sweeps and refusal; skeleton behaviours tested", "tool": "gen_toolkit_heb.py", "pinned": False, "status": "not verified"},
  {"rule": "execution-id capture contract", "tool": "SP/campaign/CAPTURE_CONTRACT.v3.md (a contract, not a tool)", "pinned": False, "status": "not verified"}],
 "provenance": [
  "Each OW-18 overstatement found is a DEFECT above: K2-H1, H3, H4, H6, H7, H8.",
  "normalize_greek_in_json.py 'every string at any depth': string values only; dict keys are neither scanned nor rewritten (note, low impact).",
  "skeleton 'drops every combining mark': category Mn only (note).",
  "_toolkit_selfcheck chapter:verse check also skips tokens touching a word character or preceded by '.', ':' or '+', e.g. '13:26a' (CV, line 204) (note).",
  "ngram7: a stripped quote, Greek run or ref becomes a space, not a segment break, and prose() joins all string fields, so 7-grams bridge them. TOOLKIT claims nothing else (note).",
  "_adapt_tools_heb.py --stage refuses only Heb/tools and Rom/tools themselves, so an SP subdirectory is accepted. TOOLKIT's statement is exact (risk note).",
  "check_role_tokens.py reads its rows as JSONL whatever the suffix (note)."],
 "defects": D,
 "what_i_could_not_verify": [
  "Anything that needs a run; I ran no pinned file. Whether the selfcheck is GREEN on the current artifacts, whether --marks3d-selftest and the fixture tests pass, and whether each member emits parseable JSON on real rows.",
  "gen_toolkit_heb.py: create-only, LF, reads only the files it names, writes only OUT.md, byte sweeps with refusal, skeleton behaviours tested. The file is not pinned, so its write sites are unchecked.",
  "../_validate_strategy_heb.py (the plan contract) and SP/campaign/CAPTURE_CONTRACT.v3.md: not pinned.",
  "Whether _test_tools_heb.py asserts every arm in citation_sweep's docstring. Only lines 744-759 were seen.",
  "The full docstring contracts of check_web_quotes, check_refs_mirror, check_universals, check_register, check_tiling, sweep, _punct_boundary_sweep and _audit_book_token_transform, which TOOLKIT delegates to the docstrings. Only their write sites and argv were swept.",
  "The integer sets of the 6 Hebrews TOP_JSON files other than heb_device_inventory.json, and the current role_tokens_phase.json value. Neither is pinned.",
  "_cure_verification.py and _launch_message_check.py beyond their docstrings and the grep lines.",
  "Whether Revelation Phase 0 files exist (E-19 forbids probing).",
  "Windows console failure without PYTHONUTF8: INFERRED from code, not run."],
 "e19_selfreport": "I ran no directory listing, no glob and no recursive search. Every file was opened by the exact path the brief gives, and every search ran inside one named file.",
 "limit": "This is a code audit of contracts only. I did not re-measure book figures (the other lane's method), I read code in ranges, and I executed nothing pinned. The findings are an input to Fable's end review (OW-28), not a substitute for it. Author and grader share one set of weights (OW-25 downgrade statement).",
}
R["tool_calls_used"] = 51
p = OUT / "toolkit_review_k2.json"
b = (json.dumps(R, ensure_ascii=False, indent=1) + "\n").encode("utf-8")
assert b"\r" not in b
p.write_bytes(b)
sha = hashlib.sha256(b).hexdigest()
delta = {"schema": "m8_review_delta.v1", "reviewer_id": "heb_toolkit_review_k2_a1", "execution_id": "heb_toolkit_review_k2_a1#e1",
         "input_identities": {"BRIEF_K2.md": "2271b44bdebb94bc17f0b06351b57b43578468c68ddb783bea61f9ca9d59aaab",
                              "TOOLKIT.md": "5cae83e6ca3955aefba4fb4a24f85e49c52513da5a361abd0e7a2f70d201fc96",
                              "all_36_pins": "MATCH (pin_check.py)"},
         "previous": None,
         "completed_units": [{"id": s, "evidence": "toolkit_review_k2.json key " + s} for s in
                             ["tool_table", "invocation_and_encoding", "selfcheck_coverage", "e65_guard", "rules_naming_tools", "provenance", "defects"]],
         "next_cursor": None, "pending_checks": [], "status": "ready_for_final_check", "accepted": False,
         "final_sha256": sha}
(OUT / "delta_01.json").write_bytes((json.dumps(delta, ensure_ascii=False, indent=1) + "\n").encode("utf-8"))
sec = R["defect_count_by_section"]
fm = "\n".join([
 "# Lane K2 (heb_toolkit_review_k2_a1#e1, claude-opus-5-5, grader_fallback OW-25) - final message",
 "",
 "- verdict: not_fit (%d DEFECTs stand; each carries an exact TOOLKIT.md correction, find string verified unique)" % len(D),
 "- DEFECT count by section: " + ", ".join("%s %d" % (k, v) for k, v in sec.items()),
 "- defects: " + "; ".join("%s %s" % (d["id"], d.get("tool", d["section"])) for d in D),
 "- all 36 pinned digests MATCH; ran no pinned file",
 "- sha256 of toolkit_review_k2.json: " + sha,
 "- E-19: I ran no listing and no glob.",
 ""])
(OUT / "final_message.md").write_bytes(fm.encode("utf-8"))
print(json.dumps({"sha256": sha, "defects": len(D), "by_section": sec, "bytes": len(b)}, ensure_ascii=False))
