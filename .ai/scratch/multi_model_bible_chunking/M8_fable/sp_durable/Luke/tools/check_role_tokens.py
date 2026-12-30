#!/usr/bin/env python3
"""ROLE-TOKEN member (STAGED for REPAIR-2 step 4): verifies DEF-A4-ARGUED clause 6 v2 on every tokened refs entry.

THE RULE, from #e15 Q5 clause 6 v2, quoted:
  "WARRANT-onset, WARRANT-close and WARRANT-rival carry a face qualifier: ':near' (the seam verse inside the unit
   the seam bounds - the row's first verse for its onset, its last verse for its close, the candidate onset verse for
   a rival), ':far' (the adjacent verse across the seam), ':interior' (an in-span verse the warrant rests on that is
   neither ... permitted for WARRANT-close and WARRANT-onset only when the annotation names the device) ... For
   WARRANT-onset and WARRANT-close the member DERIVES the face from (verse, span) and FAILS LOUD on a mismatch, so the
   qualifier is verified, not free text. For WARRANT-rival the seam is not in the schema, so the annotation's first
   token names the seam pair ... and the member checks the ref's verse is one side of the pair and the qualifier
   matches that side."
  "WARRANT-absence ... and DISCLOSURE-absence ... WARRANT-absence-over-range is retained as a deprecated alias the
   member accepts and maps to WARRANT-absence."

WHY A SEPARATE MEMBER. The mirroring member is pinned by running work and judges MIRRORING, never weight; this member
judges the TOKEN. Keeping them apart means installing this one cannot change a single refs_mirror verdict.

MODES. --phase pre (today): a qualifier that IS present must verify; an unqualified warrant is counted, not flagged,
because step 4's sweep installs the qualifiers. --phase post (after step 4): an unqualified WARRANT-onset/close/rival
is itself a flag. The numbering zone is never computed: an entry whose ref (or range end) lies in the zone ON ITS OWN FACE
is counted, not derived, and its other face is not re-derived by arithmetic. The zone is read from luke_lib's
crosswalk over the explicit verse sets (VERSES, GREEK_VERSES), never typed; Luke is offset zero between WEB and RP,
so both zone sets are empty. SBLGNT's lack of 23:17 is an omission, checked per entry, and a web: or rp: ref to a
verse its face does not print (17:36, WEB's empty footnote marker that no witness prints, or past a chapter's last
verse) names no verse and is flagged; the seam neighbours step over 17:36, and a chapter's last verse is its last
NUMBER (37 in chapter 17), not its inventory count (T2 logic changes).

usage: python check_role_tokens.py <rows.jsonl> [--phase pre|post]
       python check_role_tokens.py --selftest
"""
import json
import re
import sys
from pathlib import Path

BK = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(BK / "tools"))
from luke_lib import GREEK_VERSES, LAST_VERSE, MT_LAST_VERSE, VERSES, WEB_EMPTY, mt_to_web, sbl_prints, web_to_mt  # noqa: E402

VOCAB = {"WARRANT-onset", "WARRANT-close", "WARRANT-rival", "WARRANT-absence", "DISCLOSURE-absence",
         "DISCLOSURE-kq", "DISCLOSURE-mark", "DISCLOSURE-paseq", "DISCLOSURE-note", "DISCLOSURE-device", "QUOTE",
         "ANCHOR"}
ALIASES = {"WARRANT-absence-over-range": "WARRANT-absence"}
QUALIFIED = {"WARRANT-onset", "WARRANT-close", "WARRANT-rival"}
DEVICE_WORD = re.compile(r"samekh|petuchah|setumah|\bpe\b|messenger|utterance|recognition|refrain|word[- ]event|"
                         r"dateline|son of man|transport|paseq|ketiv|qere|K/Q|qinah|colophon|hand|oath|formula|mark",
                         re.I)
