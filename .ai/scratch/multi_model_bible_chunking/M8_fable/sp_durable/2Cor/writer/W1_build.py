#!/usr/bin/env python3
"""Writer W1 build: 2 Corinthians 1:1-5:21 (T736). Every Greek word in a row is sliced from the staged
witness by word index (q = RP, s = SBLGNT); every count is computed here. Refuses to write on a failed assert."""
import json, re, sys, unicodedata, difflib
from pathlib import Path
HERE = Path(__file__).resolve().parent
SRC = HERE.parent
OUT = HERE / "W1.jsonl"

def load(name):
    d = {}
    for line in (SRC / f"2Cor_{name}.txt").read_text(encoding="utf-8").splitlines():
        ref, _, t = line.partition("\t"); _, c, v = ref.split("."); d[(int(c), int(v))] = t
    return d
RP, SBL, WEB = load("rp"), load("sbl"), load("web")
KEYS = sorted(RP)
SIGNS = "⸀⸁⸂⸃⸄⸅"
PUNCT = ",.;·:-·"

def key(r):
    c, v = r.split("."); return (int(c), int(v))
def norm(w):
    w = unicodedata.normalize("NFD", w)
    return "".join(ch for ch in w if ch.isalpha() and unicodedata.category(ch) not in ("Mn", "Lm")).lower().replace("ς", "σ")
def sl(wit, r, a, b):
    words = wit[key(r)].split()
    assert 0 <= a <= b < len(words), (r, a, b)
    text = " ".join(words[a:b + 1]).rstrip(PUNCT)
    assert text in wit[key(r)], (r, a, b)
    return text

USED = []
def q(r, a, b):
    USED.append((r, a, b)); return f"rp:2Cor.{r} {sl(RP, r, a, b)}"
def s(r, a, b):
    return f"sbl:2Cor.{r} {sl(SBL, r, a, b)}"

def rng(a, b):
    return [k for k in KEYS if key(a) <= k <= key(b)]
def hits(keys, a, b, mode="starts"):
    out = []
    for k in rng(a, b):
        for w in RP[k].split():
            n = norm(w)
            if any((mode == "starts" and n.startswith(x)) or (mode == "has" and x in n) or (mode == "eq" and n == x) for x in keys):
                out.append(k)
    return out
def cnt(keys, a, b, mode="starts"):
    return len(hits(keys, a, b, mode))
def vl(ks):
    seen = []
    for k in ks:
        if k not in seen: seen.append(k)
    return ", ".join(f"{c}:{v}" for c, v in seen) if seen else "none"
def second(word, a, b):
    return [k for k in rng(a, b) if len(RP[k].split()) > 1 and norm(RP[k].split()[1]) == word]
def stop(r):
    assert RP[key(r)].endswith("."), r
    return "with the RP full stop"

# ---- stems (search keys only, accent-stripped; never written into a row) ----
COMF = ("παρακαλ", "παρακλη"); AFFL = ("θλιψ", "θλιβ"); GRIEF = ("λυπ", "λελυπ"); SUFF = ("ικαν",)
GLORY = ("δοξ", "δεδοξ"); VEIL = ("καλυ",); DIAK = ("διακον",); RECON = ("καταλλα",); BOAST = ("καυχ",)
FORGIVE = ("χαρισ", "χαριζ", "κεχαρισ"); YOU = ("υμεισ", "υμων", "υμιν", "υμασ")

# ---- WEB paragraph starts ----
PARA = set(); ch = None; flag = False
for line in (SRC / "2Cor_web_paras.txt").read_text(encoding="utf-8").splitlines():
    m = re.match(r"=+ 2 CORINTHIANS (\d+)", line)
    if m: ch = int(m.group(1)); continue
    if line.strip() == "¶": flag = True; continue
    m = re.match(r"(\d+) ", line)
    if m and flag: PARA.add((ch, int(m.group(1)))); flag = False

def disclosure(r, a, b):
    """SBLGNT words standing where RP words a..b of verse r stand; None when identical and sign-free.
    Search order: the quoted words contiguous in the same SBLGNT verse; then in the next verse (verse
    division differs at 1:6/1:7); then a word alignment of the two verses."""
    k = key(r)
    if k not in SBL: return None
    rw = RP[k].split(); rn = [norm(w) for w in rw]; want = rn[a:b + 1]
    def contiguous(kk):
        sn = [norm(w) for w in SBL[kk].split()]
        for i in range(len(sn) - len(want) + 1):
            if sn[i:i + len(want)] == want: return i, i + len(want) - 1
        return None
    kk, hit = k, contiguous(k)
    if hit is None:
        nk = KEYS[KEYS.index(k) + 1] if KEYS.index(k) + 1 < len(KEYS) else None
        if nk in SBL and contiguous(nk): kk, hit = nk, contiguous(nk)
    sw = SBL[kk].split(); sn = [norm(w) for w in sw]
    if hit:
        lo, hi = hit
    else:
        mp = {}
        for blk in difflib.SequenceMatcher(None, rn, sn, autojunk=False).get_matching_blocks():
            for i in range(blk.size): mp[blk.a + i] = blk.b + i
        if a in mp: lo = mp[a]
        else:
            before = [i for i in mp if i < a]; lo = mp[max(before)] + 1 if before else 0
        if b in mp: hi = mp[b]
        else:
            after = [i for i in mp if i > b]; hi = mp[min(after)] - 1 if after else len(sw) - 1
        lo = min(lo, len(sw) - 1); hi = max(hi, lo)
    J = lambda: " ".join(sw[lo:hi + 1])
    while "⸃" in J().split("⸂")[0] and lo > 0: lo -= 1
    while J().count("⸂") > J().count("⸃") and hi < len(sw) - 1: hi += 1
    raw = J()
    if kk == k and sn[lo:hi + 1] == want and not any(ch in raw for ch in SIGNS):
        return None
    text = raw.rstrip(PUNCT)
    assert text in SBL[kk]
    c, v = kk
    return f"rp:2Cor.{r} {sl(RP, r, a, b)} against sbl:2Cor.{c}.{v} {text}"

ROWS = []
def emit(span, rationale, refs, rejected, lit, unit, parent, conf, devices, continuation=False):
    global USED
    a, b = span
    n = len(ROWS) + 1
    ks = rng(a, b)
    disc, seen = [], set()
    for u in USED:
        if u in seen: continue
        seen.add(u)
        d = disclosure(*u)
        if d: disc.append(d)
    USED = []
    notes = devices.strip()
    notes += " Counts in this row are by script (W1_build.py) over the staged RP text on word forms lower-cased with accents removed; stems are named in Latin letters."
    if disc:
        notes += (" SBLGNT disclosures, generated by collating the staged pair at every RP quotation in this row "
                  "(given wherever the SBLGNT words at that place differ once accents, case and punctuation are ignored, or carry a critical sign): "
                  + "; ".join(disc) + ".")
    else:
        notes += " No RP quotation in this row falls where the staged SBLGNT differs or carries a critical sign (MEASURED by the same collation)."
    sv = [k for k in ks if k in SBL and any(ch in SBL[k] for ch in SIGNS)]
    notes += (" Critical-sign verses of the staged SBLGNT inside the span, as bare locations (variant content beyond what the two staged texts show is UNAVAILABLE, no apparatus staged): "
              + (", ".join(f"2Cor.{c}.{v}" for c, v in sv) if sv else "none") + ".")
    inner = [k for k in ks[1:] if k in PARA]
    notes += (f" WEB paragraph starts inside the span after its first verse (MEASURED, 2Cor_web_paras.txt): {vl(inner)}; "
              f"the onset verse {'is' if ks[0] in PARA else 'is not'} a WEB paragraph start; no WEB paragraph mark is used as a warrant.")
    ROWS.append({
        "decision_id": f"W1-{n}", "book": "2Cor", "model_id": "M8_fable", "writer_part": "W1",
        "span": f"2Cor.{a}-2Cor.{b}", "boundary_rationale": rationale.strip(), "boundary_evidence_refs": refs,
        "strongest_rejected_alternative": rejected.strip(), "literature_type_guess": lit, "unit_type": unit,
        "parent_collection": parent, "confidence": conf, "device_notes": notes,
        "wj_or_red_letter_considered": False, "frontier_flag_considered": False, "non_authorizing": True,
        "language": "G", "continuation": continuation})

P1, P2, P3 = "P01 (Opening)", "P02 (Travel changes and the tearful letter)", "P03 (The apostolic ministry)"
W = lambda a, b: f"web:2Cor.{a}-2Cor.{b}"

