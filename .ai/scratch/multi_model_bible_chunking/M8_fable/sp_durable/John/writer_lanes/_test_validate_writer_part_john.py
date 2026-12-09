#!/usr/bin/env python3
"""Must-fail fixture harness for _validate_writer_part_john.py (book_strategy_John.md §10: every convention needs a
check tool with a must-fail fixture before the writers run).

  python -B _test_validate_writer_part_john.py --validator PATH --book-dir SP/John --out SCRATCH_DIR

It writes ONLY under --out (run it under campaign/_scratch_write_guard.py). Per part W1..W9 it builds a baseline of
whole-parent rows carrying the disclosures the strategy requires and asserts GREEN; then it applies one mutation per
convention and asserts RED with the expected tag in a problem; a positive control asserts that a byte-exact RP slice
with both attribution lines stays GREEN. Exit 0 only if every case behaves.
"""
import argparse
import copy
import json
import os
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
plan = json.loads((BK / "strategy_plan_John.json").read_text(encoding="utf-8"))
sys.path.insert(0, str(BK / "tools"))
import john_lib as J  # noqa: E402

RP = J.load_witnesses()["rp"]
ATTR = ("Greek witnesses: Robinson-Pierpont Byzantine Textform (Unlicense), primary; SBLGNT (CC BY 4.0), secondary")
PA = ("PA disclosure: 7:53-8:11 is disclosed; SBLGNT prints it inside a bracket pair; RP also ships PA.csv, an "
      "alternate PA text; the passage's authenticity is contested.")


def cv(s):
    c, v = s.split(":")
    return int(c), int(v)


def row(part, n, s, e, pid, ut="narrative_scene", rat="Onset at the narrator's setting clause (EXTRACTED).",
        refs=None, notes=""):
    return {"decision_id": "%s-%03d" % (part, n), "book": "John", "model_id": "M8_fable", "chunk_index_in_book": n,
            "span": "John.%d.%d-John.%d.%d" % (*s, *e), "boundary_rationale": rat,
            "boundary_evidence_refs": refs or ["rp:John.%d.%d" % s], "strongest_rejected_alternative": "none",
            "literature_type_guess": "gospel narrative", "confidence": "medium",
            "strong_or_hebrew_tags_used": False, "wj_or_red_letter_considered": False,
            "frontier_flag_considered": False, "non_authorizing": True, "review_status": "pending",
            "parent_collection": pid + " test", "unit_type": ut, "writer_part": part,
            "writer_decision_id": "%s-%03d" % (part, n), "writer_attempt_id": "john_writer_%s_test" % part,
            "observed_substrate_signals": [], "device_notes": notes, "language": "G"}


def baseline(part):
    p = next(x for x in plan["parts"] if x["id"] == part)
    pars = [x for x in plan["parents"] if x["id"] in p["parents"]]
    spans = []
    for x in pars:
        s, e = cv(x["start"]), cv(x["end"])
        if x["id"] == "P39":
            spans += [(s, (20, 29), x["id"], "narrative_scene"), ((20, 30), e, x["id"], "closing_statement")]
        elif x["id"] == "P41":
            spans += [(s, (21, 23), x["id"], "dialogue"), ((21, 24), e, x["id"], "closing_statement")]
        elif x["id"] == "P17":
            spans.append((s, e, x["id"], "disclosed_pericope"))
        else:
            spans.append((s, e, x["id"], "narrative_scene"))
    rows = []
    order = [(c, v) for c in sorted(J.LAST_VERSE) for v in range(1, J.LAST_VERSE[c] + 1)]
    for n, (s, e, pid, ut) in enumerate(spans, 1):
        vs = order[order.index(s):order.index(e) + 1]
        refs = ["rp:John.%d.%d" % s] + ["sbl:John.%d.%d" % x for x in ((1, 18), (5, 3), (6, 69), (15, 26), (20, 31))
                                       if x in vs]
        notes = ""
        if (5, 4) in vs:
            notes += " 5:4 is absent from SBLGNT (sbl_absent); the RP primary is quoted."
        if pid == "P17":
            notes += " " + PA
        if s == (21, 24):
            notes += " 21:25 carries an RP-only amen (EXTRACTED), disclosed."
        rows.append(row(part, n, s, e, pid, ut, refs=refs, notes=notes.strip()))
    return rows


def renumber(rows, part):
    for n, r in enumerate(rows, 1):
        r["decision_id"] = r["writer_decision_id"] = "%s-%03d" % (part, n)
        r["chunk_index_in_book"] = n
    return rows