REF = r"(rp|sbl|web):Luke\.(\d{1,2})\.(\d{1,3})(?:-Luke\.(\d{1,2})\.(\d{1,3}))?"
ENTRY = re.compile(r"^" + REF + r"(?: = " + REF + r")? \[([A-Za-z-]+)(?::([a-z]+))?\]\s*(.*)$")
SPANV = re.compile(r"Luke\.(\d{1,2})\.(\d{1,3})")
SEAM = re.compile(r"^(\d{1,2})\.(\d{1,3})/(\d{1,2})\.(\d{1,3})\b")
# Luke T2 logic change: the zones are computed over the explicit verse sets, not a walk from 1 to each chapter's last
# verse number: that walk reaches 17:36, which no witness prints, and would count it as a zone verse on each face
ZONE_WEB = {(c, v) for c, v in VERSES if web_to_mt(c, v) != (c, v)}
ZONE_MT = {(c, v) for c, v in GREEK_VERSES if mt_to_web(c, v) != (c, v)}


def chapters():
    inv = json.loads((BK / "verse_inventory.json").read_text(encoding="utf-8"))
    if inv.get("numbering_face") != "WEB":
        raise SystemExit("REFUSED: verse_inventory numbering face is not WEB")
    # Luke T2 logic change: the inventory holds verse COUNTS (chapter 17: 36); a chapter's last verse is its last
    # NUMBER (17: 37, after the empty 17:36 marker), so CH maps each inventory chapter to luke_lib.LAST_VERSE
    return {int(k): LAST_VERSE[int(k)] for k in inv["chapters"]}


CH = None


def prev_v(c, v):
    p = (c, v - 1) if v > 1 else ((c - 1, CH[c - 1]) if c - 1 in CH else None)
    return (p[0], p[1] - 1) if p in WEB_EMPTY else p   # Luke T2 logic change: steps over the 17:36 marker


def next_v(c, v):
    n = (c, v + 1) if v < CH[c] else ((c + 1, 1) if c + 1 in CH else None)
    return (n[0], n[1] + 1) if n in WEB_EMPTY else n   # Luke T2 logic change: steps over the 17:36 marker


