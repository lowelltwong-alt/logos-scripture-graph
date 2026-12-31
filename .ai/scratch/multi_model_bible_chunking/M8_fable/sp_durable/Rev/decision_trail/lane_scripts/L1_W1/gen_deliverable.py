"""Build lens_L1_W1.json, items.jsonl and cursor.json for lane L1 part W1. Greek is sliced from the witnesses or copied
from the row values (which l1_check.py found byte-exact in RP/SBL); every Greek run is re-collated before writing."""
import json, re, sys, hashlib, collections
sys.path.insert(0, r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Rev\tools")
import rev_lib as RL

OUT = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_L1_W1"
WK = OUT + r"\work"
rows = [json.loads(l) for l in open(WK + r"\W1_rows.jsonl", encoding="utf-8") if l.strip()]
R = {r["decision_id"]: r for r in rows}
W = RL.load_witnesses(); RP, SBL = W["rp"], W["sbl"]
chk = json.load(open(WK + r"\l1_check_out.json", encoding="utf-8"))
EXEC = "rev_review_l1_w1_a1#e1"
ROWS_SHA = hashlib.sha256(open(WK + r"\W1_rows.jsonl", "rb").read()).hexdigest()
assert ROWS_SHA == "5ca16193a90a074873b56a58138c2aa6fc0f05de8740024ac8716e9fc8bd54d0"

def rp_slice(cv, needle):
    t = RP[cv]; i = t.find(needle); assert i >= 0, (cv, needle); return t[i:i + len(needle)]
def sbl_slice(cv, needle):
    t = SBL[cv]; i = t.find(needle); assert i >= 0, (cv, needle); return t[i:i + len(needle)]
def greek_before(text, tag):
    m = re.search(r"([^\x00-\x7F][^()]*?) \(" + re.escape(tag) + r"\)", text)
    assert m, tag
    g = m.group(1)
    g = g[max(g.rfind(" prints "), -1) + (8 if " prints " in g else 0):] if " prints " in g else g
    return g.strip()

# Greek, copied by script
q15 = rp_slice((1, 5), greek_before(R["W1-002"]["device_notes"], "rp:Rev.1.5"))
s15 = sbl_slice((1, 5), greek_before(R["W1-002"]["device_notes"], "sbl:Rev.1.5"))
f18 = greek_before(R["W1-004"]["device_notes"], "rp:Rev.1.8")          # the speech formula as the row quotes it
f18 = rp_slice((1, 8), f18)
legei = rp_slice((1, 8), f18.split(" ")[0])
egw = rp_slice((1, 8), R["W1-004"]["boundary_evidence_refs"][0].split("first-person ")[1].split(" with ")[0].split(" ")[0] + " " + R["W1-004"]["boundary_evidence_refs"][0].split("first-person ")[1].split(" ")[1])

def once(rid, field, old):
    v = R[rid][field]
    assert isinstance(v, str) and v.count(old) == 1, (rid, field, old, v.count(old) if isinstance(v, str) else None)

F = []
def finding(rid, field, kind, tier, evidence, old=None, new=None, reason=None):
    if old is not None:
        if isinstance(R[rid][field], str):
            once(rid, field, old)
            corr = {"field": field, "old": old, "new": new}
        else:
            assert old == R[rid][field]
            corr = {"field": field, "old": old, "new": new}
        F.append({"row_id": rid, "field": field, "kind": kind, "tier": tier, "evidence": evidence, "exact_correction": corr})
    else:
        F.append({"row_id": rid, "field": field, "kind": kind, "tier": tier, "evidence": evidence, "exact_correction": None, "no_correction_reason": reason})

R3 = "book_strategy_Rev.md §8 rule 3 (EXTRACTED): 'A grammatical label (mood, tense, person, case) is your reading of the bytes and is INFERRED'; C9 asks one tier word per sentence that states a reading"
R9 = "book_strategy_Rev.md §8 rule 9 (EXTRACTED): disclose the mark on the first verse, every interior mark and the mark on the verse after the last, and 'say what you conclude from each separately'"

# L1-W1-001
_CIT = re.compile(r"^[\s,.;:]*\((rp|sbl):Rev\.(\d+)\.(\d+)\)")
_GR = re.compile(r"[Ͱ-Ͽἀ-῿⸀-⸅][Ͱ-Ͽἀ-῿̀-ͯ⸀-⸅ ,.·;ʼ᾽]*[Ͱ-Ͽἀ-῿⸀-⸅]|[Ͱ-Ͽἀ-῿]")
_sv = set()
for _f in ("boundary_rationale", "boundary_evidence_refs", "strongest_rejected_alternative"):
    _vals = R["W1-002"][_f] if isinstance(R["W1-002"][_f], list) else [R["W1-002"][_f]]
    for _s in _vals:
        _lead = re.match(r"^(rp|sbl):Rev\.(\d+)\.(\d+)", _s) if _f == "boundary_evidence_refs" else None
        for _m in _GR.finditer(_s):
            _c = _CIT.match(_s[_m.end():])
            if _c and _c.group(1) == "rp":
                _sv.add("%s:%s" % (_c.group(2), _c.group(3)))
            elif not _c and _lead and _lead.group(1) == "rp":
                _sv.add("%s:%s" % (_lead.group(2), _lead.group(3)))
assert _sv == {"1:3", "1:4", "1:6", "1:7"}, _sv
finding("W1-002", "device_notes", "DEFECT", "byte", [
    "l1_check.py on work\\W1_rows.jsonl: the only RP words W1-002 quotes at 1:5 are %s (rp:Rev.1.5), in device_notes as a disclosure; matched word by word on greek_lib.skeleton against sbl:Rev.1.5 they are not contiguous (contiguous=false, MEASURED), since SBLGNT prints %s (sbl:Rev.1.5)." % (q15, s15),
    "l1_check.py: W1-002 quotes RP as seam evidence (boundary_rationale, boundary_evidence_refs, strongest_rejected_alternative) only at 1:3, 1:4, 1:6 and 1:7; no RP words at 1:5 serve as seam evidence, so the sentence's claim about 1:5 has no true object (MEASURED).",
    "l1_check.py: the 1:4 seam-evidence quotations (prescript, salutation, divine title) are contiguous and carry no sign in sbl:Rev.1.4 (MEASURED), so the sentence holds for 1:4 alone; pmarks_Rev.json rp_sbl_differences holds Rev.1.4 and Rev.1.5 (EXTRACTED)."],
    old="The RP words quoted at 1:4 and 1:5 as seam evidence", new="The RP words quoted at 1:4 as seam evidence")

# L1-W1-002
e = R["W1-003"]["boundary_evidence_refs"]; el = e[3]
A = " in the first person with the speech formula "; B = " in rev_device_inventory.json (EXTRACTED)"
i1 = el.index(A); i2 = el.rindex(B); assert el.endswith(B)
mid = el[i1 + len(A):i2]; assert mid == f18
new_el = el[:i1] + B + "," + A.rstrip() + " " + mid + " inside the verse (INFERRED)"
new_list = list(e); new_list[3] = new_el
finding("W1-003", "boundary_evidence_refs", "DEFECT", "tier", [
    "probe2.py over rev_device_inventory.json formulae: the entries with an RP hit at 1:8 are ho_on_kai_ho_en_kai_ho_erchomenos, ho_on_kai_ho_en_short, pantokrator_any, alpha_omega, ego_eimi_to_alpha and rom_ego_eimi; none is a speech formula (MEASURED). A Grep of rev_device_inventory.json for 'legein|LEGEIN|SPEECH_' and for the formula's first words returned 0 matches (MEASURED).",
    "Entry [3] tags 'ALPHA_OMEGA ... in the first person with the speech formula %s in rev_device_inventory.json (EXTRACTED)': the file holds ALPHA_OMEGA at 1:8 (citation_sweep_constants ALPHA_OMEGA_PAIRS, EXTRACTED) but neither the speech formula nor a person label; W1-004's own entry [0] and boundary_rationale tag the same formula INFERRED." % f18,
    R3],
    old=e, new=new_list)

# L1-W1-003
finding("W1-003", "strongest_rejected_alternative", "CONCERN", "tier", [
    "W1-003 strongest_rejected_alternative: the sentence 'It is not taken because the amen ending 1:7, the change to the first person and the speech formula inside 1:8 mark an end or a new voice, and RP sets a pilcrow at 1:8 in pmarks_Rev.json (EXTRACTED).' carries one tier word, EXTRACTED, over a person label and a reading.",
    R3, "pmarks_Rev.json rp_paragraph_starts holds Rev.1.8 (EXTRACTED), so the mark clause alone is EXTRACTED."],
    old="mark an end or a new voice, and RP sets a pilcrow at 1:8 in pmarks_Rev.json (EXTRACTED).",
    new="mark an end or a new voice (INFERRED). RP sets a pilcrow at 1:8 in pmarks_Rev.json (EXTRACTED).")

# L1-W1-004
finding("W1-004", "boundary_rationale", "CONCERN", "tier", [
    "W1-004 boundary_rationale: 'That is a new first-person self-naming that begins narrative, and RP sets a pilcrow at 1:9 by pmarks_Rev.json (EXTRACTED).' carries one tier word, EXTRACTED, over a person label and a reading of the verse.",
    R3, R9 + "; no field of W1-004 says what it concludes from the pilcrow at 1:9, the verse after its last (row text).",
    "pmarks_Rev.json rp_paragraph_starts holds Rev.1.9 (EXTRACTED)."],
    old="That is a new first-person self-naming that begins narrative, and RP sets a pilcrow at 1:9 by pmarks_Rev.json (EXTRACTED).",
    new="That is a new first-person self-naming that begins narrative (INFERRED). RP sets a pilcrow at 1:9 by pmarks_Rev.json (EXTRACTED), and it agrees with the close without deciding it (INFERRED).")

# L1-W1-005
finding("W1-004", "strongest_rejected_alternative", "CONCERN", "tier", [
    "W1-004 strongest_rejected_alternative: 'It is not taken because 1:7 closes on an amen, 1:8 changes the grammatical person and carries its own speech formula, and RP sets a pilcrow at 1:8 by pmarks_Rev.json (EXTRACTED).' carries one tier word, EXTRACTED, over a grammatical-person label.",
    R3, "Its first sentence tags the same kind of reading INFERRED; pmarks_Rev.json rp_paragraph_starts holds Rev.1.8 (EXTRACTED)."],
    old="carries its own speech formula, and RP sets a pilcrow at 1:8 by pmarks_Rev.json (EXTRACTED).",
    new="carries its own speech formula (INFERRED). RP sets a pilcrow at 1:8 by pmarks_Rev.json (EXTRACTED).")

# L1-W1-006
finding("W1-005", "boundary_rationale", "CONCERN", "tier", [
    "W1-005 boundary_rationale, close far side: '1:12 returns to first-person narrative, ... (rp:Rev.1.12), and book_strategy_Rev.md §8 rule 6 names a narrative verb in the first person as an end signal of a speech (EXTRACTED).' The person label on the verb of 1:12 has no tier word of its own; the sentence's one tier word is EXTRACTED.",
    R3],
    old="(rp:Rev.1.12), and book_strategy_Rev.md §8 rule 6 names a narrative verb in the first person",
    new="(rp:Rev.1.12) (INFERRED), and book_strategy_Rev.md §8 rule 6 names a narrative verb in the first person")

# L1-W1-007
finding("W1-005", "boundary_rationale", "CONCERN", "wording", [
    R9 + ".", "pmarks_Rev.json rp_paragraph_starts holds Rev.1.9, this row's first verse (EXTRACTED); W1-005 states the mark in boundary_rationale, boundary_evidence_refs [5] and device_notes and nowhere says what it concludes from it (row text), while W1-001 and W1-002 say of the mark at 1:4 that it agrees with the seam without deciding it."],
    old="RP pilcrow at 1:9 according to pmarks_Rev.json (EXTRACTED). Onset, far side",
    new="RP pilcrow at 1:9 according to pmarks_Rev.json (EXTRACTED), and it agrees with the seam without deciding it (INFERRED). Onset, far side")

# L1-W1-008
finding("W1-005", "strongest_rejected_alternative", "CONCERN", "tier", [
    "W1-005 strongest_rejected_alternative: '1:12 opens with a first-person narrative verb, an end signal under book_strategy_Rev.md §8 rule 6 (EXTRACTED)': the person label stands under the strategy citation's EXTRACTED and has no tier word of its own.",
    R3],
    old="1:12 opens with a first-person narrative verb, an end signal under book_strategy_Rev.md §8 rule 6 (EXTRACTED)",
    new="1:12 opens with a first-person narrative verb (INFERRED), an end signal under book_strategy_Rev.md §8 rule 6 (EXTRACTED)")

# L1-W1-009
off = chk["rp_2_1_offset41"]
finding("W1-007", "boundary_rationale", "CONCERN", "wording", [
    R9 + "; mid-verse pilcrows are interior marks disclosed with their offsets.",
    "pmarks_Rev.json rp_paragraph_midverse_offsets holds Rev.2.1 at [41] and rp_paragraph_midverse_without_start holds Rev.2.1 (EXTRACTED); l1_check.py: offset 41 of rp:Rev.2.1 is the first character of TADE_LEGEI, after the commission words (starts_tade=%s, MEASURED)." % off["starts_tade"],
    "W1-007 discloses the mid-verse mark and its offset (boundary_rationale, boundary_evidence_refs [5], device_notes) but says nowhere what it concludes from it; the seam sentence rests 1:20/2:1 on the commission formula only (row text)."],
    old="after the RP pilcrow mid-verse at 2:1 following pmarks_Rev.json (EXTRACTED).",
    new="after the RP pilcrow mid-verse at 2:1 following pmarks_Rev.json (EXTRACTED). That mark falls inside 2:1, after the commission words, so it divides that verse and decides nothing at 1:20/2:1 (INFERRED).")

# L1-W1-010
finding("W1-007", "unit_type", "CONCERN", "row", [
    "book_strategy_Rev.md §6 (EXTRACTED): interpretation is 'an explanation given to the seer (1:20, 7:13-7:17, 17:7-17:18)'; vision_report is 'a first-person report of what was seen'; oracle is 'a saying in the divine or the exalted first person outside narrated action'.",
    "W1-007 boundary_rationale chooses interpretation 'because the row ends on the explanation' of 1:20, one verse of the four in 1:17-1:20; 1:17 opens on the seer's narrative verbs that the row itself quotes, and 1:17-1:19 hold the figure's self-declaration and the command to write (GRAPSON at 1:19, citation_sweep_constants GRAPSON_PAIRS, EXTRACTED).",
    "The row names oracle as the rival type although §6 places oracle outside narrated action and 1:17 is narrated; vision_report, the type of the row before it (W1-006), is not weighed (row text)."],
    reason="Which unit_type fits a row of reaction, speech, command and explanation is a typing judgment for the BOSS; no byte fact fixes it, and the row already marks the type contested.")

for n, f in enumerate(F, 1):
    f["id"] = "L1-W1-%03d" % n
    F[n - 1] = {"id": f["id"], **{k: v for k, v in f.items() if k != "id"}}

# per-row facts for rows_checked
gcount = collections.Counter(g["row"] for g in json.load(open(WK + r"\l1_check_out.json", encoding="utf-8"))["rp_quotes_at_difference_verses_vs_sbl"])
allg = collections.Counter()
for g in chk.get("greek_fail", []):
    pass
# recount all greek per row from the rows themselves with l1_check's regex
GR = re.compile(r"[\u0370-\u03FF\u1F00-\u1FFF\u2E00-\u2E05][\u0370-\u03FF\u1F00-\u1FFF\u0300-\u036F\u2E00-\u2E05 ,.\u00B7;\u02BC\u1FBD]*[\u0370-\u03FF\u1F00-\u1FFF\u2E00-\u2E05]|[\u0370-\u03FF\u1F00-\u1FFF]")
def strs(x):
    if isinstance(x, str):
        yield x
    elif isinstance(x, list):
        for y in x: yield from strs(y)
    elif isinstance(x, dict):
        for y in x.values(): yield from strs(y)
for r in rows:
    allg[r["decision_id"]] = sum(len([m for m in GR.finditer(s) if m.group(0).strip(" ,.;\u00B7")]) for s in strs(r))
lex = chk["lexicon"]
def lexrow(rid):
    h = [x["hit"] for x in lex.get("rule4", []) if x["row"] == rid]
    return ("rule-4 lexicon hits %s, each positional (a verse's place in the text), none an event-order claim" % (sorted(set(h)) if h else "none")) if h else "rule-4 lexicon scan: no hit"

S = ["1 seam from both sides", "2 devices", "3 hymns, speech extent and speakers", "4 series, transitions and proclamations", "5 parents, typing and confidence", "6 narrated order, reception and allusions", "7 quotations and tiers"]
Q = "All %d Greek runs in this row are byte substrings of the verse each cites in Rev_rp.txt or Rev_sbl.txt (MEASURED, l1_check.py, 122 of 122 over the part)"
C = {
"W1-001": [
 "Onset 1:1 is the book's first verse; citation_sweep_constants holds no family pair at 1:1 (MEASURED, probe3.py). Close: near side BEATITUDE at 1:3 (BEATITUDE_PAIRS; family_role onset_candidate, not a closer, which the row weighs in its rejected alternative as the §5 P02 against-cell records); far side EPISTOLARY_FRAME_PAIRS holds 1:4, 1:4 is in cal_no_onset verses_web, and rp_paragraph_starts holds Rev.1.4 (EXTRACTED). Both sides argued.",
 "Named devices present as described: BEATITUDE at 1:3 and EPISTOLARY_FRAME at 1:4 (prescript_ioannes and salutation_charis_hymin at 1:4, EXTRACTED). The only family pair inside 1:1-1:3 is BEATITUDE at 1:3, so no seam-bearing device goes unweighed (MEASURED, probe3.py).",
 "1:1-1:3 lie outside the speaker spans of §8 rule 7 and hold no hymn and no speech-introducing form that the row relies on; the beatitude is typed as a device inside the title row, as §6 requires.",
 "No seal, trumpet, bowl, woe, sign or proclamation member stands in 1:1-1:3 (series register §5); nothing to cite.",
 "Span 1:1-1:3 equals P01; unit_type title is §6's own use for 1:1-1:3; 1:3 is not split out (§6, §7). Confidence high rests on a B-graded seam 1:3/1:4 whose against-cell the row weighs; C12 binds only C-graded seams, so high is at the upper edge of, not beyond, the stated evidence.",
 lexrow("W1-001") + "; no school or referent name; no other book named (l1_check.py lexicon).",
 (Q % allg["W1-001"]) + "; no WEB quotation; both §3 attribution lines present; the denial that a family pair names 1:1 holds (MEASURED, probe3.py); 'per book_strategy_Rev.md §4' for the chapter-first-verse rule holds (§4 line 145 states it)."],
"W1-002": [
 "Onset: near EPISTOLARY_FRAME at 1:4, in cal_no_onset verses_web, RP pilcrow at 1:4; far the beatitude closing 1:3. Close: near AMEN_PAIRS and DOXOLOGY_PAIRS both hold 1:6 (closing_candidate; §2 counts the doxology closing-side at 1:6); far 1:7 is not in cal_no_onset verses_web, the formulae with an RP hit at 1:7 are idou_any (vision_control, at its head) and amen (at its end) (MEASURED, probe2.py), and rp_paragraph_starts does not hold Rev.1.7 (EXTRACTED). Both sides argued.",
 "Named devices present as described: EPISTOLARY_FRAME 1:4, DIVINE_TITLE_HO_ON 1:4 and 1:8 (pairs 1:4 1:8 4:8), DOXOLOGY 1:6, AMEN 1:6 (EXTRACTED). No other family pair stands in 1:4-1:6 (MEASURED, probe3.py).",
 "The doxology of 1:5-1:6 stays in the epistolary row, which §6 assigns to epistolary_frame ('the prescript and salutation with its doxology (in P02)'); no hymn row is formed, so C2 is not engaged; 1:4-1:6 lie outside the rule-7 speaker spans.",
 "No series member in 1:4-1:6; nothing to cite.",
 "Span 1:4-1:6 inside P02 (1:4-1:8); unit_type epistolary_frame from §6; medium matches an unmarked row seam at 1:6/1:7 with two rivals named (1:4-1:7, 1:4-1:8).",
 lexrow("W1-002") + " ('stands again at 1:8' is a verbal recurrence); no school or referent name; no other book named.",
 (Q % allg["W1-002"]) + "; the WEB quotation 'washed us from our sins' (web:Rev.1.5) is verbatim (MEASURED, l1_check.py, rev_lib.web_quote_found); the device_notes claim about RP words at 1:5 fails (finding L1-W1-001)."],
"W1-003": [
 "Onset: near 1:7 carries no onset device (not in cal_no_onset verses_web; its head holds idou_any, a vision_control entry, and the one family pair at 1:7 is AMEN at its end; MEASURED, probe2.py and probe3.py); far AMEN and DOXOLOGY at 1:6. Close: near AMEN_PAIRS holds 1:7; far ALPHA_OMEGA at 1:8 and rp_paragraph_starts holds Rev.1.8 (EXTRACTED). Both faces carry a warrant, as §6 asks of a one-verse row.",
 "Named devices present: AMEN 1:6 and 1:7, ALPHA_OMEGA 1:8 (EXTRACTED). The speech formula of 1:8 is attributed to rev_device_inventory.json in boundary_evidence_refs [3], which holds no such entry (finding L1-W1-002).",
 "1:7 is inside the rule-7 span 1:7-1:8: speaker written contested with two closed-list candidates (John or God) and the signal quoted, which collates to rp:Rev.1.7 (MEASURED); the end signals named are an amen and a change of person, both in §8 rule 6.",
 "No series member at 1:7; nothing to cite.",
 "Span 1:7 inside P02; one-verse row outside §6's candidate list (8:1 11:14 11:19 15:1 22:21), flagged as a warning by _validate_writer_part_rev.py and argued on both faces; oracle is §6's own example for 1:7, and the row discloses that its third-person wording fits the type loosely; medium_low as §7 expects.",
 lexrow("W1-003") + "; 'words-of-Jesus layer' names a staging layer, not a figure; Daniel and Zechariah stand only in a device_notes sentence with REPORTED and 'extent not measured' and are no seam evidence (C11 met).",
 (Q % allg["W1-003"]) + "; tier finding L1-W1-003 on the rejected alternative."],
"W1-004": [
 "Onset: near ALPHA_OMEGA at 1:8 (family_role evidence, §2 'speaker signal') and rp_paragraph_starts Rev.1.8; far AMEN at 1:7. Close: near the saying's last words (INFERRED; pantokrator_any is a hymn_control hit at 1:8 and PANTOKRATOR_TITLE_PAIRS does not hold 1:8, MEASURED probe3.py, so no family device is left unweighed); far KAGO_IOANNES at 1:9, in cal_no_onset verses_web, with rp_paragraph_starts Rev.1.9. Both faces.",
 "Named devices present as described: ALPHA_OMEGA (pairs 1:8 21:6 22:13, matching the row), DIVINE_TITLE_HO_ON 1:8, AMEN 1:7, KAGO_IOANNES 1:9 (EXTRACTED).",
 "1:8 is inside the rule-7 span: speaker God, resting on the speech formula of 1:8, which the row quotes and which collates to rp:Rev.1.8 (MEASURED); C3 met.",
 "No series member at 1:8; nothing to cite.",
 "Span 1:8 is P02's last verse, so the row meets the B-graded parent seam 1:8/1:9 without straddling it; oracle per §6's example for 1:8; medium_low as §7 expects. The row reads §5's against-cell (pilcrow at 1:8) as bearing on 1:7/1:8, which agrees with §8 rule 9's direction (a mark at N divides N-1 from N) (INFERRED).",
 lexrow("W1-004") + "; no school or referent name; no other book named.",
 (Q % allg["W1-004"]) + "; tier findings L1-W1-004 and L1-W1-005."],
"W1-005": [
 "Onset: near KAGO_IOANNES at 1:9, in cal_no_onset verses_web, with rp_paragraph_starts Rev.1.9; far the saying of 1:8. Close: near the command GRAPSON at 1:11 (family_role evidence); far 1:12, no pilcrow at 1:12 (EXTRACTED), the against-case (the voice stays the verb's object at 1:12) named. Both sides argued.",
 "Named devices present: KAGO_IOANNES 1:9 (pairs 1:9 22:8), EN_PNEUMATI 1:10 (formulae.en_pneumati family 'vision'), AUDITION 1:10, GRAPSON 1:11 and 1:19 (EXTRACTED). No other family pair stands in 1:9-1:11 (MEASURED, probe3.py).",
 "The voice's speech starts at 1:11 on a legous- form, which §2's legein-form list takes; its end is argued from a first-person narrative verb at 1:12, an end signal of §8 rule 6. Outside the rule-7 speaker spans.",
 "The seven cities of 1:11 are no series of the §5 register; nothing to cite.",
 "Span 1:9-1:11 inside P03; audition against vision_report is disclosed and sent to Fable's end review because EN_PNEUMATI is filed in the inventory's vision family; medium.",
 lexrow("W1-005") + "; no school or referent name; no other book named.",
 (Q % allg["W1-005"]) + "; the RP seam quotations at the difference verses 1:9 and 1:10 are contiguous and sign-free in SBLGNT as the row says (MEASURED, l1_check.py); tier findings L1-W1-006 and L1-W1-008; mark-conclusion finding L1-W1-007."],
"W1-006": [
 "Onset: near the narrative verbs of 1:12; citation_sweep_constants holds no VISION pair in chapter 1 (MEASURED, probe3.py), and eidon_any at 1:12 is a vision_control entry, as the row says; far the command ending 1:11. Close: near the description ending 1:16; far the narrative verb and speech of 1:17. No pilcrow at 1:12-1:17 (EXTRACTED). Both sides argued.",
 "No family pair stands in 1:12-1:16 (MEASURED, probe3.py); the row names no device it lacks, and none bearing on its seams goes unweighed.",
 "1:12-1:16 hold no speech and no hymn; outside the rule-7 spans; the figure is named by the text's words.",
 "The seven lampstands and stars are no series of the §5 register; nothing to cite.",
 "Span 1:12-1:16 inside P03; vision_report fits §6 ('a first-person report of what was seen'); medium on two unmarked row seams.",
 lexrow("W1-006") + "; the row identifies the figure with no person; no other book named.",
 (Q % allg["W1-006"]) + "; the WEB quotation 'one like a son of man' (web:Rev.1.13) is verbatim (MEASURED, l1_check.py); RP seam quotations at 1:12 and 1:16 are contiguous and sign-free in SBLGNT, as the row says (MEASURED)."],
"W1-007": [
 "Onset: near the narrative verbs and the legon form of 1:17; far the description ending 1:16. Close: near the explanation ending 1:20; far LETTER_OPENING at 2:1 (LETTER_OPENING_PAIRS, cal_no_onset verses_web) and TADE_LEGEI after the mid-verse mark; the against-case (speech running on, no narrative verb, no verse-start pilcrow at 2:1) is named as in §5 P04. Both sides argued.",
 "Named devices present: GRAPSON 1:19, AMEN 1:18 as an RP-only witness disagreement, DOXOLOGY 1:18 as a duration phrase (§2: closing-side only at 1:6, 5:13, 7:12), LETTER_OPENING and TADE_LEGEI 2:1 (EXTRACTED). KAI_IDOU_PAIRS holds 1:18 (family_role evidence, §2 'never an onset alone') and the row does not name it; it stands inside the continuing speech and bears on no seam (MEASURED, probe3.py; INFERRED as to bearing).",
 "The figure's speech begins at 1:17 on a legon form, which §2's legein list takes; no narrative verb ends it before 2:1, as §5 P04 records and the row says. Outside the rule-7 spans; the speaker is named by the text's words.",
 "2:1, on the far side, is the first member of the proclamation register (LETTER_OPENING); the row holds no member and makes no series claim.",
 "Span 1:17-1:20 ends P03 at the B-graded seam 1:20/2:1; medium as §7 expects there; unit_type typed from the last verse only (finding L1-W1-010).",
 lexrow("W1-007") + "; 'renews the command' compares 1:19 with 1:11 inside one scene; no school or referent name; no other book named.",
 (Q % allg["W1-007"]) + "; offset 41 of rp:Rev.2.1 begins TADE_LEGEI (MEASURED, l1_check.py); RP seam quotations at 1:18 and 1:20 are contiguous and sign-free in SBLGNT, as the row says (MEASURED); mark-conclusion finding L1-W1-009."],
}
rows_checked = [{"row_id": rid, "checks": [{"step": S[i], "result": C[rid][i]} for i in range(7)]} for rid in R]

pins = {"W1_rows.jsonl": ROWS_SHA, "book_strategy_Rev.md": "7902ee4a24f0436bd200117607fee75a76da516f5a27877694ba92dc1fbc5faf", "strategy_plan_Rev.json": "e343203bfd88f202d2e111f44591dea519e5c78054853522db7c5695d0f6934c", "rev_device_inventory.json": "639dc5e5a78310dc93ebaa72c84d3c14d03b3fd1622118871872e4ede9a1e33f", "pmarks_Rev.json": "3f8a30213fe180780ddf3cbb63ac5cd8fa3862a6c0c4f4a981772682921c9a9b", "Rev_rp.txt": "fd99547277308430ac12d16823daae05aca70b98c7ae0bc6c26e9ee6f6894319", "Rev_sbl.txt": "f7dbfab52dd14181e7bc7ecc6344fef4f0cada35e8248510362048dd9626b473", "Rev_web_clean.txt": "da11ac95555ebf45fec90692dd4c59a652da03c78670f757eaa1c9c35577e915"}
# save each unit and the cursor
items = WK + r"\items.jsonl"
open(items, "w", encoding="utf-8", newline="\n").close()
ids = list(R)
for n, rid in enumerate(ids, 1):
    unit = {"schema": "m8_review_unit.v1", "reviewer_id": "L1", "execution_id": EXEC, "input_identities": pins, "unit": rid,
            "checks": next(x for x in rows_checked if x["row_id"] == rid)["checks"],
            "findings": [f for f in F if f["row_id"] == rid], "accepted": False}
    with open(items, "a", encoding="utf-8", newline="\n") as fh:
        fh.write(json.dumps(unit, ensure_ascii=False) + "\n")
    with open(WK + r"\cursor.json", "w", encoding="utf-8", newline="\n") as fh:
        json.dump({"next": ids[n] if n < len(ids) else "DONE", "saved": n}, fh)

targets = [
 {"target": "1:1-8 title, beatitude and epistolary opening; 1:9-20 inaugural vision", "rows": ids, "follows_disposition": True,
  "evidence": ["P01, P02 and P03 are each tiled without a straddle: W1-001 = P01; W1-002, W1-003, W1-004 inside P02; W1-005, W1-006, W1-007 inside P03 (check_tiling.py and _validate_writer_part_rev.py --part W1: GREEN, 20 of 20 verses, MEASURED).",
               "The B-graded seams 1:3/1:4 and 1:8/1:9 fall at row edges (W1-001/W1-002, W1-004/W1-005), each argued from both faces (row text).",
               "1:7 and 1:8 are rows W1-003 and W1-004 at medium_low, each with its speaker under §8 rule 7 (contested John or God; God on the speech formula of 1:8) and its type disclosed as contested or per §6's example (row text).",
               "1:3 stays inside the title row W1-001 and is no row of its own (span Rev.1.1-Rev.1.3)."]},
 {"target": "hymns as unit closers at every candidate seam; the four 'in the Spirit' markers", "rows": ["W1-002", "W1-005"], "follows_disposition": True,
  "evidence": ["None of the ten hymns of §7 stands in 1:1-1:20 (the verses after them begin at 4:9, book_strategy_Rev.md §7 line 255, EXTRACTED); no W1 row is typed hymn (_validate_writer_part_rev.py unit_types_used, MEASURED).",
               "The doxology of 1:5-1:6 stays in the epistolary_frame row W1-002, as §6 assigns it, and closes that row on AMEN and DOXOLOGY at 1:6 (citation_sweep_constants, EXTRACTED).",
               "The marker at 1:10 (EN_PNEUMATI_PAIRS holds 1:10, EXTRACTED) is interior to W1-005 (1:9-1:11), stands at no parent's first verse, opens no row, and is cited as corroboration of P03 (row text)."]},
 {"target": "Majority-text vs NA28 readings disclosed at every affected row", "rows": ["W1-002", "W1-005", "W1-006", "W1-007"], "follows_disposition": True,
  "evidence": ["At 1:5, the reading the target names, W1-002 quotes RP and discloses the SBLGNT wording, and quotes the WEB 'washed us from our sins' (web:Rev.1.5) as following RP's verb, tagged REPORTED from §3 (row text; quotation verbatim, MEASURED).",
               "Every row lists its SBLGNT sign verses, and each list equals pmarks_Rev.json sbl_variant_sites over its span (none at 1:1-1:3 / 1:4 1:5 1:6 / none / none / 1:9 1:10 / 1:12 1:13 1:15 1:16 / 1:18 1:19 1:20) (EXTRACTED; probe.py output read against each row's device_notes).",
               "Each RP quotation at a difference verse that is not contiguous in SBLGNT (1:4, 1:5, 1:10, 1:12, 1:13, 1:18, 1:20) is paired in the same sentence with the SBLGNT wording (contiguity MEASURED, l1_check.py; the pairing read in the row text). W1-002's sentence about RP seam words at 1:5 is false (finding L1-W1-001) but the disclosure itself is made."]}]

tool_runs = [
 {"tool": "PowerShell Get-FileHash", "args": "SHA256 on the 25 pinned inputs and the brief", "rc": 0, "result": "brief a419a28a... matched; 25 of 25 pins matched; private copy work\\W1_rows.jsonl 5ca16193... matched"},
 {"tool": "SP\\Rev\\tools\\run_validator_suite.py", "args": "work\\W1_rows.jsonl", "rc": 0, "result": "hard_status GREEN; triage_flags 316; per_check: citation_sweep GREEN, greek_normalize_dryrun ok=129 fixed=0 defects=0, web_quotes GREEN (2 checked), refs_mirror GREEN, mark_symmetry GREEN, universals FLAGS (12, embedded denials), ngram7 GREEN, cap_sweep GREEN, register FLAGS (304: governance_tooling 164, staged_file_stem 90, strategy_citation 29, schema_vocabulary 7, artifact_referent 5, cross_part_or_part_range 5, rule_as_authority 2, mark_as_agent 1, strategy_noun 1), role_tokens GREEN, placeholders GREEN"},
 {"tool": "SP\\Rev\\tools\\check_tiling.py", "args": "work\\W1_rows.jsonl --range Rev.1.1-Rev.1.20", "rc": 0, "result": "GREEN; 20 of 20 verses; 7 decisions; 0 problems"},
 {"tool": "SP\\Rev\\tools\\citation_sweep.py", "args": "work\\W1_rows.jsonl", "rc": 0, "result": "GREEN; 7 rows; 0 problems; 0 prose-pair, nfd, sigla, footnote or zone warnings"},
 {"tool": "SP\\Rev\\tools\\check_marks.py", "args": "work\\W1_rows.jsonl", "rc": 0, "result": "GREEN; 7 rows checked, 7 citing marks; 0 flags; 0 warns"},
 {"tool": "SP\\Rev\\writer_lanes\\_validate_writer_part_rev.py", "args": "work\\W1_rows.jsonl --part W1", "rc": 0, "result": "GREEN; tiling EXACT; 0 problems; 2 warnings (one-verse rows at 1:7 and 1:8 outside §6's candidates); confidence high 1, medium 4, medium_low 2"},
 {"tool": "work\\dump_rows.py", "args": "-", "rc": 0, "result": "7 rows, 23 fields each, dumped to work\\rows_dump.txt"},
 {"tool": "work\\probe.py, work\\probe2.py, work\\probe3.py", "args": "-", "rc": 0, "result": "pmarks, formulae and citation_sweep_constants hits in 1:1-2:1: pilcrows 1:4 1:8 1:9, mid-verse 2:1 [41]; sign verses and difference verses as in target 3; family pairs in range: EPISTOLARY_FRAME 1:4, DIVINE_TITLE_HO_ON 1:4 1:8, BEATITUDE 1:3, AMEN 1:6 1:7 1:18, DOXOLOGY 1:6 1:18, ALPHA_OMEGA 1:8, KAGO_IOANNES 1:9, AUDITION 1:10, EN_PNEUMATI 1:10, GRAPSON 1:11 1:19 2:1, KAI_IDOU 1:18, LETTER_OPENING/LETTER_COMMISSION/TADE_LEGEI 2:1; no VISION pair in chapter 1"},
 {"tool": "work\\l1_check.py", "args": "-", "rc": 0, "result": "122 Greek runs (66 unique) byte-found in the cited verse, 0 failures; 2 WEB quotations verbatim; attribution lines present in 7 of 7; lexicon hits rule4 22 (positional), rule5 3 (staging-layer name), books 2 (W1-003 REPORTED allusion sentence); offset 41 of rp:Rev.2.1 starts TADE_LEGEI; RP quotations at difference verses vs SBLGNT: seam quotations contiguous and sign-free, disclosure quotations at 1:4 1:5 1:10 1:12 1:13 1:18 1:20 not contiguous"},
 {"tool": "work\\rep_flags.py, work\\rep_flags2.py", "args": "-", "rc": 0, "result": "universals 12 flags and register 304 flags listed by class; read as questions, not verdicts"},
 {"tool": "Grep (single exact files)", "args": "TOOLKIT.md headings; book_strategy_Rev.md headings, §2 family rows, legein list, chapter-first-verse rule; rev_device_inventory.json 'legein|LEGEIN|SPEECH_|<formula words>'", "rc": 0, "result": "device inventory: 0 matches for a speech-formula entry; §2 legein list at line 78; §4 line 145 holds the chapter-first-verse rule"},
 {"tool": "work\\gen_deliverable.py", "args": "-", "rc": 0, "result": "built this file, items.jsonl (7 units) and cursor.json (DONE); every exact_correction.old asserted to occur once (or to equal the list); every Greek run re-collated"}]

summ = {"defects": sum(f["kind"] == "DEFECT" for f in F), "concerns": sum(f["kind"] == "CONCERN" for f in F),
        "by_tier": {t: sum(f["tier"] == t for f in F) for t in ("byte", "row", "tier", "wording")}}
D = {"attempt_id": "rev_review_l1_w1_a1", "execution_id": EXEC, "book": "Rev", "lane": "L1", "part": "W1", "model_ordered": "claude-opus-5-5",
     "rows_file": {"path": "Rev/writer_landed/W1/W1_rows.jsonl", "sha256": ROWS_SHA},
     "rows_reviewed": ids, "findings": F, "rows_checked": rows_checked, "target_answers": targets, "tool_runs": tool_runs,
     "greek_collation": None, "summary": summ,
     "unresolved_uncertainty": [
      {"what": "The annotation form of C9 (one tier word per sentence) is UNAVAILABLE to this lane; findings L1-W1-003 to L1-W1-006 and L1-W1-008 read a sentence's one trailing tier word as covering the whole sentence.", "why_it_matters": "If the campaign scopes a trailing tier word to its nearest clause only, those five become untagged readings rather than over-strong tiers; either way a person label lacks INFERRED."},
      {"what": "§8 rule 2 asks the writer to report the count of quotations re-checked; no row carries such a count, and the writer's final message is outside this lane's view.", "why_it_matters": "Whether rule 2's count was reported cannot be settled here."},
      {"what": "The register member flags 304 items, most of them file names that §8 rule 3 requires beside EXTRACTED; the universals member flags 12 denials set inside longer sentences, against rule 3's 'Give each denial its own sentence'. Neither class was raised as a finding.", "why_it_matters": "The suite and the strategy pull two ways on file names; the BOSS may want a class ruling rather than per-row edits."},
      {"what": "Two consecutive one-verse rows (1:7, 1:8) stand outside §6's candidate list; both are argued on both faces and the rival 1:7-1:8 is named in each.", "why_it_matters": "§7 leaves open whether 1:7 and 1:8 are rows of the epistolary opening or oracles of their own; this lens found the split argued, not settled."}],
     "e19_selfreport": "I ran no listing and no glob: no directory listing, no Glob tool call, no wildcard, no recursive search and no existence check; every Read, Grep and script opened one exact file path named in the brief or written by me under OUT\\work.",
     "limit": "one lens; candidate-only, non-authorizing research review"}

# Greek collation of the whole deliverable
CIT = re.compile(r"^[\s,.;:]*\((rp|sbl):Rev\.(\d+)\.(\d+)\)")
runs = []
def walk(x):
    if isinstance(x, str):
        for m in GR.finditer(x):
            g = m.group(0).strip(" ,.;\u00B7")
            if not g:
                continue
            c = CIT.match(x[m.end():])
            if c:
                src = SBL if c.group(1) == "sbl" else RP
                ok = g in src.get((int(c.group(2)), int(c.group(3))), "")
            else:
                ok = any(g in t for t in RP.values()) or any(g in t for t in SBL.values())
            runs.append((g, ok))
    elif isinstance(x, list):
        for y in x: walk(y)
    elif isinstance(x, dict):
        for y in x.values(): walk(y)
walk(D)
bad = [g for g, ok in runs if not ok]
assert not bad, bad
D["greek_collation"] = {"strings_checked": len(runs), "all_found": not bad,
    "method": "work\\gen_deliverable.py: every Greek-script run in this file, found with the regex of l1_check.py, tested as an exact byte substring of the verse it cites in Rev_rp.txt or Rev_sbl.txt (loaded through rev_lib.load_witnesses), or, where no citation follows the run, of some verse of either file; Greek in evidence was sliced from the witness files by script and Greek in exact_correction values was copied by script from the row values, which l1_check.py had found byte-exact"}
txt = json.dumps(D, ensure_ascii=False, indent=1) + "\n"
assert "\r" not in txt
with open(OUT + r"\lens_L1_W1.json", "w", encoding="utf-8", newline="\n") as fh:
    fh.write(txt)
print("findings", len(F), summ, "greek runs", len(runs), "sha256", hashlib.sha256(txt.encode("utf-8")).hexdigest())
