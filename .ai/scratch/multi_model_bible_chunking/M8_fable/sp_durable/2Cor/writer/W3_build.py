"""W3 build: 2 Corinthians 10:1-13:14 writer rows (T736). Read-only on the witnesses; writes W3.jsonl beside itself.
Every Greek byte in a row is sliced from 2Cor_rp.txt / 2Cor_sbl.txt by word index; none is typed. Counts are computed here and asserted."""
import json, sys
import re, unicodedata
from pathlib import Path
HERE = Path(__file__).resolve().parent.parent  # sp_durable/2Cor
nfc = lambda s: unicodedata.normalize("NFC", s)
SIGNS = "⸀⸁⸂⸃⸄⸅"
LOG = []


def load(w):
    d = {}
    for line in (HERE / f"2Cor_{w}.txt").read_text(encoding="utf-8").splitlines():
        ref, _, t = line.partition("\t"); _, c, v = ref.split("."); d[(int(c), int(v))] = nfc(t)
    return d


RP, SBL, WEB = load("rp"), load("sbl"), load("web")


def key(v):
    c, x = v.split("."); return (int(c), int(x))


def _slice(text, i, j, hard=False):
    spans = [m.span() for m in re.finditer(r"\S+", text)]
    sel = spans[i:j]
    assert sel, (text, i, j)
    s = text[sel[0][0]:sel[-1][1]]
    s = s.rstrip(",·-—" + ("" if not hard else ".;"))
    LOG.append((text[:14], i, j, s))
    return s


def q(v, i=None, j=None, hard=False):
    """bare RP quote (no token)"""
    return _slice(RP[key(v)], i, j, hard)


def r(v, i=None, j=None, hard=False):
    return f"rp:2Cor.{v} {q(v, i, j, hard)}"


def s(v, i=None, j=None, hard=False):
    return f"sbl:2Cor.{v} {_slice(SBL[key(v)], i, j, hard)}"


def strip(w):
    w = unicodedata.normalize("NFD", w.lower())
    w = "".join(ch for ch in w if unicodedata.category(ch) != "Mn")
    w = re.sub(r"[^\w]|[\u02bc\u2019]", "", w).replace("ς", "σ")
    return w


def words(wit, k):
    return [strip(x) for x in wit[k].split() if strip(x)]


def vrange(a, b):
    a, b = key(a), key(b)
    return [k for k in sorted(RP) if a <= k <= b]


def count(pred, a, b, wit=RP):
    """count words (accent-stripped, lower-case) satisfying pred in a..b; returns (n, verse list string)"""
    n, vs = 0, []
    for k in vrange(a, b):
        if k not in wit: continue
        c = sum(1 for w in words(wit, k) if pred(w))
        if c: n += c; vs.append(f"{k[0]}:{k[1]}" + (f" ({c})" if c > 1 else ""))
    return n, ", ".join(vs)


def sign_verses(a, b):
    return [k for k in sorted(SBL) if key(a) <= k <= key(b) and any(ch in SBL[k] for ch in SIGNS)]


def paras():
    out, ch, pend = [], 0, False
    for line in (HERE / "2Cor_web_paras.txt").read_text(encoding="utf-8").splitlines():
        m = re.match(r"===== 2 CORINTHIANS (\d+)", line)
        if m: ch = int(m.group(1)); continue
        if line.startswith("¶"): pend = True; continue
        m = re.match(r"\[?(?:\d+:)?(\d+)\]? ", line)
        if m and pend: out.append((ch, int(m.group(1)))); pend = False
    return out


# ---------------------------------------------------------------- counts (asserted, then quoted in rows)
def C(pred, a, b, expect, wit=RP):
    n, vs = count(pred, a, b, wit)
    assert n == expect, (a, b, n, vs, expect)
    return n, vs


n_paul, v_paul = C(lambda w: w == strip(q("10.1", 3, 4)), "1.1", "13.14", 2)
BOAST = strip(q("10.17", 2, 3))[:4]
n_boast3, v_boast3 = C(lambda w: w.startswith(BOAST), "10.12", "10.18", 5)
n_boast_all, v_boast_all = C(lambda w: w.startswith(BOAST), "10.1", "13.14", 20)
CANON = strip(q("10.13", 12, 13))[:5]
n_canon, v_canon = C(lambda w: w.startswith(CANON), "1.1", "13.14", 3)
COMMEND = strip(q("10.18", 4, 5))[:6]
n_comm, v_comm = C(lambda w: w.startswith(COMMEND), "10.1", "13.14", 4)
MASQ = strip(q("11.14", 7, 8))[:12]
n_masq, v_masq = C(lambda w: w.startswith(MASQ), "1.1", "13.14", 3)
FOOL = strip(q("11.1", 5, 6))[:3]
n_fool, v_fool = C(lambda w: w.startswith(FOOL), "1.1", "13.14", 8)
n_peril, v_peril = C(lambda w: w == strip(q("11.26", 2, 3)), "11.22", "11.29", 8)
n_often, v_often = C(lambda w: w == strip(q("11.23", 18, 19)), "11.22", "11.29", 4)
n_know, v_know = C(lambda w: w == strip(q("12.2", 0, 1)), "12.1", "12.10", 5)
WEAK = strip(q("12.10", 3, 4))[:5]
n_weak9, v_weak9 = C(lambda w: w.startswith(WEAK), "12.1", "12.10", 5)
n_weak13, v_weak13 = C(lambda w: WEAK in w, "13.1", "13.10", 4)
PROOF = strip(q("13.3", 1, 2))[:5]
n_proof, v_proof = C(lambda w: PROOF in w, "13.1", "13.14", 6)
n_proof5, v_proof5 = C(lambda w: PROOF in w, "13.5", "13.7", 5)
n_kago, v_kago = C(lambda w: w == strip(q("11.21", 17, 18)), "11.16", "11.23", 6)
YOU = {strip(q("10.1", 5, 6)), strip(q("10.1", 19, 20)), strip(q("10.6", 9, 10)), strip(q("11.7", 6, 7))}
assert len(YOU) == 4
n_you, v_you = C(lambda w: w in YOU, "11.21", "12.10", 0)
n_you11, v_you11 = C(lambda w: w in YOU, "12.11", "12.11", 2)
n_you20, v_you20 = C(lambda w: w in YOU, "11.20", "11.20", 2)
n_en10, _ = C(lambda w: w == strip(q("12.10", 2, 3)), "12.10", "12.10", 5)
n_en10s, _ = C(lambda w: w == strip(q("12.10", 2, 3)), "12.10", "12.10", 4, SBL)
AP = {strip(q("10.1", 20, 21)), strip(q("10.2", 4, 5)), strip(q("10.11", 11, 12)), strip(q("10.11", 14, 15))}
n_ap, v_ap = C(lambda w: w in AP, "1.1", "13.14", 9)
LETTER = strip(q("10.9", 9, 10))[:7]
n_letter, v_letter = C(lambda w: w.startswith(LETTER), "10.1", "13.14", 3)
n_beloved, v_beloved = C(lambda w: w == strip(q("12.19", 14, 15)), "10.1", "13.14", 1)
n_bro, v_bro = C(lambda w: w == strip(q("13.11", 1, 2)), "10.1", "13.14", 2)
n_te, _ = C(lambda w: w.endswith("τε") or w.endswith("σθε"), "13.11", "13.11", 5)
n_they, v_they = C(lambda w: w == strip(q("11.22", 1, 2)), "11.22", "11.23", 4)
n_third, v_third = C(lambda w: w == strip(q("13.1", 0, 1)), "1.1", "13.14", 2)
NARK = strip(q("12.14", 9, 10))[4:8]
n_nark, v_nark = C(lambda w: NARK in w, "1.1", "13.14", 3)
SINNED = strip(q("13.2", 12, 13))[:8]
n_sinned, v_sinned = C(lambda w: w.startswith(SINNED), "1.1", "13.14", 2)
BUILD = strip(q("12.19", 18, 19))[:7]
n_build, v_build = C(lambda w: w.startswith(BUILD), "10.1", "13.14", 3)
n_bear, v_bear = C(lambda w: w in {strip(q("11.1", 1, 2)), strip(q("11.1", 8, 9)), strip(q("11.4", -1, None))}, "1.1", "13.14", 5)
n_iftis, _ = C(lambda w: w == strip(q("11.20", 2, 3)), "11.20", "11.20", 5)
n_appeal, v_appeal = C(lambda w: w == strip(q("10.1", 4, 5)), "1.1", "13.14", 2)
n_q1718 = RP[key("12.17")].count(";") + RP[key("12.18")].count(";"); assert n_q1718 == 4
n_q22 = RP[key("11.22")].count(";"); assert n_q22 == 3
_w = RP[key("12.20")].split(); _i = [i for i, x in enumerate(_w) if strip(x) == strip(q("12.20", 2, 3))]; assert _i == [2, 15]
n_vice = len(_w) - 16; assert n_vice == 8
# punctuation facts used in rows
for v, rpend, webend in [("10.3", "-", ";"), ("10.4", "-", ","), ("10.5", ",", ","), ("10.14", "·", ","), ("10.15", ",", ","),
                         ("12.3", "-", ","), ("13.2", "·", ","), ("13.3", "·", "."), ("12.20", "·", ","), ("11.26", "·", ";"),
                         ("11.32", "·", "."), ("10.8", "·", ",")]:
    assert RP[key(v)][-1] == rpend and WEB[key(v)][-1] == webend, v
assert list(RP)[-1] == (13, 14) and list(WEB)[-1] == (13, 14) and list(SBL)[-1] == (13, 13)
assert "." not in RP[key("10.3")] + RP[key("10.4")] + RP[key("10.5")]
assert "." not in RP[key("13.2")] + RP[key("13.3")] and "." not in RP[key("10.14")] + RP[key("10.15")]
PARAS = [p for p in paras() if p[0] >= 10]
ZONE = {(13, 12): "13:12 in SBLGNT numbering (= WEB 13:12-13)", (13, 13): "13:13 in SBLGNT numbering (= WEB 13:14)"}


