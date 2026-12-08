#!/usr/bin/env python3
"""CWO-JOHN-01/02/03 sweep (john_controlling_rulings_r1_a1#e1 corpus_wide_orders) and, under TF-5, CWO-JOHN-04/05/06
(john_controlling_rulings_r2_a1#e1). Predicates are copied verbatim from the installed rulings; sentences split on [.;] with check_universals' PROTECT dots protected. Read-only on its
input; prints a JSON report of every hit (part, row, field, sentence or leaf) to stdout.
CWO-JOHN-04, the 05 arms a-c and the cor predicate run on every CWO-JOHN-03 leaf; arm d runs on the four prose
fields only and drops a match equal to one of the nine unit_type values; CWO-JOHN-06 runs per sentence of the four
prose fields. One hit per match, with up to 100 characters of context each side. 01-03 output is unchanged.
TF-7 (john_controlling_rulings_r3_a1#e1): CWO-JOHN-07 (the SBLGNT splice) and CWO-JOHN-08 arms e-h (upper-case tool and
plan vocabulary) run on each of the four prose fields whole, never on observed_substrate_signals or
boundary_evidence_refs. Arm f drops exactly the seven tier words and SBLGNT, as the predicate states; every other hit is
reported and classed by hand. 01-06 output is unchanged.
usage: cwo_sweep_john.py ROWS.jsonl [ROWS.jsonl ...]   |   cwo_sweep_john.py --selftest
"""
import hashlib
import json
import re
import sys
from pathlib import Path

PROTECT = re.compile(r"John\.\d+\.\d+|\bPs\.|\bvv?\.|\bcf\.|\bch\.|\bvs\.|\bno\.|\be\.g\.|\bi\.e\.|\d\.\d", re.I)
PROSE = ("boundary_rationale", "strongest_rejected_alternative", "device_notes")
C03_STR = PROSE + ("literature_type_guess",)
C03_LIST = ("boundary_evidence_refs", "observed_substrate_signals")
PROSE4 = C03_STR
UNIT_TYPES = frozenset(('closing_statement', 'dialogue', 'disclosed_pericope', 'discourse', 'narrative_scene', 'narrator_comment', 'prayer', 'prologue', 'transition_bridge'))
R04 = re.compile(r"\b(?:next|previous|preceding|following|prior|earlier|later|adjacent|neighbou?ring)\s+(?:rows?|units?|blocks?|chunks?|entr(?:y|ies)|records?)\b", re.I)
R05 = {"a": re.compile(r"\bbook (?:plan|guidance)\b|\bthe (?:book |strategy )?plan (?:records|places|keeps|lists|directs)\b", re.I),
       "b": re.compile(r"\bend review\b|\bFable\b|\bfrontier question\b|\bpending ruling\b", re.I),
       "c": re.compile(r"\bgenerator\b", re.I)}
R05D = re.compile(r"\b[a-z]+(?:_[a-z0-9]+)+\b")
RCOR = re.compile(r"\bcor_[a-z0-9_]+\b")
R06 = re.compile(r"\b(?:informs?|does not decide|decides nothing|never decides|not deciding|does not split)\b[^.;]{0,80}?[\(\[]MEASURED[\)\]]", re.I)
TAG07 = r"[\[\(](?:MEASURED|EXTRACTED|TRANSCRIBED|REPORTED|INFERRED|ASSUMED|UNAVAILABLE)\b[^\]\)]*[\]\)]"
R07 = re.compile(r"\(rp:John\.\d+\.\d+\);\s*SBLGNT reads\b[^()]{1,200}?\(sbl:John\.\d+\.\d+\)(?!\s*(?:" + TAG07 + r"\s*)?(?:[.;:]|$))")
R08 = {"e": re.compile(r"\b[A-Z][A-Z0-9]*(?:_[A-Z0-9]+)+\b"),
       "f": re.compile(r"\b[A-Z]{4,}\b"),
       "g": re.compile(r"\bC\d{1,2}\b"),
       "h": re.compile(r"\bno-onset list\b", re.I)}
R08F_EXCLUDE = frozenset(("MEASURED", "EXTRACTED", "TRANSCRIBED", "REPORTED", "INFERRED", "ASSUMED", "UNAVAILABLE", "SBLGNT"))
NEW_IDS = ("CWO-JOHN-04", "CWO-JOHN-05a", "CWO-JOHN-05b", "CWO-JOHN-05c", "CWO-JOHN-05d", "CWO-JOHN-05cor",
           "CWO-JOHN-06", "CWO-JOHN-07", "CWO-JOHN-08e", "CWO-JOHN-08f", "CWO-JOHN-08g", "CWO-JOHN-08h")


