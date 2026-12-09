#!/usr/bin/env python3
"""Writer W1 build: Galatians 1:1-2:21 (T737). Every Greek word in a row is sliced from the staged
witness by word index (q = RP, s = SBLGNT); every count is computed and asserted here. Refuses to write on a failed assert."""
import json, re, sys, unicodedata, difflib
from pathlib import Path
HERE = Path(__file__).resolve().parent
SRC = HERE.parent
OUT = HERE / "W1.jsonl"

def load(name):
    d = {}
    for line in (SRC / f"Gal_{name}.txt").read_text(encoding="utf-8").splitlines():
        ref, _, t = line.partition("\t"); _, c, v = ref.split("."); d[(int(c), int(v))] = t
    return d
RP, SBL, WEB = load("rp"), load("sbl"), load("web")
KEYS = sorted(RP)
SIGNS = "⸀⸁⸂⸃⸄⸅"
PUNCT = ",.;·:-·—"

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
    USED.append((r, a, b)); return f"rp:Gal.{r} {sl(RP, r, a, b)}"
def s(r, a, b):
    return f"sbl:Gal.{r} {sl(SBL, r, a, b)}"

def rng(a, b):
    return [k for k in KEYS if key(a) <= k <= key(b)]
def hits(keys, a, b, mode="starts"):
    out = []
    for k in rng(a, b):
        for w in RP[k].split():
            n = norm(w)
            if any((mode == "starts" and n.startswith(x)) or (mode == "eq" and n == x) for x in keys):
                out.append(k)
    return out
def cnt(keys, a, b, mode="starts"):
    return len(hits(keys, a, b, mode))
def vl(ks):
    seen = []
    for k in ks:
        if k not in seen: seen.append(k)
    return ", ".join(f"{c}:{v}" for c, v in seen) if seen else "none"
def stop(r):
    assert RP[key(r)].endswith("."), r
    return "with the RP full stop"
def ends(r, ch):
    assert RP[key(r)].endswith(ch), (r, RP[key(r)][-3:])
    return True
def first_word(r):
    return norm(RP[key(r)].split()[0])
def second_word(r):
    return norm(RP[key(r)].split()[1])
B0, B1 = "1.1", "6.18"      # whole book
P0, P1_ = "1.1", "2.21"     # this part

# ---- search keys (accent-stripped; never written into a row) ----
GOSP = ("ευαγγελ", "ευηγγελ"); MAN = ("ανθρωπ",); REVEAL = ("αποκαλυ",); THANK = ("ευχαριστ",)
JUDAISM = ("ιουδαισμ",); PERSEC = ("διωκ", "εδιωκ"); RAVAGE = ("πορθ", "επορθ"); JERUS = ("ιεροσολυμ",)
REPUTED = ("δοκου",); CIRC = ("περιτομ", "περιτμη", "περιτεμν"); JUST = ("δικαι",); LAW = ("νομ",)
IOUD = ("ιουδαι",); DIED = ("απεθαν",); YOU = ("υμεισ", "υμων", "υμιν", "υμασ"); LIVE = ("ζω", "ζη", "ζησ", "ζησω"); FAITH = ("πιστ", "επιστ")

# ---- censuses, asserted ----
EPEITA = hits(("επειτα",), B0, B1, "eq")
assert EPEITA == [(1, 18), (1, 21), (2, 1)] and all(norm(RP[k].split()[0]) == "επειτα" for k in EPEITA)
ANATH = hits(("αναθεμα",), B0, B1, "eq"); assert ANATH == [(1, 8), (1, 9)]
AMEN = hits(("αμην",), B0, B1, "eq"); assert AMEN == [(1, 5), (6, 18)]
ADELPHOI_PART = hits(("αδελφοι",), P0, P1_, "eq"); assert ADELPHOI_PART == [(1, 2), (1, 11)]
ADELPHOI_BOOK = hits(("αδελφοι",), B0, B1, "eq")
GNORIZ = hits(("γνωριζ",), B0, B1); assert GNORIZ == [(1, 11)]
THAUM = hits(("θαυμαζ",), B0, B1); assert THAUM == [(1, 6)]
assert cnt(THANK, B0, B1) == 0
assert hits(JUDAISM, B0, B1) == [(1, 13), (1, 14)]
assert hits(PERSEC, P0, P1_) == [(1, 13), (1, 23)] and hits(RAVAGE, B0, B1) == [(1, 13), (1, 23)]
assert hits(JERUS, B0, B1) == [(1, 17), (1, 18), (2, 1)]
assert hits(REVEAL, P0, P1_) == [(1, 12), (1, 16), (2, 2)]
assert hits(REPUTED, P0, P1_) == [(2, 2), (2, 6), (2, 6), (2, 9)]
assert cnt(CIRC, "1.1", "2.2") == 0 and hits(CIRC, "2.3", "2.21") == [(2, 3), (2, 7), (2, 8), (2, 9), (2, 12)]
assert cnt(JUST, "1.1", "2.15") == 0 and hits(JUST, "2.16", "2.21") == [(2, 16), (2, 16), (2, 16), (2, 17), (2, 21)]
assert cnt(LAW, "1.1", "2.15") == 0 and hits(LAW, "2.16", "2.21") == [(2, 16), (2, 16), (2, 16), (2, 19), (2, 19), (2, 21)]
assert cnt(YOU, "2.6", "2.21", "eq") == 0 and hits(YOU, "2.1", "2.5", "eq")[-1] == (2, 5) and (3, 1) in hits(YOU, "3.1", "3.1", "eq")
assert hits(("εγω",), P0, P1_, "eq") == [(1, 12), (2, 19), (2, 20)]
assert hits(("ημεισ",), P0, P1_, "eq") == [(1, 8), (2, 9), (2, 15), (2, 16)]
assert hits(("αρτι",), B0, B1, "eq") == [(1, 9), (1, 10), (4, 20)]
assert hits(("ποτε",), P0, P1_, "eq") == [(1, 13), (1, 23), (1, 23), (2, 6)]
HOTE_DE = [k for k in rng(B0, B1) if first_word(f"{k[0]}.{k[1]}") == "οτε" and second_word(f"{k[0]}.{k[1]}") == "δε"]
assert HOTE_DE == [(1, 15), (2, 11), (4, 4)]
assert hits(IOUD, "2.11", "2.21") == [(2, 13), (2, 14), (2, 14), (2, 14), (2, 15)]
assert hits(LIVE, P0, P1_, "eq") == [(2, 14), (2, 19), (2, 20), (2, 20), (2, 20), (2, 20)]
assert hits(DIED, P0, P1_) == [(2, 19), (2, 21)]
def phrase(a, b, seq):
    out = []
    for k in rng(a, b):
        n = [norm(w) for w in RP[k].split()]
        for i in range(len(n) - len(seq) + 1):
            if all(n[i + j].startswith(seq[j]) for j in range(len(seq))): out.append(k)
    return out