def tail(a, b):
    sv = sign_verses(a, b)
    svt = ", ".join(ZONE.get(k, f"{k[0]}:{k[1]}") for k in sv) or "none"
    pm = [p for p in PARAS if key(a) < p <= key(b)]
    pmt = ", ".join(f"{c}:{v}" for c, v in pm) or "none"
    return (f" Critical-sign verses of the staged SBLGNT inside the span, as bare locations (EXTRACTED, 2Cor_sbl.txt; the content of each variant "
            f"beyond what the two staged texts themselves show is UNAVAILABLE, no apparatus staged): {svt}. WEB paragraph marks inside the span "
            f"after its first verse (EXTRACTED, 2Cor_web_paras.txt): {pmt}; none is used as a warrant.")


P6 = "P06 (Defence against rival apostles, 10:1-13:10)"
P7 = "P07 (Closing, 13:11-14)"
EXTRA = {
    1: lambda: f""" At the quoted far-onset verse SBLGNT reads {s('9.15', 0, 3)}, with a sign on the first word and without the particle RP has in second place, {r('9.15', 0, 4)}; the seam
    does not depend on the particle.""",
    3: lambda: f""" At the quoted far-close verse SBLGNT reads {s('11.1', 0, 6)}, with two signs and a genitive where RP has {r('11.1', 3, 6)}; the
    folly noun stands in both, so the measured first use holds for either text (INFERRED from the two staged verses).""",
    4: lambda: f""" Further disclosures for quotations in the warrant fields: at 11:3 SBLGNT writes the conjunction of fearing as two words,
    {s('11.3', 0, 4)}, an orthographic difference; at the far-onset verse it writes the adversative in full, {s('10.18', 8, 13)}, also orthographic; at
    12:11 it writes the adverb as one word, {s('12.11', -7, -4, True)}.""",
    5: lambda: f""" At the quoted far-onset verse SBLGNT reads {s('11.6', -8, None)}, with a sign on the participle, which is active where RP has
    {r('11.6', 13, 14)}; the onset does not depend on its voice.""",
    8: lambda: f""" At 12:9, quoted for the rival frame, SBLGNT carries a sign on the pronoun, {s('12.9', 20, 22)}; the words are the same as RP's.""",
    9: lambda: f""" At the quoted far-close verse SBLGNT reads {s('12.11', 0, 2)}, a sign on the adjective and no participle of boasting after it, where
    RP has {r('12.11', 0, 3)}; the verdict and the missing connective stand in both.""",
    10: lambda: f""" At 11:5, quoted for the frame, SBLGNT writes the adverb as one word, {s('11.5', -3, None)}. At the quoted far-close verse SBLGNT
    reads {s('12.14', 0, 11)}, with a signed demonstrative after the ordinal and a sign on the promise verb with no pronoun after it, where RP has
    {r('12.14', 0, 11)}; the attention particle, the ordinal and the burden verb stand in both.""",
    11: lambda: f""" At the quoted far-close verse SBLGNT opens with a different adverb under a sign, {s('12.19', 0, 2)}, where RP has
    {r('12.19', 0, 2)}, and reads {s('12.19', 5, 10)}, a sign and a different preposition, where RP has {r('12.19', 5, 11)}; in both texts the verse
    opens with a second-person plural verb in a question and no connecting particle, which is what the seam rests on.""",
    12: lambda: f""" At 12:20 SBLGNT also writes the conjunction of fearing as two words, {s('12.20', 0, 5)}, an orthographic difference from RP
    {r('12.20', 0, 4)}.""",
    14: lambda: f""" At the quoted far-onset verse SBLGNT reads {s('13.4', 16, 18)}, a sign and an active form, where RP has {r('13.4', 17, 19)}.""",
}
ROWS = []


def row(a, b, rationale, refs, rejected, lit, unit, parent, conf, devices, wj=False):
    n = len(ROWS) + 1
    ROWS.append({"decision_id": f"W3-{n}", "book": "2Cor", "model_id": "M8_fable", "writer_part": "W3",
                 "span": f"2Cor.{a}-2Cor.{b}", "boundary_rationale": " ".join(rationale.split()),
                 "boundary_evidence_refs": [" ".join(x.split()) for x in refs],
                 "strongest_rejected_alternative": " ".join(rejected.split()), "literature_type_guess": lit, "unit_type": unit,
                 "parent_collection": parent, "confidence": conf, "device_notes": " ".join((devices + (EXTRA[n]() if n in EXTRA else "")).split()) + tail(a, b),
                 "wj_or_red_letter_considered": wj, "frontier_flag_considered": False, "non_authorizing": True, "language": "G",
                 "continuation": False})


def ref(v, i, j, tag, note, hard=False):
    return f"rp:2Cor.{v} [{tag}] {q(v, i, j, hard)} ({note})"


# ================================================================ W3-1  10:1-6
row("10.1", "10.6",
    f"""Onset near: {r('10.1', 0, 6)}, the writer naming himself with an intensive pronoun and a first-person singular appeal verb (EXTRACTED for the
    words; INFERRED for the labels). The name stands {n_paul} times in the RP book, at {v_paul} (MEASURED), so this is its only use after the
    prescript; the appeal verb in this first-person singular form stands {n_appeal} times in the book, at {v_appeal} (MEASURED). The subject turns from the
    collection to the writer's own bearing when absent and when present, {r('10.1', 20, 25)} and {r('10.2', 4, 6)} (EXTRACTED; the turn of subject is
    INFERRED). Onset far: {r('9.15', 0, 4)}, a short thanksgiving exclamation that ends the collection chapters on a full stop (EXTRACTED; that it closes
    them is INFERRED, and that verse belongs to another writer part). Onset seam grade A. Inside: the appeal of 10:1 is restated at {r('10.2', 0, 2)} and
    grounded twice, {r('10.3', 0, 4)} and {r('10.4', 0, 6)}; RP prints no full stop anywhere in 10:3-5 (MEASURED: 10:3 and 10:4 end on a dash, 10:5 on a
    comma), and WEB likewise runs 10:3-6 as one sentence (EXTRACTED: WEB 10:3 ends on a semicolon, 10:4 and 10:5 on commas). Close near: the campaign
    sentence ends on the readers' obedience, {r('10.6', 4, 7)} and {r('10.6', 7, 12)}, with a full stop (EXTRACTED). Close far: {r('10.7', 0, 4)}, a
    second-person plural verb with no connecting particle before it, followed by a challenge in the third person, {r('10.7', 4, 7)} (EXTRACTED). Close
    seam grade B: the syntax closes completely, but the subject of 10:7-11 is still the charge about presence and absence, and the phrase
    {r('10.1', 14, 16)} returns at {r('10.7', 1, 3)} (EXTRACTED words; INFERRED weighing).""",
    [ref("10.1", 0, 6, "WARRANT-onset:near", "self-naming and appeal verb"),
     ref("9.15", 0, 4, "WARRANT-onset:far", "thanksgiving exclamation ends the collection chapters"),
     ref("10.6", 7, 12, "WARRANT-close:near", "campaign sentence ends on the readers' obedience, full stop"),
     ref("10.7", 0, 4, "WARRANT-close:far", "second-person plural verb, no connective"),
     ref("10.3", 0, 8, "inside", "ground of the appeal; picks up the charge quoted at the end of 10:2"),
     "web:2Cor.10.1-2Cor.10.6 appeal by the gentleness of Christ; weapons not of the flesh; every thought captive"],
    f"""Take 10:1-11 as one unit. The case is real (EXTRACTED words, INFERRED frame): the absent and present pair of 10:1-2 returns at
    {r('10.11', 11, 12)} and {r('10.11', 14, 15)}, and the phrase {r('10.1', 14, 16)} returns at 10:7. Not taken (INFERRED): 10:1-6 is an appeal with
    one long period on the campaign and speaks of the opponents only as {r('10.2', -8, -5)}; from 10:7 the readers are addressed with a new verb and a single
    opponent is challenged, and 10:7-11 carries its own frame, {r('10.7', 10, 12)} answered by {r('10.11', 0, 2)}. A reviewer who weighs the absent and present
    frame above the full stop at 10:6 could fairly prefer the merge. A second rival, a cut at 10:2/10:3 between the appeal and the warfare figure, is
    rejected because 10:3 opens with a grounding particle and takes up the last words of 10:2: {r('10.2', -3, None)} against {r('10.3', 0, 4)} (EXTRACTED).""",
    "Pauline appeal with an extended military figure", "appeal", P6, "medium",
    f"""Military figure through 10:3-6: {r('10.3', 7, 8)}, {r('10.4', 2, 5)}, {r('10.4', -3, None)}, {r('10.5', 11, 13)} (EXTRACTED). Wordplay on flesh, in
    it but not according to it, 10:2-4. Obedience and disobedience paired at 10:5-6. The appeal formula of the strategy's census stands at
    {r('10.1', 4, 6)}. The absent and present pair, counted on its four participle forms, stands {n_ap} times in the book, at {v_ap} (MEASURED); it
    frames 10:1-11 and returns at 13:2 and 13:10. Witness pair: the two staged texts divide 10:4 and 10:5 differently, SBLGNT ending its 10:4 with
    {s('10.4', -2, None)}, the two words that open RP's 10:5, {r('10.5', 0, 2)} (EXTRACTED); the division falls inside this row and touches no seam.
    At the quoted far-close verse SBLGNT punctuates the first clause with a full stop, {s('10.7', 0, 4)}, where RP prints a question mark; the verb form is
    the same under either punctuation, so the seam rests on the second-person plural address and the missing connective, not on the mood (INFERRED).""")