def check_rows(rows, phase):
    global CH
    CH = CH or chapters()
    flags, counts = [], {"tokened_entries": 0, "qualified": 0, "unqualified_warrants": 0, "rivals": 0,
                         "zone_entries_not_derived": 0, "entries_read": 0}
    for r in rows:
        rid = r.get("decision_id")
        vs = SPANV.findall(str(r.get("span", "")))
        if not vs:
            continue
        first, last = (int(vs[0][0]), int(vs[0][1])), (int(vs[-1][0]), int(vs[-1][1]))
        for e in r.get("boundary_evidence_refs") or []:
            counts["entries_read"] += 1
            m = ENTRY.match(e)
            if not m:
                continue                                  # pre-wave descriptive entries carry no token
            g = m.groups()
            token, qual, note = ALIASES.get(g[10], g[10]), g[11], g[12]
            counts["tokened_entries"] += 1
            f = lambda why: flags.append({"row": rid, "entry": e, "problem": why})          # noqa: E731
            sbl_bad = [x for x in ((g[0], g[1], g[2]), (g[0], g[3], g[4]), (g[5], g[6], g[7]), (g[5], g[8], g[9]))
                       if x[0] == "sbl" and x[1] and not sbl_prints(int(x[1]), int(x[2]))]
            if sbl_bad:                                   # T2 logic change: SBLGNT prints no 23:17
                f("an sbl: ref names a verse SBLGNT does not print (SBL_ABSENT); cite it on the rp: or web: face")
                continue
            face_bad = [x for x in ((g[0], g[1], g[2]), (g[0], g[3], g[4]), (g[5], g[6], g[7]), (g[5], g[8], g[9]))
                        if x[0] in ("web", "rp") and x[1]
                        and (int(x[1]), int(x[2])) not in (VERSES if x[0] == "web" else GREEK_VERSES)]   # Luke T2: 17:36 is on neither face
            if face_bad:                                  # Luke T2 logic change: 17:36 is an empty WEB marker, no verse
                f("a %s: ref names no verse on its face (17:36 is WEB's empty footnote marker, which no witness prints)" % face_bad[0][0])
                continue
            if token not in VOCAB:
                f("token [%s] is not in the clause 6 v2 vocabulary" % g[10])
                continue
            if qual and token not in QUALIFIED:
                f("a face qualifier is defined only for WARRANT-onset, WARRANT-close and WARRANT-rival")
                continue
            if token in QUALIFIED and not qual:
                counts["unqualified_warrants"] += 1
                if phase == "post":
                    f("an unqualified %s after step 4 - clause 6 v2 requires :near, :far or :interior" % token)
                continue
            if qual:
                counts["qualified"] += 1
                if qual not in ("near", "far", "interior", "merge"):
                    f("qualifier :%s is not :near, :far, :interior or :merge" % qual)
                    continue
                if qual == "merge" and token != "WARRANT-rival":
                    f(":merge is defined only for WARRANT-rival (#e16 C1)")
                    continue
            face = g[0]
            cv = (int(g[1]), int(g[2]))
            zone = ZONE_MT if face in ("rp", "sbl") else ZONE_WEB
            if cv in zone or (g[3] and (int(g[3]), int(g[4])) in zone):
                counts["zone_entries_not_derived"] += 1
                continue
            if token in ("WARRANT-onset", "WARRANT-close"):
                if token == "WARRANT-onset":
                    derived = "near" if cv == first else ("far" if cv == prev_v(*first) else
                                                          ("interior" if first < cv <= last else None))
                else:
                    derived = "near" if cv == last else ("far" if cv == next_v(*last) else
                                                         ("interior" if first <= cv < last else None))
                if derived is None:
                    f("the verse is neither the seam verse, the verse across the seam, nor in span - no face derives")
                elif derived != qual:
                    f("qualifier :%s but the verse against the span derives :%s" % (qual, derived))
                elif qual == "interior" and not DEVICE_WORD.search(note):
                    f(":interior is permitted only when the annotation names the device")
            elif token == "WARRANT-rival":
                counts["rivals"] += 1
                sm = SEAM.match(note.strip())
                if not sm:
                    f("a WARRANT-rival annotation's first token names the seam pair, e.g. '9.11/9.12'")
                    continue
                a, b = (int(sm.group(1)), int(sm.group(2))), (int(sm.group(3)), int(sm.group(4)))
                # #e16 C1/C2: a MERGE rival contests the row's OWN seam - the pair is that seam, the reference is the
                # absorbed material, and no near/far polarity applies
                own_onset, own_close = (prev_v(*first), first), (last, next_v(*last))
                is_own = (a, b) in (own_onset, own_close)
                ref_end = (int(g[3]), int(g[4])) if g[3] else cv
                if next_v(*a) != b:
                    f("the seam pair %s/%s is not two adjacent verses" % (a, b))
                elif qual == "merge":
                    counts["merge_rivals"] = counts.get("merge_rivals", 0) + 1
                    if not is_own:
                        f("a :merge rival's pair must be the row's own onset or close seam (#e16 C1)")
                    elif (a, b) == own_close and cv != b:
                        f("a close-seam :merge reference must begin on the verse after the row's last verse (#e16 C1)")
                    elif (a, b) == own_onset and ref_end != a:
                        f("an onset-seam :merge reference must end on the verse before the row's first verse (#e16 C1)")
                elif is_own:
                    f("the pair %s/%s is the row's own seam - a merge rival is written :merge (#e16 C2)" % (a, b))
                elif cv not in (a, b):
                    f("the ref's verse is not one side of the seam pair it names")
                elif (cv == b and qual != "near") or (cv == a and qual != "far"):
                    f("the rival's candidate onset verse is :near and the verse behind it :far - this entry has :%s"
                      % qual)
    return flags, counts


