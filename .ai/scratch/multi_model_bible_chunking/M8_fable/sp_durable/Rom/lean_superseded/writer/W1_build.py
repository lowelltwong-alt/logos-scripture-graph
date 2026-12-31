#!/usr/bin/env python3
"""Builds W1.jsonl (Rom 1:1-4:25). Every Greek word is sliced from Rom_rp.txt / Rom_sbl.txt by word index;
refuses to write unless spans tile the WEB keys, every slice collates, and SBLGNT disclosures are present."""
import json, re, sys, unicodedata
from pathlib import Path
HERE = Path(__file__).resolve().parent
SRC = HERE.parent
def load(w):
    d = {}
    for l in (SRC / f"Rom_{w}.txt").read_text(encoding="utf-8").splitlines():
        r, _, t = l.partition("\t"); _, c, v = r.split("."); d[(int(c), int(v))] = t
    return d
RP, SBL, WEB = load("rp"), load("sbl"), load("web")
TRAIL = " ,.;:··;-"
QUOTES = []  # (witness, c, v, text) made in the row currently being built
def _q(w, d, c, v, i, j):
    words = d[(c, v)].split()
    assert 0 <= i < j <= len(words), (w, c, v, i, j)
    s = " ".join(words[i:j]).rstrip(TRAIL)
    assert s in d[(c, v)], (w, c, v, s)
    QUOTES.append((w, c, v, s))
    return f"{w}:Rom.{c}.{v} {s}"
rp = lambda c, v, i, j: _q("rp", RP, c, v, i, j)
sb = lambda c, v, i, j: _q("sbl", SBL, c, v, i, j)
SIGN = re.compile("[⸀-⸋\\[\\]]")
def norm(w):
    w = unicodedata.normalize("NFD", w)
    return "".join(ch for ch in w if ch.isalpha() and ch != "\u02bc").lower().replace("ς", "σ")
def words_in(a, b):
    return [(k, x) for k in sorted(RP) if a <= k <= b for x in RP[k].split()]
def count_stem(a, b, pat):
    return sum(1 for k, x in words_in(a, b) if re.search(pat, norm(x)))
def verses_stem(a, b, pat):
    return sorted({k for k, x in words_in(a, b) if re.search(pat, norm(x))})
def qmarks(a, b):
    return sum(RP[k].count(";") + RP[k].count(";") for k in sorted(RP) if a <= k <= b)
def stops(a, b):
    return sum(RP[k].count(".") for k in sorted(RP) if a <= k <= b)
def bigram(a, b, w1, w2):
    ws = [norm(x) for k, x in words_in(a, b)]
    return sum(1 for i in range(len(ws) - 1) if ws[i] == w1 and ws[i + 1] == w2)
def sign_verses(a, b):
    return [f"Rom.{k[0]}.{k[1]}" for k in sorted(SBL) if a <= k <= b and SIGN.search(SBL[k])]
N = lambda c, v, i: norm(RP[(c, v)].split()[i])   # normalised stem taken from the file, never typed

# ---- measured facts (all stems come from file words) ----
GAR = N(1, 16, 1)
M_gar = sum(1 for k, x in words_in((1, 16), (1, 18)) if norm(x) == GAR)
PAREDOKEN = N(1, 24, 2)
M_pared = sum(1 for k, x in words_in((1, 24), (1, 32)) if norm(x) == PAREDOKEN)
M_pared_v = verses_stem((1, 24), (1, 32), "^" + PAREDOKEN + "$")
NOM = "^" + N(2, 12, 2)[0] + "?" + N(2, 12, 10)[:3]  # law stem at word start, allowing the one-letter privative prefix of 2:12
M_nom_before = count_stem((1, 1), (2, 11), NOM)
M_nom_unit = count_stem((2, 12), (2, 16), NOM)
PERIT = N(2, 25, 0)[:7]
M_perit_before = count_stem((1, 1), (2, 24), PERIT)
M_perit_unit = count_stem((2, 25), (2, 29), PERIT)
AKRO = N(2, 25, 15)[:8]
M_q_2_21 = qmarks((2, 21), (2, 23))
M_q_3_1 = qmarks((3, 1), (3, 8))
M_q_3_21 = qmarks((3, 21), (3, 26)); M_s_3_21 = stops((3, 21), (3, 25))
M_q_3_27 = qmarks((3, 27), (3, 31))
M_ouk = bigram((3, 10), (3, 18), N(3, 10, 3), N(3, 10, 4))
MEGEN = (N(3, 4, 0), N(3, 4, 1))
M_megen = [k for k in sorted(RP) if (1, 1) <= k <= (4, 25) and bigram(k, k, *MEGEN)]
LOG = N(4, 3, 11)[1:5]          # stem of the reckoning verb
M_log = {s: count_stem(a, b, LOG) for s, (a, b) in {"4:1-8": ((4, 1), (4, 8)), "4:9-12": ((4, 9), (4, 12)), "4:13-22": ((4, 13), (4, 22)), "4:23-25": ((4, 23), (4, 25))}.items()}
M_pa_9_12 = count_stem((4, 9), (4, 12), PERIT) + count_stem((4, 9), (4, 12), AKRO)
M_pa_1_8 = count_stem((4, 1), (4, 8), PERIT) + count_stem((4, 1), (4, 8), AKRO)
M_pa_13_25 = count_stem((4, 13), (4, 25), PERIT) + count_stem((4, 13), (4, 25), AKRO)
EPAG = N(4, 13, 5)[:8]
M_epag_v = verses_stem((1, 1), (4, 25), EPAG)
HEM = N(4, 25, 5)[:2]
M_hem_23 = sum(1 for k, x in words_in((4, 23), (4, 25)) if norm(x) in (N(4, 25, 5), N(4, 24, 3)))
M_hem_17 = sum(1 for k, x in words_in((4, 17), (4, 22)) if norm(x) in (N(4, 25, 5), N(4, 24, 3)))
M_q_4_9 = qmarks((4, 9), (4, 10))
M_q_2_3 = qmarks((2, 3), (2, 4))
fmt = lambda ks: ", ".join(f"{c}:{v}" for c, v in ks)
print("MEASURED", dict(gar=M_gar, pared=M_pared, pared_v=M_pared_v, nom_before=M_nom_before, nom_unit=M_nom_unit,
      perit_before=M_perit_before, perit_unit=M_perit_unit, q221=M_q_2_21, q31=M_q_3_1, q321=M_q_3_21, s321=M_s_3_21,
      q327=M_q_3_27, ouk=M_ouk, megen=M_megen, log=M_log, pa912=M_pa_9_12, pa18=M_pa_1_8, pa1325=M_pa_13_25,
      epag=M_epag_v, hem23=M_hem_23, hem17=M_hem_17, q49=M_q_4_9, q23=M_q_2_3))

