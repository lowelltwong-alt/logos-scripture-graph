#!/usr/bin/env python3
"""Deterministic validation of one John writer part (W1..W9).

A DETERMINISTIC PASS IS NOT SEMANTIC VERIFICATION. This tool proves form, not judgment: whether each boundary is
well-formed, disclosed and byte-true, never whether it is right. It WRITES NOTHING; it prints one JSON object.
Ported 2026-11-09 in shape from 1Cor/writer_lanes/_validate_writer_part_1cor.py (OW-36). Every John fact is read from
John's own files: strategy_plan_John.json (parts, parents, cal_no_onset), john_device_inventory.json
(citation_sweep_constants: the formula pairs), the staged witnesses and pmarks_John.json through john_lib. The 1Cor
slogan, topic-marker, frame, 16:22 and 14:33-36 arms are gone; the arms below implement book_strategy_John.md §10
C1-C9. Where §10 states a convention in words, the predicate below is the orchestrator's ASSUMED reading of it, named
as such per arm.

Checks (problems make the verdict RED; warnings are for the orchestrator's review and never turn it RED):
  SCHEMA   the 23 fields; unit_type in §6's closed 9; confidence in the closed 4; non_authorizing true; book "John",
           model_id "M8_fable", review_status "pending", writer_part and language "G" fixed; decision_id "<part>-NNN"
           and chunk_index_in_book ascending from 1 in span order (or, with --book-index, contiguous from the index
           the combined file gives the slice's first row, as in 1Cor TF-1)
  TILING   the rows cover the part's WEB range exactly (strategy_plan_John.json parts)
  SEAMS    no row straddles a parent start; parent_collection opens with the id of the parent that holds the row
  REFS     no oshb: or mt: token and no Hebrew character (§8.2: John has no MT face); a bare C:V that is not a John
           verse is a WARNING (it may be another book's ref)
  GREEK    every Greek run of two or more Greek letters (john_lib.GREEK_RUN) stands byte-exact in John_rp.txt or
           John_sbl.txt; one that stands only once SBLGNT's signs and double brackets are removed is a WARNING;
           any other run is a problem (§8.5; E-01). A row carrying Greek carries both attribution lines (§3:
           "Robinson-Pierpont" with "Unlicense", "SBLGNT" with "CC BY 4.0")
  C1  ASSUMED predicate. A verse of TRANSITION, FESTIVAL or DAY_SEQUENCE (device inventory pairs) that is not in
      cal_no_onset and stands as a row's SECOND verse is a problem unless the row names that C:V in
      boundary_rationale, strongest_rejected_alternative or device_notes (a disclosed reading that it is texture,
      not an onset). Such a verse deeper in a row, unnamed, is a warning.
  C2  the words "quotation mark", "quote mark", "inverted comma", "speech mark" or "opening/closing quote" stand in
      no boundary_rationale or boundary_evidence_refs (§8.3, §8.4: WEB quotation marks never drive or corroborate)
  C3  ASSUMED predicate. A row that opens at a DOUBLE_AMEN verse which is not a parent start names "speaker change",
      "narrator clause", "closing formula" or "grade C" in its boundary_rationale
  C4  (a) rows holding 1:18, 5:3, 6:69, 15:26 or 20:31 (the §7 named sites, all in rp_sbl_differences) disclose
      SBLGNT for that verse: an sbl:John.C.V token, or "SBL reads"/"SBLGNT reads" with the C:V named, or a
      byte-exact SBLGNT-only run of that verse. (b) ASSUMED narrowed predicate, ported from 1Cor C5: a Greek run
      byte-exact in the RP of a verse (in the row's span or one either side) listed in rp_sbl_differences, whose
      skeleton does not stand in that verse's SBLGNT skeleton, needs an sbl:John token, "SBL reads"/"SBLGNT reads",
      or a byte-exact SBLGNT-only run of that verse in the same row
  C5  no sbl: token names or spans 5:4; the row holding 5:4 names "5:4", SBLGNT and an absence word (absent,
      absence, lacks, omits, does not print)
  C6  rows of P17 (7:53-8:11) carry unit_type disclosed_pericope and no other row does; each P17 row names
      "7:53-8:11", "SBLGNT", "bracket", "PA.csv" and "contested" (pmarks rp_pa_alternate_note: RP ships an alternate
      PA text; the passage's authenticity is contested; SBLGNT prints it in double brackets); the double brackets
      never stand in boundary_rationale or boundary_evidence_refs (an SBLGNT sign marks a variant site only, §8.3)
  C7  20:30-20:31 and 21:24-21:25 are each exactly one row with unit_type closing_statement, and no other row carries
      closing_statement; the 21:24-21:25 row names the RP-only amen ("amen" and "RP")
  C8  a row opening at a cal_no_onset verse names "independent text signal" in its boundary_rationale
  C9  a Greek run that is not byte-exact and shares 4 consecutive skeleton tokens with the RP or SBLGNT text of the
      row's verses or one verse either side is an unquoted witness run (method record; 1Cor §10 C2) - a problem.
      NARROWER than the method record: every byte-exact run is exempt here, tagged or not
  GRANULARITY one-verse rows other than transition_bridge and closing_statement, and rows above 15 verses, are
           warnings (15 is an ASSUMED review prompt, not a rule)
  HINGES   §7 prompts, warnings only: a row opening at 3:16 or 3:31 without "person shift" and "grade C"; rows at
           5:24 and 5:25 not naming both verses; a row opening at 12:44 without "Fable"; 5:3 and 5:4 in two rows
  E-65     the words Dan, Daniel, Ezek, Ezekiel, 1Cor or Corinthians in a row are a warning

usage: _validate_writer_part_john.py ROWS.jsonl --part W1..W9 [--attempt ATTEMPT_ID] [--book-index [COMBINED.jsonl]]
       [--book-dir SP/John]   (read-only; defaults to this file's grandparent; --book-index alone reads
       John/writer/draft_rows_combined.jsonl)
"""
import argparse
import json
import re
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.stdout.reconfigure(encoding="utf-8")