TRUTH_GOSPEL = phrase(B0, B1, ("αληθει", "του", "ευαγγελιου")); assert TRUTH_GOSPEL == [(2, 5), (2, 14)]
WORKS_LAW = phrase(P0, P1_, ("εργων", "νομου")); assert WORKS_LAW == [(2, 16)] * 3
FIRST_STOP = next(k for k in KEYS if "." in RP[k]); assert FIRST_STOP == (1, 5)
STOPS_2_1_10 = [k for k in rng("2.1", "2.10") if RP[k].endswith(".")]; assert STOPS_2_1_10 == [(2, 2), (2, 5), (2, 10)]
assert all("." not in RP[k][:-1] for k in rng("2.1", "2.10"))
STOPS_1_13_17 = [k for k in rng("1.13", "1.17") if "." in RP[k]]; assert STOPS_1_13_17 == [(1, 14), (1, 17)]
for r, ch in (("1.1", ","), ("1.2", "·"), ("1.3", ","), ("1.4", "·"), ("1.15", ","), ("1.16", "·"), ("1.22", "·"),
              ("2.3", "·"), ("2.4", "·"), ("2.6", "·"), ("2.7", "-"), ("2.8", "-"), ("2.9", "·"), ("2.15", ","), ("2.14", ";")):
    ends(r, ch)
# WEB quotation marks around 2:14-2:21
assert WEB[(2, 14)].count("“") == 1 and WEB[(2, 14)].count("”") == 0
assert WEB[(2, 15)].startswith("“") and WEB[(2, 21)].rstrip().endswith("”")
assert sum(WEB[k].count("”") for k in rng("2.14", "2.20")) == 0
# SBLGNT verse division at 2:19/2:20
assert norm(RP[(2, 20)].split()[1]) == "συνεσταυρωμαι" and norm(SBL[(2, 19)].split()[10]) == "συνεσταυρωμαι"
assert SBL[(1, 11)].endswith("·") and RP[(1, 11)].endswith(".")
assert cnt(FAITH, '2.16', '2.16') == 3
assert norm(RP[(1, 11)].split()[1]) == "δε" and norm(SBL[(1, 11)].split()[1]) == "γαρ"

# ---- WEB paragraph starts ----
PARA = set(); ch = None; flag = False
for line in (SRC / "Gal_web_paras.txt").read_text(encoding="utf-8").splitlines():
    m = re.match(r"=+ GALATIANS (\d+)", line)
    if m: ch = int(m.group(1)); continue
    if line.strip() == "¶": flag = True; continue
    m = re.match(r"(\d+) ", line)
    if m and flag: PARA.add((ch, int(m.group(1)))); flag = False
assert (1, 1) in PARA and (2, 15) in PARA

def disclosure(r, a, b):
    """SBLGNT words standing where RP words a..b of verse r stand; None when identical and sign-free.
    Search order: the quoted words contiguous in the same SBLGNT verse; then in the previous or next verse
    (verse division differs at 2:19/2:20); then a word alignment of the two verses."""
    k = key(r)
    rw = RP[k].split(); rn = [norm(w) for w in rw]; want = rn[a:b + 1]
    def contiguous(kk):
        sn = [norm(w) for w in SBL[kk].split()]
        for i in range(len(sn) - len(want) + 1):
            if sn[i:i + len(want)] == want: return i, i + len(want) - 1
        return None
    kk, hit = k, contiguous(k)
    if hit is None:
        i = KEYS.index(k)
        for nk in ([KEYS[i - 1]] if i else []) + ([KEYS[i + 1]] if i + 1 < len(KEYS) else []):
            if contiguous(nk): kk, hit = nk, contiguous(nk); break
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
    return f"rp:Gal.{r} {sl(RP, r, a, b)} against sbl:Gal.{c}.{v} {text}"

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
    notes += " Counts in this row are by script (W1_build.py) over the staged RP text on word forms lower-cased with accents removed; stems and forms are named in Latin letters, and a count of a named form or stem counts those letter-strings only, with no morphology layer behind it."
    if disc:
        notes += (" SBLGNT disclosures, generated by collating the staged pair at every RP quotation in this row "
                  "(given wherever the SBLGNT words at that place differ once accents, case and punctuation are ignored, or carry a critical sign): "
                  + "; ".join(disc) + ".")
    else:
        notes += " No RP quotation in this row falls where the staged SBLGNT differs or carries a critical sign (MEASURED by the same collation)."
    sv = [k for k in ks if any(ch in SBL[k] for ch in SIGNS)]
    notes += (" Critical-sign verses of the staged SBLGNT inside the span, as bare locations (variant content beyond what the two staged texts show is UNAVAILABLE, no apparatus staged): "
              + (", ".join(f"Gal.{c}.{v}" for c, v in sv) if sv else "none") + ".")
    inner = [k for k in ks[1:] if k in PARA]
    notes += (f" WEB paragraph starts inside the span after its first verse (MEASURED, Gal_web_paras.txt): {vl(inner)}; "
              f"the onset verse {'is' if ks[0] in PARA else 'is not'} a WEB paragraph start; no WEB paragraph mark is used as a warrant.")
    ROWS.append({
        "decision_id": f"W1-{n}", "book": "Gal", "model_id": "M8_fable", "writer_part": "W1",
        "span": f"Gal.{a}-Gal.{b}", "boundary_rationale": rationale.strip(), "boundary_evidence_refs": refs,
        "strongest_rejected_alternative": rejected.strip(), "literature_type_guess": lit, "unit_type": unit,
        "parent_collection": parent, "confidence": conf, "device_notes": notes,
        "wj_or_red_letter_considered": False, "frontier_flag_considered": False, "non_authorizing": True,
        "language": "G", "continuation": continuation})