# ================= W1-1  1:1-2 =================
emit(("1.1", "1.2"),
f"""Onset near: the letter begins with the sender formula {q('1.1',0,1)} and a co-sender, {q('1.1',7,10)}, followed by the addressees, {q('1.1',11,18)} (EXTRACTED); onset seam grade A, the letter opening. Inside: the two verses hold no finite verb (INFERRED, the writer's parse of the staged bytes); the sender line runs straight into the greeting. Close near: the greeting formula {q('1.2',0,3)} ends {stop('1.2')} after {q('1.2',8,11)} (EXTRACTED). Close far: the next verse opens a different speech act with a blessing formula, {q('1.3',0,2)} (EXTRACTED); close seam grade A, form change from salutation to blessing (INFERRED).""",
[f"{W('1.1','1.2')} senders, addressees, greeting",
 f"{q('1.1',0,1)} [WARRANT-onset:near] sender formula heads the letter",
 f"{q('1.1',11,18)} addressees",
 f"{q('1.2',0,3)} [WARRANT-close:near] greeting formula",
 f"{q('1.3',0,2)} [WARRANT-close:far] blessing formula opens a new speech act"],
f"""Take 1:1-11 as one opening row, since the parent P01 covers prescript and blessing and both address the same readers. Not taken (INFERRED): the prescript is a verbless sender-to-addressee formula closed by its greeting, and 1:3 starts a blessing of God with its own formula (EXTRACTED: {q('1.3',0,2)}); these are two letter forms, each closing on its own device.""",
"Pauline letter prescript: senders, addressees, greeting", "prescript", P1, "high",
"""Sender and co-sender; double address (the assembly at Corinth and the saints of the province); grace-and-peace greeting (EXTRACTED).""")

# ================= W1-2  1:3-7 =================
nxt = [k for k in hits(COMF, "1.8", "5.21")][0]
emit(("1.3", "1.7"),
f"""Onset near: the blessing formula {q('1.3',0,2)}, expanded by two titles of God ending {q('1.3',14,17)} (EXTRACTED); onset seam grade A. Onset far: the prescript closed on its greeting at 1:2 (EXTRACTED). Inside: the blessing is carried by one word-group: forms of the comfort stem (parakal-, parakle-) number {cnt(COMF,'1.3','1.7')} in 1:3-7 (MEASURED), from {q('1.4',0,2)} to the last word of 1:7; a paired condition at {q('1.6',0,2)} and {q('1.6',27,28)} applies it to the readers (EXTRACTED). Close near: the row ends on the readers' share in sufferings and comfort, {q('1.7',0,1)} and {q('1.7',7,10)}, {stop('1.7')} (EXTRACTED); after 1:7 the comfort stem does not return until {nxt[0]}:{nxt[1]} (MEASURED: {cnt(COMF,'1.8','1.11')} forms in 1:8-11). Close far: a disclosure formula with a vocative, {q('1.8',0,5)}, turns to one dated event in a named place, {q('1.8',13,15)} (EXTRACTED). Close seam grade B: the far face is joined by a grounding particle (its second word) and keeps the affliction stem (thlips-, thlib-: {cnt(AFFL,'1.3','1.7')} forms in 1:3-7, {cnt(AFFL,'1.8','1.11')} in 1:8-11, MEASURED), so the seam is one of form and topic, not of syntax (INFERRED).""",
[f"{W('1.3','1.7')} blessing of the God of all comfort; shared sufferings and comfort",
 f"{q('1.3',0,2)} [WARRANT-onset:near] blessing formula",
 f"{q('1.2',0,3)} [WARRANT-onset:far] greeting formula closed the prescript",
 f"{q('1.7',7,10)} [WARRANT-close:near] last comfort-stem form, full stop",
 f"{q('1.8',0,5)} [WARRANT-close:far] disclosure formula with vocative",
 f"{q('1.8',13,15)} [WARRANT-close:far] named place of a single event"],
f"""Keep 1:3-11 as one row, as the strategy's orientation groups it: 1:8 is tied on by a grounding particle, the affliction stem runs across (MEASURED above), and the thanks of {q('1.11',17,17)} could be read as rounding off the blessing. Not taken (INFERRED): the disclosure formula with its vocative is a unit-opening device, the comfort stem that fills 1:3-7 has no form in 1:8-11 (MEASURED), and the matter changes from comfort in any affliction to a report of one affliction in Asia. A reviewer who weighs the particle and the shared stem above the formula could fairly merge; this is a medium-confidence cut.""",
"Epistolary blessing of God (berakah form) with application to the readers", "blessing", P1, "medium",
f"""Blessing formula; articular participle predicating God ({q('1.4',0,1)}); as-so comparisons at 1:5 and 1:7; paired conditions at 1:6 (EXTRACTED). Witness pair: RP and SBLGNT order the clauses of 1:6 differently and divide the verses differently: the hope clause that RP has inside 1:6 ({q('1.6',20,24)}) opens the SBLGNT verse 1:7 ({s('1.7',0,4)}), as it does in WEB 1:7 (EXTRACTED). Both verses lie inside this row and no seam touches the difference.""")

# ================= W1-3  1:8-11 =================
assert cnt(BOAST, "1.1", "1.11") == 0
emit(("1.8", "1.11"),
f"""Onset near: the disclosure formula with vocative, {q('1.8',0,5)}, naming the event and its place, {q('1.8',6,15)} (EXTRACTED). Onset far: the blessing closed at 1:7 on its last comfort-stem form, {q('1.7',7,10)} (EXTRACTED). Onset seam grade B (grounding particle and shared affliction stem; see W1-2). Inside: the report moves from the weight of the affliction (1:8) through the verdict of death and trust in {q('1.9',16,22)} to rescue past and hoped for, {q('1.10',4,7)} and {q('1.10',12,14)}; 1:9-11 hang together as relative and participial continuations (INFERRED, the writer's parse; EXTRACTED that RP ends 1:9 with a raised point and 1:10 with a comma). Close near: the readers' prayer and a purpose clause of thanksgiving, {q('1.11',0,6)} and {q('1.11',14,19)}, {stop('1.11')} (EXTRACTED). Close far: {q('1.12',0,5)} defines the writers' boast as the witness of conscience about their conduct; the boast stem (kauch-) has no form in 1:1-11 and {cnt(BOAST,'1.12','1.14')} in 1:12-14, and the affliction stem has {cnt(AFFL,'1.12','1.14')} in 1:12-14 (MEASURED). Close seam grade B: a grounding particle stands second in 1:12, so the cut is by topic and letter-form (opening report ended on prayer and thanks; body begun on a claim about conduct), not by syntax (INFERRED).""",
[f"{W('1.8','1.11')} the affliction in Asia, deliverance, the readers' prayer",
 f"{q('1.8',0,5)} [WARRANT-onset:near] disclosure formula with vocative",
 f"{q('1.7',7,10)} [WARRANT-onset:far] close of the blessing",
 f"{q('1.11',14,19)} [WARRANT-close:near] purpose clause of thanksgiving, full stop",
 f"{q('1.12',0,5)} [WARRANT-close:far] definition of the boast opens the defence of conduct"],
f"""Join 1:8-11 to 1:12-14, reading the particle of {q('1.12',0,2)} as giving the reason the writers may ask for prayer (a clear conscience), so that the request and its ground form one step. Not taken (INFERRED): the report of 1:8-11 is complete in its purpose clause; 1:12-14 opens the matter of conduct and of what is written to the readers, which the travel defence of 1:15 onwards then draws on ({q('1.15',0,3)}, EXTRACTED), so 1:12-14 looks forward more than back. The backward join remains a fair rival.""",
"Disclosure report of a past affliction and deliverance, ending in a request for prayer", "disclosure_report", P1, "medium",
"""Disclosure formula; hyperbole of weight; God named by a resurrection predicate; threefold rescue verb (past, present in RP, future); play on many persons and many giving thanks (EXTRACTED). The present-tense middle member of the rescue triad is an RP reading; see the disclosure below.""")