def sentences(s):
    mask = bytearray(len(s))
    for m in PROTECT.finditer(s):
        for i in range(m.start(), m.end()):
            mask[i] = 1
    out, start = [], 0
    for i, ch in enumerate(s):
        if ch in ".;" and not mask[i]:
            out.append(s[start:i + 1])
            start = i + 1
    out.append(s[start:])
    return [x for x in out if x.strip()]


def cwo01(s):
    return bool(re.search(r"\b(?:pilcrows?|paragraph marks?|signs?|chapter divisions?|verse divisions?)\b(?:(?![.;]).){0,60}?\b(?:opens?|opening|marks?|sets?|begins?|closes?|decides?|decided|drives?|divides?|tipped|tips|settles?)\b", s, re.I) and not re.search(r"\binform(?:s|ed|ing)?\b|\bdecides nothing\b|\bdoes not decide\b|\bnever decides\b|\bnot deciding\b|\bnot weighed\b|\brather than the driver\b", s, re.I))


def cwo02(s):
    return bool(re.search(r"MEASURED", s) and not re.search(r"pilcrow|\bsign\b|SBLGNT reads|offset|\d+ (?:verses|times|of)\b|census|byte|differ|absent|count", s, re.I))


def cwo03(leaf):
    return bool(re.search(r"\binventor(?:y|ies)\b|\bstaged (?:mark|device)\b|\bpmarks\w*\b|§\s*\d|\bstrategy\b|\b(?:next|previous|preceding|following) row\b|\bcensus\b|\bas [A-Z]\d{1,2} (?:asks|requires|says)\b", leaf, re.I))


def ctx(text, m):
    return text[max(0, m.start() - 100):m.end() + 100]


def scan_new(r, sink):
    """TF-5: CWO-JOHN-04/05/06 hits for one row, appended to sink[id]; returns (leaves, prose4_strings, sentences)."""
    did, part = r.get("decision_id"), r.get("writer_part")
    leaves = [(fld, r.get(fld)) for fld in C03_STR if isinstance(r.get(fld), str)]
    leaves += [("%s[%d]" % (fld, i), v) for fld in C03_LIST for i, v in enumerate(r.get(fld) or []) if isinstance(v, str)]
    for fld, v in leaves:
        for cid, rx in (("CWO-JOHN-04", R04), ("CWO-JOHN-05a", R05["a"]), ("CWO-JOHN-05b", R05["b"]),
                        ("CWO-JOHN-05c", R05["c"]), ("CWO-JOHN-05cor", RCOR)):
            for m in rx.finditer(v):
                sink[cid].append({"part": part, "row": did, "field": fld, "match": m.group(0), "context": ctx(v, m)})
    nsent = 0
    prose = [(fld, r.get(fld)) for fld in PROSE4 if isinstance(r.get(fld), str)]
    for fld, v in prose:
        for m in R05D.finditer(v):
            if m.group(0) not in UNIT_TYPES:
                sink["CWO-JOHN-05d"].append({"part": part, "row": did, "field": fld, "match": m.group(0),
                                             "context": ctx(v, m)})
        for m in R07.finditer(v):
            sink["CWO-JOHN-07"].append({"part": part, "row": did, "field": fld, "match": m.group(0),
                                        "context": ctx(v, m)})
        for arm, rx in R08.items():
            for m in rx.finditer(v):
                if arm == "f" and m.group(0) in R08F_EXCLUDE:
                    continue
                sink["CWO-JOHN-08" + arm].append({"part": part, "row": did, "field": fld, "match": m.group(0),
                                                  "context": ctx(v, m)})
        for snt in sentences(v):
            nsent += 1
            for m in R06.finditer(snt):
                sink["CWO-JOHN-06"].append({"part": part, "row": did, "field": fld, "match": m.group(0),
                                            "text": snt.strip()})
    return len(leaves), len(prose), nsent