def split(rows, part, at, rat=None, ut=None):
    """Split the row holding verse `at` so that a new row opens at `at`."""
    order = [(c, v) for c in sorted(J.LAST_VERSE) for v in range(1, J.LAST_VERSE[c] + 1)]
    out = []
    for r in rows:
        s = tuple(int(x) for x in r["span"].split("-")[0].split(".")[1:])
        e = tuple(int(x) for x in r["span"].split("-")[1].split(".")[1:])
        if order.index(s) < order.index(at) <= order.index(e):
            prev = order[order.index(at) - 1]
            r1, r2 = copy.deepcopy(r), copy.deepcopy(r)
            r1["span"] = "John.%d.%d-John.%d.%d" % (*s, *prev)
            r2["span"] = "John.%d.%d-John.%d.%d" % (*at, *e)
            if rat is not None:
                r2["boundary_rationale"] = rat
            if ut is not None:
                r2["unit_type"] = ut
            out += [r1, r2]
        else:
            out.append(r)
    return renumber(out, part)


def holding(rows, x):
    for r in rows:
        if x in J.expand_ref_token(r["span"]):
            return r
    raise KeyError(x)


def run(part, rows, name):
    f = OUT / ("%s__%s.jsonl" % (part, name))
    f.write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in rows), encoding="utf-8")
    env = dict(os.environ, PYTHONUTF8="1", PYTHONDONTWRITEBYTECODE="1")
    p = subprocess.run([sys.executable, "-B", a.validator, str(f), "--part", part, "--book-dir", str(BK)],
                       capture_output=True, text=True, encoding="utf-8", env=env)
    try:
        return json.loads(p.stdout)
    except ValueError:
        return {"verdict": "CRASH", "problems": [p.stderr[-400:]], "warnings": []}


fails, cases = [], 0


def expect(part, rows, name, verdict, tag=None):
    global cases
    cases += 1
    res = run(part, rows, name)
    ok = res["verdict"] == verdict and (tag is None or any(tag in p for p in res["problems"]))
    print(("PASS " if ok else "FAIL ") + "%s %s -> %s%s" % (part, name, res["verdict"],
                                                            "" if ok else "  " + json.dumps(res["problems"])[:600]))
    if not ok:
        fails.append((part, name))


def edit(part, fn):
    rows = baseline(part)
    out = fn(rows)
    return out if out is not None else rows


OUT.mkdir(exist_ok=True)
for p in ["W%d" % i for i in range(1, 10)]:
    expect(p, baseline(p), "baseline", "GREEN")

# C1: formula verse as a row's second verse, unnamed
expect("W3", edit("W3", lambda r: split(r, "W3", (5, 13))), "C1_5_14_second", "RED", "(C1")
expect("W1", edit("W1", lambda r: split(r, "W1", (1, 28))), "C1_1_29_second", "RED", "(C1")
expect("W3", edit("W3", lambda r: split(r, "W3", (5, 13), rat="5:14 is texture here, not an onset (INFERRED).")),
       "C1_named_ok", "GREEN")
# C2: a rationale citing a WEB quotation mark
expect("W2", edit("W2", lambda r: r[1].update(boundary_rationale="The WEB closing quotation mark ends the speech.")),
       "C2_quote_mark", "RED", "(C2")
expect("W2", edit("W2", lambda r: r[1].update(boundary_evidence_refs=["web:John.3.21 closing quote"])),
       "C2_refs_closing_quote", "RED", "(C2")
# C3: mid-speech double amen opening a row with no disclosure, then with one
expect("W2", edit("W2", lambda r: split(r, "W2", (3, 3))), "C3_amen_3_3", "RED", "(C3")
expect("W2", edit("W2", lambda r: split(r, "W2", (3, 3), rat="Speaker change: Jesus answers (grade C).")),
       "C3_disclosed_ok", "GREEN")
# C4: the 1:18 row without its SBLGNT disclosure; the 15:26 row likewise
expect("W1", edit("W1", lambda r: r[0].update(boundary_evidence_refs=["rp:John.1.1"])), "C4_1_18_bare", "RED",
       "(C4")
expect("W7", edit("W7", lambda r: holding(r, (15, 26)).update(boundary_evidence_refs=["rp:John.15.1"])),
       "C4_15_26_bare", "RED", "(C4")
expect("W1", edit("W1", lambda r: r[0].update(boundary_evidence_refs=["rp:John.1.1"],
                                               device_notes="SBLGNT reads differently at 1:18 (disclosed).")),
       "C4_sbl_reads_ok", "GREEN")
# C5: an sbl token on 5:4, an sbl range over 5:4, and the 5:4 row without its absence disclosure
expect("W3", edit("W3", lambda r: r[0]["boundary_evidence_refs"].append("sbl:John.5.4")), "C5_sbl_5_4", "RED",
       "(C5")
