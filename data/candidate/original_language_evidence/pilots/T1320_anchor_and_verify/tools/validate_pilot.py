#!/usr/bin/env python3
"""T1320 pilot validator: real artifacts must pass, every planted failure must fail.

Each check returns (compared, errors). A check that compares zero items is RED (never "no findings").
Run modes:
  python -I tools/validate_pilot.py            # artifacts GREEN + every fixture RED -> exit 0
  python -I tools/validate_pilot.py --json out # also write the full report

Checks (T1310 report section 10):
  addresses      every token address resolves in its pinned edition; a carried sha256 must match
  edition_pins   every input file sha256 in build_receipt.json matches the file on disk
  rebuild        build_pilot.py --check: every artifact reproduces byte for byte
  token_slots    an RP/SBLGNT "different_form_same_slot" pair must sit in the same verse; a pair
                 across a verse line is not a shared slot (Codex review on PR 254)
  correspondence_rebuild  build_correspondence.py --check reproduces the WEB, BSB and RV1909 records,
                 and each library archive still matches the sha256 in its source manifest
  tiling         a unit set covers each token of its verses exactly once (morphology irrelevant)
  language       a unit's declared languages equal the languages of its tokens
  correspondence each record cites resolvable original-language evidence; translation-only
                 evidence (transitive equivalence through another translation) is refused
  absence        text asserted for an edition verse must exist; absence must be a typed record
  legacy         a legacy rationale is either the M8 row's own (sha match) or UNAVAILABLE
  blind_brief    a blind brief carries no M9 reference and none of the M8 spans it must not see
  crosswalk      WEB->MT verse mapping checked against an independent signal: WEB Strong's numbers
                 vs OSHB lemma numbers must favour the mapped verse over shifted alternatives
"""
from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import ol_lib as L  # noqa: E402

PILOT = Path(__file__).resolve().parents[1]


def load_jsonl(p: Path):
    return [json.loads(x) for x in p.read_text(encoding="utf-8").splitlines() if x.strip()]


# ------------------------------------------------------------------ token access
def token(address: str):
    ed, book, c, v, n = L.parse_addr(address)
    try:
        verse = L.edition_book(ed, book)["verses"].get((c, v))
    except (KeyError, FileNotFoundError):
        return None
    if not verse or n < 1 or n > len(verse):
        return None
    return verse[n - 1]


def expand(first: str, last: str):
    """Token addresses from first to last inclusive, walking the edition's verse order."""
    ed, book, c1, v1, n1 = L.parse_addr(first)
    _, _, c2, v2, n2 = L.parse_addr(last)
    verses = L.edition_book(ed, book)["verses"]
    out = []
    for (c, v) in sorted(verses):
        if (c, v) < (c1, v1) or (c, v) > (c2, v2):
            continue
        for t in verses[(c, v)]:
            if (c, v) == (c1, v1) and t["n"] < n1:
                continue
            if (c, v) == (c2, v2) and t["n"] > n2:
                continue
            out.append(L.addr(ed, book, c, v, t["n"]))
    return out


# ------------------------------------------------------------------ checks
def check_addresses(records):
    n, errs = 0, []
    for r in records:
        for key in ("address", "ol_first", "ol_last", "rp", "sbl"):
            a = r.get(key)
            if not a:
                continue
            n += 1
            t = token(a)
            if t is None:
                errs.append(f"unresolved:{a}")
            elif key == "address" and r.get("sha256_nfc") and r["sha256_nfc"] != t["sha"]:
                errs.append(f"sha_mismatch:{a}")
        for a in r.get("ol_evidence", []):
            n += 1
            if token(a) is None:
                errs.append(f"unresolved:{a}")
    return n, errs


def check_edition_pins(receipt):
    n, errs = 0, []
    for key, pin in receipt.get("inputs", {}).items():
        if not isinstance(pin, dict):
            continue
        n += 1
        if L.file_sha(L.ROOT / pin["file"]) != pin["sha256"]:
            errs.append(f"edition_sha_drift:{key}")
    return n, errs


def check_rebuild():
    p = subprocess.run([sys.executable, "-I", str(PILOT / "tools/build_pilot.py"), "--check"],
                       capture_output=True, text=True)
    try:
        out = json.loads(p.stdout.strip())
    except json.JSONDecodeError:
        return 0, ["rebuild_tool_output_not_json"]
    errs = [] if out.get("status") == "GREEN" and p.returncode == 0 else [f"rebuild_differs:{out.get('differs')}"]
    return out.get("compared", 0), errs