P1, P2, P3 = "P01 (Opening)", "P02 (Rebuke and thesis)", "P03 (Autobiographical defence)"
W = lambda a, b: f"web:Gal.{a}-Gal.{b}"

# ================= W1-1  1:1-5 =================
emit(("1.1", "1.5"),
f"""Onset near: the letter begins with the sender formula {q('1.1',0,1)}, at once qualified by a double denial and its counter, {q('1.1',2,7)} and {q('1.1',8,11)} (EXTRACTED); onset seam grade A, the letter opening. Inside: co-senders {q('1.2',0,5)}, addressees {q('1.2',6,9)}, the greeting {q('1.3',0,3)}, a participial expansion on Christ, {q('1.4',0,2)}, and a relative clause of praise (EXTRACTED). The five verses are one unbroken period in the staged RP: 1:1 and 1:3 end with a comma, 1:2 and 1:4 with a raised point, and the first full stop of the book stands in 1:5 (MEASURED). Close near: the doxology {q('1.5',0,7)} and its {q('1.5',8,8)}, {stop('1.5')} (EXTRACTED); the form amen stands in RP Galatians at {vl(AMEN)} only (MEASURED). Close far: {q('1.6',0,4)}, a verb of astonishment turned on the readers' conduct, opens a new speech act (EXTRACTED; that it is a rebuke is INFERRED). Close seam grade A: a doxology with its amen on the near face, a new main verb with no connective on the far face (INFERRED from the EXTRACTED forms).""",
[f"{W('1.1','1.5')} sender, co-senders, addressees, greeting, doxology",
 f"{q('1.1',0,1)} [WARRANT-onset:near] sender formula heads the letter",
 f"{q('1.2',6,9)} addressees",
 f"{q('1.3',0,3)} greeting formula, inside the row",
 f"{q('1.5',0,7)} [WARRANT-close:near] doxology",
 f"{q('1.5',8,8)} [WARRANT-close:near] closing amen, full stop",
 f"{q('1.6',0,4)} [WARRANT-close:far] verb of astonishment opens the rebuke"],
f"""Cut at 1:2/1:3, giving a prescript row (1:1-2) and a greeting-with-doxology row (1:3-5), as 2 Corinthians was cut between its prescript and its blessing. Not taken (MEASURED and INFERRED): RP sets no full stop before 1:5 (MEASURED), the greeting has no finite verb of its own and hangs on the sender-to-addressee line, and 1:4-5 are a participle and a relative clause attached to the last name of the greeting (INFERRED, the writer's parse); a cut would divide one period. The other rival, joining 1:6-10 to the opening, is declined because the amen closes a form and 1:6 starts another (EXTRACTED above).""",
"Pauline letter prescript expanded with a Christological clause and a doxology", "prescript", P1, "high",
f"""Sender formula with a not-but antithesis on the source of the apostleship; co-senders; plural addressees; grace-and-peace greeting; self-giving formula; doxology with amen (EXTRACTED). The form adelphoi stands in this part at {vl(ADELPHOI_PART)} (MEASURED): at 1:2 it is the co-sender phrase with article and the word for all (INFERRED: a naming form, not an address), at 1:11 it is set off by commas after the pronoun of the readers (INFERRED: an address). The man-stem (anthrop-) has {cnt(MAN,'1.1','1.1')} forms in 1:1 and returns at {vl(hits(MAN,'1.6','1.12'))} (MEASURED). Witness pair: the staged SBLGNT signs lie in 1:3 and 1:4; the greeting quotation and the Christ-clause quotation do not cross them, and the quoted doxology differs in SBLGNT only in punctuation and the capital of the amen (EXTRACTED: {s('1.5',0,8)}).""")