# ================================================================ W3-2  10:7-11
row("10.7", "10.11",
    f"""Onset near: {r('10.7', 0, 4)} (EXTRACTED), a second-person plural verb with no connecting particle; then a challenge to an unnamed
    individual, {r('10.7', 4, 7)}, with the imperative {r('10.7', 10, 12)} (EXTRACTED words; the label is the writer's reading, INFERRED). Onset far: the
    campaign sentence closed on a full stop at 10:6 (see W3-1). Onset seam grade B, for the reasons given there. Inside: the boast in the authority
    given for building, {r('10.8', 16, 22)}; the letters, named {n_letter} times, at {v_letter} (MEASURED), and nowhere else in chapters 10-13; the
    opponents' saying reported with its speech verb, {r('10.10', 1, 8)}, kept whole with its second half through {r('10.10', -4, None)} (EXTRACTED).
    WEB 10:8 ends on a comma and runs into 10:9 (EXTRACTED); both stand inside the row. Close near: the imperative of 10:7 returns with its
    demonstrative now first, {r('10.11', 0, 4)}, and the sentence ends on the present half of the pair, {r('10.11', 12, 17)}, with a full stop (EXTRACTED);
    the return makes a frame around 10:7-11 (INFERRED). Close far: {r('10.12', 0, 3)} with {r('10.12', 8, 11)} (EXTRACTED): the comparison and measure
    vocabulary begins, and the boast stem (the first four letters of {r('10.17', 2, 3)}) stands {n_boast3} times in 10:12-18, at {v_boast3}
    (MEASURED). Close seam grade B: 10:12 is joined by a grounding particle and its verb takes up {r('10.2', 10, 11)} (EXTRACTED), so the seam is one
    of frame and vocabulary, not of syntax (INFERRED).""",
    [ref("10.7", 0, 4, "WARRANT-onset:near", "address to the readers, no connective"),
     ref("10.6", 7, 12, "WARRANT-onset:far", "end of the campaign sentence"),
     ref("10.11", 0, 4, "WARRANT-close:near", "the imperative of 10:7 returns"),
     ref("10.12", 0, 3, "WARRANT-close:far", "comparison with the self-commenders begins"),
     ref("10.10", 1, 8, "inside", "reported saying of the opponents, kept whole with its frame"),
     "web:2Cor.10.7-2Cor.10.11 look at what is before you; letters weighty, presence weak; what we are absent we are present"],
    f"""Take 10:7-18 as one unit on boasting: {r('10.8', 6, 7)} already uses the stem that governs 10:13-17, and 10:12 opens with a grounding particle
    (EXTRACTED). Not taken (INFERRED): 10:7-11 answers one charge, about letters and presence, inside the frame of the repeated imperative
    (10:7, 10:11); 10:12-18 answers another, about measure and field, inside its own frame of the commending verb (10:12, 10:18). The single boast
    word at 10:8 is recorded as a hook forward. A second rival, a cut at 10:9/10:10 so that the reported saying heads a unit, is rejected because RP 10:10
    begins {r('10.10', 0, 1, True)}, which makes the saying the ground of 10:9, and 10:11 answers the saying directly (EXTRACTED words; INFERRED reading).""",
    "Pauline defence: answer to a reported charge", "argument_step", P6, "medium",
    f"""Reported speech of the opponents at 10:10 with {r('10.10', 4, 5)}, singular in RP and SBLGNT alike (EXTRACTED); WEB renders it 'they say'
    (EXTRACTED). Three-part saying: letters weighty, presence weak, speech despised. Absent and present pair at 10:11. The building and
    tearing-down phrase of 10:8 returns at {r('13.10', 18, 24)} (EXTRACTED), a frame around the whole parent (INFERRED). SBLGNT disclosures at the quoted
    verses: {s('10.7', 0, 4)} with a full stop where RP has a question mark; {s('10.7', 10, 14)} carries a sign on the preposition, RP {r('10.7', 10, 15)};
    SBLGNT 10:7 ends {s('10.7', -3, None)}, without the third naming of Christ that closes RP, {r('10.7', -4, None)}. At 10:8 SBLGNT reads
    {s('10.8', 11, 20)}, with a sign on the subject and without the pronoun RP has after it, {r('10.8', 12, 22)}. At 10:10 SBLGNT orders the first
    words differently inside a sign pair, {s('10.10', 0, 5)}; the saying is the same.""")

# ================================================================ W3-3  10:12-18
row("10.12", "10.18",
    f"""Onset near: {r('10.12', 0, 3)} with the two comparing verbs and the people named by what they do, {r('10.12', 8, 11)} (EXTRACTED). Onset far:
    the repeated imperative closed 10:7-11 (see W3-2). Onset seam grade B, as argued there. Inside: {r('10.13', 0, 7)} sets the first-person plural
    against them (EXTRACTED). The measure and field vocabulary is confined to this row: the field noun (the first five letters of
    {r('10.13', 12, 13)}) stands {n_canon} times in the book, at {v_canon} (MEASURED); the boast stem stands {n_boast3} times here, at {v_boast3}
    (MEASURED). RP runs 10:14-16 without a full stop (MEASURED: 10:14 ends on a raised point, 10:15 on a comma) and WEB 10:14 and 10:15 end on commas
    (EXTRACTED). Close near: a scripture saying without a citation formula, {r('10.17', 0, None)}, and a maxim grounded on it, ending
    {r('10.18', 8, 13)} with a full stop (EXTRACTED). The commending stem (the first six letters of {r('10.18', 4, 5)}) stands {n_comm} times in
    chapters 10-13, at {v_comm} (MEASURED): once at the head of the row and twice in its last verse, a frame (INFERRED). Close far:
    {r('11.1', 0, 6)}, a wish in the first person singular with no connecting particle; the folly stem (the first three letters of
    {r('11.1', 5, 6)}, counted word-initially) stands {n_fool} times in the book, at {v_fool} (MEASURED), so it enters the letter at 11:1. Close seam
    grade A.""",
    [ref("10.12", 0, 3, "WARRANT-onset:near", "refusal to compare with the self-commenders"),
     ref("10.11", 0, 4, "WARRANT-onset:far", "closing imperative of the letters-and-presence step"),
     ref("10.18", 8, 13, "WARRANT-close:near", "maxim on the Lord's commendation, full stop"),
     ref("11.1", 0, 6, "WARRANT-close:far", "wish formula; the folly word enters"),
     ref("10.17", 0, None, "inside", "scripture saying kept with the maxim it grounds"),
     "web:2Cor.10.12-2Cor.10.18 measuring themselves by themselves; boasting within the measure; he who boasts, let him boast in the Lord"],
    f"""Cut at 10:16/10:17 and make 10:17-18 a separate closing maxim, since the scripture saying is a different voice and WEB sets it in quotation
    marks (EXTRACTED). Not taken (INFERRED): the saying's subject participle carries the boast stem that runs through 10:13-16, RP joins it
    with {r('10.17', 1, 2)}, and 10:18 returns to the commending verb of 10:12; the two verses are how the measure argument ends, and a citation stays
    with what it caps. A cut at 10:13/10:14 or anywhere in 10:14-16 would fall inside one RP sentence (MEASURED punctuation above).""",
    "Pauline defence: comparison refused, boast limited to the assigned field, scripture saying as close", "argument_step", P6, "high",
    f"""Wordplay on measuring and comparing in 10:12, ending {r('10.12', -2, None)}. Scripture saying at 10:17: the wording is close to Jeremiah 9:24
    (9:23 in the Greek numbering); the identification is the writer's and no LXX is staged (INFERRED). No citation formula stands in the verse
    (EXTRACTED: the verse is quoted whole above). SBLGNT disclosures at quoted verses: {s('10.12', -2, None)} against RP {r('10.12', -2, None)}, a
    different form of the same verb; {s('10.13', 0, 6)} carries a sign on the negative, RP {r('10.13', 0, 6)}; {s('10.18', 0, 5)} carries a sign on the
    participle, RP {r('10.18', 0, 5)}; at 10:18 SBLGNT also writes the adversative in full, {s('10.18', 8, 13)}, an orthographic difference.""")

# ================================================================ W3-4  11:1-6
row("11.1", "11.6",
    f"""Onset near: {r('11.1', 0, 6)}, a wish that the readers would bear with him, corrected at once, {r('11.1', 6, 10)} (EXTRACTED). No
    connecting particle stands before the wish, and the folly stem stands here for the first time in the book (MEASURED, see W3-3). Onset far: the
    maxim on the Lord's commendation closed 10:12-18 with a full stop (see W3-3). Onset seam grade A. Inside: a chain of grounds, three of them opened by the same grounding particle in second or third place,
    {r('11.2', 0, 5)}, {r('11.4', 0, 5)} and {r('11.5', 0, 2)}, with the fear of {r('11.3', 0, 3)} between the first and the second (EXTRACTED). The bearing verb returns at the end of 11:4, {r('11.4', -2, None)}; counted on the three forms that stand in 11:1 and 11:4, the verb
    stands {n_bear} times in the book, at {v_bear} (MEASURED). Close near: the claim not to fall short, {r('11.5', 2, 8)}, with its concession on speech
    and knowledge, {r('11.6', 0, 10)}, ending {r('11.6', 10, 18)} with a full stop (EXTRACTED). Close far: {r('11.7', 0, 5)}, a question that opens with a
    disjunctive particle and brings in a matter not yet named in 11:1-6, preaching without charge, {r('11.7', 8, 16)} (EXTRACTED words; that the
    matter is new is INFERRED from reading 11:1-6). Close seam grade B: the particle ties the question to the claim before it, so the seam is one of
    subject, not of syntax (INFERRED).""",
    [ref("11.1", 0, 6, "WARRANT-onset:near", "wish formula with the bearing verb and the folly word"),
     ref("10.18", 8, 13, "WARRANT-onset:far", "maxim closing the measure argument"),
     ref("11.6", 10, 18, "WARRANT-close:near", "end of the concession on speech and knowledge, full stop"),
     ref("11.7", 0, 5, "WARRANT-close:far", "question on self-abasement opens the support matter"),
     ref("11.4", -2, None, "inside", "the bearing verb returns"),
     "web:2Cor.11.1-2Cor.11.6 bear with me; betrothed to one husband; another Jesus; not behind the very best apostles"],
    f"""Cut at 11:4/11:5. The bearing verb frames 11:1-4 (EXTRACTED), and 11:5-6, the claim not to fall short of the rival apostles, could head the
    comparison that runs through the support question to the unmasking at 11:13-15, giving 11:1-4 and 11:5-15. This is a serious rival. Not taken
    (INFERRED): 11:5 is joined by the same grounding particle as 11:2 and 11:4 and gives a further reason why the readers should bear with him, and
    11:6 still answers a point of standing (speech and knowledge), while 11:7 turns with a question to conduct about money. The phrase
    {r('11.5', 4, 8)} returns at {r('12.11', 15, 19)} (EXTRACTED), which frames the whole speech and not this row. A merge of 11:1-15 is the other
    reading; it is not taken because the support matter of 11:7-12 has its own opening question and its own asseveration at 11:10.""",
    "Pauline plea for a hearing, with grounds (betrothal figure, fear of deception, claim of equal standing)", "argument_step", P6, "medium",
    f"""Betrothal figure at 11:2; the serpent and Eve at 11:3, an allusion to Genesis 3 (the identification is the writer's, INFERRED); threefold
    'another Jesus, different spirit, different gospel' at 11:4 (EXTRACTED from WEB). SBLGNT disclosures at quoted verses: {s('11.1', 0, 6)}, with two
    signs and a genitive where RP has {r('11.1', 3, 6)}; {s('11.4', -2, None)}, a sign on the verb and a different tense form from RP
    {r('11.4', -2, None)}, so the return of the verb holds in both texts while its form differs; {s('11.5', -3, None)}, the adverb written as one word;
    {s('11.6', -8, None)}, a sign on the participle, which is active where RP reads {r('11.6', 13, 14)}. At 11:3 SBLGNT also has a different word order and a longer text inside sign pairs later in the verse, outside the words quoted here.""")