ROWS = []
def row(span, parent, unit, lit, conf, rationale, refs, rejected, notes, continuation=False):
    a, b = span
    n = len(ROWS) + 1
    sv = sign_verses(a, b)
    notes = notes + " Critical-sign verses of the staged SBLGNT inside the span, as bare locations (the content of each variant beyond what the two staged texts themselves show is UNAVAILABLE, no apparatus staged): " + (", ".join(sv) if sv else "none") + "."
    r = {"decision_id": f"W1-{n}", "book": "Rom", "model_id": "M8_fable", "writer_part": "W1",
         "span": f"Rom.{a[0]}.{a[1]}-Rom.{b[0]}.{b[1]}", "boundary_rationale": rationale,
         "boundary_evidence_refs": refs, "strongest_rejected_alternative": rejected,
         "literature_type_guess": lit, "unit_type": unit, "parent_collection": parent, "confidence": conf,
         "device_notes": notes, "wj_or_red_letter_considered": False, "frontier_flag_considered": False,
         "non_authorizing": True, "language": "G", "continuation": continuation}
    # disclosure duty: an RP quote whose words meet a sign or are not contiguous in SBLGNT needs sbl:<verse> in device_notes
    for w, c, v, s in QUOTES:
        if w != "rp" or (c, v) not in SBL: continue
        sw = SBL[(c, v)].split(); sn = [norm(x) for x in sw]; qn = [norm(x) for x in s.split()]
        hit = [i for i in range(len(sn) - len(qn) + 1) if sn[i:i + len(qn)] == qn]
        need = not hit or all(any(SIGN.search(x) for x in sw[i:i + len(qn)]) for i in hit)
        if need and f"sbl:Rom.{c}.{v} " not in notes:
            sys.exit(f"{r['decision_id']}: RP quote at {c}:{v} ({s}) needs an SBLGNT disclosure in device_notes")
    QUOTES.clear()
    ROWS.append(r)

# ---------------- 1: prescript ----------------
row(((1, 1), (1, 7)), "P01 (Letter opening)", "prescript", "Pauline letter prescript: sender with expanded self-description, addressees, greeting", "high",
    f"Onset near: the letter begins with the sender's name and titles, {rp(1,1,0,2)} and {rp(1,1,4,6)} (EXTRACTED); seam grade A, the letter-opening formula. "
    f"Inside: the sender line is expanded by a chain of dependent clauses on the gospel and the Son through 1:2-6, and the addressees do not arrive until {rp(1,7,0,5)} (EXTRACTED); the whole of 1:1-7 has no main finite verb of its own, the finite verbs standing in relative clauses (INFERRED, the present writer's parse). "
    f"Close near: the greeting formula {rp(1,7,9,13)} ends the prescript with the RP full stop after the naming of God and the Lord (EXTRACTED). "
    f"Close far: the next verse opens a different speech act with an ordinal and a first-person thanks verb, {rp(1,8,0,3)} (EXTRACTED); close seam grade A, form change from salutation to thanksgiving (INFERRED).",
    ["web:Rom.1.1-Rom.1.7 sender, gospel summary, addressees, greeting",
     f"{rp(1,1,0,2)} [WARRANT-onset:near] sender formula heads the letter",
     f"{rp(1,7,0,5)} [WARRANT-close:near] addressees named only here, after the expansion",
     f"{rp(1,7,9,13)} [WARRANT-close:near] greeting formula",
     f"{rp(1,8,0,3)} [WARRANT-close:far] thanks verb opens a new speech act"],
    "Take 1:1-15 as a single letter-opening row, since prescript and thanksgiving address the same readers and the parent P01 covers both. Not taken (INFERRED): the prescript is one verbless sender-to-addressee period closed by its greeting formula, and the thanksgiving begins with its own ordinal and finite verb at 1:8 (EXTRACTED); they are two letter forms and each closes on its own device. A second rival, cutting the gospel summary of 1:2-6 out as a row, would divide a single period whose addressee line has not yet arrived (EXTRACTED: 1:7 carries the addressees).",
    f"Dependent-clause chain on the gospel and the Son (1:2-6) inside the sender line; double naming of the readers as called at 1:6 and 1:7 (EXTRACTED). SBLGNT disclosure at the quoted onset: {sb(1,1,0,4)} gives the two names in the other order inside a sign pair, where RP reads {rp(1,1,2,4)}; the seam does not depend on the order.")

# ---------------- 2: thanksgiving and travel wish ----------------
row(((1, 8), (1, 15)), "P01 (Letter opening)", "thanksgiving", "Epistolary thanksgiving with prayer report and disclosure of the wish to visit", "medium",
    f"Onset near: {rp(1,8,0,6)}, a first-person thanks verb with an ordinal, the first main finite verb of the letter (EXTRACTED for the words; INFERRED for the parse); onset seam grade A. Onset far: the prescript closed on its greeting formula at 1:7 (EXTRACTED). "
    f"Inside: the wish to come to the readers runs through both halves, {rp(1,10,16,19)} in the prayer report and {rp(1,13,9,12)} after the disclosure formula {rp(1,13,0,6)} (EXTRACTED), which is why the disclosure formula is kept inside the row (INFERRED). "
    f"Close near: the row ends on the readiness to preach in Rome, {rp(1,15,4,11)}, with a full stop; the place name returns from the address at {rp(1,7,3,5)} to {rp(1,15,8,10)}, bracketing the opening (EXTRACTED for the words; INFERRED that it works as a bracket). "
    f"Close far: {rp(1,16,0,5)} turns from Paul's plans to what the gospel is; from 1:16b the first person singular gives way to statements about God's power and righteousness (EXTRACTED). The connective there is a grounding particle, so the seam is one of topic and not of syntax: close seam grade B (INFERRED).",
    ["web:Rom.1.8-Rom.1.15 thanks, prayer, longing to visit, obligation to preach",
     f"{rp(1,8,0,6)} [WARRANT-onset:near] thanksgiving formula",
     f"{rp(1,13,0,6)} disclosure formula with vocative, inside the row",
     f"{rp(1,15,4,11)} [WARRANT-close:near] travel wish ends on Rome",
     f"{rp(1,16,0,5)} [WARRANT-close:far] thesis statement begins"],
    f"Cut at 1:12/1:13, making 1:8-12 the thanksgiving proper and 1:13-15 a disclosure unit, because the disclosure formula with its vocative at 1:13 is a device that opens units elsewhere in Paul's letters. Not taken (INFERRED): the formula here resumes the same subject, the repeated wish to come ({rp(1,10,16,19)} and {rp(1,13,9,12)}, EXTRACTED), and 1:13-15 gives the reason the visit of 1:10-12 has not yet happened, so the two halves are one step. A reviewer who weighs the formula above the shared subject could fairly prefer the cut; this is a medium-confidence merge.",
    f"Oath-like witness formula at 1:9; self-correction at 1:12; disclosure formula with vocative at 1:13; two paired datives of obligation at 1:14 (EXTRACTED). The catchword link from {rp(1,15,10,11)} to the noun at 1:16 crosses the close seam and is recorded as a hinge, not as a reason to merge (INFERRED). The sign at 1:8 stands on a preposition outside every quotation in this row. SBLGNT disclosure at the quoted far-close verse: {sb(1,16,0,5)} carries a sign on the noun and does not have the genitive that follows in RP, {rp(1,16,3,7)}.")

