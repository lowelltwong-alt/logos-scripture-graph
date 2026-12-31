# Lane L1F W1: save the per-row items, test the exact corrections on a private copy, re-check pins, write the deliverable.
import ast, hashlib, json, os, re, subprocess, sys

SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
OUT = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_L1F_W1"
WORK = OUT + r"\work"
ATT = "rev_review_l1f_w1_a1"
EXE = "rev_review_l1f_w1_a1#e1"
ROWS_SHA = "5ca16193a90a074873b56a58138c2aa6fc0f05de8740024ac8716e9fc8bd54d0"
SIGNS = "\u2e00\u2e01\u2e02\u2e03\u2e04\u2e05"
SPLIT = re.compile(r"(?<=[.)])\s+(?=[A-Z\u0391-\u03a9\u201c])")


def load_greek(name):
    d = {}
    for line in open(SP + "\\Rev\\" + name, encoding="utf-8").read().split("\n"):
        if line.strip():
            a, b = line.split("\t", 1)
            d[a] = b
    return d


RP = load_greek("Rev_rp.txt")
SBL = load_greek("Rev_sbl.txt")
raw = open(WORK + r"\W1_rows.jsonl", "rb").read()
assert hashlib.sha256(raw).hexdigest() == ROWS_SHA
rows = [json.loads(l) for l in raw.decode("utf-8").split("\n") if l.strip()]
BY = {r["decision_id"]: r for r in rows}
pm = json.load(open(SP + r"\Rev\pmarks_Rev.json", encoding="utf-8"))
inv = json.load(open(SP + r"\Rev\rev_device_inventory.json", encoding="utf-8"))


def asref(x):
    if isinstance(x, str):
        m = re.match(r"(?:Rev\.)?(\d+)[.:](\d+)$", x)
        return "Rev.%s.%s" % (m.group(1), m.group(2)) if m else x
    return "Rev.%s.%s" % (x[0], x[1])


# measured facts the findings lean on
keys18 = sorted(k for k, f in inv["formulae"].items() if "Rev.1.8" in [asref(v) for v in f.get("verses_rp", [])])
assert keys18 == sorted(["ho_on_kai_ho_en_kai_ho_erchomenos", "ho_on_kai_ho_en_short", "pantokrator_any", "alpha_omega", "ego_eimi_to_alpha", "rom_ego_eimi"]), keys18
csc = inv["citation_sweep_constants"]
fam18 = sorted(k[:-6] for k, v in csc.items() if k.endswith("_PAIRS") and not k.endswith("_SBL_ONLY_PAIRS") and isinstance(v, list) and "Rev.1.8" in [asref(p) for p in v])
assert fam18 == ["ALPHA_OMEGA", "DIVINE_TITLE_HO_ON"], fam18
starts = set(asref(v) for v in pm["rp_paragraph_starts"])
assert "Rev.1.8" in starts and "Rev.1.9" in starts and "Rev.1.12" not in starts and "Rev.1.17" not in starts and "Rev.2.1" not in starts
assert pm["rp_paragraph_midverse"]["Rev.2.1"] == 41 and pm["rp_paragraph_midverse_offsets"]["Rev.2.1"] == [41] and "Rev.2.1" in pm["rp_paragraph_midverse_without_start"]

GW = "[" + SIGNS + "]?[\u0370-\u03ff\u1f00-\u1fff\u0300-\u036f\u2019\u1fbd\u02bc]*[\u0370-\u03ff\u1f00-\u1fff][\u0370-\u03ff\u1f00-\u1fff\u0300-\u036f\u2019\u1fbd\u02bc]*[" + SIGNS + "]?"
RUN = re.compile(GW + "(?:[,.;\u00b7\u0387]?\\s+" + GW + ")*")
REFTOK = re.compile(r"\s*\((rp|sbl):Rev\.(\d+)\.(\d+)\)")
HEAD = re.compile(r"(rp|sbl):Rev\.(\d+)\.(\d+)")


def strings_of(o):
    if isinstance(o, str):
        yield o
    elif isinstance(o, list):
        for x in o:
            yield from strings_of(x)
    elif isinstance(o, dict):
        for x in o.values():
            yield from strings_of(x)


def collate(obj):
    """Every Greek run in obj: bound to its cited verse when a ref token follows it or heads its string, else any verse line."""
    n = bound_ok = anyline_ok = 0
    bad = []
    for s in strings_of(obj):
        head = HEAD.match(s)
        for m in RUN.finditer(s):
            run = m.group(0)
            n += 1
            t = REFTOK.match(s, m.end())
            b = t.groups() if t else (head.groups() if head else None)
            ok = False
            if b:
                src = RP if b[0] == "rp" else SBL
                ok = run in src.get("Rev.%s.%s" % (b[1], b[2]), "")
                bound_ok += ok
            if not ok:
                ok = any(run in v for v in RP.values()) or any(run in v for v in SBL.values())
                anyline_ok += ok
            if not ok:
                bad.append(run)
    return n, bound_ok, anyline_ok, bad


NR = {}
for r in rows:
    runs = set()
    occ = 0
    for s in strings_of(r):
        for m in RUN.finditer(s):
            runs.add(m.group(0))
            occ += 1
    n, b_ok, a_ok, bad = collate(r)
    assert not bad, (r["decision_id"], bad)
    NR[r["decision_id"]] = "%d distinct Greek runs (%d occurrences), every one an exact substring of a witness verse line, %d of the occurrences in the verse their ref token or entry head cites and %d bound by search (s06_build.py)" % (len(runs), occ, b_ok, a_ok)


def tok(spec):
    wit, rest = spec.split(":", 1)
    guard = None
    if "@" in rest:
        rest, guard = rest.split("@")
    ref, idx = rest.split("#")
    a, b = (idx.split("-") + [idx])[:2]
    src = RP if wit == "rp" else SBL
    s = " ".join(src[ref].split()[int(a):int(b) + 1]).rstrip(",.;\u00b7\u0387")
    assert s and s in src[ref], spec
    if guard:
        assert s in json.dumps(BY[guard], ensure_ascii=False), (spec, "not quoted by", guard)
    return s, src[ref].find(s)


def sent(rid, field, anchor):
    hits = [s for s in SPLIT.split(BY[rid][field]) if anchor in s]
    assert len(hits) == 1, (rid, field, anchor, len(hits))
    return hits[0]


def fill(s):
    def rep(m):
        k = m.group(1)
        if k.startswith("POS:"):
            return str(tok(k[4:])[1])
        if k.startswith("ENTRY:"):
            _, rid, i = k.split(":")
            return BY[rid]["boundary_evidence_refs"][int(i)]
        if k.startswith("SENT:"):
            _, rid, field, anchor = k.split(":", 3)
            return sent(rid, field, anchor)
        if k.startswith("NRUNS:"):
            return NR[k[6:]]
        return tok(k)[0]
    return re.sub(r"\{\{(.+?)\}\}", rep, s)


