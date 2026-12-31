# L1F W7 build: findings, per-row saves, patched private copy (prep) and the deliverable (final).
# Every Greek string is sliced from the witness files or carried inside a row value; none is typed here.
import copy, hashlib, importlib.util, json, os, re, sys

SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
OUT = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_L1F_W7"
WORK = os.path.join(OUT, "work")
ATT, EXE = "rev_review_l1f_w7_a1", "rev_review_l1f_w7_a1#e1"
BRIEF_SHA = "408979b44aa35ad21d5ee2f22d11d2442445f5d5b5909e0f61ae3e9b5efb9bdd"
STEPS = ["1 seam from both sides", "2 devices", "3 hymns, speech extent and speakers", "4 series, transitions and proclamations",
         "5 parents, typing and confidence", "6 narrated order, reception and allusions", "7 quotations and tiers"]
FIELDS = ['decision_id', 'book', 'model_id', 'chunk_index_in_book', 'span', 'boundary_rationale', 'boundary_evidence_refs', 'strongest_rejected_alternative', 'literature_type_guess', 'confidence', 'strong_or_hebrew_tags_used', 'wj_or_red_letter_considered', 'frontier_flag_considered', 'non_authorizing', 'review_status', 'parent_collection', 'unit_type', 'writer_part', 'writer_decision_id', 'writer_attempt_id', 'observed_substrate_signals', 'device_notes', 'language']


def load_rev_lib():
    p = os.path.join(SP, r"Rev\tools\rev_lib.py")
    spec = importlib.util.spec_from_file_location("rev_lib", p)
    m = importlib.util.module_from_spec(spec)
    sys.modules["rev_lib"] = m
    spec.loader.exec_module(m)
    return m