# ================================================================ W3-5  11:7-15
row("11.7", "11.15",
    f"""Onset near: {r('11.7', 0, 5)}, a question in the first person singular, whose content is free preaching, {r('11.7', 8, 16)} (EXTRACTED). Onset
    far: the concession on speech and knowledge closed at 11:6 with a full stop (see W3-4). Onset seam grade B, as argued there. Inside: support taken
    from other assemblies and from Macedonia (11:8-9), with the denial {r('11.9', 6, 9)} and the pledge in past and future, {r('11.9', -3, None)};
    an asseveration, {r('11.10', 0, 5)}, that {r('11.10', 6, 11)} (EXTRACTED). The pledge is repeated in the same past-and-future pattern at
    {r('11.12', 0, 5)} and given its purpose, {r('11.12', 5, 12)} (EXTRACTED; that 11:12 resumes 11:9 is INFERRED). The people so described are then named
    with a grounding particle, {r('11.13', 0, 4)}, and the masquerade verb (the first twelve letters of {r('11.14', 7, 8)}) stands {n_masq} times
    in the book, at {v_masq} (MEASURED). Close near: a relative clause on their end, {r('11.15', 12, 20)}, with a full stop (EXTRACTED); a sentence
    of judgement after which nothing more is said of them (INFERRED). Close far: {r('11.16', 0, 8)}, with no connecting particle, returning to
    the folly word and the plea of 11:1 (EXTRACTED words; INFERRED resumption). Close seam grade A.""",
    [ref("11.7", 0, 5, "WARRANT-onset:near", "question opening the support matter"),
     ref("11.6", 10, 18, "WARRANT-onset:far", "end of the concession on speech and knowledge"),
     ref("11.15", 12, 20, "WARRANT-close:near", "judgement clause on the rival ministers, full stop"),
     ref("11.16", 0, 8, "WARRANT-close:far", "resumption formula and the folly word"),
     ref("11.12", 0, 5, "inside", "the pledge of 11:9 repeated; links the support matter to the unmasking"),
     "web:2Cor.11.7-2Cor.11.15 preached free of charge; cut off opportunity; false apostles; Satan as an angel of light"],
    f"""Cut at 11:11/11:12, where WEB sets a paragraph mark (EXTRACTED): 11:7-11 on free preaching, closed by {r('11.11', -3, None)}, and 11:12-15 on the
    false apostles. Not taken (INFERRED): the first clause of 11:12 is the practice of 11:9 stated again in the same two tenses, its purpose clause
    needs that practice as its subject, and 11:13 depends through its grounding particle on the people named in 11:12, {r('11.12', 9, 12)}. The short
    sentence at the end of 11:11 closes a pair of questions, not the unit. This is a medium-confidence merge and a reviewer could prefer the cut.""",
    "Pauline defence: unpaid preaching and the unmasking of the rivals", "argument_step", P6, "medium",
    f"""Irony of 'robbing' other assemblies at 11:8. Asseveration at 11:10; the strategy's oath census lists 1:23 and 11:31, and this sentence is
    of the same kind (INFERRED). Two short questions and an appeal to God's knowledge at 11:11; the same three words close the parentheses at
    12:2 and 12:3. Threefold masquerade: the rivals, Satan, his ministers. The denial verb of 11:9 returns at 12:13 and 12:14: its stem stands
    {n_nark} times in the book, at {v_nark} (MEASURED). SBLGNT at 11:9 spells the pronoun of the denial differently and orders two words differently
    inside a sign pair, {s('11.9', -5, None)} against RP {r('11.9', -5, None)}; the quoted denial and pledge are otherwise the same. At 11:14, not
    quoted for a seam, SBLGNT has a sign on the predicate.""")

# ================================================================ W3-6  11:16-21
row("11.16", "11.21",
    f"""Onset near: {r('11.16', 0, 8)}, a resumption formula in the first person singular with no connecting particle, and the purpose
    {r('11.16', 16, 21)} (EXTRACTED). The folly word of 11:1 returns here twice (MEASURED, see W3-3). Onset far: the judgement clause on the rival
    ministers closed 11:7-15 (see W3-5). Onset seam grade A. Inside: the terms of the speech, {r('11.17', 0, 10)}; the reason, {r('11.18', 0, 8)};
    two ironic sentences on the readers' tolerance, {r('11.19', 0, None)} and {r('11.20', 0, 6)}, the second with the same conditional pair
    {n_iftis} times (MEASURED on its first word in 11:20); and a comment on that tolerance, {r('11.21', 0, 7)} (EXTRACTED; that it comments on 11:20 is
    INFERRED). Close near: {r('11.21', 7, 13)}, a parenthesis {r('11.21', 13, 16)}, and {r('11.21', 16, 18)} with a full stop (EXTRACTED). WEB 11:21
    holds both sentences and ends on a full stop (EXTRACTED). The verse holds the close of the preface and the announcement of the boast (the book
    strategy says so; the reading is INFERRED); it is kept whole, the row ends at the full stop after the announcement, and no sentence is divided, so
    no continuation is flagged. Close far: {r('11.22', 0, 3)}, the first of {n_they} questions on the rivals' titles in 11:22-23, counted on the verb
    'they are' at {v_they} (MEASURED). Close seam grade C: the second sentence of 11:21 belongs as much to the boast as to the preface. The crasis
    'I also' stands {n_kago} times in 11:16-23, at {v_kago} (MEASURED), and runs across the seam.""",
    [ref("11.16", 0, 8, "WARRANT-onset:near", "resumption formula, folly word"),
     ref("11.15", 12, 20, "WARRANT-onset:far", "judgement clause closing the unmasking"),
     ref("11.21", 16, 18, "WARRANT-close:near", "announcement of daring ends the preface, full stop"),
     ref("11.22", 0, 3, "WARRANT-close:far", "first title question and its answer"),
     ref("11.21", 0, 7, "inside", "ironic comment on the tolerance described in 11:20"),
     "web:2Cor.11.16-2Cor.11.21 receive me as foolish; you bear with the foolish gladly; in whatever anyone is bold, I am bold also"],
    f"""Two rivals. (a) End the preface at 11:20 and begin the boast row at 11:21, so that the announcement {r('11.21', 16, 18)} heads the boast it
    announces. Not taken (INFERRED): the first sentence of 11:21 answers 11:20 and would then be cut from it, and a verse cannot be divided. (b)
    Keep preface and boast together as 11:16-29 or 11:16-33, the fool's speech as one row. Not taken (INFERRED), on a measured difference: the
    preface addresses the readers (their pronoun stands {n_you20} times in 11:20, MEASURED), while no form of the second-person plural pronoun stands
    anywhere in 11:21-12:10 (MEASURED, count {n_you}) and it returns {n_you11} times in 12:11 (MEASURED); from 11:22 the speech compares 'they' and
    'I'. The preface is therefore a unit about the hearing, and the boast is another. Because the hinge falls inside one verse, this is the least
    secure seam of the part and a reviewer could prefer (b).""",
    "Preface to the fool's speech: terms, irony on the readers' tolerance, announcement", "speech_preface", P6, "medium_low",
    f"""Irony throughout: the wise who bear with fools (11:19), the five abuses borne (11:20). The parenthesis at 11:21, {r('11.21', 13, 16)}, and the
    stronger one at {r('11.23', 3, 5)} mark the speaker stepping outside his speech (INFERRED). The daring verb of {r('10.2', 10, 11)} and
    {r('10.12', 2, 3)} returns twice in 11:21 (EXTRACTED). SBLGNT disclosures: at 11:21 it carries a sign on the verb of weakness and a different
    tense form, {s('11.21', 0, 7)}, RP {r('11.21', 0, 7)}; at 11:17 it orders the words differently inside a sign pair, {s('11.17', 0, 6)}, RP
    {r('11.17', 0, 6)}; at 11:18 it has a sign and no article, {s('11.18', 3, 5)}, RP {r('11.18', 3, 6)}; at 11:20 the last clause is ordered
    differently inside a sign pair, {s('11.20', -6, None)}, RP {r('11.20', -6, None)}; at 11:16 it writes two particles apart, {s('11.16', 8, 12)}, where RP
    writes {r('11.16', 8, 11)}, an orthographic difference.""")