# ---------------- 3: thesis ----------------
row(((1, 16), (1, 17)), "P02 (Thesis)", "thesis", "Thesis statement of the letter, closed by a scriptural citation", "medium",
    f"Onset near: {rp(1,16,0,5)}; the subject shifts from the writer's readiness to visit (1:8-15) to the gospel as God's power, {rp(1,16,7,13)} (EXTRACTED). Onset seam grade B: the grounding particle ties 1:16 back to 1:15, and the cut rests on the change of topic and of grammatical subject (INFERRED). "
    f"Inside: {rp(1,17,0,6)} names the righteousness of God as what is revealed in the gospel (EXTRACTED). "
    f"Close near: the citation formula and its text, {rp(1,17,10,18)}, end the statement with a full stop (EXTRACTED); a citation at the end of a claim is a closing device in this letter (INFERRED). "
    f"Close far: {rp(1,18,0,4)} repeats the revelation verb with a new subject, wrath, and from there to 3:20 the letter speaks of human guilt, not of the gospel's power (EXTRACTED for the words; INFERRED for the reach). Close seam grade B: the same particle links forward, and {M_gar} grounding particles stand in 1:16-18 (MEASURED, W1_build.py), so no connective marks the seam on either face; the repeated verb with opposed subjects does.",
    ["web:Rom.1.16-Rom.1.17 the gospel as God's power; righteousness revealed; citation",
     f"{rp(1,16,0,5)} [WARRANT-onset:near] topic turns to the gospel itself",
     f"{rp(1,17,0,6)} righteousness of God revealed",
     f"{rp(1,17,10,18)} [WARRANT-close:near] citation closes the thesis",
     f"{rp(1,18,0,4)} [WARRANT-close:far] same verb, new subject: wrath"],
    f"Attach 1:16-17 to the travel wish as 1:8-17, since the particle at 1:16 gives the ground of the eagerness in 1:15 and no formula opens 1:16. Not taken (INFERRED): from 1:16b the sentences no longer speak of Paul or of Rome, and the pair of terms they introduce, salvation for everyone who believes and God's righteousness, is what 3:21-22 resumes after the indictment; keeping the two verses apart lets the thesis be retrieved as itself. The opposite rival, 1:16-18 or 1:16-32 on the strength of the particle chain ({M_gar} in 1:16-18, MEASURED), fails on the opposed subjects of the repeated verb at 1:17 and 1:18 (EXTRACTED).",
    f"Jew-first-and-Greek formula at 1:16, returning at 2:9 and 2:10; revelation verb at 1:17 and 1:18; citation formula at 1:17 (EXTRACTED). SBLGNT disclosure at the quoted onset: {sb(1,16,0,5)} carries a sign on the noun and does not have the genitive that follows in RP, {rp(1,16,3,7)}; the seam does not depend on it.")

# ---------------- 4: wrath revealed; the exchange ----------------
row(((1, 18), (1, 23)), "P03 (Wrath on all)", "argument_step", "Indictment: God knowable from creation, people without excuse, glory exchanged for images", "medium",
    f"Onset near: {rp(1,18,0,4)}, the revelation verb of 1:17 placed first with wrath as subject, aimed {rp(1,18,6,11)} (EXTRACTED); onset seam grade B. Onset far: the thesis closed on its citation at 1:17 (EXTRACTED). "
    f"Inside: the charge runs from what can be known of God (1:19-20) to the verdict {rp(1,20,18,23)} and its ground in 1:21-23, people who knew God and did not honour him (EXTRACTED). "
    f"Close near: the step ends on the exchange, {rp(1,23,0,4)}, and its four-member list of images, {rp(1,23,11,18)}, with a full stop (EXTRACTED). "
    f"Close far: {rp(1,24,0,6)} brings an inferential conjunction, and the acting subject changes from the people to God (EXTRACTED); from there the handing-over verb stands {M_pared} times, at {fmt(M_pared_v)} (MEASURED, W1_build.py). Close seam grade B: connective plus change of acting subject (INFERRED).",
    ["web:Rom.1.18-Rom.1.23 wrath revealed; knowledge of God refused; idolatry",
     f"{rp(1,18,0,4)} [WARRANT-onset:near] revelation of wrath announced",
     f"{rp(1,20,18,23)} verdict: without excuse",
     f"{rp(1,23,0,4)} [WARRANT-close:near] the exchange that ends the human act",
     f"{rp(1,24,0,6)} [WARRANT-close:far] inferential conjunction; God becomes the actor"],
    f"Keep 1:18-32 as one indictment row, since the whole passage is in the third person plural about the same people and the charge of 1:18 is not complete until the list of 1:29-31. Not taken (INFERRED): the passage has two faces, what people did (1:18-23) and what God did in answer (1:24-32), and the second is marked at its start by the conjunction and at each stage by the repeated handing-over verb ({M_pared} times, MEASURED); the cut follows that device, and a fifteen-verse row would bury it.",
    f"Revelation verb repeated from 1:17; wordplay of knowing and not knowing God in 1:19-21; verdict term at 1:20 that returns at 2:1; fourfold image list at 1:23 (EXTRACTED). SBLGNT disclosure at the quoted far-close verse: {sb(1,24,0,2)} carries a sign on the conjunction and does not have the second particle of RP's {rp(1,24,0,3)}. The sign at 1:19 marks a word-order site outside every quotation in this row.")

# ---------------- 5: God gave them up, three times ----------------
row(((1, 24), (1, 32)), "P03 (Wrath on all)", "argument_step", "Indictment: threefold handing-over, with a blessing formula and a vice list", "medium",
    f"Onset near: {rp(1,24,0,6)}, inferential conjunction with God now the acting subject (EXTRACTED); onset seam grade B, strengthened by the device that follows. Onset far: 1:23 ended the account of the exchange with a full stop (EXTRACTED). "
    f"Inside: the handing-over verb organises the row, standing {M_pared} times (MEASURED, W1_build.py): at the onset, at {rp(1,26,0,6)} and at {rp(1,28,9,13)} (EXTRACTED). The first stage ends on a blessing with its response, {rp(1,25,18,25)} (EXTRACTED), which closes a stage and not the unit (INFERRED: the second stage opens by pointing back to it). The third stage carries the vice list of 1:29-31. "
    f"Close near: the row ends on the climax of the charge, {rp(1,32,14,23)}, with a full stop (EXTRACTED). "
    f"Close far: {rp(2,1,0,8)} turns from the third person plural to a second person singular addressed with a vocative (EXTRACTED). Close seam grade A: vocative and change of person (INFERRED).",
    ["web:Rom.1.24-Rom.1.32 God gave them up: impurity, passions, a debased mind",
     f"{rp(1,24,0,6)} [WARRANT-onset:near] first handing-over",
     f"{rp(1,26,0,6)} second handing-over",
     f"{rp(1,28,9,13)} third handing-over",
     f"{rp(1,25,18,25)} blessing and response ending the first stage",
     f"{rp(1,32,14,23)} [WARRANT-close:near] climax of the charge",
     f"{rp(2,1,0,8)} [WARRANT-close:far] vocative, second person singular"],
    f"Cut after the blessing and its response at 1:25, giving 1:18-25 and 1:26-32; a blessing with that response is a closing device elsewhere in the letter (9:5, 11:36), and the strategy lists 1:25 in its census of such closes. Not taken (INFERRED): the response at 1:25 ends a relative clause that hangs on the first handing-over, and the cut would put the first of the three handing-over statements in one row and the other two in the next ({fmt(M_pared_v)}, MEASURED), dividing the passage's own organising device. Cutting each stage into a row (1:24-25, 1:26-27, 1:28-32) keeps the device but makes three rows of one literary figure. Confidence is medium because the 1:25 close is a real device.",
    f"Threefold handing-over verb; exchange verb at 1:25 and 1:26 answering the simple verb at 1:23; blessing with response at 1:25; vice list in three groups at 1:29-31; recognition-and-approval climax at 1:32 whose phrase for those who practise such things returns at 2:2-3 (EXTRACTED). SBLGNT disclosure at the quoted onset: {sb(1,24,0,2)} carries a sign on the conjunction and lacks the second particle of RP's {rp(1,24,0,3)}. The vice list is shorter in SBLGNT at the sign verses 1:29 and 1:31 (EXTRACTED from the two staged texts); no word of the list is quoted in a warrant.")