def selftest():
    global CH
    CH = chapters()
    row = {"decision_id": "T", "span": "Luke.9.10-Luke.9.20", "boundary_evidence_refs": [
        "rp:Luke.9.10 [WARRANT-onset:near] fixture: the onset seam verse",
        "rp:Luke.9.9 [WARRANT-onset:far] fixture: the verse behind the onset",
        "rp:Luke.9.20 [WARRANT-close:near] fixture: the close seam verse",
        "web:Luke.9.21 [WARRANT-close:far] fixture: the verse after the close",
        "rp:Luke.9.12 [WARRANT-rival:near] 9.11/9.12 fixture: a candidate onset inside the span",
        "rp:Luke.9.11 [WARRANT-rival:far] 9.11/9.12 fixture: the verse behind the rival",
        "rp:Luke.9.13 [WARRANT-absence] fixture: an absence inside the span",
        "rp:Luke.9.14 [WARRANT-absence-over-range] alias accepted",
        "this row's pre-wave descriptive entry carries no token"]}
    bad = dict(row, boundary_evidence_refs=[
        "rp:Luke.9.10 [WARRANT-onset:far] mislabelled onset",
        "rp:Luke.9.15 [WARRANT-close:interior] no device named",
        "rp:Luke.9.12 [WARRANT-rival:near] fixture: a rival with no seam pair",
        "rp:Luke.9.12 [WARRANT-rival:far] 9.11/9.12 wrong side",
        "rp:Luke.9.13 [DISCLOSURE-mark:near] qualifier on a disclosure",
        "rp:Luke.9.13 [WARRANT-maybe] unknown token"])
    unq = dict(row, boundary_evidence_refs=["rp:Luke.9.10 [WARRANT-onset] onset"])
    ch_open = {"decision_id": "C", "span": "Luke.9.1-Luke.9.4",
               "boundary_evidence_refs": ["rp:Luke.8.56 [WARRANT-onset:far] fixture: the previous chapter's last verse"]}
    # #e16 tool-order fixtures for the :merge arm (shaped as Ezek rows P03-011, P01-006, P03-012; refs carried by the John and Romans ports' token swaps, each checked against Luke's verse numbers, ported)
    fwd = {"decision_id": "P03-011", "span": "Luke.11.11-Luke.11.18",
           "boundary_evidence_refs": ["web:Luke.11.19-Luke.11.21 [WARRANT-rival:merge] 11.18/11.19 forward merge weighed here"]}
    fwd_near = dict(fwd, boundary_evidence_refs=["web:Luke.11.19-Luke.11.21 [WARRANT-rival:near] 11.18/11.19 forward merge weighed here"])
    back = {"decision_id": "P01-006", "span": "Luke.3.16-Luke.3.21",
            "boundary_evidence_refs": ["rp:Luke.3.12-Luke.3.15 [WARRANT-rival:merge] 3.15/3.16 backward extension weighed, declined"]}
    back_short = dict(back, boundary_evidence_refs=["rp:Luke.3.12-Luke.3.14 [WARRANT-rival:merge] 3.15/3.16 backward extension"])
    not_own = {"decision_id": "P03-012", "span": "Luke.11.19-Luke.11.21",
               "boundary_evidence_refs": ["rp:Luke.11.11-Luke.11.18 [WARRANT-rival:merge] 11.10/11.11 merge"]}
    merge_on_close = dict(row, boundary_evidence_refs=["rp:Luke.9.20 [WARRANT-close:merge] not a rival"])
    # Luke (ported from Romans, logic change): offset-zero numbering, so no ref lies in a numbering zone and none is counted
    zone_row = {"decision_id": "Z", "span": "Luke.4.1-Luke.4.3",
                "boundary_evidence_refs": ["rp:Luke.4.1 [WARRANT-onset:near] fixture: the Greek face of WEB 4:1, the same numerals",
                                           "web:Luke.4.4 [WARRANT-close:far] fixture: the verse beyond the close"]}
    z_flags, z_counts = check_rows([zone_row], "post")
    zone_cases = [("Luke offset zero (ported, logic change): no ref lies in a numbering zone, so none is counted as zone",
                   not z_flags and z_counts["zone_entries_not_derived"] == 0),
                  ("Luke offset zero: the crosswalk derives an empty zone on each face", len(ZONE_WEB) == 0 == len(ZONE_MT))]
    # Luke (re-pointed from Romans' created T2 fixture, logic change): SBLGNT prints no 23:17, so an sbl: entry at
    # 23:17 names no verse on its face
    sbl_row = {"decision_id": "S", "span": "Luke.23.13-Luke.23.19", "boundary_evidence_refs": [
        "sbl:Luke.23.17 [WARRANT-absence] planted: SBLGNT prints no 23:17",
        "rp:Luke.23.17 [WARRANT-absence] the RP face prints 23:17"]}
    s_flags, _ = check_rows([sbl_row], "pre")
    zone_cases.append(("T2: an sbl: entry at 23:17 is flagged and its rp: twin is not",
                       len(s_flags) == 1 and s_flags[0]["entry"].startswith("sbl:")))
    # Luke T2 logic change (created): 17:36 is no witness's verse; chapter 17's last verse is its last NUMBER, 37,
    # and the seam neighbours step over the marker
    mk_row = {"decision_id": "M", "span": "Luke.17.30-Luke.17.35", "boundary_evidence_refs": [
        "web:Luke.17.36 [WARRANT-close:far] planted: WEB's empty marker",
        "rp:Luke.17.36 [WARRANT-absence] planted: RP prints no 17:36",
        "web:Luke.17.37 [WARRANT-close:far] the verse after the close, across the marker"]}
    m_flags, _ = check_rows([mk_row], "post")
    zone_cases.append(("T2: web: and rp: entries at 17:36 are flagged and 17:37 is the far face of a close at 17:35",
                       len(m_flags) == 2 and all(":Luke.17.36 " in x["entry"] for x in m_flags)))
    op_row = {"decision_id": "O", "span": "Luke.18.1-Luke.18.4", "boundary_evidence_refs": [
        "rp:Luke.17.37 [WARRANT-onset:far] the previous chapter's last verse is 17:37, not the count 36"]}
    zone_cases.append(("T2: the far face of a chapter-18 onset is 17:37, the last verse NUMBER of chapter 17",
                       not check_rows([op_row], "post")[0]))
    merge_cases = [("#e16: a forward :merge on the row's own close seam PASSES", not check_rows([fwd], "post")[0]),
                   ("#e16: the same entry with :near FAILS (own seam)", len(check_rows([fwd_near], "post")[0]) == 1),
                   ("#e16: a backward :merge on the row's own onset seam PASSES", not check_rows([back], "post")[0]),
                   ("#e16: a backward :merge whose reference stops short FAILS", len(check_rows([back_short], "post")[0]) == 1),
                   ("#e16: a :merge whose pair is not an own seam FAILS", len(check_rows([not_own], "post")[0]) == 1),
                   ("#e16: :merge on a non-rival token FAILS", len(check_rows([merge_on_close], "post")[0]) == 1)]
    g_flags, g_counts = check_rows([row], "pre")
    b_flags, _ = check_rows([bad], "pre")
    u_pre, _ = check_rows([unq], "pre")
    u_post, _ = check_rows([unq], "post")
    c_flags, _ = check_rows([ch_open], "pre")
    cases = [("a correct row raises no flag", not g_flags and g_counts["qualified"] == 6),
             ("every one of six planted defects is flagged", len(b_flags) == 6),
             ("an unqualified warrant is counted, not flagged, before step 4", not u_pre),
             ("an unqualified warrant IS flagged after step 4", len(u_post) == 1),
             ("the far face of a chapter-opening onset is the previous chapter's last verse", not c_flags),
             ("the denominator is nonzero", g_counts["entries_read"] == 9)] + merge_cases + zone_cases
    failed = [n for n, ok in cases if not ok]
    print(json.dumps({"selftest_cases": len(cases), "failed": failed,
                      "planted_defects_flagged": [x["problem"][:70] for x in b_flags]}, indent=1))
    return 1 if failed else 0