FIELDS = ["decision_id", "book", "model_id", "chunk_index_in_book", "span", "boundary_rationale",
          "boundary_evidence_refs", "strongest_rejected_alternative", "literature_type_guess", "confidence",
          "strong_or_hebrew_tags_used", "wj_or_red_letter_considered", "frontier_flag_considered",
          "non_authorizing", "review_status", "parent_collection", "unit_type", "writer_part",
          "writer_decision_id", "writer_attempt_id", "observed_substrate_signals", "device_notes", "language"]
UNIT_TYPES = {"prologue", "narrative_scene", "dialogue", "discourse", "prayer", "narrator_comment",
              "transition_bridge", "closing_statement", "disclosed_pericope"}
ONE_VERSE_OK = {"transition_bridge", "closing_statement"}
CONFIDENCE = {"high", "medium", "medium_low", "low"}
PARTS = ["W%d" % i for i in range(1, 10)]
SPAN = re.compile(r"John\.(\d+)\.(\d+)-John\.(\d+)\.(\d+)$")
BARE_CV = re.compile(r"(?<![\w.:])(\d{1,2}):(\d{1,3})(?![\d])")
HEBREW = re.compile(r"[֐-׿יִ-ﭏ]")
FOREIGN_TOK = re.compile(r"\b(oshb|mt):")
E65 = re.compile(r"\b(Dan|Daniel|Ezek|Ezekiel|1Cor|Corinthians)\b")
SBL_TOK = re.compile(r"sbl:John\.\d+\.\d+(?:-(?:John\.)?\d+(?:\.\d+)?)?")
QUOTE_MARK = re.compile(r"quot(?:ation|e)[- ]marks?|inverted[- ]commas?|speech[- ]marks?|(?:opening|closing|open|close)"
                        r" quot(?:e|ation)", re.I)
AMEN_OK = ("speaker change", "narrator clause", "closing formula", "grade c")
ABSENCE = re.compile(r"absent|absence|lacks|omits|does not print", re.I)
C4_SITES = [(1, 18), (5, 3), (6, 69), (15, 26), (20, 31)]
CLOSINGS = [((20, 30), (20, 31)), ((21, 24), (21, 25))]
PA_NEEDS = ("7:53-8:11", "SBLGNT", "bracket", "PA.csv", "contested")
STRIP = " ,.·;·’ʼ"