# ---------------- 6: you who judge ----------------
row(((2, 1), (2, 11)), "P03 (Wrath on all)", "diatribe_exchange", "Diatribe address to one who judges; judgment according to works for Jew and Greek", "medium",
    f"Onset near: {rp(2,1,0,8)}, an inferential conjunction, the verdict term of 1:20 now in the singular, and a vocative to an imagined hearer (EXTRACTED); onset seam grade A. Onset far: 1:32 closed the third-person indictment with a full stop (EXTRACTED). "
    f"Inside: the vocative returns at {rp(2,3,3,7)}, with {M_q_2_3} questions put to the hearer in 2:3-4 (MEASURED, W1_build.py); 2:5 runs on into the relative clause {rp(2,6,0,6)}, and 2:7-10 sets out the two outcomes in mirrored order, each ending on the same formula in its own case, {rp(2,9,11,16)} and {rp(2,10,11,16)} (EXTRACTED). "
    f"Close near: the short ground {rp(2,11,0,7)} ends the row with a full stop (EXTRACTED); it gathers the Jew-and-Greek pair into one maxim (INFERRED). "
    f"Close far: {rp(2,12,0,7)} opens with a correlative pair and brings in the vocabulary of law, which has not stood in the letter before: words on that stem number {M_nom_before} in 1:1-2:11 and {M_nom_unit} in 2:12-16 (MEASURED). Close seam grade B: new criterion and new vocabulary, though the particle links forward (INFERRED).",
    ["web:Rom.2.1-Rom.2.11 the judge condemned; repayment by works; no partiality",
     f"{rp(2,1,0,8)} [WARRANT-onset:near] vocative and second person singular",
     f"{rp(2,6,0,6)} relative clause binding 2:5 to 2:6",
     f"{rp(2,11,0,7)} [WARRANT-close:near] closing maxim",
     f"{rp(2,12,0,7)} [WARRANT-close:far] law vocabulary enters"],
    f"Cut at 2:5/2:6, giving the address to the judge (2:1-5) and the principle of repayment by works (2:6-11), since the second person stops at 2:5 and 2:6-11 is a balanced figure with its own maxim. Not taken (EXTRACTED): 2:6 is a relative clause, {rp(2,6,0,2)}, whose antecedent is the last word of 2:5, RP prints a comma there, and the WEB verse 2:5 ends in a comma; the cut would fall inside a sentence in the Greek and in the face translation.",
    f"Vocative twice (2:1, 2:3); verdict term shared with 1:20; phrase for those who practise such things at 2:2-3 picked up from 1:32; mirrored outcomes in 2:7-10; Jew-first formula from 1:16 twice; day of wrath at 2:5, answered by the day of judgment at 2:16 (EXTRACTED). The spelling of the noun in the closing maxim differs: {sb(2,11,3,4)} against {rp(2,11,3,4)}, orthography only. No quotation in this row touches the signs at 2:5 or 2:8.")

# ---------------- 7: law and judgment ----------------
row(((2, 12), (2, 16)), "P03 (Wrath on all)", "argument_step", "Argument: judgment with and without the law; doers, not hearers; the day of judgment", "medium",
    f"Onset near: {rp(2,12,0,7)}, a correlative pair dividing sinners by whether they have the law (EXTRACTED). The law stem stands {M_nom_unit} times in these five verses and {M_nom_before} times in everything before them (MEASURED, W1_build.py); onset seam grade B, new criterion and vocabulary. Onset far: 2:11 closed the preceding step on its maxim about partiality (EXTRACTED). "
    f"Inside: 2:13 grounds the pair, and {rp(2,14,0,3)} begins the case of nations that do what the law requires, running through 2:15 (EXTRACTED). The WEB face brackets 2:14-15 and leaves 2:13 without end punctuation, so 2:13-16 must stay in one row (EXTRACTED from Rom_web.txt). "
    f"Close near: the row ends on the day of judgment and two closing prepositional phrases, {rp(2,16,0,6)} followed by {rp(2,16,10,17)}, with a full stop (EXTRACTED). "
    f"Close far: {rp(2,17,0,4)} names the hearer by people for the first time (EXTRACTED). Close seam grade A on the far face (named addressee, second person singular), grade B on the near face.",
    ["web:Rom.2.12-Rom.2.16 with and without law; doers justified; conscience; the day",
     f"{rp(2,12,0,7)} [WARRANT-onset:near] correlative pair, law vocabulary enters",
     f"{rp(2,14,0,3)} the nations case, 2:14-15",
     f"{rp(2,16,0,6)} [WARRANT-close:near] day of judgment",
     f"{rp(2,16,10,17)} [WARRANT-close:near] closing prepositional phrases",
     f"{rp(2,17,0,4)} [WARRANT-close:far] hearer named as a Jew"],
    f"Keep 2:1-16 as one row: 2:12 begins with a grounding particle, the theme of impartial judgment by deeds runs through both halves, and the day at {rp(2,5,11,14)} is answered by {rp(2,16,0,2)} (EXTRACTED), which could be read as a frame round the whole. Not taken (INFERRED): 2:11 is a maxim that closes the Jew-and-Greek pair, the address to the one who judges has ended at 2:5, and 2:12 starts a different question, how the law bears on judgment, with vocabulary absent until then ({M_nom_before} before, {M_nom_unit} within, MEASURED). The frame is a good reason to keep the two rows under one parent, which they are.",
    f"Correlative pair at 2:12; hearer-and-doer antithesis at 2:13; conscience as co-witness at 2:15; day of judgment at 2:16 (EXTRACTED). SBLGNT disclosures at quoted verses: {sb(2,16,0,4)} has a sign pair round the two time words and a sign on the verb, whose accent there differs from RP; {sb(2,16,14,17)} gives the two names in the other order inside a sign pair; at the far-close verse {sb(2,17,0,4)} has a conditional particle and a connective inside a sign pair where RP has the single word that begins {rp(2,17,0,2)}. The seams do not depend on these readings. The signs at 2:13 and 2:14 stand outside every quotation in this row.")

