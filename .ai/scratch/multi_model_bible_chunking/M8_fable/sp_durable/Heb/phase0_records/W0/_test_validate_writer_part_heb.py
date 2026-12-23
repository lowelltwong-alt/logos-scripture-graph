#!/usr/bin/env python3
"""Must-fail fixture harness for _validate_writer_part_heb.py (book_strategy_Heb.md §10: each convention "must be
installed and shown to fail on its must-fail case before the writers run").

  python -B _test_validate_writer_part_heb.py --validator PATH --book-dir SP/Heb --out SCRATCH_DIR

WRITE SITES (E-67): ONLY under --out: one fixture file per case, <part>__<case>.jsonl, and harness_results.json. Run
it with PYTHONDONTWRITEBYTECODE=1 (each validator child runs with -B). Per part W1..W8 it builds a baseline of
whole-parent rows (P06, P08, P13, P14 and P16 split once, as §6 requires) carrying the disclosures the strategy
requires (C3 links, C5 spans at warning edges, C6 allocations, C7 sign verses, C8 labels) and asserts GREEN; then it
applies one mutation per rule and asserts RED with the expected tag in a problem, beside a passing fixture per arm.
Every Greek and English string in a fixture is sliced from the Hebrews witnesses through heb_lib; no Greek is typed
(the E-01 fixture reverses the letters of a sliced RP word; the C7 sites are found by script from the bytes). Exit 0
only if every case behaves.

Ported 2026-12-09 from Rom/writer_lanes/_test_validate_writer_part_rom.py (sha256 ebd03103...; lane
heb_writer_tooling_w0_a1, claude-opus-5-5, grader_fallback (OW-25)). Every §10 arm C1-C14 has its own must-fail case
(the case §10 names, and more where one case leaves a branch untested) and a passing case; the Romans cases with no
Hebrews meaning (me genoito, the 14:24-26 zone, 16:25, 5:12, the Romans class-ruling cases) are gone.
"""
import argparse
import copy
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
plan = json.loads((BK / "strategy_plan_Heb.json").read_text(encoding="utf-8"))
sys.path.insert(0, str(BK / "tools"))
sys.dont_write_bytecode = True
import heb_lib as H  # noqa: E402

W = H.load_witnesses()
RP, SBL, WEB = W["rp"], W["sbl"], W["web"]
PM = H.load_pmarks()
DIFF = {tuple(int(n) for n in r.split(".")[1:]) for r in PM["rp_sbl_differences"]}
SIGNS = {tuple(int(n) for n in r.split(".")[1:]) for r in PM["sbl_variant_sites"]}
CAL = {tuple(int(n) for n in x.split(":")) for x in plan["cal_no_onset"]["verses_web"]}
DINV = json.loads((BK / "heb_device_inventory.json").read_text(encoding="utf-8"))
ATTR, ATTR_EN = DINV["attribution"]["greek"], DINV["attribution"]["english"]   # read from the inventory, never typed
CIT = {tuple(x) for x in DINV["citation_sweep_constants"]["CITATION_PAIRS"]}
ALLOC = [tuple(tuple(int(n) for n in v.split(":")) for v in s.split("|")) for s in DINV["totals"]["allocation_seams"]]
PSTART = {tuple(int(n) for n in x["start"].split(":")): x["id"] for x in plan["parents"]}
ORDER = [(c, v) for c in sorted(H.LAST_VERSE) for v in range(1, H.LAST_VERSE[c] + 1)]
POS = {x: i for i, x in enumerate(ORDER)}
SIG = set(H.SIGLA)
# the §8/§10 literals, as the validator carries them (it asserts them against the strategy at start-up)
C2_SPANS = [((2, 6), (2, 8)), ((3, 7), (3, 11)), ((8, 8), (8, 12)), ((10, 5), (10, 7)), ((10, 16), (10, 17)),
            ((10, 37), (10, 38)), ((12, 5), (12, 6))]
C3_CHAINS = [([(3, 15), (4, 3), (4, 5), (4, 7)], ((3, 7), (3, 11))), ([(7, 17), (7, 21)], ((5, 6), (5, 6))),
             ([(10, 16), (10, 17)], ((8, 8), (8, 12))), ([(10, 8), (10, 9)], ((10, 5), (10, 7))),
             ([(5, 5)], ((1, 5), (1, 5)))]
C5_PASSAGES = [((2, 1), (2, 4)), ((3, 12), (3, 19)), ((4, 1), (4, 13)), ((6, 4), (6, 8)), ((10, 26), (10, 31)),
               ((12, 15), (12, 17)), ((12, 25), (12, 29))]
QUOTE_VS = set(CIT)
for _s, _e in C2_SPANS + [((1, 5), (1, 13))]:
    QUOTE_VS |= set(ORDER[POS[_s]:POS[_e] + 1])