# ================= W1-2  1:6-10 =================
emit(("1.6", "1.10"),
f"""Onset near: {q('1.6',0,4)} (EXTRACTED); the astonishment stem (thaumaz-) stands in RP Galatians only here (MEASURED), and no form beginning eucharist- stands anywhere in RP Galatians (MEASURED), so the letter passes from prescript to rebuke with no thanksgiving between (INFERRED). Onset far: the prescript closed on {q('1.5',8,8)} (EXTRACTED). Onset seam grade A. Inside: the charge is desertion to {q('1.6',12,14)}, corrected at once by {q('1.7',0,3)} (EXTRACTED); the gospel word-group (euangel-, euengel-) has {cnt(GOSP,'1.6','1.9')} forms in 1:6-9 (MEASURED). Two conditional curses follow, each ending on the same two words, {q('1.8',14,15)} and {q('1.9',13,14)}, the second introduced as a repetition by {q('1.9',0,5)} (EXTRACTED); the form anathema stands in RP Galatians at {vl(ANATH)} only (MEASURED). 1:10 is tied to the curse by its opening {q('1.10',0,1)}, which takes up the adverb of {q('1.9',3,3)} (EXTRACTED; the form arti stands in this part at 1:9 and 1:10 only, MEASURED). Close near: two questions and an unreal condition, ending {q('1.10',16,20)}, {stop('1.10')} (EXTRACTED). Close far: the disclosure formula {q('1.11',0,3)} with its address to the readers (EXTRACTED; the stem gnoriz- stands in RP Galatians only here, MEASURED). Close seam grade B: the formula with its address is a unit-opening device, but 1:10 also leans forward, since the man-stem (anthrop-) has {cnt(MAN,'1.10','1.10')} forms in 1:10 and {cnt(MAN,'1.11','1.12')} in 1:11-12 and none in 1:6-9 ({cnt(MAN,'1.6','1.9')}, MEASURED). The seam does not rest on the particle of 1:11, which differs in the staged pair (see device notes).""",
[f"{W('1.6','1.10')} astonishment at desertion; no other gospel; double curse; pleasing men or God",
 f"{q('1.6',0,4)} [WARRANT-onset:near] verb of astonishment, no thanksgiving",
 f"{q('1.5',8,8)} [WARRANT-onset:far] amen closed the prescript",
 f"{q('1.8',14,15)} first curse formula, inside the row",
 f"{q('1.9',13,14)} second curse formula, inside the row",
 f"{q('1.10',0,1)} adverb of 1:9 taken up with a grounding particle: 1:10 held to the curse",
 f"{q('1.10',16,20)} [WARRANT-close:near] unreal condition ends the self-defence, full stop",
 f"{q('1.11',0,3)} [WARRANT-close:far] disclosure formula with address"],
f"""Close the rebuke at 1:9 on the second curse and let 1:10 open the defence (1:10-12): the man-stem joins 1:10 to 1:11-12 and is absent from 1:6-9 (MEASURED above), and WEB starts a paragraph at 1:10. A serious rival. Not taken (INFERRED): 1:10 opens with the adverb of 1:9 and a grounding particle (EXTRACTED: {q('1.10',0,1)}), so it gives the reason for the severity just shown, and the formula at 1:11 is the stronger opening device of the two; on this reading 1:10 is the hinge that ends the rebuke by turning to the speaker. A reviewer who weighs the shared stem above the adverb and the formula could fairly move the seam to 1:9/1:10.""",
"Epistolary rebuke in place of a thanksgiving, with a double conditional curse", "rebuke", P2, "medium",
f"""Astonishment formula; correction of the speaker's own phrase at 1:6-7; double conditional anathema with an announced repetition; pair of rhetorical questions; unreal condition; the title of slave of Christ (EXTRACTED). Witness pair: at 1:10 the staged SBLGNT lacks the particle after the conditional ({s('1.10',11,13)}, under a sign); at 1:11 it reads a different particle under a sign ({s('1.11',0,1)}) where RP has {q('1.11',0,1)}. On the SBLGNT reading 1:11 is tied back as a ground, which strengthens the rival seam at 1:9/1:10 and weakens neither face of 1:5/1:6; the disclosure formula and its address stand in both texts.""")

# ================= W1-3  1:11-12 =================
emit(("1.11", "1.12"),
f"""Onset near: the disclosure formula with its address, {q('1.11',0,3)}, and its object, {q('1.11',4,9)} (EXTRACTED). Onset far: the rebuke closed on the unreal condition {q('1.10',16,20)} (EXTRACTED). Onset seam grade B (see W1-2). Inside: the thesis {q('1.11',10,14)}, grounded by a denial in two members and a counter-statement: {q('1.12',0,6)}, {q('1.12',7,8)}, {q('1.12',9,13)} (EXTRACTED). The pattern of the letter's first verse returns: there {q('1.1',2,7)} and {q('1.1',8,11)}, here a denial of human source countered by the same proper name (EXTRACTED for the words; that 1:12 answers 1:1 is INFERRED). Close near: {q('1.12',9,13)}, {stop('1.12')} (EXTRACTED). Close far: {q('1.13',0,5)} appeals to what the readers have heard and turns to the speaker's past, marked by the enclitic adverb of time (EXTRACTED; the form pote stands in this part at {vl(hits(('ποτε',),P0,P1_,'eq'))}, MEASURED). Close seam grade C: the second word of 1:13 is a grounding particle, so syntax joins the faces; the cut is one of form, a stated thesis on the near face and a narrative in its support on the far face (INFERRED). The thesis is kept apart because the narrative it heads runs beyond 1:13-17: the revelation stem (apokaly-) stands at {vl(hits(REVEAL,P0,P1_))} (MEASURED), in three different rows.""",
[f"{W('1.11','1.12')} the gospel is not according to man; received through revelation of Jesus Christ",
 f"{q('1.11',0,3)} [WARRANT-onset:near] disclosure formula with address",
 f"{q('1.10',16,20)} [WARRANT-onset:far] close of the rebuke",
 f"{q('1.11',10,14)} the thesis, inside the row",
 f"{q('1.12',9,13)} [WARRANT-close:near] counter-statement completes the antithesis, full stop",
 f"{q('1.13',0,5)} [WARRANT-close:far] appeal to what the readers heard; past narrative begins"],
f"""Take 1:11-17 as one row: 1:13 is joined by a grounding particle (EXTRACTED), and the call account ends by taking up the thesis word, {q('1.16',0,3)} against {q('1.12',10,11)} (EXTRACTED), so thesis and first proof could stand together. A serious rival. Not taken (INFERRED): the thesis is proved by the whole series of episodes, not by the first alone (the revelation stem returns at 2:2, MEASURED above, and the denial of human instruction is argued again at 2:6), so binding it to 1:13-17 would make a heading into part of one paragraph; and 1:11-12 is complete as a statement, a formula, a thesis and its ground closed by a full stop. The smaller rival, 1:10-12 as a row, is treated under W1-2.""",
"Disclosure formula stating the thesis of the autobiographical defence", "thesis_statement", P3, "medium",
f"""Disclosure formula; address to the readers; cognate object (the gospel that was gospelled); not-nor-but antithesis recalling 1:1 (EXTRACTED). The form adelphoi stands in RP Galatians at {vl(ADELPHOI_BOOK)} (MEASURED, that exact form only; other case forms of the word are not in this count); whether each is an address is the writer's reading (INFERRED), and at 1:2 it is not. Witness pair: the second word of 1:11 differs ({s('1.11',0,1)}, under a sign); see W1-2 for what that does to the seam before this row. The staged SBLGNT also ends 1:11 with a raised point where RP has a full stop (EXTRACTED), which joins the two verses of this row more closely and touches no seam.""")