# ================= W1-4  1:12-14 =================
emit(("1.12", "1.14"),
f"""Onset near: {q('1.12',0,5)}, a definition clause, with its content at {q('1.12',6,10)} (EXTRACTED). Onset far: the Asia report closed on prayer and thanksgiving at 1:11 (EXTRACTED); onset seam grade B (see W1-3). Inside: the conduct claim (1:12) is extended to the writing of letters, {q('1.13',0,4)}, and to mutual recognition, {q('1.14',0,5)} (EXTRACTED); WEB carries 1:13 into 1:14 across a dash, and the row holds both. Close near: the boast stem returns as the readers' and writers' mutual boast, {q('1.14',6,9)}, set at {q('1.14',14,19)}, {stop('1.14')} (EXTRACTED); the stem frames the row at 1:12 and 1:14 (INFERRED that it works as a frame). Close far: {q('1.15',0,4)} begins a first-person singular account of one past travel plan, with its route at 1:16 (EXTRACTED). Close seam grade C: the far face opens on a demonstrative that points back to this row's confidence, so nothing but the turn from general claim to particular plan marks the seam (INFERRED).""",
[f"{W('1.12','1.14')} the boast of conscience, plain letters, mutual boast in the day of the Lord",
 f"{q('1.12',0,5)} [WARRANT-onset:near] definition of the boast",
 f"{q('1.11',14,19)} [WARRANT-onset:far] close of the Asia report",
 f"{q('1.14',6,9)} [WARRANT-close:near] boast stem returns",
 f"{q('1.14',14,19)} [WARRANT-close:near] horizon of the day of the Lord, full stop",
 f"{q('1.15',0,4)} [WARRANT-close:far] the particular travel plan begins"],
f"""Take 1:12-22 as one row: the demonstrative of {q('1.15',1,3)} refers back to 1:12-14, so the plan could be read as the first application of the conscience claim. Not taken (INFERRED): 1:12-14 is a general statement framed by the boast stem and closed on the day of the Lord (EXTRACTED), and it governs more than the travel plan (it speaks of conduct in the world and of the letters); 1:15 starts the particular case with its own itinerary. A reviewer could fairly merge; the seam is graded C and the confidence is medium_low.""",
"Thesis-like statement of the letter body: integrity of conduct and of writing", "thesis_statement", P2, "medium_low",
"""Boast stem at both ends of the row; antithesis of fleshly wisdom and grace; play on reading and recognising at 1:13; partial and full recognition (EXTRACTED). A singular first-person verb already stands inside the row at 1:13, so person alone does not mark the close seam (EXTRACTED).""")

# ================= W1-5  1:15-22 =================
yes = cnt(("ναι",), "1.17", "1.20", "eq")
emit(("1.15", "1.22"),
f"""Onset near: {q('1.15',0,7)}, with the route through {q('1.16',4,5)} and on to {q('1.16',17,19)} (EXTRACTED). Onset far: the general claim closed at {q('1.14',14,19)} (EXTRACTED); onset seam grade C (see W1-4). Inside: the plan raises a question about the planner, {q('1.17',0,7)}; the question is answered by an appeal to God's faithfulness, {q('1.18',0,3)}, and by the Son in whom the promises are affirmed; the affirmation particle (nai) stands {yes} times in 1:17-20 (MEASURED, word forms equal to it), which ties question and answer into one step (INFERRED). Close near: a predication of God in participles, {q('1.21',0,2)} with its predicate noun {q('1.21',11,11)}, ending on {q('1.22',5,9)} and {q('1.22',10,13)}, {stop('1.22')} (EXTRACTED). Close far: an oath formula with an emphatic pronoun, {q('1.23',0,5)}, returns to the visit that was not made, {q('1.23',13,16)} (EXTRACTED). Close seam grade A: the oath formula is a device of this letter's own census (strategy), and the far face changes from what God does for writers and readers to what the writer decided (INFERRED).""",
[f"{W('1.15','1.22')} the first travel plan, the charge of lightness, the Yes in Christ, God who establishes",
 f"{q('1.15',0,7)} [WARRANT-onset:near] the plan to come",
 f"{q('1.14',14,19)} [WARRANT-onset:far] close of the general claim",
 f"{q('1.17',0,7)} question about lightness, inside the row",
 f"{q('1.22',5,9)} [WARRANT-close:near] God-predication ends on the pledge of the Spirit",
 f"{q('1.23',0,5)} [WARRANT-close:far] oath formula"],
f"""Cut at 1:20/1:21 (or 1:17/1:18), leaving 1:15-17 or 1:15-20 as the travel matter and making the statement about God a row of its own; WEB starts a paragraph at 1:21. Not taken (INFERRED): the question of 1:17 is not answered until 1:18-20, which reuse its yes-and-no words (MEASURED above), and 1:21-22 names the God whose faithfulness 1:18 invoked, with the writers and readers still joined ({q('1.21',3,5)}, EXTRACTED); the oath at 1:23 is the first device that starts something new. WEB paragraphing is no licence either way.""",
"Apologetic argument: a travel plan defended by appeal to God's faithfulness", "apologetic_argument", P2, "medium",
f"""Itinerary list (1:15-16); two rhetorical questions (1:17); yes-and-no word-play; Amen; four participles predicated of God, the last with the pledge of the Spirit (EXTRACTED). The phrase {q('1.22',6,9)} returns in the close of W1-16 at {q('5.5',12,15)} (EXTRACTED); recorded as a recurring close, not as a warrant here.""")

# ================= W1-6  1:23-2:4 =================
emit(("1.23", "2.4"),
f"""Onset near: the oath formula {q('1.23',0,5)} with what it swears, {q('1.23',10,16)} (EXTRACTED); onset seam grade A (see W1-5). Onset far: the God-predication closed at {q('1.22',5,9)} (EXTRACTED). Inside: one chain of first-person singular decisions: not coming, {q('2.1',0,3)} with {q('2.1',5,11)}; writing instead, {q('2.3',0,2)}; and the manner of the writing, {q('2.4',7,11)} (EXTRACTED). The grief stem (lyp-, lelyp-) has {cnt(GRIEF,'1.23','2.4')} forms in 1:23-2:4 (MEASURED). The chapter number at 2:1 marks nothing: 2:1 continues the reason for the absence sworn at 1:23 (INFERRED). Close near: a double purpose clause about that letter, {q('2.4',12,19)}, ending on the writer's love for the readers, {stop('2.4')} (EXTRACTED). Close far: {q('2.5',0,3)} brings in an unnamed third person, called {q('2.6',1,2)} in the next verse (EXTRACTED). Close seam grade B: the grief stem crosses the seam ({cnt(GRIEF,'2.5','2.11')} forms in 2:5-11, MEASURED) and the far face is joined by a light adversative particle; what changes is the participants, from writer and readers to a third party and what the readers should do with him (INFERRED).""",
[f"{W('1.23','2.4')} why he did not come; the letter written in tears",
 f"{q('1.23',0,5)} [WARRANT-onset:near] oath formula",
 f"{q('1.22',5,9)} [WARRANT-onset:far] close of the God-predication",
 f"{q('2.1',5,11)} decision not to come again in grief, inside the row",
 f"{q('2.4',12,19)} [WARRANT-close:near] purpose of the tearful letter",
 f"{q('2.5',0,3)} [WARRANT-close:far] a third party is introduced",
 f"{q('2.6',1,2)} [WARRANT-close:far] the third party named by a demonstrative"],
f"""Take 1:23-2:11 as one row on the grief stem, which runs through both halves (MEASURED above), and on the return of the writing verb at {q('2.9',3,4)}. Not taken (INFERRED): 1:23-2:4 is wholly between writer and readers and explains an absence and a letter; 2:5-11 concerns a third person and carries a request ({q('2.8',0,2)}, EXTRACTED) with its own closing maxim. The shared stem is recorded as a hinge. A second rival, a cut at the chapter number (1:24/2:1), has no evidence in the Greek: 2:1 states the decision that 1:23 swore to.""",
"Apologetic explanation of an absence and of a severe letter, under oath", "apologetic_explanation", P2, "medium",
f"""Oath formula calling God as witness (strategy census: 1:23); corrective aside at 1:24; rhetorical question at 2:2; antithetic purpose clause at 2:4; grief and joy word-play (EXTRACTED). Witness pair at 2:1: RP joins the verse with one particle and SBLGNT with another under a sign (see the disclosure below); either way 2:1 continues 1:23-24, so the difference does not bear on a seam (INFERRED).""")