assert tok("rp:Rev.2.1#7-8")[1] == 41

RULE3 = "book_strategy_Rev.md §8 rule 3: 'A grammatical label (mood, tense, person, case) is your reading of the bytes and is INFERRED'."
F = []
F.append(dict(row="W1-002", field="device_notes", kind="CONCERN", tier="wording", evidence=[
    "W1-002 device_notes: '{{SENT:W1-002:device_notes:The RP words quoted at 1:4 and 1:5 as seam evidence}}'",
    "s03_evidence.py (inputs: the private rows copy, SP/Rev/Rev_rp.txt, SP/Rev/Rev_sbl.txt): the row's only RP quotation bound to rp:Rev.1.5 is {{rp:Rev.1.5#22-27@W1-002}}, in device_notes, where it is the disclosed reading and not seam evidence; it is not found in Rev_sbl.txt Rev.1.5 by bytes or by folded tokens (result NONE), where SBLGNT prints {{sbl:Rev.1.5#22-27@W1-002}}. No boundary_rationale, strongest_rejected_alternative or boundary_evidence_refs text of the row quotes RP at 1:5.",
    "The same script finds the RP words quoted at rp:Rev.1.4 as seam evidence (prescript, salutation, divine title) byte for byte in Rev_sbl.txt Rev.1.4, so the sentence is true of 1:4 and names 1:5 with no quotation there to bear it."],
    old="The RP words quoted at 1:4 and 1:5 as seam evidence stand contiguously and without a sign in SBLGNT's verses",
    new="The RP words quoted at 1:4 as seam evidence stand contiguously and without a sign in SBLGNT's verse"))
F.append(dict(row="W1-003", field="boundary_evidence_refs", kind="CONCERN", tier="tier", evidence=[
    "W1-003 boundary_evidence_refs[3] (0-based): '{{ENTRY:W1-003:3}}'. Its one tier word, EXTRACTED, with the file name rev_device_inventory.json, closes a clause that names the speech formula {{rp:Rev.1.8#7-10@W1-003}} of Rev.1.8.",
    "s06_build.py over SP/Rev/rev_device_inventory.json (asserted at run time): the formula keys with an RP hit at Rev.1.8 are ho_on_kai_ho_en_kai_ho_erchomenos, ho_on_kai_ho_en_short, pantokrator_any, alpha_omega, ego_eimi_to_alpha and rom_ego_eimi, and the *_PAIRS families naming 1:8 are ALPHA_OMEGA and DIVINE_TITLE_HO_ON. None is a speech formula: the file bears ALPHA_OMEGA at 1:8 and not the speech formula.",
    "The row's own boundary_rationale gives the same reading the tier INFERRED: '{{SENT:W1-003:boundary_rationale:Close, far side: 1:8 turns to the first person}}' " + RULE3 + " For reference, the word-study extract parses rp:Rev.1.8:1 as V-PAI-1S and rp:Rev.1.8:7 as V-PAI-3S (tier REPORTED, src A:REV.csv; s04_tools.py)."],
    entry=3, sub=(" in the first person with the speech formula ", " in rev_device_inventory.json (EXTRACTED)")))
F.append(dict(row="W1-003", field="strongest_rejected_alternative", kind="CONCERN", tier="tier", evidence=[
    "W1-003 strongest_rejected_alternative: '{{SENT:W1-003:strongest_rejected_alternative:It is not taken because the amen ending 1:7}}' The only tier word is EXTRACTED, and the file it names, pmarks_Rev.json, bears the pilcrow alone: Rev.1.8 is in rp_paragraph_starts (s06_build.py, asserted).",
    RULE3 + " The change to the first person, the speech formula of 1:8, and that they 'mark an end or a new voice' are readings; the row's boundary_rationale tags the same readings INFERRED."],
    old="the speech formula inside 1:8 mark an end or a new voice, and RP sets a pilcrow",
    new="the speech formula inside 1:8 mark an end or a new voice (INFERRED), and RP sets a pilcrow"))
F.append(dict(row="W1-004", field="boundary_evidence_refs", kind="CONCERN", tier="tier", evidence=[
    "W1-004 boundary_evidence_refs[0] (0-based): '{{ENTRY:W1-004:0}}'. The entry's one tier word, EXTRACTED, names rev_device_inventory.json, which bears ALPHA_OMEGA at Rev.1.8 and no speech formula there (the key list of L1F-W1-002; s06_build.py, asserted).",
    "The row's boundary_rationale tags the same reading INFERRED: '{{SENT:W1-004:boundary_rationale:It names its speaker inside the verse}}' " + RULE3],
    entry=0, ins=(" inside the verse, ALPHA_OMEGA by ", " inside the verse (INFERRED), ALPHA_OMEGA by ")))
F.append(dict(row="W1-004", field="strongest_rejected_alternative", kind="CONCERN", tier="tier", evidence=[
    "W1-004 strongest_rejected_alternative: '{{SENT:W1-004:strongest_rejected_alternative:It is not taken because 1:7 closes on an amen}}' The only tier word is EXTRACTED, and the file it names, pmarks_Rev.json, bears the pilcrow at Rev.1.8 alone (rp_paragraph_starts; s06_build.py, asserted).",
    RULE3 + " The change of grammatical person and the speech formula of 1:8 are such readings; the row's boundary_rationale tags the speech formula INFERRED."],
    old="carries its own speech formula, and RP sets a pilcrow at 1:8",
    new="carries its own speech formula (INFERRED), and RP sets a pilcrow at 1:8"))
F.append(dict(row="W1-004", field="boundary_rationale", kind="CONCERN", tier="tier", evidence=[
    "W1-004 boundary_rationale: '{{SENT:W1-004:boundary_rationale:That is a new first-person self-naming}}' Person, and that the self-naming 'begins narrative', are readings; pmarks_Rev.json bears only that Rev.1.9 is in rp_paragraph_starts (s06_build.py, asserted).",
    RULE3 + " For reference, the word-study extract parses rp:Rev.1.9:17 as V-2ADI-1S (tier REPORTED, src A:REV.csv; s04_tools.py)."],
    old="That is a new first-person self-naming that begins narrative, and RP sets a pilcrow at 1:9",
    new="That is a new first-person self-naming that begins narrative (INFERRED), and RP sets a pilcrow at 1:9"))