def selftest():
    def row(**k):
        return dict({"decision_id": "T-000", "writer_part": "WT"}, **k)

    def ids(r):
        sink = {c: [] for c in NEW_IDS}
        scan_new(r, sink)
        return sorted(c for c, v in sink.items() if v)
    cases = [
        # ruled positives
        ("positive", "as recorded with the previous unit", row(boundary_rationale="the seam stands as recorded with the previous unit."), ["CWO-JOHN-04"]),
        ("positive", "(REPORTED, book plan)", row(device_notes="a frontier seam (REPORTED, book plan)."), ["CWO-JOHN-05a"]),
        ("positive", "MEASURED by the generator", row(device_notes="the onset count is MEASURED by the generator."), ["CWO-JOHN-05c"]),
        ("positive", "hora_any", row(boundary_rationale="the hora_any signal stands at 4:6."), ["CWO-JOHN-05d"]),
        ("positive", "cor_idou in a signals element", row(observed_substrate_signals=["cor_idou"]), ["CWO-JOHN-05cor"]),
        ("positive", "cor_idou in prose", row(boundary_rationale="the cor_idou key fires at 19:5."), ["CWO-JOHN-05cor", "CWO-JOHN-05d"]),
        ("positive", "recorded and does not decide (MEASURED)", row(device_notes="the pilcrow at 9:13 is recorded and does not decide (MEASURED)."), ["CWO-JOHN-06"]),
        # arm b, which the ruling names
        ("positive", "Frontier question for Fable", row(device_notes="Frontier question for Fable: the 14:31 aporia."), ["CWO-JOHN-05b"]),
        ("positive", "end review", row(strongest_rejected_alternative="held for the end review."), ["CWO-JOHN-05b"]),
        # ruled negatives
        ("must hit, classed by hand", "(close seam, opening the following unit)", row(boundary_rationale="5:47 (close seam, opening the following unit)."), ["CWO-JOHN-04"]),
        ("negative", "this row's onset seam", row(boundary_rationale="the pilcrow at 7:10 (this row's onset seam) supports it."), []),
        ("negative", "narrative_scene (unit_type excluded from arm d)", row(literature_type_guess="narrative_scene"), []),
        ("negative", "sliced by script", row(device_notes="the Greek is sliced by script from the witness."), []),
        # field scope and sentence scope
        ("negative", "arm d does not run on a signals element", row(observed_substrate_signals=["wordevent_strict_onset"]), []),
        ("negative", "arm d does not run on a refs label", row(boundary_evidence_refs=["hora_any at John.4.6"]), []),
        ("negative", "06 does not cross a sentence end", row(device_notes="the mark informs only. The count is 12 (MEASURED)."), []),
        ("negative", "06 needs the MEASURED tier", row(device_notes="the mark informs the seam (EXTRACTED)."), []),
        ("negative", "arm d is case-sensitive", row(boundary_rationale="Hora_Any is not a key form."), []),
        # TF-7: CWO-JOHN-07 (S3-02 ruling vectors)
        ("positive", "07 W4-007 form", row(boundary_rationale="(rp:John.7.40); SBLGNT reads ⸂Ἐκ τοῦ ὄχλου οὖν⸃ (sbl:John.7.40) begins the crowd's divided reaction [MEASURED]."), ["CWO-JOHN-07"]),
        ("negative", "07 terminal (sbl) [MEASURED].", row(boundary_rationale="(rp:John.7.43); SBLGNT reads σχίσμα οὖν (sbl:John.7.43) [MEASURED]. Close at 7:44."), []),
        ("negative", "07 W7-015-style stand-alone difference", row(device_notes="At the far-side verse 15:26, SBLGNT reads ⸀Ὅταν ἔλθῃ (sbl:John.15.26), without the particle of RP (MEASURED)."), []),
        ("must hit, classed by hand", "07 tag-then-comma", row(boundary_rationale="(rp:John.8.20); SBLGNT reads ἐν τῷ γαζοφυλακίῳ (sbl:John.8.20) [MEASURED], and the scene closes."), ["CWO-JOHN-07"]),
        # TF-7: CWO-JOHN-08 (S3-03 ruling vectors)
        ("positive", "08e upper-case snake key", row(boundary_rationale="7:1 is listed in TRANSITION_PAIRS."), ["CWO-JOHN-08e"]),
        ("positive", "08f upper-case class word", row(device_notes="a TRANSITION formula opens 7:1."), ["CWO-JOHN-08f"]),
        ("positive", "08f in literature_type_guess", row(literature_type_guess="FESTIVAL notice"), ["CWO-JOHN-08f"]),
        ("positive", "08g plan rule id", row(strongest_rejected_alternative="as rule C1 sets out."), ["CWO-JOHN-08g"]),
        ("positive", "08h plan list", row(boundary_rationale="its festival word is on the calendar no-onset list."), ["CWO-JOHN-08h"]),
        ("negative", "08f skips MEASURED", row(device_notes="the reading stands MEASURED here."), []),
        ("negative", "08f skips EXTRACTED", row(device_notes="the reading stands EXTRACTED here."), []),
        ("negative", "08f skips TRANSCRIBED", row(device_notes="the reading stands TRANSCRIBED here."), []),
        ("negative", "08f skips REPORTED", row(device_notes="the reading stands REPORTED here."), []),
        ("negative", "08f skips INFERRED", row(device_notes="the reading stands INFERRED here."), []),
        ("negative", "08f skips ASSUMED", row(device_notes="the reading stands ASSUMED here."), []),
        ("negative", "08f skips UNAVAILABLE", row(device_notes="the reading stands UNAVAILABLE here."), []),
        ("negative", "08f skips SBLGNT", row(device_notes="the reading stands SBLGNT here."), []),
        ("negative", "08f skips WEB", row(device_notes="the reading stands WEB here."), []),
        ("negative", "08f skips RP", row(device_notes="the reading stands RP here."), []),
        ("negative", "08f skips PA", row(device_notes="the reading stands PA here."), []),
        ("negative", "08 does not run on a signals element", row(observed_substrate_signals=["TRANSITION_PAIRS", "FESTIVAL"]), []),
        ("negative", "08 does not run on a refs label", row(boundary_evidence_refs=["TRANSITION_PAIRS at John.7.1"]), []),
    ]
    results = []
    for kind, name, r, want in cases:
        got = ids(r)
        results.append({"kind": kind, "vector": name, "want": want, "got": got, "ok": got == want})
    failed = [x["vector"] for x in results if not x["ok"]]
    print(json.dumps({"selftest": "cwo_sweep_john TF-5+TF-7", "vectors": len(results), "failed": failed, "results": results,
                      "verdict": "GREEN" if not failed else "RED"}, ensure_ascii=False, indent=1))
    return 0 if not failed else 1