# ================= W1-7  2:5-11 =================
emit(("2.5", "2.11"),
f"""Onset near: {q('2.5',0,3)}, a conditional that introduces someone unnamed, then {q('2.6',1,2)} and again {q('2.7',12,13)} (EXTRACTED). Onset far: the account of the tearful letter closed at {q('2.4',20,24)} (EXTRACTED); onset seam grade B (see W1-6). Inside: the verdict that the penalty suffices ({q('2.6',0,5)}), the request {q('2.8',0,6)}, the reason for having written ({q('2.9',0,4)}), and the writer's own forgiveness; forms of the forgiving verb (charis-, chariz-, kecharis-) number {cnt(FORGIVE,'2.5','2.11')} in 2:5-11, at {vl(hits(FORGIVE,'2.5','2.11'))} (MEASURED), which holds 2:7 and 2:10 in one row (INFERRED). WEB carries 2:10 into 2:11 across a comma. Close near: a purpose clause and a grounding maxim, {q('2.11',0,5)} and {q('2.11',6,11)}, {stop('2.11')} (EXTRACTED). Close far: {q('2.12',0,4)} begins a travel report in the first person singular, with a place name and, in 2:13, a new person, {q('2.13',10,13)} (EXTRACTED). Close seam grade A: the form changes from instruction about a person to itinerary, with new place and new participant (INFERRED).""",
[f"{W('2.5','2.11')} the one who caused grief: enough punishment, forgive and comfort him",
 f"{q('2.5',0,3)} [WARRANT-onset:near] third party introduced",
 f"{q('2.4',20,24)} [WARRANT-onset:far] close of the tearful-letter account",
 f"{q('2.8',0,6)} request formula, inside the row",
 f"{q('2.11',6,11)} [WARRANT-close:near] closing maxim, full stop",
 f"{q('2.12',0,4)} [WARRANT-close:far] travel report with place name"],
f"""Cut at 2:8/2:9, making 2:5-8 the request and 2:9-11 a note on the purpose of the letter and on the writer's forgiveness. Not taken (INFERRED): the forgiving verb of 2:7 is taken up at 2:10 (MEASURED above), 2:9 is tied to the request by a grounding particle, the third word of the verse (EXTRACTED: {q('2.9',0,2)}), and the maxim of 2:11 closes the whole case. The backward join to 1:23-2:4 is treated under W1-6.""",
"Pastoral instruction about a disciplined member, with request formula", "pastoral_instruction", P2, "high",
"""Indefinite reference to the offender; parenthesis at 2:5 (RP marks it with dashes); request formula with inferential particle (strategy census: the appeal verb with its pronoun, 2:8); test-of-obedience motive; forgiveness in the presence of Christ; closing maxim about the adversary (EXTRACTED).""")

# ================= W1-8  2:12-13 =================
emit(("2.12", "2.13"),
f"""Onset near: {q('2.12',0,4)}, a travel report in the first person singular (EXTRACTED); onset seam grade A (see W1-7). Onset far: the case of the offender closed on its maxim, {q('2.11',6,11)} (EXTRACTED). Inside: one sentence in WEB and one period in RP (EXTRACTED: RP ends 2:12 with a comma): an open door at Troas, no rest, {q('2.13',0,2)}, because Titus was not found. Close near: departure, {q('2.13',14,19)}, {stop('2.13')} (EXTRACTED). Close far: a thanksgiving formula, {q('2.14',0,3)}, with God described in timeless terms and a first-person plural object, {q('2.14',4,7)} (EXTRACTED); the journey is left where it stands and is taken up again only at {q('7.5',0,5)}, which repeats the words about rest, {q('7.5',7,8)} (EXTRACTED). Close seam grade A: form changes from itinerary to thanksgiving, person from singular to plural, and the narrative thread is dropped (INFERRED for the weighing; EXTRACTED for the words).""",
[f"{W('2.12','2.13')} Troas, no rest without Titus, departure for Macedonia",
 f"{q('2.12',0,4)} [WARRANT-onset:near] travel report, place name",
 f"{q('2.11',6,11)} [WARRANT-onset:far] closing maxim of the previous case",
 f"{q('2.13',14,19)} [WARRANT-close:near] departure for Macedonia, full stop",
 f"{q('2.14',0,3)} [WARRANT-close:far] thanksgiving formula",
 f"{q('7.5',0,5)} [WARRANT-close:far] the narrative resumes only here (outside this part)"],
f"""Attach 2:12-13 to 2:14-17 as the setting of the thanksgiving (the triumph as God's answer to the restlessness), or backward to 2:5-11 as the end of the account of the letter's aftermath. Not taken (INFERRED): on the forward side the formula of 2:14, the change of person and the abandonment of the itinerary (EXTRACTED above) are the strongest break in chapters 1-2; on the backward side 2:12 has its own place name and movement verb and the previous row ended on a maxim. The row is two verses long because the report is two verses long; length is not a reason to merge.""",
"Travel report (itinerary notice), broken off", "travel_report", P2, "high",
"""Place names Troas and Macedonia; open-door image; naming of Titus; the report is suspended and resumed at 7:5 with the same rest-phrase (EXTRACTED). The resumption lies in another writer's part and is cited only as far-face evidence.""")

# ================= W1-9  2:14-17 =================
assert cnt(("επιστολ",), "2.14", "2.17") == 0
emit(("2.14", "2.17"),
f"""Onset near: the thanksgiving formula {q('2.14',0,3)} with two participles describing God, {q('2.14',4,7)} and the spreading of {q('2.14',12,16)} (EXTRACTED); onset seam grade A (see W1-8). Onset far: the travel report broke off at {q('2.13',17,19)} (EXTRACTED). Inside: the scent image carries 2:14-16a (the scent noun osm- has {cnt(('οσμ',),'2.14','2.17')} forms, at {vl(hits(('οσμ',),'2.14','2.17'))}, beside {q('2.15',1,2)}, MEASURED and EXTRACTED); then a question, {q('2.16',12,16)}, and a first answer joined by a grounding particle, {q('2.17',0,2)} (EXTRACTED). Close near: the answer ends on speaking before God in Christ, {q('2.17',19,24)}, {stop('2.17')} (EXTRACTED). Close far: {q('3.1',0,3)} is a question that opens without a connective particle (EXTRACTED: its second word is {q('3.1',1,1)}, not a connective) and brings a new image, letters (the letter noun epistol- has no form in 2:14-17 and {cnt(('επιστολ',),'3.1','3.3')} in 3:1-3, MEASURED). Close seam grade B: the sufficiency stem (hikan-) asked about at 2:16 is answered again at 3:5-6 (forms beginning hikan-: {cnt(SUFF,'2.14','2.17')} in 2:14-17, {cnt(SUFF,'3.1','3.6')} in 3:1-6, MEASURED), so the two rows are a question and its fuller answer (INFERRED).""",
[f"{W('2.14','2.17')} thanks to God who leads in triumph; the aroma of Christ; who is sufficient",
 f"{q('2.14',0,3)} [WARRANT-onset:near] thanksgiving formula",
 f"{q('2.13',17,19)} [WARRANT-onset:far] the itinerary broken off",
 f"{q('2.16',12,16)} sufficiency question, inside the row",
 f"{q('2.17',19,24)} [WARRANT-close:near] speaking before God in Christ, full stop",
 f"{q('3.1',0,3)} [WARRANT-close:far] asyndetic question, new image of letters"],
f"""Take 2:14-3:6 as one row: the question of {q('2.16',15,16)} is only fully answered at {q('3.5',11,17)} and {q('3.6',0,3)} (EXTRACTED), and the self-commendation question of 3:1 reacts to the claim of 2:17. This is a serious rival. Not taken (INFERRED): 2:17 already gives an answer inside the row by a grounding particle; the thanksgiving with its scent image is complete at 2:17; and 3:1 starts without a connective on a new image that fills 3:1-3 (MEASURED above). The sufficiency stem is recorded as a hinge between the rows. A cut inside 2:16 before the question would split a WEB verse and separate the question from what it refers to.""",
"Thanksgiving with triumph and aroma imagery, leading to the question of sufficiency", "thanksgiving", P3, "medium",
f"""Thanksgiving formula; triumphal-procession and scent imagery; antithetic pair of those being saved and those perishing, death and life; rhetorical question; contrast with those who trade in the word, {q('2.17',6,10)} (EXTRACTED). Compare {q('4.2',11,15)} in W1-13 (EXTRACTED).""")

