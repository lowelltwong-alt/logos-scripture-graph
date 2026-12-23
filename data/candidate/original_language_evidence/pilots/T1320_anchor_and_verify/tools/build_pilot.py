#!/usr/bin/env python3
"""T1320 pilot builder: anchors, crosswalks, lifts and seam triage for six passages.

Deterministic and read-only over governed sources. Writes only under the pilot folder:
  anchors/<Book>.<edition>.tokens.jsonl      token addresses (no text; NFC sha256 per token)
  crosswalks/web_<Book>.verse_crosswalk.jsonl WEB verse -> edition verse(s), typed relation
  crosswalks/<Book>.rp_sbl.token_crosswalk.jsonl  RP <-> SBLGNT word crosswalk (Greek books)
  lifts/<Book>.lift_records.jsonl            M8 chunk -> edition token range, lift_status
  triage/seam_triage.jsonl                   every seam in each window, bucket + flags
  build_receipt.json                         input pins, counts

Usage: python -I tools/build_pilot.py [--check]
"""
from __future__ import annotations

import argparse
import difflib
import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import ol_lib as L  # noqa: E402

PILOT = Path(__file__).resolve().parents[1]
TASK = "T1320"

# Pilot windows in WEB versification (inclusive). Report section 9 of T1310.
WINDOWS = {
    "Gen": ((1, 1), (2, 25)),
    "Ps": ((51, 1), (51, 19)),
    "Dan": ((2, 1), (2, 49)),
    "Joel": ((2, 28), (3, 21)),
    "Rom": ((14, 23), (16, 27)),
    "Phlm": ((1, 1), (1, 25)),
}
# Seams that the literature treats as falling inside a verse. A curated list, tier ASSUMED until a
# reviewer confirms each against the Hebrew; kept small and explicit, never inferred from English.
SUBVERSE_CRUX = {"Gen.2.4": "toledot formula: 2:4a closes 1:1-2:3 or opens 2:4b-25 (ASSUMED list entry)"}


def dumps(rows) -> str:
    return "".join(json.dumps(r, ensure_ascii=False, sort_keys=True) + "\n" for r in rows)


def in_window(book, cv):
    a, b = WINDOWS[book]
    return a <= cv <= b


# ------------------------------------------------------------------ crosswalks
def web_to_mt(book):
    """WEB verse -> MT segments, from OSHB's own KJV-versification notes (source-provided locators).

    OSHB marks with <note>KJV:Book.c.v</note> the word where a KJV-numbered verse begins whenever it
    differs from MT. WEB uses KJV numbering. Unnoted MT verses fall back to the same label when no
    note claims that label (T544's identity rule); an unnoted Psalm head before the chapter's first
    claimed verse is the title; any other unnoted MT verse continues the previous WEB verse.
    Every MT token is assigned to exactly one WEB verse or title; nothing is invented."""
    web = L.web_book(book)
    mt = L.oshb_book(book)["verses"]
    web_set = set(web["verses"])
    claimed = {t["kjv_note"] for toks in mt.values() for t in toks if t.get("kjv_note")}
    segs = defaultdict(list)  # web key -> [(mt_cv, [token n])]
    cur = None
    last_ch = None
    for (c, v) in sorted(mt):
        if c != last_ch:
            cur, last_ch = None, c
        toks = mt[(c, v)]
        for t in toks:
            if t.get("kjv_note"):
                cur = t["kjv_note"]
            elif t["n"] == 1:
                label = f"{book}.{c}.{v}"
                if label not in claimed and (c, v) in web_set:
                    cur = label
                elif book == "Ps" and (cur is None or cur.endswith(".title")):
                    cur = f"Ps.{c}.title"
                elif cur is None:
                    cur = f"{book}.{c}.{v}:UNASSIGNED"
            key = cur
            if not segs[key] or segs[key][-1][0] != (c, v):
                segs[key].append(((c, v), []))
            segs[key][-1][1].append(t["n"])
    rows = []
    def target_rows(key):
        out = []
        for (c, v), ns in segs[key]:
            full = len(ns) == len(mt[(c, v)])
            out.append({"mt": f"{book}.{c}.{v}", "from": ns[0], "to": ns[-1], "full_verse": full})
        return out
    keys = [f"{book}.{c}.{v}" for c, v in web["verses"]]
    keys += sorted(k for k in segs if k.endswith(".title"))
    for k in keys:
        tr = target_rows(k) if k in segs else []
        if not tr:
            rel = "explicitly_absent_in_edition"
        elif k.endswith(".title"):
            rel = "web_unnumbered_title_to_mt"
        elif len(tr) == 1 and tr[0]["full_verse"]:
            rel = "one_to_one" if tr[0]["mt"] == k else "one_to_one_renumbered"
        elif all(x["full_verse"] for x in tr):
            rel = "one_to_many"
        else:
            rel = "partial_sub_verse"
        rows.append({"web": k, "scheme": "mt", "target": [x["mt"] for x in tr], "segments": tr,
                     "relation": rel, "basis": "OSHB KJV-versification notes; identity where unnoted"})
    for k in sorted(k for k in segs if k.endswith(":UNASSIGNED")):
        rows.append({"web": None, "scheme": "mt", "target": [x["mt"] for x in target_rows(k)],
                     "segments": target_rows(k), "relation": "source_gap_unassigned_mt_tokens",
                     "basis": "no note and no identity label; left unassigned, not invented"})
    return rows