# ---------------- 8: you who are called a Jew ----------------
row(((2, 17), (2, 24)), "P03 (Wrath on all)", "diatribe_exchange", "Diatribe address to the Jewish teacher: privileges listed, then questions, closed by a citation", "high",
    f"Onset near: {rp(2,17,0,4)}, an emphatic second person pronoun and the name of the people (EXTRACTED); onset seam grade A. Onset far: 2:16 closed on the day of judgment with a full stop (EXTRACTED). "
    f"Inside: 2:17-20 lists the hearer's claims, among them {rp(2,17,8,12)}; {rp(2,21,0,7)} turns the list into questions, {M_q_2_21} question marks in 2:21-23 (MEASURED, W1_build.py), the last of them returning to the boast, {rp(2,23,0,4)} (EXTRACTED). "
    f"Close near: the charge is sealed with scripture, {rp(2,24,0,4)} and the formula placed last, {rp(2,24,11,13)}, with a full stop (EXTRACTED). "
    f"Close far: {rp(2,25,0,4)} brings in circumcision, a word-stem that stands {M_perit_before} times in 1:1-2:24 and {M_perit_unit} times in 2:25-29 (MEASURED). Close seam grade B+: citation formula on the near face, new topic word on the far face (INFERRED).",
    ["web:Rom.2.17-Rom.2.24 the teacher who does not teach himself; the name blasphemed",
     f"{rp(2,17,0,4)} [WARRANT-onset:near] hearer named",
     f"{rp(2,21,0,7)} list turns to questions",
     f"{rp(2,24,11,13)} [WARRANT-close:near] citation formula placed last",
     f"{rp(2,25,0,4)} [WARRANT-close:far] circumcision introduced"],
    f"Keep 2:17-29 as one address to the same hearer, since the second person singular continues through 2:27 and 2:25 begins with a grounding particle. Not taken (INFERRED): the citation with its formula at 2:24 closes the charge about teaching and doing, and 2:25 takes up a different ground of confidence, circumcision, whose word-stem first stands there ({M_perit_before} earlier, MEASURED); 3:1 then asks about the Jew and about circumcision as two things (EXTRACTED), which matches the two rows.",
    f"List of five claims and four roles in 2:17-20; run of questions in 2:21-23; boast word at 2:17 and 2:23; citation with the formula after it at 2:24 (EXTRACTED). SBLGNT disclosure at the quoted onset: {sb(2,17,0,4)} has a conditional particle and a connective inside a sign pair where RP has the single word that begins {rp(2,17,0,2)}; on the SBLGNT reading 2:17-20 is a condition with no expressed conclusion before the questions (INFERRED), and the row's limits are the same on either reading.")

# ---------------- 9: circumcision of the heart ----------------
row(((2, 25), (2, 29)), "P03 (Wrath on all)", "argument_step", "Argument: circumcision and law-keeping; the Jew in secret", "high",
    f"Onset near: {rp(2,25,0,4)}, the first appearance of the circumcision stem in the letter ({M_perit_before} times before 2:25, {M_perit_unit} times in 2:25-29, MEASURED, W1_build.py); onset seam grade B+. Onset far: 2:24 closed the preceding charge on a citation formula (EXTRACTED). "
    f"Inside: the reversal {rp(2,25,12,17)} is argued through two questions in 2:26-27 and grounded in the definition that starts {rp(2,28,0,8)} (EXTRACTED). "
    f"Close near: the definition ends on the antithesis of praise, {rp(2,29,13,23)}, with a full stop (EXTRACTED). "
    f"Close far: {rp(3,1,0,6)} opens a run of objections with an inferential question, and its second half, {rp(3,1,7,12)}, takes up the profit verb of 2:25 as a noun (EXTRACTED). Close seam grade A: the question form begins there, and 3:1-8 carries {M_q_3_1} question marks against none in 2:28-29 (MEASURED).",
    ["web:Rom.2.25-Rom.2.29 circumcision become uncircumcision; the inward Jew",
     f"{rp(2,25,0,4)} [WARRANT-onset:near] circumcision introduced",
     f"{rp(2,28,0,8)} definition by negation",
     f"{rp(2,29,13,23)} [WARRANT-close:near] closing antithesis",
     f"{rp(3,1,0,6)} [WARRANT-close:far] objection question"],
    "Cut at 2:27/2:28, giving the second-person argument (2:25-27) and the third-person definition of the true Jew (2:28-29), which could stand alone as a saying. Not taken (EXTRACTED for the particle, INFERRED for its force): 2:28 begins with a grounding particle and supplies the reason the uncircumcised law-keeper can judge the hearer in 2:27, so the definition is the warrant of the argument and not a new step; the pair of terms for letter and for what is hidden or open runs across both halves.",
    f"Reversal of the two status words at 2:25-26; letter against spirit at 2:27 and 2:29; open against hidden at 2:28-29, the hidden things echoing 2:16 (EXTRACTED). The sign at 2:26 marks a negative particle outside every quotation in this row.")

# ---------------- 10: objections ----------------
row(((3, 1), (3, 8)), "P03 (Wrath on all)", "diatribe_exchange", "Diatribe: objections and answers on Israel's advantage, God's faithfulness and God's justice", "high",
    f"Onset near: {rp(3,1,0,6)}, an inferential question drawn from 2:25-29 (EXTRACTED); onset seam grade A, the question form. Onset far: 2:29 closed the definition with a full stop (EXTRACTED). "
    f"Inside: the answer {rp(3,2,0,4)} is followed by question after question, {M_q_3_1} question marks in the eight verses (MEASURED, W1_build.py), and by the strong denial twice, {rp(3,4,0,2)} and {rp(3,6,0,2)} (EXTRACTED); these are two of the three places it stands in 1:1-4:25 ({fmt(M_megen)}, MEASURED). The objections hang together: the terms of 3:4, {rp(3,4,4,11)}, return in the objection {rp(3,7,2,10)} (EXTRACTED). "
    f"Close near: the last objection is dismissed with a verdict, {rp(3,8,18,23)}, and a full stop (EXTRACTED). "
    f"Close far: {rp(3,9,0,5)} draws the conclusion with a fresh inferential question and moves to the charge that all are under sin, backed by scripture (EXTRACTED). Close seam grade B+: both faces are questions in the same style, and the cut rests on the verdict before it and on the summary charge after it (INFERRED).",
    ["web:Rom.3.1-Rom.3.8 what advantage; God true though all lie; is God unjust",
     f"{rp(3,1,0,6)} [WARRANT-onset:near] objection question",
     f"{rp(3,4,0,2)} strong denial",
     f"{rp(3,6,0,2)} strong denial",
     f"{rp(3,8,18,23)} [WARRANT-close:near] verdict on the slanderers",
     f"{rp(3,9,0,5)} [WARRANT-close:far] concluding question"],
    f"Cut at 3:4/3:5, giving two exchanges: Israel's advantage and God's faithfulness (3:1-4), then God's justice (3:5-8); each has its question, its strong denial and its ground, and 3:4 ends on a citation. Not taken (INFERRED): the objection of 3:5 is built from the answer of 3:4, and 3:7 repeats the truth-and-lie pair of 3:4 ({rp(3,4,4,11)}; {rp(3,7,2,10)}, EXTRACTED), so the second exchange cannot be read without the first; the eight verses are one chain of objection and reply.",
    f"Strong denial after a question at 3:4 and 3:6; citation with its formula at 3:4; aside on speaking in a human way at 3:5; reported slander at 3:8 (EXTRACTED). No quotation in this row falls on a sign: the signs at 3:4 stand on the citation formula and on a verb inside the citation, the signs at 3:2 and 3:7 on connectives, and the quotations from those verses lie elsewhere in them.")

