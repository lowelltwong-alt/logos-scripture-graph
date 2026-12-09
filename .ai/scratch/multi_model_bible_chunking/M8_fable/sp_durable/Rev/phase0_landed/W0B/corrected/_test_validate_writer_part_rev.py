#!/usr/bin/env python3
"""Must-fail fixture harness for _validate_writer_part_rev.py (book_strategy_Rev.md §10: each convention is a pattern
a check can test; the method record requires each check shown to fail on its must-fail case before the writers run).

  python -B _test_validate_writer_part_rev.py --validator PATH --book-dir SP/Rev --out SCRATCH_DIR

WRITE SITES (E-67): ONLY under --out: one fixture file per case, <part>__<case>.jsonl, and harness_results.json. Run
it with PYTHONDONTWRITEBYTECODE=1 (each validator child runs with -B). Per part W1..W10 it builds a baseline of
whole-parent rows carrying the disclosures the strategy requires and asserts GREEN; then it applies one mutation per
rule and asserts RED with the expected tag in a problem, beside a passing fixture per arm. Every Greek and English
string in a fixture is sliced from the Revelation witnesses through rev_lib; no Greek is typed (the E-01 fixture
reverses the letters of a sliced RP word; the C13 fixture strips the accents of a sliced RP run). Exit 0 only if every
case behaves.
"""
import argparse
import json
import os
import re
import subprocess
import sys
from pathlib import Path

ap = argparse.ArgumentParser()
ap.add_argument("--validator", required=True)
ap.add_argument("--book-dir", required=True)
ap.add_argument("--out", required=True)
a = ap.parse_args()
BK = Path(a.book_dir)
OUT = Path(a.out)
plan = json.loads((BK / "strategy_plan_Rev.json").read_text(encoding="utf-8"))
inv = json.loads((BK / "rev_device_inventory.json").read_text(encoding="utf-8"))
deps = json.loads((BK / "rev_web_departures.v1.json").read_text(encoding="utf-8"))
strat = (BK / "book_strategy_Rev.md").read_text(encoding="utf-8")
sys.path.insert(0, str(BK / "tools"))
sys.dont_write_bytecode = True
import rev_lib as R  # noqa: E402

W = R.load_witnesses()
RP, SBL, WEB = W["rp"], W["sbl"], W["web"]
PM = R.load_pmarks()
K = lambda r: tuple(int(n) for n in r.split(".")[1:])  # noqa: E731
DIFF = {K(r) for r in PM["rp_sbl_differences"]}
SIGNS = {K(r) for r in PM["sbl_variant_sites"]}
STARTS = {K(r) for r in PM["rp_paragraph_starts"]}
MIDS = {K(r) for r in PM["rp_paragraph_midverse_offsets"]}
CAL = {tuple(int(n) for n in x.split(":")) for x in plan["cal_no_onset"]["verses_web"]}
CAL_FAMS = re.search(r"onset families (.+?) may open", plan["cal_no_onset"]["rule"]).group(1).split(", ")
CSC = inv["citation_sweep_constants"]
PAIRS = {f: {tuple(x) for x in CSC[f + "_PAIRS"]} for f in CSC["family_role"]}
ATTR_G, ATTR_E = inv["attribution"]["greek"], inv["attribution"]["english"]
DEP = {K(d["ref"]): d["disclosure_line"] for d in deps["departure_list"]}
ORDER = [(c, v) for c in sorted(R.LAST_VERSE) for v in range(1, R.LAST_VERSE[c] + 1)]
POS = {x: i for i, x in enumerate(ORDER)}
NXT = {ORDER[i]: ORDER[i + 1] for i in range(len(ORDER) - 1)}
PREV = {v: k for k, v in NXT.items()}
STRIP = " ,.·;·’ʼ;"
r7 = re.search(r"^7\. Speakers\. (.+?), every row", strat, re.M).group(1)
SPK = set()
for m in re.finditer(r"(\d+):(\d+)(?:-(\d+):(\d+))?", r7):
    s = (int(m.group(1)), int(m.group(2)))
    e = (int(m.group(3)), int(m.group(4))) if m.group(3) else s
    SPK |= set(ORDER[POS[s]:POS[e] + 1])
UT = {"P01": "title", "P02": "epistolary_frame", "P11": "throne_scene", "P12": "throne_scene", "P13": "septet_member",
      "P15": "septet_member", "P18": "septet_member", "P20": "septet_member", "P21": "sign_narrative",
      "P28": "audition", "P31": "throne_scene", "P37": "epilogue_exchange", "P38": "epilogue_exchange"}
UT.update({"P%02d" % i: "proclamation" for i in range(4, 11)})


def cv(s):
    c, v = s.split(":")
    return int(c), int(v)


def fmt(x):
    return "%d:%d" % x


def sbl_tok(x):
    out = []
    for t in SBL[x].split():
        sk = R.skeleton(t)
        if sk:
            out.append([sk, bool(re.search("[" + R.SIGLA + "]", t))])
        elif out:
            out[-1][1] = out[-1][1] or bool(re.search("[" + R.SIGLA + "]", t))
    return out


def safe_slice(verses, n=3):
    """An n-word RP slice of one of `verses` that needs no SBLGNT disclosure (contiguous and sign-free in SBLGNT)."""
    for x in verses:
        toks = RP[x].split()
        st = sbl_tok(x)
        sk = [t[0] for t in st]
        for i in range(len(toks) - n + 1):
            q = " ".join(toks[i:i + n])
            if re.search(r"[.;,··]", q):
                continue
            qs = R.skeleton(q).split()
            if len(qs) != n:
                continue
            for j in range(len(sk) - n + 1):
                if sk[j:j + n] == qs and not any(t[1] for t in st[j:j + n]):
                    return x, q
            if x not in DIFF:
                return x, q
    raise SystemExit("no safe slice in %s" % verses[:3])