F.append(dict(row="W1-005", field="boundary_rationale", kind="CONCERN", tier="tier", evidence=[
    "W1-005 boundary_rationale: '{{SENT:W1-005:boundary_rationale:Close, far side: 1:12 returns to first-person narrative}}' EXTRACTED fits what §8 rule 6 says; that 1:12 'returns to first-person narrative' is a person reading and has no tier word of its own.",
    RULE3 + " For reference, the word-study extract parses rp:Rev.1.12:2 as V-AAI-1S (tier REPORTED, src A:REV.csv; s04_tools.py)."],
    old="(rp:Rev.1.12), and book_strategy_Rev.md §8 rule 6 names a narrative verb",
    new="(rp:Rev.1.12) (INFERRED), and book_strategy_Rev.md §8 rule 6 names a narrative verb"))
F.append(dict(row="W1-005", field="boundary_rationale", kind="CONCERN", tier="tier", evidence=[
    "W1-005 boundary_rationale: '{{SENT:W1-005:boundary_rationale:Against the close: the voice of 1:10}}' That the voice 'stays the object of the verb' is a reading of case and syntax; pmarks_Rev.json bears only that Rev.1.12 is not in rp_paragraph_starts (s06_build.py, asserted).",
    RULE3],
    old="stays the object of the verb at 1:12, and there is no RP pilcrow",
    new="stays the object of the verb at 1:12 (INFERRED), and there is no RP pilcrow"))
F.append(dict(row="W1-006", field="boundary_rationale", kind="CONCERN", tier="wording", evidence=[
    "W1-006 boundary_rationale: '{{SENT:W1-006:boundary_rationale:Inside the row, 1:13-1:16 describe what the seer saw}}'",
    "SP/Rev/Rev_rp.txt Rev.1.16 holds the finite verb {{rp:Rev.1.16#25@W1-006}} (whitespace token 25), inside the comparison that the row itself quotes as its close; the word-study extract row rp:Rev.1.16:25 gives parse_code V-PAI-3S, tier REPORTED, src A:REV.csv (s04_tools.py).",
    "s04_tools.py over the extract: the other verb tokens of RP 1:13-1:16 are participles (1:13 tokens 9 and 12; 1:15 token 9; 1:16 tokens 1 and 17) and 1:14 has no verb token, so the description is not wholly in participles and verbless clauses. The seam claim is untouched: the next first-person finite verbs are rp:Rev.1.17:2 and rp:Rev.1.17:4, both V-2AAI-1S (REPORTED)."],
    old="in participles and verbless clauses, and the next first-person finite verb stands at 1:17",
    new="in participles and verbless clauses, with one finite verb inside the closing comparison of 1:16, and the next first-person finite verb stands at 1:17"))
F.append(dict(row="W1-007", field="unit_type", kind="CONCERN", tier="row", evidence=[
    "W1-007 unit_type is 'interpretation' over span Rev.1.17-Rev.1.20. book_strategy_Rev.md §6 defines interpretation as 'an explanation given to the seer (1:20, 7:13-7:17, 17:7-17:18)': of this row's four verses it names 1:20 alone.",
    "By the RP bytes and the word-study extract (s04_tools.py; every parse tier REPORTED, src A:REV.csv): 1:17 opens with the seer's own narrative (rp:Rev.1.17:2 and rp:Rev.1.17:4, V-2AAI-1S) and a speech form (rp:Rev.1.17:18, V-PAP-NSM); 1:17-1:18 hold a first-person self-declaration (rp:Rev.1.17:22, rp:Rev.1.18:9 and rp:Rev.1.18:17, V-PAI-1S); 1:19 is a command (rp:Rev.1.19:0, V-AAM-2S; GRAPSON pair at 1:19 in rev_device_inventory.json); the explanation stands in 1:20 only (rp:Rev.1.20:24 and rp:Rev.1.20:32, V-PAI-3P).",
    "The row says: '{{SENT:W1-007:boundary_rationale:Unit type: interpretation is chosen because}} {{SENT:W1-007:boundary_rationale:The row also holds the figure}}' It weighs oracle only. §6 keeps oracle for a saying 'outside narrated action', and this row opens inside narrated action at 1:17; vision_report, 'a first-person report of what was seen', is not weighed although 1:17 opens with the seer's verb of seeing. The row stands at confidence medium and, unlike W1-005, carries no end-review question on its type."],
    null_reason="The remedy is a choice among the §6 types (interpretation, vision_report, oracle) or a stated end-review question. That is a ruling on typing which the bytes do not decide, so no byte-grounded replacement value exists."))
F.append(dict(row="W1-007", field="boundary_rationale", kind="CONCERN", tier="row", evidence=[
    "W1-007 boundary_rationale: '{{SENT:W1-007:boundary_rationale:TADE_LEGEI follows in that verse}}' The mid-verse RP pilcrow of 2:1 is cited on the far side of the close, and no sentence of the row says what it concludes from that mark; book_strategy_Rev.md §8 rule 9: 'say what you conclude from each separately'.",
    "SP/Rev/pmarks_Rev.json (s06_build.py, asserted): rp_paragraph_midverse Rev.2.1 = 41, rp_paragraph_midverse_offsets Rev.2.1 = [41], Rev.2.1 is in rp_paragraph_midverse_without_start and not in rp_paragraph_starts. In SP/Rev/Rev_rp.txt Rev.2.1 the commission words {{rp:Rev.2.1#0-6@W1-007}} stand at character 0 and {{rp:Rev.2.1#7-8@W1-007}} begins at character {{POS:rp:Rev.2.1#7-8}}.",
    "So RP's paragraph start falls inside 2:1, after the commission formula that the row quotes as its far-side warrant, and not at the seam 1:20/2:1. TOOLKIT.md, device spine: 'a verse-level pair names the verse, not the side of the mark'. book_strategy_Rev.md §5 lists 'no verse-start pilcrow' in the against cell of P04, and §8 rule 9 bars a conclusion from that absence at a chapter's first verse, which leaves the mid-verse mark as the one RP mark this close can weigh."],
    old="after the RP pilcrow mid-verse at 2:1 following pmarks_Rev.json (EXTRACTED).",
    new="after the RP pilcrow mid-verse at 2:1 following pmarks_Rev.json (EXTRACTED). That pilcrow stands inside 2:1, after the commission words, so it falls at neither edge of this row and decides nothing for the close (INFERRED)."))