# ---------------- 11: all under sin, the catena ----------------
row(((3, 9), (3, 20)), "P03 (Wrath on all)", "scriptural_catena", "Summary charge, chain of scriptural citations, and conclusion on the law", "high",
    f"Onset near: {rp(3,9,0,5)}, question, question and denial, followed by the summary of the whole indictment, {rp(3,9,5,15)} (EXTRACTED); onset seam grade B+. Onset far: 3:8 ended the objections on a verdict (EXTRACTED). "
    f"Inside: RP prints a comma at the end of 3:9 and the citation formula follows at once, {rp(3,10,0,8)}, so the charge and the chain are one sentence in the Greek (EXTRACTED). The chain runs to {rp(3,18,0,3)} and is held together by the phrase for there-is-not, which stands {M_ouk} times in 3:10-18 (MEASURED, W1_build.py). {rp(3,19,0,3)} then applies what the law says, with the purpose clause {rp(3,19,12,16)} (EXTRACTED). "
    f"Close near: the row ends on the maxim {rp(3,20,10,15)}, with a full stop (EXTRACTED). "
    f"Close far: {rp(3,21,0,7)}, a temporal-logical contrast and the return of the thesis term of 1:17 (EXTRACTED). Close seam grade A: the strongest turn in this part of the letter (INFERRED).",
    ["web:Rom.3.9-Rom.3.20 all under sin; none righteous; every mouth stopped",
     f"{rp(3,9,5,15)} [WARRANT-onset:near] summary charge",
     f"{rp(3,10,0,8)} citation formula opening the chain",
     f"{rp(3,18,0,3)} last member of the chain",
     f"{rp(3,19,0,3)} application of the chain",
     f"{rp(3,20,10,15)} [WARRANT-close:near] closing maxim",
     f"{rp(3,21,0,7)} [WARRANT-close:far] contrast formula"],
    f"Give the chain its own row, 3:10-18, with 3:9 joined to the objections before it and 3:19-20 standing as a conclusion; the chain is a distinct literary form and 3:9 continues the question style of 3:1-8. Not taken (EXTRACTED): the citation formula at 3:10 depends on the charge of 3:9, which RP ends with a comma, and 3:19 speaks of what the law says, which is the chain just cited; the universal words of 3:19, every mouth and the whole world, complete the charge of 3:9. Charge, proof and application are one move, and the chain stays whole inside it.",
    f"Citation chain 3:10-18 kept whole, with its repeated there-is-not phrase and its run through throat, tongue, lips, mouth, feet and eyes; knowledge formula at 3:19; maxim on law and knowledge of sin at 3:20 (EXTRACTED). WEB ends 3:9 with a full stop where RP has a comma; the row follows the Greek and the difference is harmless because both verses are inside the row (EXTRACTED). The signs at 3:11 and 3:12 stand on words that no quotation in this row touches.")

# ---------------- 12: but now ----------------
row(((3, 21), (3, 26)), "P04 (Righteousness of God through faith)", "thesis", "Thesis restated and unfolded: righteousness of God apart from law, through faith, in Christ's death", "high",
    f"Onset near: {rp(3,21,0,7)}, a contrast formula placed first and the thesis term of 1:17 as subject of a perfect verb, with the witness of scripture added, {rp(3,21,7,14)} (EXTRACTED); onset seam grade A. Onset far: 3:20 closed the indictment on its maxim about law (EXTRACTED). "
    f"Inside: RP prints no full stop from 3:21 to the end of 3:25 ({M_s_3_21} counted) and no question mark in 3:21-26 ({M_q_3_21} counted) (MEASURED, W1_build.py), so the six verses are one period in the primary witness; within it {rp(3,22,14,18)} gathers the indictment into a ground. "
    f"Close near: the period ends on its purpose clause, {rp(3,26,14,25)}, with a full stop (EXTRACTED). "
    f"Close far: {rp(3,27,0,5)} changes to short question and answer; 3:27-31 has {M_q_3_27} question marks (MEASURED). Close seam grade A: change of form from a single period to dialogue (INFERRED).",
    ["web:Rom.3.21-Rom.3.26 righteousness of God manifested; justified freely; just and justifier",
     f"{rp(3,21,0,7)} [WARRANT-onset:near] contrast formula, thesis term returns",
     f"{rp(3,22,14,18)} no distinction",
     f"{rp(3,26,14,25)} [WARRANT-close:near] purpose clause ending the period",
     f"{rp(3,27,0,5)} [WARRANT-close:far] question-and-answer form begins"],
    f"Keep 3:21-31 as one row, as the strategy's outline groups it: 3:27 draws its inference from the period before it, and faith and law run through both. Not taken (INFERRED): 3:21-26 is one unbroken period ({M_s_3_21} full stops before its end, MEASURED) and 3:27-31 is dialogue with {M_q_3_27} question marks (MEASURED); the forms differ, each has a marked start and a marked end, and the second row's questions are about consequences of the first, not part of its statement.",
    f"Contrast formula at 3:21; law-and-prophets witness at 3:21; no-distinction ground at 3:22-23; twofold demonstration phrase at 3:25 and 3:26; closing word-play on just and justifying at 3:26 (EXTRACTED). The signs at 3:22, 3:25 and 3:26 mark sites where SBLGNT is shorter or adds an article (EXTRACTED from the two staged texts); the quotations in this row lie outside them and are contiguous in SBLGNT.")