# ================= W1-10  3:1-6 =================
assert cnt(GLORY, "3.1", "3.6") == 0
emit(("3.1", "3.6"),
f"""Onset near: two questions, {q('3.1',0,3)} and the question about {q('3.1',9,10)}, the first opening without a connective (EXTRACTED). Onset far: the thanksgiving closed at {q('2.17',19,24)} (EXTRACTED); onset seam grade B (see W1-9). Inside: the readers as the letter, {q('3.2',0,4)}, written {q('3.3',9,14)} and on {q('3.3',19,23)}; then {q('3.4',0,3)}, whose demonstrative points back to that claim (INFERRED), and the sufficiency forms of 3:5-6 ({cnt(SUFF,'3.5','3.6')} in the two verses, MEASURED). WEB runs 3:4-6a as one sentence. Close near: ministers of a new covenant, {q('3.6',4,10)}, sealed by an antithetic maxim, {q('3.6',11,18)}, {stop('3.6')} (EXTRACTED). Close far: {q('3.7',0,5)} opens a conditional comparison of two ministries in terms of glory; the glory stem (dox-, dedox-) has no form in 3:1-6 and {cnt(GLORY,'3.7','3.11')} in 3:7-11 (MEASURED). Close seam grade B: the far face is joined by a light particle and reuses this row's words for stone and letter, {q('3.7',6,10)} beside {q('3.3',17,18)} and {q('3.6',13,13)} (EXTRACTED), so it develops the maxim; the cut rests on the maxim as a close and on the new stem and argument form (INFERRED).""",
[f"{W('3.1','3.6')} letters of commendation; you are our letter; sufficiency from God; letter and Spirit",
 f"{q('3.1',0,3)} [WARRANT-onset:near] asyndetic question",
 f"{q('2.17',19,24)} [WARRANT-onset:far] close of the thanksgiving",
 f"{q('3.4',0,3)} back-pointing confidence statement, inside the row",
 f"{q('3.6',11,18)} [WARRANT-close:near] antithetic maxim, full stop",
 f"{q('3.7',0,5)} [WARRANT-close:far] conditional comparison of ministries begins"],
f"""Cut at 3:3/3:4, where WEB starts a paragraph: 3:1-3 on letters of commendation and 3:4-6 on sufficiency. Not taken (INFERRED): the demonstrative of {q('3.4',0,2)} depends on 3:2-3 for its content, and the contrast of ink and Spirit, stone and heart at 3:3 is completed by letter and Spirit at 3:6 (EXTRACTED: {q('3.3',11,13)} and {q('3.6',9,10)}); the two halves are one answer to the question of 3:1. The opposite rival, 3:1-11 as one row because 3:7 develops the maxim, is declined on the glory stem and the comparison form that begin at 3:7 (MEASURED above).""",
"Apologetic argument by image: the community as letter; sufficiency from God", "apologetic_argument", P3, "medium",
f"""Two rhetorical questions; letter metaphor with four antitheses (ink and Spirit, stone tablets and heart tablets, from ourselves and from God, letter and Spirit); sufficiency word-play in three forms; closing maxim (EXTRACTED). Witness pair: the second question of 3:1 opens in RP with {q('3.1',4,6)} and in SBLGNT with {s('3.1',4,6)}, and ends in RP with {q('3.1',13,16)} where SBLGNT has {s('3.1',13,15)} (EXTRACTED). No seam rests on it.""")

# ================= W1-11  3:7-11 =================
assert cnt(VEIL, "3.7", "3.11", "has") == 0
emit(("3.7", "3.11"),
f"""Onset near: {q('3.7',0,5)}, the first of three conditional comparisons (EXTRACTED). Onset far: the maxim {q('3.6',11,18)} closed the previous row (EXTRACTED); onset seam grade B (see W1-10). Inside: three steps of the same shape: a condition and {q('3.8',0,2)}; a condition and {q('3.9',7,8)}; a condition and {q('3.11',6,7)} (EXTRACTED; the comparative adverb mallon stands {cnt(('μαλλον',),'3.7','3.11','eq')} times in 3:7-11, MEASURED), with a supporting remark at 3:10; the glory stem has {cnt(GLORY,'3.7','3.11')} forms in the five verses (MEASURED). WEB runs 3:7 into 3:8 across a comma, and the row holds both. Close near: the third comparison, {q('3.11',2,3)} against {q('3.11',8,11)}, {stop('3.11')} (EXTRACTED). Close far: {q('3.12',0,3)} draws a consequence with an inferential particle and states the writers' practice, {q('3.12',4,6)}; the veil vocabulary begins (forms containing kaly-: none in 3:7-11, {cnt(VEIL,'3.12','3.18','has')} in 3:12-18, MEASURED). Close seam grade B: the scriptural scene of Moses and the sons of Israel stands on both sides ({q('3.7',17,20)} and {q('3.13',13,16)}, EXTRACTED), so the story continues while the argument form and the image change (INFERRED).""",
[f"{W('3.7','3.11')} the ministry of death and the ministry of the Spirit compared in glory",
 f"{q('3.7',0,5)} [WARRANT-onset:near] first conditional comparison",
 f"{q('3.6',11,18)} [WARRANT-onset:far] maxim closing the previous row",
 f"{q('3.9',7,8)} second how-much-more, inside the row",
 f"{q('3.11',8,11)} [WARRANT-close:near] third comparison ends, full stop",
 f"{q('3.12',0,3)} [WARRANT-close:far] inferential opening on hope and boldness"],
f"""Take 3:7-18 as one row, an exposition of the story of Moses' face: Moses is named at {vl(hits(('μωυσ',),'3.7','3.18'))} (MEASURED) and the phrase about the sons of Israel gazing recurs at 3:7 and 3:13 (EXTRACTED above). Not taken (INFERRED): 3:7-11 is a closed series of three comparisons on glory, and 3:12 draws the consequence with an inferential particle and a new image (the veil) that carries the rest of the chapter (MEASURED above). The shared scene is recorded as a link at parent level.""",
"Argument from the lesser to the greater (three conditional comparisons)", "a_fortiori_argument", P3, "medium",
"""Three lesser-to-greater comparisons; ministry named four ways (of death, of the Spirit, of condemnation, of righteousness); glory word-play including the paradox of 3:10; the participle of fading at 3:7, 3:11 and 3:13 (EXTRACTED).""")

# ================= W1-12  3:12-18 =================
assert all(k in second("δε", "3.16", "3.18") or k in second("δ", "3.16", "3.18") for k in rng("3.16", "3.18"))
emit(("3.12", "3.18"),
f"""Onset near: {q('3.12',0,3)} with the practice it grounds, {q('3.12',4,6)} (EXTRACTED). Onset far: the third comparison closed at {q('3.11',8,11)} (EXTRACTED); onset seam grade B (see W1-11). Inside: the veil of Moses ({q('3.13',2,9)}), the same veil at the reading of the old covenant ({q('3.14',9,17)}), the veil on the heart ({q('3.15',6,11)}), and its removal ({q('3.16',6,8)}); forms containing kaly- number {cnt(VEIL,'3.12','3.18','has')} in the row (MEASURED). WEB runs 3:12 into 3:13 across a comma. Close near: three short steps each with the particle de as second word (elided at 3:16; EXTRACTED for 3:16, 3:17, 3:18) rise to {q('3.18',0,2)}, the unveiled face and the transformation {q('3.18',13,20)}, {stop('3.18')} (EXTRACTED). Close far: {q('4.1',0,5)} with {q('4.1',8,9)} (EXTRACTED); the ministry stem (diakon-) last stood at 3:9 and returns here (forms in 3:1-4:6 at {vl(hits(DIAK,'3.1','4.6'))}, MEASURED). Close seam grade B: on the near face an all-inclusive subject and a climax; on the far face a back-pointing causal phrase and demonstrative that gather up the whole comparison and turn to the ministers' conduct (INFERRED). Against the seam: the veil stem, the minds of 3:14 and the image of 3:18 all recur in 4:3-4 (see the rejected alternative).""",
[f"{W('3.12','3.18')} boldness, not like Moses; the veil; the Lord is the Spirit; we all are transformed",
 f"{q('3.12',0,3)} [WARRANT-onset:near] inferential opening on hope",
 f"{q('3.11',8,11)} [WARRANT-onset:far] close of the comparisons",
 f"{q('3.18',0,2)} [WARRANT-close:near] all-inclusive subject of the climax",
 f"{q('3.18',13,20)} [WARRANT-close:near] glory to glory, full stop",
 f"{q('4.1',0,5)} [WARRANT-close:far] back-pointing resumption of the ministry",
 f"{q('4.1',8,9)} [WARRANT-close:far] statement of not losing heart"],
f"""Take 3:12-4:6 as one row. The evidence is real (EXTRACTED): the veil stem returns at {q('4.3',2,7)}; the minds of {q('3.14',2,3)} return at {q('4.4',8,11)}; the image of {q('3.18',9,11)} returns at {q('4.4',27,29)}; and the opening of 4:1 has the same participle as 3:12 ({q('4.1',2,2)}), which could be read as resuming, not restarting. Not taken (INFERRED): the causal phrase with its demonstrative at 4:1 looks back over the whole account of the ministry, the subject narrows from all believers at 3:18 to the preachers and their readers ({q('4.5',8,11)}, EXTRACTED), and 4:1-6 is about how the gospel is presented and received, with its own close on a creation saying. The echoes are recorded as links; a reviewer who merges would have a defensible row.""",
"Scriptural exposition (Moses' veil) applied to the present", "scriptural_exposition", P3, "medium",
"""Negative comparison with Moses; veil image in four uses; until-this-day phrase twice; turning to the Lord; identification of Lord and Spirit; mirror and transformation; glory-to-glory formula (EXTRACTED). The staged SBLGNT differs at quoted places in 3:13 and 4:1; the disclosures below give its words. No seam rests on them.""")