# ================= W1-4  1:13-17 =================
emit(("1.13", "1.17"),
f"""Onset near: {q('1.13',0,5)}, with the sphere named, {q('1.13',6,8)} (EXTRACTED); the noun stem ioudaism- stands in RP Galatians at 1:13 and 1:14 only (MEASURED). Onset far: the thesis closed at {q('1.12',9,13)} (EXTRACTED). Onset seam grade C (see W1-3). Inside, first the former life in three verbs, {q('1.13',12,12)}, {q('1.13',18,18)}, {q('1.14',1,1)}, closed by a full stop at the end of 1:14; then the turn, {q('1.15',0,4)} (EXTRACTED). 1:15-17 is one period in the staged RP (1:15 ends with a comma, 1:16 with a raised point; full stops in 1:13-17 stand in {vl(STOPS_1_13_17)} only, MEASURED): the temporal clause with its infinitive, {q('1.16',0,3)}, governs the main clause {q('1.16',12,17)}, continued by {q('1.17',0,3)} (INFERRED, the writer's parse of EXTRACTED words). Close near: the itinerary away from Jerusalem, {q('1.17',9,12)} and {q('1.17',13,17)}, {stop('1.17')} (EXTRACTED). Close far: {q('1.18',0,6)}, the sequence adverb with an interval of years and a journey (EXTRACTED); the form epeita stands in RP Galatians at {vl(EPEITA)} only, each time as the first word of its verse (MEASURED). Close seam grade A: a completed itinerary on the near face, the book's own sequence marker with a time notice and no connective particle on the far face (INFERRED). The far face repeats the verb and place of {q('1.17',1,3)}; that is a catchword across the seam (denied there, affirmed here), not a shared clause (INFERRED).""",
[f"{W('1.13','1.17')} former life in Judaism; God's good pleasure to reveal his Son; Arabia and Damascus",
 f"{q('1.13',0,5)} [WARRANT-onset:near] appeal to what the readers heard; former conduct",
 f"{q('1.12',9,13)} [WARRANT-onset:far] close of the thesis",
 f"{q('1.15',0,4)} the turn inside the row",
 f"{q('1.16',12,17)} main clause of the period 1:15-17",
 f"{q('1.17',13,17)} [WARRANT-close:near] return to Damascus, full stop",
 f"{q('1.18',0,6)} [WARRANT-close:far] sequence adverb with interval; first journey to Jerusalem"],
f"""Cut at 1:14/1:15, giving the former life (1:13-14) and the call (1:15-17) as two rows: RP sets a full stop at the end of 1:14 (MEASURED), and 1:15 opens with the same two words that open the Antioch row at 2:11 (verses of RP Galatians whose first two words are hote de: {vl(HOTE_DE)}, MEASURED). Not taken (INFERRED): at 1:15 the two words set a then against the once of 1:13 inside a single before-and-after account, with the same speaker, no change of place and no new audience, whereas at 2:11 they bring a new person to a new place; the former life is told only as the foil of the call, and neither half is a unit of the defence without the other. The frame rival, 1:13-24 as one row on the persecute and ravage stems of 1:13 and 1:23, is treated under W1-6.""",
"Autobiographical narrative: former life and divine call (before-and-after account)", "autobiographical_narrative", P3, "medium",
f"""Appeal to the readers' knowledge; three verbs of the former life; comparison with contemporaries; call language (set apart from the womb, called through grace); purpose clause of preaching among the nations; denial of consultation and of a Jerusalem journey; itinerary (EXTRACTED). The persecute stem (diok-, ediok-) stands in this part at {vl(hits(PERSEC,P0,P1_))} and the ravage stem (porth-, eporth-) in RP Galatians at {vl(hits(RAVAGE,B0,B1))} (MEASURED): the report of the Judean assemblies at 1:23 echoes 1:13. Forms beginning ierosolym- stand in RP Galatians at {vl(hits(JERUS,B0,B1))} (MEASURED). Witness pair: at 1:15 the staged SBLGNT has no explicit divine subject (see the disclosure below); the turn rests on the two opening words, which stand in both texts.""")