# the standing clause, computed as the validator computes it
_rt = RP[(13, 1)].split()
_h3 = R.skeleton(" ".join(SBL[(13, 1)].split()[:3])).split()
_k = next(i for i in range(1, len(_rt)) if R.skeleton(" ".join(_rt[i:i + 3])).split() == _h3)
CLAUSE_G = " ".join(_rt[:_k]).strip(STRIP)
REMAIN_G = " ".join(_rt[_k:_k + 3]).strip(STRIP)
SBL1218 = " ".join(SBL[(12, 18)].split()[:2]).strip(STRIP)
assert CLAUSE_G in RP[(13, 1)] and REMAIN_G in RP[(13, 1)] and SBL1218 in SBL[(12, 18)] and SBL1218 not in RP[(13, 1)]


def notes_for(s, e, pid, omit=(), mid_word="mid-verse", register=True, deps_on=True, speaker="contested (God or John)",
              signal=True, extra=""):
    vs = ORDER[POS[s]:POS[e] + 1]
    out = []
    sv = [x for x in vs if x in SIGNS]
    if sv:
        out.append("SBLGNT sign verses in this span: %s (EXTRACTED)." % ", ".join(map(fmt, sv)))
    dset = ([vs[0]] if vs[0] in STARTS else []) + [x for x in vs[1:] if x in STARTS]
    if e in NXT and NXT[e] in STARTS:
        dset.append(NXT[e])
    for x in dset:
        if x not in omit:
            out.append("RP pilcrow at %s (EXTRACTED)." % fmt(x))
    for x in vs:
        if x in MIDS and x not in omit:
            out.append("RP pilcrow %s at %s (EXTRACTED)." % (mid_word, fmt(x)) if mid_word else "RP pilcrow at %s (EXTRACTED)." % fmt(x))
    if register:
        out.append("The row cites the series register of §5 (EXTRACTED).")
    if deps_on:
        out += [DEP[x] + " (EXTRACTED)." for x in vs if x in DEP]
    greek = False
    if set(vs) & SPK and speaker is not None:
        out.append("Speaker: %s (INFERRED)." % speaker)
        if signal:
            x, q = safe_slice([y for y in vs if y in SPK])
            out.append("Signal: “%s” (rp:Rev.%d.%d) (EXTRACTED)." % (q, *x))
            greek = True
        else:
            out.append("Signal: a speech formula (INFERRED).")
    if pid == "P22":
        out.append("Standing clause quoted from RP: “%s” (rp:Rev.13.1) (EXTRACTED)." % CLAUSE_G)
        out.append("SBLGNT reads “%s” at sbl:Rev.12.18, in the third person (EXTRACTED)." % SBL1218)
        greek = True
    if extra:
        out.append(extra)
    if greek or R.GREEK_RUN.search(extra):
        out.append(ATTR_G)
    return " ".join(out)


def refs_for(s, pid):
    if pid == "P22":
        return ["rp:Rev.13.1 [WARRANT-onset:near] VISION formula “%s” and a new participant (EXTRACTED)" % REMAIN_G]
    fam = next((f for f in CAL_FAMS if s in PAIRS[f]), None) if s in CAL else None
    out = ["rp:Rev.%d.%d [WARRANT-onset:near] %s (%s)" % (
        *s, ("%s formula at the head of the verse" % fam) if fam else "onset after the close of the row before",
        "EXTRACTED" if fam else "INFERRED")]
    if pid == "P21":
        out.append("sbl:Rev.12.18 [WARRANT-close:far] SBLGNT prints one more verse before 13:1 (EXTRACTED)")
    return out


def row(part, n, s, e, pid, ut, **kw):
    title = {p["id"]: p["title"] for p in plan["parents"]}[pid]
    return {"decision_id": "%s-%03d" % (part, n), "book": "Rev", "model_id": "M8_fable", "chunk_index_in_book": n,
            "span": "Rev.%d.%d-Rev.%d.%d" % (*s, *e),
            "boundary_rationale": "Onset at the parent's opening signal (EXTRACTED).",
            "boundary_evidence_refs": refs_for(s, pid),
            "strongest_rejected_alternative": "none recorded (INFERRED)",
            "literature_type_guess": "apocalypse", "confidence": "medium",
            "strong_or_hebrew_tags_used": [], "wj_or_red_letter_considered": False,
            "frontier_flag_considered": False, "non_authorizing": True, "review_status": "pending",
            "parent_collection": "%s (%s)" % (pid, title), "unit_type": ut, "writer_part": part,
            "writer_decision_id": "%s-%03d" % (part, n), "writer_attempt_id": "rev_writer_%s_test" % part,
            "observed_substrate_signals": [], "device_notes": notes_for(s, e, pid, **kw), "language": "G"}


def base_spans(part):
    p = next(x for x in plan["parts"] if x["id"] == part)
    return [[cv(x["start"]), cv(x["end"]), x["id"], UT.get(x["id"], "vision_report")]
            for x in plan["parents"] if x["id"] in p["parents"]]


def split(spans, at, ut=None):
    out = []
    for s, e, pid, u in spans:
        if POS[s] < POS[at] <= POS[e]:
            out += [[s, PREV[at], pid, u], [at, e, pid, ut or u]]
        else:
            out.append([s, e, pid, u])
    return out


def build(part, spans=None, kw=None):
    spans = spans or base_spans(part)
    kw = kw or {}
    return [row(part, n, s, e, pid, u, **kw.get(n, {})) for n, (s, e, pid, u) in enumerate(spans, 1)]