# ================= W1-13  4:1-6 =================
emit(("4.1", "4.6"),
f"""Onset near: {q('4.1',0,5)} and the statement {q('4.1',8,9)} (EXTRACTED). Onset far: the climax of {q('3.18',0,2)} closed the exposition (EXTRACTED); onset seam grade B (see W1-12). Inside: what the ministers refuse and do, {q('4.2',0,5)} and {q('4.2',16,20)}; the concession that the gospel is veiled for some, {q('4.3',0,7)}; and what is preached, {q('4.5',0,7)} (EXTRACTED). WEB runs 4:3-4 and 4:5-6 as two sentences across commas; the row holds them whole. Close near: a grounding statement that God who spoke light out of darkness has shone in hearts, {q('4.6',0,8)}, ending on {q('4.6',15,26)}, {stop('4.6')} (EXTRACTED). Close far: {q('4.7',0,7)} sets a new image, clay vessels, against the glory just named, with a contrastive particle in second place (EXTRACTED). Close seam grade B: the demonstrative of 4:7 points back to what 4:6 described, so the far face leans on this row; the cut rests on the creation saying as a close and on the turn from the message's splendour to the bearers' frailty, which a catalogue then fills out (INFERRED).""",
[f"{W('4.1','4.6')} we do not lose heart; open statement of the truth; the veiled gospel; light in our hearts",
 f"{q('4.1',0,5)} [WARRANT-onset:near] resumption of the ministry with causal phrase",
 f"{q('3.18',0,2)} [WARRANT-onset:far] climax of the exposition",
 f"{q('4.5',0,7)} what is preached, inside the row",
 f"{q('4.6',15,26)} [WARRANT-close:near] light of the knowledge of the glory, full stop",
 f"{q('4.7',0,7)} [WARRANT-close:far] treasure in clay vessels, contrast"],
f"""Take 4:1-15 (or 4:1-18) as one row, on the back-pointing demonstrative of {q('4.7',2,4)} and on the return of {q('4.1',8,9)} at {q('4.16',0,2)} (EXTRACTED), which frames the chapter. Not taken (INFERRED): the frame belongs to the parent level; inside it 4:1-6 treats the open proclamation and its light (the glory stem has {cnt(GLORY,'4.1','4.6')} forms in 4:1-6 and {cnt(GLORY,'4.7','4.15')} in 4:7-15, MEASURED), while 4:7 turns with a contrast to the vessels and to a hardship catalogue. The repeated statement at 4:16 is used as an onset device for W1-16.""",
"Apologetic statement of ministerial conduct, closing on a creation saying", "apologetic_statement", P3, "medium",
f"""Renunciation formula; pair of refusals and one positive practice; self-commendation to every conscience (compare the question of 3:1); the god of this age; image of God; saying about light out of darkness (no citation formula stands in the staged text; its scriptural source is not staged and is not argued from: UNAVAILABLE here); light vocabulary (EXTRACTED). Witness pair at 4:6: the form of the shining verb and the name at the end differ in SBLGNT under signs (see the disclosure below); the close does not depend on either.""")

# ================= W1-14  4:7-12 =================
assert all(RP[key(x)].endswith('·') for x in ('4.7','4.8','4.9','4.13','1.9')) and RP[key('1.10')].endswith(',') and RP[key('2.12')].endswith(',')
emit(("4.7", "4.12"),
f"""Onset near: {q('4.7',0,7)} with its purpose, {q('4.7',8,15)} (EXTRACTED). Onset far: the creation saying closed at {q('4.6',15,26)} (EXTRACTED); onset seam grade B (see W1-13). Inside: a hardship catalogue of four antithetic pairs, each joined by the adversative ({cnt(('αλλ',),'4.8','4.9','eq')} elided adversatives in 4:8-9, MEASURED), from {q('4.8',0,5)} to {q('4.9',4,7)}; the catalogue stays whole (strategy census: 4:8-9). It runs on without a full stop into {q('4.10',0,9)} (EXTRACTED: RP ends 4:7, 4:8 and 4:9 with raised points), and 4:10 and 4:11 end in twin purpose clauses, {q('4.10',10,15)} and {q('4.11',10,15)} (EXTRACTED). Close near: a result particle and a two-sided summary, {q('4.12',0,11)}, {stop('4.12')} (EXTRACTED). Close far: {q('4.13',0,6)} with a citation formula, {q('4.13',7,9)} (EXTRACTED), turns from carrying death to believing and speaking. Close seam grade B: the far face is joined by a light particle and keeps the first-person plural; the cut rests on the summarising result clause and on the citation that starts a new step (INFERRED).""",
[f"{W('4.7','4.12')} treasure in clay vessels; afflicted but not crushed; death in us, life in you",
 f"{q('4.7',0,7)} [WARRANT-onset:near] new image with contrastive particle",
 f"{q('4.6',15,26)} [WARRANT-onset:far] close of the previous row",
 f"{q('4.8',0,5)} first pair of the catalogue, inside the row",
 f"{q('4.12',0,11)} [WARRANT-close:near] result summary, full stop",
 f"{q('4.13',0,6)} [WARRANT-close:far] new step with the spirit of faith",
 f"{q('4.13',7,9)} [WARRANT-close:far] citation formula"],
f"""Take 4:7-15 as one row: 4:13-15 keeps the same speakers and ends on the readers' benefit, {q('4.15',0,4)}, matching the last words of {q('4.12',7,11)} (EXTRACTED). Not taken (INFERRED): the result particle at 4:12 sums up the death-and-life pairing of 4:10-11 (the life noun stands {cnt(('ζωη',),'4.10','4.12','eq')} times in 4:10-12, MEASURED), and 4:13 begins a step with its own scripture and its own ground in resurrection. A cut after the catalogue at 4:9/4:10 is not available: 4:10 continues the participle series of the catalogue with no full stop (EXTRACTED above; INFERRED that the participles hang on the verb of 4:7).""",
"Paradox statement with hardship catalogue (peristasis)", "hardship_catalogue", P3, "medium",
f"""Treasure and clay-vessel image; hardship catalogue in four antithetic pairs with word-play in the second pair; the dying and the life of Jesus; twin purpose clauses; concluding antithesis of death and life (EXTRACTED). The first words of the catalogue return at {q('7.5',13,15)} in another part (EXTRACTED).""")

# ================= W1-15  4:13-15 =================
emit(("4.13", "4.15"),
f"""Onset near: {q('4.13',0,6)} and the citation formula {q('4.13',7,9)} (EXTRACTED). Onset far: the result summary {q('4.12',0,6)} closed the previous row (EXTRACTED); onset seam grade B (see W1-14). Inside: the cited words {q('4.13',10,12)} and their application in the same two verbs, {q('4.13',13,18)}; citation and application are kept together. The ground follows without a full stop in a knowing-clause, {q('4.14',0,3)} to {q('4.14',12,15)} (EXTRACTED: RP ends 4:13 with a raised point; WEB ends it with a comma). Close near: {q('4.15',0,4)} and a purpose clause ending in thanksgiving {q('4.15',15,19)}, {stop('4.15')} (EXTRACTED). Close far: {q('4.16',0,2)} repeats the statement of {q('4.1',8,9)} behind an inferential particle (EXTRACTED) and opens a run of antitheses (outer and inner, momentary and eternal, seen and unseen). Close seam grade B: the near face ends on a doxological purpose; the far face is a consequence, so it leans back, but its repeated statement marks a resumption (INFERRED).""",
[f"{W('4.13','4.15')} I believed, therefore I spoke; he who raised Jesus will raise us; all for your sakes",
 f"{q('4.13',0,6)} [WARRANT-onset:near] the spirit of faith",
 f"{q('4.12',0,6)} [WARRANT-onset:far] result summary of the previous row",
 f"{q('4.13',10,12)} cited words, inside the row",
 f"{q('4.15',15,19)} [WARRANT-close:near] to the glory of God, full stop",
 f"{q('4.16',0,2)} [WARRANT-close:far] repeated statement of not losing heart"],
f"""Take 4:13-18 as one row (WEB paragraphs 4:13-15 and 4:16-18 separately, which licenses nothing): the inferential particle of 4:16 draws on the resurrection knowledge of 4:14, so 4:16-18 could be the conclusion of this step. Not taken (INFERRED): the statement repeated from 4:1 reaches back over the whole chapter, not only over 4:13-15, and what it opens is tied forward by grounding particles into 5:1-4 (see W1-16). The join backward to 4:7-12 is treated under W1-14.""",
"Scriptural warrant for speaking, grounded in resurrection hope", "scriptural_warrant", P3, "medium",
"""Citation formula with a two-verb quotation and its two-verb application; resurrection as the ground of speech; presentation with the readers; grace, the many, thanksgiving and glory in one purpose clause (EXTRACTED). The source of the quotation is not staged; that it is a psalm line is ASSUMED from general knowledge and nothing rests on it.""")

