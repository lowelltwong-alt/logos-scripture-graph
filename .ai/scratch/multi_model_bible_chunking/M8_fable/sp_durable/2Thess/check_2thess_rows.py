#!/usr/bin/env python3
"""2 Thessalonians row form + Greek quote-fidelity check (T742, lean step 3). Read-only on the witnesses.

Checks every row of a rows.jsonl:
  F1 required fields present and typed (see REQUIRED).
  F2 tier words: boundary_rationale and strongest_rejected_alternative each carry at least one of
     MEASURED / EXTRACTED / INFERRED / ASSUMED / REPORTED / UNAVAILABLE.
  Q1 Greek quote fidelity: every run of Greek text (two or more Greek words, or one word of 4+ letters) in any
     string field must occur byte-for-byte (after NFC) in the witness verse(s) of the nearest preceding
     `rp:2Thess.C.V[-2Thess.C.V]` or `sbl:2Thess.C.V[-...]` token in the same string; with no preceding token, anywhere in
     the RP book. A quote that does not collate is a HARD failure.
  R1 every rp:/sbl:/web: reference names a verse that exists in that witness.
Usage: check_rom_rows.py ROWS.jsonl  |  --selftest   (must-fail fixture: an accent-altered quote fails Q1)
"""
import json, re, sys, unicodedata
from pathlib import Path
HERE = Path(__file__).resolve().parent
REQUIRED = {"decision_id": str, "book": str, "span": str, "boundary_rationale": str, "boundary_evidence_refs": list,
            "strongest_rejected_alternative": str, "literature_type_guess": str, "confidence": str,
            "parent_collection": str, "unit_type": str, "device_notes": str}
TIERS = re.compile(r"\b(MEASURED|EXTRACTED|INFERRED|ASSUMED|REPORTED|UNAVAILABLE)\b")
GREEK = re.compile(r"[Ͱ-Ͽἀ-῿][Ͱ-Ͽἀ-῿̀-ͯ’ʼ··,.;:\s]*")
REF = re.compile(r"\b(rp|sbl|web):2Thess\.(\d+)\.(\d+)(?:-2Thess\.(\d+)\.(\d+))?")
nfc = lambda s: unicodedata.normalize("NFC", s)


def load(w):
    d = {}
    for line in (HERE / f"2Thess_{w}.txt").read_text(encoding="utf-8").splitlines():
        ref, _, t = line.partition("\t"); _, c, v = ref.split("."); d[(int(c), int(v))] = nfc(t)
    return d


WIT = {w: load(w) for w in ("rp", "sbl", "web")}


def span_text(w, c1, v1, c2, v2):
    keys = sorted(WIT[w]); a, b = (c1, v1), (c2 or c1, v2 or v1)
    return " ".join(WIT[w][k] for k in keys if a <= k <= b)


def strings(x):
    if isinstance(x, str): yield x
    elif isinstance(x, list):
        for y in x: yield from strings(y)
    elif isinstance(x, dict):
        for y in x.values(): yield from strings(y)


def check(rows):
    errs, quotes = [], 0
    for r in rows:
        rid = r.get("decision_id", "?")
        for k, t in REQUIRED.items():
            if not isinstance(r.get(k), t) or not r.get(k):
                errs.append(f"{rid} F1 missing/empty {k}")
        for k in ("boundary_rationale", "strongest_rejected_alternative"):
            if isinstance(r.get(k), str) and not TIERS.search(r[k]):
                errs.append(f"{rid} F2 no tier word in {k}")
        for s in strings(r):
            s = nfc(s)
            for m in REF.finditer(s):
                w, c1, v1, c2, v2 = m.group(1), int(m.group(2)), int(m.group(3)), m.group(4), m.group(5)
                for key in [(c1, v1)] + ([(int(c2), int(v2))] if c2 else []):
                    if key not in WIT[w] or (w == "web" and not WIT[w][key]):
                        errs.append(f"{rid} R1 {w}:2Thess.{key[0]}.{key[1]} not in witness")
            for m in GREEK.finditer(s):
                run = m.group(0).strip(" ,.;:··")
                letters = sum(ch.isalpha() for ch in run)
                if not run or (len(run.split()) < 2 and letters < 4):
                    continue
                quotes += 1
                prev = [x for x in REF.finditer(s) if x.start() < m.start() and x.group(1) in ("rp", "sbl")]
                if prev:
                    x = prev[-1]
                    hay = span_text(x.group(1), int(x.group(2)), int(x.group(3)),
                                    int(x.group(4)) if x.group(4) else None, int(x.group(5)) if x.group(5) else None)
                    where = x.group(0)
                else:
                    hay, where = " ".join(WIT["rp"].values()) + " " + " ".join(WIT["sbl"].values()), "RP/SBL book"
                if run not in hay:
                    errs.append(f"{rid} Q1 quote not in {where}: {run[:60]}")
    return errs, quotes


def main():
    if sys.argv[1:] == ["--selftest"]:
        good = {"decision_id": "T", "book": "2Thess", "span": "2Thess.1.1-2Thess.1.7", "boundary_rationale": "rp:2Thess.1.1 reads Παῦλος καὶ Σιλουανὸς (EXTRACTED)",
                "boundary_evidence_refs": ["rp:2Thess.1.1"], "strongest_rejected_alternative": "x (INFERRED)", "literature_type_guess": "x",
                "confidence": "medium", "parent_collection": "P", "unit_type": "u", "device_notes": "n"}
        bad = dict(good, boundary_rationale="rp:2Thess.1.1 reads Παυλος καὶ Σιλουανὸς (EXTRACTED)")
        e1, _ = check([good]); e2, _ = check([bad])
        ok = not e1 and any("Q1" in e for e in e2)
        print("selftest", "PASS" if ok else "FAIL", e1, e2); return 0 if ok else 1
    rows = [json.loads(l) for l in open(sys.argv[1], encoding="utf-8") if l.strip()]
    errs, quotes = check(rows)
    for e in errs: print(e)
    print(f"rows={len(rows)} greek_quotes_checked={quotes} errors={len(errs)}")
    return 1 if errs else 0


if __name__ == "__main__":
    sys.exit(main())
