#!/usr/bin/env python3
"""Emit the orchestrator's class A and class N sweep for one Romans part as ONE orchestrator_sweep supplement.

New 2026-12-09 (attempt rom_review_tooling_s1_a1#e1, claude-opus-5-5, grader_fallback (OW-25)), under the class BOSS's
ruling Rom/review/landed/ruling_TB_BOOK.json, classes A and N, which give both sweeps to the orchestrator as
deterministic byte work outside every part ruling. Deterministic: the same stage bytes and inventory give the same
supplement bytes. It writes only the --out file (create-only; the same bytes again is a no-op).

The stage (the rows the sweep reads) is the installed chain by default: the installed ruling of --lane on --part and
its installed supplements (apply_part_ruling.chain_rows, imported; exact names only), and k is the next free number.
With --rows FILE --k K the stage is that file (used to measure rows that have no installed result, such as a FIXUP part's
landed rows); the supplement then says so in counts.stage.

CLASS N (OFF: CLASS_N = False since N-3 was replaced, landed/ruling_TB_BOOK_N3_amendment.json; this paragraph describes
the old step, which only a tampered harness copy runs) (TB N-1, N-3). Near side of a seam = the text before it; far side = the text after it. The tag vocabulary this
sweep touches is the one MEASURED on all nine parts (S1 report, class_n) and nothing else:
  - bracket tags [WARRANT-onset:near|far], [WARRANT-close:near|far]: the onset seam lies before the row's first verse,
    the close seam after its last verse;
  - bracket tags [WARRANT-rival:near|far] followed by the rival seam written C.V/C.V;
  - a leading parenthetical "(near side: ...)" or "(far side: ...)" right after the cited reference, judged by position:
    a verse before the row is near (of the opening seam), after the row far (of the closing seam), the first verse of a
    row of two or more verses far, its last verse near; anything else is ambiguous.
An entry is swapped only when it cites ONE verse (rp:, sbl: or web: Rom.C.V, not a range) and its tag contradicts N-1 for
that verse. An entry with a range or no reference, a rival tag with no seam, an ambiguous position, or a near/far word
outside this vocabulary (prose such as "beyond the far seam") is left unchanged and listed in left_unchanged.
CLASS A (TB A-1..A-4). In every row whose device_notes carries the attribution sentence (it starts at "Greek witnesses:"
and runs to the end of the field), that tail must be one of the EIGHT forms measured on the landed rows (the GAP
measurement file lists them); it is replaced by the inventory's attribution.greek line exactly, preceded by the
inventory's attribution.english line exactly when the form carried an English line (A-3), so that attribution.greek
ends device_notes with nothing joined to it. Both lines are read from rom_device_inventory.json, never typed; the short
template line is attribution.greek without its last clause. A form outside the eight is REFUSED by row id. A row that
carries Greek and has no attribution sentence, or a row with the sentence more or less than once, is REFUSED by row id.
After: every Greek row holds attribution.greek exactly once and device_notes ends with it.
Each changed (row, field) is ONE correction in apply_part_ruling's schema (old = the field's whole current value for
the evidence-ref list; old = the exact tail for device_notes); the corrections are proved with apply_part_ruling.apply
(imported) before anything is written, and the sweep is run again on the result: a second run that would emit any
correction REFUSES (idempotence). With no correction to make, nothing is written and the run says so.
WRITE SITES (E-67): --out only.

usage: make_class_sweeps.py --part P --lane PB|PB2 --out FILE [--rows FILE --k K] [--tb-ruling FILE]
"""
import argparse
import hashlib
import json
import re
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.stdout.reconfigure(encoding="utf-8")
HERE = Path(__file__).resolve().parent            # SP/Rom/review
BK = HERE.parent
sys.path.insert(0, str(HERE))
import apply_part_ruling as APR  # noqa: E402

sha = lambda b: hashlib.sha256(b).hexdigest()  # noqa: E731
INV = json.loads((BK / "rom_device_inventory.json").read_text(encoding="utf-8"))
AG, AE = INV["attribution"]["greek"], INV["attribution"]["english"]
SHORT = AG.rsplit("; ", 1)[0]                     # the template's shortened copy: AG without its last clause
LEAD = "Greek witnesses:"
if not (AG.startswith(LEAD) and SHORT.startswith(LEAD) and SHORT != AG):
    raise SystemExit("REFUSED: the inventory's attribution.greek is not the shape this sweep was measured on")