expect("W3", edit("W3", lambda r: r[0]["boundary_evidence_refs"].append("sbl:John.5.2-John.5.6")),
       "C5_sbl_range", "RED", "(C5")
expect("W3", edit("W3", lambda r: r[0].update(device_notes="")), "C5_no_absence", "RED", "(C5")
# C6: PA rows
expect("W4", edit("W4", lambda r: holding(r, (8, 1)).update(unit_type="narrative_scene")), "C6_ut", "RED", "(C6")
expect("W4", edit("W4", lambda r: holding(r, (8, 1)).update(device_notes=PA.replace("PA.csv", "an alternate"))),
       "C6_no_pa_csv", "RED", "(C6")
expect("W4", edit("W4", lambda r: r[0].update(unit_type="disclosed_pericope")), "C6_outside_p17", "RED", "(C6")
expect("W4", edit("W4", lambda r: holding(r, (8, 1)).update(boundary_rationale="Seam at the ⟦ sign.")),
       "C6_bracket_in_rationale", "RED", "(C6")
expect("W4", edit("W4", lambda r: split(r, "W4", (8, 3), ut="disclosed_pericope")), "C6_split_ok", "GREEN")
# C7: closing statements merged with narrative; wrong unit_type; amen undisclosed; closing type elsewhere


def merge_last_two(r, part):
    r[-2]["span"] = r[-2]["span"].split("-")[0] + "-" + r[-1]["span"].split("-")[1]
    del r[-1]
    return renumber(r, part)


def c7_w9_merge(r):
    i = next(k for k, x in enumerate(r) if x["span"].startswith("John.20.30-"))
    r[i - 1]["span"] = r[i - 1]["span"].split("-")[0] + "-John.20.31"
    r[i - 1]["boundary_evidence_refs"].append("sbl:John.20.31")
    del r[i]
    return renumber(r, "W9")


expect("W9", edit("W9", c7_w9_merge), "C7_20_30_merged", "RED", "(C7")
expect("W9", edit("W9", lambda r: merge_last_two(r, "W9")), "C7_21_24_merged", "RED", "(C7")
expect("W9", edit("W9", lambda r: r[-1].update(unit_type="narrative_scene")), "C7_ut", "RED", "(C7")
expect("W9", edit("W9", lambda r: r[-1].update(device_notes="")), "C7_no_amen", "RED", "(C7")
expect("W8", edit("W8", lambda r: r[-1].update(unit_type="closing_statement")), "C7_elsewhere", "RED", "(C7")
# C8: a row opening at a calendar-mention verse without an independent text signal, then with one
expect("W3", edit("W3", lambda r: split(r, "W3", (6, 4))), "C8_6_4", "RED", "(C8")
expect("W3", edit("W3", lambda r: split(r, "W3", (6, 4), rat="An independent text signal: a narrator aside.")),
       "C8_signal_ok", "GREEN")
# C9 and E-01: Greek
g = " ".join(RP[(1, 1)].split()[:6]).rstrip(",.")   # six words of 1:1, byte-exact
alt = J.strip_accents(g)                              # same skeleton, not byte-exact
assert alt != g and g in RP[(1, 1)], (g, alt)
expect("W1", edit("W1", lambda r: r[0].update(device_notes=g + ". " + ATTR)), "greek_exact_ok", "GREEN")
expect("W1", edit("W1", lambda r: r[0].update(device_notes=g + ".")), "greek_no_attr", "RED", "attribution")
expect("W1", edit("W1", lambda r: r[0].update(device_notes=alt + ". " + ATTR)), "C9_unquoted_run", "RED", "(C9")
expect("W1", edit("W1", lambda r: r[0].update(device_notes="αβγδ " + ATTR)), "E01_typed",
       "RED", "E-01")
# structure
expect("W2", edit("W2", lambda r: (r.pop(), None)[1]), "tiling_gap", "RED", "TILING GAP")
expect("W2", edit("W2", lambda r: r[0].update(span="John.2.1-John.2.13")), "straddle", "RED", "straddles")
expect("W2", edit("W2", lambda r: r[0].update(parent_collection="P05 wrong")), "parent_collection", "RED",
       "parent_collection")
expect("W2", edit("W2", lambda r: r[0].update(device_notes="oshb:Gen.1.1")), "foreign_token", "RED", "oshb")
expect("W2", edit("W2", lambda r: r[0].update(unit_type="frame_closing")), "unit_type", "RED", "closed 9")
expect("W2", edit("W2", lambda r: r[0].update(language="H")), "language", "RED", "language")
print("CASES %d FAILED %d %s" % (cases, len(fails), "GREEN" if not fails else "RED"))
sys.exit(1 if fails else 0)