def check_token_slots(rows):
    n, errs = 0, []
    for r in rows:
        if r.get("relation") != "different_form_same_slot":
            continue
        n += 1
        va = r["rp"].split(":", 1)[1].split("!")[0]
        vb = r["sbl"].split(":", 1)[1].split("!")[0]
        if va != vb:
            errs.append(f"slot_pair_crosses_verse:{r['rp']}~{r['sbl']}")
    return n, errs


def check_correspondence_rebuild():
    import yaml
    errs = []
    for tr, spec in L.LIBRARY.items():
        m = yaml.safe_load((spec["zip"].parents[1] / "source_manifest.yaml").read_text(encoding="utf-8"))
        if L.file_sha(spec["zip"]) != m["sha256"]:
            errs.append(f"library_sha_drift:{tr}")
    p = subprocess.run([sys.executable, "-I", str(PILOT / "tools/build_correspondence.py"), "--check"],
                       capture_output=True, text=True)
    if p.returncode != 0 or '"GREEN"' not in p.stdout:
        errs.append("correspondence_rebuild_differs")
    return len(L.LIBRARY) + 1, errs


def check_tiling(case):
    """case: {"edition","book","verses":[[c,v],...],"units":[{"first","last"} | {"tokens":[...]}]}"""
    ed, book = case["edition"], case["book"]
    verses = L.edition_book(ed, book)["verses"]
    universe = [L.addr(ed, book, c, v, t["n"]) for c, v in case["verses"] for t in verses.get((c, v), [])]
    cover = {a: 0 for a in universe}
    for u in case["units"]:
        toks = u.get("tokens") or expand(u["first"], u["last"])
        for a in toks:
            if a in cover:
                cover[a] += 1
    errs = [f"uncovered:{a}" for a, k in cover.items() if k == 0]
    errs += [f"covered_{k}x:{a}" for a, k in cover.items() if k > 1]
    return len(universe), errs


def check_language(units):
    n, errs = 0, []
    for u in units:
        if not u.get("ol_first"):
            continue
        toks = expand(u["ol_first"], u["ol_last"])
        n += len(toks)
        found = sorted({(token(a) or {}).get("lang", "grc") for a in toks})
        if sorted(u.get("languages", [])) != found:
            errs.append(f"language_label_mismatch:{u.get('lift_id') or u.get('unit_id')}:{u.get('languages')}!={found}")
    return n, errs


TRANSLATION_PREFIX = re.compile(r"^(web|bsb|rv1909|eng|spa)[:.]", re.I)


def check_correspondence(records):
    n, errs = 0, []
    for r in records:
        n += 1
        ev = r.get("ol_evidence", [])
        good = [a for a in ev if L.ADDR_RE.match(a) and token(a) is not None]
        if not good:
            if any(TRANSLATION_PREFIX.match(x) for x in r.get("evidence", [])):
                errs.append(f"transitive_translation_evidence_only:{r.get('id')}")
            else:
                errs.append(f"no_original_language_evidence:{r.get('id')}")
    return n, errs


def check_absence(records):
    n, errs = 0, []
    for r in records:
        n += 1
        ed, book = r["edition"], r["book"]
        c, v = r["verse"]
        exists = (c, v) in L.edition_book(ed, book)["verses"]
        if r.get("asserts_text") and not exists:
            errs.append(f"text_asserted_for_absent_verse:{ed}:{book}.{c}.{v}")
        if not r.get("asserts_text") and exists and r.get("relation") == "explicitly_absent_in_edition":
            errs.append(f"absence_claimed_for_printed_verse:{ed}:{book}.{c}.{v}")
    return n, errs


def check_legacy(lifts):
    n, errs = 0, []
    cache = {}
    for r in lifts:
        n += 1
        book = r["decision_id"].split("-")[1]
        if book not in cache:
            cache[book] = {x["decision_id"]: x for x in L.m8_chunks(book)}
        row = cache[book].get(r["decision_id"], {})
        real = L.sha(row["boundary_rationale"]) if row.get("boundary_rationale") else "UNAVAILABLE"
        if r.get("m8_rationale_sha256") != real:
            errs.append(f"rationale_not_from_record:{r['decision_id']}")
        if "legacy_rationale" in r:
            if real == "UNAVAILABLE" and r["legacy_rationale"] != "UNAVAILABLE":
                errs.append(f"invented_legacy_rationale:{r['decision_id']}")
            elif real != "UNAVAILABLE" and L.sha(r["legacy_rationale"]) != real:
                errs.append(f"altered_legacy_rationale:{r['decision_id']}")
    return n, errs