# ================================================================ W3-7  11:22-29
row("11.22", "11.29",
    f"""Onset near: three questions on the rivals' titles, each answered with the same crasis, {r('11.22', 0, None)} (EXTRACTED; RP prints
    {n_q22} question marks in the verse, MEASURED), and a fourth with a heightened answer, {r('11.23', 0, 3)}, {r('11.23', 3, 5)},
    {r('11.23', 5, 7)} (EXTRACTED). No connecting particle opens 11:22. Onset far: the announcement of daring at the end of 11:21 (see W3-6). Onset seam
    grade C, as argued there: the announcement and the boast it announces lie on either side of the seam. Inside: the hardship catalogue that the
    fourth answer opens, from {r('11.23', 7, 10)}: counted beatings and wrecks (11:24-25); the danger noun {n_peril} times, at {v_peril}
    (MEASURED); the adverb 'often' {n_often} times, at {v_often} (MEASURED); paired privations ending {r('11.27', -4, None)}; and, set apart by
    {r('11.28', 0, 3)}, the daily pressure, {r('11.28', 9, 14)} (EXTRACTED). The catalogue is kept whole, as the strategy requires. WEB 11:26 ends
    on a semicolon and RP on a raised point (EXTRACTED), inside the row. Close near: two questions in parallel that turn the list toward weakness,
    {r('11.29', 0, 5)} and {r('11.29', 5, 11)} (EXTRACTED). Close far: {r('11.30', 0, None)}, a conditional sentence with no connecting particle that
    names the principle of the boast (EXTRACTED words; INFERRED function). Close seam grade B: the weakness stem crosses from 11:29 to 11:30, so the
    seam is one of form (the list of phrases ends; a principle, an oath and a narrated incident follow), not of subject (INFERRED).""",
    [ref("11.22", 0, 3, "WARRANT-onset:near", "first title question and answer"),
     ref("11.21", 16, 18, "WARRANT-onset:far", "announcement of daring"),
     ref("11.29", 5, 11, "WARRANT-close:near", "second of two closing questions"),
     ref("11.30", 0, None, "WARRANT-close:far", "principle of boasting in weakness"),
     ref("11.23", 5, 10, "inside", "heightened answer that opens the catalogue"),
     ref("11.28", 0, 3, "inside", "transition to the crowning item; the catalogue is not cut here"),
     "web:2Cor.11.22-2Cor.11.29 are they Hebrews; labours, prisons, stripes, perils; anxiety for all the assemblies; who is weak and I am not weak"],
    f"""Take 11:22-33 as one row, the Damascus escape being the last item of the boast (the strategy's orientation names 11:21b-33 as the boasting
    catalogue). Not taken (INFERRED): the catalogue is built of phrases without finite verbs and of counted events, and it reaches its own close in
    the two questions of 11:29; 11:30 states a principle in a full conditional sentence, 11:31 is an oath, and 11:32-33 is told as a narrative with
    place and ruler, {r('11.32', 0, 7)}. Those are different forms, and the oath stands between the list and the story. A reviewer who reads the escape
    as the list's final and deliberately inglorious entry could prefer the merge. A cut at 11:27/11:28, where WEB sets a paragraph mark (EXTRACTED),
    is rejected: 11:28 names the last and heaviest item and 11:29 depends on it.""",
    "Fool's boast: comparison of titles and hardship catalogue", "boast_catalogue", P6, "medium",
    f"""Comparison in question and answer (11:22-23a); hardship catalogue, one of the three the strategy lists (4:8-9, 6:4-10, 11:23-29). The
    parenthesis {r('11.23', 3, 5)} heightens {r('11.21', 13, 16)}. SBLGNT disclosures: at 11:23 it gives prisons before stripes inside a sign pair,
    {s('11.23', 10, 16)}, where RP has {r('11.23', 10, 16)}; WEB follows the SBLGNT order (EXTRACTED from WEB 11:23). At 11:28 it has a different noun
    and pronoun form under two signs, {s('11.28', 3, 6)}, RP {r('11.28', 3, 6)}. At 11:27 it opens with a sign and without the preposition. The
    numeral of 11:24 is spelled differently in the two texts.""")

# ================================================================ W3-8  11:30-33
row("11.30", "11.33",
    f"""Onset near: {r('11.30', 0, None)} (EXTRACTED): a conditional sentence with no connecting particle, naming what the boast will be about.
    Onset far: the two closing questions of the catalogue at 11:29 (see W3-7). Onset seam grade B, as argued there. Inside: an oath,
    {r('11.31', 0, 4)} with the blessing phrase {r('11.31', 9, 15)} and the denial {r('11.31', -3, None)} (EXTRACTED). Whether the oath vouches for the
    list before it or the incident after it cannot be settled from the words (INFERRED); the row keeps it with the principle it follows and the
    incident it precedes. Then the incident, {r('11.32', 0, 7)}; RP 11:32 ends on a raised point and WEB on a full stop (EXTRACTED), both inside the
    row. Close near: the escape, {r('11.33', -5, None)}, with a full stop (EXTRACTED); the story is complete. Close far: {r('12.1', 0, 5)} and a new subject,
    {r('12.1', 5, 12)} (EXTRACTED). Close seam grade B: 12:1 opens on the same infinitive as {r('11.30', 0, 3)}, so it restarts the reflection on
    boasting and does not leave it (EXTRACTED words; INFERRED weighing).""",
    [ref("11.30", 0, None, "WARRANT-onset:near", "principle of boasting in weakness"),
     ref("11.29", 5, 11, "WARRANT-onset:far", "last question of the catalogue"),
     ref("11.33", -5, None, "WARRANT-close:near", "the escape ends the incident, full stop"),
     ref("12.1", 0, 5, "WARRANT-close:far", "boasting taken up again; visions announced"),
     ref("11.31", -3, None, "inside", "oath formula"),
     "web:2Cor.11.30-2Cor.11.33 I will boast of my weakness; God knows I do not lie; let down in a basket at Damascus"],
    f"""Take 11:30-12:10 as one unit on boasting in weakness. The frame is real (EXTRACTED words; INFERRED frame): {r('11.30', 3, 8)} is answered by
    {r('12.9', 18, 23)}, and 12:5 has the same thought. Not taken (INFERRED): the Damascus incident is a complete story that ends on the escape,
    and 12:1 begins again with its own statement about boasting and its own subject, visions and revelations, which runs unbroken to the maxim of
    12:10. This is a low-to-medium confidence cut: the four verses are a hinge between the catalogue and the vision, and a reviewer could attach them
    to either neighbour (to 11:22-29 as argued under W3-7, or forward as here). Length plays no part in the decision.""",
    "Fool's boast: principle of weakness, oath, and the Damascus escape", "boast_narrative", P6, "medium_low",
    f"""Oath formula at 11:31, one of the two in the strategy's census (1:23, 11:31); it contains a blessing phrase. Short narrative with place,
    official and king. SBLGNT disclosures at quoted verses: at 11:31 a sign and a shorter title, {s('11.31', 0, 8)}, where RP has {r('11.31', 0, 9)};
    at 11:32 the king's name carries a different breathing, {s('11.32', 0, 5)}, the city phrase is ordered differently inside a sign pair and the verse
    has no participle of wishing after the pronoun (EXTRACTED). At the far-close verse SBLGNT reads {s('12.1', 0, 7)}: its second word is the
    necessity verb of {r('11.30', 2, 3, True)}, which would make the echo of 11:30 closer still; RP reads {r('12.1', 0, 7)}. The seam is argued on RP and
    does not depend on either reading.""")