def web_to_mt_structural(book):
    """Independent check only: the older count-based rule (book-level walk; per-psalm offset)."""
    web = L.web_book(book)
    mt = L.oshb_book(book)["verses"]
    out = {}
    if book != "Ps":
        wv, mv = web["verses"], sorted(mt)
        if len(wv) == len(mv):
            out = {f"{book}.{w[0]}.{w[1]}": f"{book}.{m[0]}.{m[1]}" for w, m in zip(wv, mv)}
        return out
    by_w, by_m = defaultdict(list), defaultdict(list)
    for c, v in web["verses"]:
        by_w[c].append(v)
    for c, v in mt:
        by_m[c].append(v)
    for c in by_w:
        d = len(by_m[c]) - len(by_w[c])
        if d >= 0:
            for v in by_w[c]:
                out[f"Ps.{c}.{v}"] = f"Ps.{c}.{v + d}"
    return out


def web_to_greek(book, edition):
    web = L.web_book(book)
    ed = L.edition_book(edition, book)["verses"]
    rows = []
    for c, v in web["verses"]:
        ref = f"{book}.{c}.{v}"
        if not web["has_text"][(c, v)]:
            rows.append({"web": ref, "scheme": edition, "target": [], "relation": "web_empty_marker",
                         "basis": "WEB prints the verse number with a footnote only"})
        elif (c, v) in ed:
            rows.append({"web": ref, "scheme": edition, "target": [ref], "relation": "one_to_one",
                         "basis": "same numbering; verse printed by both"})
        else:
            rows.append({"web": ref, "scheme": edition, "target": [], "relation": "explicitly_absent_in_edition",
                         "basis": f"{edition} prints no verse {c}:{v} at this place"})
    for (c, v) in sorted(ed):
        if (c, v) not in web["has_text"]:
            rows.append({"web": None, "scheme": edition, "target": [f"{book}.{c}.{v}"],
                         "relation": "edition_only_verse", "basis": "printed by the edition, no WEB verse number"})
    return rows


def rp_sbl_tokens(book):
    rp, sb = L.rp_book(book)["verses"], L.sbl_book(book)["verses"]
    A = [(L.addr("rp", book, c, v, t["n"]), t["norm"]) for (c, v) in sorted(rp) for t in rp[(c, v)]]
    B = [(L.addr("sbl", book, c, v, t["n"]), t["norm"]) for (c, v) in sorted(sb) for t in sb[(c, v)]]
    verse_of = lambda a: a.split(":", 1)[1].split("!")[0]
    sm = difflib.SequenceMatcher(a=[x[1] for x in A], b=[x[1] for x in B], autojunk=False)
    rows, ua, ub = [], [], []
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag == "equal":
            rows += [{"rp": A[i]["0"] if False else A[i][0], "sbl": B[j][0], "relation": "same_form"}
                     for i, j in zip(range(i1, i2), range(j1, j2))]
        elif tag == "replace" and (i2 - i1) == (j2 - j1):
            # Equal-length runs are paired by position only inside one verse. A pair that crosses a
            # verse line is not shown to be the same slot, so both tokens stay unmatched.
            for i, j in zip(range(i1, i2), range(j1, j2)):
                if verse_of(A[i][0]) == verse_of(B[j][0]):
                    rows.append({"rp": A[i][0], "sbl": B[j][0], "relation": "different_form_same_slot"})
                else:
                    ua.append(i); ub.append(j)
        else:
            ua += list(range(i1, i2)); ub += list(range(j1, j2))
    # relocation: runs of >= 5 unmatched tokens identical in both editions at different places
    def runs(idx):
        out, cur = [], []
        for i in idx:
            if cur and i != cur[-1] + 1:
                out.append(cur); cur = []
            cur.append(i)
        if cur:
            out.append(cur)
        return out
    ra, rb = runs(ua), runs(ub)
    used_a, used_b = set(), set()
    for x in ra:
        for y in rb:
            if len(x) >= 5 and [A[i][1] for i in x] == [B[j][1] for j in y]:
                rows += [{"rp": A[i][0], "sbl": B[j][0], "relation": "relocated_same_form"} for i, j in zip(x, y)]
                used_a.update(x); used_b.update(y)
                break
    rows += [{"rp": A[i][0], "sbl": None, "relation": "rp_only"} for i in ua if i not in used_a]
    rows += [{"rp": None, "sbl": B[j][0], "relation": "sbl_only"} for j in ub if j not in used_b]
    key = lambda r: (r["rp"] or "~", r["sbl"] or "~")
    return sorted(rows, key=key)