def main():
    if "--selftest" in sys.argv[1:]:
        raise SystemExit(selftest())
    rep = {"inputs": [], "rows_scanned": 0, "sentences_scanned": 0, "leaves_scanned_03": 0,
           "CWO-JOHN-01": [], "CWO-JOHN-02": [], "CWO-JOHN-03": []}
    new = {c: [] for c in NEW_IDS}
    nscan = {"leaves_04_05abc_cor": 0, "prose4_fields_05d": 0, "sentences_06": 0}
    args, out = sys.argv[1:], None
    if "--out" in args:  # added 2026-12-08 for campaign/_cwo_parity.py and the hand-record generator
        i = args.index("--out")
        out, args = args[i + 1], args[:i] + args[i + 2:]
    for f in args:
        b = Path(f).read_bytes()
        rep["inputs"].append({"path": f, "sha256": hashlib.sha256(b).hexdigest()})
        for line in b.decode("utf-8").splitlines():
            if not line.strip():
                continue
            r = json.loads(line)
            rep["rows_scanned"] += 1
            did, part = r["decision_id"], r.get("writer_part")
            for fld in PROSE:
                for s in sentences(r.get(fld) or ""):
                    rep["sentences_scanned"] += 1
                    for cid, fn in (("CWO-JOHN-01", cwo01), ("CWO-JOHN-02", cwo02)):
                        if fn(s):
                            rep[cid].append({"part": part, "row": did, "field": fld, "text": s.strip()})
            leaves = [(fld, r.get(fld)) for fld in C03_STR if isinstance(r.get(fld), str)]
            leaves += [("%s[%d]" % (fld, i), v) for fld in C03_LIST for i, v in enumerate(r.get(fld) or [])
                       if isinstance(v, str)]
            for fld, v in leaves:
                rep["leaves_scanned_03"] += 1
                if cwo03(v):
                    rep["CWO-JOHN-03"].append({"part": part, "row": did, "field": fld, "text": v})
            for k, n in zip(nscan, scan_new(r, new)):
                nscan[k] += n
    for cid in ("CWO-JOHN-01", "CWO-JOHN-02", "CWO-JOHN-03"):
        per = {}
        for h in rep[cid]:
            per[h["part"]] = per.get(h["part"], 0) + 1
        rep[cid + "_per_part"] = dict(sorted(per.items()))
    rep["tf5_scanned"] = nscan
    for cid in NEW_IDS:
        per = {}
        for h in new[cid]:
            per[h["part"]] = per.get(h["part"], 0) + 1
        rep[cid] = new[cid]
        rep[cid + "_per_part"] = dict(sorted(per.items()))
        rep[cid + "_rows"] = len({h["row"] for h in new[cid]})
    text = json.dumps(rep, ensure_ascii=False, indent=1)
    if out:
        Path(out).write_bytes((text + "\n").encode("utf-8"))
    else:
        print(text)


if __name__ == "__main__":
    main()