def main():
    if "--selftest" in sys.argv:
        return selftest()
    # THE PHASE IS PINNED IN A FILE BESIDE THE MEMBER, not read from the environment: a suite run that forgot an
    # environment variable would silently judge leniently. An absent or unreadable phase file means STRICT (post).
    if "--phase" in sys.argv:
        phase = sys.argv[sys.argv.index("--phase") + 1]
    else:
        try:
            phase = json.loads((Path(__file__).resolve().parent / "role_tokens_phase.json")
                               .read_text(encoding="utf-8")).get("phase", "post")
        except Exception:
            phase = "post"
    if phase not in ("pre", "post"):
        raise SystemExit("REFUSED: phase must be pre or post, got %r" % phase)
    rows = [json.loads(l) for l in Path(sys.argv[1]).read_text(encoding="utf-8").splitlines() if l.strip()]
    flags, counts = check_rows(rows, phase)
    if counts["entries_read"] == 0:
        raise SystemExit("REFUSED: zero refs entries read (E-36)")
    print(json.dumps({"member": "role_tokens", "phase": phase, "counts": counts, "flag_count": len(flags),
                      "flags": flags, "status": "GREEN" if not flags else "FLAGS"}, ensure_ascii=False, indent=1))
    return 0 if not flags else 1


if __name__ == "__main__":
    raise SystemExit(main())