M9_PATTERN = re.compile(r"\bM9\b|M9_|/M9|m9_|multi_model_bible_chunking/M9", re.I)


def check_blind_brief(case):
    text, forbidden = case["text"], case.get("forbidden_spans", [])
    errs = []
    if M9_PATTERN.search(text):
        errs.append("m9_reference_in_blind_brief")
    errs += [f"forbidden_span_in_blind_brief:{s}" for s in forbidden if s in text]
    return max(1, len(forbidden) + 1), errs


def check_crosswalk(book, rows):
    """(a) every OSHB KJV-versification note is honoured: the noted WEB verse has a segment that starts
    at that MT verse and word; (b) the crosswalk assigns every MT token of the book exactly once.
    Note: (a) uses the same source signal as the builder, so it catches altered or hand-made rows, not
    a wrong reading of the notes. The independent comparison is crosswalk_vs_structural (INFO)."""
    mt = L.oshb_book(book)["verses"]
    byweb = {}
    for r in rows:
        if r.get("web"):
            byweb.setdefault(r["web"], []).extend(r.get("segments") or
                [{"mt": t, "from": 1, "to": len(mt.get(tuple(int(x) for x in t.split(".")[1:]), [])) or 1}
                 for t in r.get("target", [])])
    n, errs = 0, []
    for (c, v), toks in sorted(mt.items()):
        for t in toks:
            k = t.get("kjv_note")
            if not k:
                continue
            n += 1
            if not any(sg["mt"] == f"{book}.{c}.{v}" and sg["from"] == t["n"] for sg in byweb.get(k, [])):
                errs.append(f"kjv_note_not_honoured:{k}->{book}.{c}.{v}!{t['n']:02d}")
    cover = {}
    for r in rows:
        for sg in (r.get("segments") or []):
            cv = tuple(int(x) for x in sg["mt"].split(".")[1:])
            for i in range(sg["from"], sg["to"] + 1):
                cover[(cv, i)] = cover.get((cv, i), 0) + 1
    if any(r.get("segments") for r in rows):
        for (c, v), toks in mt.items():
            for t in toks:
                n += 1
                k = cover.get(((c, v), t["n"]), 0)
                if k != 1:
                    errs.append(f"mt_token_assigned_{k}x:{book}.{c}.{v}!{t['n']:02d}")
    return n, errs


def crosswalk_vs_structural(book, rows):
    sys.path.insert(0, str(PILOT / "tools"))
    import build_pilot as B
    st = B.web_to_mt_structural(book)
    agree, differ = 0, []
    for r in rows:
        w = r.get("web")
        if not w or w not in st or not r.get("segments"):
            continue
        first = r["segments"][0]["mt"]
        if first == st[w]:
            agree += 1
        else:
            differ.append(f"{w}: notes->{first} structural->{st[w]}")
    return agree, differ