for _t, (_ts, _te) in C3_CHAINS:
    QUOTE_VS |= set(_t) | set(ORDER[POS[_ts]:POS[_te] + 1])
UT = {"P01": "exordium_period", "P02": "scripture_catena", "P03": "warning", "P04": "quotation_with_exposition",
      "P05": "exposition", "P06": "quotation_with_exposition", "P07": "exposition", "P08": "warning",
      "P09": "exposition", "P10": "exposition", "P11": "quotation_with_exposition", "P12": "exposition",
      "P13": "exposition", "P14": "quotation_with_exposition", "P15": "exhortation", "P16": "faith_catalogue_entry",
      "P17": "exhortation", "P18": "warning", "P19": "exhortation", "P20": "exhortation", "P21": "prayer_request",
      "P22": "postscript"}
SPLIT_AT = {"P06": (3, 12), "P08": (6, 9), "P13": (9, 15), "P14": (10, 11), "P16": (11, 13)}   # §6 under-split
CLOSE_RAT = ("Onset at the verse's first words; the row before closes on a quotation end, a question, a benediction, "
             "a doxology or amen, an addressee change or a closed inclusio (INFERRED).")
PLAIN_RAT = "Onset at the parent's opening signal (EXTRACTED)."
LXX = "LXX-vs-MT: no Old Testament text is pinned (UNAVAILABLE)."


def f1(x):
    return "%d:%d" % x


def f2(x, y):
    return "%d:%d-%d:%d" % (*x, *y)


def vr(s, e):
    return ORDER[POS[s]:POS[e] + 1]


def c5_sentence(s, e):
    out = []
    for ws, we in C5_PASSAGES:
        if s in (ws, we) or e in (ws, we):
            b, f = ORDER[POS[ws] - 3:POS[ws]], ORDER[POS[we] + 1:POS[we] + 4]
            out.append("The warning at %s keeps its motivating exposition %s and the exhortation that follows, %s "
                       "(INFERRED)." % (f2(ws, we), f2(b[0], b[-1]), f2(f[0], f[-1])))
    return " ".join(out)


def notes(s, e, c3=True, alloc=True, signs=True):
    vs = set(vr(s, e))
    out = []
    if signs:
        sv = [x for x in vr(s, e) if x in SIGNS]
        if sv:
            out.append("SBLGNT sign verses in this span: %s (EXTRACTED)." % ", ".join(f1(x) for x in sv))
    if alloc:
        for x, y in ALLOC:
            if {x, y} & vs:
                out.append("At the %s|%s allocation seam RP and SBLGNT place words on different sides (EXTRACTED)."
                           % (f1(x), f1(y)))
    if c3:
        for trig, (ts, te) in C3_CHAINS:
            held = [t for t in trig if t in vs]
            if held:
                out.append("The row holds %s; its first quotation is %s (INFERRED)."
                           % (", ".join(f1(t) for t in held), f1(ts) if ts == te else f2(ts, te)))
    return " ".join(out)


def row(part, n, s, e, pid, ut="exposition", rat=None, refs=None):
    if rat is None:
        rat = CLOSE_RAT if s in CAL else PLAIN_RAT
        c5 = c5_sentence(s, e)
        rat = rat + (" " + c5 if c5 else "")
    if refs is None:
        refs = ["rp:Heb.%d.%d (onset signal) (EXTRACTED)" % s]
    return {"decision_id": "%s-%03d" % (part, n), "book": "Heb", "model_id": "M8_fable", "chunk_index_in_book": n,
            "span": "Heb.%d.%d-Heb.%d.%d" % (*s, *e), "boundary_rationale": rat,
            "boundary_evidence_refs": refs, "strongest_rejected_alternative": "none recorded (INFERRED)",
            "literature_type_guess": "homily", "confidence": "medium",
            "strong_or_hebrew_tags_used": [], "wj_or_red_letter_considered": False,
            "frontier_flag_considered": False, "non_authorizing": True, "review_status": "pending",
            "parent_collection": pid + " test", "unit_type": ut, "writer_part": part,
            "writer_decision_id": "%s-%03d" % (part, n), "writer_attempt_id": "heb_writer_%s_test" % part,
            "observed_substrate_signals": [], "device_notes": notes(s, e), "language": "G",
            "lxx_vs_mt": LXX if set(vr(s, e)) & QUOTE_VS else "",
            "confidence_reason": "medium: a fixture baseline that weighs no rival (INFERRED)."}


def baseline(part):
    p = next(x for x in plan["parts"] if x["id"] == part)
    spans = []
    for x in [y for y in plan["parents"] if y["id"] in p["parents"]]:
        s = tuple(int(n) for n in x["start"].split(":"))
        e = tuple(int(n) for n in x["end"].split(":"))
        if x["id"] in SPLIT_AT:
            at = SPLIT_AT[x["id"]]
            spans += [(s, ORDER[POS[at] - 1], x["id"]), (at, e, x["id"])]
        else:
            spans.append((s, e, x["id"]))
    return [row(part, n, s, e, pid, UT[pid]) for n, (s, e, pid) in enumerate(spans, 1)]