STEPS = ["1. The seam from both sides (OW-3)", "2. Devices", "3. Hymns, speech extent and speakers", "4. Series, transitions and proclamations", "5. Parents, typing and confidence", "6. Narrated order, reception and allusions", "7. Quotations and tiers"]
RC = {}
RC["W1-001"] = [
    "Onset 1:1 is the book's first verse, so it has no far side (Rev_rp.txt and Rev_web_clean.txt open there). Close 1:3/1:4: near side the BEATITUDE verse 1:3 ends on its reason clause (the RP slice stands at the verse end, s03_evidence.py); far side the EPISTOLARY_FRAME prescript heads 1:4 (inventory position sentence_start), 1:4 turns to second-person address, and an RP pilcrow stands at 1:4 (pmarks rp_paragraph_starts). Both sides are argued.",
    "BEATITUDE_PAIRS holds 1:3 and EPISTOLARY_FRAME_PAIRS holds 1:4; no *_PAIRS family and no formula key names 1:1, as the row says (s03_evidence.py). family_role BEATITUDE is onset_candidate and the plan's cal_no_onset rule lets a beatitude open a row only where a speech formula heads its verse; RP 1:3 has no leg- or eip- token (s04_tools.py), so the row's denial holds on the bytes.",
    "No row here is typed hymn, and 1:1-1:3 lies outside the §8 rule 7 speaker spans (the nearest is 1:7-1:8). RP 1:1-1:3 holds no speech form: the leg-/eip- tokens of the chapter stand only at 1:8, 1:11 and 1:17 (s04_tools.py).",
    "No SEAL, TRUMPET, BOWL, WOE or SIGN pair and no LETTER_OPENING pair falls in 1:1-1:3 (pairs list of s03_evidence.py), so C4 and C14 have nothing to test in this row.",
    "Span Rev.1.1-Rev.1.3 equals parent P01 and crosses no parent seam; unit_type title is §6's '1:1-1:3 only'; the beatitude of 1:3 stays in the row as §6 and §7 require. Confidence high rests on the book's edge and on a B-graded close (1:3/1:4) with a formula, a change of person and addressee and a pilcrow on its far side; C12 binds C-graded seams only.",
    "The lexicon scan of s03_evidence.py finds no rule 4 order word, no rule 5 school or referent name and no other book's name in the row; the title verse's own time words are quoted from RP 1:1 and not paraphrased.",
    "{{NRUNS:W1-001}}. No WEB quotation; both §3 attribution lines close device_notes; every sentence and every refs entry carries a tier word (s03_evidence.py: 0 without). Mark claims match pmarks: no RP pilcrow at 1:1, 1:2 or 1:3, a pilcrow at 1:4, 0 sign verses and 0 difference verses in 1:1-1:3."]
RC["W1-002"] = [
    "Onset 1:3/1:4: far side the title's beatitude ends at the end of 1:3 and names no addressee; near side the prescript heads 1:4, the salutation follows at character 46 and an RP pilcrow stands at 1:4. Close 1:6/1:7: near side DOXOLOGY (two member formulae) and AMEN at the end of 1:6; far side 1:7 opens with an announcement and no speech form (RP 1:7 has no leg- or eip- token, s04_tools.py). No RP pilcrow stands at 1:7 (pmarks), which the row states and weighs. Both sides are argued.",
    "EPISTOLARY_FRAME 1:4, DIVINE_TITLE_HO_ON 1:4 and 1:8, DOXOLOGY 1:6 and AMEN 1:6 are all in the pairs lists (s03_evidence.py); DOXOLOGY and AMEN carry family_role closing_candidate, as the row says. The only other hit on the far side is the control key idou_any at 1:7, no family pair; no seam-bearing device goes unweighed.",
    "The row is not typed hymn; the doxology's end is argued from the amen of 1:6, one of the end signals of §8 rule 6; 1:4-1:6 lies outside the rule 7 speaker spans.",
    "No series member and no proclamation verse falls in 1:4-1:6 (pairs list of s03_evidence.py).",
    "Inside P02 (1:4-1:8), with no straddle of 1:3/1:4; epistolary_frame is §6's 'prescript and salutation with its doxology (in P02)'; the rivals 1:4-1:7 and 1:4-1:8 are named and answered; medium is no stronger than the evidence, since the close at 1:6/1:7 has no RP mark.",
    "No rule 4 or rule 5 word and no other book's name (s03_evidence.py); 'stands again at 1:8' speaks of the title's recurrence in the text, not of event order.",
    "{{NRUNS:W1-002}}; the sign-bearing slices at 1:4 and 1:5 are exact in Rev_sbl.txt. The WEB quotation 'washed us from our sins' is verbatim in WEB 1:5 (s03_evidence.py; suite web_quotes GREEN). The RP quotation of the doxology at 1:6 crosses SBLGNT's sign pair (pmarks: span_open 1 and span_close 1 at Rev.1.6); 1:6 is no difference verse and the row discloses the site as UNAVAILABLE, as rule 10 asks. Finding L1F-W1-001: the contiguity sentence names 1:5, where no RP words are quoted as seam evidence."]
RC["W1-003"] = [
    "Onset 1:6/1:7: far side AMEN and DOXOLOGY end 1:6; near side 1:7 opens with a third-person announcement (extract rp:Rev.1.7:1 V-PNI-3S, REPORTED) and no speech form. Close 1:7/1:8: near side AMEN at the end of 1:7 (inventory position after_comma; the RP slice stands at the verse end); far side a first-person saying with a speech formula in 1:8 and an RP pilcrow at 1:8. Both sides are argued, and the row states that no RP pilcrow stands at 1:7.",
    "AMEN_PAIRS holds 1:6 and 1:7 and ALPHA_OMEGA_PAIRS holds 1:8 (s03_evidence.py). The speech formula of 1:8 is no formula of the inventory (the keys hitting 1:8 are listed in finding L1F-W1-002).",
    "Inside the rule 7 span 1:7-1:8: the speaker is written contested (John or God), two candidates from the closed list, and the signal quoted is the RP slice at the head of 1:7, which collates to RP (C3). The denials 'no speech formula' and 'no first-person self-naming' hold on RP 1:7: no leg- or eip- token (s04_tools.py), and the extract's five verb tokens of 1:7 are an imperative at token 0 and four third-person forms (REPORTED).",
    "No series member and no proclamation verse at 1:7 (pairs list of s03_evidence.py).",
    "Inside P02; oracle is §6's own example for 1:7, and the row says the fit is loose because the verse speaks of a third person. A one-verse row outside §6's candidates (the part validator warns of it); both faces carry a stated warrant, which §6 requires. medium_low is what §7 expects for 1:7.",
    "The allusion sentence stands in device_notes with the tier REPORTED and the words 'extent not measured', names Daniel and Zechariah in a sentence of its own and is declared no seam evidence (rule 8, C11); no rule 4 or rule 5 word (s03_evidence.py).",
    "{{NRUNS:W1-003}}. No WEB quotation. Mark claims match pmarks: no pilcrow at 1:7, a pilcrow at 1:8, 0 sign verses, 1:7 no difference verse, a WEB footnote verse at 1:7. Findings L1F-W1-002 and L1F-W1-003: a speech-formula and person reading under a single EXTRACTED."]