# ---------------- 13: boasting excluded ----------------
row(((3, 27), (3, 31)), "P04 (Righteousness of God through faith)", "diatribe_exchange", "Diatribe: consequences drawn by question and answer (boasting, one God, the law)", "medium",
    f"Onset near: {rp(3,27,0,5)}, an inferential question answered in one word (EXTRACTED); onset seam grade A, change of form. Onset far: the period of 3:21-26 ended on its purpose clause (EXTRACTED). "
    f"Inside: {M_q_3_27} question marks in five verses (MEASURED, W1_build.py); the statement at 3:28 ends on the phrase {rp(3,28,5,8)}, and the next question, {rp(3,29,0,5)}, is answered from the oneness of God (EXTRACTED). "
    f"Close near: the last question receives the strong denial and a counter-claim, {rp(3,31,6,11)}, with a full stop (EXTRACTED); it is the third of three places the denial stands in 1:1-4:25 ({fmt(M_megen)}, MEASURED). "
    f"Close far: {rp(4,1,0,3)} is a fresh question formula, and it brings in a named figure on whom everything to 4:22 turns (EXTRACTED). Close seam grade B: two inferential questions stand on either side, and the cut rests on the denial-and-answer that closes one and on the new figure that opens the other (INFERRED).",
    ["web:Rom.3.27-Rom.3.31 boasting excluded; God of Jews and nations; law upheld",
     f"{rp(3,27,0,5)} [WARRANT-onset:near] question-and-answer form begins",
     f"{rp(3,29,0,5)} question on the one God",
     f"{rp(3,31,6,11)} [WARRANT-close:near] strong denial and counter-claim",
     f"{rp(4,1,0,3)} [WARRANT-close:far] new question formula introducing Abraham"],
    "Read 3:31 as the heading of chapter 4, so that the row ends at 3:30 and the Abraham argument begins with the question about nullifying the law; on that reading chapter 4 is the proof that faith upholds the law, by the law's own account of Abraham. Not taken (INFERRED): 3:31 is the third inferential question of the series that began at 3:27 and is answered on the spot, as 3:27 and 3:29 are; a question with its denial and counter-claim is a complete exchange, and 4:1 opens with its own, fuller question formula (EXTRACTED). The link forward is real and is recorded as a hinge; confidence is medium for that reason.",
    f"Question and one-word answer at 3:27; reckoning verb in the first person plural at 3:28; one-God ground at 3:30; strong denial at 3:31 (EXTRACTED). SBLGNT disclosure at the quoted close: {sb(3,31,8,11)} carries a sign on the last verb, a different form of the verb RP has in {rp(3,31,9,11)}. At 3:28 SBLGNT has a different connective and word order inside signs (EXTRACTED); the phrase quoted from that verse lies outside them. The signs at 3:29 and 3:30 stand on words outside every quotation in this row.")

# ---------------- 14: Abraham and David ----------------
row(((4, 1), (4, 8)), "P04 (Righteousness of God through faith)", "example", "Scriptural proof from Abraham (Genesis) and David (Psalm): faith reckoned as righteousness apart from works", "high",
    f"Onset near: {rp(4,1,0,10)}, the question formula with a named patriarch (EXTRACTED); onset seam grade B+ (formula, new figure). Onset far: 3:31 closed the preceding dialogue on its denial and counter-claim (EXTRACTED). "
    f"Inside: scripture is asked and answers, {rp(4,3,0,5)} with {rp(4,3,10,15)}; the reckoning verb of that citation then carries the argument, standing {M_log['4:1-8']} times in 4:1-8 (MEASURED, W1_build.py). A second witness is joined by a comparative connective, {rp(4,6,0,4)}, and his words follow in 4:7-8 (EXTRACTED). "
    f"Close near: the row ends with the end of the psalm citation, {rp(4,8,3,8)}, and a full stop (EXTRACTED). "
    f"Close far: {rp(4,9,0,4)} asks a new question about the blessing just cited: on whom does it fall (EXTRACTED). The circumcision and uncircumcision stems stand {M_pa_1_8} times in 4:1-8 and {M_pa_9_12} times in 4:9-12 (MEASURED). Close seam grade B: end of citation on the near face, inferential question and new term-pair on the far face (INFERRED).",
    ["web:Rom.4.1-Rom.4.8 Abraham believed; wages and gift; David's blessing",
     f"{rp(4,1,0,10)} [WARRANT-onset:near] question formula naming Abraham",
     f"{rp(4,3,0,5)} scripture asked",
     f"{rp(4,6,0,4)} second witness joined",
     f"{rp(4,8,3,8)} [WARRANT-close:near] end of the psalm citation",
     f"{rp(4,9,0,4)} [WARRANT-close:far] question about the scope of the blessing"],
    f"Cut at 4:5/4:6, giving Abraham (4:1-5) and David (4:6-8) a row each, since each has its own scripture. Not taken (EXTRACTED for the words, INFERRED for the weight): 4:6 begins with a comparative connective, {rp(4,6,0,2)}, that makes David a confirmation of what was just said about Abraham, its relative clause repeats the reckoning verb of 4:3-5 and the works word of 4:2, and the WEB verse 4:6 ends on a colon leading into the citation; the psalm is the second witness to one point.",
    f"Question formula at 4:1; scripture-says question at 4:3; Genesis citation whose reckoning verb becomes the key word of the chapter ({M_log['4:1-8']}, {M_log['4:9-12']}, {M_log['4:13-22']} and {M_log['4:23-25']} times in the four rows of chapter 4, MEASURED); wages-and-gift contrast at 4:4-5; double blessing from the psalm at 4:7-8 (EXTRACTED). SBLGNT disclosure at the quoted onset: {sb(4,1,0,10)} has the infinitive earlier, a different word for the ancestor, and three signs; RP's order is {rp(4,1,3,8)}. The seam does not depend on it. The quotation from 4:8 lies after that verse's sign; the sign at 4:2 stands outside every quotation.")

# ---------------- 15: before circumcision ----------------
row(((4, 9), (4, 12)), "P04 (Righteousness of God through faith)", "argument_step", "Argument from sequence: Abraham reckoned righteous before circumcision; father of both groups", "high",
    f"Onset near: {rp(4,9,0,4)}, an inferential question pointing back to the blessing with a demonstrative (EXTRACTED); onset seam grade B. Onset far: the psalm citation ended at 4:8 (EXTRACTED). "
    f"Inside: the question is sharpened, {rp(4,10,0,3)}, and answered, {rp(4,10,9,15)}; {M_q_4_9} question marks stand in 4:9-10 (MEASURED, W1_build.py). The two status stems, circumcision and uncircumcision, stand {M_pa_9_12} times in these four verses, {M_pa_1_8} times in 4:1-8 and {M_pa_13_25} times in 4:13-25 (MEASURED), which marks the row off on both sides. "
    f"Close near: the row ends by naming the patriarch as father of both groups, closing on {rp(4,12,20,24)} with a full stop (EXTRACTED). "
    f"Close far: {rp(4,13,0,6)} brings a new pair, law and promise; the promise noun stands first in the letter at 4:13 (its verses in 1:1-4:25: {fmt(M_epag_v)}, MEASURED). Close seam grade B: vocabulary change on both faces, with a grounding particle crossing the seam (INFERRED).",
    ["web:Rom.4.9-Rom.4.12 reckoned in uncircumcision; sign and seal; father of all who believe",
     f"{rp(4,9,0,4)} [WARRANT-onset:near] question on the scope of the blessing",
     f"{rp(4,10,9,15)} the answer from sequence",
     f"{rp(4,12,20,24)} [WARRANT-close:near] the father named, end of the period",
     f"{rp(4,13,0,6)} [WARRANT-close:far] promise and law introduced"],
    f"Keep 4:1-12 as one row, since 4:9 asks about the blessing cited in 4:7-8 and repeats the Genesis citation of 4:3. Not taken (INFERRED): 4:9 raises a different question, when and for whom, and argues it with a term-pair that 4:1-8 does not use ({M_pa_1_8} against {M_pa_9_12}, MEASURED); the first row settles how Abraham was counted righteous, this one settles who may claim him.",
    f"Demonstrative back-reference at 4:9; question, alternative and answer at 4:10; sign-and-seal pair at 4:11; twofold fatherhood at 4:11-12 (EXTRACTED). The signs at 4:9, 4:11 and 4:12 mark a connective, a particle and a word-order site (EXTRACTED from the two staged texts); the quotations from 4:9 and 4:12 lie outside them and are contiguous in SBLGNT.")