def renumber(rows, part):
    for n, r in enumerate(rows, 1):
        r["decision_id"] = r["writer_decision_id"] = "%s-%03d" % (part, n)
        r["chunk_index_in_book"] = n
    return rows


def ends(r):
    s = tuple(int(x) for x in r["span"].split("-")[0].split(".")[1:])
    e = tuple(int(x) for x in r["span"].split("-")[1].split(".")[1:])
    return s, e


def split(rows, part, at, rat=None, ut=None):
    """Split the row holding verse `at` so that a new row opens at `at`."""
    out = []
    for r in rows:
        s, e = ends(r)
        if POS[s] < POS[at] <= POS[e]:
            prev = ORDER[POS[at] - 1]
            r1, r2 = copy.deepcopy(r), copy.deepcopy(r)
            r1["span"] = "Heb.%d.%d-Heb.%d.%d" % (*s, *prev)
            r2["span"] = "Heb.%d.%d-Heb.%d.%d" % (*at, *e)
            c5 = c5_sentence(s, prev)
            if c5 and c5 not in r1["boundary_rationale"]:
                r1["boundary_rationale"] += " " + c5
            if rat is None:
                rat2 = CLOSE_RAT if at in CAL else PLAIN_RAT
                c5 = c5_sentence(at, e)
                r2["boundary_rationale"] = rat2 + (" " + c5 if c5 else "")
            else:
                r2["boundary_rationale"] = rat
            if ut is not None:
                r2["unit_type"] = ut
            out += [r1, r2]
        else:
            out.append(r)
    return renumber(out, part)


def holding(rows, x):
    for r in rows:
        if x in H.expand_ref_token(r["span"]):
            return r
    raise KeyError(x)


def merge_at(rows, part, x):
    """Merge the row holding x with the row before it."""
    i = rows.index(holding(rows, x))
    rows[i - 1]["span"] = rows[i - 1]["span"].split("-")[0] + "-" + rows[i]["span"].split("-")[1]
    del rows[i]
    return renumber(rows, part)


