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
is counted, not derived, and its other face is not re-derived by arithmetic. The zone is read from acts_lib's
crosswalk over each face's printed verses, never typed: Acts is offset zero between WEB and RP, so the WEB zone is
empty and the RP zone is {24:7}, which RP prints only from its separate file and which has no WEB verse. SBLGNT's
lack of 24:7 and 28:29, and its 19:41 (whose words close its 19:40), are checked per entry, and a web: or rp: ref
its face does not print (WEB's empty markers 8:37, 15:34 and 24:7; RP's 8:37 and 15:34) names no verse and is
flagged. Neighbor verses step over an empty marker, and a chapter's last verse is its highest WEB number, not the
verse_inventory count (T2 logic changes).

usage: python check_role_tokens.py <rows.jsonl> [--phase pre|post]
       python check_role_tokens.py --selftest
"""
import json
import re
import sys
from pathlib import Path

BK = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(BK / "tools"))
from acts_lib import RP_VERSES, WEB_VERSES, mt_to_web, sbl_prints, web_to_mt  # noqa: E402

VOCAB = {"WARRANT-onset", "WARRANT-close", "WARRANT-rival", "WARRANT-absence", "DISCLOSURE-absence",
         "DISCLOSURE-kq", "DISCLOSURE-mark", "DISCLOSURE-paseq", "DISCLOSURE-note", "DISCLOSURE-device", "QUOTE",
         "ANCHOR"}
ALIASES = {"WARRANT-absence-over-range": "WARRANT-absence"}
QUALIFIED = {"WARRANT-onset", "WARRANT-close", "WARRANT-rival"}
DEVICE_WORD = re.compile(r"samekh|petuchah|setumah|\bpe\b|messenger|utterance|recognition|refrain|word[- ]event|"
                         r"dateline|son of man|transport|paseq|ketiv|qere|K/Q|qinah|colophon|hand|oath|formula|mark",
                         re.I)
REF = r"(rp|sbl|web):Acts\.(\d{1,2})\.(\d{1,3})(?:-Acts\.(\d{1,2})\.(\d{1,3}))?"
ENTRY = re.compile(r"^" + REF + r"(?: = " + REF + r")? \[([A-Za-z-]+)(?::([a-z]+))?\]\s*(.*)$")
SPANV = re.compile(r"Acts\.(\d{1,2})\.(\d{1,3})")
SEAM = re.compile(r"^(\d{1,2})\.(\d{1,3})/(\d{1,2})\.(\d{1,3})\b")
ZONE_WEB = {(c, v) for (c, v) in WEB_VERSES if web_to_mt(c, v) != (c, v)}   # Acts T2 logic change: printed verses
ZONE_MT = {(c, v) for (c, v) in RP_VERSES if mt_to_web(c, v) != (c, v)}     # only; Acts: {} and {(24, 7)}


def chapters():
    inv = json.loads((BK / "verse_inventory.json").read_text(encoding="utf-8"))
    if inv.get("numbering_face") != "WEB":
        raise SystemExit("REFUSED: verse_inventory numbering face is not WEB")
    return {int(k): int(v) for k, v in inv["chapters"].items()}


CH = None


def prev_v(c, v):
    # Acts T2 logic change: the previous WEB verse. CH holds verse_inventory COUNTS, which are not last verse numbers
    # in chapters 8, 15 and 24 (39/40, 40/41, 26/27), and an empty WEB marker (8:37, 15:34, 24:7) is no verse.
    return max((p for p in WEB_VERSES if p < (c, v)), default=None)


def next_v(c, v):
    # Acts T2 logic change: the next WEB verse (see prev_v)
    return min((p for p in WEB_VERSES if p > (c, v)), default=None)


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
            if sbl_bad:                                   # T2 logic change: SBLGNT prints no 24:7, 28:29 or 19:41
                f("an sbl: ref names a verse SBLGNT does not print (SBL_ABSENT, or 19:41, whose words close SBLGNT 19:40); cite it on the rp: or web: face")
                continue
            face_bad = [x for x in ((g[0], g[1], g[2]), (g[0], g[3], g[4]), (g[5], g[6], g[7]), (g[5], g[8], g[9]))
                        if x[0] in ("web", "rp") and x[1]
                        and (int(x[1]), int(x[2])) not in (WEB_VERSES if x[0] == "web" else RP_VERSES)]
            if face_bad:                                  # Acts T2 logic change: WEB prints no 8:37, 15:34, 24:7
                f("a %s: ref names no verse on its face (WEB's 8:37, 15:34 and 24:7 are empty footnote markers; no witness prints 8:37 or 15:34)" % face_bad[0][0])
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
    row = {"decision_id": "T", "span": "Acts.9.10-Acts.9.20", "boundary_evidence_refs": [
        "rp:Acts.9.10 [WARRANT-onset:near] fixture: the onset seam verse",
        "rp:Acts.9.9 [WARRANT-onset:far] fixture: the verse behind the onset",
        "rp:Acts.9.20 [WARRANT-close:near] fixture: the close seam verse",
        "web:Acts.9.21 [WARRANT-close:far] fixture: the verse after the close",
        "rp:Acts.9.12 [WARRANT-rival:near] 9.11/9.12 fixture: a candidate onset inside the span",
        "rp:Acts.9.11 [WARRANT-rival:far] 9.11/9.12 fixture: the verse behind the rival",
        "rp:Acts.9.13 [WARRANT-absence] fixture: an absence inside the span",
        "rp:Acts.9.14 [WARRANT-absence-over-range] alias accepted",
        "this row's pre-wave descriptive entry carries no token"]}
    bad = dict(row, boundary_evidence_refs=[
        "rp:Acts.9.10 [WARRANT-onset:far] mislabelled onset",
        "rp:Acts.9.15 [WARRANT-close:interior] no device named",
        "rp:Acts.9.12 [WARRANT-rival:near] fixture: a rival with no seam pair",
        "rp:Acts.9.12 [WARRANT-rival:far] 9.11/9.12 wrong side",
        "rp:Acts.9.13 [DISCLOSURE-mark:near] qualifier on a disclosure",
        "rp:Acts.9.13 [WARRANT-maybe] unknown token"])
    unq = dict(row, boundary_evidence_refs=["rp:Acts.9.10 [WARRANT-onset] onset"])
    ch_open = {"decision_id": "C", "span": "Acts.9.1-Acts.9.4",
               "boundary_evidence_refs": ["rp:Acts.8.40 [WARRANT-onset:far] fixture: the previous chapter's last verse"]}
    # #e16 tool-order fixtures for the :merge arm (shaped as Ezek rows P03-011, P01-006, P03-012; refs carried by the John and Romans ports' token swaps, each re-checked against Acts' WEB verses, ported)
    fwd = {"decision_id": "P03-011", "span": "Acts.11.11-Acts.11.18",
           "boundary_evidence_refs": ["web:Acts.11.19-Acts.11.21 [WARRANT-rival:merge] 11.18/11.19 forward merge weighed here"]}
    fwd_near = dict(fwd, boundary_evidence_refs=["web:Acts.11.19-Acts.11.21 [WARRANT-rival:near] 11.18/11.19 forward merge weighed here"])
    back = {"decision_id": "P01-006", "span": "Acts.3.16-Acts.3.21",
            "boundary_evidence_refs": ["rp:Acts.3.12-Acts.3.15 [WARRANT-rival:merge] 3.15/3.16 backward extension weighed, declined"]}
    back_short = dict(back, boundary_evidence_refs=["rp:Acts.3.12-Acts.3.14 [WARRANT-rival:merge] 3.15/3.16 backward extension"])
    not_own = {"decision_id": "P03-012", "span": "Acts.11.19-Acts.11.21",
               "boundary_evidence_refs": ["rp:Acts.11.11-Acts.11.18 [WARRANT-rival:merge] 11.10/11.11 merge"]}
    merge_on_close = dict(row, boundary_evidence_refs=["rp:Acts.9.20 [WARRANT-close:merge] not a rival"])
    # Acts (ported from Romans, logic change): offset zero, and no ref here lies in a numbering zone, so none is counted
    zone_row = {"decision_id": "Z", "span": "Acts.4.1-Acts.4.3",
                "boundary_evidence_refs": ["rp:Acts.4.1 [WARRANT-onset:near] fixture: the Greek face of WEB 4:1, the same numerals",
                                           "web:Acts.4.4 [WARRANT-close:far] fixture: the verse beyond the close"]}
    z_flags, z_counts = check_rows([zone_row], "post")
    zone_cases = [("Acts offset zero (ported, logic change): no ref lies in a numbering zone, so none is counted as zone",
                   not z_flags and z_counts["zone_entries_not_derived"] == 0),
                  ("Acts: the crosswalk derives an empty WEB zone and an RP zone of exactly 24:7, RP's separate-file verse", len(ZONE_WEB) == 0 and ZONE_MT == {(24, 7)})]
    # Acts (re-pointed from the predecessor's T2 fixture, logic change): SBLGNT prints no 28:29, so an sbl: entry at
    # 28:29 names no verse on its face
    sbl_row = {"decision_id": "S", "span": "Acts.28.25-Acts.28.31", "boundary_evidence_refs": [
        "sbl:Acts.28.29 [WARRANT-absence] planted: SBLGNT prints no 28:29",
        "rp:Acts.28.29 [WARRANT-absence] the RP face prints 28:29"]}
    s_flags, _ = check_rows([sbl_row], "pre")
    zone_cases.append(("T2 (re-pointed): an sbl: entry at 28:29 is flagged and its rp: twin is not",
                       len(s_flags) == 1 and s_flags[0]["entry"].startswith("sbl:")))
    # Acts (created, logic change): the empty WEB markers, SBLGNT's renumbered 19:41 and RP's separate-file 24:7
    face_row = {"decision_id": "F", "span": "Acts.24.8-Acts.24.12", "boundary_evidence_refs": [
        "web:Acts.24.7 [WARRANT-absence] planted: WEB prints only an empty marker at 24:7",
        "rp:Acts.8.37 [WARRANT-absence] planted: no witness prints 8:37",
        "sbl:Acts.19.41 [WARRANT-absence] planted: SBLGNT has no 19:41",
        "sbl:Acts.19.40 [WARRANT-absence] SBLGNT prints 19:40",
        "rp:Acts.24.7 [WARRANT-onset:far] RP prints 24:7 from its separate file: no WEB verse, so a zone entry"]}
    fz_flags, fz_counts = check_rows([face_row], "pre")
    zone_cases.append(("T2 (created): web 24:7, rp 8:37 and sbl 19:41 are flagged, sbl 19:40 is not, rp 24:7 is a zone entry",
                       sorted(x["entry"].split(" ")[0] for x in fz_flags) == ["rp:Acts.8.37", "sbl:Acts.19.41", "web:Acts.24.7"]
                       and fz_counts["zone_entries_not_derived"] == 1))
    # Acts (created, logic change): the far face across chapter 8's end is 8:40 (8:39 is its COUNT), and an onset
    # after an empty marker has its far face before the marker
    gap_row = {"decision_id": "G", "span": "Acts.8.38-Acts.8.40", "boundary_evidence_refs": [
        "rp:Acts.8.36 [WARRANT-onset:far] the verse behind the onset, past the empty marker 8:37",
        "web:Acts.9.1 [WARRANT-close:far] the verse after chapter 8's last verse, 8:40"]}
    g2_flags, _ = check_rows([gap_row], "post")
    zone_cases.append(("T2 (created): neighbors step over 8:37 and chapter 8 closes at 8:40", not g2_flags))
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