# The eight measured forms: (greek line, tier text after it, English part). Tier and English texts are the measured
# bytes (GAP measurement attribution_sentence_forms_on_landed_rows); the licence lines inside them are AG, SHORT and AE.
FORMS = [
    ("F1", SHORT, "", ""),
    ("F2", SHORT, " (EXTRACTED).", ""),
    ("F3", SHORT, " (TRANSCRIBED, rom_device_inventory.json attribution).", ""),
    ("F4", AG, " (EXTRACTED) [rom_device_inventory.json attribution].", " English: " + AE + " (EXTRACTED)."),
    ("F5", SHORT, " (TRANSCRIBED).", " World English Bible (WEB) is the English face (TRANSCRIBED)."),
    ("F6", AG, ".", " " + AE + "."),
    ("F7", AG, ".", ""),
    ("F8", AG, "", "; " + AE + "."),
]
FORM_TEXT = {fid: g + t + e for fid, g, t, e in FORMS}
CANON = {fid: ((AE + ". " + AG) if e else AG) for fid, g, t, e in FORMS}
GREEK = re.compile(r"[Ͱ-Ͽἀ-῿]")
REF = re.compile(r"^(?:rp|sbl|web):Rom\.(\d+)\.(\d+)(-Rom\.\d+\.\d+)?(?![\d.])")
SPAN = re.compile(r"^Rom\.(\d+)\.(\d+)-Rom\.(\d+)\.(\d+)$")
BRACKET = re.compile(r"\[WARRANT-(onset|close|rival):(near|far)\]")
RIVAL_SEAM = re.compile(r"^\s*(\d+)\.(\d+)/(\d+)\.(\d+)\b")
PAREN = re.compile(r"^(\S+ \()(near|far)( side:)")
NEARFAR = re.compile(r"\b(near|far)\b")


def correct_side(edge, v, s, e, seam):
    """N-1: the side of the seam that verse v stands on, or None when it is not decidable."""
    if edge == "onset":
        return "near" if v < s else "far"
    if edge == "close":
        return "near" if v <= e else "far"
    if edge == "rival":
        if seam is None:
            return None
        return "near" if v <= seam[0] else "far" if v >= seam[1] else None
    # position only (the parenthetical lead)
    if v < s:
        return "near"
    if v > e:
        return "far"
    if s != e and v == s:
        return "far"
    if s != e and v == e:
        return "near"
    return None


def sweep_n(row, left):
    """Return (new refs list or None, swapped entries, tags seen)."""
    m = SPAN.match(row.get("span") or "")
    refs = row.get("boundary_evidence_refs")
    if not m or not isinstance(refs, list):
        return None, [], 0
    s, e = (int(m[1]), int(m[2])), (int(m[3]), int(m[4]))
    new, swapped, seen = [], [], 0
    for x in refs:
        if not isinstance(x, str):
            new.append(x)
            continue
        rm = REF.match(x)
        single = (int(rm[1]), int(rm[2])) if rm and not rm.group(3) else None
        tags = list(BRACKET.finditer(x))
        pm = PAREN.match(x) if not tags else None
        seen += len(tags) + (1 if pm else 0)
        rest = PAREN.sub("", BRACKET.sub("", x), count=1) if (tags or pm) else x
        if not tags and not pm:
            if NEARFAR.search(x):
                left.append({"row_id": row["decision_id"], "entry": x[:160], "why": "near/far outside the vocabulary"})
            new.append(x)
            continue
        if NEARFAR.search(rest):
            left.append({"row_id": row["decision_id"], "entry": x[:160],
                         "why": "near/far prose beside a tag (the prose is not swapped)"})
        if single is None:
            left.append({"row_id": row["decision_id"], "entry": x[:160], "why": "no single cited verse"})
            new.append(x)
            continue
        y = x
        if tags:
            if len(tags) != 1:
                left.append({"row_id": row["decision_id"], "entry": x[:160], "why": "more than one near/far tag"})
                new.append(x)
                continue
            t = tags[0]
            seam = None
            if t.group(1) == "rival":
                sm = RIVAL_SEAM.match(x[t.end():])
                seam = ((int(sm[1]), int(sm[2])), (int(sm[3]), int(sm[4]))) if sm else None
            want = correct_side(t.group(1), single, s, e, seam)
            if want is None:
                left.append({"row_id": row["decision_id"], "entry": x[:160], "why": "side not decidable (%s)" % (
                    "rival tag with no seam" if t.group(1) == "rival" else "position")})
            elif want != t.group(2):
                y = x[:t.start()] + "[WARRANT-%s:%s]" % (t.group(1), want) + x[t.end():]
        else:
            want = correct_side("position", single, s, e, None)
            if want is None:
                left.append({"row_id": row["decision_id"], "entry": x[:160], "why": "side not decidable (position)"})
            elif want != pm.group(2):
                y = x[:pm.start(2)] + want + x[pm.end(2):]
        if y != x:
            swapped.append({"row_id": row["decision_id"], "old": x[:160], "new": y[:160]})
        new.append(y)
    return (new if new != refs else None), swapped, seen


