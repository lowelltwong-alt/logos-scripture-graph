"""W11 row-generator library (lane matt_writer_W11_a1#e1). Splices Greek from the witnesses by word index, slices
WEB English from the clean WEB text, asserts every mark claim against pmarks, and checks each row's disclosure set.
Reads only pinned inputs; writes nothing itself (gen_rows.py writes under OUT\\work)."""
import json, re, sys
sys.dont_write_bytecode = True
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
sys.path.insert(0, SP + r"\Matt\tools")
import matt_lib as R  # noqa: E402

W = R.load_witnesses()
PM = R.load_pmarks()
INV = json.load(open(SP + r"\Matt\matt_device_inventory.json", encoding="utf-8"))
ATTR_G, ATTR_E = INV["attribution"]["greek"], INV["attribution"]["english"]
TRAIL = " ,.;\u037e\u00b7\u0387"
ORDER = [(c, v) for c in sorted(R.LAST_VERSE) for v in range(1, R.LAST_VERSE[c] + 1)]
POS = {x: i for i, x in enumerate(ORDER)}


def k(r):
    _, c, v = r.split(".")
    return (int(c), int(v))


SETS = {"P": {k(r) for r in PM["rp_paragraph_starts"]}, "WP": {k(r) for r in PM["web_paragraph_starts"]},
        "WM": {k(r) for r in PM["web_paragraph_midverse"]}, "SG": {k(r) for r in PM["sbl_variant_sites"]},
        "DF": {k(r) for r in PM["rp_sbl_differences"]}, "FN": {k(r) for r in PM["web_footnote_verses"]}}
QUOTES, CUR = [], []
OPEN_SIGN, CLOSE_SIGN = "\u2e02\u2e04", "\u2e03\u2e05"


def cv(ref):
    c, v = ref.split(".")
    return int(c), int(v)


def G(ref, i, j, wit="rp"):
    """Greek slice: words i..j-1 of the witness verse, trailing punctuation stripped, with its witness tag."""
    ws = W[wit][cv(ref)].split(" ")
    assert 0 <= i < j <= len(ws), (wit, ref, i, j, len(ws))
    s = " ".join(ws[i:j]).rstrip(TRAIL)
    assert s and s in W[wit][cv(ref)], (wit, ref, s)
    QUOTES.append((wit, ref, s))
    return '"%s" (%s:Matt.%s)' % (s, wit, ref)


def S(ref, i, j):
    return G(ref, i, j, "sbl")


def E(ref, phrase):
    """WEB slice: the phrase must stand byte-exact in the clean WEB verse; no footnote marker, no inner quotes."""
    raw = W["web"][cv(ref)]
    assert phrase in raw, (ref, phrase)
    assert "[fn]" not in phrase and not any(ch in phrase for ch in '\u201c\u201d\u2018"'), (ref, phrase)
    QUOTES.append(("web", ref, phrase))
    return "\u201c%s\u201d (web:Matt.%s)" % (phrase, ref)


def _mark(kind, ref, want):
    x = cv(ref)
    assert (x in SETS[kind]) == want, ("mark claim false", kind, ref, want)
    CUR.append((kind, x, want))
    return "%d:%d" % x


def P(r): return _mark("P", r, True)          # RP pilcrow at r
def NP(r): return _mark("P", r, False)        # no RP pilcrow at r
def WP(r): return _mark("WP", r, True)        # WEB paragraph starts at r
def NWP(r): return _mark("WP", r, False)      # WEB starts no paragraph at r
def WM(r): return _mark("WM", r, True)        # WEB mid-verse paragraph start in r
def SG(r): return _mark("SG", r, True)        # SBLGNT sign verse r
def DF(r): return _mark("DF", r, True)        # RP/SBLGNT difference verse r
def ND(r): return _mark("DF", r, False)       # no RP/SBLGNT difference at r
def FN(r): return _mark("FN", r, True)        # WEB footnote verse r


def begin():
    CUR.clear()


def coverage(first, last):
    """The row's owed disclosures: RP and WEB marks on the first verse, inside, and on the verse after; every sign
    verse and footnote verse of the span; every WEB mid-verse start inside."""
    span = ORDER[POS[first]:POS[last] + 1]
    nxt = ORDER[POS[last] + 1]
    have = {(kd, x) for kd, x, _ in CUR}
    miss = []
    for kd in ("P", "WP"):
        for x in (span[0], nxt):
            if (kd, x) not in have:
                miss.append("%s on %d:%d (claim or deny)" % (kd, *x))
        for x in span[1:]:
            if x in SETS[kd] and (kd, x) not in have:
                miss.append("%s inside at %d:%d" % (kd, *x))
    for kd in ("SG", "FN", "WM"):
        for x in span:
            if x in SETS[kd] and (kd, x) not in have:
                miss.append("%s at %d:%d" % (kd, *x))
    return miss