def sha(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        h.update(f.read())
    return h.hexdigest()


def sents(text):
    return [s for s in re.split(r"(?<=\)\.)\s+", text) if s]


rl = load_rev_lib()
W = rl.load_witnesses()
PM = rl.load_pmarks()
RP_RAW = open(os.path.join(SP, r"Rev\Rev_rp.txt"), encoding="utf-8").read()
SBL_RAW = open(os.path.join(SP, r"Rev\Rev_sbl.txt"), encoding="utf-8").read()
ROWS_PATH = os.path.join(WORK, "W7_rows.jsonl")
ROWS = [json.loads(l) for l in open(ROWS_PATH, encoding="utf-8").read().split("\n") if l.strip()]
BY = {r["decision_id"]: r for r in ROWS}
ROWS_SHA = sha(ROWS_PATH)


def g(c, v, i, j, w="rp"):
    line = W[w][(c, v)]
    s = " ".join(line.split()[i:j]).rstrip(",.;·-")
    assert s and s in line, (c, v, i, j)
    return s


def cap(c, v):
    """first capitalised token after the verse's first token, punctuation stripped (a slice of the RP line)"""
    for t in W["rp"][(c, v)].split()[1:]:
        if t[0].isupper():
            s = t.rstrip(",.;·-")
            assert s in W["rp"][(c, v)]
            return s
    raise AssertionError((c, v))


def marks_check():
    key = lambda ref: tuple(int(x) for x in ref.split(".")[1:])
    starts = {key(x) for x in PM["rp_paragraph_starts"]}
    signs = {key(x) for x in PM["sbl_variant_sites"].keys()}
    order = sorted(W["rp"].keys())
    res = {}
    for r in ROWS:
        c1, v1, c2, v2 = map(int, re.match(r"Rev\.(\d+)\.(\d+)-Rev\.(\d+)\.(\d+)", r["span"]).groups())
        span = [k for k in order if (c1, v1) <= k <= (c2, v2)]
        nxt = order[order.index(span[-1]) + 1]
        sp, dp, ss, ds = set(), set(), set(), set()
        for f in ("boundary_rationale", "strongest_rejected_alternative"):
            for s in sents(r[f]):
                refs = lambda t: {(int(a), int(b)) for a, b in re.findall(r"\b(\d+):(\d+)\b", t)}
                nums = refs(s)
                if "pilcrow" in s:
                    m = re.search(r"\b[Nn]o (RP )?pilcrow", s)
                    if m:
                        # a denial covers the verses its own clause names; a clause with no verse falls back to the sentence
                        clause = refs(re.split(r"[,;(]| per | as ", s[m.end():], 1)[0])
                        dp.update(clause or nums)
                        if "pilcrow" in s[:m.start()]:
                            sp.update(refs(s[:m.start()]))
                    else:
                        sp.update(nums)
                elif re.search(r"\bsign\b", s) and "SBL" in s and f == "boundary_rationale":
                    (ds if re.search(r"\bno (critical |SBL |SBLGNT )?sign\b|lacks a sign", s) else ss).update(nums)
        exp_p = {k for k in span + [nxt] if k in starts}
        exp_s = {k for k in span if k in signs}
        ok = sp == exp_p and ss == exp_s and not (dp & starts) and not (ds & signs)
        res[r["decision_id"]] = {"ok": ok, "pilcrows_said": sorted(sp), "pilcrows_expected": sorted(exp_p), "pilcrows_denied": sorted(dp),
                                 "signs_said": sorted(ss), "signs_expected": sorted(exp_s), "signs_denied": sorted(ds)}
    return res


def build_findings():
    F = []

    def add(row, field, kind, tier, evidence, old=None, new=None, reason=None):
        f = {"row_id": row, "field": field, "kind": kind, "tier": tier, "evidence": evidence}
        if old is not None:
            cur = BY[row][field]
            if isinstance(cur, str):
                assert cur.count(old) == 1, ("anchor", row, field, old[:50], cur.count(old))
            else:
                assert cur == old, ("whole value", row, field)
            assert old != new
            f["exact_correction"] = {"field": field, "old": old, "new": new}
        else:
            assert reason
            f["exact_correction"] = None
            f["no_correction_reason"] = reason
        assert field in FIELDS
        F.append(f)

    RULE9 = "book_strategy_Rev.md §8 rule 9 (binding): 'conclude nothing from the absence of a pilcrow at a chapter's first verse (no chapter's first verse carries one in this staging; the cause is UNAVAILABLE)'"
    NOPIL = "s03_diag.py section A over SP/Rev/Rev_rp.txt: the file holds 0 U+00B6 characters; SP/Rev/tools/TOOLKIT.md: 'RP's paragraph marks were removed into ../pmarks_Rev.json'"
    GAPNEW = "That gap coincides with a chapter opening, and the row concludes nothing from it (INFERRED). Its cause is UNAVAILABLE."
    GAPOLD = "That gap coincides with a chapter opening and informs the seam weakly (INFERRED)."
    GAP2OLD = "A chapter opening accounts for that gap, so the gap decides nothing (INFERRED)."
    GAP2NEW = "That gap coincides with a chapter opening and decides nothing (INFERRED). Its cause is UNAVAILABLE."
    MC = marks_check()

    def pil_source(row):
        text = BY[row]["boundary_rationale"]
        ss = [s for s in sents(text) if "pilcrow" in s and "Rev_rp.txt" in s]
        assert ss, row
        old = " ".join(ss)
        assert text.count(old) == 1, ("not adjacent", row)
        new = re.sub(r"RP prints a pilcrow at (\d+:\d+) in Rev_rp\.txt", r"RP's pilcrow at \1 stands in pmarks_Rev.json", old).replace("Rev_rp.txt", "pmarks_Rev.json")
        assert "Rev_rp.txt" not in new and new != old
        add(row, "boundary_rationale", "DEFECT", "tier",
            [NOPIL, "the row's %d pilcrow sentence(s) name Rev_rp.txt as the source of an EXTRACTED mark claim: %s" % (len(ss), old),
             "the mark facts themselves agree with pmarks_Rev.json (s05_build.py marks check for %s: pilcrows said %s, expected %s, denied %s)" % (row, MC[row]["pilcrows_said"], MC[row]["pilcrows_expected"], MC[row]["pilcrows_denied"]),
             "book_strategy_Rev.md §8 rule 3: EXTRACTED names the file; the file named cannot carry the claim"], old, new)

    def gap_defect(row, verse):
        add(row, "boundary_rationale", "DEFECT", "row",
            [RULE9, "the row concludes from the missing RP pilcrow at %s, a chapter's first verse: '%s'" % (verse, GAPOLD),
             "s03_diag.py section A over pmarks_Rev.json: 0 of the 65 rp_paragraph_starts stand at a chapter's first verse"], GAPOLD, GAPNEW)

    # ---- W7-001
    add("W7-001", "boundary_rationale", "CONCERN", "tier",
        [RULE9, "the row draws no conclusion from the gap at 14:1 but states its cause with the tier INFERRED: '%s'" % GAP2OLD], GAP2OLD, GAP2NEW)
    e2 = BY["W7-001"]["boundary_evidence_refs"][2]
    add("W7-001", "boundary_evidence_refs", "CONCERN", "tier",
        ["s03_diag.py section E over the 15 rows: 41 of the part's 60 WARRANT entries end (EXTRACTED) and carry a meaning verb (ends, completes, heads a new, brings, begins); 1 WARRANT entry is tiered INFERRED; per row: W7-001 2, W7-002 3, W7-003 3, W7-004 4, W7-005 3, W7-006 3, W7-007 2, W7-008 3, W7-009 1, W7-010 3, W7-011 3, W7-012 3, W7-013 3, W7-014 3, W7-015 2",
         "first instance, W7-001 boundary_evidence_refs entry 2: '%s'; the same claim in boundary_rationale is tiered INFERRED ('which ends the description (INFERRED)')" % e2,
         "book_strategy_Rev.md §5: 'Device hits are EXTRACTED; slices and marks are MEASURED; what a signal means is INFERRED'",
         "prose instances of the same shape: W7-007 boundary_rationale ('echoes ... as Rev_rp.txt reads (EXTRACTED)'), W7-014 boundary_rationale ('so the verb of 16:14 frames the interjection, as Rev_rp.txt reads (EXTRACTED)'); the extract gives one lemma for each pair of forms with the tier REPORTED (s04_diag2.py section 1: rp:Rev.15.1:20 and rp:Rev.15.8:23; rp:Rev.16.14:14 and rp:Rev.16.16:1; src C:TBESG)"],
        reason="a part-wide convention question (41 entries and several prose sentences): whether the tier word of a warrant entry covers only the quoted bytes or also the reading of them is one ruling for the BOSS, then one sweep; no single replacement installs it")

    # ---- W7-002
    o = "Where the third angel's speech ends, at 14:11 or at 14:12, stays open, and the row holds both verses either way (INFERRED)."
    n = (o + " For an end at 14:12 the signal is the first-person narrative verb %s (rp:Rev.14.13) at the head of 14:13 (INFERRED)."
         " For an end at 14:11 no narrative verb, no change of person or addressee and no response stands at 14:12, which opens with %s (rp:Rev.14.12) (INFERRED)." % (g(14, 13, 0, 2), g(14, 12, 0, 1)))
    add("W7-002", "boundary_rationale", "DEFECT", "row",
        ["book_strategy_Rev.md §8 rule 6 (binding): 'Where two endings remain possible, or no signal stands where a speech may end (14:11/14:12; 18:23/18:24), say so and name the signal for each'",
         "the row says the end is open and names no signal for either ending: '%s'" % o,
         "SP/Rev/Rev_rp.txt Rev.14.12 opens '%s' and Rev.14.13 opens '%s' (s05_build.py slices); s03_diag.py section H: a hode form heads 14:12, legein forms stand at 14:9 and 14:13 and none between" % (g(14, 12, 0, 1), g(14, 13, 0, 2))], o, n)
    o = "It falls because the repose wording ties 14:13 back to 14:11, and the parent in strategy_plan_Rev.json ends at 14:13 (EXTRACTED)."
    add("W7-002", "strongest_rejected_alternative", "DEFECT", "row",
        ["the rival is a row of 14:13 alone; strategy_plan_Rev.json P25 is 14:6-14:13 (s02_dump.py), so a row 14:13-14:13 also ends at the parent's end: the parent's end is no ground against it",
         "the clause lends the tier EXTRACTED to a rejection whose only ground is the row's own link of wording between 14:11 and 14:13, which boundary_rationale tiers INFERRED; s04_diag2.py section 1 finds no verb lexeme shared by rp 14:11 and rp 14:13 in the extract (the link is a noun at 14:11 and a verb at 14:13)",
         "the row's sentence: '%s'" % o], o, "It falls because the repose wording ties 14:13 back to 14:11 (INFERRED).")
    add("W7-002", "span", "CONCERN", "row",
        ["SP/Rev/Rev_rp.txt Rev.14.13 opens '%s' and carries the legein form '%s' (s05_build.py slices); rev_device_inventory.json AUDITION_PAIRS, BEATITUDE_PAIRS and GRAPSON_PAIRS hold 14:13; pmarks_Rev.json rp_paragraph_starts holds 14:13 (s02_dump.py)" % (g(14, 13, 0, 2), g(14, 13, 6, 7)),
         "book_strategy_Rev.md §2, device-onset decision, limit (d): 'a BEATITUDE opens no parent, and opens a row only where a speech formula stands at the head of its verse (14:13, 19:9)'; the row's device_notes says the beatitude here is 'closing-side, starting no row'",
         "book_strategy_Rev.md §6 unit_type table: 'audition | a report of what was heard where no vision formula governs (for example 14:13, 16:1, 18:4-18:8)'; the row is typed vision_report over all of 14:6-14:13",
         "book_strategy_Rev.md §2: the hode sayings (14:12 among them) 'are closing-side texture and open nothing'; s03_diag.py section H: a hode form heads 14:12; parent P25's title is 'Three angels and a voice from heaven'",
         "against a split: the row's link of wording 14:11/14:13 (INFERRED); 14:13 is not one of §6's expected one-verse candidates (8:1, 11:14, 11:19, 15:1, 22:21), though §6 allows a one-verse row 'where both faces carry a stated warrant'",
         "book_strategy_Rev.md §7 expects medium_low for 14:9-14:13; the row is medium_low, so the confidence already discloses the doubt"],
        reason="the remedy, if the BOSS takes it, splits the row at 14:12/14:13 (a span move and a second row with its own warrants and unit_type); that is new row prose and not a replacement this lane can ground")

    # ---- W7-003
    imp15, imp18 = cap(14, 15), cap(14, 18)
    assert imp15 == imp18
    o = "14:17 brings a new agent with a new command and a vintage in place of grain"
    add("W7-003", "strongest_rejected_alternative", "DEFECT", "byte",
        ["s03_diag.py section F over SP/Rev/Rev_rp.txt chapter 14: the imperative '%s' stands in 14:15 and 14:18 and in no other verse; Rev.14.17 holds no imperative and no vintage word; Rev.14.17 in full ends '%s'" % (imp15, g(14, 17, 11, 16)),
         "the row's sentence places the command and the vintage at 14:17: '%s'" % o], o, "14:17 brings a new agent, and 14:18 a new command with a vintage in place of grain")
    pil_source("W7-003")

    # ---- W7-004
    o = "it falls because 14:17 brings a new agent and a new command (INFERRED)"
    add("W7-004", "strongest_rejected_alternative", "DEFECT", "byte",
        ["s03_diag.py section F over SP/Rev/Rev_rp.txt chapter 14: the imperative '%s' stands in 14:15 and 14:18 only; the row's own boundary_rationale puts the command at 14:18" % imp15,
         "the row's sentence: '%s'" % o], o, "it falls because 14:17 brings a new agent and 14:18 a new command (INFERRED)")
    k7 = g(14, 17, 0, 7)
    assert g(14, 15, 0, 7) == k7 and g(14, 18, 0, 4) == g(14, 17, 0, 4)
    add("W7-004", "boundary_rationale", "CONCERN", "row",
        ["the row's WARRANT-onset:near quotes '%s' at rp:Rev.14.17; s03_diag.py section F and s05_build.py: the same seven tokens open Rev.14.15, byte for byte, inside row W7-003, and the first four ('%s') also open Rev.14.18 inside this row" % (k7, g(14, 17, 0, 4)),
         "rev_device_inventory.json has no family pair at 14:17 (s02_dump.py), as the row's device_notes says; 14:17 is not in the plan's onset list (s04_diag2.py section 6)",
         "what sets 14:17 apart in the row's own evidence: '%s' (rp:Rev.14.17) and the RP pilcrow at 14:17 (pmarks_Rev.json); the recurrence of the opening clause at 14:15 and 14:18, where no row opens, is not weighed in W7-003 or W7-004" % g(14, 17, 11, 16)],
        reason="the remedy is a sentence that weighs the recurring clause against the second sickle and the mark; whether that leaves the confidence at medium is the BOSS's call, and the prose is the writer's to argue")
    gap_defect("W7-004", "15:1")
    pil_source("W7-004")

    # ---- W7-005
    gap_defect("W7-005", "15:1")
    pil_source("W7-005")
    o = " and there is no RP pilcrow at 15:1, per Rev_rp.txt (EXTRACTED)."
    n = ", as Rev_rp.txt reads (EXTRACTED). pmarks_Rev.json records an RP pilcrow at 15:2 (EXTRACTED). A mark at 15:2 divides 15:1 from 15:2, so it counts against this rival (INFERRED)."
    add("W7-005", "strongest_rejected_alternative", "DEFECT", "row",
        ["book_strategy_Rev.md §8 rule 9 (binding): 'A mark is recorded at a paragraph's first verse: a mark at verse N divides N-1 from N' and 'conclude nothing from the absence of a pilcrow at a chapter's first verse'",
         "the rival joins 15:1 to 15:2-15:4 and is given the missing pilcrow at 15:1 as support; a mark at 15:1 would divide 14:20 from 15:1 and says nothing of 15:1/15:2",
         "pmarks_Rev.json rp_paragraph_starts holds 15:2 (s02_dump.py; the row's own boundary_rationale: 'The next RP pilcrow sits at 15:2'): the mark that bears on this rival stands against it and is not weighed there",
         NOPIL], o, n)
    o = "which frames the parent from this heading, as Rev_rp.txt reads (EXTRACTED)"
    n = "as Rev_rp.txt reads (EXTRACTED). That the two forms are one verb, framing the parent from this heading, is the row's reading (INFERRED)"
    add("W7-005", "boundary_rationale", "DEFECT", "tier",
        ["the sentence tiers EXTRACTED from Rev_rp.txt a lemma identity ('%s' at rp:Rev.15.1 and '%s' at rp:Rev.15.8 as one verb) and a framing of the parent" % (g(15, 1, 20, 21), g(15, 8, 23, 24)),
         "book_strategy_Rev.md §8 rule 3: a grammatical label 'is your reading of the bytes and is INFERRED'; §5: 'what a signal means is INFERRED'",
         "SP/Rev/review/extracts/W7_word_study.v1.jsonl rows rp:Rev.15.1:20 and rp:Rev.15.8:23 give one lemma for both forms with tier REPORTED, src C:TBESG (s04_diag2.py section 1): the identity can be carried as REPORTED from the extract, never as EXTRACTED from Rev_rp.txt"], o, n)

    # ---- W7-006
    add("W7-006", "boundary_rationale", "CONCERN", "row",
        ["book_strategy_Rev.md §2, device-onset decision, limit (a): '(a) kai eidon inside a scene whose participants continue is row-internal (for example 5:2, 5:6, 15:2, 20:12)'",
         "the row's WARRANT-onset:near claims the formula at 15:2 as its onset: '%s'" % BY["W7-006"]["boundary_evidence_refs"][0],
         "the row neither discloses that the strategy lists 15:2 as a row-internal example nor answers it; on the bytes the participants do change (rp:Rev.15.1 '%s'; rp:Rev.15.2 '%s'), which is the rule's own test" % (g(15, 1, 10, 12), g(15, 2, 8, 10)),
         "the strategy is not of one mind here: §6 expects 15:1 as a one-verse row, which makes 15:2 a row onset, and §5 records RP pilcrows at 15:2 and 15:5 (pmarks_Rev.json confirms both)"],
        reason="a tension inside the binding strategy (limit (a)'s example against §6's one-verse candidate) that only the BOSS can settle; if the row stands, the fix is one sentence answering limit (a), which is the writer's prose")
    assert g(14, 3, 0, 2) == g(15, 3, 0, 2)
    add("W7-006", "strongest_rejected_alternative", "CONCERN", "row",
        ["book_strategy_Rev.md §7: 'Rivals: 15:1 as a heading for chapter 16; 15:2-15:4 with what precedes (its singers are named from the beast of chapter 13: INFERRED)'; the target's disposition: 'whether 15:2-15:4 faces back is a row question'",
         "the row argues facing back only as a join to 15:1 and answers it with '15:2 brings new figures'; the recorded rival (15:2-15:4 with what precedes the parent) is not named",
         "SP/Rev/Rev_rp.txt Rev.15.2: '%s' (s05_build.py slice)" % g(15, 2, 8, 25),
         "SP/Rev/review/extracts/W7_word_study.v1.jsonl, lemma rows' book_occurrences (tier MEASURED; the lexeme links are REPORTED) (s04_diag2.py section 3): G2342 (rp:Rev.15.2:12) at 13:1 13:2 13:3 13:4 13:11 13:12 13:14 13:15 13:17 13:18 14:9 14:11; G1504 (rp:Rev.15.2:16) at 13:14 13:15 14:9 14:11; G0706 (rp:Rev.15.2:21) at 13:17 13:18 14:1; G2788 (rp:Rev.15.2:32) at 14:2",
         "SP/Rev/Rev_rp.txt: Rev.14.3 and Rev.15.3 open with the same two tokens, '%s' (s05_build.py equality check)" % g(15, 3, 0, 2),
         "the parent seam 14:20/15:1 bars a row that joins 15:2-15:4 to chapter 14 (§8 rule 1), so the question is what the row's warrant says of its facing, not its span; the row is medium_low, so C12 is not engaged"],
        reason="the remedy is new weighing prose: the recorded rival, the back-links above and the evidence against them; it cannot be installed as one grounded replacement")
    pil_source("W7-006")

    # ---- W7-007
    add("W7-007", "boundary_rationale", "DEFECT", "row",
        ["SP/Rev/Rev_rp.txt Rev.15.8: '%s' (s05_build.py slice): entry is barred; no verb of closing stands in Rev.15.5-Rev.15.8 or Rev.16.1 (s03_diag.py section G); Rev.15.5 reads '%s'" % (g(15, 8, 15, 22), g(15, 5, 5, 8)),
         "Rev_web_clean.txt 15:8: 'No one was able to enter into the temple'; 15:5: 'was opened' (s03_diag.py section G); neither face says the sanctuary was closed",
         "the row's close sentence: 'The row ends at 15:8 with the sanctuary closed'; the same row says earlier, rightly, that 'entry is barred'"],
        "with the sanctuary closed", "with entry into the sanctuary barred")
    gap_defect("W7-007", "16:1")
    pil_source("W7-007")
    cur = BY["W7-007"]["boundary_evidence_refs"]
    new = list(cur)
    assert new[5].count(" inside a genitive phrase") == 1
    new[5] = new[5].replace(" inside a genitive phrase", "")
    add("W7-007", "boundary_evidence_refs", "DEFECT", "tier",
        ["entry 5 tiers a case label EXTRACTED from Rev_rp.txt: '%s'" % cur[5],
         "book_strategy_Rev.md §8 rule 3 (binding): 'A grammatical label (mood, tense, person, case) is your reading of the bytes and is INFERRED'",
         "SP/Rev/review/extracts/W7_word_study.v1.jsonl rows rp:Rev.15.7:16 to rp:Rev.15.7:19 ('%s') carry the genitive with tier REPORTED, src C:TEGMC (s04_diag2.py section 2); the row's device_notes already says, with INFERRED, that the formula stands inside a phrase about the living God" % g(15, 7, 16, 20)],
        cur, new)

    # ---- W7-008
    add("W7-008", "boundary_rationale", "DEFECT", "row",
        ["SP/Rev/Rev_rp.txt Rev.15.8: '%s'; no verb of closing in Rev.15.5-Rev.15.8 or Rev.16.1 (s03_diag.py section G); Rev.16.1 has the voice come '%s', the sanctuary that 15:5 opened" % (g(15, 8, 15, 22), g(16, 1, 4, 7)),
         "the row's opening-face argument: 'a new speech act from the sanctuary follows the closed sanctuary of 15:8'; the contrast it draws is not in the bytes, and the continuity it hides (the same sanctuary, the same seven angels: rp:Rev.16.1 '%s') is the recorded rival's evidence" % g(16, 1, 8, 11)],
        "follows the closed sanctuary of 15:8", "follows the barred entry of 15:8")
    gap_defect("W7-008", "16:1")
    pil_source("W7-008")

    # ---- W7-009
    add("W7-009", "strongest_rejected_alternative", "CONCERN", "row",
        ["book_strategy_Rev.md §6: 'A septet member is by default one row, however short (6:3-6:4, 16:3); the rival a writer weighs is a row that groups adjoining members where the text groups them (the first four seals in 6:1-6:8; the first four trumpets in 8:7-8:12, before 8:13; the opening bowls), and the row argues the choice'",
         "strategy_plan_Rev.json for_fable_end_review item 16, working answer: 'One row per member by default; the grouped row is the named rival and the row argues the choice (§6).' (s02_dump.py)",
         "the row's only rival joins 16:2 back to the charge at 16:1, which is no member; a grouped row of 16:2 with 16:3 (or the opening bowls) is not weighed here; W7-010 weighs 16:3 with 16:4, W7-012 and W7-013 weigh 16:8-16:11"],
        reason="the remedy is a new rival sentence for the grouped row and the row's answer to it; that is the writer's prose")
    pil_source("W7-009")
    o = "In Rev_sbl.txt the SBLGNT text lacks a sign at 16:2 (EXTRACTED)."
    add("W7-009", "boundary_rationale", "DEFECT", "wording",
        ["t3_ruling_t3b.json writer_brief_bindings item 1 (s02_dump.py): 'write a denial only as 'no pilcrow', 'no RP pilcrow', 'no WEB paragraph', 'no SBL sign', 'no critical sign' or '<mark> is absent'.'",
         "the row's denial: '%s'; s04_diag2.py section 4 lists it as outside those forms" % o,
         "the denial itself is true: Rev.16.2 is no key of pmarks_Rev.json sbl_variant_sites (s05_build.py marks check)"], o, "Rev_sbl.txt shows no SBL sign at 16:2 (EXTRACTED).")

    # ---- W7-010
    pil_source("W7-010")

    # ---- W7-011
    o = "RP and SBLGNT have a 3sg verb of becoming"
    add("W7-011", "device_notes", "DEFECT", "tier",
        ["s03_diag.py section C: the only sentence of the part's prose fields with no tier word is W7-011 device_notes: 'RP and SBLGNT have a 3sg verb of becoming with no stated subject after the rivers and springs; the WEB has 'they became'.'; the suite's universals member flags the same sentence (W7_rows.jsonl.validator_report.json, path [10].device_notes)",
         "the sentence is the disclosure_line of rev_web_departures.v1.json at Rev.16.4, byte for byte (s02_dump.py); the row names no file for it and carries a person and number label with no tier",
         "book_strategy_Rev.md §8 rule 3 (binding): every witness reading carries its tier word; 'A value taken ... from another lane's file is EXTRACTED as to what the file says'",
         "Rev_web_clean.txt 16:4 holds 'they became' (s03_diag.py section K); SP/Rev/Rev_rp.txt Rev.16.4 ends '%s'" % g(16, 4, 16, 19),
         "with this correction applied to a private copy the suite's universals member still flags the sentence, on its claim 'with no stated subject' (s05_build.py over the patched copy's report): the correction adds the file and the tier word and leaves that flag's question to the BOSS"],
        o, "rev_web_departures.v1.json gives this disclosure line at 16:4 (EXTRACTED): RP and SBLGNT have a 3sg verb of becoming")

    # ---- W7-012, W7-013
    pil_source("W7-012")
    pil_source("W7-013")
    add("W7-013", "boundary_rationale", "DEFECT", "wording",
        ["t3_ruling_t3b.json writer_brief_bindings item 1 (s02_dump.py): the denial forms are 'no pilcrow', 'no RP pilcrow', 'no WEB paragraph', 'no SBL sign', 'no critical sign' or '<mark> is absent'",
         "the row writes 'Rev_sbl.txt shows no SBLGNT sign at 16:10 and 16:11 (EXTRACTED)'; s04_diag2.py section 4 lists it as outside those forms",
         "the denial itself is true: neither verse is a key of pmarks_Rev.json sbl_variant_sites (s05_build.py marks check)"], "no SBLGNT sign", "no SBL sign")

    # ---- W7-015
    add("W7-015", "boundary_rationale", "CONCERN", "tier",
        [RULE9, "the row draws no conclusion from the gap at 17:1 but states its cause with the tier INFERRED: '%s'" % GAP2OLD], GAP2OLD, GAP2NEW)
    pil_source("W7-015")
    o = "It falls because 16:18 lacks any new speech or vision formula and THEOPHANY_CATALOGUE is evidence for a close, per rev_device_inventory.json (EXTRACTED)."
    n = "No VISION or AUDITION pair stands at 16:18 in rev_device_inventory.json (EXTRACTED). The rival falls because THEOPHANY_CATALOGUE is evidence for a close, per rev_device_inventory.json (EXTRACTED)."
    add("W7-015", "strongest_rejected_alternative", "CONCERN", "tier",
        ["the sentence tiers EXTRACTED from rev_device_inventory.json the absence of any speech formula at 16:18; the inventory carries no legein family (book_strategy_Rev.md §2, 'Forms the families do not carry'), so that file can show only that no VISION or AUDITION pair stands at 16:18 (s02_dump.py: none does)",
         "the absence is true on the bytes: s03_diag.py section H finds no legein form in SP/Rev/Rev_rp.txt Rev.16.18; the nearest stands at 16:17 ('%s')" % g(16, 17, 22, 23),
         "book_strategy_Rev.md §8 rule 3: 'Give each denial its own sentence'; here the denial shares a sentence and a tier word with a positive claim; the same shape stands at W7-003 device_notes (14:15), W7-006 boundary_rationale (15:2) and W7-014 device_notes (16:15), noted here and not raised separately"], o, n)

    for i, f in enumerate(F, 1):
        f2 = {"id": "L1F-W7-%03d" % i}
        f2.update(f)
        F[i - 1] = f2
    return F, MC


CH = {
 "W7-001": [
  "Onset at 14:1: kai eidon with kai idou heads the verse (VISION and KAI_IDOU pairs hold 14:1; 14:1 is in the plan's onset list). Near side 13:18: the row calls it a call for insight; a hode form heads 13:18 (s03_diag.py section H), which the row does not name. Close at 14:5 on a clause with gar; far side 14:6 opens with kai eidon and carries an RP pilcrow (pmarks_Rev.json). Both sides are stated; no RP pilcrow stands in 14:1-14:5.",
  "VISION 14:1, KAI_IDOU 14:1, AUDITION 14:2 and VISION 14:6 are all in the inventory pairs (s02_dump.py); no other family pair falls in 14:1-14:5. The AUDITION at 14:2 is weighed as row-internal against the 14:1/14:2 rival.",
  "14:3 names a song and gives none of its words; no legein form stands in 14:1-14:5 (s03_diag.py section H), so no speech extent and no speaker duty arises here.",
  "No seal, trumpet, bowl, woe or sign member and no proclamation stands in 14:1-14:5; the row makes no series claim.",
  "The row is parent P24 (14:1-14:5) exactly; unit_type vision_report is in the §6 list; both seams (13:18/14:1 and 14:5/14:6) are graded B in §5 and the confidence is medium; five verses in one row, with two rivals weighed (14:1/14:2 and 14:3/14:4).",
  "Lexicon scan (s03_diag.py section I): 'prior unit', 'named again' and 'the verse before' describe narrated order; no school or referent name; no book name. 13:18's number is called 'the cipher of the beast', the row's word where the WEB has 'number': noted, not raised.",
  "No WEB quotation in this row; the suite bound every Greek run (greek_normalize_dryrun ok=246 for the part, citation_sweep GREEN). Tiers: the gap sentence at 14:1 states a cause that §8 rule 9 calls UNAVAILABLE (finding), and the WARRANT-close:near entry at 14:5 tiers 'ends the description' EXTRACTED where the rationale tiers the same claim INFERRED (pattern finding)."],
 "W7-002": [
  "Onset at 14:6: kai eidon heads the verse (VISION pair; onset list) with an RP pilcrow at 14:6; near side 14:5 is the gar clause. Close at 14:13; far side 14:14 opens with kai eidon and kai idou and carries an RP pilcrow. Inside the row, 14:13 opens with the hearing formula and a legein form and carries an RP pilcrow, and a hode form heads 14:12: the row holds 14:13 in on a link of wording to 14:11 (findings on the rival sentence and on the split).",
  "VISION 14:6, NATIONS_LIST 14:6, AUDITION 14:13, BEATITUDE 14:13, GRAPSON 14:13 and VISION with KAI_IDOU at 14:14 are all in the inventory pairs. The row calls the beatitude at 14:13 closing-side; the strategy's device-onset decision, limit (d), names 14:13 as a verse where a beatitude may open a row (weighed in the split concern).",
  "Legein forms stand at 14:7, 14:8, 14:9 and twice in 14:13 (s03_diag.py section H). The row says the end of the third angel's speech (14:11 or 14:12) stays open but names no signal for either ending, which §8 rule 6 requires at this very place (finding). 14:13 lies outside the speaker spans of §8 rule 7.",
  "No septet or sign member in 14:6-14:13. The ordinals at 14:8 and 14:9 are quoted from RP as the text gives them; the series register has no angel series and the row cites none.",
  "The row is parent P25 (14:6-14:13) exactly; unit_type vision_report, although §6 gives 14:13 as an example of audition; medium_low with the frontier flag; eight verses, inside the three-to-nine guidance; under-split risk at 14:12/14:13 (concern).",
  "'tie the later messengers to the earlier' concerns narrated order; the fallen city of 14:8 is not named or identified; no school, no book name (s03_diag.py section I).",
  "No WEB quotation. The sentence that rejects the 14:13 rival carries EXTRACTED through a clause about the parent's end, which is no ground against a row at 14:13 (finding). The RP pilcrows at 14:6, 14:8, 14:9, 14:13 and 14:14 are rightly sourced to pmarks_Rev.json."],
 "W7-003": [
  "Onset at 14:14: kai eidon with kai idou heads the verse (VISION and KAI_IDOU pairs; onset list) with an RP pilcrow at 14:14; near side 14:13 ends the exchange. Close at 14:16 with the reaping done; far side 14:17 brings another angel with an RP pilcrow at 14:17. The clause that opens 14:17 also opens 14:15 inside this row (concern recorded on W7-004).",
  "VISION and KAI_IDOU at 14:14 are in the inventory pairs; the denial of any family formula at 14:15 is true on the pairs (no formula key lists 14:15).",
  "The command of 14:15 is introduced by a participle of crying, with no legein form (s03_diag.py section H lists none at 14:15); it ends where 14:16 has a narrative verb with a new subject, which the row names as the execution. No speaker duty at 14:15.",
  "No septet or sign member in 14:14-14:16; no series claim.",
  "Parent P26 (14:14-14:20) holds this row and W7-004 with no straddle; vision_report is in the §6 list; the onset seam 14:13/14:14 is graded B; medium; three verses.",
  "The figure of 14:14 is named by the text's words (one seated, like a son of man) and identified with no one; no order word, school or book name.",
  "The rival sentence puts a new command and the vintage at 14:17; the RP bytes put the imperative at 14:18 and the vintage at 14:18-14:19 (finding). Two pilcrow sentences name Rev_rp.txt, which holds no pilcrow (finding). In device_notes the denial at 14:15 shares its sentence with a positive claim (noted under the W7-015 finding)."],
 "W7-004": [
  "Onset at 14:17: no family formula (true on the pairs; 14:17 is not in the onset list and the row claims no onset device); the row rests on another angel, his own sharp sickle and the RP pilcrow at 14:17. The row's quoted onset clause is byte-identical with the head of 14:15 through seven tokens, and its first four tokens also open 14:18 (concern). Close at 14:20 on a measure; far side 15:1 opens with kai eidon; that parent seam is graded C.",
  "The denial of a family formula at 14:17 is true on the pairs; VISION at 15:1 is in the pairs. No family pair falls in 14:17-14:20.",
  "A legein form introduces the command at 14:18; the speech ends where 14:19 has a narrative verb with the angel as subject. No speaker duty.",
  "No septet or sign member in 14:17-14:20; no series claim.",
  "Second row of parent P26, no straddle; its last verse stands on the C-graded seam 14:20/15:1 and its confidence is medium, the ceiling C12 allows; a rival that runs on into 15:1 is named; four verses.",
  "'reading the plagues as the outcome of the winepress' stands in the rival's sentence, not in the row's own voice; the city of 14:20 is not named; no school or book name.",
  "The rival sentence puts the new command at 14:17 (bytes: 14:18) (finding). 'That gap ... informs the seam weakly' concludes from the missing pilcrow at 15:1, a chapter's first verse, against §8 rule 9 (finding). Two pilcrow sentences name Rev_rp.txt (finding)."],
 "W7-005": [
  "One-verse row at 15:1, both faces stated: onset on kai eidon with 'another sign' (VISION pair; onset list), near side the measure that ends 14:20; close on the hoti clause; far side 15:2 opens with kai eidon and carries an RP pilcrow. 15:1 is one of §6's one-verse candidates. The rival sentence uses the missing pilcrow at 15:1 as support for joining 15:1 to 15:2, while the mark that bears on that join is the pilcrow at 15:2 (finding).",
  "VISION at 15:1 is in the pairs. The series register lists 15:1 among the signs; SIGN_OPHTHE has no pair at 15:1 and the row claims none.",
  "No speech in 15:1.",
  "The row names the sign at 15:1 as the text gives it (another sign, with no ordinal) and cites the series register of §5; it says nothing of what stands between members.",
  "First row of parent P27; its verse 15:1 stands on the C-graded seam 14:20/15:1; medium_low with the frontier flag (C12 met); vision_report is in the §6 list.",
  "No order word in the row's own voice at 15:1; 'final plagues' renders the text's 'last'; no school or book name.",
  "No WEB quotation. The framing sentence (15:1 and 15:8) carries EXTRACTED for a lemma identity and a framing reading (finding; the extract gives the lemma of both forms as REPORTED). Gap sentence against §8 rule 9 (finding). One pilcrow sentence names Rev_rp.txt (finding)."],
 "W7-006": [
  "Onset at 15:2: kai eidon heads the verse (VISION pair; onset list) with an RP pilcrow at 15:2 and new participants; near side the hoti clause of 15:1. The strategy's device-onset decision, limit (a), gives 15:2 as an example of a row-internal kai eidon, which the row neither discloses nor answers (concern). Close at 15:4; far side 15:5 opens with meta tauta eidon and carries an RP pilcrow.",
  "VISION 15:2 and PANTOKRATOR_TITLE 15:3 are in the pairs. Unweighed: the nouns of 15:2 for the beast, its image and its number stand in 13:14-13:18 and 14:9-14:11, the harp noun at 14:2, and the two tokens that open 15:3 also open 14:3 (concern: the recorded rival 'with what precedes' is argued only as a join to 15:1).",
  "The hymn is introduced by a legein form in 15:3; its end is argued from the first-person narrative verb of 15:5, a signal of §8 rule 6. The row is not typed hymn, so C2 is not engaged; the hymn of 15:3-15:4 stays in the row of its scene (§2 ruling 3; the target's disposition).",
  "No septet or sign member in 15:2-15:4; no series claim.",
  "Second row of parent P27 (15:2-15:4), no straddle, on no parent seam; vision_report; medium_low with the frontier flag; three verses.",
  "The song's naming at 15:3 is quoted in Greek from RP and no other book is named; no allusion sentence; 'the victors' is the text's word; no school.",
  "The WEB quotation 'King of the nations' is verbatim in WEB 15:3 (s03_diag.py section K; suite web_quotes GREEN); the RP and SBLGNT readings at 15:3 are both disclosed. Two pilcrow sentences name Rev_rp.txt (finding)."],
 "W7-007": [
  "Onset at 15:5: meta tauta eidon heads the verse (VISION_META_TAUTA and VISION pairs; onset list) with an RP pilcrow at 15:5; near side the end of the ode at 15:4. Close at 15:8; far side 16:1 opens with the hearing formula; that parent seam is graded C. 'The row ends at 15:8 with the sanctuary closed' is not in the bytes: 15:8 says no one could enter, and 15:5 says the sanctuary was opened (finding). The seven angels, the bowls and the sanctuary as source continue across 15:8/16:1; the row names the no-seam rival and answers it only by the plan's seam.",
  "VISION_META_TAUTA 15:5, DOXOLOGY 15:7 and AUDITION 16:1 are in the pairs; the DOXOLOGY member at 15:7 is weighed as closing nothing, as §2 has it.",
  "No speech in 15:5-15:8.",
  "No septet or sign member opens in 15:5-15:8; the row makes no series claim.",
  "Third row of parent P27; its last verse 15:8 stands on the C-graded seam 15:8/16:1; medium_low with the frontier flag (C12 met); vision_report; four verses.",
  "The time words of 15:5 are quoted from RP, not paraphrased; no order word in the row's own voice; no school or book name ('echoes' is said of 15:1 and 15:8 inside this book).",
  "boundary_evidence_refs entry 5 (15:7) tiers a case label EXTRACTED from Rev_rp.txt (finding; §8 rule 3 makes a case label INFERRED, and the extract carries it as REPORTED). Gap sentence at 16:1 against §8 rule 9 (finding). Two pilcrow sentences name Rev_rp.txt (finding)."],
 "W7-008": [
  "One-verse row at 16:1, both faces stated: onset on the hearing formula (AUDITION, an evidence family; 16:1 is not in the onset list, and §2 says that alone at 16:1 it opens P28), near side 15:8; close on the charge; far side 16:2 has the first ordinal, the BOWL formula and an RP pilcrow. The opening face leans on 'the closed sanctuary of 15:8', which the bytes do not say (finding). The writer-part validator warns that 16:1 is outside §6's one-verse candidates; §6's own table gives 16:1 as an example of audition.",
  "AUDITION at 16:1 is in the pairs; the row does not call it an onset family.",
  "A legein form introduces the charge at 16:1; it ends where 16:2 has a narrative verb with a new subject, which the row names. The voice is unnamed in the text and in the row; 16:1 is outside the speaker spans of §8 rule 7.",
  "16:1 is no septet member and the row claims none: it says the verse governs the series and that the register counts 16:2 by itself.",
  "First row of parent P28; its verse 16:1 stands on the C-graded seam 15:8/16:1; medium_low with the frontier flag (C12 met); unit_type audition, in the §6 list.",
  "No order word, school or book name in the row at 16:1.",
  "No WEB quotation. Gap sentence at 16:1 against §8 rule 9 (finding). One pilcrow sentence names Rev_rp.txt (finding)."],
 "W7-009": [
  "Onset at 16:2: the first ordinal and the BOWL formula (BOWL pair; onset list) with an RP pilcrow at 16:2; near side the charge of 16:1. Close on the effect; far side 16:3 has the BOWL formula and an RP pilcrow. Both sides stated.",
  "BOWL at 16:2 is in the pairs; no other family pair at 16:2.",
  "No speech in 16:2.",
  "The ordinal of 16:2 is quoted from RP as the text gives it and the series register of §5 is cited; nothing is said of what stands between members (C4 met: 16:2 is a BOWL pair).",
  "Parent P28; septet_member; medium; a one-verse member row is a §6 candidate at 16:2. The rival weighed is a join back to 16:1; the grouped row of adjoining members, which §6 and the plan name as the rival to weigh, is absent (concern).",
  "No order word, school or book name at 16:2; the beast is named by the text's word.",
  "No WEB quotation. Two pilcrow sentences name Rev_rp.txt (finding). The sign denial at 16:2 is written 'lacks a sign', outside the denial forms the T3B ruling binds (finding); the denial itself is true (16:2 is no key of sbl_variant_sites)."],
 "W7-010": [
  "Onset at 16:3: the second ordinal with the BOWL formula (BOWL pair; onset list) and an RP pilcrow at 16:3; near side the end of 16:2. Close on the effect; far side 16:4 has the third ordinal, the BOWL formula and an RP pilcrow. Both sides stated.",
  "BOWL at 16:3 is in the pairs; no other family pair at 16:3.",
  "No speech in 16:3.",
  "The ordinal of 16:3 is quoted from RP and the series register is cited (C4 met); the register lists verses and no ordinals, so 'bowl two of seven' rests on the quoted ordinal.",
  "Parent P28; septet_member; medium; a one-verse member row is a §6 candidate at 16:3; the grouped rival (16:3 with 16:4) is weighed and answered from the formula at 16:4.",
  "No order word, school or book name at 16:3.",
  "No WEB quotation. One pilcrow sentence names Rev_rp.txt (finding); the pilcrow at 16:4 is rightly sourced to pmarks_Rev.json."],
 "W7-011": [
  "Onset at 16:4: the third ordinal with the BOWL formula (BOWL pair; onset list) and an RP pilcrow at 16:4; near side the effect of 16:3. Close at 16:7 with the altar's words; far side 16:8 has the fourth ordinal, the BOWL formula and an RP pilcrow. No RP pilcrow stands at 16:5, 16:6 or 16:7.",
  "BOWL 16:4, AUDITION 16:5 and 16:7 and PANTOKRATOR_TITLE 16:7 are in the pairs; the hits at 16:5 and 16:6 come from control keys, are no family pairs and need no claim.",
  "Legein forms introduce speech at 16:5 and 16:7; the first speech ends where 16:7 has a first-person narrative verb and a new speaker, the second where 16:8 resumes the narrative with a new subject; the row names both. The hymn stays in the row of the member it answers (§2 ruling 3); the row is not typed hymn.",
  "The ordinal of 16:4 is quoted from RP and the series register is cited (C4 met).",
  "Parent P28; septet_member; medium; four verses (16:4-16:7); the rival that gives 16:5-16:7 a hymn row is weighed.",
  "The speakers of 16:5 and 16:7 are named by the text's words (the angel of the waters, the altar); no order word, school or book name.",
  "'they became' is verbatim in WEB 16:4. The sentence that carries it is the disclosure_line of rev_web_departures.v1.json at 16:4, copied with no tier word and no file named; it is the only untiered sentence in the part (s03_diag.py section C; the suite's universals member flags the same sentence) (finding)."],
 "W7-012": [
  "Onset at 16:8: the fourth ordinal with the BOWL formula (BOWL pair; onset list) and an RP pilcrow at 16:8; near side the altar's words of 16:7. Close at 16:9 on the refusal; far side 16:10 has the fifth ordinal, the BOWL formula and an RP pilcrow. No RP pilcrow at 16:9.",
  "BOWL 16:8 and KAI_EDOTHE 16:8 are in the pairs.",
  "No speech in 16:8-16:9.",
  "The ordinal of 16:8 is quoted from RP and the series register is cited (C4 met).",
  "Parent P28; septet_member; medium; two verses (16:8-16:9); the grouped rival 16:8-16:11 is weighed and answered from the formula at 16:10.",
  "No order word, school or book name in 16:8-16:9.",
  "No WEB quotation. Two pilcrow sentences (16:8, 16:10) name Rev_rp.txt (finding)."],
 "W7-013": [
  "Onset at 16:10: the fifth ordinal with the BOWL formula (BOWL pair; onset list) and an RP pilcrow at 16:10; near side the refusal of 16:9. Close at 16:11 on the second refusal; far side 16:12 has the sixth ordinal, the BOWL formula and an RP pilcrow. No RP pilcrow at 16:11.",
  "BOWL at 16:10 is in the pairs; no other family pair in 16:10-16:11.",
  "No speech in 16:10-16:11.",
  "The ordinal of 16:10 is quoted from RP and the series register is cited (C4 met).",
  "Parent P28; septet_member; medium; two verses (16:10-16:11); the grouped rival 16:8-16:11 is weighed.",
  "'echoes' is said of 16:9 and 16:11 inside this book; no order word, school or book name; the beast is named by the text's word.",
  "No WEB quotation. One pilcrow sentence (16:10) names Rev_rp.txt (finding). The sign denial at 16:10 and 16:11 is written 'no SBLGNT sign', outside the denial forms the T3B ruling binds (finding); the denial itself is true."],
 "W7-014": [
  "Onset at 16:12: the sixth ordinal with the BOWL formula (BOWL pair; onset list) and an RP pilcrow at 16:12; near side the refusal of 16:11. Close at 16:16 on the place name; far side 16:17 has the seventh ordinal, the BOWL formula and an RP pilcrow. No RP pilcrow at 16:13 to 16:16.",
  "BOWL 16:12, VISION 16:13 and BEATITUDE 16:15 are in the pairs. The kai eidon of 16:13 is weighed as row-internal with its rival argued; the beatitude of 16:15 opens no row, as limit (d) of the device-onset decision has it.",
  "16:15 is a speaker span of §8 rule 7: the row names the speaker 'contested (Jesus or God)', quotes the signal from RP 16:15 and says no speech formula stands before it (no legein form in 16:12-16:16, s03_diag.py section H); C3 met. The saying's end is argued from the narrative verb of 16:16.",
  "The ordinal of 16:12 is quoted from RP and the series register is cited (C4 met).",
  "Parent P28; septet_member; medium_low with the frontier flag, as §7 expects for 16:12-16:16; five verses; 16:15 is not split out, as the target disposes.",
  "The place of 16:16 is named by the text's word and the figures of 16:13 are identified with no one; 'the war that the dried river makes ready' is tiered INFERRED and stays inside one member; no school or book name.",
  "No WEB quotation. 'so the verb of 16:14 frames the interjection, as Rev_rp.txt reads (EXTRACTED)' tiers a framing reading EXTRACTED (counted in the pattern finding; the extract gives one lemma for the two forms as REPORTED). The pilcrow sentences (16:12, 16:17, 16:13) are rightly sourced to pmarks_Rev.json."],
 "W7-015": [
  "Onset at 16:17: the seventh ordinal with the BOWL formula (BOWL pair; onset list) and an RP pilcrow at 16:17; near side the place name of 16:16. Close at 16:21; far side 17:1 has the DEURO_DEIXO formula; the seam 16:21/17:1 is graded B. No RP pilcrow at 16:18 to 16:21.",
  "BOWL 16:17, THEOPHANY_CATALOGUE 16:18 and DEURO_DEIXO 17:1 are in the pairs; the catalogue is weighed as closing-side texture, as §2 has it, and counts against a row that would open at 16:18.",
  "A legein form introduces the one-word cry at 16:17; it ends where 16:18 has a narrative verb with new subjects. The voice is named only by the text's words (from the sanctuary, from the throne); 16:17 is outside the speaker spans of §8 rule 7.",
  "The ordinal of 16:17 is quoted from RP and the series register is cited (C4 met); nothing is said of what stands between members.",
  "Last row of parent P28, ending at the parent's end 16:21; septet_member; medium on a B-graded seam; five verses; the rival that splits 16:18-16:21 off is weighed.",
  "The city of 16:19 is not named or identified; no order word, school or book name.",
  "No WEB quotation. The gap sentence at 17:1 states a cause that §8 rule 9 calls UNAVAILABLE (finding). One pilcrow sentence (16:17) names Rev_rp.txt (finding). The rival sentence tiers the absence of a speech formula at 16:18 EXTRACTED from the device inventory, which carries no legein family, and the denial shares its sentence (finding)."],
}


def greek_runs(obj, acc):
    if isinstance(obj, str):
        acc.extend(re.findall(r"[Ͱ-Ͽἀ-῿⸀-⸅](?:[Ͱ-Ͽἀ-῿⸀-⸅\s,.;·’'᾽ʼ\-]*[Ͱ-Ͽἀ-῿⸀-⸅])?", obj))
    elif isinstance(obj, dict):
        for v in obj.values():
            greek_runs(v, acc)
    elif isinstance(obj, list):
        for v in obj:
            greek_runs(v, acc)


def jread(name):
    s = open(os.path.join(WORK, name), encoding="utf-8").read()
    try:
        return json.loads(s[s.index("{"):])
    except Exception:
        return {"_unparsed_tail": s[-300:]}


def patched_report():
    rep = json.load(open(os.path.join(WORK, "patched", "W7_rows.jsonl.validator_report.json"), encoding="utf-8"))

    def dig(o, key):
        if isinstance(o, dict):
            if key in o and isinstance(o[key], dict):
                return o[key]
            o = list(o.values())
        if isinstance(o, list):
            for v in o:
                r = dig(v, key)
                if r is not None:
                    return r
        return None
    return dig(rep, "universals") or {}, dig(rep, "ngram7") or {}, dig(rep, "register") or {}


def patched_report():
    rep = json.load(open(os.path.join(WORK, "patched", "W7_rows.jsonl.validator_report.json"), encoding="utf-8"))

    def dig(o, key):
        if isinstance(o, dict):
            if key in o and isinstance(o[key], dict):
                return o[key]
            o = list(o.values())
        if isinstance(o, list):
            for v in o:
                r = dig(v, key)
                if r is not None:
                    return r
        return None
    return dig(rep, "universals") or {}, dig(rep, "ngram7") or {}, dig(rep, "register") or {}


def main():
    mode = sys.argv[1]
    F, MC = build_findings()
    marks_ok = sum(1 for v in MC.values() if v["ok"])
    byrow = {}
    for f in F:
        byrow.setdefault(f["row_id"], []).append(f)
    rows_checked = [{"row_id": r["decision_id"], "checks": [{"step": STEPS[i], "result": CH[r["decision_id"]][i]} for i in range(7)]} for r in ROWS]
    # patched private copy
    patched = copy.deepcopy(ROWS)
    pby = {r["decision_id"]: r for r in patched}
    applied = 0
    for f in F:
        ec = f["exact_correction"]
        if ec:
            cur = pby[f["row_id"]][ec["field"]]
            if isinstance(cur, str):
                assert cur.count(ec["old"]) == 1, ("apply", f["id"])
                pby[f["row_id"]][ec["field"]] = cur.replace(ec["old"], ec["new"])
            else:
                assert cur == ec["old"], ("apply whole", f["id"])
                pby[f["row_id"]][ec["field"]] = ec["new"]
            applied += 1
    if mode == "prep":
        os.makedirs(os.path.join(WORK, "patched"), exist_ok=True)
        with open(os.path.join(WORK, "patched", "W7_rows.jsonl"), "w", encoding="utf-8", newline="\n") as fh:
            for r in patched:
                fh.write(json.dumps(r, ensure_ascii=False) + "\n")
        ids = [r["decision_id"] for r in ROWS]
        for i, rid in enumerate(ids):
            rec = {"schema": "l1f_item.v1", "reviewer_id": "L1F", "attempt_id": ATT, "execution_id": EXE, "part": "W7", "row_id": rid,
                   "input_identities": {"rows_sha256": ROWS_SHA, "brief_sha256": BRIEF_SHA},
                   "checks": rows_checked[i]["checks"], "findings": byrow.get(rid, []), "status": "complete", "accepted": False}
            with open(os.path.join(WORK, "items.jsonl"), "w" if i == 0 else "a", encoding="utf-8", newline="\n") as fh:
                fh.write(json.dumps(rec, ensure_ascii=False) + "\n")
            with open(os.path.join(WORK, "cursor.json"), "w", encoding="utf-8", newline="\n") as fh:
                fh.write(json.dumps({"next": ids[i + 1] if i + 1 < len(ids) else "DONE", "saved": i + 1}) + "\n")
        print("prep: findings", len(F), "| exact corrections applied to the patched copy", applied, "| marks check rows OK", marks_ok, "of", len(MC))
        for rid, v in MC.items():
            if not v["ok"]:
                print("  MARKS DIFF", rid, v)
        print("slices:", g(14, 13, 0, 2), "|", g(14, 12, 0, 1), "|", g(14, 13, 6, 7), "|", cap(14, 15), "|", g(14, 17, 11, 16), "|", g(14, 17, 0, 7), "|", g(15, 1, 20, 21), "|", g(15, 8, 23, 24), "|", g(15, 1, 10, 12), "|", g(15, 2, 8, 10))
        print("slices:", g(15, 2, 8, 25), "|", g(15, 3, 0, 2), "|", g(15, 8, 15, 22), "|", g(15, 5, 5, 8), "|", g(15, 7, 16, 20), "|", g(16, 1, 4, 7), "|", g(16, 1, 8, 11), "|", g(16, 4, 16, 19), "|", g(16, 17, 22, 23))
        return
    # ---- final
    suite2 = jread("t2_suite.txt")
    til2, cite2, marks2, wp2 = jread("t2_tiling.txt"), jread("t2_cite.txt"), jread("t2_marks.txt"), jread("t2_wpart.txt")
    RC = dict(l.split() for l in open(os.path.join(WORK, "t2_rc.txt"), encoding="utf-8").read().split("\n") if l.strip())
    RC = {k: int(v) for k, v in RC.items()}
    assert sha(os.path.join(SP, r"Rev\review\BRIEF_L1F_W7.md")) == BRIEF_SHA
    U2, N7, RG2 = patched_report()
    patched_sha = sha(os.path.join(WORK, "patched", "W7_rows.jsonl"))
    assert sha(os.path.join(SP, r"Rev\review\BRIEF_L1F_W7.md")) == BRIEF_SHA
    U2, N7, RG2 = patched_report()
    patched_sha = sha(os.path.join(WORK, "patched", "W7_rows.jsonl"))
    tool_runs = [
        {"tool": "sha256 of the brief (shell, before the brief was read; hashlib in work/s05_build.py final, before this file was written)", "args": "SP/Rev/review/BRIEF_L1F_W7.md", "rc": 0, "result": "equal to the launch message's digest both times; the continuation contract's digest is one of the 26 pins in the next entry"},
        {"tool": "work/s01_setup.py", "args": "(none); run twice, the second time with its output saved to work/s01_out.txt because the first output was too long to display", "rc": 0, "result": "26 of 26 pinned inputs matched; rows copied to work/W7_rows.jsonl (sha256 equal to the pin, 60408 bytes, 0 CR); 15 rows, 23 fields, the same keys in every row; digests recorded in work/pins_record.json"},
        {"tool": "work/s02_dump.py", "args": "(none)", "rc": 0, "result": "work/rows_dump.txt (544 lines, every row read whole) and work/facts_dump.txt (453 lines: WEB and RP text of 13:18-17:1, pmarks, inventory pairs, plan, departures, the three rulings' keys)"},
        {"tool": "SP/Rev/tools/run_validator_suite.py", "args": "work/W7_rows.jsonl", "rc": 0, "result": "hard_status GREEN; dead_members 0; triage_flags 457 (universals FLAGS 1: the W7-011 departure sentence; register FLAGS 456: governance_tooling 263, staged_file_stem 193); citation_sweep GREEN; greek_normalize_dryrun ok=246 fixed=0 defects=0; web_quotes GREEN; refs_mirror GREEN; mark_symmetry GREEN; ngram7 GREEN; cap_sweep GREEN; role_tokens GREEN; placeholders GREEN"},
        {"tool": "SP/Rev/tools/check_tiling.py", "args": "work/W7_rows.jsonl --range Rev.14.1-Rev.16.21", "rc": 0, "result": "GREEN; 49 of 49 verses covered; 15 decisions; 0 problems"},
        {"tool": "SP/Rev/tools/citation_sweep.py", "args": "work/W7_rows.jsonl", "rc": 0, "result": "GREEN; 0 problems; 0 nfd_degraded; 0 sbl_sigla_stripped; 0 zone_ref_warns"},
        {"tool": "SP/Rev/tools/check_marks.py", "args": "work/W7_rows.jsonl", "rc": 0, "result": "GREEN; rows_checked 15; rows_citing_marks 15; 0 flags; 0 warns"},
        {"tool": "SP/Rev/writer_lanes/_validate_writer_part_rev.py", "args": "work/W7_rows.jsonl --part W7", "rc": 0, "result": "verdict GREEN; tiling EXACT; 49 verses; confidence medium 9, medium_low 6; unit types audition, septet_member, vision_report; 1 warning (W7-008: one-verse row at 16:1, outside §6's candidates)"},
        {"tool": "work/s03_diag.py", "args": "(none); output in work/s03_out.txt", "rc": 0, "result": "U+00B6 in Rev_rp.txt 0; 0 of 65 RP paragraph starts at a chapter's first verse; 20 sentences name Rev_rp.txt beside a pilcrow claim; 6 gap sentences; 1 untiered sentence (W7-011); 41 of 60 WARRANT entries EXTRACTED with a meaning verb; the clause that opens 14:17 opens 14:15 (7 tokens) and 14:18 (4 tokens); no closing verb in 15:5-15:8 or 16:1; legein forms at 14:7 14:8 14:9 14:13 14:18 15:3 16:1 16:5 16:7 16:17; hode forms head 13:18 and 14:12; rule 5 and book-name lexicons 0 hits; no unquoted 5-word WEB run; both English quotations found in the WEB; extract 2772 lines"},
        {"tool": "work/s04_diag2.py", "args": "(none); output in work/s04_out.txt", "rc": 0, "result": "extract lemma and parse rows for 15:1/15:8, 16:14/16:16, 15:7 and the nouns of 15:2; zone, edition-name, majuscule and :interior scans 0 hits; the only dotted digit pair is the licence string of the attribution line; 2 sign denials outside the T3B forms; all 19 correction anchors occur once. Its section 5 (pilcrow and sign lists) used a faulty sentence splitter and reported 14 rows differing: that output is an artifact and is superseded by the marks check of s05_build.py"},
        {"tool": "work/s05_build.py", "args": "prep four times and final four times: run 1 exposed three wrong token slices and a sentence-level artifact of the marks check at W7-005; run 2's correction wording failed the 7-gram gate on the patched copy (see the suite entry below); run 3 revised that wording; run 4 changed no correction and rebuilt the records; the last final run corrected only this entry's own count. The lane used about 70 to 75 tool calls against a budget of roughly 45", "rc": 0, "result": "marks check with the corrected splitter: %d of 15 rows state exactly the RP pilcrows (first verse, interior, verse after the last) and the SBLGNT sign verses that pmarks_Rev.json holds, and deny none that it holds; %d findings built; %d exact corrections applied to work/patched/W7_rows.jsonl; work/items.jsonl (15 lines) and work/cursor.json written" % (marks_ok, len(F), applied)},
        {"tool": "SP/Rev/tools/run_validator_suite.py", "args": "work/patched/W7_rows.jsonl (this lane's corrections applied; a form test of the corrections only)", "rc": RC["suite"], "result": "hard_status %s; triage_flags %s (457 before the corrections); dead_members %s; per_check %s; universals flag_count %s (the W7-011 sentence again, flagged on its claim 'with no stated subject', which the correction keeps because it is the file's own line); register flag_count %s (456 before); ngram7 worst reuse %s rows against a gate of %s. An earlier wording of this lane's corrections, run the same way, returned rc 1 and hard_status RED: ngram7 RED (the 7-gram 'at as pmarks rev json records extracted' reached the gate of 10 rows) and 7 universals flags on the word 'first'; the replacement wording was revised, and this entry reports the run on the wording now in findings (patched copy sha256 %s)" % (suite2.get("hard_status"), suite2.get("triage_flags"), suite2.get("dead_members"), json.dumps(suite2.get("per_check"), ensure_ascii=False), U2.get("flag_count"), RG2.get("flag_count"), (N7.get("worst_reuse") or [{}])[0].get("rows"), N7.get("gate"), patched_sha)},
        {"tool": "grep and sed (shell), one Grep call, one ranged Read", "args": "work/W7_rows.jsonl lines 2, 5, 11 and 15; SP/Rev/Rev_rp.txt verses 13:18, 16:4 and 16:17; SP/Rev/book_strategy_Rev.md line 281; the heads of the five saved tool outputs; the argument lines of the five tools", "rc": 0, "result": "printed the row sentences the corrections touch, three RP verse lines, rule 6 whole and each tool's argument form; two pattern searches (one in book_strategy_Rev.md, one in TOOLKIT.md) matched nothing and were replaced by the ranged read and by the tools' own argument lines"},
        {"tool": "SP/Rev/tools/check_tiling.py, citation_sweep.py, check_marks.py; SP/Rev/writer_lanes/_validate_writer_part_rev.py", "args": "work/patched/W7_rows.jsonl (--range Rev.14.1-Rev.16.21; --part W7)", "rc": max(RC["tiling"], RC["cite"], RC["marks"], RC["wpart"]), "result": "tiling %s; citation_sweep %s (problems %s); check_marks %s (flags %s); writer-part validator %s (problems %s)" % (til2.get("status"), cite2.get("status"), len(cite2.get("problems", [])), marks2.get("status"), marks2.get("flag_count"), wp2.get("verdict"), len(wp2.get("problems", [])))},
    ]
    targets = [
        {"target": "12:1-14:20 the great signs cycle; the 12:18/13:1 variant and versification seam",
         "rows": ["W7-001", "W7-002", "W7-003", "W7-004"], "follows_disposition": True,
         "evidence": ["the disposition's duties (the C-graded seam 12:17/13:1, the standing clause as a disclosure object, low for the row holding 13:1) all fall in part W6; s04_diag2.py section 4: no W7 row writes a 12:18 or 13:1 token in any field",
                      "W7-001 to W7-004 lie in parents P24, P25 and P26 with no straddle (check_tiling GREEN, 49 of 49; writer-part validator tiling EXACT)",
                      "no row uses 'cycle' or any banned order word of §8 rule 4 in its own voice (s03_diag.py section I, every hit read)",
                      "open inside these rows: the split at 14:12/14:13 (L1F-W7-005) and the unnamed end signals at 14:11/14:12 (L1F-W7-003), which the disposition does not address"]},
        {"target": "15:1-16:21 bowls with the 15:2-4 hymn",
         "rows": ["W7-005", "W7-006", "W7-007", "W7-008", "W7-009", "W7-010", "W7-011", "W7-012", "W7-013", "W7-014", "W7-015"], "follows_disposition": True,
         "evidence": ["P27 (15:1-15:8) is rows W7-005 to W7-007 and P28 (16:1-16:21) is rows W7-008 to W7-015, both in this part, no row across 15:8/16:1 (check_tiling GREEN)",
                      "the hymn at 15:3-15:4 stays with its introduction: W7-006 is 15:2-15:4, with the legein form of 15:3 and the end signal at 15:5 named",
                      "'whether 15:2-15:4 faces back is a row question': W7-006 treats it as one, but argues it only as a join to 15:1; the strategy's recorded rival (with what precedes) and the back-links measured in 15:2 are not weighed (L1F-W7-017), and limit (a)'s example 15:2 is unanswered (L1F-W7-016)",
                      "15:8/16:1 is graded C: W7-007 (ending 15:8) and W7-008 (opening 16:1) both state the grade, name the no-seam rival and are medium_low, under C12's ceiling; two of their supporting sentences misstate 15:8 (L1F-W7-019, L1F-W7-023)",
                      "16:15 is not split out: W7-014 is 16:12-16:16, with the speaker 'contested (Jesus or God)' and its signal quoted from RP 16:15 (C3 met)"]},
        {"target": "Majority-text vs NA28 readings disclosed at every affected row",
         "rows": ["W7-006"], "follows_disposition": True,
         "evidence": ["of the five readings the disposition lists, 15:3 lies in this part: W7-006 quotes RP and SBLGNT at 15:3 and the WEB's 'King of the nations' (found verbatim in Rev_web_clean.txt 15:3, s03_diag.py section K); both Greek readings are bound byte for byte by the suite (citation_sweep GREEN; greek_normalize_dryrun ok=246, defects 0)",
                      "13:18 (also listed) is cited by W7-001 as its far side with no quotation, so no disclosure duty arises there under §8 rule 10",
                      "no row names the Nestle-Aland text or any unstaged edition (s04_diag2.py section 4: 0 hits)",
                      "every row lists exactly the SBLGNT sign verses of its span that pmarks_Rev.json holds (s05_build.py marks check: %d of 15 rows)" % marks_ok,
                      "the quote-level duty of C6 (an RP quotation at a difference verse that meets a sign or is not contiguous in SBLGNT) belongs to the original-language lens and is not tested here"]},
    ]
    summary = {"defects": sum(1 for f in F if f["kind"] == "DEFECT"), "concerns": sum(1 for f in F if f["kind"] == "CONCERN"),
               "by_tier": {t: sum(1 for f in F if f["tier"] == t) for t in ("byte", "row", "tier", "wording")}}
    D = {"attempt_id": ATT, "execution_id": EXE, "book": "Rev", "lane": "L1F", "part": "W7", "model_ordered": "Fable",
         "rows_file": {"path": "Rev/writer_landed/W7/W7_rows.jsonl", "sha256": ROWS_SHA},
         "rows_reviewed": [r["decision_id"] for r in ROWS],
         "findings": F, "rows_checked": rows_checked, "target_answers": targets, "tool_runs": tool_runs,
         "greek_collation": None, "summary": summary,
         "unresolved_uncertainty": [
             {"what": "The binding strategy points two ways at 15:1/15:2: §2's device-onset decision, limit (a), lists 15:2 as a row-internal kai eidon, while §6 expects 15:1 as a one-verse row (which makes 15:2 a row onset) and §5 records the RP pilcrow at 15:2.", "why_it_matters": "W7-005 and W7-006 follow §6; if limit (a) governs, the two rows merge. Only the BOSS can say which sentence of the strategy rules."},
             {"what": "At 15:8/16:1 the rows give no text evidence against the recorded no-seam rival beyond the hearing formula of 16:1; the seven angels, the bowls and the sanctuary continue across the seam, and a row may not straddle a parent seam.", "why_it_matters": "The seam is the strategy's (graded C); the rows disclose it at medium_low. Whether the parent seam itself stands is outside a row review."},
             {"what": "§8 rule 9 also asks a row to 'say what you conclude from each' mark. The rows disclose every RP pilcrow correctly, but say what they conclude from a present pilcrow only at 14:13 (W7-002's rival). Convention C8 is not in this lens's list, so this is recorded here and not as a finding.", "why_it_matters": "If the other lens does not carry C8 either, the omission goes unruled across the part."},
             {"what": "The suite's register member raises 456 triage flags on file and tool names in row prose, which §8 rule 3 requires beside EXTRACTED and MEASURED.", "why_it_matters": "A flag is a question, and here the check and the binding rule pull against each other; this lane treats the flags as no finding and cannot settle the conflict."},
             {"what": "The exact corrections were tested for form only: with all of them applied to a private copy the suite, the tiling check, the citation sweep, the mark checker and the writer-part validator were re-run (results in tool_runs). The replacement wording is this lane's suggestion; ngram7 was measured inside this part only, and an earlier wording of the pilcrow-source corrections failed that gate at 10 rows.", "why_it_matters": "Six gap sentences and eleven pilcrow-source corrections receive similar wording; pooled with other parts' rows the 7-gram gate could behave differently, so the BOSS may prefer to keep the fact of each correction and let the wording vary."},
             {"what": "Whether 'God' is the right second candidate for the speaker of 16:15 (W7-014) cannot be tested on the bytes; the closed list of §8 rule 7 allows it and the row's signal is quoted.", "why_it_matters": "A different pair of candidates would change the row's speaker note, not its span."},
             {"what": "Greek byte detail, the RP/SBLGNT quote-level disclosures (C6) and the word-study layer beyond the four lookups cited were left to the original-language lens.", "why_it_matters": "This lane's clean result on quotations rests on the suite's binding checks and on its own two English lookups, not on a reading of every Greek quotation."}],
         "e19_selfreport": "I ran no listing and no glob, and no existence check: every file was opened by the exact path the brief gives or by an exact path under my own OUT; no tool call named a directory as its path; I opened no transcript, .output file or compaction summary.",
         "limit": "one lens; candidate-only, non-authorizing research review"}
    runs = []
    greek_runs(D, runs)
    uniq = sorted(set(runs))
    in_rp = [r for r in uniq if r in RP_RAW]
    in_sbl_only = [r for r in uniq if r not in RP_RAW and r in SBL_RAW]
    missing = [r for r in uniq if r not in RP_RAW and r not in SBL_RAW]
    D["greek_collation"] = {"strings_checked": len(runs), "all_found": not missing,
                            "method": "work/s05_build.py: every Greek-script run in every string of this deliverable (%d runs, %d distinct) tested as an exact substring of SP/Rev/Rev_rp.txt (%d distinct found) or, failing that, of SP/Rev/Rev_sbl.txt with its signs (%d distinct); %d found in neither. Runs this lane wrote were sliced by token index from the RP verse line and asserted to be substrings of that line; the rest stand inside row text quoted in old, new or evidence strings" % (len(runs), len(uniq), len(in_rp), len(in_sbl_only), len(missing))}
    assert summary["defects"] + summary["concerns"] == len(F)
    for f in F:
        assert ("no_correction_reason" in f) == (f["exact_correction"] is None)
    text = json.dumps(D, ensure_ascii=False, indent=1) + "\n"
    assert "\r" not in text
    with open(os.path.join(OUT, "lens_L1F_W7.json"), "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    print("final: findings", len(F), summary, "| greek runs", len(runs), "distinct", len(uniq), "missing", missing[:5])
    print("patched suite:", suite2.get("hard_status"), suite2.get("triage_flags"), json.dumps(suite2.get("per_check"), ensure_ascii=False))
    print("patched others:", til2.get("status"), cite2.get("status"), len(cite2.get("problems", [])), marks2.get("status"), marks2.get("flag_count"), wp2.get("verdict"), wp2.get("problems"), wp2.get("warnings"))
    print("rc:", RC, "| CR bytes:", open(os.path.join(OUT, "lens_L1F_W7.json"), "rb").read().count(b"\r"), "| sha256:", sha(os.path.join(OUT, "lens_L1F_W7.json")))
    print("by row:", {k: len(v) for k, v in byrow.items()})
    rep2 = json.load(open(os.path.join(WORK, "patched", "W7_rows.jsonl.validator_report.json"), encoding="utf-8"))

    def find(o, key):
        if isinstance(o, dict):
            if key in o and isinstance(o[key], dict):
                return o[key]
            for v in o.values():
                r = find(v, key)
                if r is not None:
                    return r
        elif isinstance(o, list):
            for v in o:
                r = find(v, key)
                if r is not None:
                    return r
        return None
    u, n7, rg = find(rep2, "universals") or {}, find(rep2, "ngram7") or {}, find(rep2, "register") or {}
    print("patched universals:", u.get("claims_seen"), u.get("flag_count"), u.get("tier_vocabulary_dampened"))
    for fl in u.get("flags", []):
        print("  U", fl.get("path"), "| claim:", fl.get("claim"), "| ctx:", fl.get("context", "")[-110:])
    print("patched ngram7:", n7.get("status"), json.dumps(n7.get("offending_7grams"), ensure_ascii=False)[:300], "| worst:", json.dumps(n7.get("worst_reuse", [])[:3], ensure_ascii=False))
    print("patched register:", rg.get("flag_count"), rg.get("by_class"))
    rep2 = json.load(open(os.path.join(WORK, "patched", "W7_rows.jsonl.validator_report.json"), encoding="utf-8"))

    def find(o, key):
        if isinstance(o, dict):
            if key in o and isinstance(o[key], dict):
                return o[key]
            for v in o.values():
                r = find(v, key)
                if r is not None:
                    return r
        elif isinstance(o, list):
            for v in o:
                r = find(v, key)
                if r is not None:
                    return r
        return None
    u, n7, rg = find(rep2, "universals") or {}, find(rep2, "ngram7") or {}, find(rep2, "register") or {}
    print("patched universals:", u.get("claims_seen"), u.get("flag_count"), u.get("tier_vocabulary_dampened"))
    for fl in u.get("flags", []):
        print("  U", fl.get("path"), "| claim:", fl.get("claim"), "| ctx:", fl.get("context", "")[-110:])
    print("patched ngram7:", n7.get("status"), json.dumps(n7.get("offending_7grams"), ensure_ascii=False)[:300], "| worst:", json.dumps(n7.get("worst_reuse", [])[:3], ensure_ascii=False))
    print("patched register:", rg.get("flag_count"), rg.get("by_class"))


main()