def strings(x):
    if isinstance(x, str):
        yield x
    elif isinstance(x, list):
        for y in x:
            yield from strings(y)
    elif isinstance(x, dict):
        for y in x.values():
            yield from strings(y)


def sweep_a(row):
    """Return (old tail, new tail, form id) or None; REFUSES a row it cannot classify."""
    rid = row.get("decision_id")
    greek = any(GREEK.search(v) for k, v in row.items() if k != "span" for v in strings(v))
    n = sum(v.count(LEAD) for v in strings(row))
    dn = row.get("device_notes")
    if n == 0:
        if greek:
            raise SystemExit("REFUSED: row %s carries Greek and has no attribution sentence (A-1)" % rid)
        return None
    if n != 1 or not isinstance(dn, str) or dn.count(LEAD) != 1:
        raise SystemExit("REFUSED: row %s holds %d attribution sentences, not one in device_notes (A-1)" % (rid, n))
    tail = dn[dn.index(LEAD):]
    hit = [fid for fid, t in FORM_TEXT.items() if t == tail]
    if tail == AG or tail == AE + ". " + AG:
        return None                                   # already exact (idempotent)
    if len(hit) != 1:
        raise SystemExit("REFUSED: row %s: the attribution sentence is not one of the eight measured forms: %r"
                         % (rid, tail[:200]))
    return tail, CANON[hit[0]], hit[0]


# N-3 was replaced by the class BOSS (landed/ruling_TB_BOOK_N3_amendment.json): the near/far qualifiers follow
# DEF-A4-ARGUED clause 6 v2 (tools/check_role_tokens.py), so this tool changes no tag. Tags that contradict N-1 are
# still counted (n_tags_seen). The harness turns the old step on in a tampered copy only.
CLASS_N = False


def corrections_for(rows_bytes):
    rows = [json.loads(x) for x in rows_bytes.decode("utf-8").splitlines() if x.strip()]
    corr, left, cnt = [], [], {"rows": len(rows), "n_tags_seen": 0, "n_swapped": 0, "a_rows_changed": 0,
                               "a_forms": {}, "swapped_examples": [], "seen_examples": []}
    for r in rows:
        nr, sw, seen = sweep_n(r, left)
        cnt["n_tags_seen"] += seen
        if seen and len(cnt["seen_examples"]) < 3:
            cnt["seen_examples"].append({"row_id": r["decision_id"], "refs_with_tags": [
                x[:120] for x in r.get("boundary_evidence_refs") or [] if isinstance(x, str)
                and (BRACKET.search(x) or PAREN.match(x))][:1]})
        if nr is not None and CLASS_N:
            corr.append({"row_id": r["decision_id"], "field": "boundary_evidence_refs",
                         "old": r["boundary_evidence_refs"], "new": nr, "class": "N"})
            cnt["n_swapped"] += len(sw)
            cnt["swapped_examples"] += sw[:max(0, 3 - len(cnt["swapped_examples"]))]
        a = sweep_a(r)
        if a:
            old, new, fid = a
            corr.append({"row_id": r["decision_id"], "field": "device_notes", "old": old, "new": new, "class": "A"})
            cnt["a_rows_changed"] += 1
            cnt["a_forms"][fid] = cnt["a_forms"].get(fid, 0) + 1
    cnt["left_unchanged"] = len(left)
    return corr, left, cnt