RC["W1-004"] = [
    "Onset 1:7/1:8: far side AMEN ends 1:7; near side a first-person saying heads 1:8 (ego_eimi_to_alpha at sentence_start), the speech formula stands inside the verse (tokens 7-10) and an RP pilcrow stands at 1:8. Close 1:8/1:9, a parent seam graded B: near side the saying ends at the verse end; far side KAGO_IOANNES heads 1:9 (ego_ioannes at sentence_start) with an RP pilcrow at 1:9. The row explains why the pilcrow at 1:8, the 'against' of §5's P03 cell, bears on 1:7/1:8 and not on 1:8/1:9. Both sides are argued.",
    "ALPHA_OMEGA_PAIRS holds 1:8, 21:6 and 22:13; DIVINE_TITLE_HO_ON_PAIRS holds 1:4 and 1:8; KAGO_IOANNES_PAIRS holds 1:9 (s03_evidence.py). The closing title of 1:8 is hit by the control key pantokrator_any only; PANTOKRATOR_TITLE has no pair at 1:8, and the row rightly names no family for it.",
    "Inside the rule 7 span: speaker God, from the closed list, resting on the quoted RP speech formula of 1:8 (extract rp:Rev.1.8:7 V-PAI-3S, REPORTED), a signal of the Greek as rule 7 requires; the row adds that the self-designation alone would not fix the speaker.",
    "No series member and no proclamation verse at 1:8 (pairs list of s03_evidence.py).",
    "Ends P02 at 1:8 with no straddle of 1:8/1:9; oracle is §6's own example for 1:8; a one-verse row outside §6's candidates (validator warning) with both faces stated; medium_low is what §7 expects for 1:8.",
    "No rule 4 or rule 5 word (s03_evidence.py); the speaker is named by the text's own title in the quoted formula.",
    "{{NRUNS:W1-004}}. Mark claims match pmarks: pilcrows at 1:8 and 1:9, 0 sign verses, 1:8 no difference verse, WEB footnote verse at 1:8. Findings L1F-W1-004, L1F-W1-005 and L1F-W1-006: readings under a single EXTRACTED."]
RC["W1-005"] = [
    "Onset 1:8/1:9, a parent seam graded B: far side the saying of 1:8 ends at the verse end; near side KAGO_IOANNES heads 1:9 with a first-person narrative verb (extract rp:Rev.1.9:17 V-2ADI-1S, REPORTED) and an RP pilcrow at 1:9. Close 1:11/1:12: near side the voice's command ends on the city list at the end of 1:11; far side a first-person narrative verb in 1:12 (rp:Rev.1.12:2 V-AAI-1S, REPORTED). The row states the counter-evidence itself: the voice remains the object at 1:12 and no RP pilcrow stands at 1:12. Both sides are argued.",
    "KAGO_IOANNES 1:9, EN_PNEUMATI 1:10, AUDITION 1:10 and GRAPSON 1:11 and 1:19 are in the pairs lists; the formula key en_pneumati has family 'vision' in the inventory, as the row says (s03_evidence.py). 1:9 is in cal_no_onset verses_web and 1:10 is not treated as an onset.",
    "The voice's speech begins at the legein form heading 1:11 (extract rp:Rev.1.11:0 V-PAP-GSF, REPORTED) and its end is argued from the first-person narrative verb of 1:12, a rule 6 signal; 1:9-1:11 lies outside the rule 7 speaker spans.",
    "No series member; GRAPSON is an evidence family and no register series; no proclamation verse in 1:9-1:11.",
    "Opens P03 at 1:9, no straddle; audition is in §6's list. The row itself states that the inventory files en_pneumati under its vision family, names vision_report as the rival type and carries the question for the end review; medium, with the counter-evidence to the close stated.",
    "No rule 4 or rule 5 word (s03_evidence.py); the voice is not identified with any person.",
    "{{NRUNS:W1-005}}. The order difference at 1:10 is disclosed with both slices; the RP words quoted at 1:9, 1:10 and 1:12 are contiguous and sign-free in SBLGNT (s03_evidence.py: byte match, or a folded match with 0 signs inside). Sign verses 1:9 and 1:10 and difference verses 1:9 and 1:10 match pmarks. Findings L1F-W1-007 and L1F-W1-008."]
RC["W1-006"] = [
    "Onset 1:11/1:12: far side the command ends at the end of 1:11; near side two first-person narrative verbs in 1:12 (extract tokens 2 and 12, V-AAI-1S and V-2AAI-1S, REPORTED). Close 1:16/1:17: near side the description ends at the end of 1:16; far side 1:17 opens with a temporal clause and first-person verbs (tokens 2 and 4). No RP pilcrow stands at 1:12 or 1:17; the row says so and rests both edges on the verbs. Both sides are argued.",
    "No VISION pair stands at 1:12, as the row says (pairs list of s03_evidence.py); the control key eidon_any hits 1:12 and 1:17 and is no family pair. The row names no device that is absent.",
    "No speech stands inside 1:12-1:16; the figure's speech begins in 1:17, outside the row; outside the rule 7 speaker spans.",
    "No series member and no proclamation verse in 1:12-1:16 (pairs list of s03_evidence.py).",
    "Inside P03; vision_report fits a first-person report of what was seen (the seer's verb of seeing at rp:Rev.1.12:12); the rivals 1:12-1:20 and 1:9-1:16 are named; medium matches two edges without an RP mark.",
    "The figure is named by the WEB's own words, 'one like a son of man' (verbatim in WEB 1:13), and the row identifies it with no person; no rule 4 or rule 5 word (s03_evidence.py).",
    "{{NRUNS:W1-006}}. The WEB quotation is verbatim (suite web_quotes GREEN, 2 quotations checked in the part). Sign verses 1:12, 1:13, 1:15 and 1:16 and the same four difference verses match pmarks; SBLGNT's wording is disclosed at 1:12 and 1:13, where the RP words quoted are not contiguous in SBLGNT; the RP words quoted at 1:12 and 1:16 as seam evidence are found byte for byte in SBLGNT. Finding L1F-W1-009: one finite verb at 1:16 stands against 'participles and verbless clauses'."]