def cv(s):
    c, v = s.split(":")
    return int(c), int(v)


def strings(x, path=""):
    if isinstance(x, str):
        yield path, x
    elif isinstance(x, list):
        for i, y in enumerate(x):
            yield from strings(y, "%s[%d]" % (path, i))
    elif isinstance(x, dict):
        for k, y in x.items():
            yield from strings(y, "%s.%s" % (path, k) if path else k)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("rows")
    ap.add_argument("--part", required=True, choices=PARTS)
    ap.add_argument("--attempt")
    ap.add_argument("--book-dir", default=str(Path(__file__).resolve().parents[1]))
    ap.add_argument("--book-index", nargs="?", const="")
    a = ap.parse_args()
    BK = Path(a.book_dir).resolve()
    if not (BK / "strategy_plan_John.json").is_file():
        raise SystemExit("ERROR: %s holds no strategy_plan_John.json" % BK)
    if a.book_index == "":
        a.book_index = str(BK / "writer" / "draft_rows_combined.jsonl")
    sys.path.insert(0, str(BK / "tools"))
    import john_lib as J  # noqa: E402

    def greek_letters(s):
        return sum(1 for ch in s if J.is_letter(ch) and ("Ͱ" <= ch <= "Ͽ" or "ἀ" <= ch <= "῿"))

    def grams(text, n=4):
        t = J.skeleton(text).split()
        return {tuple(t[i:i + n]) for i in range(len(t) - n + 1)}

    plan = json.loads((BK / "strategy_plan_John.json").read_text(encoding="utf-8"))
    inv = json.loads((BK / "john_device_inventory.json").read_text(encoding="utf-8"))["citation_sweep_constants"]
    part = next(p for p in plan["parts"] if p["id"] == a.part)
    parents = [(p["id"], cv(p["start"]), cv(p["end"])) for p in plan["parents"]]
    pstarts = {ps for _, ps, _ in parents}
    cal = {cv(x) for x in plan["cal_no_onset"]["verses_web"]}
    formula = {tuple(x) for k in ("TRANSITION_PAIRS", "FESTIVAL_PAIRS", "DAY_SEQUENCE_PAIRS") for x in inv[k]} - cal
    amen = {tuple(x) for x in inv["DOUBLE_AMEN_PAIRS"]}
    last = J.LAST_VERSE
    order = [(c, v) for c in sorted(last) for v in range(1, last[c] + 1)]
    pos = {x: i for i, x in enumerate(order)}
    wit = J.load_witnesses()
    rp, sbl = wit["rp"], wit["sbl"]
    rp_all, sbl_all = "\n".join(rp.values()), "\n".join(sbl.values())
    sbl_unsigned = re.sub("[" + J.SIGLA + J.DOUBLE_BRACKETS + "]", "", sbl_all)
    diff = {tuple(int(n) for n in r.split(".")[1:]) for r in J.load_pmarks()["rp_sbl_differences"]}
    for x in C4_SITES:
        if x not in diff:
            raise SystemExit("ERROR: C4 site %d:%d is not in rp_sbl_differences; the strategy and pmarks disagree" % x)
    if (5, 4) in sbl or J.SBL_ABSENT != frozenset({(5, 4)}):
        raise SystemExit("ERROR: the 5:4 absence did not resolve on the staged witnesses")

    rows = [json.loads(x) for x in Path(a.rows).read_text(encoding="utf-8").splitlines() if x.strip()]
    problems, warnings = [], []
    base = None
    if a.book_index is not None:
        comb = {}
        for x in Path(a.book_index).read_text(encoding="utf-8").splitlines():
            if x.strip():
                c = json.loads(x)
                comb[c.get("decision_id")] = c.get("chunk_index_in_book")
        first = rows[0].get("decision_id") if rows else None
        base = comb.get(first)
        if type(base) is not int:
            problems.append("--book-index: %s gives no integer chunk_index_in_book for the slice's first row %r"
                            % (Path(a.book_index).name, first))
            base = None
    want = order[pos[cv(part["start"])]:pos[cv(part["end"])] + 1]
    wset = set(want)
    seen, spans, starts, holder, row_vs = {}, [], set(), {}, {}
    for n, r in enumerate(rows, 1):
        did = r.get("decision_id")
        missing = [f for f in FIELDS if f not in r]
        extra = [f for f in r if f not in FIELDS]
        if missing:
            problems.append("%s: missing fields %s" % (did, missing))
        if extra:
            problems.append("%s: fields outside the 23 %s" % (did, extra))
        fixed = {"book": "John", "model_id": "M8_fable", "review_status": "pending", "writer_part": a.part,
                 "non_authorizing": True, "decision_id": "%s-%03d" % (a.part, n), "chunk_index_in_book": n,
                 "language": "G"}
        if a.attempt:
            fixed["writer_attempt_id"] = a.attempt
        if a.book_index is not None:
            del fixed["chunk_index_in_book"]
            if base is not None and r.get("chunk_index_in_book") != base + n - 1:
                problems.append("%s: chunk_index_in_book is %r, expected %r (--book-index: contiguous and strictly "
                                "increasing from the combined file's index for the slice's first row)"
                                % (did, r.get("chunk_index_in_book"), base + n - 1))
        for k, v in fixed.items():
            if r.get(k) != v:
                problems.append("%s: %s is %r, expected %r" % (did, k, r.get(k), v))
        ut = r.get("unit_type")
        if ut not in UNIT_TYPES:
            problems.append("%s: unit_type %r is not in the closed 9" % (did, ut))
        if r.get("confidence") not in CONFIDENCE:
            problems.append("%s: confidence %r is not in the closed 4" % (did, r.get("confidence")))
        m = SPAN.match(r.get("span") or "")
        vs = []
        if not m:
            problems.append("%s: unparseable span %r" % (did, r.get("span")))
        else:
            s, e = (int(m.group(1)), int(m.group(2))), (int(m.group(3)), int(m.group(4)))
            if s not in pos or e not in pos or pos[s] > pos[e]:
                problems.append("%s: span %r is not a WEB range" % (did, r["span"]))
            else:
                vs = order[pos[s]:pos[e] + 1]
                spans.append((pos[s], did))
                starts.add(s)
        row_vs[did] = vs
        for x in vs:
            if x in seen:
                problems.append("overlap at %d:%d (%s and %s)" % (x + (seen[x], did)))
            seen[x] = did
            holder[x] = r
        blob = json.dumps(r, ensure_ascii=False)
        low = blob.lower()
        rat = str(r.get("boundary_rationale") or "")
        seam_text = json.dumps([r.get("boundary_rationale"), r.get("boundary_evidence_refs")], ensure_ascii=False)
        named_text = json.dumps([r.get("boundary_rationale"), r.get("strongest_rejected_alternative"),
                                 r.get("device_notes")], ensure_ascii=False)
        row_runs = [q for _, s in strings(r) for q in (x.strip(STRIP) for x in J.GREEK_RUN.findall(s))
                    if greek_letters(q) >= 2]

        def sbl_disclosed(x, need_cv):
            if re.search(r"sbl:John\.%d\.%d\b" % x, blob):
                return True
            if re.search(r"SBL(GNT)? reads", blob) and (not need_cv or "%d:%d" % x in blob):
                return True
            return any(q in sbl.get(x, "") and q not in rp[x] for q in row_runs)

        if QUOTE_MARK.search(seam_text):
            problems.append("%s: boundary_rationale or boundary_evidence_refs cites a quotation mark (C2): %r"
                            % (did, QUOTE_MARK.search(seam_text).group(0)))
        for t in SBL_TOK.finditer(blob):
            if (5, 4) in J.expand_ref_token(t.group(0)):
                problems.append("%s: sbl token %s names or spans 5:4, which SBLGNT does not print (C5)"
                                % (did, t.group(0)))
        if vs:
            home = [pid for pid, ps, pe in parents if pos[ps] <= pos[vs[0]] <= pos[pe]][0]
            for pid, ps, _ in parents:
                if ps != vs[0] and ps in vs:
                    problems.append("%s: straddles the parent seam before %s (%d:%d)" % (did, pid, *ps))
            pc = str(r.get("parent_collection") or "")
            if re.match(r"P\d\d\b", pc) is None or pc[:3] != home:
                problems.append("%s: parent_collection %r does not open with %s" % (did, pc[:30], home))
            # C1
            if len(vs) >= 2 and vs[1] in formula and "%d:%d" % vs[1] not in named_text:
                problems.append("%s: formula verse %d:%d is the row's second verse and the row does not name it "
                                "(C1: the formula belongs in the row's first verse)" % (did, *vs[1]))
            for x in vs[2:]:
                if x in formula and "%d:%d" % x not in named_text:
                    warnings.append("%s: formula verse %d:%d stands inside the row unnamed (C1)" % (did, *x))
            # C3
            if vs[0] in amen and vs[0] not in pstarts and not any(k in rat.lower() for k in AMEN_OK):
                problems.append("%s: opens at double-amen verse %d:%d without a speaker change, narrator clause, "
                                "closing formula or grade-C disclosure in boundary_rationale (C3)" % (did, *vs[0]))
            # C4
            for x in C4_SITES:
                if x in vs and not sbl_disclosed(x, True):
                    problems.append("%s: holds %d:%d without disclosing the SBLGNT reading (C4)" % (did, *x))
            # C5
            if (5, 4) in vs:
                if not ("5:4" in blob and "SBL" in blob and ABSENCE.search(blob)):
                    problems.append("%s: holds 5:4 without naming 5:4, SBLGNT and its absence (C5)" % did)
            # C6
            if home == "P17":
                if ut != "disclosed_pericope":
                    problems.append("%s: a P17 row carries %r, not disclosed_pericope (C6)" % (did, ut))
                for ph in PA_NEEDS:
                    if ph.lower() not in low:
                        problems.append("%s: a P17 row does not name %r (C6)" % (did, ph))
            elif ut == "disclosed_pericope":
                problems.append("%s: disclosed_pericope outside P17 (C6)" % did)
            if any(ch in seam_text for ch in J.DOUBLE_BRACKETS) or "double bracket" in seam_text.lower():
                problems.append("%s: the SBLGNT double brackets stand in boundary_rationale or "
                                "boundary_evidence_refs (C6; a sign marks a variant site only)" % did)
            # C7
            exact = [(s, e) for s, e in CLOSINGS if vs[0] == s and vs[-1] == e]
            if ut == "closing_statement" and not exact:
                problems.append("%s: closing_statement on a span other than 20:30-31 or 21:24-25 (C7)" % did)
            for s, e in CLOSINGS:
                if (s in vs or e in vs) and not (vs[0] == s and vs[-1] == e):
                    problems.append("%s: holds part of %d:%d-%d:%d but is not exactly that row (C7)"
                                    % (did, *s, *e))
                elif vs[0] == s and vs[-1] == e and ut != "closing_statement":
                    problems.append("%s: the %d:%d-%d:%d row carries %r, not closing_statement (C7)"
                                    % (did, *s, *e, ut))
            if vs[0] == (21, 24) and not ("amen" in low and "RP" in blob):
                problems.append("%s: the 21:24-25 row does not disclose the RP-only amen (C7)" % did)
            # C8
            if vs[0] in cal and "independent text signal" not in rat.lower():
                problems.append("%s: opens at calendar-mention verse %d:%d without naming an independent text "
                                "signal in boundary_rationale (C8)" % (did, *vs[0]))
            # granularity and hinges
            if len(vs) == 1 and ut not in ONE_VERSE_OK:
                warnings.append("%s: one-verse row; needs a justified disclosure (§6)" % did)
            if len(vs) > 15:
                warnings.append("%s: %d verses; confirm it is one complete unit (§6)" % (did, len(vs)))
            if vs[0] in ((3, 16), (3, 31)) and not ("person shift" in low and "grade c" in low):
                warnings.append("%s: opens at %d:%d without a person shift graded C (§7)" % (did, *vs[0]))
            if vs[0] == (12, 44) and "fable" not in low:
                warnings.append("%s: opens at 12:44 without naming the Fable referral (§7)" % did)
            ctx = [order[i] for i in range(max(0, pos[vs[0]] - 1), min(len(order), pos[vs[-1]] + 2))]
            ctx_grams = set()
            for x in ctx:
                ctx_grams |= grams(rp[x]) | grams(sbl.get(x, ""))
        else:
            ctx = []
            ctx_grams = set()
        has_greek = False
        for path, s in strings(r):
            if path == "span":
                continue
            if HEBREW.search(s):
                problems.append("%s %s: Hebrew character in a John row" % (did, path))
            if FOREIGN_TOK.search(s):
                problems.append("%s %s: oshb: or mt: token (§8.2)" % (did, path))
            if E65.search(s):
                warnings.append("%s %s: names %s (E-65)" % (did, path, E65.search(s).group(0)))
            for t in BARE_CV.finditer(s):
                x = (int(t.group(1)), int(t.group(2)))
                if x not in pos:
                    warnings.append("%s %s: bare C:V %s is not a John verse (another book's ref?)" %
                                    (did, path, t.group(0)))
            for run in J.GREEK_RUN.findall(s):
                run = run.strip(STRIP)
                if greek_letters(run) < 2:
                    continue
                has_greek = True
                if run in rp_all or run in sbl_all:
                    for x in ctx:
                        if x in diff and run in rp[x] and J.skeleton(run) not in J.skeleton(sbl.get(x, "")) and \
                                not re.search(r"sbl:John\.|SBL(GNT)? reads", blob) and not sbl_disclosed(x, False):
                            problems.append("%s %s: RP run at %d:%d differs in SBLGNT and the row has no sbl: token "
                                            "or \"SBL reads\" note (C4): %r" % (did, path, *x, run[:30]))
                            break
                    continue
                if run in sbl_unsigned:
                    warnings.append("%s %s: Greek run stands in SBLGNT only without its signs or brackets; disclose "
                                    "the sign: %r" % (did, path, run[:30]))
                    continue
                if grams(run) & ctx_grams:
                    problems.append("%s %s: unquoted witness run of 4+ tokens, not byte-sliced (C9): %r" %
                                    (did, path, run[:30]))
                else:
                    problems.append("%s %s: Greek run in neither witness byte-exact (never type Greek; E-01): %r" %
                                    (did, path, run[:30]))
        if has_greek and not all(k in blob for k in ("Robinson-Pierpont", "Unlicense", "SBLGNT", "CC BY 4.0")):
            problems.append("%s: carries Greek without both attribution lines (§3)" % did)

    if [p for p, _ in spans] != sorted(p for p, _ in spans):
        problems.append("rows are not in span order")
    if (5, 24) in wset and (5, 24) in starts and (5, 25) in starts:
        hold = [holder.get(x) for x in ((5, 24), (5, 25)) if holder.get(x)]
        if not any("5:24" in json.dumps(h, ensure_ascii=False) and "5:25" in json.dumps(h, ensure_ascii=False)
                   for h in hold):
            warnings.append("5:24 and 5:25 open two rows and neither names both verses; record the rival (§7)")
    if (5, 3) in wset and holder.get((5, 3)) is not holder.get((5, 4)):
        warnings.append("5:3 and 5:4 stand in two rows; §7 names one row holding 5:3-5:4")
    for s, e in CLOSINGS:
        if s in wset and not any(v and v[0] == s and v[-1] == e for v in row_vs.values()):
            problems.append("no row is exactly %d:%d-%d:%d (C7)" % (*s, *e))
    miss = [x for x in want if x not in seen]
    over = [x for x in seen if x not in wset]
    if miss:
        problems.append("TILING GAP: %d verses uncovered, first %s" % (len(miss), miss[:5]))
    if over:
        problems.append("TILING OVERRUN: %d verses outside the part, first %s" % (len(over), over[:5]))
    out = {
        "part": a.part, "rows_file": str(a.rows), "rows": len(rows), "assigned_verses": len(want),
        "covered_verses": len(seen), "tiling": "EXACT" if not miss and not over else "BROKEN",
        "confidence_spread": {k: sum(1 for r in rows if r.get("confidence") == k) for k in sorted(CONFIDENCE)},
        "unit_types_used": sorted({str(r.get("unit_type")) for r in rows}),
        "problems": problems, "warnings": warnings, "verdict": "GREEN" if not problems else "RED",
        "limit": "a deterministic pass is NOT semantic verification; it proves form, not judgment",
    }
    if a.book_index is not None:
        out["index_mode"] = {"mode": "book-index", "combined": str(a.book_index), "first_index": base}
    print(json.dumps(out, ensure_ascii=False, indent=1))
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