# ================= W1-16  4:16-5:5 =================
gar2 = second("γαρ", "4.16", "5.5")
assert RP[key("4.18")].endswith(".") and cnt(("γαρ",), "4.18", "4.18", "eq") == 1
THARR = ("θαρρ",); HOME = ("ενδημ", "εκδημ")
assert cnt(THARR, "1.1", "5.5") == 0 and cnt(THARR, "5.11", "5.21") == 0
assert cnt(HOME, "1.1", "5.5") == 0 and cnt(HOME, "5.11", "5.21") == 0
emit(("4.16", "5.5"),
f"""Onset near: {q('4.16',0,2)}, repeating {q('4.1',8,9)}, and the first antithesis, outer and inner (EXTRACTED). Onset far: the previous row closed on {q('4.15',15,19)} (EXTRACTED); onset seam grade B (see W1-15). Inside, and the reason no seam is set at 4:18/5:1: from 4:17 each step grounds the one before; verses whose second word is the grounding particle gar are {vl(gar2)} (MEASURED), and 4:18 has it again in its second half. The eternal adjective (aioni-) stands {cnt(('αιωνι',),'4.16','5.5')} times, at {vl(hits(('αιωνι',),'4.16','5.5'))} (MEASURED): the unseen things are {q('4.18',13,17)}, and 5:1 gives the ground with {q('5.1',0,2)} and a house {q('5.1',16,20)} (EXTRACTED). The image changes at 5:1 from outer and inner person to tent and building, and the chapter number and a WEB paragraph fall there; neither licenses a seam, and the Greek ties 5:1 to 4:18 by its particle and the repeated adjective (INFERRED). WEB ends its sentence at 4:18 and RP has a full stop there, so no sentence is divided either way (EXTRACTED). Groaning in the tent follows, {q('5.2',0,4)} and {q('5.4',0,8)}. Close near: a predication of God in participles, {q('5.5',0,7)} and {q('5.5',8,15)}, {stop('5.5')} (EXTRACTED); the same pledge phrase closed W1-5 at {q('1.22',5,9)}. Close far: {q('5.6',0,2)} draws a consequence with an inferential particle and brings two word-groups found nowhere else in this part: the courage verb (tharr-, {cnt(THARR,'5.6','5.10')} forms in 5:6-10) and the at-home and away pair (endem-, ekdem-, {cnt(HOME,'5.6','5.10')} forms in 5:6-10) (MEASURED; none in 1:1-5:5 or 5:11-21). Close seam grade B: God-predication on the near face, inferential opening and new vocabulary on the far (INFERRED).""",
[f"{W('4.16','5.5')} we do not lose heart; seen and unseen; the earthly tent and the building from God; the pledge of the Spirit",
 f"{q('4.16',0,2)} [WARRANT-onset:near] repeated statement of not losing heart",
 f"{q('4.15',15,19)} [WARRANT-onset:far] doxological purpose closing the previous row",
 f"{q('4.18',13,17)} the unseen as eternal, inside the row",
 f"{q('5.1',0,2)} grounding opening of 5:1, inside the row",
 f"{q('5.5',8,15)} [WARRANT-close:near] God who gave the pledge of the Spirit, full stop",
 f"{q('5.6',0,2)} [WARRANT-close:far] inferential opening with the courage verb"],
f"""Cut at 4:18/5:1, giving 4:16-18 and 5:1-5 (or 5:1-10, as the strategy's orientation lists the heavenly dwelling). The case for it (EXTRACTED and INFERRED): 4:18 ends on a balanced maxim with a full stop, the image changes to the tent and building, and a knowledge formula opens 5:1. Not taken (INFERRED): the knowledge formula is joined by the grounding particle and takes up the adjective of the maxim (MEASURED above), so 5:1 is the reason for 4:18, not a new subject; cutting there would rest on the chapter number and the change of picture alone. This is the least secure merge in the part: a reviewer who weighs the maxim and the image change above the particle chain could fairly cut, and the row is medium_low. The wider rival 4:16-5:10 is declined at 5:5/5:6 on the evidence given for the close.""",
"Argument from hope: antitheses of present decay and eternal glory, extended by the tent and building image", "eschatological_argument", P3, "medium_low",
"""Three antitheses (outer and inner, momentary lightness and eternal weight, seen and unseen); tent, building and clothing images; groaning twice; mortal swallowed by life; participial predication of God with the pledge of the Spirit (EXTRACTED). The staged SBLGNT differs at quoted places in 4:16 (the not-losing-heart verb) and 5:5 (the words before the giving participle); the disclosures below give its words, and its other sign verses are listed as bare locations. The grounding particles counted above were counted in RP only.""")

# ================= W1-17  5:6-10 =================
assert RP[key("5.6")].endswith("-") and RP[key("5.7")].endswith("-")
phan = hits(("φανερ",), "5.6", "5.13", "has")
emit(("5.6", "5.10"),
f"""Onset near: {q('5.6',0,2)}, an inferential opening with the courage verb (EXTRACTED). Onset far: the God-predication closed at {q('5.5',8,15)} (EXTRACTED); onset seam grade B (see W1-16). Inside: the sentence begun at 5:6 is interrupted by {q('5.7',0,6)} and restarted with a finite form of the same verb, {q('5.8',0,1)} (EXTRACTED: RP sets dashes at the end of 5:6 and of 5:7); the row holds the broken sentence whole. The at-home and away pair runs through 5:6, 5:8 and 5:9 (MEASURED: forms at {vl(hits(HOME,'5.6','5.10'))}), and {q('5.9',0,2)} draws the practical aim, to be pleasing (EXTRACTED). Close near: the aim is grounded in the judgment seat, {q('5.10',0,10)}, ending on the pair {q('5.10',21,24)}, {stop('5.10')} (EXTRACTED). Close far: {q('5.11',0,7)} turns with an inferential particle from what all must face to what the writers do, and brings back the readers, {q('5.11',14,17)} (EXTRACTED); second-person plural pronoun forms (hymeis, hymon, hymin, hymas) number {cnt(YOU,'4.16','5.10','eq')} in 4:16-5:10 and {cnt(YOU,'5.11','5.13','eq')} in 5:11-13 (MEASURED). Close seam grade B: the disclosure verb crosses the seam (forms containing phaner- at {vl(phan)}, MEASURED) and 5:11 infers from 5:10, so the far face leans back; the cut rests on the return of the readers and of the writers' self-defence (INFERRED).""",
[f"{W('5.6','5.10')} of good courage; at home and away; aiming to please; the judgment seat of Christ",
 f"{q('5.6',0,2)} [WARRANT-onset:near] inferential opening with the courage verb",
 f"{q('5.5',8,15)} [WARRANT-onset:far] God-predication closing the previous row",
 f"{q('5.8',0,1)} resumption of the broken sentence, inside the row",
 f"{q('5.10',0,10)} [WARRANT-close:near] the judgment seat",
 f"{q('5.10',21,24)} [WARRANT-close:near] closing pair, full stop",
 f"{q('5.11',0,7)} [WARRANT-close:far] the writers' persuading; readers return"],
f"""Move the close back to 5:9/5:10 and let 5:10 open the next row, since the fear of {q('5.11',2,4)} is the fear of the judgment seat (INFERRED) and the disclosure verb links 5:10 and 5:11 (MEASURED above). Not taken (INFERRED): 5:10 has the grounding particle as its second word (EXTRACTED: {q('5.10',0,1)}) and gives the reason for the aim of 5:9, and its subject is all, whereas 5:11 narrows to the writers and their hearers; the inferential particle of 5:11 presupposes a completed statement behind it. The wider rival, 5:1-10 as one row, is treated under W1-16.""",
"Confession of confidence with an eschatological ground (judgment seat)", "confidence_statement", P3, "medium",
"""Anacoluthon with parenthesis (5:6-8); faith and sight antithesis; at-home and away word-play in three verses; either-or pairs at 5:9 and 5:10; judgment-seat saying (EXTRACTED). Witness pair at 5:10: the last word of the verse differs in SBLGNT under a sign (see the disclosure below); the close does not depend on it.""")