RC["W1-007"] = [
    "Onset 1:16/1:17: far side the description ends at the end of 1:16; near side a temporal clause and first-person verbs head 1:17, then the legein form at token 18. Close 1:20/2:1, a parent seam graded B: near side the explanation ends at the end of 1:20; far side the LETTER_OPENING commission heads 2:1; the row states the counter-evidence (the speech runs on, and 2:1 takes up the stars). The mid-verse RP pilcrow of 2:1 (offset 41) is cited with no conclusion drawn from it: finding L1F-W1-011.",
    "GRAPSON 1:19, AMEN 1:18 (RP only: inventory witness_disagreements), the DOXOLOGY member phrase at 1:18, and LETTER_OPENING and TADE_LEGEI at 2:1 are all in the pairs lists (s03_evidence.py). KAI_IDOU at 1:18, an evidence family, is not named and bears on no seam.",
    "The figure's speech begins at the legein form of 1:17 and, as the row says, no end signal stands before 2:1: the first-person verbs of 1:18 are the speaker's own (rp:Rev.1.18:4, :9 and :17, REPORTED), and 1:19-1:20 hold second- and third-person forms only. AMEN and the duration phrase of 1:18 are held to close nothing because the speech goes on, which rule 6 allows; outside the rule 7 speaker spans.",
    "No series member in 1:17-1:20; the first proclamation opens at 2:1, in the next part, so C14 has nothing to test in this row.",
    "Ends P03 at 1:20, no straddle of 1:20/2:1; interpretation is in §6's list but names 1:20 alone of the row's four verses: finding L1F-W1-010; medium is what §7 expects at 1:20/2:1.",
    "No rule 4 or rule 5 word (s03_evidence.py); the repetition at 4:1 is given as the strategy's report (REPORTED) and moves no seam; the speaker is 'the figure of 1:13', identified with no person.",
    "{{NRUNS:W1-007}}. Sign verses 1:18, 1:19 and 1:20 and difference verses 1:18 and 1:20 match pmarks; SBLGNT's wording is disclosed at 1:18 and 1:20; the RP commission words of 2:1 cross one SBLGNT sign at a verse with no skeleton difference, disclosed as UNAVAILABLE; the mid-verse offset 41 at 2:1 matches pmarks and the RP bytes."]

# build findings
findings = []
corrected = json.loads(json.dumps(rows, ensure_ascii=False))
CB = {r["decision_id"]: r for r in corrected}
for i, f in enumerate(F, 1):
    rid, field = f["row"], f["field"]
    o = dict(id="L1F-W1-%03d" % i, row_id=rid, field=field, kind=f["kind"], tier=f["tier"], evidence=[fill(e) for e in f["evidence"]])
    cur = BY[rid][field]
    if "null_reason" in f:
        o["exact_correction"] = None
        o["no_correction_reason"] = f["null_reason"]
    elif "entry" in f:
        old = list(cur)
        new = list(cur)
        e = old[f["entry"]]
        if "sub" in f:
            mid, tail = f["sub"]
            assert e.count(mid) == 1 and e.endswith(tail)
            a, b = e.split(mid)
            g2 = b[:-len(tail)]
            ne = a + tail + "," + mid + g2 + " (INFERRED)"
        else:
            x, y = f["ins"]
            assert e.count(x) == 1
            ne = e.replace(x, y)
        new[f["entry"]] = ne
        assert CB[rid][field] == old
        CB[rid][field] = new
        o["exact_correction"] = dict(field=field, old=old, new=new)
    else:
        assert cur.count(f["old"]) == 1, (rid, field, cur.count(f["old"]))
        assert CB[rid][field].count(f["old"]) == 1
        CB[rid][field] = CB[rid][field].replace(f["old"], f["new"])
        o["exact_correction"] = dict(field=field, old=f["old"], new=f["new"])
    findings.append(o)