# ---------------- 16: promise and faith ----------------
row(((4, 13), (4, 22)), "P04 (Righteousness of God through faith)", "argument_step", "Argument: the promise comes through faith, not law; description of Abraham's faith; Genesis citation resumed", "medium",
    f"Onset near: {rp(4,13,0,6)}, a negated thesis placed first that brings in promise and law (EXTRACTED); the promise noun stands in 1:1-4:25 only at {fmt(M_epag_v)} (MEASURED, W1_build.py), all inside this row. Onset seam grade B. Onset far: 4:12 closed the fatherhood statement with the patriarch's name and a full stop (EXTRACTED). "
    f"Inside: {rp(4,16,0,4)} draws the consequence and runs without a full stop into the citation {rp(4,17,0,8)} and on to the God in whom he trusted, {rp(4,17,8,12)}; the next sentence begins with a relative pronoun whose antecedent is the patriarch, {rp(4,18,0,6)}, and repeats the cited phrase, {rp(4,18,10,13)} (EXTRACTED). The description of his faith in 4:18-21 therefore grows out of the sentence before it (INFERRED). "
    f"Close near: {rp(4,22,0,6)}, an inferential conjunction and the return of the Genesis citation from 4:3, with a full stop (EXTRACTED); the citation frames the Abraham argument (INFERRED). "
    f"Close far: {rp(4,23,0,6)} turns from the story to why it was written. Close seam grade B+: a citation resumed on the near face, a writing formula on the far face (INFERRED).",
    ["web:Rom.4.13-Rom.4.22 promise through faith; father of many nations; hope against hope",
     f"{rp(4,13,0,6)} [WARRANT-onset:near] promise and law introduced",
     f"{rp(4,16,0,4)} consequence drawn",
     f"{rp(4,17,8,12)} the God he trusted, hinge to the description",
     f"{rp(4,18,0,6)} relative pronoun continuing from 4:16-17",
     f"{rp(4,22,0,6)} [WARRANT-close:near] Genesis citation resumed",
     f"{rp(4,23,0,6)} [WARRANT-close:far] writing formula"],
    f"Cut at 4:17/4:18, giving the promise-and-law argument (4:13-17) and the portrait of Abraham's faith (4:18-22); the subject matter does change, RP prints a full stop after 4:17 and the WEB starts a sentence at 4:18. Not taken (EXTRACTED for the words, INFERRED for the weight): 4:18 begins with a relative pronoun, {rp(4,18,0,1)}, that depends on the patriarch named in 4:16; the second half of 4:17 has already begun to describe his faith and its object; and the cited phrase about many nations stands on both sides of the proposed cut ({rp(4,17,3,6)}; {rp(4,18,10,13)}). The cut would fall inside a relative chain. This is the seam decision in the part held with least confidence: a reader who weighs topic over syntax would cut here.",
    f"Negated thesis at 4:13; maxim on law and transgression at 4:15; citation formula at 4:17 and a second citation at 4:18; hope word-play at 4:18; deadness of body and womb at 4:19 answering the God who gives life to the dead at 4:17; Genesis citation resumed at 4:22 (EXTRACTED). SBLGNT disclosures: at the quoted close {sb(4,22,0,5)} carries a sign on the conjunction and does not have the particle that follows it in RP's {rp(4,22,0,3)}; at the unquoted verse 4:19 the two texts differ on a negative, {rp(4,19,5,7)} against {sb(4,19,3,6)}, which reverses the surface sense of the clause and touches no seam. SBLGNT prints a raised point, not a full stop, at the end of 4:17 and a lower-case relative at 4:18 (EXTRACTED), recorded here and not used as a ground. The signs at 4:13 and 4:15 stand outside every quotation.")

# ---------------- 17: written for us ----------------
row(((4, 23), (4, 25)), "P04 (Righteousness of God through faith)", "argument_step", "Application of the Abraham citation to the readers, ending in a two-line confession", "medium",
    f"Onset near: {rp(4,23,0,6)}, a statement about why the scripture was written, moving from the patriarch to the readers with {rp(4,24,0,4)} (EXTRACTED); the first person plural pronoun stands {M_hem_23} times in 4:23-25 and {M_hem_17} times in 4:17-22 (MEASURED, W1_build.py). Onset seam grade B+. Onset far: 4:22 closed the story on the resumed Genesis citation (EXTRACTED). "
    f"Close near: the row and the Abraham argument end on a balanced pair of clauses about Jesus, {rp(4,25,0,12)}, with a full stop (EXTRACTED); the pair has the shape of a confession (INFERRED). "
    f"Close far: {rp(5,1,0,4)}, in the next writer's part, opens with a participle that sums up the argument and an inferential particle, and turns to peace and hope (EXTRACTED). Close seam grade A-: confession on the near face, summary participle with inference on the far face; this is also the parent seam P04/P05 (INFERRED).",
    ["web:Rom.4.23-Rom.4.25 written for our sake; delivered up and raised",
     f"{rp(4,23,0,6)} [WARRANT-onset:near] writing formula",
     f"{rp(4,24,0,4)} turn to the readers",
     f"{rp(4,25,0,12)} [WARRANT-close:near] two-clause confession",
     f"{rp(5,1,0,4)} [WARRANT-close:far] summary participle and inference"],
    f"Join 4:23-25 to the row before it as 4:13-25, since 4:23 continues with a light connective and repeats the reckoning words of 4:22, and three verses make a small row. Not taken (INFERRED): length is not a ground; the writing formula changes what is being done, from telling Abraham's story to applying its text, the person changes to the first plural ({M_hem_23} pronouns against {M_hem_17}, MEASURED), and the row has its own marked close in the confession of 4:25. Confidence is medium because the connective at 4:23 is light and the reckoning words cross the seam.",
    f"Not-only-but-also construction across 4:23-24; reckoning verb {M_log['4:23-25']} times (MEASURED); the one who raised Jesus at 4:24 answering the God who gives life to the dead at 4:17; two parallel clauses with the same preposition at 4:25 (EXTRACTED). SBLGNT has the same words at 4:23-25 apart from punctuation and the form of the apostrophe (EXTRACTED).")

# ---------------- gates ----------------
keys = [k for k in sorted(WEB) if (1, 1) <= k <= (4, 25)]
cov = []
for r in ROWS:
    a, b = [tuple(int(x) for x in s.split(".")[1:]) for s in r["span"].split("-")]
    cov += [k for k in sorted(WEB) if a <= k <= b]
assert cov == keys, "spans do not tile Rom 1:1-4:25 exactly once in order"
for r in ROWS:
    b = tuple(int(x) for x in r["span"].split("-")[1].split(".")[1:])
    t = WEB[b].rstrip().rstrip("”’\")) ")
    if t[-1] not in ".?!":
        print("NON-TERMINAL WEB END", r["decision_id"], r["span"], repr(WEB[b][-30:]), "continuation=", r["continuation"])
        assert r["continuation"]
out = HERE / "W1.jsonl"
out.write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in ROWS), encoding="utf-8")
print(f"wrote {out} rows={len(ROWS)} tiles={len(cov)} verses")
print([r["span"] for r in ROWS])