def post_check(rows_bytes):
    for x in rows_bytes.decode("utf-8").splitlines():
        if not x.strip():
            continue
        r = json.loads(x)
        greek = any(GREEK.search(v) for k, v in r.items() if k != "span" for v in strings(v))
        n = sum(v.count(AG) for v in strings(r))
        if (greek or n) and (n != 1 or not str(r.get("device_notes", "")).endswith(AG)):
            raise SystemExit("REFUSED: after the sweep row %s holds attribution.greek %d times or not at the end of "
                             "device_notes" % (r.get("decision_id"), n))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--part", required=True, choices=APR.PARTS)
    ap.add_argument("--lane", required=True, choices=sorted(APR.BASE))
    ap.add_argument("--out", required=True)
    ap.add_argument("--rows")
    ap.add_argument("--k", type=int)
    ap.add_argument("--tb-ruling", default=str(HERE / "landed" / "ruling_TB_BOOK.json"))
    a = ap.parse_args()
    if bool(a.rows) != (a.k is not None):
        raise SystemExit("REFUSED: --rows and --k go together")
    if a.rows:
        stage = Path(a.rows).read_bytes()
        k, where = a.k, "rows file %s" % Path(a.rows).name
    else:
        stage, _, inst, _ = APR.chain_rows(a.part, a.lane)
        k, where = len(inst) + 1, "installed chain after %d supplement(s)" % len(inst)
    tb = Path(a.tb_ruling).read_bytes()
    corr, left, cnt = corrections_for(stage)
    cnt["stage"] = where
    cnt["stage_sha256"] = sha(stage)
    if not corr:
        print(json.dumps({"verdict": "NO_CORRECTION", "writes": "nothing", "part": a.part, "counts": cnt,
                          "left_unchanged": left[:3]}, ensure_ascii=False))
        return 0
    sup = {"schema": APR.SUPP_SCHEMA, "book": "Rom", "part": a.part, "follows_lane": a.lane, "k": k,
           "kind": "orchestrator_sweep", "author": "orchestrator",
           "authority": {"tb_class_ids": sorted({c["class"] for c in corr}), "tb_ruling_sha256": sha(tb)},
           "base_rows_sha256": sha(stage),
           "corrections_in_order": [{kk: c[kk] for kk in ("row_id", "field", "old", "new")} for c in corr],
           "expected_rows_sha256_after": None, "left_unchanged": left, "counts": cnt}
    after, log = APR.apply(stage, sup)            # proved with the applier's own apply() before anything is written
    if len(log) != len(corr):
        raise SystemExit("REFUSED: apply() applied %d of %d corrections" % (len(log), len(corr)))
    post_check(after)
    again, _, _ = corrections_for(after)
    if again:
        raise SystemExit("REFUSED: the sweep is not idempotent: a second run on its own result emits %d correction(s)"
                         % len(again))
    sup["expected_rows_sha256_after"] = sha(after)
    why = APR.check_supplement(sup, a.part, a.lane, k)
    if why:
        raise SystemExit("REFUSED: " + why)
    b = (json.dumps(sup, ensure_ascii=False, indent=1) + "\n").encode("utf-8")
    out = Path(a.out)
    try:
        have = out.read_bytes()
    except FileNotFoundError:
        have = None
    if have is not None and have != b:
        raise SystemExit("REFUSED: %s exists with other bytes" % out.name)
    if have is None:
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_bytes(b)
    print(json.dumps({"verdict": "WRITTEN" if have is None else "NOOP", "out": str(out), "sha256": sha(b), "k": k,
                      "corrections": len(corr), "base": sha(stage), "after": sha(after), "counts": {
                          x: cnt[x] for x in ("rows", "n_tags_seen", "n_swapped", "a_rows_changed", "a_forms",
                                              "left_unchanged")}}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