# ================================================================ W3-9  12:1-10
row("12.1", "12.10",
    f"""Onset near: {r('12.1', 0, 5)} and the announcement of a new subject, {r('12.1', 5, 12)} (EXTRACTED). Onset far: the Damascus incident ended on
    the escape at 11:33 (see W3-8). Onset seam grade B, as argued there. Inside: a report in the third person, {r('12.2', 0, 7)}, ending
    {r('12.2', -6, None)}; a second statement, {r('12.4', 0, 5)} and {r('12.4', 5, 9)} (EXTRACTED). The knowing verb in the first person stands
    {n_know} times, at {v_know} (MEASURED). RP 12:3 ends on a dash and WEB on a comma (EXTRACTED), so 12:3-4 is one sentence, inside the row. Then the
    turn to the speaker himself, {r('12.5', 0, 4)} with {r('12.5', 9, 15)}; the restraint, {r('12.6', 10, 12)}; the thorn, given because of the
    revelations, {r('12.7', 0, 5)} and {r('12.7', 8, 13)}; the prayer, {r('12.8', 0, 6)}; and the Lord's answer with its frame, {r('12.9', 0, 3)}
    {r('12.9', 3, 15)}, kept whole and followed in the same verse by the inference {r('12.9', 15, 23)} and its purpose {r('12.9', 23, 31)}
    (EXTRACTED). Close near: {r('12.10', 0, 4)}, a list in which the preposition stands {n_en10} times in RP (MEASURED), and the maxim
    {r('12.10', -6, None)} with a full stop (EXTRACTED). The weakness stem stands {n_weak9} times in the row, at {v_weak9} (MEASURED). Close far:
    {r('12.11', 0, 3)} and {r('12.11', 3, 6)}, with no connecting particle: a look back on the speech, and the readers' pronoun, absent since 11:20
    (MEASURED, see W3-6), returns. Close seam grade A.""",
    [ref("12.1", 0, 5, "WARRANT-onset:near", "boasting taken up; visions announced"),
     ref("11.33", -5, None, "WARRANT-onset:far", "end of the Damascus incident"),
     ref("12.10", -6, None, "WARRANT-close:near", "paradox maxim, full stop"),
     ref("12.11", 0, 3, "WARRANT-close:far", "retrospect on the speech"),
     ref("12.9", 0, 15, "inside", "the Lord's answer with its speech frame, kept whole"),
     ref("12.7", 0, 5, "inside", "the thorn is tied to the revelations"),
     "web:2Cor.12.1-2Cor.12.10 a man in Christ caught up to the third heaven; a thorn in the flesh; my grace is sufficient for you; when I am weak, then am I strong"],
    f"""Cut at 12:6/12:7 into the vision (12:1-6) and the thorn (12:7-10), two episodes with different content. Not taken (INFERRED): RP opens 12:7
    with the revelations as the reason for the thorn, {r('12.7', 0, 8)}, so the second episode is stated as the consequence of the first; the prayer
    and the Lord's answer need the thorn as their antecedent, {r('12.8', 0, 2)}; and the boast in weaknesses announced at 12:5 is not reached until
    12:9-10 (EXTRACTED words). The two staged texts also punctuate 12:6-7 differently (disclosed in the device notes), so a cut at that verse line would
    not fall at the same place in the sentence in both; the rejection does not rest on that. A cut at 12:9/12:10, where WEB sets a paragraph mark
    (EXTRACTED), would separate the inference of 12:10 from the answer it draws on.""",
    "Vision report in the third person, with the thorn, the prayer and a word of the Lord", "vision_report", P6, "high",
    f"""Words of the Lord at 12:9: the book strategy reports that WEB marks one words-of-Jesus quotation in this book, at 12:9, and gives that as
    measured on the raw file (REPORTED here; this writer did not re-measure the raw marker, and the staged 2Cor_web.txt line shows quotation marks and
    word-level markers only, EXTRACTED). The quotation and its frame stand whole inside this row and no seam is near them. Third-person
    self-reference (12:2-5); a doubled parenthesis on 'in the body or out of it' closed each time by {r('12.2', -9, -6)} (12:2, 12:3); the
    self-exaltation clause stands twice in RP 12:7; a threefold prayer; a five-member list; a paradox maxim. SBLGNT disclosures at quoted verses: at
    12:1 {s('12.1', 0, 7)}, three signs, against RP {r('12.1', 0, 7)}; at 12:5 it ends {s('12.5', -1, None)}, a sign and no pronoun, RP
    {r('12.5', -2, None)}; at 12:7 it prints {s('12.7', 0, 6)}, a full stop after the revelations and a signed conjunction, which joins the first five
    words to 12:6 and starts a new sentence, where RP reads {r('12.7', 0, 8)} as one clause; the second self-exaltation clause stands in SBLGNT inside
    a sign pair and the name is spelled {s('12.7', 14, 16)}, RP {r('12.7', 13, 15)}. At 12:9, in the Lord's words, SBLGNT reads {s('12.9', 8, 14)},
    two signs, a shorter text and a different verb form, RP {r('12.9', 8, 15)}; and {s('12.9', 20, 22)} with a sign, RP {r('12.9', 21, 23)}. At
    12:10 SBLGNT has a sign and a conjunction for the last preposition, so the preposition stands {n_en10s} times there (MEASURED). At 12:3 and 12:6
    it carries one sign each, outside every quotation in this row.""", wj=True)

# ================================================================ W3-10  12:11-13
row("12.11", "12.13",
    f"""Onset near: {r('12.11', 0, 3)}, a verdict on the speech just made, with no connecting particle, and at once the readers,
    {r('12.11', 3, 6)} (EXTRACTED). The folly stem stands here for the last time in the book (MEASURED: {v_fool}). Onset far: the paradox maxim closed
    12:1-10 with a full stop (see W3-9). Onset seam grade A. Inside: the commendation owed, {r('12.11', 6, 12)}, using the commending verb of
    10:12 and 10:18 (MEASURED, see W3-3); the claim of 11:5 in nearly the same words, {r('12.11', 12, 19)} beside {r('11.5', 2, 8)} (EXTRACTED), which
    frames the fool's speech (INFERRED); the signs, {r('12.12', 0, 8)}; and a question about the one thing in which the readers came off worse.
    Close near: {r('12.13', 12, 17)} and the ironic request {r('12.13', 17, 22)} with a full stop (EXTRACTED). Close far: {r('12.14', 0, 7)}, an
    attention particle and the announcement of a third coming (EXTRACTED). Close seam grade B: the burden verb crosses the seam, {r('12.13', 14, 17)}
    answered by {r('12.14', 7, 11)} (EXTRACTED); the weighing is that 12:11-13 looks back on the speech and on the first stay, while 12:14 looks
    forward to the visit (INFERRED).""",
    [ref("12.11", 0, 3, "WARRANT-onset:near", "verdict on the speech; last use of the folly word"),
     ref("12.10", -6, None, "WARRANT-onset:far", "maxim closing the vision report"),
     ref("12.13", 17, 22, "WARRANT-close:near", "ironic request for pardon, full stop"),
     ref("12.14", 0, 7, "WARRANT-close:far", "third coming announced"),
     ref("12.11", 12, 19, "inside", "claim of 11:5 repeated; frame of the speech"),
     "web:2Cor.12.11-2Cor.12.13 I have become foolish; signs of an apostle; forgive me this wrong"],
    f"""Two rivals. (a) Join 12:11-13 to 12:1-10 as the end of the fool's speech, which the strategy's orientation runs to 12:13. Not taken
    (INFERRED): 12:10 closes on a maxim and a full stop, and 12:11 is a different act, a verdict on the speech addressed to the readers, whose pronoun
    has been absent since 11:20 (MEASURED). The row is the speech's epilogue and stays inside the same parent. (b) Run 12:11-18 together on the burden
    matter, which continues at {r('12.14', 7, 11)} and {r('12.16', 2, 6)} (EXTRACTED). Not taken (INFERRED): 12:14 opens the visit section with an
    attention particle and the ordinal that returns at {r('13.1', 0, 5)}; the ordinal stands {n_third} times in the book, at {v_third} (MEASURED). The
    catchword is recorded as a hook. A reviewer could prefer (b); the confidence is medium.""",
    "Epilogue to the fool's speech: verdict, claim of standing, signs of an apostle, ironic apology", "speech_epilogue", P6, "medium",
    f"""Frame of the speech: folly word (11:1, 12:11) and the claim of standing (11:5, 12:11). Irony in the request for pardon. SBLGNT disclosures
    at quoted verses: at 12:11 it reads {s('12.11', 0, 2)}, a sign on the adjective and no participle of boasting after it, RP {r('12.11', 0, 3)};
    and {s('12.11', -7, -4)}, the adverb written as one word, RP {r('12.11', 15, 19)}. At 12:12 and 12:13 it carries signs outside the words quoted
    here (12:12 on the noun of endurance and on a particle; 12:13 on the verb of the question).""")

# ================================================================ W3-11  12:14-18
row("12.14", "12.18",
    f"""Onset near: {r('12.14', 0, 7)}, an attention particle, the ordinal and the readiness to come, then the promise {r('12.14', 7, 11)}
    (EXTRACTED). Onset far: the ironic request for pardon closed 12:11-13 (see W3-10). Onset seam grade B, as argued there. Inside: the reason,
    {r('12.14', 11, 18)}, with a maxim on parents and children; the pledge {r('12.15', 0, 6)}; a concession, {r('12.16', 0, 6)}, and the suspicion it
    leaves open, {r('12.16', 6, 12)} (EXTRACTED; RP has no verb of saying there, and WEB supplies 'But you might say', EXTRACTED from WEB); then
    questions, of which RP prints {n_q1718} in 12:17-18 (MEASURED on its question marks), with the sending of Titus between them,
    {r('12.18', 0, 2)}. Close near: the last two questions, {r('12.18', 10, 19)}, the second without a verb (EXTRACTED); the series ends there. Close
    far: {r('12.19', 0, 5)}, a question about the whole defence with no connecting particle, answered {r('12.19', 5, 11)} (EXTRACTED). Close seam
    grade B: the subject changes from money and envoys to the purpose of everything said, but the visit announced at 12:14 is still in view at 12:20-21
    (INFERRED).""",
    [ref("12.14", 0, 7, "WARRANT-onset:near", "third coming announced"),
     ref("12.13", 17, 22, "WARRANT-onset:far", "ironic request closing the epilogue"),
     ref("12.18", 10, 19, "WARRANT-close:near", "last two questions of the series"),
     ref("12.19", 0, 5, "WARRANT-close:far", "question about the whole defence"),
     ref("12.16", 6, 12, "inside", "the suspicion answered by the questions on Titus"),
     "web:2Cor.12.14-2Cor.12.18 third time ready to come; not your possessions but you; did Titus take advantage of you"],
    f"""Take 12:14-21 as one unit on the coming visit: the coming verb stands in 12:14 and again in 12:20 and 12:21 (EXTRACTED), and WEB's next
    paragraph mark after 12:14 is at 12:19 (EXTRACTED). Not taken (INFERRED): 12:14-18 is about one matter, burden, gain and the envoys, and ends when
    its questions end; 12:19 steps back from the whole defence, {r('12.19', 11, 14)}, and gives its purpose, and the fear of 12:20-21 is grounded on that
    purpose by its particle. A cut at 12:15/12:16, at the concession {r('12.16', 0, 2)}, is rejected (INFERRED) because 12:16 denies the same burden in other words, {r('12.16', 2, 6)}, and the questions that follow answer the suspicion it voices.""",
    "Announcement of the third visit and defence of financial conduct", "visit_announcement", P6, "medium",
    f"""Maxim on parents and children (12:14); pair 'spend and be spent' (12:15); an objection voiced in the opponent's terms (12:16); rhetorical
    questions (12:17-18). SBLGNT disclosures at quoted verses: at 12:14 {s('12.14', 0, 11)}, a signed demonstrative after the ordinal and a sign on
    the promise verb with no pronoun after it, RP {r('12.14', 0, 11)}; with the demonstrative the wording stands closer to {r('13.1', 0, 2)}, and the
    onset does not depend on it. At 12:16 SBLGNT writes the adversative in full, {s('12.16', 6, 12)}, an orthographic difference. At 12:15, not
    quoted for a seam beyond its first six words, SBLGNT carries two signs in the second half and punctuates it as a question.""")