# ------------------------------------------------------------------ anchors
def anchor_rows(book, edition, verses):
    ed = L.edition_book(edition, book)
    rows = []
    for (c, v) in verses:
        for t in ed["verses"].get((c, v), []):
            r = {"address": L.addr(edition, book, c, v, t["n"]), "sha256_nfc": t["sha"],
                 "has_morph": t["has_morph"], "edition": edition}
            for k in ("oshb_id", "lang", "ketiv", "qere_sha", "qere_oshb_id"):
                if k in t:
                    r[k] = t[k]
            rows.append(r)
    return rows


# ------------------------------------------------------------------ lifting
def ref_cv(ref):
    _, c, v = ref.split(".")
    return int(c), int(v)


def lift_book(book, xwalks):
    chunks = L.m8_chunks(book)
    web_order = L.web_book(book)["verses"]
    pos = {cv: i for i, cv in enumerate(web_order)}
    a, b = WINDOWS[book]
    out, window_chunks = [], []
    for r in chunks:
        _, s, e = L.parse_span(r["span"])
        if e < a or s > b:
            continue
        window_chunks.append(r)
        web_vs = web_order[pos[s]: pos[e] + 1]
        for edition, xw in xwalks.items():
            idx = {}
            for row in xw:
                if row.get("web"):
                    idx.setdefault(row["web"], []).append(row)
            segs, notes = [], []
            def add_row(row):
                if row.get("segments"):
                    segs.extend((ref_cv(x["mt"]), x["from"], x["to"]) for x in row["segments"])
                else:
                    ed_v = L.edition_book(edition, book)["verses"]
                    for t in row["target"]:
                        cv = ref_cv(t)
                        if ed_v.get(cv):
                            segs.append((cv, 1, len(ed_v[cv])))
            if book == "Ps" and web_vs[0][1] == 1 and f"Ps.{web_vs[0][0]}.title" in idx:
                for row in idx[f"Ps.{web_vs[0][0]}.title"]:
                    add_row(row)
                notes.append("superscription_included_ASSUMED: WEB spans cannot name the unnumbered title; "
                             "M8 row is taken to include it because it starts at v1")
            for cv in web_vs:
                rows = idx.get(f"{book}.{cv[0]}.{cv[1]}", [])
                if not rows:
                    notes.append(f"no_crosswalk_row:{book}.{cv[0]}.{cv[1]}")
                for row in rows:
                    if not row["target"]:
                        notes.append(f"{row['relation']}:{row['web']}")
                    if row["relation"] == "partial_sub_verse":
                        notes.append(f"sub_verse_edge:{row['web']}")
                    add_row(row)
            ed = L.edition_book(edition, book)["verses"]
            toks, tvs = [], []
            for cv, f, t in segs:
                if cv not in tvs:
                    tvs.append(cv)
                toks += [L.addr(edition, book, cv[0], cv[1], n) for n in range(f, t + 1)]
            langs = sorted({ed[cv][n - 1].get("lang", "grc") for cv, f, t in segs for n in range(f, t + 1)})
            if book in L.GREEK_BOOKS:
                langs = ["grc"]
            rec = {"lift_id": f"lift:{TASK}:{edition}:{r['decision_id']}", "decision_id": r["decision_id"],
                   "web_span": r["span"], "edition": edition,
                   "ol_verses": [f"{book}.{c}.{v}" for c, v in tvs],
                   "ol_first": toks[0] if toks else None, "ol_last": toks[-1] if toks else None,
                   "token_count": len(toks), "languages": langs, "notes": notes,
                   "ol_segments": [{"verse": f"{book}.{cv[0]}.{cv[1]}", "from": f, "to": t} for cv, f, t in segs],
                   "lift_status": "lifted_unverified",
                   "m8_rationale_sha256": L.sha(r.get("boundary_rationale", "")) if r.get("boundary_rationale") else "UNAVAILABLE",
                   "m8_rejected_alternative_present": bool(str(r.get("strongest_rejected_alternative", "")).strip()),
                   "method": "deterministic verse-crosswalk lift; boundary positions inherited from WEB verse edges",
                   "non_authorizing": True}
            out.append(rec)
    return out, window_chunks