# ================= W1-5  1:18-20 =================
emit(("1.18", "1.20"),
f"""Onset near: {q('1.18',0,6)}, the first of the three verse-initial epeita of the book ({vl(EPEITA)}, MEASURED), with an interval, a journey and a purpose, {q('1.18',7,8)} (EXTRACTED). Onset far: the call account closed on {q('1.17',13,17)} (EXTRACTED). Onset seam grade A. Inside: the length of the stay, {q('1.18',9,14)}, and the limit of the contacts, {q('1.19',0,5)} with one exception, {q('1.19',6,12)} (EXTRACTED). Close near: an oath formula on what is being written, {q('1.20',0,3)} and {q('1.20',4,10)}, {stop('1.20')} (EXTRACTED). Close far: the second epeita, {q('1.21',0,9)}, moves the speaker to other regions (EXTRACTED). Close seam grade B: the far face opens on the same sequence marker that opens this row and the next visit (MEASURED above), and the near face ends on an asseveration; but the oath's object is a neuter relative with no stated limit, so the text does not say that it covers this visit only (INFERRED), and 1:21-24 goes on serving the same point, distance from Jerusalem and Judea.""",
[f"{W('1.18','1.20')} first visit to Jerusalem after three years; Peter and James only; oath",
 f"{q('1.18',0,6)} [WARRANT-onset:near] sequence adverb with interval and journey",
 f"{q('1.17',13,17)} [WARRANT-onset:far] close of the call account",
 f"{q('1.19',0,5)} limit of contacts, inside the row",
 f"{q('1.20',4,10)} [WARRANT-close:near] oath formula, full stop",
 f"{q('1.21',0,9)} [WARRANT-close:far] second sequence adverb; Syria and Cilicia"],
f"""Take 1:18-24 as one row, as the strategy's orientation has it (first Jerusalem visit and its sequel): 1:21-24 is short, stays on the theme of being unknown in Judea, and the oath need not be a close. A serious rival, and the seam least secure in this part after 2:14/2:15. Not taken (INFERRED from the MEASURED census): the sequence adverb is the device by which this narrative divides itself, and it is taken as an opening at 1:18 and at 2:1; to pass over it at 1:21 would treat one marker in two ways. On each side of it stands a complete episode with its own place (Jerusalem; the regions of Syria and Cilicia), its own persons (Peter and James; the assemblies of Judea) and its own closing statement (the oath; the glorifying of God). A reviewer who weighs the shared theme above the marker could fairly merge the two rows.""",
"Autobiographical narrative: a dated visit with an oath of truthfulness", "narrative_episode", P3, "medium",
f"""Sequence adverb with interval; infinitive of making acquaintance; duration notice; exception clause naming James by kinship with the Lord; oath formula with an attention particle (EXTRACTED). Witness pair: in 1:18 the staged SBLGNT carries signs around the two words of the interval, which do not differ from RP, and names the person visited by his other name under a sign (see the disclosures below; EXTRACTED: {s('1.18',7,8)}); neither touches a seam. RP names him by forms beginning petr- at 1:18, 2:7, 2:8, 2:11 and 2:14 and by a form beginning keph- at 2:9 (MEASURED: {vl(hits(('πετρ',),P0,P1_))}; {vl(hits(('κηφ',),P0,P1_))}).""")
assert hits(("πετρ",), P0, P1_) == [(1, 18), (2, 7), (2, 8), (2, 11), (2, 14)] and hits(("κηφ",), P0, P1_) == [(2, 9)]

# ================= W1-6  1:21-24 =================
emit(("1.21", "1.24"),
f"""Onset near: the second epeita with a journey to named regions, {q('1.21',0,9)} (EXTRACTED). Onset far: the oath {q('1.20',4,10)} closed the visit report (EXTRACTED). Onset seam grade B (see W1-5). Inside: the speaker unknown by face to the assemblies of Judea, {q('1.22',0,8)}, and what they kept hearing, {q('1.23',0,3)}, given as their own words after the recitative conjunction, with a capital in the staged RP, {q('1.23',5,15)} (EXTRACTED). 1:22-23 are one sentence (RP ends 1:22 with a raised point, MEASURED; WEB ends 1:22 with a comma), and the row holds the reported words whole. Close near: the hearers' response, {q('1.24',0,5)}, {stop('1.24')} (EXTRACTED). Close far: the third epeita, {q('2.1',0,7)}, with an interval of years, a return to Jerusalem and new companions, {q('2.1',8,12)} (EXTRACTED). Close seam grade A: a response of praise on the near face; the sequence marker, a time notice and a new cast on the far face, with no connective particle (INFERRED from the EXTRACTED forms).""",
[f"{W('1.21','1.24')} Syria and Cilicia; unknown by face in Judea; the persecutor now preaches; they glorified God",
 f"{q('1.21',0,9)} [WARRANT-onset:near] second sequence adverb; new regions",
 f"{q('1.20',4,10)} [WARRANT-onset:far] oath closed the visit report",
 f"{q('1.23',5,15)} reported words of the Judean assemblies, kept whole",
 f"{q('1.24',0,5)} [WARRANT-close:near] response of praise, full stop",
 f"{q('2.1',0,7)} [WARRANT-close:far] third sequence adverb with interval; second journey to Jerusalem"],
f"""Take 1:13-24 as one row on its frame: the persecute and ravage stems stand at 1:13 and again in the reported words of 1:23 (MEASURED: {vl(hits(PERSEC,P0,P1_))}; {vl(hits(RAVAGE,B0,B1))}), the enclitic of time marks both verses (MEASURED, form pote at 1:13 and twice at 1:23), and the praise of 1:24 would end the whole account of the persecutor turned preacher. Not taken (INFERRED): the frame is real as an echo, but a row of 1:13-24 would pass over the turn at 1:15 and two of the three sequence adverbs, each with its own journey; the echo is recorded as a device and the narrative is divided where it divides itself. The nearer rival, joining this row to 1:18-20, is treated under W1-5.""",
"Autobiographical narrative: travel notice with a report of others' words and their praise", "narrative_episode", P3, "medium",
f"""Sequence adverb; two named regions; periphrastic statement of being unknown; embedded direct report introduced by a recitative conjunction; once-now antithesis; echo of 1:13 in the persecute and ravage stems; closing notice of praise (EXTRACTED and MEASURED as above). Witness pair: the staged SBLGNT carries no critical sign in 1:21-24 and punctuates 1:22-24 as one sentence with commas, where RP sets a full stop after 1:23 (EXTRACTED); 1:24 lies inside the row on either punctuation.""")
assert not any(ch in SBL[k] for k in rng("1.21", "1.24") for ch in SIGNS) and SBL[(1, 23)].endswith(",") and SBL[(1, 22)].endswith(",") and RP[(1, 23)].endswith(".")