def sbl_tokens(text):
    toks, inside, pending = [], False, False
    for raw in text.split():
        if any(c in OPEN_SIGN for c in raw):
            inside = True
        sk = R.skeleton(raw).split()
        signed = inside or pending or any(c in R.SIGLA for c in raw)
        pending = not sk and any(c in R.SIGLA and c not in CLOSE_SIGN for c in raw)
        toks += [(t, signed) for t in sk]
        if any(c in CLOSE_SIGN for c in raw):
            inside = False
    return toks


def sbl_status(q, x):
    qt, st = R.skeleton(q).split(), sbl_tokens(W["sbl"].get(x, ""))
    hits = [all(not f for _, f in st[i:i + len(qt)]) for i in range(len(st) - len(qt) + 1)
            if [t for t, _ in st[i:i + len(qt)]] == qt]
    return "not_contiguous" if not hits else ("contiguous_unsigned" if any(hits) else "on_sign")


FIELDS = ["decision_id", "book", "model_id", "chunk_index_in_book", "span", "boundary_rationale",
          "boundary_evidence_refs", "strongest_rejected_alternative", "literature_type_guess", "confidence",
          "strong_or_hebrew_tags_used", "wj_or_red_letter_considered", "frontier_flag_considered", "non_authorizing",
          "review_status", "parent_collection", "unit_type", "writer_part", "writer_decision_id",
          "writer_attempt_id", "observed_substrate_signals", "device_notes", "language"]


def make_row(n, first, last, parent, br, refs, sra, lit, conf, tags, wj, frontier, signals, notes):
    miss = coverage(cv(first), cv(last))
    d = {"decision_id": "W11-%03d" % n, "book": "Matt", "model_id": "M8_fable", "chunk_index_in_book": n,
         "span": "Matt.%s-Matt.%s" % (first, last), "boundary_rationale": br, "boundary_evidence_refs": refs,
         "strongest_rejected_alternative": sra, "literature_type_guess": lit, "confidence": conf,
         "strong_or_hebrew_tags_used": tags, "wj_or_red_letter_considered": wj, "frontier_flag_considered": frontier,
         "non_authorizing": True, "review_status": "pending", "parent_collection": parent,
         "unit_type": "passion_scene", "writer_part": "W11", "writer_decision_id": "W11-%03d" % n,
         "writer_attempt_id": "matt_writer_W11_a1", "observed_substrate_signals": signals,
         "device_notes": notes + " " + ATTR_G + ". " + ATTR_E + ".", "language": "G"}
    assert list(d) == FIELDS
    return d, miss


import os  # noqa: E402
LEX = os.path.join(os.path.dirname(os.path.abspath(__file__)), "lex")
LOOKED = set()


def _lemma_occ(g):
    """RP occurrence list for Strong's number g, read from this lane's saved `lemma` output (lexical_layer.py)."""
    LOOKED.add(g)
    for ln in open(os.path.join(LEX, "lemma_G%d.txt" % int(g[1:])), encoding="utf-8"):
        if ln.startswith("rp occurrences in Matt"):
            tail = ln.split("]:", 1)[1].split()
            n, refs = int(tail[0]), tail[1:]
            assert n == len(refs), (g, n, len(refs))
            return n, ["%s:%s" % tuple(r.split(".")[1:]) for r in refs]
    raise AssertionError("no rp occurrence line for " + g)


def lem(g, chap=None):
    """Distinct RP verses of Matthew holding g (optionally only chapter chap), as 'C:V, C:V'."""
    _, refs = _lemma_occ(g)
    out = []
    for r in refs:
        if (chap is None or int(r.split(":")[0]) == chap) and r not in out:
            out.append(r)
    return ", ".join(out)


def lemn(g):
    """RP occurrence count of g in Matthew (tokens, as the layer counts them)."""
    return _lemma_occ(g)[0]


def where(ref, i, j):
    """RP verses of Matthew whose skeleton holds the skeleton of RP words i..j-1 of ref, word-bounded."""
    q = R.skeleton(" ".join(W["rp"][cv(ref)].split(" ")[i:j])).split()
    hits = []
    for x in ORDER:
        sk = R.skeleton(W["rp"].get(x, "")).split()
        if any(sk[n:n + len(q)] == q for n in range(len(sk) - len(q) + 1)):
            hits.append("%d:%d" % x)
    return ", ".join(hits)
