#!/usr/bin/env python3
"""Register sweep, Mark - FLAGS suite member (E-06 + the E-18 residual arms).

Detects workflow/administrative language in ROW PROSE (the register-bleed
class every book has shipped some of; Isa's postcheck found a 53-occurrence
corpus-wide instance that survived three corpus versions because the sweep
was not Tier-0). Pattern list HARDENED per the Isa postcheck residuals:
"that row" and "cross-part" now have their own arms.

TOOLFIX-5 (ezek_controlling_rulings_a1#e10 ruling TOOLFIX-5): scans the CONTENT
fields of row objects - boundary_rationale,
strongest_rejected_alternative, device_notes, literature_type_guess, and every
element of boundary_evidence_refs, observed_substrate_signals and
strong_or_hebrew_tags_used. Identity fields (decision_id, writer_decision_id,
writer_part, writer_attempt_id, parent_collection, span, unit_type,
confidence, chunk_index_in_book) are never scanned. Curly-quoted WEB spans
and Hebrew runs are masked first (source text is never charged).
EXEMPT by campaign law: self-reference ("this unit" / "this row"), and the
sanctioned "(sweep: N verses)" citation shorthand (not matched by any arm).
Flags are TRIAGE CANDIDATES (E-12 law: disposition by content, never
auto-suppress, never auto-fail) - the suite carries them as flags, not RED.
TF-1 (john_controlling_rulings_r1_a1#e1, S1-03 and CWO-JOHN-01): (a) class mark_as_agent reads boundary_rationale,
strongest_rejected_alternative and device_notes SENTENCE BY SENTENCE (split on . and ; with citation and
abbreviation dots protected as check_universals does) and flags a sentence in which a pilcrow, paragraph mark, sign,
chapter division or verse division is followed within 60 characters by a seam verb (opens, marks, sets, begins,
closes, decides, drives, divides, tipped, tips, settles and their forms), unless the sentence says the mark informs,
decides nothing, does not decide, never decides, is not deciding, is not weighed, or stands rather than the driver.
The predicate is the ruling's, verbatim. Section 8 rule 3 lets a mark inform a seam and never decide it. A hit is a
triage candidate dispositioned by content; a noun use ('a pilcrow at the close side') is recorded, never coded out.
(b) artifact_referent gains 'inventory'/'inventories'; bare_rule_id gains 'as <letter><digits> asks/requires/says'.
Both arms only ADD flags.
Usage: check_register.py rows.jsonl [more...]   |   check_register.py --selftest
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from mark_lib import GREEK_RUN


def _mask_greek(m):
    """1Cor logic change (T2): a Greek run is masked as the predecessor's Hebrew run was. greek_lib's GREEK_RUN also
    matches a lone U+2019 apostrophe, so a match holding no Greek letter is left as it stands (English apostrophes
    survive for the arms that read them)."""
    return " " if re.search("[Ͱ-Ͽἀ-῿]", m.group(0)) else m.group(0)

PROSE_FIELDS = ("boundary_rationale", "strongest_rejected_alternative", "device_notes")
# TOOLFIX-5 (ezek_controlling_rulings_a1#e10 ruling TOOLFIX-5 (1)): the content-field scope and the identity exemptions
CONTENT_STR_FIELDS = PROSE_FIELDS + ("literature_type_guess",)
CONTENT_LIST_FIELDS = ("boundary_evidence_refs", "observed_substrate_signals", "strong_or_hebrew_tags_used")
IDENTITY_FIELDS = ("decision_id", "writer_decision_id", "writer_part", "writer_attempt_id", "parent_collection", "span",
                   "unit_type", "confidence", "chunk_index_in_book")   # never scanned; --selftest proves each exemption

CLASSES = {
    "positional_row_reference": re.compile(
        r"\bthat row\b|\bat that row\b|"
        r"\bthe (?:previous|next|preceding|following|prior) row\b|"
        r"\brow (?:above|below)\b|\bneighbou?ring row\b|\bsibling row\b|"
        r"\b(?:previous|next|preceding|following) (?:decision|entry)\b", re.I),
    "cross_part_or_part_range": re.compile(
        r"\bcross-part\b|\bpart boundary\b|\bthis part\b|\bwriter part\b|"
        r"\bassigned range\b|\bpart['’]s\b|\bbatch\b|\bP\d{2}\b(?![-\d])", re.I),
    "decision_id_in_prose": re.compile(r"\bP\d{2}-\d{3}\b"),
    "governance_tooling": re.compile(
        r"\b\w+\.(?:py|jsonl|json|md|txt)\b|\bvalidator\b|\bchecker\b|\btoolkit\b|"
        r"\bTier-0\b|\bthe suite\b|\borchestrator\b|\battempt id\b|"
        r"\bwork order\b|\b(?:writer|author|peer|primary|spot) brief\b|"
        r"\bper the brief\b", re.I),
    "review_actor": re.compile(
        r"\bboss\b|\bpeer review\w*\b|\bpeer remedy\b|\breviewer\b|"
        r"\bprimar(?:y|ies) (?:packet|review)\b", re.I),
    "erratum_repair_narration": re.compile(
        r"\berrat(?:um|a)\b|"
        r"\brepair(?:ed|s)?\b(?=[^.;]{0,60}\b(?:order|remedy|wave|install|defect|original|cure)\b)|"
        r"\b(?:order|remedy|wave|install|defect|original)\b[^.;]{0,60}\brepair(?:ed|s)?\b|"
        r"\bcured?\b(?=[^.;]{0,60}\b(?:order|remedy|wave|defect|class)\b)", re.I),
    "session_wave_reference": re.compile(
        r"\bthis (?:session|wave|cycle)\b|"
        r"\bthe (?:writer|author|peer|spot|micro) wave\b", re.I),
    "strategy_citation": re.compile(
        r"§\s*\d|\bbook_strategy\b|\bstrategy file\b|\bper the strategy\b|"
        r"\bgate ruling\b|\bowner gate\b", re.I),
    # S1-05 (ezek_controlling_rulings_a1#e4 ruling TOOLFIX-2 (b)): the ruling's phrasings, verbatim [CWO-EZ-14]
    "author_wave_register_s1_05": re.compile(
        # REG-TF2-1 (ezek_controlling_rulings_a1#e5): the 'former ... span', 'prior ... reading' and rows arms widened to S1's
        # own phrasings, 'rows of' refused, and 'previously held|drafted|spanned|read as' added
        r"\boriginally drafted\b|\bformer (?:[\w.\-–]+ ){0,2}(?:span|row)\b|\bprior [\w:.\-–]+(?: [\w:.\-–]+)? reading\b|"
        r"\bcorrection to an earlier\b|\bpreviously (?:held|drafted|spanned|read) as\b|"
        r"\b(?:preceding|next|following) row\b|\brow (?:before|after)\b|\b(?:one|middle|last) of \w+(?: [\w-]+)? rows\b(?!\s+of\b)|"
        r"\bstrategy['’]s\b|\bthe (?:ruling|order)['’]s\b|\bposture\b|\bofficially[- ]inventoried\b|"
        r"\b(?:ends|opens|closes|begins) the part\b|\bthe part['’]s\b", re.I),
    "staged_file_stem": re.compile(
        r"\bverse_map\w*\b|\bpmarks\w*\b|\bdevice_inventory\b|\boffset_map\b|"
        r"\bconsonantal_index\b|\bTOOLKIT\b|\bmark_lib\b|\bMark_rp\w*|\bMark_sbl\w*|\bMark_web\w*", re.I),
    # TOOLFIX-5 (2): #e9 S2-15 (3)'s arms - a guarded non-possessive 'the strategy' and the CWO-EZ-21 arms
    "strategy_noun": re.compile(r"\bthe strategy\b(?!['’]s)(?!\s+(?:of|to|for|by)\b)", re.I),
    # ---- #e15 Q9(b): three arms, each a FLOOR under section 8's rule that BARRED REFERENTS ARE BARRED BY
    # CLASS. The checker's patterns are not the rule; a paraphrase of a barred referent is barred too, which
    # is why the orchestrator's own replacement phrase "the division plan" appears in arm (iii).
    "bare_rule_id": re.compile(
        r"\b(?:A\d{1,2}|C\d|D\d{1,2}|R\d{1,2})\b(?=[^.;]{0,40}\b(?:disclosure|disclose[sd]?|weigh(?:ed|ing)?|"
        r"order(?:ed|s)?|limb|class|rule)\b)"
        r"|\b(?:disclosure|disclose[sd]?|weigh(?:ed|ing)?|order(?:ed|s)?|limb|class|rule)\b[^.;]{0,40}?"
        r"\b(?:A\d{1,2}|C\d|D\d{1,2}|R\d{1,2})\b"
        r"|\bCUT-RULE\b|\bCONF-CAL\b|\bDEF-A4[A-Z-]*\b|\bMARKS-3D\b|\bOSS-VOCAB\b"
        r"|\blimb \([ab]\)|#e\d+(?:\s*Q\d+)?"
        r"|\bas [A-Z]\d{1,2} (?:asks|requires|says)\b", re.I),   # TF-1 (b), S1-03: W6-002 'as C1 asks'
    "repair_narration": re.compile(
        r"\bis withdrawn\b|\bwas (?:measured|found) (?:false|FALSE)\b|"
        r"\bearlier (?:denial|form|version|reading|claim)\b|\breworded because\b|"
        r"\bno longer (?:claims|asserts)\b|\bcorrected (?:from|here)\b|"
        r"\brecorded (?:rather than|not) (?:silently )?absorbed\b|\bthe audit\b|\bsuperseded\b", re.I),
    "artifact_referent": re.compile(
        r"\bthe division plan\b|\bpinned\b|\bdigest\b|\bthe (?:device|verse) census\b|"
        r"\bthe section-mark record\b|\bthe (?:marks|kq|paseq) (?:record|layer|input)\b|"
        r"\b[a-z]+_[a-z_]+\.[a-z_]+(?:\.[a-z_]+)+\b|"
        r"(?:strategy|plan)\b[^.;]{0,30}?\bline \d+|\bline \d+[^.;]{0,30}?\b(?:strategy|plan)\b|"
        # step-5 additions (#e15 Q9(a): never a record, census, plan, inventory, worklist, digest or key)
        r"\b(?:this|the|that) extract\b|\bthe (?:[\w-]+ )?inventory\b|\bthe census\b|\bthe worklist\b|"
        r"\bthe (?:[\w/-]+ )?disclosure layer\b|\(\d+-list\)|\b\d+-list\b|\boperative[- ](?:category|classification)\b"
        r"|\binventor(?:y|ies)\b", re.I),   # TF-1 (b), S1-03: W6-001/002 'staged mark inventory', 'device inventory'
    # #e16 tool order (R-10): the rows' own SCHEMA VOCABULARY in prose - grade enum tokens used as words, unit_type enum
    # values in their underscore form, parent-collection labels next to seam talk, and the 'tier-N' scale label. A floor.
    "schema_vocabulary": re.compile(
        r"\bmedium_low\b|\bthe row['’]s (?:high|medium|low)\b(?!\s+(?:confidence|certainty))|"
        r"\b(?:held|graded|holds|grade) at (?:high|medium|low)\b(?!\s+(?:confidence|certainty))|"
        r"\bunit_type\b|\b[a-z]+_(?:oracle|lament|vision|narrative|list|law|report|unit|sign_act|dispute|disputation|allegory)\b|"
        r"\bP(?:[1-9]|1[01])\b(?=[^.;]{0,24}\b(?:opens?|seam|parent|collection)\b)|"
        r"\b(?:opens?|seam|parent|collection)\b[^.;]{0,24}\bP(?:[1-9]|1[01])\b|\btier-[134]\b"),
    "ledger_id": re.compile(r"\bE-\d{2}\b"),
    "campaign_talk": re.compile(r"\bcampaign\b", re.I),
    # TOOLFIX-5 (2): the six CWO-EZ-22 arms, copied from ezek_controlling_rulings_a1#e10 corpus_wide_orders
    "rule_as_authority": re.compile("\\b(?:per|under|by|within|against) (?:the|a|this|its|that|the same|the book['’]s own) (?:[\\w'’/-]+ ){0,3}?(?:rule|guard|instruction|list-guard|exception|convention)s?\\b", re.I),
    "rule_verb": re.compile("\\b(?:the|a|this|its) (?:[\\w'’/-]+ ){0,3}?rules? (?:requires?|holds?|treats?|bars?|forbids?|applies|fixes|names?|says?|is absolute|admits?|allows?|licen[cs]es?|reserves?|places?|puts?|keeps?|makes?)\\b", re.I),
    "named_rule_or_guard": re.compile("\\b(?:the|a|this|its) (?:standing|governing|granularity|frame-spine(?:['’]s own)?|closed-vocabulary|list-guard|chapter-division|cross-seam|qinah-never-split|refrain-closes-a-unit|operative-category deviation-with-disclosure|structural dateline|cutting|book['’]s own|over-split|under-three-verse|under-3-verse|whole-chapter|complete-unit) (?:rule|guard|cap guard|default|instruction|list-guard|list|exception|allowance|floor)s?\\b", re.I),
    "flagged_guard_talk": re.compile('\\bflagged (?:region|zone|ch\\b|for\\b|in the|doubled-note|\\d)\\w*|\\bregion is flagged\\b|\\bfrontier-flagged\\b|\\bcap guard\\b|\\bzone review\\b|\\blow confidence is expected\\b', re.I),
    "disguised_strategy": re.compile("\\bauthori[sz]ed (?:as an? |exception)|\\bthe (?:one )?authori[sz]ed\\b|\\bexception (?:named|recorded)\\b|\\bnamed exception\\b|\\bover-split guard['’]s\\b|\\bclosed vocabulary\\b|\\bsometimes described as\\b|\\bdisclosed exception\\b", re.I),
    "launch_assignment_staged_actor": re.compile("\\blaunch(?:ed|ing)? (?:message|brief|order)s?\\b|\\bthe assignment\\b|\\bassigned (?:parent )?seam\\b|\\bstaged (?:inventory|extract|file|tools?|map|formula inventory|book-wide sweep)\\b|\\bstaged extract['’]s\\b|\\bdisclosure inventory\\b|\\bdenominator reconciliation\\b|\\bpaseq_tally\\b|\\bthe writer\\b|\\bruled seam\\b|\\bstanding instruction\\b|\\bcap_sweep\\b", re.I),
}
# TOOLFIX-5 (2): the oss arm, applied to observed_substrate_signals elements only
OSS_CLASSES = {"oss_parashah_key": re.compile(r"closure\.(?:parashah_\w+|pe|samekh)\b")}
# TF-1 (a): CWO-JOHN-01, verbatim from the ruling; prose fields only, one test per sentence
MARK_AGENT = re.compile(r"\b(?:pilcrows?|paragraph marks?|signs?|chapter divisions?|verse divisions?)\b"
                        r"(?:(?![.;]).){0,60}?\b(?:opens?|opening|(?-i:marks?)|sets?|begins?|closes?|decides?|decided|"
                        r"drives?|divides?|tipped|tips|settles?)\b", re.I)
MARK_INFORMS = re.compile(r"\binform(?:s|ed|ing)?\b|\bdecides nothing\b|\bdoes not decide\b|\bnever decides\b|"
                          r"\bnot deciding\b|\bnot weighed\b|\brather than the driver\b", re.I)
# check_universals' PROTECT, copied: a citation or abbreviation dot never ends a sentence
SENT_PROTECT = re.compile(r"Mark\.\d+\.\d+|\bPs\.|\bvv?\.|\bcf\.|\bch\.|\bvs\.|"
                          r"\bno\.|\be\.g\.|\bi\.e\.|\d\.\d", re.I)


def _sentences(s):
    """(start, end) of each sentence of s, split on . and ; outside a protected citation or abbreviation dot."""
    mask = bytearray(len(s))
    for m in SENT_PROTECT.finditer(s):
        for i in range(m.start(), m.end()):
            mask[i] = 1
    out, start = [], 0
    for i, ch in enumerate(s):
        if ch in ".;" and not mask[i]:
            out.append((start, i + 1))
            start = i + 1
    out.append((start, len(s)))
    return [(a, b) for a, b in out if b > a]


def rows_from(p: Path):
    text = p.read_text(encoding="utf-8-sig")
    if p.suffix == ".jsonl":
        return [json.loads(l) for l in text.splitlines() if l.strip()]
    data = json.loads(text)
    if isinstance(data, dict):
        return data.get("decisions", [v for v in data.values() if isinstance(v, dict)])
    return data


def content_leaves(row):
    """(field, text) for every content leaf; identity fields are never yielded (#e10 TOOLFIX-5 (1))."""
    for field in CONTENT_STR_FIELDS:
        s = row.get(field)
        if isinstance(s, str):
            yield field, s
    for field in CONTENT_LIST_FIELDS:
        for i, s in enumerate(row.get(field) or []):
            if isinstance(s, str):
                yield "%s[%d]" % (field, i), s


def scan_row(row, fname):
    flags = []
    did = row.get("writer_decision_id") or row.get("decision_id") or "?"
    for field, s in content_leaves(row):
        masked = GREEK_RUN.sub(_mask_greek, s)
        masked = re.sub(r"“[^”]*”", lambda m: " " * len(m.group(0)), masked)
        if field.startswith("observed_substrate_signals["):
            # the schema_vocabulary arm reads the rows' SCHEMA VOCABULARY used as words in PROSE. A signals element IS a
            # schema token by construction ('utterance.mid_unit'), so applying that arm here flags the field for being
            # what it is: three such flags stood on P07-003 and P07-004 with nothing wrong in either row. Every other
            # arm still applies - a signals element naming a file, a rule or another row is still a defect.
            classes = dict({k: v for k, v in CLASSES.items() if k != "schema_vocabulary"}, **OSS_CLASSES)
        else:
            classes = CLASSES
        for cls, pat in classes.items():
            for m in pat.finditer(masked):
                flags.append({"file": fname, "decision_id": did,
                              "field": field, "class": cls,
                              "match": m.group(0)[:60],
                              "context": s[max(0, m.start() - 60):m.start() + 80]})
        if field in PROSE_FIELDS:                      # TF-1 (a)
            for a, b in _sentences(masked):
                sent = masked[a:b]
                m = MARK_AGENT.search(sent)
                if m and not MARK_INFORMS.search(sent):
                    flags.append({"file": fname, "decision_id": did, "field": field, "class": "mark_as_agent",
                                  "match": m.group(0)[:60], "context": sent.strip()[:200]})   # masked text: a Greek run is one space
    return flags


def selftest() -> int:
    """TOOLFIX-5 (#e10 ruling TOOLFIX-5 (4)): each new arm fires on a ruled shape and in each widened field; each sanctioned
    form and each identity exemption stays GREEN; the unchanged classes still fire."""
    base = {"decision_id": "P01-001", "writer_decision_id": "P01-001", "writer_part": "p01", "writer_attempt_id": "a",
            "parent_collection": "P1", "span": "Mark.1.1-Mark.1.3", "unit_type": "oracle", "confidence": "high",
            "chunk_index_in_book": 1, "boundary_rationale": "", "strongest_rejected_alternative": "", "device_notes": "",
            "literature_type_guess": "", "boundary_evidence_refs": [], "observed_substrate_signals": [],
            "strong_or_hebrew_tags_used": []}

    def row(**kw):
        r = dict(base)
        r.update(kw)
        return r

    fire = [
        ("rule_as_authority", row(device_notes="a close held per the standing rule that a refrain closes the unit")),
        ("rule_verb", row(boundary_rationale="the granularity rule requires a formula-marked seam")),
        ("named_rule_or_guard", row(strongest_rejected_alternative="a two-verse row was rejected as the over-split guard")),
        ("flagged_guard_talk", row(device_notes="this region is flagged for the open question")),
        ("disguised_strategy", row(device_notes="the closed vocabulary names this type")),
        ("launch_assignment_staged_actor", row(boundary_rationale="this seam carries the least formula evidence of the assignment")),
        ("governance_tooling", row(device_notes="the byte text in Mark_rp.txt reads so")),
        ("staged_file_stem", row(device_notes="the Mark_web_clean extract reads so")),
        ("author_wave_register_s1_05", row(device_notes="the officially-inventoried utterance formula")),
        ("strategy_noun", row(boundary_rationale="as the strategy holds, the seam stands")),
        ("bare_rule_id", row(device_notes="the paragraph mark is disclosed under A10 at this seam")),
        ("bare_rule_id", row(device_notes="a close held per CUT-RULE limb (b)")),
        ("repair_narration", row(strongest_rejected_alternative="the earlier denial is withdrawn")),
        ("artifact_referent", row(device_notes="MEASURED from the section-mark record at its pinned digest")),
        ("artifact_referent", row(device_notes="the question the division plan holds for this chapter")),
        ("artifact_referent", row(device_notes="a rule the plan states at line 351")),
        ("ledger_id", row(device_notes="a cap disclosed (E-02)")),
        ("campaign_talk", row(device_notes="the campaign convention is followed")),
        ("oss_parashah_key", row(observed_substrate_signals=["closure.pe"])),
        ("rule_as_authority", row(boundary_evidence_refs=["rp:Mark.1.3 (held per the standing rule)"])),
        ("launch_assignment_staged_actor", row(literature_type_guess="oracle, as the writer held")),
        ("staged_file_stem", row(strong_or_hebrew_tags_used=["TOOLKIT"])),
        ("positional_row_reference", row(device_notes="as that row shows")),
        ("strategy_citation", row(device_notes="cited per the strategy file")),
        ("artifact_referent", row(device_notes="the bytes are unsourceable from this extract")),
        ("artifact_referent", row(device_notes="the inventory does not carry intra-verse position")),
        ("schema_vocabulary", row(boundary_rationale="unit_type disputation_oracle fits the proverb and its answer")),
        ("schema_vocabulary", row(strongest_rejected_alternative="the row's medium_low grade follows")),
        ("schema_vocabulary", row(boundary_rationale="the formula opens P2 at this verse")),
        ("schema_vocabulary", row(device_notes="tier-4 texture only")),
        ("artifact_referent", row(boundary_evidence_refs=["rp:Mark.9.24 [DISCLOSURE-device] checked against the mark inventory"])),
        ("artifact_referent", row(device_notes="a strict utterance member (81-list)")),
        ("artifact_referent", row(strongest_rejected_alternative="the operative classification treats this as law")),
        ("artifact_referent", row(device_notes="disclosed per the variant disclosure layer")),
        # TF-1 (S1-03 order): the five positive vectors the ruling quotes from the bytes, verbatim
        ("mark_as_agent", row(boundary_rationale="RP pilcrow at 18:15, where Peter and another disciple come into view, marks the close seam.")),
        ("mark_as_agent", row(strongest_rejected_alternative="the pilcrow at 5:30 and the move to the testimony theme tipped the decision.")),
        ("mark_as_agent", row(boundary_rationale="An RP pilcrow at 4:27 marks the return of the disciples.")),
        ("artifact_referent", row(device_notes="(MEASURED in the staged mark inventory)")),
        ("bare_rule_id", row(boundary_rationale="the formula verse standing first as C1 asks")),
        # and three shapes measured in W8 bytes that the predicate also reaches
        ("mark_as_agent", row(boundary_rationale="EXTRACTED: RP pilcrow at 19:23 turns to the soldiers and marks the close seam.")),
        ("mark_as_agent", row(strongest_rejected_alternative="rejected because the RP pilcrow at 19:23 and the change of actors divide them.")),
        ("mark_as_agent", row(device_notes="the RP pilcrows at 18:19 and 18:25 divide the alternation")),
        ("mark_as_agent", row(device_notes="The pilcrow at 4:31 informs only. An RP pilcrow at 4:27 marks the return.")),
    ]
    # TF-1 (S1-03 order): negative vectors must not flag mark_as_agent (other classes are not this test's concern)
    no_mark = [
        ("W1-004", row(device_notes="the sign marks a variant site only and decides nothing (INFERRED).")),
        ("W8-011", row(boundary_rationale="RP mid-verse pilcrow in 19:16, falling before the soldiers take him, informs the parent seam between 19:16 and 19:17.")),
        ("W4-002", row(boundary_rationale="Robinson-Pierpont's pilcrow (paragraph mark) stands at 7:10 (this row's onset seam) [MEASURED], supporting evidence rather than the driver.")),
        ("marks inform only", row(boundary_rationale="The RP pilcrows at 1:19 and 1:29 inform only (EXTRACTED).")),
        ("agrees, does not decide", row(device_notes="the RP pilcrow at 9:13 marks the turn but does not decide it")),
        ("informs in the same sentence", row(device_notes="the pilcrow at Mark.9.13 marks the turn and informs it")),
        ("a signals element is not prose", row(observed_substrate_signals=["the RP pilcrow at 18:15 marks the seam"])),
        # LIMIT of the ruled predicate, recorded not patched: its 60-character gap admits no dot, so a dotted
        # citation between the mark and the verb is not reached; the draft is measured for this shape separately
        ("LIMIT: dotted citation in the gap", row(device_notes="the pilcrow at Mark.9.13 marks the turn")),
        # TF-4 (john_controlling_rulings_r2_a1#e1 S2-05): the ruled dotted-gap form, in a second field. It stays a LIMIT
        # (expected miss): the arm is the CWO-JOHN-01 predicate verbatim and is not widened here
        ("LIMIT (TF-4): dotted citation in the gap, boundary_rationale", row(boundary_rationale="the RP pilcrow at Mark.9.13 marks the close seam.")),
        ("a mark in one sentence, a verb in the next", row(boundary_rationale="An RP pilcrow stands at 2:13. The festival notice opens the movement.")),
        ("the book's name after a pilcrow is not the verb (Mark, created)", row(boundary_rationale="the RP pilcrow at Mark 9:2 stands before the mountain scene.")),
    ]
    green = [
        ("sanctioned: a rule restated as the row's premise", row(boundary_rationale="because a refrain closes the unit before it, both 25:5 and 25:7 are treated as closes")),
        ("sanctioned: the text's own rule", row(boundary_rationale="the prohibition on seizing the people's inheritance (18)")),
        ("sanctioned: default continuation onset", row(device_notes="a default continuation onset stands at 12:1")),
        ("sanctioned: the witness named, not a file", row(device_notes="the position within the verse is unsourceable from this witness")),
        ("sanctioned: a condition in content", row(strongest_rejected_alternative="a messenger formula counts as a row seam only after an addressee change, and none stands here")),
        ("guarded: a descriptive 'the strategy of'", row(boundary_rationale="the strategy of the besieger is narrated at 4:2")),
        ("sanctioned: the count shorthand", row(device_notes="a recognition close (sweep: 64 verses) at 13:14")),
        ("sanctioned: a confidence stated in words", row(boundary_rationale="the seam is held at reduced confidence because its far face is bare")),
        ("sanctioned: a scholar's phrase for a grade", row(device_notes="a medium degree of certainty rests on one face")),
        ("sanctioned: held at low confidence, in words", row(device_notes="disclosed and held at low confidence rather than forced")),
        ("exempt: decision_id and writer_decision_id", row(decision_id="P01-001 per the standing rule", writer_decision_id="P01-001 campaign")),
        ("exempt: writer_part", row(writer_part="p01 the assignment")),
        ("exempt: writer_attempt_id", row(writer_attempt_id="mark_lib.py E-02")),
        ("exempt: parent_collection", row(parent_collection="P1 this region is flagged")),
        ("exempt: span", row(span="Mark.1.1-Mark.1.3 TOOLKIT")),
        ("exempt: unit_type", row(unit_type="the closed vocabulary")),
        ("exempt: confidence", row(confidence="per the standing rule")),
        ("exempt: chunk_index_in_book", row(chunk_index_in_book="the campaign convention")),
        ("exempt: a signals element is a schema token by construction",
         row(observed_substrate_signals=["utterance.mid_unit", "recognition.mid_unit", "wordevent.strict_onset"])),
    ]
    results = []
    for cls, r in fire:
        got = sorted({f["class"] for f in scan_row(r, "selftest")})
        results.append({"vector": "fires: %s" % cls, "classes": got, "ok": cls in got})
    for name, r in no_mark:
        got = sorted({f["class"] for f in scan_row(r, "selftest")})
        results.append({"vector": "no mark_as_agent: %s" % name, "classes": got, "ok": "mark_as_agent" not in got})
    for name, r in green:
        got = sorted({f["class"] for f in scan_row(r, "selftest")})
        results.append({"vector": "GREEN: %s" % name, "classes": got, "ok": not got})
    failed = [x["vector"] for x in results if not x["ok"]]
    print(json.dumps({"selftest": "check_register TOOLFIX-5 + TF-1 + TF-4", "vectors": len(results), "failed": failed, "results": results,
                      "verdict": "GREEN" if not failed else "RED"}, ensure_ascii=False, indent=1))
    return 0 if not failed else 1


def main() -> int:
    if "--selftest" in sys.argv[1:]:
        return selftest()
    flags = []
    rows_n = 0
    for f in sys.argv[1:]:
        for row in rows_from(Path(f)):
            if not isinstance(row, dict):
                continue
            rows_n += 1
            flags.extend(scan_row(row, Path(f).name))
    by_class = {}
    for fl in flags:
        by_class[fl["class"]] = by_class.get(fl["class"], 0) + 1
    print(json.dumps({"rows_checked": rows_n, "flag_count": len(flags),
                      "by_class": by_class, "flags": flags,
                      "status": "GREEN" if not flags else "FLAGS"},
                     ensure_ascii=False, indent=1))
    return 1 if flags else 0


if __name__ == "__main__":
    raise SystemExit(main())