SIGN_2_1_10 = [k for k in rng('2.1','2.10') if any(ch in SBL[k] for ch in SIGNS)]; assert SIGN_2_1_10 == [(2,4),(2,6),(2,9)]
# ================= W1-7  2:1-10 =================
emit(("2.1", "2.10"),
f"""Onset near: the third epeita with interval, place and companions, {q('2.1',0,7)} and {q('2.1',8,12)} (EXTRACTED). Onset far: the Judean report closed on {q('1.24',0,5)} (EXTRACTED). Onset seam grade A. Inside: the motive, {q('2.2',0,3)}, and the act, {q('2.2',4,8)}, done apart before {q('2.2',17,18)} (EXTRACTED). Then the test case, {q('2.3',0,2)} with {q('2.3',8,9)}, and a broken sentence on the intruders: RP ends 2:3 and 2:4 with a raised point, and the clause opened by {q('2.4',0,4)} gets no main verb before the relative {q('2.5',0,4)} (EXTRACTED for the words and points; that the sentence is broken is INFERRED). Then one long period on the outcome: after 2:5 the next full stop in the staged RP is at the end of 2:10 (full stops in 2:1-10 stand at the ends of {vl(STOPS_2_1_10)} and nowhere else, MEASURED); it runs from {q('2.6',0,5)} past the dashes that end 2:7 and 2:8 to {q('2.9',16,21)} (EXTRACTED). The reputed-ones forms (dokou-) number {cnt(REPUTED,'2.1','2.10')} in this row, at {vl(hits(REPUTED,'2.1','2.10'))}, and none elsewhere in this part (MEASURED); they bind the private meeting of 2:2 to the outcome of 2:6-9. Close near: the single request and the speaker's assent, {q('2.10',0,4)} and {q('2.10',5,10)}, {stop('2.10')} (EXTRACTED). Close far: {q('2.11',0,5)}, another person's arrival in another city, and the confrontation, {q('2.11',6,9)} (EXTRACTED). Close seam grade A: the agreement is sealed and qualified on the near face; a new time clause, place and conflict stand on the far face (INFERRED). The far face has no epeita: the series of three ends with this row (MEASURED above).""",
[f"{W('2.1','2.10')} second visit to Jerusalem; Titus not compelled; false brothers; the pillars' right hand; remember the poor",
 f"{q('2.1',0,7)} [WARRANT-onset:near] third sequence adverb with interval and place",
 f"{q('1.24',0,5)} [WARRANT-onset:far] praise closed the Judean report",
 f"{q('2.2',17,18)} first reputed-ones form, inside the row",
 f"{q('2.5',7,14)} purpose clause closing the Titus matter, inside the row",
 f"{q('2.9',16,21)} main clause of the period 2:6-10",
 f"{q('2.10',5,10)} [WARRANT-close:near] the speaker's assent to the one request, full stop",
 f"{q('2.11',0,5)} [WARRANT-close:far] time clause; arrival at Antioch"],
f"""Cut at 2:5/2:6, giving the journey with the Titus matter (2:1-5) and the pillars' recognition (2:6-10): RP sets a full stop at the end of 2:5 (MEASURED), 2:5 ends on a purpose clause turned to the readers, {q('2.5',7,14)}, and 2:6 opens a new period on a fronted phrase (EXTRACTED: {q('2.6',0,3)}). Not taken (INFERRED): 2:2 announces a laying of the gospel before the reputed ones and its result is not told until 2:6-9, where the same forms return (MEASURED above); 2:3-5 is the test case inside that one meeting, so a cut at 2:5/2:6 would part a question from its answer. A cut at 2:2/2:3 fails on the same ground, and 2:3 opens on an adversative that needs 2:2 (EXTRACTED: {q('2.3',0,1)}). Joining 2:11-14 on the phrase shared by 2:5 and 2:14 (truth of the gospel: {vl(TRUTH_GOSPEL)}, MEASURED) is declined because place, time and persons all change at 2:11 (EXTRACTED above).""",
"Autobiographical narrative: the Jerusalem meeting and its agreement", "narrative_episode", P3, "high",
f"""Sequence adverb with interval; going up by revelation (the revelation stem's third and last place in this part, {vl(hits(REVEAL,P0,P1_))}, MEASURED); athletic image of running in vain; anacoluthon at 2:4-5; parenthesis at 2:6 and at 2:8 marked by dashes in the staged RP; proverb of divine impartiality; paired spheres of mission; right hand of fellowship; closing request for the poor (EXTRACTED). The circumcision word-group (peritom-, peritme-, peritemn-) has no form in 1:1-2:2 and stands in this part at {vl(hits(CIRC,'2.3','2.21'))} (MEASURED). The second-person plural pronoun forms (hymeis, hymon, hymin, hymas) have their last place before 3:1 at 2:5 (MEASURED; pronoun forms only, verb endings not surveyed). Witness pair: the staged SBLGNT has signs at {vl(SIGN_2_1_10)} (MEASURED); no quotation of 2:1-10 in this row crosses one, and none stands at a seam. The one disclosure below concerns the far face of the close, where the staged SBLGNT has the other name of the man who arrives; the time clause and the place stand in both texts.""")

