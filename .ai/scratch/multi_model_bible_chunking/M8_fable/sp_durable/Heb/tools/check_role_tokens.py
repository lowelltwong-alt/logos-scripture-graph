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
is counted, not derived, and its other face is not re-derived by arithmetic. The zone is read from heb_lib's
crosswalk, never typed; Hebrews is IDENTITY numbering (WEB, RP and SBLGNT print the same 303 verses), so both zone
sets are empty. SBL_ABSENT is empty in Hebrews, so the sbl: arm and the web:/rp: arm flag one case between them: a
ref past its face's last verse (13:26, 14:1) names no verse and is flagged (the predecessor's T2 logic changes,
their reason restated).

usage: python check_role_tokens.py <rows.jsonl> [--phase pre|post]
       python check_role_tokens.py --selftest
"""
import json
import re
import sys
from pathlib import Path

BK = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(BK / "tools"))
from heb_lib import LAST_VERSE, MT_LAST_VERSE, mt_to_web, sbl_prints, web_to_mt  # noqa: E402

VOCAB = {"WARRANT-onset", "WARRANT-close", "WARRANT-rival", "WARRANT-absence", "DISCLOSURE-absence",
         "DISCLOSURE-kq", "DISCLOSURE-mark", "DISCLOSURE-paseq", "DISCLOSURE-note", "DISCLOSURE-device", "QUOTE",
         "ANCHOR"}
ALIASES = {"WARRANT-absence-over-range": "WARRANT-absence"}
QUALIFIED = {"WARRANT-onset", "WARRANT-close", "WARRANT-rival"}
DEVICE_WORD = re.compile(r"samekh|petuchah|setumah|\bpe\b|messenger|utterance|recognition|refrain|word[- ]event|"
                         r"dateline|son of man|transport|paseq|ketiv|qere|K/Q|qinah|colophon|hand|oath|formula|mark",
                         re.I)
REF = r"(rp|sbl|web):Heb\.(\d{1,2})\.(\d{1,3})(?:-Heb\.(\d{1,2})\.(\d{1,3}))?"
ENTRY = re.compile(r"^" + REF + r"(?: = " + REF + r")? \[([A-Za-z-]+)(?::([a-z]+))?\]\s*(.*)$")
SPANV = re.compile(r"Heb\.(\d{1,2})\.(\d{1,3})")
SEAM = re.compile(r"^(\d{1,2})\.(\d{1,3})/(\d{1,2})\.(\d{1,3})\b")
ZONE_WEB = {(c, v) for c, n in LAST_VERSE.items() for v in range(1, n + 1) if web_to_mt(c, v) != (c, v)}
ZONE_MT = {(c, v) for c, n in MT_LAST_VERSE.items() for v in range(1, n + 1) if mt_to_web(c, v) != (c, v)}


def chapters():
    inv = json.loads((BK / "verse_inventory.json").read_text(encoding="utf-8"))
    if inv.get("numbering_face") != "WEB":
        raise SystemExit("REFUSED: verse_inventory numbering face is not WEB")
    return {int(k): int(v) for k, v in inv["chapters"].items()}


CH = None


def prev_v(c, v):
    return (c, v - 1) if v > 1 else ((c - 1, CH[c - 1]) if c - 1 in CH else None)


def next_v(c, v):
    return (c, v + 1) if v < CH[c] else ((c + 1, 1) if c + 1 in CH else None)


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
            if sbl_bad:                                   # Heb T2: SBL_ABSENT is empty; only a ref past its chapter's end
                f("an sbl: ref names a verse SBLGNT does not print (in Hebrews a ref past its chapter's end; no face prints it)")
                continue
            face_bad = [x for x in ((g[0], g[1], g[2]), (g[0], g[3], g[4]), (g[5], g[6], g[7]), (g[5], g[8], g[9]))
                        if x[0] in ("web", "rp") and x[1]
                        and not 1 <= int(x[2]) <= (LAST_VERSE if x[0] == "web" else MT_LAST_VERSE).get(int(x[1]), 0)]
            if face_bad:                                  # Heb T2 (the predecessor's, reason restated): past its chapter's end, no verse
                f("a %s: ref names no verse on its face (past its chapter's end, e.g. 13:26 or 14:1)" % face_bad[0][0])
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
    row = {"decision_id": "T", "span": "Heb.9.10-Heb.9.20", "boundary_evidence_refs": [
        "rp:Heb.9.10 [WARRANT-onset:near] fixture: the onset seam verse",
        "rp:Heb.9.9 [WARRANT-onset:far] fixture: the verse behind the onset",
        "rp:Heb.9.20 [WARRANT-close:near] fixture: the close seam verse",
        "web:Heb.9.21 [WARRANT-close:far] fixture: the verse after the close",
        "rp:Heb.9.12 [WARRANT-rival:near] 9.11/9.12 fixture: a candidate onset inside the span",
        "rp:Heb.9.11 [WARRANT-rival:far] 9.11/9.12 fixture: the verse behind the rival",
        "rp:Heb.9.13 [WARRANT-absence] fixture: an absence inside the span",
        "rp:Heb.9.14 [WARRANT-absence-over-range] alias accepted",
        "this row's pre-wave descriptive entry carries no token"]}
    bad = dict(row, boundary_evidence_refs=[
        "rp:Heb.9.10 [WARRANT-onset:far] mislabelled onset",
        "rp:Heb.9.15 [WARRANT-close:interior] no device named",
        "rp:Heb.9.12 [WARRANT-rival:near] fixture: a rival with no seam pair",
        "rp:Heb.9.12 [WARRANT-rival:far] 9.11/9.12 wrong side",
        "rp:Heb.9.13 [DISCLOSURE-mark:near] qualifier on a disclosure",
        "rp:Heb.9.13 [WARRANT-maybe] unknown token"])
    unq = dict(row, boundary_evidence_refs=["rp:Heb.9.10 [WARRANT-onset] onset"])
    ch_open = {"decision_id": "C", "span": "Heb.9.1-Heb.9.4",
               "boundary_evidence_refs": ["rp:Heb.8.13 [WARRANT-onset:far] fixture: the previous chapter's last verse"]}
    # #e16 tool-order fixtures for the :merge arm (shaped as Ezek rows P03-011, P01-006, P03-012; refs carried by the predecessor ports, each checked against Hebrews verse counts, ported; 3:19 ends chapter 3)
    fwd = {"decision_id": "P03-011", "span": "Heb.11.11-Heb.11.18",
           "boundary_evidence_refs": ["web:Heb.11.19-Heb.11.21 [WARRANT-rival:merge] 11.18/11.19 forward merge weighed here"]}
    fwd_near = dict(fwd, boundary_evidence_refs=["web:Heb.11.19-Heb.11.21 [WARRANT-rival:near] 11.18/11.19 forward merge weighed here"])
    back = {"decision_id": "P01-006", "span": "Heb.3.16-Heb.3.19",
            "boundary_evidence_refs": ["rp:Heb.3.12-Heb.3.15 [WARRANT-rival:merge] 3.15/3.16 backward extension weighed, declined"]}
    back_short = dict(back, boundary_evidence_refs=["rp:Heb.3.12-Heb.3.14 [WARRANT-rival:merge] 3.15/3.16 backward extension"])
    not_own = {"decision_id": "P03-012", "span": "Heb.11.19-Heb.11.21",
               "boundary_evidence_refs": ["rp:Heb.11.11-Heb.11.18 [WARRANT-rival:merge] 11.10/11.11 merge"]}
    merge_on_close = dict(row, boundary_evidence_refs=["rp:Heb.9.20 [WARRANT-close:merge] not a rival"])
    # Heb (ported, logic change kept): the same numerals on every face, so no ref lies in a numbering zone and none is counted
    zone_row = {"decision_id": "Z", "span": "Heb.4.1-Heb.4.3",
                "boundary_evidence_refs": ["rp:Heb.4.1 [WARRANT-onset:near] fixture: the Greek face of WEB 4:1, the same numerals",
                                           "web:Heb.4.4 [WARRANT-close:far] fixture: the verse beyond the close"]}
    z_flags, z_counts = check_rows([zone_row], "post")
    zone_cases = [("Heb offset zero (ported, logic change): no ref lies in a numbering zone, so none is counted as zone",
                   not z_flags and z_counts["zone_entries_not_derived"] == 0),
                  ("Heb offset zero: the crosswalk derives an empty zone on each face", len(ZONE_WEB) == 0 == len(ZONE_MT))]
    # Heb (re-pointed from the predecessor's created T2 fixture, logic change): Hebrews has no SBLGNT print gap, so the
    # only ref that names no verse is one past its chapter's end, refused on every face; 13:25 is accepted on every face
    sbl_row = {"decision_id": "S", "span": "Heb.13.20-Heb.13.25", "boundary_evidence_refs": [
        "sbl:Heb.13.26 [WARRANT-absence] planted: no face prints 13:26",
        "rp:Heb.14.1 [WARRANT-absence] planted: the book has no chapter 14",
        "web:Heb.13.26 [WARRANT-absence] planted: no face prints 13:26",
        "sbl:Heb.13.25 [WARRANT-absence] the SBLGNT face prints 13:25",
        "rp:Heb.13.25 [WARRANT-absence] the RP face prints 13:25",
        "web:Heb.13.25 [WARRANT-absence] the WEB face prints 13:25"]}
    s_flags, _ = check_rows([sbl_row], "pre")
    zone_cases.append(("Heb T2: sbl:13.26, rp:14.1 and web:13.26 are flagged and no 13:25 entry is",
                       sorted(x["entry"].split()[0] for x in s_flags) == ["rp:Heb.14.1", "sbl:Heb.13.26", "web:Heb.13.26"]))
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