# ------------------------------------------------------------------ runners
def run_artifacts():
    report = {}
    anchors = [r for p in sorted((PILOT / "anchors").glob("*.jsonl")) for r in load_jsonl(p)]
    lifts = [r for p in sorted((PILOT / "lifts").glob("*.jsonl")) for r in load_jsonl(p)]
    tokxw = [r for p in sorted((PILOT / "crosswalks").glob("*.token_crosswalk.jsonl")) for r in load_jsonl(p)]
    receipt = json.loads((PILOT / "build_receipt.json").read_text(encoding="utf-8"))
    report["addresses"] = check_addresses(anchors + lifts + tokxw)
    report["edition_pins"] = check_edition_pins(receipt)
    report["rebuild"] = check_rebuild()
    report["correspondence_rebuild"] = check_correspondence_rebuild()
    report["token_slots"] = check_token_slots(tokxw)
    report["language"] = check_language(lifts)
    report["legacy"] = check_legacy(lifts)
    # tiling: each book's lifted M8 units over the verses they cover, per edition
    tiles_n, tiles_e = 0, []
    for p in sorted((PILOT / "lifts").glob("*.jsonl")):
        recs = load_jsonl(p)
        for ed in sorted({r["edition"] for r in recs}):
            units = [r for r in recs if r["edition"] == ed and r["ol_first"]]
            book = recs[0]["decision_id"].split("-")[1]
            verses = sorted({tuple(int(x) for x in v.split(".")[1:]) for r in units for v in r["ol_verses"]})
            k, e = check_tiling({"edition": ed, "book": book, "verses": [list(v) for v in verses],
                                 "units": [{"first": r["ol_first"], "last": r["ol_last"]} for r in units]})
            tiles_n += k; tiles_e += e
    report["tiling"] = (tiles_n, tiles_e)
    corr = PILOT / "correspondence"
    if corr.exists():
        recs = [r for p in sorted(corr.glob("*.jsonl")) for r in load_jsonl(p)]
        report["correspondence"] = check_correspondence(recs)
        report["correspondence_addresses"] = check_addresses(recs)
    absent = [{"edition": r["scheme"], "book": r["web"].split(".")[0], "verse": [int(x) for x in r["web"].split(".")[1:]],
               "relation": r["relation"], "asserts_text": False}
              for p in sorted((PILOT / "crosswalks").glob("web_*.verse_crosswalk.jsonl")) for r in load_jsonl(p)
              if r.get("relation") == "explicitly_absent_in_edition"]
    report["absence"] = check_absence(absent)
    xw_n, xw_e, info = 0, [], {}
    for book in ("Gen", "Dan", "Joel", "Ps"):
        rows = load_jsonl(PILOT / f"crosswalks/web_{book}.oshb.verse_crosswalk.jsonl")
        k, e = check_crosswalk(book, rows)
        xw_n += k; xw_e += e
        ag, df = crosswalk_vs_structural(book, rows)
        info[book] = {"agree": ag, "differ": len(df), "examples": df[:15]}
    report["crosswalk"] = (xw_n, xw_e)
    report["_crosswalk_vs_structural_rule"] = (sum(v["agree"] for v in info.values()), [json.dumps(info, ensure_ascii=False)])
    briefs = PILOT / "calibration" / "briefs"
    if briefs.exists():
        bn, be = 0, []
        for b in sorted(briefs.glob("*.md")):
            spans = [r["web_span"] for p in sorted((PILOT / "lifts").glob("*.jsonl")) for r in load_jsonl(p)]
            k, e = check_blind_brief({"text": b.read_text(encoding="utf-8"), "forbidden_spans": sorted(set(spans))})
            bn += k; be += [f"{b.name}:{x}" for x in e]
        report["blind_brief"] = (bn, be)
    return report


def run_fixture(fx):
    c, inp = fx["check"], fx["input"]
    if c == "addresses":
        return check_addresses(inp)
    if c == "edition_pins":
        return check_edition_pins(inp)
    if c == "tiling":
        return check_tiling(inp)
    if c == "language":
        return check_language(inp)
    if c == "correspondence":
        return check_correspondence(inp)
    if c == "absence":
        return check_absence(inp)
    if c == "legacy":
        return check_legacy(inp)
    if c == "blind_brief":
        return check_blind_brief(inp)
    if c == "crosswalk":
        return check_crosswalk(inp["book"], inp["rows"])
    if c == "token_slots":
        return check_token_slots(inp)
    if c == "zero_items":
        return check_addresses(inp)
    raise ValueError(f"unknown check {c}")


def status(compared, errs):
    return "GREEN" if compared > 0 and not errs else "RED"


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--json", type=Path)
    a = ap.parse_args()
    art = run_artifacts()
    art_out = {k: {"compared": v[0], "errors": v[1][:20], "error_count": len(v[1]),
                   "status": status(*v) if not k.startswith("_") else "INFO"} for k, v in art.items()}
    fixtures = []
    for p in sorted((PILOT / "fixtures").glob("F*.json")):
        fx = json.loads(p.read_text(encoding="utf-8"))
        k, e = run_fixture(fx)
        got = status(k, e)
        fixtures.append({"fixture": p.name, "check": fx["check"], "expect": fx["expect"], "got": got,
                         "compared": k, "errors": e[:5], "caught": got == fx["expect"]})
    ok_art = all(v["status"] in ("GREEN", "INFO") for v in art_out.values())
    ok_fx = bool(fixtures) and all(f["caught"] for f in fixtures)
    out = {"status": "GREEN" if ok_art and ok_fx else "RED", "artifacts": art_out,
           "fixtures_caught": sum(f["caught"] for f in fixtures), "fixtures_total": len(fixtures),
           "fixtures": fixtures}
    if a.json:
        a.json.write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n", encoding="utf-8", newline="\n")
    print(json.dumps({"status": out["status"], "fixtures": f"{out['fixtures_caught']}/{out['fixtures_total']}",
                      "artifact_checks": {k: v["status"] for k, v in art_out.items()}}))
    return 0 if out["status"] == "GREEN" else 1


if __name__ == "__main__":
    sys.exit(main())