# ================================================================ W3-12  12:19-21
row("12.19", "12.21",
    f"""Onset near: {r('12.19', 0, 5)}, a question to the readers about what all this speaking has been, with no connecting particle; the answer,
    {r('12.19', 5, 11)}; and the purpose with a vocative, {r('12.19', 11, 19)} (EXTRACTED). The vocative stands {n_beloved} time in chapters 10-13, at
    {v_beloved} (MEASURED). Onset far: the series of questions on Titus ended at 12:18 (see W3-11). Onset seam grade B. Inside: one sentence of fear
    runs from {r('12.20', 0, 4)} to the end of 12:21: RP 12:20 ends on a raised point and WEB on a comma (EXTRACTED), and 12:21 continues with
    {r('12.21', 0, 10)}. The list of 12:20 has {n_vice} nouns after the second conjunction of fearing (MEASURED). Close near: the mourning over the
    unrepentant, {r('12.21', 10, 15)}, ending {r('12.21', -3, None)} with a full stop (EXTRACTED). Close far: {r('13.1', 0, 5)}, with no connecting
    particle and the ordinal first, followed by a legal saying, {r('13.1', 5, 14)} (EXTRACTED). Close seam grade B: two catchwords cross it. The coming
    verb stands at 12:20, 12:21, 13:1 and 13:2, and the participle for those who sinned before stands {n_sinned} times in the book, at {v_sinned}
    (MEASURED), once on each side: {r('12.21', 13, 15)} and {r('13.2', 11, 13)}. The weighing is that the sentence of fear ends at 12:21 and 13:1
    begins a formal warning (INFERRED).""",
    [ref("12.19", 0, 5, "WARRANT-onset:near", "question about the whole defence"),
     ref("12.18", 10, 19, "WARRANT-onset:far", "end of the questions on Titus"),
     ref("12.21", -3, None, "WARRANT-close:near", "end of the sentence of fear, full stop"),
     ref("13.1", 0, 5, "WARRANT-close:far", "third coming stated; warning begins"),
     ref("12.20", 0, 4, "inside", "the fear grounded on the purpose stated in 12:19"),
     "web:2Cor.12.19-2Cor.12.21 all things for your edifying; I am afraid that when I come; mourn for many who have sinned"],
    f"""Merge 12:19-13:4, or begin a warning unit at 12:20 and run it to 13:4, on the two catchwords just measured. This is the strongest rival in
    the part after the one at 11:21. Not taken (INFERRED): 12:19-21 says what the speaker fears to find and to suffer, in one sentence governed by a
    verb of fearing; 13:1-4 says what he will do, with a legal saying, a repeated forewarning and the words {r('13.2', -2, None)}. The first is
    apprehension and the second is a judicial warning. A start at 12:20 is rejected because its grounding particle hangs the fear on the purpose
    stated in 12:19, {r('12.19', 15, 19)} (EXTRACTED). Confidence is medium-low; a reviewer could reasonably prefer 12:19-13:4.""",
    "Pauline statement of purpose with a sentence of fear and a vice list", "warning", P6, "medium_low",
    f"""Vice list of eight (12:20) and a triad of sexual sins (12:21); the humbling of the speaker by God (12:21) answers the lowliness charged at
    10:1 (INFERRED). The building noun (the first seven letters of {r('12.19', 18, 19, True)}) stands {n_build} times in chapters 10-13, at {v_build}
    (MEASURED). SBLGNT disclosures at quoted verses: at 12:19 it opens with a different adverb under a sign, {s('12.19', 0, 2)}, RP
    {r('12.19', 0, 2)}, and reads {s('12.19', 5, 10)}, a sign and a different preposition with no article, RP {r('12.19', 5, 11)}; SBLGNT ends 12:19 on a
    comma and so joins it to 12:20, where RP prints a full stop (EXTRACTED); this is recorded and is not used as a warrant. WEB's 'Again' follows the RP
    adverb (EXTRACTED from WEB 12:19). At 12:20 SBLGNT has the first two nouns of the list in the singular under two signs, RP in the plural. At
    12:21 it reads {s('12.21', 0, 9)}, a sign pair and two signs, RP {r('12.21', 0, 10)}.""")

# ================================================================ W3-13  13:1-4
row("13.1", "13.4",
    f"""Onset near: {r('13.1', 0, 5)}, the ordinal first and no connecting particle (EXTRACTED); the ordinal stands {n_third} times in the book, at
    {v_third} (MEASURED), so this restates 12:14 as a fact. A legal saying follows without a citation formula, {r('13.1', 5, 14)} (EXTRACTED); WEB sets
    it in quotation marks (EXTRACTED), and its wording is close to Deuteronomy 19:15 (the identification is the writer's and no LXX is staged, INFERRED).
    Onset far: the sentence of fear ended at 12:21 (see W3-12). Onset seam grade B, as argued there. Inside: the forewarning, {r('13.2', 0, 3)}, to
    {r('13.2', 11, 13)} and the rest, that {r('13.2', -2, None)}; its ground, {r('13.3', 0, 8)} (EXTRACTED). RP prints no full stop from the start of
    13:2 until after the first sentence of 13:4 (MEASURED: 13:2 and 13:3 end on a raised point); WEB 13:2 ends on a comma (EXTRACTED). Close near:
    two parallel sentences on weakness and life, {r('13.4', 0, 11)} and {r('13.4', 11, 17)} {r('13.4', 17, 26)} with a full stop (EXTRACTED). Close far:
    {r('13.5', 0, 7)}, the reflexive pronoun first, repeated in {r('13.5', 7, 9)}, with no connecting particle (EXTRACTED): the testing is turned on the
    readers (INFERRED). Close seam grade B: the proof stem (the first five letters of {r('13.3', 1, 2)}) crosses it, standing {n_proof} times in
    chapter 13, at {v_proof} (MEASURED).""",
    [ref("13.1", 0, 5, "WARRANT-onset:near", "third coming stated as fact"),
     ref("12.21", -3, None, "WARRANT-onset:far", "end of the sentence of fear"),
     ref("13.4", 17, 26, "WARRANT-close:near", "second of the parallel sentences, full stop"),
     ref("13.5", 0, 7, "WARRANT-close:far", "reflexive first: the readers are to test themselves"),
     ref("13.1", 5, 14, "inside", "legal saying kept with the statement it follows"),
     ref("13.2", -2, None, "inside", "the warning itself"),
     "web:2Cor.13.1-2Cor.13.4 third time I am coming; two or three witnesses; I will not spare; crucified through weakness, lives through the power of God"],
    f"""Take 13:1-10 as one unit, the warning for the third visit up to the statement of why it is written (13:10). The links are real: the proof
    stem runs from 13:3 through 13:7, and weakness and power at 13:3-4 return at {r('13.9', 0, 9)} (EXTRACTED). Not taken (INFERRED): 13:5 reverses
    the direction of the testing, from the proof the readers seek of Christ speaking in the apostle, {r('13.3', 0, 8)}, to a test they are to apply
    to themselves, and it does so with a fronted reflexive and no connective; 13:1-4 is a warning and 13:5-10 is exhortation, hope and prayer. A cut at
    13:1/13:2, leaving the statement and the legal saying alone, is rejected because the forewarning of 13:2 is what the witnesses saying is there to support (INFERRED). Confidence is medium.""",
    "Pauline warning before a visit, with a legal saying and a christological ground", "warning", P6, "medium",
    f"""Legal saying at 13:1, in the strategy's census of scripture citations. Doubled forewarning verb and the absent and present pair at 13:2.
    Antithesis of weakness and power, of Christ and then of the apostles, in parallel sentences at 13:4; the weakness stem stands {n_weak13} times
    in 13:1-10, at {v_weak13} (MEASURED). SBLGNT disclosures at quoted verses: at 13:4 it reads {s('13.4', 0, 3)}, a sign on the particle and no
    conditional after it, RP {r('13.4', 0, 4)}; and {s('13.4', 16, 18)}, a sign and an active form, RP {r('13.4', 17, 19)}. At 13:2, outside the
    words quoted for a seam, SBLGNT has a sign on the adverb of time and no verb of writing after it, {s('13.2', 7, 12)}, RP {r('13.2', 7, 13)}.""")