# ================= W1-18  5:11-17 =================
gar3 = second("γαρ", "5.11", "5.17")
assert cnt(RECON, "1.1", "5.17") == 0
emit(("5.11", "5.17"),
f"""Onset near: {q('5.11',0,7)}, with the hope of being disclosed {q('5.11',14,17)} (EXTRACTED). Onset far: the judgment-seat saying closed at {q('5.10',21,24)} (EXTRACTED); onset seam grade B (see W1-17). Inside: a chain of grounds in RP (verses whose second word is gar: {vl(gar3)}, MEASURED; the staged SBLGNT lacks the particle at 5:12, see the disclosure): the denial of self-commendation, {q('5.12',0,4)}, echoing {q('3.1',0,3)}; then {q('5.14',0,6)} with the judgment that one died for all; then two consequences each opened by the same result particle, {q('5.16',0,4)} and {q('5.17',0,6)} (EXTRACTED). WEB runs 5:14-15 as two sentences and starts a paragraph at 5:16; the row holds the grounds and their consequences together. Close near: {q('5.17',7,11)}, ending in RP on {q('5.17',11,14)}, {stop('5.17')} (EXTRACTED). Close far: {q('5.18',0,5)} names God as source and begins the reconciliation word-group, which has no form in 1:1-5:17 and {cnt(RECON,'5.18','5.21')} forms in 5:18-21 (MEASURED, forms beginning katalla-). Close seam grade C: in RP the far face begins with the very words that end the near face, a catchword tie across the seam that counts against it (EXTRACTED; the staged SBLGNT ends 5:17 without those words, so the tie is an RP feature and the seam is not argued from it either way). The cut rests on the new word-group and on the change of grammatical subject from the writers and anyone in Christ to God (INFERRED).""",
[f"{W('5.11','5.17')} we persuade; the love of Christ compels; one died for all; new creation",
 f"{q('5.11',0,7)} [WARRANT-onset:near] inferential opening on the fear of the Lord",
 f"{q('5.10',21,24)} [WARRANT-onset:far] close of the judgment-seat saying",
 f"{q('5.14',0,6)} the love of Christ, inside the row",
 f"{q('5.17',7,11)} [WARRANT-close:near] old things passed, new come",
 f"{q('5.18',0,5)} [WARRANT-close:far] God as source; reconciliation word-group begins"],
f"""Take 5:11-21 as one row (the strategy's orientation runs reconciliation from 5:11 to 6:2): the catchword tie at 5:17/5:18 in RP (EXTRACTED above) and the light particle of 5:18 make the far face a continuation. This is a serious rival. Not taken (INFERRED): 5:11-17 argues the writers' motive from Christ's death and ends in two result clauses, while 5:18-21 is a self-contained statement of God's reconciling act and the embassy that follows, marked by a word-group found nowhere before it in this part (MEASURED). Two cuts inside the row are also declined: 5:13/5:14, because 5:14 grounds 5:13 by its particle and the participle of {q('5.14',7,8)} depends on the pronoun before it (INFERRED parse); and 5:15/5:16 (a WEB paragraph), because the result particle of 5:16 draws its consequence from 5:14-15.""",
"Apologetic argument from motive: fear of the Lord, love of Christ, and the new creation", "apologetic_argument", P3, "medium_low",
"""Persuasion and disclosure; denial of self-commendation (compare 3:1); boast vocabulary at 5:12; either-or pair at 5:13; one-for-all formula; twin result clauses; old and new antithesis with an attention particle (EXTRACTED). Witness pair: the staged SBLGNT differs at quoted places in 5:12 and 5:17; the disclosures below give its words, and the close-seam note above states what the 5:17 difference does to the catchword tie.""")

# ================= W1-19  5:18-21 =================
assert cnt(RECON, "6.1", "6.2") == 0 and cnt(RECON, "5.18", "5.21") == 5
emit(("5.18", "5.21"),
f"""Onset near: {q('5.18',0,5)} with the first reconciliation participle, {q('5.18',6,9)} (EXTRACTED). Onset far: the new-creation statement closed at {q('5.17',7,11)} (EXTRACTED); onset seam grade C (see W1-18). Inside: two parallel gifts to the writers, {q('5.18',13,19)} and {q('5.19',15,22)}; the embassy drawn from them, {q('5.20',0,3)}; and the appeal itself, {q('5.20',10,15)} (EXTRACTED). The reconciliation word-group has {cnt(RECON,'5.18','5.21')} forms, at {vl(hits(RECON,'5.18','5.21'))} (MEASURED). WEB runs 5:18-19 as one sentence across a semicolon and starts a paragraph at 5:20. Close near: a statement of God's act in Christ and its purpose, {q('5.21',0,8)} and {q('5.21',9,15)}, {stop('5.21')} (EXTRACTED); in RP it grounds the appeal by a particle in second place, which the staged SBLGNT lacks (see the disclosure). Close far: {q('6.1',0,3)} continues the entreaty with the verb stem of {q('5.20',7,7)}, and a scripture citation follows at 6:2; the reconciliation word-group has no form in 6:1-2 (MEASURED). Close seam grade C: this close is the W1/W2 part boundary fixed by the strategy, and on the Greek the appeal that begins at 5:20 runs on into 6:1-2: the far face opens with a participle and a connecting particle, and its working-together has no stated partner unless God of 5:20-21 is understood (INFERRED). For the seam: the purpose clause and full stop of 5:21, and the end of the reconciliation word-group (MEASURED). No WEB sentence is divided, so the row is not flagged as a continuation; the seam is reported to the orchestrator as the least secure in the part.""",
[f"{W('5.18','5.21')} God reconciled us through Christ; ambassadors; be reconciled; he made him sin for us",
 f"{q('5.18',0,5)} [WARRANT-onset:near] God as source",
 f"{q('5.17',7,11)} [WARRANT-onset:far] close of the new-creation statement",
 f"{q('5.20',10,15)} the appeal, inside the row",
 f"{q('5.21',9,15)} [WARRANT-close:near] purpose clause, full stop",
 f"{q('6.1',0,3)} [WARRANT-close:far] the entreaty continues (outside this part)"],
f"""Close the row at 6:2 instead, making 5:18-6:2 (or 5:20-6:2 after a cut at 5:19/5:20, where WEB paragraphs and an inferential particle stands: {q('5.20',0,2)}) one appeal with its scripture. On the evidence above this is at least as strong as the seam taken (INFERRED), and it cannot be carried out inside this part, whose last verse is 5:21 by assignment; it is handed to the orchestrator and the reviewer. The cut at 5:19/5:20 is declined within the part (INFERRED): the embassy of 5:20 is inferred from the two gifts of 5:18-19, and 5:21 returns to God's act, so 5:18-21 moves from God's act to the appeal and back to God's act.""",
"Kerygmatic statement of reconciliation with ambassadorial appeal", "kerygmatic_appeal", P3, "low",
"""Reconciliation word-group in five forms; parallel clauses on the ministry and the word of reconciliation; ambassador image; God entreating through the writers; imperative appeal; exchange formula of sin and righteousness (EXTRACTED). Witness pair: the staged SBLGNT differs at the quoted opening of 5:21 under a sign (see the disclosure below); its sign at 5:18 falls outside every quotation in this row.""")

# ================= verify and write =================
def main():
    flat = []
    for r in ROWS:
        m = re.fullmatch(r"2Cor\.(\d+)\.(\d+)-2Cor\.(\d+)\.(\d+)", r["span"])
        a, b = (int(m.group(1)), int(m.group(2))), (int(m.group(3)), int(m.group(4)))
        ks = [k for k in sorted(WEB) if a <= k <= b]
        flat += ks
        last = WEB[b].rstrip().rstrip("”’\"'").rstrip()
        if last[-1] not in ".?!" and not r["continuation"]:
            sys.exit(f"{r['decision_id']} ends on WEB {b} without sentence end and no continuation flag")
    want = [k for k in sorted(WEB) if (1, 1) <= k <= (5, 21)]
    if flat != want:
        sys.exit("spans do not tile 1:1-5:21 exactly once in order")
    OUT.write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in ROWS), encoding="utf-8")
    print(f"wrote {len(ROWS)} rows, {len(flat)} verses tiled 1:1-5:21 in order; all closes end a WEB sentence")
    for r in ROWS: print(r["decision_id"], r["span"], r["confidence"])

if __name__ == "__main__":
    main()
