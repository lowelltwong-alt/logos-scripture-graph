#!/usr/bin/env python3
"""T1310: measure M8's original-language grounding from the repository (read-only).

Writes docs/audits/T1310/coverage.v1.json. Deterministic: same tree -> same output.
Reads M8 chunk files, M8 review packets, the governed original-language source views,
the Greek crosswalk and alignment pilots. Reads nothing from any M9 folder.

Usage: python docs/audits/T1310/measure_m8_ol_coverage.py [--check]
"""
from __future__ import annotations

import argparse
import glob
import json
import re
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
M8 = ROOT / ".ai/scratch/multi_model_bible_chunking/M8_fable"
VIEWS = ROOT / "data/candidate/original_language_evidence/canonical_source_views"
OUT = Path(__file__).with_name("coverage.v1.json")

CANON = ("Gen Exod Lev Num Deut Josh Judg Ruth 1Sam 2Sam 1Kgs 2Kgs 1Chr 2Chr Ezra Neh Esth Job Ps "
         "Prov Eccl Song Isa Jer Lam Ezek Dan Hos Joel Amos Obad Jonah Mic Nah Hab Zeph Hag Zech Mal "
         "Matt Mark Luke John Acts Rom 1Cor 2Cor Gal Eph Phil Col 1Thess 2Thess 1Tim 2Tim Titus Phlm "
         "Heb Jas 1Pet 2Pet 1John 2John 3John Jude Rev").split()
NT = set(CANON[39:])
OL_REF = re.compile(r"\b(oshb|wlc|uxlc|rp|sbl|sblgnt|ugnt|cntr|mt):", re.I)
OL_CHARS = re.compile("[֐-׿Ͱ-Ͽἀ-῿]")
WHOLE_VERSE_SPAN = re.compile(r"[1-3]?[A-Za-z]+\.\d+\.\d+-[1-3]?[A-Za-z]+\.\d+\.\d+")
OL_SPAN_KEYS = ("ol_span", "source_language_span", "original_language_span", "mt_span", "greek_span",
                "hebrew_span", "source_span", "token_span")


def chunks() -> dict:
    books, total = {}, Counter()
    for b in CANON:
        f = M8 / "book_chunks" / b / "chunks.jsonl"
        if not f.exists():
            books[b] = {"status": "no_chunks_on_this_branch"}
            continue
        rows = [json.loads(line) for line in f.read_text(encoding="utf-8").splitlines() if line.strip()]
        c = Counter(n=len(rows))
        for r in rows:
            blob = json.dumps(r, ensure_ascii=False)
            ref = bool(OL_REF.search(blob))
            txt = bool(OL_CHARS.search(blob))
            c["ol_ref_or_text"] += ref or txt
            c["ol_text_quoted"] += txt
            t = r.get("strong_or_hebrew_tags_used")
            c["morph_or_tag_layer_flag"] += bool(t is True or (isinstance(t, list) and t))
            c["explicit_ol_span_field"] += any(k in r for k in OL_SPAN_KEYS)
            c["sub_verse_span"] += not WHOLE_VERSE_SPAN.fullmatch(r["span"])
            c["continuation_flag"] += bool(r.get("continuation"))
            c["rejected_alternative_present"] += bool(str(r.get("strongest_rejected_alternative", "")).strip())
        books[b] = dict(c)
        total.update(c)
        total["books"] += 1
    return {"per_book": books, "total": dict(total)}


def old_ladder_reviews() -> dict:
    out, tot = {}, Counter()
    for f in sorted(glob.glob(str(M8 / "reviews/*/review_packets.jsonl"))):
        b = Path(f).parent.name
        rows = [json.loads(line) for line in open(f, encoding="utf-8") if line.strip()]
        ol = sum(any(p.get("role") == "original_language_primary" for p in r["primary_reviews"]) for r in rows)
        ch = sum(any(p.get("role") == "original_language_primary" and p.get("verdict") == "challenge"
                     for p in r["primary_reviews"]) for r in rows)
        out[b] = {"packets": len(rows), "ol_primary_reviewed": ol, "ol_primary_challenged": ch}
        tot.update(packets=len(rows), ol_primary_reviewed=ol, ol_primary_challenged=ch)
    return {"per_book": out, "total": dict(tot),
            "scope_note": "Only books whose review packets live under M8_fable/reviews/. Books reviewed under "
                          "sp_durable/ or the lean process keep other record shapes and are not counted here."}


def source_views() -> dict:
    out = {}
    for d in sorted(VIEWS.iterdir()):
        files = sorted(p.name for p in (d / "files").iterdir())
        out[d.name] = {"files": len(files)}
    w = m = ar = qere = verses = 0
    for f in sorted((VIEWS / "openscriptures_oshb/files").glob("*.xml")):
        s = f.read_text(encoding="utf-8")
        w += len(re.findall(r"<w[ >]", s))
        m += len(re.findall(r'<w[^>]*morph="', s))
        ar += len(re.findall(r'morph="A', s))
        qere += s.count("x-qere")
        verses += len(re.findall(r"<verse ", s))
    out["openscriptures_oshb"].update(words=w, words_with_morph=m, aramaic_morph_words=ar,
                                      qere_markers=qere, verses=verses)
    return out


def greek_crosswalk() -> dict:
    f = M8 / "greek_substrate/derived/crosswalk.v1.json"
    if not f.exists():
        return {"status": "absent"}
    d = json.loads(f.read_text(encoding="utf-8"))
    keys = list(d)[:12]
    return {"present": True, "top_level_keys": keys}


def alignment_records() -> dict:
    out = {}
    for f in sorted(glob.glob(str(ROOT / "data/**/alignment_records.jsonl"), recursive=True)):
        n = sum(1 for line in open(f, encoding="utf-8") if line.strip())
        out[str(Path(f).relative_to(ROOT))] = n
    return out


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--check", action="store_true", help="fail if coverage.v1.json is stale")
    a = ap.parse_args()
    data = {"schema": "t1310_m8_ol_coverage.v1", "non_authorizing": True,
            "chunks": chunks(), "old_ladder_reviews": old_ladder_reviews(),
            "source_views": source_views(), "greek_crosswalk": greek_crosswalk(),
            "alignment_records": alignment_records()}
    text = json.dumps(data, ensure_ascii=False, indent=1, sort_keys=True) + "\n"
    if a.check:
        ok = OUT.exists() and OUT.read_text(encoding="utf-8") == text
        print(json.dumps({"status": "GREEN" if ok else "RED", "file": str(OUT.relative_to(ROOT))}))
        return 0 if ok else 1
    OUT.write_text(text, encoding="utf-8", newline="\n")
    t = data["chunks"]["total"]
    print(json.dumps({"status": "GREEN", "books": t["books"], "chunks": t["n"]}))
    return 0


if __name__ == "__main__":
    sys.exit(main())