def run(part, rows, name):
    f = OUT / ("%s__%s.jsonl" % (part, name))
    f.write_bytes("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in rows).encode("utf-8"))
    env = dict(os.environ, PYTHONUTF8="1", PYTHONDONTWRITEBYTECODE="1")
    p = subprocess.run([sys.executable, "-B", a.validator, str(f), "--part", part, "--book-dir", str(BK)],
                       capture_output=True, text=True, encoding="utf-8", env=env)
    try:
        return json.loads(p.stdout)
    except ValueError:
        return {"verdict": "CRASH", "problems": [p.stderr[-600:]], "warnings": []}


fails, results = [], []


def expect(part, rows, name, verdict, tag=None, wtag=None, nwtag=None):
    res = run(part, rows, name)
    ok = (res["verdict"] == verdict and (tag is None or any(tag in p for p in res["problems"]))
          and (wtag is None or any(wtag in w for w in res["warnings"]))
          and (nwtag is None or not any(nwtag in w for w in res["warnings"])))
    print(("PASS " if ok else "FAIL ") + "%s %s -> %s%s" % (part, name, res["verdict"],
                                                            "" if ok else "  " + json.dumps(res["problems"],
                                                                                            ensure_ascii=False)[:700]))
    results.append({"part": part, "case": name, "want": verdict, "tag": tag, "wtag": wtag, "nwtag": nwtag,
                    "got": res["verdict"], "ok": ok, "problems": len(res.get("problems", [])),
                    "warnings": len(res.get("warnings", []))})
    if not ok:
        fails.append((part, name))


def edit(part, fn):
    rows = baseline(part)
    out = fn(rows)
    return out if out is not None else rows


def upd(r, **kw):
    r.update(kw)


def win(x, n=3, want_sign=None):
    """An RP window of n tokens at verse x, byte-exact, whose skeleton is contiguous in SBLGNT; want_sign selects one
    whose matched SBLGNT tokens carry a sign (True) or none (False). Found from the bytes, never typed."""
    rt, st = RP[x].split(), SBL[x].split()
    sk = [H.skeleton(w).split() for w in st]
    for i in range(len(rt) - n + 1):
        q = " ".join(rt[i:i + n]).strip(",.·;")
        qs = H.skeleton(q).split()
        if len(qs) != n or q not in RP[x]:
            continue
        for b in range(len(st)):
            if not sk[b] or sk[b][0] != qs[0]:
                continue
            acc, e = [], b
            while e < len(st) and len(acc) < len(qs):
                acc += sk[e]
                e += 1
            if acc == qs:
                if any(ch in SIG for w in st[b:e] for ch in w) == want_sign:
                    return q
                break
    return None


OUT.mkdir(parents=True, exist_ok=True)
for p in ["W%d" % i for i in range(1, 9)]:
    expect(p, baseline(p), "baseline", "GREEN")

# C1 device onset (must-fail: a row opening at 4:16 whose evidence names only the hortatory subjunctive)
assert (4, 16) in CAL and (4, 16) not in PSTART, "C1 fixture site 4:16 moved"
expect("W3", edit("W3", lambda r: split(r, "W3", (4, 16), rat="The hortatory subjunctive at the head of 4:16 opens the "
                                    "row (INFERRED).")), "C1_4_16_subjunctive_only", "RED", "(C1)")
expect("W3", edit("W3", lambda r: split(r, "W3", (4, 16), rat="No quotation ends, no question stands, and no benediction, "
                                    "doxology, amen, addressee change or inclusio closes before 4:16 (INFERRED).")),
       "C1_4_16_negated_closure_list", "RED", "(C1)")
expect("W3", edit("W3", lambda r: split(r, "W3", (4, 16), rat="The row before closes on a question (INFERRED).")),
       "C1_4_16_closure_named_ok", "GREEN")
# C2 quotation extent (must-fail: a row seam 2:7/2:8; a rationale citing the WEB paragraph inside 2:8)
expect("W1", edit("W1", lambda r: split(r, "W1", (2, 8))), "C2_seam_2_7_2_8", "RED", "(C2)")
expect("W6", edit("W6", lambda r: split(r, "W6", (10, 38))), "C2_seam_10_37_10_38", "RED", "(C2)")
expect("W1", edit("W1", lambda r: upd(holding(r, (2, 5)), boundary_rationale=PLAIN_RAT + " The WEB paragraph inside 2:8 "
                                      "marks where the comment begins (EXTRACTED).")), "C2_web_paragraph_2_8", "RED", "(C2)")
expect("W1", edit("W1", lambda r: upd(holding(r, (2, 5)), boundary_rationale=PLAIN_RAT + " The indentation of the psalm "
                                      "ends at 2:8 (EXTRACTED).")), "C2_indentation", "RED", "(C2)")
expect("W1", edit("W1", lambda r: upd(holding(r, (2, 5)), boundary_rationale=PLAIN_RAT + " The closing quotation mark "
                                      "ends the psalm (EXTRACTED).")), "C2_quote_mark_words", "RED", "(C2)")
expect("W1", edit("W1", lambda r: split(r, "W1", (2, 9))), "C2_seam_2_8_2_9_ok", "GREEN")
expect("W1", edit("W1", lambda r: upd(holding(r, (2, 5)), device_notes=holding(r, (2, 5))["device_notes"] + " WEB prints "
                                      "a paragraph inside 2:8, which decides nothing (EXTRACTED).")),
       "C2_web_paragraph_in_device_notes_ok", "GREEN")
# C3 re-quotation chain (must-fail: a 4:3 row with no link to 3:7-3:11)
expect("W2", edit("W2", lambda r: upd(holding(r, (4, 3)), device_notes=notes(*ends(holding(r, (4, 3))), c3=False))),
       "C3_4_3_no_link", "RED", "(C3)")
expect("W2", edit("W2", lambda r: upd(holding(r, (4, 3)), device_notes=notes(*ends(holding(r, (4, 3))), c3=False)
                                      + " The row re-quotes the psalm of 3:7-11 (INFERRED).")), "C3_short_range_ok", "GREEN")
expect("W5", edit("W5", lambda r: upd(holding(r, (10, 16)), device_notes=notes(*ends(holding(r, (10, 16))), c3=False))),
       "C3_10_16_no_link", "RED", "(C3)")
expect("W3", edit("W3", lambda r: upd(holding(r, (5, 5)), device_notes=notes(*ends(holding(r, (5, 5))), c3=False))),
       "C3_5_5_no_link", "RED", "(C3)")
# C4 catena (must-fail: rows 1:5-1:7 and 1:8-1:14)
expect("W1", edit("W1", lambda r: split(r, "W1", (1, 8))), "C4_rows_1_5_1_7_and_1_8_1_14", "RED", "(C4)")
expect("W1", edit("W1", lambda r: split(r, "W1", (1, 11))), "C4_seam_inside_1_10_1_12", "RED", "(C4)")
expect("W1", edit("W1", lambda r: split(r, "W1", (1, 13))), "C4_rival_1_5_1_12_and_1_13_1_14_ok", "GREEN")
expect("W1", edit("W1", lambda r: split(r, "W1", (1, 10))), "C4_seam_1_9_1_10_ok", "GREEN")
# C5 warning edges (must-fail: a 6:4-6:8 row whose evidence names neither 6:1-6:3 nor 6:9-6:12)
expect("W3", edit("W3", lambda r: split(r, "W3", (6, 4), rat="Onset at the head of 6:4 (EXTRACTED).")),
       "C5_6_4_6_8_names_neither", "RED", "(C5)")
expect("W3", edit("W3", lambda r: split(r, "W3", (6, 4), rat="Onset at the head of 6:4 (EXTRACTED); the exhortation "
                                    "6:1-6:3 motivates it (INFERRED).")), "C5_6_4_6_8_names_one_side", "RED", "(C5)")
expect("W3", edit("W3", lambda r: split(r, "W3", (6, 4), rat="Onset at the head of 6:4 (EXTRACTED); the warning keeps "
                                    "6:1-6:3 before it and the reassurance 6:9-6:12 after it (INFERRED).")),
       "C5_6_4_6_8_both_named_ok", "GREEN")
expect("W1", edit("W1", lambda r: upd(holding(r, (2, 1)), boundary_rationale=CLOSE_RAT)), "C5_2_1_2_4_no_spans", "RED",
       "(C5)")
# C6 allocation seams (must-fail: a row 1:2-1:4)
expect("W1", edit("W1", lambda r: split(r, "W1", (1, 2))), "C6_row_1_2_1_4", "RED", "(C6)")
expect("W2", edit("W2", lambda r: split(r, "W2", (3, 10))), "C6_boundary_3_9_3_10", "RED", "(C6)")
expect("W8", edit("W8", lambda r: split(r, "W8", (12, 23))), "C6_boundary_12_22_12_23", "RED", "(C6)")
expect("W1", edit("W1", lambda r: upd(r[0], device_notes=notes(*ends(r[0]), alloc=False))), "C6_1_1_undisclosed", "RED",
       "(C6)")
expect("W1", edit("W1", lambda r: upd(r[0], device_notes=notes(*ends(r[0]), alloc=False) + " At 1:1/1:2 RP ends 1:1 "
                                      "nine words later than SBLGNT does (EXTRACTED).")), "C6_slash_form_ok", "GREEN")
# C7 witness pair (must-fail: a 2:9 row quoting RP's phrase in a warrant with no SBLGNT disclosure)
_t, _ss = RP[(2, 9)].split(), set(H.skeleton(SBL[(2, 9)]).split())
_i = next(k for k, w in enumerate(_t) if H.skeleton(w) not in _ss)
G29 = " ".join(_t[_i - 1:_i + 2]).strip(",.·;")      # RP's phrase at 2:9, sliced around its first SBLGNT-absent word
CLEAN29 = win((2, 9), want_sign=False)                # an RP run of 2:9 contiguous and sign-free in SBLGNT
SIGN_SITE = next(((x, q) for x in sorted(DIFF) for q in [win(x, want_sign=True)] if q), None)
assert G29 in RP[(2, 9)] and (2, 9) in DIFF and CLEAN29 and SIGN_SITE, (G29, CLEAN29, SIGN_SITE)
SPART = next(p["id"] for p in plan["parts"] if POS[tuple(int(n) for n in p["start"].split(":"))] <= POS[SIGN_SITE[0]]
             <= POS[tuple(int(n) for n in p["end"].split(":"))])


def c7(x, q, extra_rat="", extra_ref=None):
    def f(r):
        h = holding(r, x)
        upd(h, boundary_rationale=PLAIN_RAT + " The phrase " + q + " carries the row's claim (EXTRACTED)." + extra_rat,
            device_notes=(h["device_notes"] + " " + ATTR).strip())
        if extra_ref:
            h["boundary_evidence_refs"].append(extra_ref)
    return f


expect("W1", edit("W1", c7((2, 9), G29)), "C7_2_9_rp_warrant_undisclosed", "RED", "(C7)")
expect("W1", edit("W1", c7((2, 9), G29, extra_ref="sbl:Heb.2.9 (SBLGNT reads another word here) (EXTRACTED)")),
       "C7_2_9_sbl_token_ok", "GREEN")
expect("W1", edit("W1", c7((2, 9), G29, extra_rat=" SBLGNT reads another word at 2:9 (EXTRACTED).")),
       "C7_2_9_sbl_reads_ok", "GREEN")
expect("W1", edit("W1", c7((2, 9), CLEAN29)), "C7_2_9_contiguous_sign_free_ok", "GREEN")
expect(SPART, edit(SPART, c7(SIGN_SITE[0], SIGN_SITE[1])), "C7_on_a_sign_%d_%d" % SIGN_SITE[0], "RED", "(C7)")
expect("W1", edit("W1", lambda r: upd(holding(r, (2, 9)), device_notes="")), "C7a_sign_verse_unlisted", "RED", "rule 3a")
# C8 LXX-vs-MT (must-fail: a 10:5 row with no label, and one labelled MEASURED)
expect("W5", edit("W5", lambda r: upd(holding(r, (10, 5)), lxx_vs_mt="")), "C8_10_5_no_label", "RED", "(C8)")
expect("W5", edit("W5", lambda r: upd(holding(r, (10, 5)), lxx_vs_mt="LXX-vs-MT: the psalm's wording diverges here "
                                      "(MEASURED).")), "C8_10_5_measured", "RED", "(C8)")
expect("W5", edit("W5", lambda r: upd(holding(r, (10, 5)), lxx_vs_mt="LXX-vs-MT: a pinned record reports a divergence "
                                      "(REPORTED).")), "C8_reported_names_no_file", "RED", "(C8)")
expect("W5", edit("W5", lambda r: upd(holding(r, (10, 5)), lxx_vs_mt="LXX-vs-MT: the divergence is stated in "
                                      "hardness_entry.json (REPORTED).")), "C8_reported_names_a_file_ok", "GREEN")
expect("W5", edit("W5", lambda r: upd(holding(r, (10, 5)), device_notes=holding(r, (10, 5))["device_notes"]
                                      + " LXX-vs-MT: the wording diverges (EXTRACTED).")), "C8_label_clause_extracted",
       "RED", "(C8)")
# C9 tier form (must-fail: a field stating a pilcrow at 6:9 with no tier word, and one stating it as MEASURED)
P69 = " An RP pilcrow stands at 6:9"
expect("W3", edit("W3", lambda r: upd(holding(r, (6, 9)), device_notes=holding(r, (6, 9))["device_notes"] + P69 + ".")),
       "C9_pilcrow_6_9_no_tier", "RED", "(C9)")
expect("W3", edit("W3", lambda r: upd(holding(r, (6, 9)), device_notes=holding(r, (6, 9))["device_notes"] + P69
                                      + " (MEASURED).")), "C9_pilcrow_6_9_measured", "RED", "(C9)")
expect("W3", edit("W3", lambda r: upd(holding(r, (6, 9)), device_notes=holding(r, (6, 9))["device_notes"] + P69
                                      + " (EXTRACTED).")), "C9_pilcrow_6_9_extracted_ok", "GREEN")
expect("W1", edit("W1", lambda r: upd(r[0], boundary_rationale="Onset at the book start.")), "C9_rationale_untiered",
       "RED", "(C9)")
expect("W1", edit("W1", lambda r: upd(r[0], confidence_reason="medium")), "C9_confidence_reason_untiered", "RED", "(C9)")
expect("W1", edit("W1", lambda r: upd(r[0], strongest_rejected_alternative="The rival opens at the imperative of the "
                                      "next verse (EXTRACTED).")), "C9_grammar_label_tier_warn", "GREEN",
       wtag="C9-GRAMMAR-TIER")
# C10 mark direction (must-fail: a row starting at 6:9 that cites a pilcrow at 6:8)
expect("W3", edit("W3", lambda r: upd(holding(r, (6, 9)), boundary_rationale=CLOSE_RAT + " The RP pilcrow at 6:8 marks "
                                      "the seam (EXTRACTED).")), "C10_6_9_cites_pilcrow_6_8", "RED", "(C10)")
expect("W3", edit("W3", lambda r: holding(r, (6, 9))["boundary_evidence_refs"].append("rp:Heb.6.8 (RP pilcrow) "
                                                                                      "(EXTRACTED)")),
       "C10_6_9_token_form_6_8", "RED", "(C10)")
expect("W3", edit("W3", lambda r: upd(holding(r, (6, 8)), boundary_rationale=holding(r, (6, 8))["boundary_rationale"]
                                      + " The RP pilcrow at 6:8 ends the row (EXTRACTED).")), "C10_end_seam_6_8", "RED",
       "(C10)")
expect("W3", edit("W3", lambda r: upd(holding(r, (6, 9)), boundary_rationale=CLOSE_RAT + " The RP pilcrow at 6:9 "
                                      "informs the seam (EXTRACTED).")), "C10_6_9_cites_pilcrow_6_9_ok", "GREEN")
# C11 unquoted run (must-fail: a rationale holding four consecutive RP skeleton words unquoted) and E-01, A-1
g = " ".join(RP[(1, 1)].split()[:6]).rstrip(",.")    # six words of 1:1, byte-exact
alt = H.strip_accents(g)                              # same skeleton, not byte-exact
typed = RP[(1, 1)].split()[0].rstrip(",.")[::-1]      # letters of a sliced RP word, reversed: in no witness
SHORT = ";".join(ATTR.split(";")[:2])                 # a shortened attribution line, cut from the inventory's
assert alt != g and g in RP[(1, 1)] and typed not in RP[(1, 1)] and SHORT != ATTR, (g, alt, typed)
N0 = baseline("W1")[0]["device_notes"]
expect("W1", edit("W1", lambda r: upd(r[0], boundary_rationale=PLAIN_RAT + " " + alt + " (EXTRACTED).",
                                      device_notes=N0 + " " + ATTR)), "C11_rationale_rp_skeleton_run_unquoted", "RED",
       "(C11)")
expect("W1", edit("W1", lambda r: upd(r[0], device_notes=N0 + " " + g + " (EXTRACTED). " + ATTR)), "C11_greek_exact_ok",
       "GREEN")
ew = re.findall(r"[A-Za-z']+", H.norm_english(WEB[(1, 1)]))
phrase = " ".join(ew[1:6])                            # five WEB words of 1:1
expect("W1", edit("W1", lambda r: upd(r[0], device_notes=N0 + " The verse names " + phrase + " (INFERRED).")),
       "C11_english_unquoted_run", "RED", "(C11)")
expect("W1", edit("W1", lambda r: upd(r[0], device_notes=N0 + " The verse names “" + phrase + "” (web:Heb.1.1) "
                                      "(EXTRACTED).")), "C11_english_quoted_ok", "GREEN")
expect("W1", edit("W1", lambda r: upd(r[0], strong_or_hebrew_tags_used=[phrase])), "C11_english_run_in_tags", "RED",
       "(C11)")
expect("W1", edit("W1", lambda r: upd(r[0], device_notes=N0 + " " + typed + " (EXTRACTED). " + ATTR)), "E01_not_in_witness",
       "RED", "E-01")
expect("W1", edit("W1", lambda r: upd(r[0], device_notes=N0 + " " + g + " (EXTRACTED).")), "A1_greek_without_attribution",
       "RED", "(A-1)")
expect("W1", edit("W1", lambda r: upd(r[0], device_notes=N0 + " " + g + " (EXTRACTED). " + SHORT)), "A1_short_line", "RED",
       "(A-1)")
# C12 seam-grade ceiling (must-fail: a high row opening at 10:1)
expect("W5", edit("W5", lambda r: upd(holding(r, (10, 1)), confidence="high")), "C12_high_opening_10_1", "RED", "(C12)")
expect("W5", edit("W5", lambda r: upd(holding(r, (9, 28)), confidence="high")), "C12_high_closing_before_10_1", "RED",
       "(C12)")
expect("W7", edit("W7", lambda r: upd(holding(r, (12, 1)), confidence="high")), "C12_high_opening_12_1", "RED", "(C12)")
expect("W5", edit("W5", lambda r: upd(holding(r, (9, 1)), confidence="high")), "C12_high_on_B_seams_ok", "GREEN")
# C13 hook-word weighing (must-fail: 6:20 placed with chapter 7 on the Melchizedek name alone)
H620 = " 6:20 goes with chapter 7 on the Melchizedek name, a hook-word shared with 7:1 (EXTRACTED)."
expect("W3", edit("W3", lambda r: upd(holding(r, (6, 20)), boundary_rationale=CLOSE_RAT + H620)), "C13_6_20_hook_alone",
       "RED", "(C13)")
expect("W3", edit("W3", lambda r: upd(holding(r, (6, 20)), boundary_rationale=CLOSE_RAT + " 6:20 goes with chapter 7 "
                                      "because the Melchizedek name recurs at 7:1 (EXTRACTED).")),
       "C13_6_20_name_recurs_alone", "RED", "(C13)")
expect("W3", edit("W3", lambda r: upd(holding(r, (6, 20)), boundary_rationale=CLOSE_RAT + H620[:-1] + ", and gar with a "
                                      "new subject at the head of 7:1 is the second signal (INFERRED).")),
       "C13_6_20_second_signal_ok", "GREEN")
# C14 refs (must-fail: an MT-face token for 1:1, and a WEB token for a verse 13:26)
expect("W1", edit("W1", lambda r: r[0]["boundary_evidence_refs"].append("mt:Heb.1.1 (EXTRACTED)")), "C14_mt_token_1_1",
       "RED", "(C14)")
expect("W8", edit("W8", lambda r: r[-1]["boundary_evidence_refs"].append("web:Heb.13.26 (EXTRACTED)")),
       "C14_web_token_13_26", "RED", "(C14)")
expect("W1", edit("W1", lambda r: upd(r[0], device_notes=N0 + " MT 1:1 is the same verse (EXTRACTED).")),
       "C14_dual_mt_face", "RED", "(C14)")
expect("W1", edit("W1", lambda r: r[0]["boundary_evidence_refs"].append("MT:Heb.1.1 (EXTRACTED)")), "C14_MT_token_upper",
       "RED", "(C14)")
expect("W8", edit("W8", lambda r: r[-1]["boundary_evidence_refs"].append("web:Heb.13.25 (EXTRACTED)")), "C14_13_25_ok",
       "GREEN")
expect("W5", edit("W5", lambda r: upd(holding(r, (10, 5)), device_notes=holding(r, (10, 5))["device_notes"]
                                      + " The words come from Ps 40:6-8 (REPORTED).")), "C14_other_book_ref_ok", "GREEN",
       nwtag="not a Hebrews verse")
# §6 unit types and granularity
expect("W1", edit("W1", lambda r: upd(holding(r, (2, 1)), unit_type="exordium_period")), "unit_exordium_elsewhere", "RED",
       "exordium_period outside")
expect("W7", edit("W7", lambda r: upd(holding(r, (12, 1)), unit_type="faith_catalogue_entry")),
       "unit_catalogue_outside_P16", "RED", "outside P16")
expect("W2", edit("W2", lambda r: upd(r[0], unit_type="scripture_catena")), "unit_catena_outside_warn", "GREEN",
       wtag="scripture_catena outside")
expect("W2", edit("W2", lambda r: merge_at(r, "W2", (3, 12))), "unit_under_split_P06", "RED", "under-split")
expect("W7", edit("W7", lambda r: merge_at(r, "W7", (11, 13))), "unit_under_split_P16", "RED", "under-split")
expect("W8", edit("W8", lambda r: split(r, "W8", (13, 6))), "unit_one_verse_exhortation", "RED", "(§6 one-verse)")
expect("W8", edit("W8", lambda r: split(r, "W8", (13, 25))), "unit_one_verse_grace_13_25_ok", "GREEN")
expect("W8", edit("W8", lambda r: split(split(r, "W8", (13, 20), ut="benediction"), "W8", (13, 21), ut="benediction")),
       "unit_one_verse_benediction_ok", "GREEN")
expect("W2", edit("W2", lambda r: upd(r[0], unit_type="diatribe_exchange")), "unit_type_romans", "RED", "closed 13")
# schema
expect("W2", edit("W2", lambda r: (r[0].pop("device_notes"), None)[1]), "field_missing", "RED", "missing fields")
expect("W2", edit("W2", lambda r: (r[0].pop("lxx_vs_mt"), None)[1]), "field_missing_lxx_vs_mt", "RED", "missing fields")
expect("W2", edit("W2", lambda r: (r[0].pop("confidence_reason"), None)[1]), "field_missing_confidence_reason", "RED",
       "missing fields")
expect("W2", edit("W2", lambda r: upd(r[0], chunk_id="x")), "field_extra", "RED", "fields outside")
expect("W2", edit("W2", lambda r: upd(r[0], confidence="certain")), "field_confidence", "RED", "closed 4")
expect("W2", edit("W2", lambda r: upd(r[0], language="H")), "field_language", "RED", "language")
expect("W2", edit("W2", lambda r: upd(r[0], book="Rom")), "field_book", "RED", "book is")
expect("W2", edit("W2", lambda r: upd(r[0], decision_id="W2-009")), "field_decision_id", "RED", "decision_id")
expect("W2", edit("W2", lambda r: upd(r[0], lxx_vs_mt=["x"])), "field_lxx_not_string", "RED", "not a string")
# structure: tiling, the parent seam, parent_collection, characters
expect("W2", edit("W2", lambda r: (r.pop(), None)[1]), "tiling_gap", "RED", "TILING GAP")
expect("W2", edit("W2", lambda r: (r.pop(), None)[1]), "tiling_gap_check_tiling", "RED", "check_tiling.py")
expect("W2", edit("W2", lambda r: upd(r[1], span="Heb.3.6-" + r[1]["span"].split("-")[1])), "tiling_overlap", "RED",
       "overlap")
expect("W2", edit("W2", lambda r: upd(r[0], span="Heb.3.1-Heb.3.8")), "straddle_parent_seam_3_6_3_7", "RED", "straddles")
expect("W2", edit("W2", lambda r: upd(r[0], parent_collection="P09 wrong")), "parent_collection", "RED", "parent_collection")
expect("W2", edit("W2", lambda r: upd(r[0], device_notes=r[0]["device_notes"] + " " + chr(0x05D0))), "hebrew_char",
       "RED", "Hebrew")
expect("W1", edit("W1", lambda r: upd(r[0], device_notes=N0 + " Romans is not cited here (INFERRED).")), "E65_romans_warn",
       "GREEN", wtag="(E-65)")
(OUT / "harness_results.json").write_bytes(json.dumps({"cases": len(results), "failed": len(fails),
                                                       "results": results}, ensure_ascii=False,
                                                      indent=1).encode("utf-8"))
print("CASES %d FAILED %d %s" % (len(results), len(fails), "GREEN" if not fails else "RED"))
sys.exit(1 if fails else 0)