rows_checked = []
ids = [r["decision_id"] for r in rows]
for n, rid in enumerate(ids):
    entry = dict(row_id=rid, checks=[dict(step=STEPS[k], result=fill(RC[rid][k])) for k in range(7)])
    rows_checked.append(entry)
    item = dict(schema="l1f_item.v1", reviewer="L1F", attempt_id=ATT, execution_id=EXE, rows_file_sha256=ROWS_SHA, row_id=rid, checks=entry["checks"],
                findings=[x for x in findings if x["row_id"] == rid], status="complete", accepted=False)
    with open(WORK + r"\items.jsonl", "w" if n == 0 else "a", encoding="utf-8", newline="\n") as fh:
        fh.write(json.dumps(item, ensure_ascii=False) + "\n")
    with open(WORK + r"\cursor.json", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(json.dumps({"next": ids[n + 1] if n + 1 < len(ids) else "DONE", "saved": n + 1}) + "\n")

# corrections tested on a private copy
CORR = WORK + r"\W1_rows.corrected.jsonl"
with open(CORR, "w", encoding="utf-8", newline="\n") as fh:
    for r in corrected:
        fh.write(json.dumps(r, ensure_ascii=False) + "\n")
env = dict(os.environ)
env.update({"PYTHONDONTWRITEBYTECODE": "1", "PYTHONUTF8": "1", "PYTHONIOENCODING": "utf-8"})
p = subprocess.run([sys.executable, "-B", WORK + r"\s04_tools.py", CORR, "corr"], env=env, capture_output=True, timeout=900)
runlog_c = json.load(open(WORK + r"\runlog_corr.json", encoding="utf-8"))
runlog_o = json.load(open(WORK + r"\runlog_orig.json", encoding="utf-8"))


def toolres(tag, name):
    t = open(WORK + "\\tool_" + tag + "_" + name + ".txt", encoding="utf-8").read().split("\n---STDERR---\n")[0]
    return json.loads(t)


def describe(tag, rowsfile):
    rep = json.load(open(rowsfile + ".validator_report.json", encoding="utf-8"))
    d = {}
    d["run_validator_suite"] = "hard_status %s; dead_members %s; per member: %s; triage flags: universals %s of %s claims, register %s" % (
        rep["summary"]["hard_status"], rep["summary"]["dead_members"],
        ", ".join("%s %s" % (k, rep[k].get("status")) for k in rep if isinstance(rep[k], dict) and "status" in rep[k]),
        rep["universals"].get("flag_count"), rep["universals"].get("claims_seen"), rep["register"].get("flag_count"))
    j = toolres(tag, "check_tiling")
    d["check_tiling"] = "status %s; verses_covered %s of %s; decisions %s; problems %s" % (j["status"], j["verses_covered"], j["verses_expected"], j["decisions"], len(j["problems"]))
    j = toolres(tag, "citation_sweep")
    d["citation_sweep"] = "status %s; problems %s; nfd_degraded %s; sbl_sigla_stripped %s; zone_ref_warns %s" % (j["status"], len(j["problems"]), j["nfd_degraded_count"], j["sbl_sigla_stripped_count"], j["zone_ref_warn_count"])
    j = toolres(tag, "check_marks")
    d["check_marks"] = "status %s; rows_checked %s; flag_count %s; warn_count %s" % (j["status"], j["rows_checked"], j["flag_count"], j["warn_count"])
    j = toolres(tag, "validate_writer_part")
    d["validate_writer_part"] = "verdict %s; tiling %s; problems %s; warnings %s (%s)" % (j["verdict"], j["tiling"], len(j["problems"]), len(j["warnings"]), "; ".join(j["warnings"]))
    return d


do, dc = describe("orig", WORK + r"\W1_rows.jsonl"), describe("corr", CORR)
NAMES = {"run_validator_suite": "SP/Rev/tools/run_validator_suite.py", "check_tiling": "SP/Rev/tools/check_tiling.py", "citation_sweep": "SP/Rev/tools/citation_sweep.py",
         "check_marks": "SP/Rev/tools/check_marks.py", "validate_writer_part": "SP/Rev/writer_lanes/_validate_writer_part_rev.py"}

# pin re-check (the PINS table is read from s01_pins.py, not retyped)
ns = {}
for node in ast.parse(open(WORK + r"\s01_pins.py", encoding="utf-8").read()).body:
    if isinstance(node, ast.Assign) and isinstance(node.targets[0], ast.Name) and node.targets[0].id in ("SP", "M8", "WORK", "PINS"):
        exec(compile(ast.Module(body=[node], type_ignores=[]), "s01_pins", "exec"), ns)
pins = list(ns["PINS"]) + [(SP + r"\Rev\review\BRIEF_L1F_W1.md", "5cd876161bd071810190d6d16d91556877a3428ad1a562d467743d0a5029c249")]
mism = []
for path, want in pins:
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for b in iter(lambda: fh.read(1 << 20), b""):
            h.update(b)
    if h.hexdigest() != want:
        mism.append(path)
pin_result = "matched %d of %d (the 26 pinned inputs and the brief); mismatches: %s" % (len(pins) - len(mism), len(pins), mism or "none")

tool_runs = [
    dict(tool="PowerShell Get-FileHash", args="BRIEF_L1F_W1.md; REVIEWER_CONTINUATION_CONTRACT.v1.md", rc=0, result="both sha256 digests equal the launch message's"),
    dict(tool="work/s01_pins.py", args="(none)", rc=0, result="matched 26 of 26 pinned inputs; rows copied to work/W1_rows.jsonl (sha256 equal to the pin, 0 CR bytes, 7 lines); printed TOOLKIT headings and the three ledger ranges (the harness persisted that output to a tool-results file, which I did not open)"),
    dict(tool="work/s02_probe.py", args="(none)", rc=0, result="wrote work/rows_dump.txt (7 rows, 23 fields each, same keys in every row), work/ledger_ranges.txt (lines 3412-3434, 3974-4012, 4132-4163) and work/probe.txt (structure of the pinned JSON files)"),
    dict(tool="work/s03_evidence.py", args="(none)", rc=0, result="wrote work/evidence.txt and work/strategy_hits.txt: witness lines and mark flags for 1:1-1:20 and 2:1; device keys and pairs; plan and rulings; 163 Greek-run occurrences in the rows, every real run found in its cited witness verse (3 'not ok' lines were ASCII apostrophes caught by that script's pattern, no Greek); 2 WEB quotations VERBATIM; 0 sentences or refs entries without a tier word; lexicon scan clean"),
]
for name in ("run_validator_suite", "check_tiling", "citation_sweep", "check_marks", "validate_writer_part"):
    lo = [x for x in runlog_o if x["tool"] == name][0]
    tool_runs.append(dict(tool=NAMES[name], args=lo["args"].replace("\\", "/") + " (via work/s04_tools.py, cwd SP/Rev/tools)", rc=lo["rc"], result=do[name]))
tool_runs.append(dict(tool="work/s04_tools.py (lens checks)", args="(none)", rc=0, result="pmarks sign values for 1:4-2:1; leg-/eip- tokens of RP 1:1-1:20 stand only at 1:8, 1:11 and 1:17; extract verb parses for RP 1:7-1:20 (tier REPORTED, src A:REV.csv); 0 unquoted WEB 5-grams in row prose; every correction anchor occurs exactly once"))
tool_runs.append(dict(tool="work/s05_flags.py", args="(none)", rc=0, result="read the private validator report: universals 12 flags of 13 claims (all 'no ...' denials, each checked in rows_checked); register 304 flags, 283 of them file names, tool names and strategy citations"))
for name in ("run_validator_suite", "check_tiling", "citation_sweep", "check_marks", "validate_writer_part"):
    lc = [x for x in runlog_c if x["tool"] == name][0]
    tool_runs.append(dict(tool=NAMES[name], args=lc["args"].replace("\\", "/") + " (the private copy with all 10 exact corrections applied; via work/s06_build.py and work/s04_tools.py)", rc=lc["rc"], result=dc[name]))
tool_runs.append(dict(tool="work/s06_build.py (pin re-check)", args="(none)", rc=0, result=pin_result))

targets = [
    dict(target="1:1-8 title, beatitude and epistolary opening; 1:9-20 inaugural vision", rows=ids, follows_disposition=True, evidence=[
        "check_tiling.py on the private copy: " + do["check_tiling"] + ". The spans end at 1:3, 1:6, 1:7, 1:8, 1:11, 1:16 and 1:20, so no row crosses the parent seams 1:3/1:4 or 1:8/1:9; parent_collection is P01 for W1-001, P02 for W1-002 to W1-004 and P03 for W1-005 to W1-007.",
        "The rows cite both seams as graded B from book_strategy_Rev.md §5 (W1-001 and W1-002 for 1:3/1:4; W1-004 and W1-005 for 1:8/1:9), which the §5 table bears (P02 [B], P03 [B]).",
        "W1-003 (1:7) and W1-004 (1:8) are both medium_low; W1-003 writes its speaker contested and W1-004 names its type's open question; the beatitude of 1:3 closes W1-001 and is no row of its own (the part validator: 7 rows, tiling EXACT)."]),
    dict(target="hymns as unit closers at every candidate seam; the four 'in the Spirit' markers", rows=["W1-002", "W1-005", "W1-007"], follows_disposition=True, evidence=[
        "No row of the part is typed hymn (the part validator's unit_types_used: audition, epistolary_frame, interpretation, oracle, title, vision_report), so C2 has no row to test. The doxology and amen of 1:6 (DOXOLOGY_PAIRS and AMEN_PAIRS hold 1:6) close W1-002 inside P02 and open no parent.",
        "AMEN (RP only) and the DOXOLOGY member phrase at 1:18 stand inside a speech that goes on; W1-007 holds that they close nothing there, in line with §8 rule 6.",
        "EN_PNEUMATI_PAIRS holds 1:10, the second verse of P03 (the parent opens at 1:9 on KAGO_IOANNES); W1-005 tokens it WARRANT-onset:interior as corroboration that opens nothing by itself."]),
    dict(target="Majority-text vs NA28 readings disclosed at every affected row", rows=["W1-002", "W1-005", "W1-006", "W1-007"], follows_disposition=True, evidence=[
        "W1-002 discloses the 1:5 reading: its RP slice {{rp:Rev.1.5#22-27@W1-002}} and its SBLGNT slice {{sbl:Rev.1.5#22-27@W1-002}} are exact in their witness files, the WEB words 'washed us from our sins' are verbatim in WEB 1:5, and 'follows RP' is carried as REPORTED from book_strategy_Rev.md §3.",
        "pmarks rp_sbl_differences holds 1:4, 1:5, 1:9, 1:10, 1:12, 1:13, 1:15, 1:16, 1:18 and 1:20 in this part. s03_evidence.py: every RP quotation at those verses is either found in SBLGNT's verse (byte match, or folded match with 0 signs inside) or is one of the seven that are not (1:4, 1:5, 1:10, 1:12, 1:13, 1:18, 1:20), and each of those seven stands beside an sbl: slice of the same verse in the same row.",
        "Each row lists its SBLGNT sign verses as bare locations and they match pmarks sbl_variant_sites (1:4, 1:5, 1:6; 1:9, 1:10; 1:12, 1:13, 1:15, 1:16; 1:18, 1:19, 1:20; 0 in W1-001, W1-003 and W1-004). No row names the Nestle-Aland text or any witness beyond RP, SBLGNT and the WEB. One wording concern stands at W1-002 (L1F-W1-001)."]),
]
for t in targets:
    t["evidence"] = [fill(e) for e in t["evidence"]]

unresolved = [
    dict(what="W1-005 states a contested unit_type (audition against vision_report) and W1-007 another (finding L1F-W1-010), both at confidence medium. TOOLKIT.md records that the orchestrator reads the end review as the rows graded low or medium_low (labelled INFERRED there).",
         why_it_matters="A contested type on a medium row may never reach the end review that W1-005 names as its route."),
    dict(what="Whether 1:7 and 1:8 are two one-verse rows, one row, or rows of the epistolary opening is left open by book_strategy_Rev.md §7. The bytes pull both ways: RP's pilcrows (1:4, 1:8, 1:9) group 1:7 with 1:4-1:6 and set 1:8 apart, while the amens ending 1:6 and 1:7 mark a close after each.",
         why_it_matters="This lens cannot settle the granularity of P02; both rows are medium_low and say so."),
    dict(what="Seven findings (L1F-W1-002 to L1F-W1-008) are one class: a compound sentence or refs entry in which a reading stands under a lone EXTRACTED. I filed only the instances that carry a grammatical label (person, case) or a speech-formula label. The same sentence shape without such a label stands unfiled in W1-001 strongest_rejected_alternative (one sentence), W1-003 device_notes (two), W1-004 boundary_rationale (its first sentence), W1-005 strongest_rejected_alternative (one) and W1-006 strongest_rejected_alternative (two).",
         why_it_matters="If the BOSS reads C9's 'one tier word' per sentence as licensing this shape, all seven fall together; if not, a class sweep and not seven single edits is the fitting remedy."),
    dict(what="The suite's register member raises 304 triage flags on these rows; 283 are file names, tool names and strategy citations, which §8 rule 3 itself requires beside EXTRACTED. I read them as a question answered by rule 3 and filed none.",
         why_it_matters="A register rule that I was not given could weigh them differently."),
    dict(what="The 10 exact corrections were applied together to a private copy and the five tools re-run on it (results in tool_runs). That proves form only; whether each new wording is the best wording is the BOSS's judgment.",
         why_it_matters="A deterministic pass is not semantic verification."),
    dict(what="This run was interrupted by a machine standby (coordinator notice: 21:06:39Z to 23:24:32Z) after the tools had run and before any item was saved. I resumed in the same context from my own notes and the files in OUT/work, saved the items and re-hashed every pin at the end: " + pin_result + ".",
         why_it_matters="items.jsonl and cursor.json were written after the interruption, in one pass, and not row by row as the rows were judged."),
]

deliv = dict(attempt_id=ATT, execution_id=EXE, book="Rev", lane="L1F", part="W1", model_ordered="Fable",
             rows_file=dict(path="Rev/writer_landed/W1/W1_rows.jsonl", sha256=ROWS_SHA), rows_reviewed=ids, findings=findings, rows_checked=rows_checked,
             target_answers=targets, tool_runs=tool_runs, greek_collation=None,
             summary=dict(defects=sum(1 for x in findings if x["kind"] == "DEFECT"), concerns=sum(1 for x in findings if x["kind"] == "CONCERN"),
                          by_tier={t: sum(1 for x in findings if x["tier"] == t) for t in ("byte", "row", "tier", "wording")}),
             unresolved_uncertainty=unresolved,
             e19_selfreport="I ran no listing, no glob, no existence check and no recursive search. Every file was opened by an exact path that the brief names, or by an exact path of my own under OUT/work; no tool call named a directory or carried a glob. I opened no transcript, no .output file and no compaction summary.",
             limit="one lens; candidate-only, non-authorizing research review")
n, b_ok, a_ok, bad = collate({k: v for k, v in deliv.items() if k != "greek_collation"})
deliv["greek_collation"] = dict(strings_checked=n, all_found=not bad,
                                method="work/s06_build.py: every Greek-script run in every string of this deliverable, tested as an exact substring of SP/Rev/Rev_rp.txt or SP/Rev/Rev_sbl.txt; %d found in the verse named by the ref token after the run or at the head of its string, %d found by search over the verse lines of both files, %d not found. No Greek in this file was typed: each run was copied by script from the rows copy or sliced from a witness line." % (b_ok, a_ok, len(bad)))
blob = (json.dumps(deliv, ensure_ascii=False, indent=1) + "\n").encode("utf-8")
assert b"\r" not in blob and not bad
with open(OUT + r"\lens_L1F_W1.json", "wb") as fh:
    fh.write(blob)
chk = json.loads(open(OUT + r"\lens_L1F_W1.json", "rb").read().decode("utf-8"))
assert chk["summary"]["concerns"] == len(findings) and len(chk["rows_checked"]) == 7 and all(len(r["checks"]) == 7 for r in chk["rows_checked"])
print("deliverable sha256", hashlib.sha256(blob).hexdigest(), "bytes", len(blob), "CR", blob.count(b"\r"))
print("summary", json.dumps(deliv["summary"]), "| greek", n, b_ok, a_ok, len(bad))
print("pins", pin_result)
print("s04 corr rc", p.returncode, "|", json.dumps([[x["tool"], x["rc"]] for x in runlog_c]))
for k in dc:
    print("ORIG", k, "::", do[k][:330])
    print("CORR", k, "::", dc[k][:330])
print("items saved", len(ids), "cursor", open(WORK + r"\cursor.json", encoding="utf-8").read().strip())