# ================= W1-8  2:11-21 =================
emit(("2.11", "2.21"),
f"""Onset near: {q('2.11',0,5)} and the confrontation stated in advance, {q('2.11',6,9)} (EXTRACTED). Onset far: the Jerusalem agreement closed on {q('2.10',5,10)} (EXTRACTED). Onset seam grade A. Inside, the narrative: the conduct before and after the arrival of certain men (2:12), the others drawn in (2:13), and the speaker's intervention, {q('2.14',0,2)} with {q('2.14',11,15)} (EXTRACTED). The words spoken begin at {q('2.14',16,17)} (a capital in the staged RP) and the question ends 2:14 with the Greek question mark (EXTRACTED). The staged RP then sets no mark that the address has ended: 2:15 opens with no connective and no verb of saying, on {q('2.15',0,2)}, which takes up the ethnic term of the question (forms beginning ioudai- in 2:11-21 stand at {vl(hits(IOUD,'2.11','2.21'))}, MEASURED) and uses a we (form hemeis at 2:15 and 2:16, MEASURED) that is read here as joining the speaker to the one addressed (INFERRED). 2:15-16 are one sentence (RP ends 2:15 with a comma, MEASURED). From 2:6 to 2:21 no second-person plural pronoun form stands (hymeis, hymon, hymin, hymas: 0, MEASURED; pronoun forms only, verb endings not surveyed), so the Galatians are not addressed by pronoun anywhere in this row. The row therefore does not say where the words to Peter end; it keeps the episode and everything the text hangs on its speech-introduction together (INFERRED). The argument inside 2:15-21: the thesis on works of law and faith (the two-word phrase ergon nomou {len(WORKS_LAW)} times in 2:16, MEASURED), an objection dismissed by {q('2.17',14,15)}, and a turn to the singular (the speaker's own verbs and pronouns in 2:18-21 read as first person singular, INFERRED; the pronoun form ego at 2:19 and 2:20, MEASURED). Close near: {q('2.21',0,5)} and a last condition, {q('2.21',6,14)}, {stop('2.21')} (EXTRACTED); the died-forms (apethan-) at {vl(hits(DIED,P0,P1_))} frame the last three verses (MEASURED). Close far, outside this part: {q('3.1',0,2)}, the readers named in an address, and {q('3.1',3,5)}, the first second-person plural pronoun form since 2:5 (EXTRACTED and MEASURED). Close seam grade A.""",
[f"{W('2.11','2.21')} Antioch: Peter's withdrawal; the public rebuke; justified by faith and not by works of law; crucified with Christ",
 f"{q('2.11',0,5)} [WARRANT-onset:near] time clause; arrival at Antioch",
 f"{q('2.10',5,10)} [WARRANT-onset:far] close of the Jerusalem agreement",
 f"{q('2.14',11,15)} speech-introduction, inside the row",
 f"{q('2.15',0,2)} no connective, no verb of saying: no marked end of the address at 2:14/2:15",
 f"{q('2.17',14,15)} objection dismissed, inside the row",
 f"{q('2.21',6,14)} [WARRANT-close:near] final condition, full stop",
 f"{q('3.1',0,2)} [WARRANT-close:far] address to the readers by name (outside this part)"],
f"""Cut at 2:14/2:15, giving the Antioch incident (2:11-14) and a separate statement of justification by faith (2:15-21), as the strategy's orientation lists them. This is the strongest rival in the part and the evidence for it is real: 2:15 has no connective (EXTRACTED); the pronoun passes from the singular you of the question to we (EXTRACTED); the justification word-group (dikai-) has {cnt(JUST,'2.16','2.21')} forms in 2:16-21 and none in 1:1-2:15, and forms beginning nom- have {cnt(LAW,'2.16','2.21')} in 2:16-21 and none in 1:1-2:15 (MEASURED); WEB starts a paragraph at 2:15; and by 2:18-21 the matter has left Antioch behind. Not taken (INFERRED): the text marks the opening of a speech at 2:14 and marks no close before 3:1, so a row ending at 2:14 would assert a quotation close that the Greek does not mark, and one beginning at 2:15 would begin on a we whose members are given only by 2:14; the WEB face itself keeps the quotation open from 2:14 to the end of 2:21 (MEASURED: one opening mark and no closing mark in WEB 2:14, an opening mark at the head of 2:15, no closing mark in 2:14-2:20, a closing mark at the end of 2:21), so the cut would end a row inside a quotation on the face, which is not a designed continuation here. The vocabulary shift begins at 2:16, inside the sentence opened by 2:15, so it marks no seam at 2:14/2:15 exactly. A reviewer who holds that 2:15-21 is the letter's proposition, a unit in its own right, could split with the continuation flagged; the writer's confidence in the merged row is medium_low. Cuts at 2:16/2:17 and 2:17/2:18 are declined for want of any mark beyond a conditional opening (EXTRACTED: {q('2.17',0,1)}, {q('2.18',0,1)}).""",
"Autobiographical narrative of a confrontation, passing without a marked close into a theological argument on justification", "episode_with_speech", P3, "medium_low",
f"""Time clause with arrival; advance statement of the outcome; before-and-after account of table fellowship; the word-group of play-acting at 2:13; public speech-introduction; question charging inconsistency; we-statement of Jews by nature; triple use of works of law in 2:16, with {cnt(FAITH,'2.16','2.16')} forms beginning pist- or epist- in the same verse (MEASURED); scripture-like clause closing 2:16 (not introduced by a citation formula in the staged RP: EXTRACTED, it opens {q('2.16',30,32)}); rhetorical question with its dismissal; building and tearing down image; dying and living antithesis (the live-forms zo, ze, zes, zeso stand at {vl(hits(LIVE,P0,P1_,'eq'))}, {cnt(LIVE,'2.19','2.20','eq')} of them in 2:19-20, MEASURED); self-giving formula at 2:20 recalling 1:4; closing condition on a death for nothing (EXTRACTED). Witness pair: RP names the man at 2:11 and 2:14 by the petr- forms where the staged SBLGNT has the other name under signs; the question of 2:14 differs in word order and in its interrogative; 2:16 has an added particle and other differences under signs; and the verse division differs at 2:19/2:20, the two words {q('2.20',0,1)} opening RP and WEB 2:20 but closing SBLGNT 2:19 ({s('2.19',9,10)}) (EXTRACTED). All of these lie inside the row; no seam of this row rests on any of them.""")

# ================= verify and write =================
def main():
    flat = []
    for r in ROWS:
        m = re.fullmatch(r"Gal\.(\d+)\.(\d+)-Gal\.(\d+)\.(\d+)", r["span"])
        a, b = (int(m.group(1)), int(m.group(2))), (int(m.group(3)), int(m.group(4)))
        flat += [k for k in sorted(WEB) if a <= k <= b]
        last = WEB[b].rstrip().rstrip("”’\"'").rstrip()
        if last[-1] not in ".?!" and not r["continuation"]:
            sys.exit(f"{r['decision_id']} ends on WEB {b} without sentence end and no continuation flag")
    want = [k for k in sorted(WEB) if (1, 1) <= k <= (2, 21)]
    if flat != want:
        sys.exit("spans do not tile 1:1-2:21 exactly once in order")
    OUT.write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in ROWS), encoding="utf-8")
    print(f"wrote {len(ROWS)} rows, {len(flat)} verses tiled 1:1-2:21 in order; all closes end a WEB sentence")
    for r in ROWS: print(r["decision_id"], r["span"], r["confidence"])

if __name__ == "__main__":
    main()