# ------------------------------------------------------------------ triage
def m8_ol_reviewed(book):
    f = L.ROOT / ".ai/scratch/multi_model_bible_chunking/M8_fable/reviews" / book / "review_packets.jsonl"
    if not f.exists():
        return None
    ids = set()
    for line in f.read_text(encoding="utf-8").splitlines():
        if line.strip():
            p = json.loads(line)
            if any(x.get("role") == "original_language_primary" for x in p["primary_reviews"]):
                ids.add(p["decision_id"])
    return ids


OL_REF = re.compile(r"\b(oshb|wlc|uxlc|rp|sbl|sblgnt|ugnt|cntr|mt):", re.I)
OL_CHARS = re.compile("[\u0590-\u05FF\u0370-\u03FF\u1F00-\u1FFF]")


def open_end(book, row):
    """Same heuristic as checks/lean_quality_check.py: last WEB verse lacks . ? ! (after quotes)."""
    import zipfile
    _, _, e = L.parse_span(row["span"])
    with zipfile.ZipFile(L.WEB_ZIP) as z:
        s = z.read(L.WEB_FILE[book]).decode("utf-8")
    m = re.search(rf"\\c {e[0]}\b(.*?)(?=\\c \d|\Z)", s, re.S)
    vm = re.search(rf"\\v {e[1]} (.*?)(?=\\v \d|\Z)", m.group(1), re.S) if m else None
    if not vm:
        return False
    t = re.sub(r"\\f .*?\\f\*", " ", vm.group(1))
    t = re.sub(r"\|[^\\]*?\\w\*", "", t)
    t = re.sub(r"\\[a-z0-9]+\*?", " ", t).strip()
    t = t.rstrip("”’\"') ]")
    return not t.endswith((".", "?", "!"))


def signatures(book, xw):
    """WEB verse -> (chapter shift, verse shift) of its single target; None if not one target."""
    out = {}
    for row in xw:
        w = row.get("web")
        if not w or w.endswith(".title") or len(row.get("target", [])) != 1:
            if w and not w.endswith(".title") and w.count(".") == 2:
                out[ref_cv(w)] = ("no_single_target", row["relation"])
            continue
        if w.count(".") != 2:
            continue
        wc, wv = ref_cv(w)
        tc, tv = ref_cv(row["target"][0])
        out[(wc, wv)] = (tc - wc, tv - wv) if row["relation"] in ("one_to_one", "one_to_one_renumbered") else ("partial", row["relation"])
    return out


def triage(book, window_chunks, lifts, xwalks, tokxw):
    rows = []
    reviewed = m8_ol_reviewed(book)
    relocated = {r["rp"] for r in tokxw if r["relation"] == "relocated_same_form"} if tokxw else set()
    eds = list(xwalks)
    for i, r in enumerate(window_chunks):
        flags = []
        _, s, e = L.parse_span(r["span"])
        for ed in eds:
            lf = next(x for x in lifts if x["decision_id"] == r["decision_id"] and x["edition"] == ed)
            if len(lf["languages"]) > 1:
                flags.append(f"language_switch_inside_unit:{ed}")
            for n in lf["notes"]:
                flags.append(f"{ed}:{n.split(':')[0]}")
            sig = signatures(book, xwalks[ed])
            web_order = L.web_book(book)["verses"]
            k_s, k_e = web_order.index(s), web_order.index(e)
            before = sig.get(web_order[k_s - 1]) if k_s > 0 else None
            after = sig.get(web_order[k_e + 1]) if k_e + 1 < len(web_order) else None
            if (k_s > 0 and before != sig.get(s)) or (after is not None and after != sig.get(e)):
                flags.append(f"versification_zone_edge_at_seam:{ed}")
            elif any(sig.get(cv) not in (None, (0, 0)) for cv in web_order[k_s:k_e + 1]):
                flags.append(f"info_renumbered_inside_zone:{ed}")
            if relocated and lf["ol_first"]:
                first_v = lf["ol_first"].split("!")[0]
                if any(a and a.split("!")[0] == first_v for a in relocated):
                    flags.append(f"edition_placement_difference:{ed}")
            last_v = lf["ol_last"].split("!")[0] if lf["ol_last"] else None
            if relocated and last_v and any(a and a.split("!")[0] == last_v for a in relocated):
                flags.append(f"edition_placement_difference:{ed}")
        for ref, why in SUBVERSE_CRUX.items():
            c, v = ref_cv(ref)
            if ref.split(".")[0] == book and ((c, v) == e or (c, v) == s):
                flags.append(f"subverse_crux_at_seam:{ref}")
        if open_end(book, r) and not r.get("continuation"):
            flags.append("open_english_end_unflagged")
        blob = json.dumps(r, ensure_ascii=False)
        if not (OL_REF.search(blob) or OL_CHARS.search(blob)):
            if reviewed is None or r["decision_id"] not in reviewed:
                flags.append("no_original_language_evidence_or_reviewer")
            else:
                flags.append("writer_cited_no_ol_but_ol_reviewer_on_record")
        hard = [f for f in flags if not f.startswith(("writer_cited_no_ol_but", "info_"))]
        rows.append({"book": book, "decision_id": r["decision_id"], "web_span": r["span"],
                     "flags": sorted(set(flags)), "bucket": "re_examine" if hard else "clean",
                     "m8_confidence": r.get("confidence"), "non_authorizing": True})
    return rows