# ================================================================ W3-14  13:5-10
row("13.5", "13.10",
    f"""Onset near: {r('13.5', 0, 7)} and {r('13.5', 7, 9)}: the reflexive pronoun stands first in both clauses and no connecting particle opens
    the verse (EXTRACTED). The verb forms are read as commands (the writer's reading, as WEB also renders them; INFERRED), and the seam rests on the
    fronted reflexive and the missing connective. Onset far: the parallel sentences on weakness and life closed 13:1-4 (see W3-13). Onset seam grade B,
    as argued there. Inside: the proof stem stands {n_proof5} times in 13:5-7, at {v_proof5} (MEASURED), from {r('13.5', -4, None)} through
    {r('13.6', 0, 4)} to the prayer, {r('13.7', 0, 5)}; then a ground on the truth (13:8) and a joy and a second prayer, {r('13.9', 0, 9)} and
    {r('13.9', 9, 16)} (EXTRACTED). Close near: a statement of why this is written, {r('13.10', 0, 5)} and {r('13.10', 5, 10)}, ending on the authority
    given {r('13.10', 18, 24)} with a full stop (EXTRACTED). The authority clause repeats 10:8, {r('10.8', 16, 22)}, and the absent and present pair
    repeats 10:1-2 and 10:11 (MEASURED, see W3-1), so the close of this row is also the close of the parent (INFERRED). Close far:
    {r('13.11', 0, 3)}, a closing adverb, a vocative and the first of a run of short commands (EXTRACTED words; INFERRED labels). The vocative form
    stands {n_bro} times in chapters 10-13, at {v_bro} (MEASURED), and at 11:9 it is a nominative with the article, so 13:11 is its only use in
    address there (INFERRED from reading 11:9). Close seam grade A.""",
    [ref("13.5", 0, 7, "WARRANT-onset:near", "fronted reflexive, no connective"),
     ref("13.4", 17, 26, "WARRANT-onset:far", "end of the warning"),
     ref("13.10", 18, 24, "WARRANT-close:near", "authority for building, repeating 10:8, full stop"),
     ref("13.11", 0, 3, "WARRANT-close:far", "closing adverb and vocative"),
     ref("13.10", 0, 5, "inside", "statement of the purpose of writing"),
     "web:2Cor.13.5-2Cor.13.10 examine yourselves; we pray that you do no evil; authority for building up and not for tearing down"],
    f"""Cut at 13:9/13:10 and let 13:10 stand alone as the conclusion of the whole of chapters 10-13, since its first words point back over more than
    13:5-9 and its authority clause answers 10:8 (EXTRACTED words; INFERRED reach). Not taken (INFERRED): the sharpness it hopes to avoid,
    {r('13.10', 5, 10)}, is the alternative to the restoration prayed for in 13:9, and a one-verse conclusion would be cut from its nearest ground; the
    verse closes this row and, with it, the parent. A cut at 13:6/13:7, where WEB sets a paragraph mark (EXTRACTED), is rejected because the proof
    words continue through 13:7.""",
    "Pauline exhortation to self-testing, with prayer and a statement of the purpose of writing", "exhortation", P6, "medium",
    f"""Play on approved and disapproved through 13:5-7. First-person plural for the apostles against second-person plural for the readers.
    Frame of the parent: authority for building and not for tearing down (10:8, 13:10); the tearing-down noun also stands at 10:4. SBLGNT
    disclosures at quoted verses: at 13:7 the prayer verb is plural and signed, {s('13.7', 0, 5)}, where RP has the singular, {r('13.7', 0, 5)};
    at 13:9 {s('13.9', 9, 12)}, a sign and no particle, RP {r('13.9', 9, 13)}; at 13:10 the subject and verb are ordered differently inside a sign
    pair, {s('13.10', 10, 24)}, RP {r('13.10', 10, 24)}, the authority clause being otherwise the same. At 13:5 SBLGNT carries a sign pair on the name
    and a sign on the pronoun, outside the words quoted here.""")

# ================================================================ W3-15  13:11-14
row("13.11", "13.14",
    f"""Onset near: {r('13.11', 0, 3)}: a closing adverb, the vocative, and the first of {n_te} second-person plural verb forms in the verse
    (MEASURED by their endings; that they are commands is the writer's reading, INFERRED). Onset far: the statement of the purpose of writing closed
    the defence at 13:10 with the authority clause of 10:8 (see W3-14). Onset seam grade A. Inside: the promise attached to the commands,
    {r('13.11', 9, 19)}; a command to greet, {r('13.12', 0, None)}; a greeting passed on, {r('13.13', 0, None)} (EXTRACTED). Close near: the
    benediction in three members, {r('13.14', 0, 6)} to {r('13.14', -4, -1)}, and in RP the last word {r('13.14', -1, None)} (EXTRACTED). Close far:
    none; 13:14 is the last verse of the book in WEB and RP (MEASURED on the staged files). Close seam grade A, the end of the letter. Numbering: WEB
    and RP count the kiss, the saints' greeting and the benediction as 13:12, 13:13 and 13:14; SBLGNT joins the first two as
    sbl:2Cor.13.12 (= WEB 13:12-13) and numbers the benediction sbl:2Cor.13.13 (= WEB 13:14), and has no 13:14 (EXTRACTED, 2Cor_sbl.txt and
    verse_check.json). The span uses WEB keys.""",
    [ref("13.11", 0, 3, "WARRANT-onset:near", "closing adverb and vocative"),
     ref("13.10", 18, 24, "WARRANT-onset:far", "authority clause closing the defence"),
     ref("13.14", -4, None, "WARRANT-close:near", "end of the benediction; last words of the book in RP"),
     ref("13.12", 0, None, "inside", "command to greet"),
     ref("13.13", 0, None, "inside", "greeting passed on; in SBLGNT the second half of its 13:12, which equals WEB 13:12-13"),
     "web:2Cor.13.11-2Cor.13.14 finally, brothers, rejoice; greet one another with a holy kiss; the grace of the Lord Jesus Christ"],
    f"""Divide the closing by its forms into three rows: final commands with the peace promise (13:11), greetings (13:12-13) and benediction
    (13:14). WEB sets paragraph marks at 13:13 and 13:14 (EXTRACTED), and the closed 1 Corinthians rows end on small frame rows of that kind
    (EXTRACTED from book_chunks/1Cor/chunks.jsonl, whose last three spans are 16:19-20, 16:21-22 and 16:23-24). Not taken (INFERRED): the members
    here are one or two short sentences each, none opens on a marker of its own, and the one opening device, {r('13.11', 0, 2)}, heads them all; the
    closing is the unit and the three forms are recorded as its parts. A reviewer who wants the benediction as its own frame row has a defensible
    case; the confidence is medium for that reason. A second rival, joining 13:11 to 13:5-10 on the catchword {r('13.9', -1, None, True)} and
    {r('13.11', 3, 4)}, is rejected because the closing adverb and vocative stand between them and 13:10 has closed the defence on its frame.""",
    "Letter closing: final commands with a peace promise, greetings, benediction", "letter_closing", P7, "medium",
    f"""Five short commands and a promise of God's presence; the catchword of restoration links 13:9 and 13:11 (EXTRACTED). Holy kiss; greeting from
    all the saints; benediction naming the Lord Jesus Christ, God and the Holy Spirit. NUMBERING ZONE (13:12-14): every SBLGNT citation here carries
    both numbers. SBLGNT prints the kiss and the saints' greeting as one verse, sbl:2Cor.13.12 (= WEB 13:12-13) {_slice(SBL[(13, 12)], None, None)}
    (EXTRACTED), the same words as RP 13:12 and 13:13. Its benediction, sbl:2Cor.13.13 (= WEB 13:14), ends {s('13.13', -3, None).split(' ', 1)[1]},
    with a sign on the last word and without the closing word that RP has, {r('13.14', -1, None)} (EXTRACTED). WEB 13:14 ends 'Amen.' (EXTRACTED),
    with RP. At 13:11 SBLGNT differs from RP only in punctuation and in the character used for the elision mark (EXTRACTED by collating the words of the two staged verses).""")

# ---------------------------------------------------------------- self-checks before writing
assert strip(" ".join(RP[(13, 12)].split() + RP[(13, 13)].split())) == strip(SBL[(13, 12)])
assert [strip(x) for x in RP[(13, 11)].split()] == [strip(x) for x in SBL[(13, 11)].split()]
# tiling
keys = [k for k in sorted(WEB) if (10, 1) <= k <= (13, 14)]
got = []
for rw in ROWS:
    a, b = [tuple(int(x) for x in p.split(".")[1:]) for p in rw["span"].split("-")]
    got += [k for k in sorted(WEB) if a <= k <= b]
assert got == keys, "tiling"
# WEB sentence ends
for rw in ROWS:
    b = tuple(int(x) for x in rw["span"].split("-")[1].split(".")[1:])
    t = WEB[b].rstrip().rstrip("”’\"'")
    if t[-1] not in ".?!": print("WEB END NOT TERMINAL:", rw["decision_id"], b, WEB[b][-30:])
# disclosure duty: RP quotes in warrant fields at verses where the pair differ on or across a sign, or are not contiguous in SBLGNT
GREEK = re.compile(r"[Ͱ-Ͽἀ-῿][Ͱ-Ͽἀ-῿̀-ͯ’ʼ··,.;:\s]*")
REF = re.compile(r"\b(rp|sbl|web):2Cor\.(\d+)\.(\d+)")
SMAP = {(13, 13): (13, 12), (13, 14): (13, 13)}


def sbl_tokens(k):
    k = SMAP.get(k, k); out, inpair = [], False
    for w in SBL.get(k, "").split():
        signed = inpair or any(ch in w for ch in SIGNS)
        if "⸂" in w: inpair = True
        if "⸃" in w: inpair = False
        if strip(w): out.append((strip(w), signed))
    return out


owed = 0
for rw in ROWS:
    for fld in ("boundary_rationale", "boundary_evidence_refs", "strongest_rejected_alternative"):
        for st in ([rw[fld]] if isinstance(rw[fld], str) else rw[fld]):
            for m in GREEK.finditer(st):
                prev = [x for x in REF.finditer(st) if x.start() < m.start() and x.group(1) in ("rp", "sbl")]
                if not prev or prev[-1].group(1) != "rp": continue
                k = (int(prev[-1].group(2)), int(prev[-1].group(3)))
                qw = [strip(w) for w in m.group(0).split() if strip(w)]
                toks = sbl_tokens(k); ok = False
                for i in range(len(toks) - len(qw) + 1):
                    if [t for t, _ in toks[i:i + len(qw)]] == qw and not any(sg for _, sg in toks[i:i + len(qw)]): ok = True
                if not ok:
                    sk = SMAP.get(k, k); tok = f"sbl:2Cor.{sk[0]}.{sk[1]}"
                    owed += 1
                    if tok not in rw["device_notes"]:
                        print("DISCLOSURE OWED, NOT MET:", rw["decision_id"], fld, f"{k[0]}:{k[1]}", m.group(0).strip())
print("disclosure hits (quote at a verse where the pair differ on a sign or are not contiguous):", owed)
out = Path(__file__).resolve().parent / "W3.jsonl"
out.write_text("".join(json.dumps(rw, ensure_ascii=False) + "\n" for rw in ROWS), encoding="utf-8")
if "--quotes" in sys.argv:
    seen = set()
    for x in LOG:
        if x not in seen: seen.add(x); print(x[1], x[2], "|", x[3])
print("rows", len(ROWS))
for rw in ROWS: print(rw["decision_id"], rw["span"], rw["unit_type"], rw["confidence"])