def holding(rows, x):
    for r in rows:
        if x in R.expand_ref_token(r["span"]):
            return r
    raise KeyError(x)


def idx(rows, x):
    return rows.index(holding(rows, x)) + 1


def run(part, rows, name):
    f = OUT / ("%s__%s.jsonl" % (part, name))
    f.write_bytes("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in rows).encode("utf-8"))
    env = dict(os.environ, PYTHONUTF8="1", PYTHONDONTWRITEBYTECODE="1")
    p = subprocess.run([sys.executable, "-B", a.validator, str(f), "--part", part, "--book-dir", str(BK)],
                       capture_output=True, text=True, encoding="utf-8", env=env)
    try:
        return json.loads(p.stdout)
    except ValueError:
        return {"verdict": "CRASH", "problems": [p.stderr[-600:] or p.stdout[-600:]], "warnings": []}


fails, results = [], []


def expect(part, rows, name, verdict, tag=None, arm=None):
    res = run(part, rows, name)
    ok = res["verdict"] == verdict and (tag is None or any(tag in p for p in res["problems"]))
    print(("PASS " if ok else "FAIL ") + "%s %s -> %s%s" % (part, name, res["verdict"], "" if ok else "  " + json.dumps(
        res["problems"], ensure_ascii=False)[:900]))
    results.append({"part": part, "case": name, "arm": arm or (tag or "baseline").strip("( "), "want": verdict,
                    "tag": tag, "got": res["verdict"], "ok": ok, "problems": len(res.get("problems", [])),
                    "warnings": len(res.get("warnings", []))})
    if not ok:
        fails.append((part, name))


def mut(part, fn, spans=None, kw=None):
    rows = build(part, spans, kw)
    out = fn(rows)
    return out if out is not None else rows


def upd(r, **k):
    r.update(k)


def add_note(r, text):
    r["device_notes"] = (r["device_notes"] + " " + text).strip()


OUT.mkdir(parents=True, exist_ok=True)
for p in ["W%d" % i for i in range(1, 11)]:
    expect(p, build(p), "baseline", "GREEN", arm="baseline")

# ---- C1 device onsets (SB-corrected) ----
expect("W2", build("W2"), "C1_P10_first_row_at_3_14_ok", "GREEN", arm="C1")
expect("W6", build("W6"), "C1_septet_member_at_11_15_ok", "GREEN", arm="C1")
expect("W6", build("W6", split(base_spans("W6"), (13, 9))), "C1_hearing_head_13_9_two_verses", "RED", "(C1)")
sp = base_spans("W5")
sp[1][1], sp[2][0] = (9, 11), (9, 12)
expect("W5", build("W5", sp), "C1_woe_notice_head_9_12_two_verses", "RED", "(C1)")
expect("W5", build("W5", split(base_spans("W5"), (11, 14))), "C1_one_verse_close_11_14_ok", "GREEN", arm="C1")
expect("W10", build("W10", split(base_spans("W10"), (22, 21), ut="epistolary_frame")), "C1_one_verse_close_22_21_ok",
       "GREEN", arm="C1")
sp6 = split(base_spans("W4"), (6, 2), ut="vision_report")
expect("W4", mut("W4", lambda r: upd(r[1], boundary_evidence_refs=["rp:Rev.6.2 [WARRANT-onset:near] VISION formula at the "
                                                                    "head of the verse (EXTRACTED)"]), sp6),
       "C1_claim_VISION_at_6_2_not_cal", "RED", "(C1)")
expect("W4", mut("W4", lambda r: upd(r[1], boundary_evidence_refs=["rp:Rev.6.2 [WARRANT-onset:near] KAI_IDOU texture at "
                                                                    "the head of the verse (EXTRACTED)"]), sp6),
       "C1_claim_reads_claim_not_verse_ok", "GREEN", arm="C1")
expect("W3", mut("W3", lambda r: upd(r[1], boundary_evidence_refs=["rp:Rev.4.2 [WARRANT-onset:near] EN_PNEUMATI formula "
                                                                    "(EXTRACTED)"]), split(base_spans("W3"), (4, 2))),
       "C1_claim_EN_PNEUMATI", "RED", "(C1)")
fnx = None
for p in plan["parts"]:
    for x in plan["parents"]:
        if x["id"] in p["parents"] and "[fn]" in WEB[cv(x["start"])]:
            t = WEB[cv(x["start"])]
            i = t.index("[fn]")
            q = " ".join(t[:i].split()[-3:]) + "[fn] " + " ".join(t[i + 4:].split()[:2])
            if not re.search("[\"“”]", q) and len(t[:i].split()) >= 3:
                fnx = (p["id"], cv(x["start"]), q)
                break
    if fnx:
        break
assert fnx, "no parent opening carries a WEB [fn] marker"
FP, FX, FQ = fnx
for name, quote, want in (("C1_quote_with_fn_ok", FQ, "GREEN"), ("C1_quote_without_fn_ok", FQ.replace("[fn]", ""), "GREEN"),
                          ("C1_quote_not_in_verse", " ".join(WEB[NXT[FX]].split()[:4]).strip(",.;:"), "RED")):
    expect(FP, mut(FP, lambda r, q=quote: (r[idx(r, FX) - 1]["boundary_evidence_refs"].append(
        "web:Rev.%d.%d [WARRANT-onset:near] onset words “%s” (EXTRACTED)" % (*FX, q)),
        add_note(r[idx(r, FX) - 1], ATTR_E))[0]), name, want, "(C1)" if want == "RED" else None, arm="C1")

# ---- C2 hymn extent ----
HR = "The hymn opens with its introduction; a narrative verb with a new subject closes the scene after it (INFERRED)."
expect("W3", mut("W3", lambda r: upd(r[1], boundary_rationale=HR), split(base_spans("W3"), (4, 8), ut="hymn")),
       "C2_hymn_at_legein_4_8_ok", "GREEN", arm="C2")
expect("W3", mut("W3", lambda r: upd(r[1], boundary_rationale=HR), split(base_spans("W3"), (4, 9), ut="hymn")),
       "C2_hymn_at_4_9_no_legein", "RED", "(C2)")
expect("W3", build("W3", split(base_spans("W3"), (4, 8), ut="hymn")), "C2_hymn_no_end_signal", "RED", "(C2)")

# ---- C3 speakers ----
i37 = 2  # P37 is the second parent of W10
expect("W10", build("W10", kw={i37: {"speaker": None}}), "C3_no_speaker", "RED", "(C3)")
expect("W10", build("W10", kw={i37: {"speaker": "the elder"}}), "C3_speaker_not_listed", "RED", "(C3)")
expect("W10", build("W10", kw={i37: {"speaker": "contested (Jesus)"}}), "C3_contested_one_candidate", "RED", "(C3)")
expect("W10", build("W10", kw={i37: {"signal": False}}), "C3_signal_not_RP", "RED", "(C3)")
expect("W10", build("W10", kw={i37: {"speaker": "Jesus"}}), "C3_named_speaker_ok", "GREEN", arm="C3")

# ---- C4 septet members ----
expect("W4", build("W4", split(base_spans("W4"), (6, 2), ut="septet_member")), "C4_member_not_in_pairs", "RED", "(C4)")
expect("W4", build("W4", kw={1: {"register": False}}), "C4_member_no_register", "RED", "(C4)")
expect("W5", build("W5", kw={1: {"register": False}}), "C4_row_holding_member_no_register", "RED", "(C4")
expect("W4", build("W4", split(base_spans("W4"), (6, 3), ut="septet_member")), "C4_member_6_3_ok", "GREEN", arm="C4")

# ---- C5 standing clause ----
i22 = 3  # P22 is the third parent of W6


def p22(r):
    return r[idx(r, (13, 1)) - 1]


expect("W6", build("W6"), "C5_baseline_ok", "GREEN", arm="C5")
expect("W6", mut("W6", lambda r: upd(p22(r), device_notes=p22(r)["device_notes"].replace(
    "Standing clause quoted from RP: “%s” (rp:Rev.13.1) (EXTRACTED). " % CLAUSE_G, ""))), "C5_no_clause_slice",
       "RED", "(C5)")
expect("W6", mut("W6", lambda r: upd(p22(r), device_notes=p22(r)["device_notes"].replace(
    "at sbl:Rev.12.18, in", "one verse earlier, in"))), "C5_no_sbl_12_18_token", "RED", "(C5)")
expect("W6", mut("W6", lambda r: p22(r)["boundary_evidence_refs"].append("rp:Rev.12.18 [WARRANT-onset:far] (EXTRACTED)")),
       "C5_rp_token_at_12_18", "RED", "C5")
expect("W6", mut("W6", lambda r: upd(p22(r), boundary_evidence_refs=[
    "rp:Rev.13.1 [WARRANT-onset:near] the clause “%s” (EXTRACTED)" % CLAUSE_G])), "C5_onset_quotes_only_clause",
       "RED", "(C5)")
expect("W6", mut("W6", lambda r: upd(r[1], boundary_evidence_refs=r[1]["boundary_evidence_refs"][:1])),
       "C5_12_17_row_without_sbl_12_18", "RED", "(C5")

# ---- C6 witness disclosure ----
x15 = (1, 5)
assert x15 in DIFF
_rt5, _st5 = RP[x15].split(), SBL[x15].split()
_sks = {R.skeleton(t) for t in _st5}
_i = next(i for i, t in enumerate(_rt5) if R.skeleton(t) and R.skeleton(t) not in _sks)
RP_NC = " ".join(_rt5[_i:_i + 2]).strip(STRIP)
_j = next(j for j, t in enumerate(_st5) if re.search("[" + R.SIGLA + "]", t))
SBL_W = " ".join(_st5[_j:_j + 2]).strip(STRIP)
assert RP_NC in RP[x15] and RP_NC not in SBL[x15] and SBL_W in SBL[x15] and SBL_W not in RP[x15], (RP_NC, SBL_W)
_, RP_OK = safe_slice([x15])
expect("W1", build("W1", kw={2: {"omit": (), "extra": ""}}), "C6_baseline_ok", "GREEN", arm="C6")
expect("W1", mut("W1", lambda r: upd(r[1], device_notes=re.sub(r"SBLGNT sign verses in this span: [^.]*\(EXTRACTED\)\. ",
                                                               "", r[1]["device_notes"]))), "C6_sign_verse_unlisted",
       "RED", "(C6)")
expect("W1", build("W1", kw={2: {"extra": "RP reads “%s” at 1:5 (EXTRACTED)." % RP_NC}}),
       "C6_rp_quote_not_contiguous_undisclosed", "RED", "(C6)")
expect("W1", build("W1", kw={2: {"extra": "RP reads “%s” at 1:5 and SBLGNT reads “%s” there (EXTRACTED)."
                                          % (RP_NC, SBL_W)}}), "C6_rp_quote_with_sbl_wording_ok", "GREEN", arm="C6")
expect("W1", build("W1", kw={2: {"extra": "RP reads “%s” at 1:5 (EXTRACTED)." % RP_OK}}),
       "C6_rp_quote_contiguous_signfree_ok", "GREEN", arm="C6")

# ---- C7 narrated order and reception neutrality ----
expect("W9", mut("W9", lambda r: add_note(r[1], "The vision is a recapitulation of the one before (INFERRED).")),
       "C7_rule4_word", "RED", "(C7)")
expect("W9", mut("W9", lambda r: add_note(r[1], "A preterist reading applies here (INFERRED).")), "C7_rule5_school",
       "RED", "(C7)")
expect("W9", mut("W9", lambda r: add_note(r[1], "A preterist reading of the thousand years is named by that school (REPORTED).")),
       "C7_attributed_metadata_ok", "GREEN", arm="C7")
expect("W9", mut("W9", lambda r: r[1]["boundary_evidence_refs"].append("rp:Rev.20.2 [WARRANT-absence] a premillennial "
                                                                        "reading (REPORTED)")), "C7_school_in_refs",
       "RED", "(C7)")

# ---- C8 marks ----
W5r = ORDER[POS[(8, 6)]:POS[(11, 14)] + 1]
X8 = next(x for x in W5r[1:] if x in STARTS and PREV[x] not in STARTS and PREV[x] not in MIDS)
Y8 = PREV[X8]
expect("W5", mut("W5", lambda r: upd(holding(r, X8), device_notes=holding(r, X8)["device_notes"].replace(
    "RP pilcrow at %s (EXTRACTED). " % fmt(X8), ""))), "C8_disclosure_missing", "RED", "(C8")
expect("W5", mut("W5", lambda r: add_note(holding(r, Y8), "RP pilcrow at %s (EXTRACTED)." % fmt(Y8))),
       "C8_off_by_one", "RED", "off-by-one")
expect("W5", mut("W5", lambda r: add_note(holding(r, X8), "There is no RP pilcrow at %s (EXTRACTED)." % fmt(X8))),
       "C8_absence_denied_where_present", "RED", "absence arm")
expect("W5", mut("W5", lambda r: add_note(holding(r, X8), "The RP pilcrow at %s divides %s from %s (EXTRACTED)."
                                          % (fmt(X8), fmt(Y8), fmt(X8)))), "C8_direction_sentence_ok", "GREEN", arm="C8")
expect("W2", build("W2", kw={1: {"mid_word": ""}}), "C8_mid_verse_not_called_mid_verse", "RED", "T3B-4")

# ---- C9 tiers ----
expect("W1", mut("W1", lambda r: upd(r[0], boundary_rationale="Onset at the book start.")), "C9_rationale_untiered",
       "RED", "(C9)")
expect("W1", mut("W1", lambda r: upd(r[0], strongest_rejected_alternative="none")), "C9_alternative_untiered", "RED", "(C9)")
expect("W1", mut("W1", lambda r: add_note(r[0], "The span holds three verses and no hymn.")), "C9_claim_sentence_untiered",
       "RED", "(C9)")

# ---- C10 numbering ----
expect("W6", mut("W6", lambda r: upd(r[1], span="Rev.12.1-Rev.12.18")), "C10_span_ends_12_18", "RED", "(C10")
expect("W5", mut("W5", lambda r: r[0]["boundary_evidence_refs"].append("rp:Rev.12.18 [WARRANT-absence] (EXTRACTED)")),
       "C10_rp_token_12_18", "RED", "(C10")
expect("W5", mut("W5", lambda r: add_note(r[0], "See Rev.12.18 (EXTRACTED).")), "C10_bare_Rev_12_18", "RED", "T1B-W6")
expect("W6", mut("W6", lambda r: r[1]["boundary_evidence_refs"].append("sbl:Rev.12.19 [WARRANT-absence] (EXTRACTED)")),
       "C10_sbl_token_not_printed", "RED", "(C10)")
expect("W10", mut("W10", lambda r: r[-1]["boundary_evidence_refs"].append("web:Rev.22.22 [WARRANT-absence] (EXTRACTED)")),
       "C10_web_token_past_end", "RED", "(C10")
expect("W3", mut("W3", lambda r: r[0]["boundary_evidence_refs"].append("web:Rev.4.1 = rp:Rev.4.1 (EXTRACTED)")),
       "C10_dual", "RED", "dual")
expect("W3", mut("W3", lambda r: add_note(r[0], "The scene runs 4:1–4:3 (INFERRED).")), "C10_en_dash_range", "RED", "T1B-W7")
expect("W6", mut("W6", lambda r: add_note(r[1], "There is no 12:18 in WEB (EXTRACTED).")), "C10_bare_12_18_no_sbl_ok",
       "GREEN", arm="C10")

# ---- C11 allusions; FXB F02 ----
expect("W1", mut("W1", lambda r: add_note(r[1], "Daniel is echoed in this verse (INFERRED).")), "C11_book_unattributed",
       "RED", "(C11)")
expect("W1", mut("W1", lambda r: r[1]["boundary_evidence_refs"].append("rp:Rev.1.7 [WARRANT-absence] cf. Dan 7:13 (REPORTED)")),
       "C11_book_in_refs", "RED", "(C11)")
expect("W1", mut("W1", lambda r: add_note(r[1], "An allusion to Daniel is named here, extent not measured (REPORTED).")),
       "C11_metadata_sentence_ok", "GREEN", arm="C11")
Y1 = next(x for x in ORDER[POS[(1, 4)]:POS[(1, 8)] + 1] if x not in STARTS and x not in MIDS)
expect("W1", mut("W1", lambda r: add_note(r[1], "There is no RP pilcrow at %s or at Dan 7:9, extent not measured (REPORTED)."
                                          % fmt(Y1))), "FXB_F02_denial_with_other_book_cv", "RED", "FXB-F02")

# ---- C12 seam grade and confidence ----
expect("W4", mut("W4", lambda r: upd(holding(r, (8, 1)), confidence="high")), "C12_high_on_C_opening", "RED", "(C12)")
expect("W4", mut("W4", lambda r: upd(holding(r, (7, 1)), confidence="high")), "C12_high_on_C_closing", "RED", "(C12)")
expect("W4", mut("W4", lambda r: upd(holding(r, (8, 1)), confidence="high", strongest_rejected_alternative=
                                     "The rival seam 8:1/8:2 is weighed and declined (INFERRED).")),
       "C12_high_with_rival_named_ok", "GREEN", arm="C12")
expect("W2", mut("W2", lambda r: upd(holding(r, (2, 8)), confidence="high")), "C12_high_on_A_seams_ok", "GREEN", arm="C12")

# ---- C13 unquoted runs; E-01; T1B W5; ATTR ----
g = " ".join(RP[(1, 1)].split()[:6]).rstrip(",.")
alt = R.strip_accents(g)
typed = RP[(1, 1)].split()[0].rstrip(",.")[::-1]
cross = " ".join(RP[(1, 1)].split()[-2:] + RP[(1, 2)].split()[:2]).strip(STRIP)
assert alt != g and g in RP[(1, 1)] and typed not in RP[(1, 1)] and cross not in RP[(1, 1)] and cross not in RP[(1, 2)]
expect("W1", mut("W1", lambda r: add_note(r[0], "RP opens “%s” (EXTRACTED). %s" % (g, ATTR_G))), "greek_exact_ok",
       "GREEN", arm="E-01")
expect("W1", mut("W1", lambda r: add_note(r[0], "RP opens “%s” (EXTRACTED)." % g)), "greek_no_attr", "RED", "(ATTR)")
expect("W1", mut("W1", lambda r: add_note(r[0], "RP opens %s (EXTRACTED). %s" % (alt, ATTR_G))), "C13_greek_unquoted_run",
       "RED", "(C13)")
expect("W1", mut("W1", lambda r: add_note(r[0], "RP opens %s (EXTRACTED). %s" % (typed, ATTR_G))), "E01_not_in_witness",
       "RED", "E-01")
expect("W1", mut("W1", lambda r: add_note(r[0], "RP runs on “%s” (EXTRACTED). %s" % (cross, ATTR_G))),
       "T1B_W5_quote_across_two_verses", "RED", "T1B-W5")
ew = re.findall(r"[A-Za-z']+", R.norm_english(WEB[(1, 1)]))
phrase = " ".join(ew[1:6])
expect("W1", mut("W1", lambda r: add_note(r[0], "The verse names %s (INFERRED)." % phrase)), "C13_english_unquoted_run",
       "RED", "(C13)")
expect("W1", mut("W1", lambda r: add_note(r[0], "The verse names “%s” (web:Rev.1.1) (EXTRACTED). %s" % (phrase, ATTR_E))),
       "C13_english_quoted_ok", "GREEN", arm="C13")
expect("W1", mut("W1", lambda r: add_note(r[0], "The verse names “%s” (web:Rev.1.1) (EXTRACTED)." % phrase)),
       "ATTR_english_quote_without_line", "RED", "(ATTR)")

# ---- C14 proclamations ----
sp = base_spans("W2")
sp[0][1] = (2, 6)
expect("W2", build("W2", sp), "C14_P04_last_row_not_at_hearing", "RED", "(C14)")
expect("W2", build("W2", split(base_spans("W2"), (2, 27))), "C14_row_ends_on_victor_2_26", "RED", "(C14")
expect("W2", build("W2", split(base_spans("W2"), (2, 24))), "C14_split_at_2_24_ok", "GREEN", arm="C14")

# ---- C15 unit_type; §6 ----
expect("W3", mut("W3", lambda r: upd(r[0], unit_type="interlude")), "C15_interlude", "RED", "(C15)")
expect("W3", mut("W3", lambda r: upd(r[0], unit_type="argument")), "C15_romans_type", "RED", "(C15)")
expect("W1", mut("W1", lambda r: upd(r[2], unit_type="title")), "unit_title_outside_1_1_3", "RED", "title row")

# ---- WRB departures ----
expect("W3", build("W3", kw={2: {"deps_on": False}}), "WRB_5_10_line_missing", "RED", "(WRB)")

# ---- bindings tested as arms ----
expect("W1", mut("W1", lambda r: r[0]["boundary_evidence_refs"].append("rp:Rev.1.1 [WARRANT-absence] a large letter opens "
                                                                        "it (EXTRACTED)")), "T1B_W1_large_letter", "RED", "T1B-W1")
expect("W1", mut("W1", lambda r: r[0]["boundary_evidence_refs"].append("rp:Rev.1.1 [WARRANT-absence] a long letter opens "
                                                                        "it (EXTRACTED)")), "T1B_W1_long_letter_ok", "GREEN",
       arm="T1B-W1")
g2 = " ".join(RP[(1, 1)].split()[:2]).strip(STRIP)
expect("W1", mut("W1", lambda r: (r[0]["boundary_evidence_refs"].append(
    "rp:Rev.1.1-Rev.1.3 [WARRANT-close:near] “%s” (EXTRACTED)" % g2), add_note(r[0], ATTR_G))[0]),
       "T1B_W3_greek_on_range_ref", "RED", "T1B-W3")
expect("W1", mut("W1", lambda r: r[0]["boundary_evidence_refs"].append("rp:Rev.1.2 [WARRANT-close:interior] no device named "
                                                                        "(EXTRACTED)")), "T1B_W4_interior_no_family", "RED",
       "T1B-W4")
expect("W1", mut("W1", lambda r: r[0]["boundary_evidence_refs"].append("rp:Rev.1.2 [WARRANT-close:interior] KAI_IDOU "
                                                                        "texture (EXTRACTED)")), "T1B_W4_interior_family_ok",
       "GREEN", arm="T1B-W4")
expect("W1", mut("W1", lambda r: add_note(r[0], "A majuscule letter heads it (INFERRED).")), "T3B_0_majuscule", "RED", "T3B-0")
expect("W5", mut("W5", lambda r: add_note(r[-1], "They lie for 3.5 days (INFERRED).")), "T3B_2_decimal", "RED", "T3B-2")
expect("W5", mut("W5", lambda r: add_note(r[-1], "They lie for “three and a half days” (web:Rev.11.9) (EXTRACTED). "
                                          + ATTR_E)), "T3B_2_words_ok", "GREEN",
       arm="T3B-2")
expect("W6", mut("W6", lambda r: add_note(r[1], "SBLGNT prints a 12:18 here (EXTRACTED).")), "FXB_I11_bare_12_18_with_SBLGNT",
       "RED", "FXB-I11")
expect("W6", mut("W6", lambda r: r[1]["boundary_evidence_refs"].append("sbl:Rev.12.17-18 [WARRANT-absence] (EXTRACTED)")),
       "FXB_I11_range_ends_12_18", "RED", "FXB-I11")
expect("W6", mut("W6", lambda r: p22(r)["boundary_evidence_refs"].append("rp:Rev.13.1 [WARRANT-rival:near] 12.17/12.18 rival "
                                                                          "(EXTRACTED)")), "FXB_F03_pair_outside_sbl_entry",
       "RED", "FXB-F03")
expect("W6", mut("W6", lambda r: p22(r)["boundary_evidence_refs"].append("sbl:Rev.13.1 [WARRANT-onset:near] (EXTRACTED)")),
       "FXB_F04_warrant_on_sbl_13_1", "RED", "FXB-F04")
expect("W6", mut("W6", lambda r: p22(r)["boundary_evidence_refs"].append("sbl:Rev.12.18 [WARRANT-rival:merge] 12.17/12.18 "
                                                                          "(EXTRACTED)")), "FXB_F06_merge_at_sbl_12_18",
       "RED", "FXB-F06")

# ---- schema: every field, the fixed values ----
for f in ["decision_id", "book", "model_id", "chunk_index_in_book", "span", "boundary_rationale", "boundary_evidence_refs",
          "strongest_rejected_alternative", "literature_type_guess", "confidence", "strong_or_hebrew_tags_used",
          "wj_or_red_letter_considered", "frontier_flag_considered", "non_authorizing", "review_status",
          "parent_collection", "unit_type", "writer_part", "writer_decision_id", "writer_attempt_id",
          "observed_substrate_signals", "device_notes", "language"]:
    expect("W3", mut("W3", lambda r, f=f: (r[0].pop(f), None)[1]), "field_missing_" + f, "RED", "missing fields")
expect("W3", mut("W3", lambda r: upd(r[0], chunk_id="x")), "field_extra", "RED", "fields outside")
for f, v, tag in (("confidence", "certain", "closed 4"), ("language", "H", "language is"), ("book", "Rom", "book is"),
                  ("model_id", "M8", "model_id is"), ("review_status", "done", "review_status is"),
                  ("writer_part", "W4", "writer_part is"), ("non_authorizing", False, "non_authorizing is"),
                  ("decision_id", "W3-009", "decision_id is"), ("chunk_index_in_book", 7, "chunk_index_in_book is")):
    expect("W3", mut("W3", lambda r, f=f, v=v: upd(r[0], **{f: v})), "field_value_" + f, "RED", tag)

# ---- structure ----
expect("W2", mut("W2", lambda r: (r.pop(), None)[1]), "tiling_gap", "RED", "TILING GAP")
expect("W2", mut("W2", lambda r: (r.pop(), None)[1]), "tiling_gap_check_tiling", "RED", "check_tiling.py")
expect("W2", mut("W2", lambda r: upd(r[1], span="Rev.2.7-" + r[1]["span"].split("-")[1])), "tiling_overlap", "RED", "overlap")
expect("W1", mut("W1", lambda r: upd(r[-1], span="Rev.1.9-Rev.2.1")), "tiling_overrun", "RED", "TILING OVERRUN")
expect("W1", mut("W1", lambda r: (r.insert(0, r.pop(1)), None)[1]), "rows_out_of_span_order", "RED", "span order")
expect("W1", mut("W1", lambda r: upd(r[0], span="Rev.1.1-Rev.1.5")), "straddle", "RED", "straddles")
expect("W1", mut("W1", lambda r: upd(r[0], parent_collection="P09 wrong")), "parent_collection", "RED", "parent_collection")
expect("W1", mut("W1", lambda r: add_note(r[0], "oshb:Gen.1.1 (EXTRACTED).")), "foreign_token", "RED", "oshb")
expect("W1", mut("W1", lambda r: add_note(r[0], chr(0x05D0) + " (EXTRACTED).")), "hebrew_char", "RED", "Hebrew")
# ---- cases added by the Fable BOSS ruling W0B (rev_writer_tooling_w0b_a1): each must-fail case below was GREEN, and
# ---- each must-pass case RED, on the validator as lane W0 landed it (measured in the BOSS lane's mirror) ----
_c2g = " ".join(CLAUSE_G.split()[-2:]).strip(STRIP)
assert RP[(13, 1)].count(_c2g) >= 2, _c2g
expect("W6", mut("W6", lambda r: upd(p22(r), boundary_evidence_refs=[
    "rp:Rev.13.1 [WARRANT-onset:near] the clause “%s” (EXTRACTED)" % _c2g])), "W0B_C5_onset_quotes_clause_slice_greek",
       "RED", "(C5)")
_cw = WEB[(13, 1)][:WEB[(13, 1)].find(". ")]
_c2e = " ".join(_cw.split()[-2:])
assert R.norm_english(_c2e) in R.norm_english(WEB[(13, 1)][len(_cw) + 2:]), _c2e
expect("W6", mut("W6", lambda r: upd(p22(r), boundary_evidence_refs=[
    "rp:Rev.13.1 [WARRANT-onset:near] the clause ends “%s” (EXTRACTED)" % _c2e])),
       "W0B_C5_onset_quotes_clause_slice_english", "RED", "(C5)")
_SIGN_RX = r"SBLGNT sign verses in this span: ([^.]*) \(EXTRACTED\)\. "


def _unlist(part, n, x):
    def fn(r):
        dn = r[n]["device_notes"]
        m_ = re.search(_SIGN_RX, dn)
        keep = [t for t in m_.group(1).split(", ") if cv(t) != x]
        upd(r[n], device_notes=dn.replace(m_.group(0), ("SBLGNT sign verses in this span: %s (EXTRACTED). "
                                                        % ", ".join(keep)) if keep else ""))
    return mut(part, fn)


_ALLP = ["W%d" % i for i in range(1, 11)]
_p6, _n6, _x6 = next((p, n, s) for p in _ALLP for n, (s, e, pid, u) in enumerate(base_spans(p))
                     if s in SIGNS and s != e and pid != "P22")
expect(_p6, _unlist(_p6, _n6, _x6), "W0B_C6_first_verse_sign_unlisted", "RED", "(C6)")
_p7, _n7, _x7 = next((p, n, e) for p in _ALLP for n, (s, e, pid, u) in enumerate(base_spans(p))
                     if e in SIGNS and s != e and pid != "P22")
expect(_p7, _unlist(_p7, _n7, _x7), "W0B_C6_last_verse_sign_unlisted", "RED", "(C6)")
_x3, _q3 = safe_slice(ORDER[POS[(22, 6)]:POS[(22, 9)] + 1])
expect("W10", build("W10", kw={i37: {"signal": False, "extra": "RP reads “%s” at %s (EXTRACTED)." % (_q3, fmt(_x3))}}),
       "W0B_C3_signal_empty_later_greek", "RED", "(C3)")
expect("W1", mut("W1", lambda r: add_note(r[0], "The figure recalls Dan 7:13 (REPORTED), extent not measured.")),
       "W0B_C11_compliant_sentence_with_chapter_verse_ok", "GREEN", arm="FXB-F02")
expect("W1", mut("W1", lambda r: add_note(r[0], "There is no hymn here like Dan 7:13 (REPORTED), extent not measured.")),
       "W0B_F02_denial_with_other_book_still_red", "RED", "FXB-F02")
expect("W2", build("W2", kw={1: {"mid_word": "Inside"}}), "W0B_C8_mid_verse_called_Inside_capital_ok", "GREEN", arm="T3B-4")
_w4 = " ".join(re.findall(r"[A-Za-z]+", WEB[(1, 1)])[:4])
assert R.norm_english(_w4) in R.norm_english(WEB[(1, 1)]), _w4
expect("W1", mut("W1", lambda r: add_note(r[0], "The WEB has '%s' at 1:1 (EXTRACTED)." % _w4)),
       "W0B_ATTR_single_quoted_web_run_no_line", "RED", "(ATTR)")
expect("W10", build("W10", kw={3: {"speaker": "the Spirit and the bride"}}), "W0B_C3_spirit_and_bride_at_22_17_ok",
       "GREEN", arm="C3")
expect("W5", mut("W5", lambda r: add_note(holding(r, X8), "There is not an RP pilcrow at %s (EXTRACTED)." % fmt(X8))),
       "W0B_T3B1_denial_outside_forms_where_present", "RED", "T3B-1")
expect("W5", mut("W5", lambda r: add_note(holding(r, Y8), "RP does not print a pilcrow at %s (EXTRACTED)." % fmt(Y8))),
       "W0B_T3B1_denial_outside_forms_where_absent", "RED", "T3B-1")
_b8 = next(x for x in ORDER if x in STARTS and x in MIDS)
_pb = next(p["id"] for p in plan["parts"] if POS[cv(p["start"])] <= POS[_b8] <= POS[cv(p["end"])])
_S8, _M8 = "RP pilcrow at %s (EXTRACTED). " % fmt(_b8), "RP pilcrow mid-verse at %s (EXTRACTED)." % fmt(_b8)
assert _S8 in holding(build(_pb), _b8)["device_notes"] and _M8 in holding(build(_pb), _b8)["device_notes"]
expect(_pb, mut(_pb, lambda r: upd(holding(r, _b8), device_notes=holding(r, _b8)["device_notes"].replace(_S8, "", 1))),
       "W0B_C8_verse_start_unnamed_beside_mid_verse", "RED", "apart from its mid-verse")
expect(_pb, mut(_pb, lambda r: upd(holding(r, _b8), device_notes=holding(r, _b8)["device_notes"].replace(_S8, "", 1).replace(
    _M8, "RP has a verse-start pilcrow and a mid-verse pilcrow at %s (EXTRACTED)." % fmt(_b8), 1))),
       "W0B_C8_both_pilcrows_in_one_sentence_ok", "GREEN", arm="C8")
(OUT / "harness_results.json").write_bytes(json.dumps({"cases": len(results), "failed": len(fails),
                                                       "results": results}, ensure_ascii=False, indent=1).encode("utf-8"))
print("CASES %d FAILED %d %s" % (len(results), len(fails), "GREEN" if not fails else "RED"))
sys.exit(1 if fails else 0)