# ------------------------------------------------------------------ main
def build():
    files = {}
    receipt = {"task": TASK, "schema": "t1320_build_receipt.v1", "windows": {}, "inputs": {}, "counts": {}}
    all_triage = []
    for book in WINDOWS:
        editions = ["oshb"] if book in L.HEBREW_BOOKS else ["rp", "sbl"]
        xwalks = {}
        for ed in editions:
            xw = web_to_mt(book) if ed == "oshb" else web_to_greek(book, ed)
            xwalks[ed] = xw
            files[f"crosswalks/web_{book}.{ed}.verse_crosswalk.jsonl"] = dumps(xw)
            eb = L.edition_book(ed, book)
            receipt["inputs"][f"{ed}:{book}"] = {"file": eb["file"], "sha256": eb["file_sha256"]}
        tokxw = None
        if book in L.GREEK_BOOKS:
            tokxw = rp_sbl_tokens(book)
            files[f"crosswalks/{book}.rp_sbl.token_crosswalk.jsonl"] = dumps(tokxw)
            receipt["counts"][f"{book}.rp_sbl"] = dict(Counter(r["relation"] for r in tokxw))
        lifts, wchunks = lift_book(book, xwalks)
        files[f"lifts/{book}.lift_records.jsonl"] = dumps(lifts)
        for ed in editions:
            verses = sorted({ref_cv(v) for lf in lifts if lf["edition"] == ed for v in lf["ol_verses"]})
            anc = anchor_rows(book, ed, verses)
            files[f"anchors/{book}.{ed}.tokens.jsonl"] = dumps(anc)
            receipt["counts"][f"{book}.{ed}.anchors"] = len(anc)
        tri = triage(book, wchunks, lifts, xwalks, tokxw)
        all_triage += tri
        receipt["windows"][book] = {"web_from": list(WINDOWS[book][0]), "web_to": list(WINDOWS[book][1]),
                                    "m8_chunks": len(wchunks), "lift_records": len(lifts)}
        receipt["counts"][f"{book}.crosswalk_relations"] = {
            ed: dict(Counter(r["relation"] for r in xwalks[ed])) for ed in editions}
    files["triage/seam_triage.jsonl"] = dumps(all_triage)
    receipt["counts"]["triage_buckets"] = dict(Counter(r["bucket"] for r in all_triage))
    receipt["inputs"]["web_usfm_zip_sha256"] = L.file_sha(L.WEB_ZIP)
    files["build_receipt.json"] = json.dumps(receipt, ensure_ascii=False, indent=1, sort_keys=True) + "\n"
    return files


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--check", action="store_true", help="rebuild in memory; fail if any file differs")
    a = ap.parse_args()
    files = build()
    if a.check:
        bad = [p for p, t in files.items() if not (PILOT / p).exists() or (PILOT / p).read_text(encoding="utf-8") != t]
        print(json.dumps({"status": "RED" if bad else "GREEN", "compared": len(files), "differs": bad}))
        return 1 if bad or not files else 0
    for p, t in files.items():
        out = PILOT / p
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(t, encoding="utf-8", newline="\n")
    print(json.dumps({"status": "GREEN", "files": len(files)}))
    return 0


if __name__ == "__main__":
    sys.exit(main())
