"""make_a2_acts.py - Acts strategy a2 reconcile (lane A2, attempt acts_strategy_a2_a1, execution #e2).
claude-opus-5-5, grader_fallback (OW-25), authority OW-48; fix-up round 1 (OW-40). Method modelled on the Romans a2
script (read only, never run). Reads a1 md/plan and the checks C1, C2 (and C2's Stage A reading) by exact path,
asserts every sha256, applies each exact correction count-asserted from the check's own JSON (never retyped), applies
the working answers as count-asserted edits, edits the plan on decoded JSON values only, and writes create-only, LF
only, into OUT. No parent seam and no part boundary moves.
usage: python -B make_a2_acts.py
"""
import hashlib, json, sys
from pathlib import Path

SP = Path(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable")
OUT = Path(r"C:\Users\lowel\AppData\Local\Temp\claude\s\390119292798\scratchpad\acts_p0\lane_A2_e2")
SC = SP / "Acts" / "strategy_candidate"
sys.path.insert(0, str(OUT))
PINS = {
    SC / "book_strategy_Acts.a1.md": "c7cbbd7c96a77aeeab2ae4edb6883b9bbfd8cec031396bf7d281c3856d234c93",
    SC / "strategy_plan_Acts.a1.json": "23e7dd08127025771ea26dbf6173b1b344fd386ad9ac426534fa57dc6dcc7b0e",
    SC / "checks" / "strategy_check_c1.json": "c261f715cebe4339b98ff12cd8025b89f52bab236dd8116fdb0dac23fa9c2214",
    SC / "checks" / "strategy_check_c2.json": "f4d9eeab0cfd953720417c4575e461f42ba0bc764d3d5f1043d510644aee2ed2",
    SC / "checks" / "c2_independent_reading.json": "8b121395465e848dcd94f66659b56755854e2cbba03176a7ba7caab074f308eb",
    SP / "Acts" / "Acts_rp.txt": "ec19d4afc3a3d5b0005afb97d8c3e0d36d25f12f4efa80d5034d5a33a50dbd82",
    SP / "Acts" / "Acts_sbl.txt": "8460ad4a9c9a79e5b68f5fad3b4a3eb961f5fc69fcc4c64f13b2d68911433528",
    SP / "Acts" / "Acts_web_clean.txt": "d7414d13711c5e00a98641491a0802c68c494c6108952864ec226ff8f436da3d",
    SP / "Acts" / "pmarks_Acts.json": "17a662367910d67169866f4c7fcacb11a8341e1a37f2f8f1cf04ebf3e28952d3",
    SP / "Acts" / "tools" / "acts_lib.py": "d0c992866785af40e750ee6c5179f91dd8ab7cc5842f995be326b2a0b9a0525c",
    SP / "campaign" / "hardness_batch_02.json": "7d3220fea2c92e6ed1eb533bcc7fb365c2b1276e8ef22ace607d61544995c133",
}
sha = lambda b: hashlib.sha256(b).hexdigest()  # noqa: E731
verified = {}
for p, want in PINS.items():
    got = sha(p.read_bytes())
    assert got == want, ("HARD STOP: digest differs", str(p), got)
    verified[p.name] = got

A1_MD_BYTES = (SC / "book_strategy_Acts.a1.md").read_bytes()
A1_PLAN_BYTES = (SC / "strategy_plan_Acts.a1.json").read_bytes()
md = A1_MD_BYTES.decode("utf-8")
MD_A1 = md
plan = json.loads(A1_PLAN_BYTES.decode("utf-8"))
c1 = json.loads((SC / "checks" / "strategy_check_c1.json").read_text(encoding="utf-8"))
c2 = json.loads((SC / "checks" / "strategy_check_c2.json").read_text(encoding="utf-8"))
c2r = json.loads((SC / "checks" / "c2_independent_reading.json").read_text(encoding="utf-8"))
hardness = json.loads((SP / "campaign" / "hardness_batch_02.json").read_text(encoding="utf-8"))


def dump_plan(o):
    """The a1 plan's own format, MEASURED by probe_plan.py: indent 1, ensure_ascii False, one trailing LF."""
    return (json.dumps(o, ensure_ascii=False, indent=1) + "\n").encode("utf-8")


assert dump_plan(plan) == A1_PLAN_BYTES, "HARD STOP: re-serialising the a1 plan unchanged does not reproduce its bytes"


def walk(o, fn):
    if isinstance(o, dict):
        return {k: walk(v, fn) for k, v in o.items()}
    if isinstance(o, list):
        return [walk(v, fn) for v in o]
    return fn(o) if isinstance(o, str) else o


def plan_count(o, s):
    n = [0]
    walk(o, lambda x: n.__setitem__(0, n[0] + x.count(s)) or x)
    return n[0]


EDITS = []          # every explicit (non-exact) edit, with its source


def rep(find, new, src, count=1):
    """Count-asserted md edit."""
    global md
    n = md.count(find)
    assert n == count, ("md edit", src, n, find[:80])
    md = md.replace(find, new)
    EDITS.append({"file": "md", "source": src, "find_prefix": find[:70], "count": n})


def prep(find, new, src, count=1):
    """Count-asserted edit on the plan's decoded string values only."""
    global plan
    n = plan_count(plan, find)
    assert n == count, ("plan edit", src, n, find[:80])
    plan = walk(plan, lambda x: x.replace(find, new))
    EDITS.append({"file": "plan", "source": src, "find_prefix": find[:70], "count": n})


# ==== PART 1: the exact corrections, from the checks' own JSON ====
exact_applied = []
for lane, chk in (("C1", c1), ("C2", c2)):
    for d in chk["defects"]:
        e = d.get("exact_correction")
        if not e:
            continue
        assert e["file"].endswith("book_strategy_Acts.a1.md"), (lane, d["id"], e["file"])
        n_a1 = MD_A1.count(e["find"])
        assert n_a1 == 1, ("HARD STOP: exact correction matches %d times in a1 as given" % n_a1, lane, d["id"])
        n = md.count(e["find"])
        assert n == 1, ("correction no longer matches after an earlier one", lane, d["id"], n)
        md = md.replace(e["find"], e["replace"])
        exact_applied.append({"check": lane, "id": d["id"], "find_prefix": e["find"][:70], "applied": True})
assert len(exact_applied) == 18, len(exact_applied)   # C1: D02-D07, D09, D10 (8); C2: C, D, F, R2-R4, R6-R9 (10)
ORDER_NOTE = ("C1's eight then C2's ten, in each file's order. No two find strings overlap: each matched exactly once "
              "in a1 as given and again at its turn. Working answers that touch corrected text (C2 A after C2 D at the "
              "section 6 rows line; C2 E after C2 R6 at section 8 item 6; C1 D01 after C2 R7 at section 8 item 7; C1 "
              "D08 after C1 D05-D07 in section 1) are applied after the corrections, on the corrected text.")

import measure_a2_acts as M  # noqa: E402  (lane A2's own measuring script, named at every claim it backs)
MEAS = M.run()
WA = "working answer, claude-opus-5-5, grader_fallback (OW-25); not Fable's ruling"
working_answers, rivals_named, silent_seams, regions_added = [], [], [], []
disagreements, findings, fable_added = [], [], []


def opts(chk, did):
    return next(d for d in chk["defects"] if d["id"] == did)["judgement"]["options"]


def rp_head(ref, n):
    c, v = (int(x) for x in ref.split(":"))
    return "RP %s «%s»" % (ref, M.head(M.RP[(c, v)], n))


# ==== PART 2: C1 D01 and C1 D08 ====
SH = MEAS["shifts"]
PAIRS = [s["pair"] for s in SH]
STRICT = [s["pair"] for s in SH if s["strict"]]
ALIGNED = [s["pair"] for s in SH if not s["strict"]]
assert PAIRS == ["2:10/2:11", "2:47/3:1", "3:19/3:20", "5:39/5:40", "13:32/13:33", "13:38/13:39", "24:18/24:19"], PAIRS
assert len(STRICT) == 4 and "25:7/25:8" not in PAIRS + MEAS["one_word_crossings"]
both_list = lambda xs: ", ".join(xs[:-1]) + " and " + xs[-1]  # noqa: E731
DEF = ("Definition (a2, C1 D01; %s): an adjacent pair is two verses consecutive in RP's verse order that RP and SBLGNT "
       "both print, and it is a verse-division shift when, after the skeleton words of the pair are aligned between "
       "the two witnesses, at least two aligned identical words stand on opposite sides of the verse boundary. Under "
       "that definition the two Greek witnesses divide seven adjacent pairs differently (MEASURED by "
       "measure_a2_acts.py, lane A2): four exactly, the moved words being the whole tail of one witness's verse and "
       "the whole head of the other's next verse (%s), and three after alignment, with a variant inside the moved run "
       "(%s). 25:7/25:8 does not meet the definition, because no aligned word crosses its boundary: it is a "
       "boundary-adjacent word-order variant, kept in the table and labelled outside the count. Pairs with one "
       "crossing word (%s) fall below the definition. Lane S's count of eight (s05_shifts.py) included 25:7/25:8."
       ) % (WA, both_list(STRICT), both_list(ALIGNED), both_list(MEAS["one_word_crossings"]))
rep("The two Greek witnesses divide eight adjacent pairs differently (MEASURED by s05_shifts.py: at least two words "
    "that one witness prints at the end of a verse and the other at the head of the next).", DEF, "C1 D01")
rep("| a two-word variant, not a clean shift |", "| a two-word word-order variant, not a shift: outside the count "
    "(a2, C1 D01) |", "C1 D01")
rep("- the eight verse-division shifts (§3);", "- the seven verse-division shifts and the 25:7/25:8 boundary-adjacent "
    "variant (§3);", "C1 D01")
rep("belongs to one of the eight shift pairs discloses", "belongs to one of the seven shift pairs (or to the 25:7/25:8 "
    "boundary-adjacent variant) discloses", "C1 D01")
rep("That list must first be pinned (phase0_defects).", "That list must first be pinned (phase0_defects); until a "
    "Phase 0 file pins it, the measured list is lane A2's a2_measure.json (measure_a2_acts.py).", "C1 D01")
R7_LIST = "(" + ", ".join(PAIRS) + ", 25:7/25:8), disclosing"
rep(R7_LIST, "(" + ", ".join(PAIRS) + "; and the 25:7/25:8 boundary-adjacent variant), disclosing",
    "C1 D01 on C2 R7's corrected text")
prep("the eight verse-division shifts between RP and SBLGNT", "the seven verse-division shifts between RP and SBLGNT "
     "(re-measured in a2 by measure_a2_acts.py) and the 25:7/25:8 boundary-adjacent variant listed with them",
     "C1 D01")
working_answers.append({
    "check": "C1", "id": "C1-D01",
    "evidence": "measure_a2_acts.py over Acts_rp.txt and Acts_sbl.txt: " + json.dumps(SH, ensure_ascii=False) +
                "; one-word crossings " + ", ".join(MEAS["one_word_crossings"]) + "; 25:7/25:8 has no crossing word",
    "options": opts(c1, "C1-D01"),
    "taken": "(a): say seven, state the alignment definition, keep 25:7/25:8 as a separately labelled boundary-adjacent "
             "variant outside the count. The third option (pin the list in a Phase 0 file) is recorded as a finding, "
             "because lane A2 writes only in OUT.",
    "why": "The re-measure under a stated definition finds seven, as C1 did by a different script; widening the "
           "definition to reach 25:7/25:8 (option b) would admit a word-order variant that moves no word across the "
           "boundary in alignment, and would blur the C9 disclosure duty.",
    "edits": ["§3 shift paragraph", "§3 table row 25:7/25:8", "§2 disclosure list", "§10 C9 (two lines)",
              "§8 item 7 (C2 R7's corrected list)", "plan for_fable_end_review item 6 question"]})
findings.append("C1 D01: the measured shift list is not yet pinned in a Phase 0 file (C9's check needs it); lane A2 "
                "can only leave it in OUT/a2_measure.json.")

# C1 D08: every MEASURED claim that named no script is backed by measure_a2_acts.py or lowered to REPORTED.
C, DF, T = MEAS["checks"], MEAS["differs"], MEAS["tallies"]
assert MEAS["union_notice_sweeps"] == ["2:41", "2:47", "4:4", "5:14", "5:36", "6:7", "7:17", "9:31", "10:48", "11:21",
                                       "11:24", "12:24", "13:36", "16:5", "19:20"]
assert MEAS["last_word_28_31"] == "ακωλυτωσ" and not MEAS["growth_in_28_31"]
assert MEAS["stem_διακονι"] == ["1:17", "1:25", "6:1", "6:4", "11:29", "12:25", "20:24", "21:19"]
assert MEAS["eschatou_tes_ges"] == ["1:8", "13:47"] and MEAS["judea_and_samaria_web_phrase"] == ["1:8", "8:1"]
assert MEAS["judea_and_samaria_rp"] == ["1:8", "8:1", "9:31"] and all(C.values()), C
assert [k for k, v in DF.items() if not v] == ["9:7"], DF
assert MEAS["growth_rp"] == MEAS["growth_sbl"] == ["6:7", "12:24", "19:20"]
assert MEAS["churches_rp"] == MEAS["churches_sbl"] == ["9:31", "16:5"] and MEAS["diasparentes"] == ["8:4", "11:19"]
assert MEAS["podas_apostolon"] == ["4:35", "4:37", "5:2"]
assert (T["rp_starts"], len(T["rp_mid"]), T["web_starts"], T["web_starts_printed"], T["web_mid"], T["overlap"],
        T["rp_only"], T["web_only_printed"], T["sign_verses"], T["diff_verses"], T["sign_no_diff"], T["diff_no_sign"],
        T["fn_verses"], len(T["fn_on_empty"])) == (100, 10, 271, 270, 22, 81, 19, 189, 677, 689, 42, 54, 60, 3), T
SA = next(ln for ln in md.split("\n") if ln.startswith("| SPEECH_ADDRESS |")).split("|")[2].split()
SA_AT_START = [v for v in SA if v in {p["start"] for p in plan["parents"]}]
assert SA_AT_START == ["28:17"], SA_AT_START
P_OF = lambda ref: next(p["id"] for p in plan["parents"] if M.k(p["start"]) <= M.k(ref) <= M.k(p["end"]))  # noqa
assert {P_OF(x) for x in ("17:31", "17:32", "17:33", "17:34")} == {"P25"}
WE = MEAS["rp_27_1_first_plural"][0]
BY = "MEASURED by measure_a2_acts.py"
D08 = [  # (find, replace, also in plan)
    ("(MEASURED sweeps, false hits removed: 5:36, 7:17, 10:48 and 13:36)", "(" + BY + ": the union of the growth-"
     "formula and churches sweeps with the stem sweeps προσετ-, ἐπληθυν- and ἀριθμ- over RP gives these eleven and "
     "four more; that 5:36, 7:17, 10:48 and 13:36 are false hits is INFERRED)", False),
    ("it ends on ἀκωλύτως (MEASURED).", "it ends on ἀκωλύτως (" + BY + ": the last skeleton word of RP 28:31).", False),
    ("(MEASURED; it also stands at 1:17,", "(" + BY + "; it also stands at 1:17,", False),
    ("occurs only at 1:8 and 13:47 (MEASURED)", "occurs only at 1:8 and 13:47 (" + BY + ", as are the WEB phrase and "
     "the three RP verses naming both regions)", False),
    ("only one stands at a parent start, 28:17 (MEASURED)", "only one stands at a parent start, 28:17 (" + BY +
     " against the plan's parent starts)", False),
    ("(MEASURED hits; narrator use INFERRED)", "(REPORTED: lane S's s03 hits, a script not pinned to lane A2; check C1's "
     "we_overlay reports the same four runs; narrator use INFERRED)", False),
    ("where SBLGNT reads the pronoun (MEASURED)", "where SBLGNT reads the pronoun (" + BY + ")", False),
    ("at the end of its 19:40 (MEASURED)", "at the end of its 19:40 (" + BY + ")", True),
    ("RP and WEB print it; SBLGNT does not (MEASURED).", "RP and WEB print it; SBLGNT does not (" + BY + ").", True),
    ("(MEASURED by slicing):", "(MEASURED by slicing; zone presence re-measured by measure_a2_acts.py and every slice "
     "re-checked by check_a2_acts.py):", False),
    ("carry no sign (MEASURED).", "carry no sign (" + BY + ", by set arithmetic on pmarks_Acts.json's sign-site and "
     "difference lists).", False),
    ("**Tallies** (MEASURED from pmarks_Acts.json;", "**Tallies** (" + BY + " from pmarks_Acts.json's lists;", False),
    ("(MEASURED in both witnesses)", "(" + BY + " in both witnesses)", False),
    ("9:31 churches notice (MEASURED).", "9:31 churches notice (" + BY + ").", False),
    ("The resumptive phrase of 8:4 (MEASURED);", "The resumptive phrase of 8:4 (" + BY + ": at 8:4 and 11:19 only);",
     False),
    ("12:24 growth notice with λόγος and ηὔξανεν (MEASURED).", "12:24 growth notice with λόγος and ηὔξανεν (" + BY +
     ").", False),
    ("(the stem διακονι- at 11:29 and 12:25, MEASURED)", "(the stem διακονι- at 11:29 and 12:25, " + BY + ", which finds "
     "it in eight verses in all; the closing reading is INFERRED)", False),
    ("16:5 churches notice (MEASURED).", "16:5 churches notice (" + BY + ").", False),
    ("19:20 growth notice with λόγος and ηὔξανεν (MEASURED).", "19:20 growth notice with λόγος and ηὔξανεν (" + BY +
     ").", False),
    ("Decision to sail; first-person plural resumes (MEASURED).", "Decision to sail; RP 27:1 holds the first-person "
     "plural «" + WE + "» (" + BY + "); that the narrator's first person resumes here is INFERRED.", False),
    ("(MEASURED token difference)", "(" + BY + ": SBLGNT's skeleton is the longer)", True),
    ("at 4:35, 4:37 and 5:2 (MEASURED)", "at 4:35, 4:37 and 5:2 (" + BY + ")", True),
    ("(names; MEASURED)", "(names; each difference " + BY + ", its kind INFERRED)", True),
    ("at 22:9 RP adds a clause (MEASURED)", "at 22:9 RP adds a clause (" + BY + ")", True),
    ("The 13:32/13:33 verse-division shift (MEASURED)", "The 13:32/13:33 verse-division shift (" + BY + ")", True),
    ("differ in a verb's number (MEASURED)", "differ in a verb (" + BY + "; that the difference is the verb's number "
     "is INFERRED)", True),
    ("into a short 15:18 (MEASURED)", "into a short 15:18 (" + BY + ")", True),
    ("'of Jesus' in SBLGNT only; MEASURED)", "'of Jesus' in SBLGNT only; " + BY + ")", True),
    ("in the same parent (MEASURED, §5 check)", "in the same parent (" + BY + " over the plan's parents)", True),
    ("is absent from SBLGNT (MEASURED)", "is absent from SBLGNT (" + BY + ")", True),
    ("reads 'of God' (MEASURED)", "reads 'of God' (" + BY + ")", True),
    ("differ in the infinitive (MEASURED)", "differ in the infinitive (" + BY + ")", True),
    ("at 28:16 RP reads more (MEASURED)", "at 28:16 RP reads more (" + BY + ")", True),
    ("28:31 carries no growth formula (MEASURED)", "28:31 carries no growth formula (" + BY + ")", True),
    ("(the farewell in RP only, MEASURED)", "(the farewell in RP only, " + BY + ")", False),
    ("- Its speeches cite scripture at length (MEASURED sweeps).", "- Its speeches cite scripture at length (the ten "
     "CITATION formula verses are EXTRACTED, §2; the length is REPORTED by lane S from its sweeps, which are not "
     "pinned to lane A2).", False),
]
assert len(D08) == 36
for f, n, in_plan in D08:
    rep(f, n, "C1 D08")
    if in_plan:
        prep(f, n, "C1 D08 (plan text mirrors the md)")
rep("gen_strategy.py).\n- EXTRACTED", "gen_strategy.py). In a2, a claim marked \"MEASURED by measure_a2_acts.py\" was "
    "re-made by lane A2's own script from the pinned witness files, pmarks_Acts.json and the plan (C1 D08); a claim "
    "naming a lane-S script keeps that name, and lane S's scripts are not pinned to lane A2.\n- EXTRACTED", "C1 D08")
working_answers.append({
    "check": "C1", "id": "C1-D08", "evidence": "C1's own list of 36 lines (c1_s07_audit.py); every claim re-made by "
    "measure_a2_acts.py and asserted in make_a2_acts.py, except two lowered to REPORTED (line 39 hits, line 481)",
    "options": opts(c1, "C1-D08"),
    "taken": "(a), with lane A2's own script named, because lane S's scripts are not pinned to this lane; two claims "
             "lowered to REPORTED with the source named; no claim re-tiered EXTRACTED except the CITATION count, which "
             "already reads the inventory.",
    "why": "The brief binds: name a script this lane can re-run, or lower to REPORTED; never leave MEASURED unbacked.",
    "edits": ["36 claim tags", "tier legend"]})

# ==== PART 3: C1 D11; C2 A, B, E, H ====
def src_slice(ref, skel):
    c, v = (int(x) for x in ref.split(":"))
    s = M.slice_phrase(M.RP[(c, v)], skel.split())
    return ("RP %s «%s»" % (ref, s)) if s else None


SRC = [("2:16", "του προφητου ιωηλ"), ("2:25", "δαυιδ γαρ λεγει"), ("8:28", "τον προφητην ησαιαν"),
       ("13:33", "εν τω ψαλμω τω δευτερω"), ("15:15", "οι λογοι των προφητων"), ("28:25", "δια ησαιου του προφητου"),
       ("1:20", "εν βιβλω ψαλμων"), ("2:34", "ου γαρ δαυιδ"), ("7:42", "εν βιβλω των προφητων"),
       ("7:48", "ο προφητησ λεγει"), ("23:5", "γεγραπται γαρ")]
SRC_Q = [(r_, src_slice(r_, s_)) for r_, s_ in SRC]
unsliced = [r_ for r_, q in SRC_Q if not q]
if unsliced:
    findings.append("C1 D11: no source words sliced at %s (the skeleton phrase did not match RP)" % unsliced)
SRC_TXT = "; ".join(q for _, q in SRC_Q if q)
rep("and 13:32's words are disclosed under the shift.\n", "and 13:32's words are disclosed under the shift.\n"
    "  - Not exhaustive (a2, C1 D11; " + WA + "). The inventory's other CITATION formula verses (1:20, 2:34, 7:42, "
    "7:48, 23:5) have no extent fixed here. For each, and for any quotation this list misses, the row argues the "
    "extent from the speech's own signals (the formula, the speaker's resumption, a renewed address) and weighs the "
    "rival extents from both sides. The preferred default is that a quotation stays in one row with its formula "
    "verse; a writer may depart from it with stated evidence. The six spans above are containment defaults of the "
    "same kind and fix no row's first or last verse. Each row records the source the text itself names, quoted from "
    "RP, never a source the text does not name: " + SRC_TXT + ". 23:5 names no source.\n", "C1 D11")
working_answers.append({
    "check": "C1", "id": "C1-D11", "evidence": "C1's inventory CITATION_PAIRS (10) and same_parent_spans; source words "
    "sliced by make_a2_acts.py from Acts_rp.txt: " + SRC_TXT, "options": opts(c1, "C1-D11"),
    "taken": "(b), with the sources the text names added as sliced RP words; no new extent fixed (the brief bars "
             "pre-deciding rows).",
    "why": "Option (a) would fix five more quotation extents, which pre-decides rows; (b) names the evidence and the "
           "default and leaves the extent to the rows.", "edits": ["§10 C4 (new line)"]})

# C2 A: the speech-end question becomes a working default with its rival named.
RIV_A = ("the reaction or interruption verse closes the speech row, as the audience-reaction close the hardness entry "
         "names (2:37-41, 7:54-60, 13:42-52, 17:32-34; REPORTED)")
rep("  - The reaction or interruption opens the next row in the same parent. Exception:",
    "  - Working default (a2, C2 A; " + WA + "): the reaction or interruption opens the next row in the same parent. "
    "Rival, weighed by the row from both sides: " + RIV_A + ". A writer may depart from the default with stated "
    "evidence, and no row seam falls inside a verse. Exception:", "C2 A on C2 D's corrected text")
rep("  - Pattern: 4:1, 10:44, 22:22 and 26:24 (the interruptions) are each the first verse of a row. A speech row "
    "opens at the verse holding its introduction and address.",
    "  - Pattern (working default, a2, C2 A and B): at each interruption verse (4:1, 10:44, 22:22, 26:24) and each "
    "reaction verse (2:37, 7:54, 13:42, 17:32) the row weighs two rivals from both sides: the verse closes the speech "
    "row, or it opens the next row. The default is that it opens the next row; a writer may depart from it with "
    "stated evidence, and no row seam falls inside a verse. A speech row's first verse is argued as §2 rule 4 states.",
    "C2 A, C2 B")
prep("Yes as a working convention (C3).", "As a working default only (C3 as revised in a2 by C2 A): the interruption "
     "or reaction verse opens the next row unless the row argues, with stated evidence, for the rival that it closes "
     "the speech row (the audience-reaction close the hardness entry names).", "C2 A")
prep("lie in one parent (MEASURED).", "lie in one parent (MEASURED by lane S's gen_strategy.py; check C1 re-measured "
     "it).", "C1 D08 in the plan's item 4")
working_answers.append({
    "check": "C2", "id": "A", "evidence": "md §6 rows line and §10 C3 (a1 lines 292, 408); hardness entry "
    "boundary_risk 'speeches must be cut with their narrative frame and audience-reaction close'; C1 same_parent_pairs "
    "(12 of 12 in one parent)", "options": opts(c2, "A"),
    "taken": "the first option's two-rival wording, with a stated default (opens the next row) that a writer may "
             "depart from; also named in the plan's item 4 working answer (the second option's point).",
    "why": "The brief bars pre-deciding rows; naming the rival and stating the default keeps C3's checkable shape.",
    "edits": ["§6 rows line", "§10 C3 pattern", "plan for_fable_end_review item 4"]})

# C2 B: the speech row's first verse, where introduction and address stand in different verses.
B_NEW = ("The 7:2 address is mid-verse. The speech row opens at 7:1 (the high priest's question that the speech "
         "answers) or at 7:2 (the frame verb and the address); the default is 7:2, which a writer may depart from with "
         "stated evidence, arguing from both sides (a2, C2 B).")
rep("The 7:2 address is mid-verse (row opens at 7:2).", B_NEW, "C2 B")
prep("The 7:2 address is mid-verse (row opens at 7:2).", B_NEW, "C2 B (scrutiny target mirrors the md)")
RULE4 = "and a mid-verse address never splits a verse."
RULE4_NEW = (RULE4 + " Where the introduction, or the question a speech answers, stands in the verse before the "
             "address (7:1/7:2, 13:15/13:16, 21:40/22:1, 26:1/26:2), the row argues its first verse from both sides; "
             "the default is the verse holding the frame verb that introduces the speech (7:2, 13:16, 21:40, 26:1), "
             "which a writer may depart from with stated evidence (a2, C2 B; " + WA + ").")
rep(RULE4, RULE4_NEW, "C2 B")
if plan_count(plan, RULE4) == 1:
    prep(RULE4, RULE4_NEW, "C2 B (cal_no_onset rule 4)")
DEV_OLD = "The speech row opens at the verse that holds the narrative introduction and the address (7:2, 13:16, 15:7, 15:13);"
DEV_NEW = ("By default the speech row opens at the verse that holds the narrative introduction and the address (7:2, "
           "13:16, 15:7, 15:13); where a question or frame stands in the verse before (7:1/7:2, 13:15/13:16), the row "
           "argues its first verse from both sides (a2, C2 B);")
rep(DEV_OLD, DEV_NEW, "C2 B (device review item, md)")
prep(DEV_OLD, DEV_NEW, "C2 B (device review item, plan)")
FRAME = [src_slice(r_, s_) for r_, s_ in (("7:1", "ειπεν δε ο αρχιερευσ"), ("7:2", "ο δε εφη"),
                                           ("13:16", "αναστασ δε παυλοσ"), ("26:1", "τοτε ο παυλοσ απελογειτο"))]
working_answers.append({
    "check": "C2", "id": "B", "evidence": "a1 md line 308 and plan scrutiny target 6:1-8:3; §2 rule 4; device review "
    "item SPEECH_ADDRESS mid-verse; RP slices: " + "; ".join(q for q in FRAME if q), "options": opts(c2, "B"),
    "taken": "the first option's two-rival wording for 7:1/7:2 and for 13:15/13:16, 21:40/22:1 and 26:1/26:2 in rule 4, "
             "with a stated default (the frame-verb verse) a writer may depart from.",
    "why": "The a1 rule ('the verse that holds its introduction and address') does not cover the four split cases; "
           "the default fixes no span, and both rivals are named.",
    "edits": ["§7 6:1-8:3 disposition (md and plan)", "§2 rule 4 (md, and plan if it carries the rule)",
              "§2 device item SPEECH_ADDRESS mid-verse (md and plan)"]})

# C2 E: tradition attribution only where the hardness entry names a tradition (REPORTED), neutrally.
def find_acts(o):
    if isinstance(o, dict):
        if o.get("book") == "Acts" and "evidence" in o:
            return o
        o = list(o.values())
    if isinstance(o, list):
        for x in o:
            got = find_acts(x)
            if got:
                return got
    return None


HE = find_acts(hardness)
ECC = HE["evidence"]["ecclesial_contestedness"]
for name in ("Oneness", "Restorationist", "Pentecostal", "cessationist", "Orthodox", "Jehovah's Witnesses",
             "primacy", "elders equal bishops", "struggles with morally", "apokatastasis", "show of hands"):
    assert name in ECC, name
NT = " (no tradition named)"
rep("Each is reported neutrally and attributed to its tradition, and none is adjudicated or allowed to move a seam:",
    "Each is reported neutrally, and none is adjudicated or allowed to move a seam. A tradition is named only where the "
    "hardness entry names one (REPORTED); where no staged or reported source names one, a row says so rather than "
    "supplying one (OW-35). The names below are the hardness entry's own (a2, C2 E; " + WA + "):", "C2 E")
E_LINES = [
    ("regeneration, the formula and the infant-baptism debate;", "regeneration, the formula and the infant-baptism "
     "debate; the hardness entry names Oneness (the formula) and Restorationist readings of 2:38, and names no "
     "tradition for regeneration or for the infant-baptism debate;"),
    ("readings of the Spirit, and 8:14-17 as a confirmation locus;", "readings of the Spirit (the hardness entry's "
     "names), and 8:14-17 as a confirmation locus" + NT + ";"),
    ("- 1:15-26 and 14:23: succession and appointment;", "- 1:15-26 and 14:23: succession, and election by show of "
     "hands against ordination" + NT + ";"),
    ("- 6:1-6: the diaconate;", "- 6:1-6: the diaconate" + NT + ";"),
    ("- 15:1-29: the decree, its blood clause and James's role;", "- 15:1-29: the decree; the hardness entry reports "
     "its blood prohibition as kept by the Orthodox and others and cited by Jehovah's Witnesses on transfusion, and "
     "James's role beside Peter's in primacy debates (no tradition named for those debates);"),
    ("- 20:7: Sunday;", "- 20:7: Sunday" + NT + ";"),
    ("and \"his own blood\";", "and \"his own blood\"; the hardness entry's phrase is elders equal bishops" + NT + ";"),
    ("- 13:48: predestination;", "- 13:48: predestination" + NT + ";"),
    ("- 2:42-47 and 4:32-35: the community of goods;", "- 2:42-47 and 4:32-35: the community of goods" + NT + ";"),
    ("\n- 5:1-11;\n", "\n- 5:1-11: reported by the hardness entry as a passage the Church struggles with morally" +
     NT + ";\n"),
    ("- 3:21: restoration;", "- 3:21: restoration (apokatastasis; no tradition named);"),
    ("- 17:22-31: natural theology.", "- 17:22-31: natural theology" + NT + "."),
]
for f, n in E_LINES:
    rep(f, n, "C2 E")
rep("A contested reading is reported neutrally and attributed to its tradition; a row never adjudicates one",
    "A contested reading is reported neutrally and attributed to a tradition only where the hardness entry names one "
    "(REPORTED), and is otherwise marked as unattributed; a row never adjudicates one", "C2 E on C2 R6's corrected text")
working_answers.append({
    "check": "C2", "id": "E", "evidence": "hardness_batch_02.json Acts ecclesial_contestedness (lines 242-278): it "
    "names Oneness, Restorationist, Pentecostal, cessationist, Orthodox and Jehovah's Witnesses and no other "
    "tradition; no reception source is staged (OW-35)", "options": opts(c2, "E"),
    "taken": "the first option: name a tradition only where the hardness entry names one, mark the rest unattributed.",
    "why": "Staging a reception source (second option) is outside this pass; keeping the sentence (third) would "
           "leave a promise the record cannot keep. Adopts no position.",
    "edits": ["§4 reception sentence", "§4 twelve reading lines", "§8 item 6 (C2 R6's corrected text)"]})

# C2 H: part loads re-measured from this record's own lists; no part boundary moves (brief).
import re  # noqa: E402


def piece_starts(t):
    t = re.sub(r"\([^)]*\)", "", t)
    return [re.match(r"\s*(\d+:\d+)", p).group(1) for p in re.split(r"[/;]", t) if re.match(r"\s*\d+:\d+", p)]


def region_starts(text, head, stop, shift_firsts):
    blk = text.split(head, 1)[1].split(stop, 1)[0]
    out = []
    for b in re.findall(r"^- \*\*(.+?)\*\*", blk, re.M):
        if "verse-division shifts" in b:
            out += shift_firsts
        else:
            out += [m.group(1) for m in re.finditer(r"(\d+:\d+)(?:[-/](?:\d+:)?\d+)?", b)]
    return out


TGT = [s for t in plan["scrutiny_targets"] for s in piece_starts(t["target"])]
ZON = ["%s:%s" % tuple(z["ref"].split(".")[1:]) for z in plan["zone_dispositions"]]
A1_SHIFT_FIRSTS = [p.split("/")[0] for p in PAIRS] + ["25:7"]
REG_A1 = region_starts(MD_A1, "**Regions found by this lane:**", "\n\n## ", A1_SHIFT_FIRSTS)
LOAD_A1 = M.part_load(plan, TGT, REG_A1, ZON)

# ==== PART 4: C2 rivals, silent seams, regions; then the H text; for_fable_end_review; version note ====
TAG = " Rival recorded (a2, C2): "
RIVALS = [
    ("16:5/16:6", "either is a travel notice. RP pilcrow 16:6. |", "the notice falls inside one running journey "
     "(16:1-10), and the stronger onsets are the vision and the sailing, " + rp_head("16:9", 4) + " and " +
     rp_head("16:11", 4) + ". The rows weigh it; the parent seam stands."),
    ("18:23/18:24", "seam stays inside P26 for the rows. |", "18:28/19:1, where 19:1 returns to Paul with a time link "
     "to Apollos, " + rp_head("19:1", 5) + ". The text links 18:24-28 with 19:1-7 through John's baptism (18:25, "
     "19:3; C2's reading, INFERRED), which supports this parent."),
    ("19:7/19:8", "Paul enters the synagogue; RP pilcrow 19:8. |", "the seam at 18:28/19:1 instead, since 19:7 is a "
     "head-count close and 19:8 keeps place and protagonist. The parent seam stands; the rows weigh it."),
    ("19:20/19:21", "resolve for Jerusalem and Rome; RP pilcrow 19:21. |", "19:22/19:23, since the resolve looks back "
     "('after these things had ended') and 19:23 returns to Ephesus, " + rp_head("19:23", 6) + "."),
    ("21:16/21:17", "Arrival at Jerusalem; RP pilcrow 21:17. |", "21:14/21:15, where " + rp_head("21:15", 5) +
     " tells the going-up before the arrival. The rows weigh it."),
    ("23:11/23:12", "new actors (the plotters); RP pilcrow 23:12. |", "23:10/23:11, the Lord's night appearance read as "
     "a hinge or as the opener of what follows, against this record's reading of 23:11 as a close; no rule here says "
     "whether an appearance may close a unit (for_fable_end_review)."),
]
for seam, anchor, text in RIVALS:
    rep(anchor, anchor[:-2] + TAG + text + " |", "C2 rival at " + seam)
    rivals_named.append({"seam": seam, "rival": text})

SILENT = [("15:30", "P20", 5, "the envoys' arrival completes the commission of 15:22-29: the letter is delivered and "
           "read at Antioch as the council's outcome"),
          ("17:10", "P24", 5, "the night departure to Beroea; Thessalonica and Beroea are joined by the pursuit from "
           "Thessalonica (17:13)"),
          ("19:1", "P27", 5, "the return to Paul at Ephesus, tied by time to Apollos; John's baptism (18:25, 19:3) "
           "joins 18:24-28 to 19:1-7"),
          ("19:23", "P29", 6, "'about that time' ties the riot to the stay in Asia of 19:22, inside the frame of the "
           "resolve"),
          ("28:11", "P40", 5, "the last leg, after three months, carries the Malta stay on to the arrival in Rome "
           "(28:16)")]
for ref, pid, n, why in SILENT:
    assert P_OF(ref) == pid, (ref, P_OF(ref))
BLOCK = ("**Frame changes inside parents** (a2, from check C2's own reading; " + WA + "). The parent criterion (a change "
         "of time, place, cast or audience) is also met at five verses that open no parent. A parent may hold several "
         "scenes. Each of these stays inside its parent for the reason given (INFERRED), and each is a rival row seam "
         "the writers weigh from both sides:\n" +
         "\n".join("- %s (%s): %s: %s." % (ref, pid, rp_head(ref, n), why) for ref, pid, n, why in SILENT) +
         "\n\n19:8, by contrast, is a parent seam where place and protagonist stay; it rests on the number notice and "
         "the synagogue onset (P28), and its rival 18:28/19:1 is named in P27 and P28.")
rep("\n\n## §6 ", "\n\n" + BLOCK + "\n\n## §6 ", "C2 silent seams")
silent_seams = [{"seam": ref, "parent": pid, "handled": "recorded as a rival row seam with its reason", "why": why}
                for ref, pid, n, why in SILENT]

SUPPORT = {"9:19-20": " The RP mid-verse pilcrow at 9:19 is EXTRACTED from pmarks_Acts.json (measure_a2_acts.py).",
           "10:23-24": " The RP mid-verse pilcrow at 10:23 is EXTRACTED from pmarks_Acts.json (measure_a2_acts.py).",
           "19:35-19:41": " SBLGNT's placement is MEASURED by measure_a2_acts.py; §6 already bars a row seam there.",
           "16:5-16:11": " The parent seam 16:5/16:6 stands; the region is the rows' and the rival is named in P22.",
           "18:24-19:8": " The rival 18:28/19:1 is named in P27 and P28.",
           "21:15-21:17": " The rival 21:14/21:15 is named in P33.",
           "23:10-23:12": " The rival 23:10/23:11 is named in P36."}
assert all(MEAS["midverse_pilcrow_9_19_10_23"])
OMIT = c2["low_confidence_regions"]["omitted_regions"]
REG_BLOCK = "\n\n**Regions added in a2 from check C2** (each with C2's reason, REPORTED; " + WA + "):\n" + "\n".join(
    "- **%s**: %s.%s Expected medium_low." % (o["region"], o["why"], SUPPORT.get(o["region"], "")) for o in OMIT)
rep("\n\n## §8 ", REG_BLOCK + "\n\n## §8 ", "C2 omitted regions")
regions_added = [{"region": o["region"], "why_c2": o["why"], "support": SUPPORT.get(o["region"], "").strip() or
                  "the reason holds on the verses C2 names (INFERRED)"} for o in OMIT]
assert len(regions_added) == 15

REG_A2 = region_starts(md, "**Regions found by this lane:**", "\n\n## ", A1_SHIFT_FIRSTS)
LOAD_A2 = M.part_load(plan, TGT, REG_A2, ZON)
rank = lambda L: sorted(L, key=lambda p: -L[p]["sum"])  # noqa: E731
TOP1, TOP2 = rank(LOAD_A1)[:2], rank(LOAD_A2)[:2]
W08 = ("W08 does not fit that description: by this record's own lists it carries the heaviest or the second heaviest "
       "load of any part (a1 lists: %s; a2 lists: %s; table below)." % (
           ", ".join("%s %d" % (p, LOAD_A1[p]["sum"]) for p in TOP1),
           ", ".join("%s %d" % (p, LOAD_A2[p]["sum"]) for p in TOP2)))
assert "W08" in TOP1 + TOP2, (TOP1, TOP2)
rep("W02, W05 and W08 carry more verses but fewer cruxes.", "W02 and W05 carry more verses but fewer cruxes. " + W08 +
    " It stands as one part, because this fix-up round moves no part boundary (a2 brief), because its load is mostly "
    "parent seams and row-level regions rather than text-critical cruxes, and because a split would not change the "
    "limit of three lanes at a time. Splits at 17:34/18:1 or 18:23/18:24, both parent seams, are recorded for the "
    "orchestrator and Fable (a2, C2 H; " + WA + ").", "C2 H")
LT = ("**Part loads** (a2, C2 H; MEASURED by measure_a2_acts.py, part_load, over this record's own lists: internal "
      "parent seams; prepared-target pieces by first verse; section 7 regions by first verse, the shifts counted as "
      "the eight §3 table pairs, and the regions added in a2 from C2 included; distinct zone refs):\n\n"
      "| part | verses | internal parent seams | target pieces | §7 regions | zone refs | load (a2) | load (a1 lists) |\n"
      "|---|---|---|---|---|---|---|---|\n" + "\n".join(
          "| %s | %d | %d | %d | %d | %d | %d | %d |" % (p, x["verses"], x["internal_parent_seams"],
                                                         x["prepared_target_pieces"], x["s7_lane_regions"],
                                                         x["zone_refs"], x["sum"], LOAD_A1[p]["sum"])
          for p, x in LOAD_A2.items()))
rep("At most 3 lanes run at a time (OW-31).\n", "At most 3 lanes run at a time (OW-31).\n\n" + LT + "\n", "C2 H")
working_answers.append({
    "check": "C2", "id": "H", "evidence": {"load_a1_lists": LOAD_A1, "load_a2_lists": LOAD_A2,
                                           "c2_measured_load": c2["part_plan"]["measured_load"]},
    "options": opts(c2, "H"),
    "taken": "the third option, adapted: keep W08, replace the inaccurate sentence with measured loads, and record "
             "the splits as findings.",
    "why": "The brief bars moving any part boundary in this pass; the imbalance is stated truthfully instead.",
    "edits": ["§9 'Larger parts' line", "§9 part-load table"]})
if rank(LOAD_A1)[0] != "W08":
    disagreements.append({"check": "C2", "id": "H", "what": "C2 found W08 the heaviest on a1's lists (9, W11 8). "
                          "Counting each distinct zone ref (24:6, 24:7 and 24:8 separately) gives %s on a1's lists; "
                          "on a2's lists %s. The difference is the zone-counting definition, stated in §9." % (
                              ", ".join("%s %d" % (p, LOAD_A1[p]["sum"]) for p in TOP1),
                              ", ".join("%s %d" % (p, LOAD_A2[p]["sum"]) for p in TOP2))})
findings.append("C2 H: if the orchestrator re-balances parts, the measured candidates are a W08 split at 17:34/18:1 or "
                "18:23/18:24 (no parent seam moves); lane A2 may not move a part boundary.")

FFER = [
    ("C1 D01", "Verse-division shifts: are seven pairs under the alignment definition, with 25:7/25:8 outside the count "
     "as a boundary-adjacent variant, the right list for C9?", "Seven, as §3 now defines and lists them; 25:7/25:8 is "
     "disclosed like a shift but not counted.", "measure_a2_acts.py (a2_measure.json); C1 D01"),
    ("C1 D08", "Provenance: 34 MEASURED claims now name lane A2's measure_a2_acts.py and two are lowered to REPORTED; is "
     "that adequate backing while lane S's scripts are unpinned?", "Yes as a working answer: each claim was re-made "
     "from the pinned files and asserted.", "make_a2_acts.py D08 table; C1 D08 line list"),
    ("C1 D11", "Quotation extents beyond C4's six spans (1:20, 2:34, 7:42, 7:48, 23:5): is a default (the quotation "
     "stays in one row with its formula verse) enough, or should C4 fix them?", "A default the rows may depart from "
     "with evidence; each row records the source the text names, sliced from RP.", "§10 C4; C1 D11"),
    ("C2 A", "Speech end: does an interruption or reaction verse open the next row (the default) or close the speech "
     "row (the rival, the audience-reaction close)?", "Default: it opens the next row; the row argues the rival from "
     "both sides.", "§6, §10 C3; hardness entry boundary_risk; C2 A"),
    ("C2 B", "Speech start where the introduction or question and the address stand in different verses (7:1/7:2, "
     "13:15/13:16, 21:40/22:1, 26:1/26:2): which verse opens the speech row?", "Default: the verse holding the frame "
     "verb (7:2, 13:16, 21:40, 26:1); the row argues the rival.", "§2 rule 4; §7 6:1-8:3; C2 B"),
    ("C2 E", "Tradition attribution: only the hardness entry's own names are used and most readings stay unattributed; "
     "should a reception source be staged?", "Not in this pass (OW-35); rows mark unattributed readings as such.",
     "§4; hardness entry ecclesial_contestedness; C2 E"),
    ("C2 H", "Part plan: W08 carries one of the two heaviest loads; should it be split (17:34/18:1 or 18:23/18:24) in a "
     "later round?", "It stands in this round, which moves no part boundary; the loads are stated in §9.",
     "§9 part-load table; C2 H"),
    ("C2 device_onsets gap", "May a vision, an angel's command or the Lord's appearance close or open a unit (23:11 "
     "ends P35; 8:26 opens P10)?", "Under §2 rule 1 none does so by itself: 8:26 opens P10 on its place change, and "
     "23:11 as close, hinge or opener is weighed by the rows (the rival is named in P36).", "§2; §5 P10, P35, P36"),
]
for src, q, wa, ev in FFER:
    plan["for_fable_end_review"].append({"question": q, "working_answer": "(a2 " + WA + ") " + wa, "evidence": ev,
                                         "source": src})
    fable_added.append({"source": src, "question": q})
EDITS.append({"file": "plan", "source": "for_fable_end_review", "find_prefix": "appended %d items" % len(FFER),
              "count": len(FFER)})
FB = ("- **for_fable_end_review, added in a2.** These are working answers on claude-opus-5-5 as a recorded "
      "grader_fallback (OW-25), not Fable's ruling; each is also an item of the plan's for_fable_end_review:\n" +
      "\n".join("  - %s: %s Working answer: %s" % (s, q, w) for s, q, w, _ in FFER) + "\n")
rep("the conventions C3 and C4,", "the conventions C3, C4 and C5,", "C2 C (evidence: C5 missing from this list)")
rep("all go to Fable at the campaign's end (OW-28).\n", "all go to Fable at the campaign's end (OW-28).\n" + FB,
    "for_fable_end_review (brief)")
VN = ("Version a2 (lane A2, attempt acts_strategy_a2_a1, execution #e2, 2026-12-09; fix-up round 1 under OW-40): a1 "
      "corrected by the 18 exact corrections of blind checks C1 (8) and C2 (10), each applied by make_a2_acts.py from "
      "the check's own JSON and count-asserted; by working answers on C1 D01, D08 and D11 and C2 A, B, E and H; and by "
      "C2's rivals, frame changes inside parents and omitted regions. Working answers are claude-opus-5-5 as a "
      "recorded grader_fallback (OW-25), not Fable's ruling. No parent seam and no part boundary moved.")
rep("Authority: OW-48.\n\nEvidence tiers", "Authority: OW-48.\n\n" + VN + "\n\nEvidence tiers", "version note")
findings += [
    "C2 F: plan.lens.reason carries the same third-lane proposal without the metadata fence; C2 calls a parallel edit "
    "the orchestrator's call, so lane A2 left it unchanged.",
    "C2 register: §2 still cites 'phase0_defects', a record not pinned to the checks or to lane A2 (left as is).",
    "C2 class question: the five device-inventory review items sit in plan.device_review_items, not in "
    "for_fable_end_review; whether the end review reads that key is not stated in lane A2's inputs.",
]

# ==== PART 5: write (create-only, LF only; a1 never modified) ====
A1P = json.loads(A1_PLAN_BYTES.decode("utf-8"))
assert plan["parents"] == A1P["parents"] and plan["parts"] == A1P["parts"], "a parent or part moved"
MD_OUT, PLAN_OUT = OUT / "book_strategy_Acts.a2.md", OUT / "strategy_plan_Acts.a2.json"
REC = OUT / "a2_reconciliation.json"
md_b, plan_b = md.encode("utf-8"), dump_plan(plan)
assert b"\r" not in md_b and b"\r" not in plan_b
for p in (MD_OUT, PLAN_OUT):          # lane A2's own previous outputs, by exact name
    p.unlink(missing_ok=True)
with open(MD_OUT, "xb") as f:
    f.write(md_b)
with open(PLAN_OUT, "xb") as f:
    f.write(plan_b)
assert (SC / "book_strategy_Acts.a1.md").read_bytes() == A1_MD_BYTES
assert (SC / "strategy_plan_Acts.a1.json").read_bytes() == A1_PLAN_BYTES
SELF = Path(__file__).read_bytes()
rec = {
    "attempt_id": "acts_strategy_a2_a1", "execution_id": "acts_strategy_a2_a1#e2", "model": "claude-opus-5-5",
    "grader_role": "grader_fallback (OW-25)", "book": "Acts", "authority": "OW-48", "status": "partial",
    "accepted": False,
    "inputs_verified": {"by_make_a2": verified, "all_22_pins": "verify_inputs.py: BAD_COUNT 0 before any use",
                        "plan_format": "indent 1, ensure_ascii False, trailing LF: reproduces the a1 plan bytes"},
    "exact_applied": exact_applied, "exact_order": ORDER_NOTE, "working_answers": working_answers,
    "rivals_named": rivals_named, "silent_seams": silent_seams, "regions_added": regions_added,
    "disagreements_with_checks": disagreements, "edits": EDITS,
    "validator": "pending (run after make_a2)", "quote_check": "pending (check_a2_acts.py)",
    "hunks": "pending (check_a2_acts.py)",
    "sha256": {"book_strategy_Acts.a2.md": sha(md_b), "strategy_plan_Acts.a2.json": sha(plan_b),
               "make_a2_acts.py": sha(SELF)},
    "measure_script": {"name": "measure_a2_acts.py", "sha256": sha((OUT / "measure_a2_acts.py").read_bytes())},
    "findings": findings, "for_fable_end_review_added": fable_added,
    "e19_selfreport": "No listing, glob, recursive search or existence check; every file opened by its exact path.",
    "tool_calls_used": None, "limit": "about 60 tool calls; at most 4 script runs and 3 validator runs",
    "next_cursor": "validator on the a2 files, then check_a2_acts.py (quote check and diff summary)",
}
REC.write_bytes((json.dumps(rec, ensure_ascii=False, indent=1) + "\n").encode("utf-8"))
print("WROTE", MD_OUT.name, sha(md_b), PLAN_OUT.name, sha(plan_b))
print("exact", len(exact_applied), "edits", len(EDITS), "WA", len(working_answers), "rivals", len(rivals_named),
      "silent", len(silent_seams), "regions", len(regions_added), "fable", len(fable_added))
print("LOAD_A1", {p: x["sum"] for p, x in LOAD_A1.items()})
print("LOAD_A2", {p: x["sum"] for p, x in LOAD_A2.items()})
print("UNSLICED", unsliced, "FRAME", [q is not None for q in FRAME], "DISAGREE", len(disagreements))
