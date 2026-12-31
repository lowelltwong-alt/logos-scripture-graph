"""gen_w4_rows.py - builds W4_rows (Revelation 6:1-8:5) for rev_writer_W4_a1#e1.
Every Greek string is sliced by token index from Rev_rp.txt / Rev_sbl.txt and asserted byte-exact; every WEB quote is
asserted present in Rev_web_clean.txt. MEASURED facts named in the rows are computed here and asserted.
Writes only: <work>/W4_rows.work.jsonl and <work>/gen_review.txt."""
import sys, json, re
sys.dont_write_bytecode = True
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
WORK = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_w\lane_W4\work"
sys.path.insert(0, SP + r"\Rev\tools")
import rev_lib as R

wit = R.load_witnesses()
RP, SBL, WEB = wit["rp"], wit["sbl"], wit["web"]
pm = R.load_pmarks()
dinv = json.load(open(SP + r"\Rev\rev_device_inventory.json", encoding="utf-8"))
deps = json.load(open(SP + r"\Rev\rev_web_departures.v1.json", encoding="utf-8"))
ATTR_G, ATTR_E = dinv["attribution"]["greek"], dinv["attribution"]["english"]
DEP = {d["ref"]: d["disclosure_line"] for d in deps["departure_list"]}
K = lambda r: tuple(int(n) for n in r.split(".")[1:])
SIGNS = {K(r) for r in pm["sbl_variant_sites"]}
PUNCT = ",.·;:"
review = []


def _slice(txt, c, v, i, n, label):
    toks = txt.split(" ")
    s = " ".join(toks[i:i + n]).rstrip(PUNCT)
    assert s and s in txt, (label, c, v, i, n, s)
    review.append("%s %d:%d [%d+%d] %s" % (label, c, v, i, n, s))
    return s


def rq(c, v, i, n):
    return _slice(RP[(c, v)], c, v, i, n, "RP ")


def sq(c, v, i, n):
    return _slice(SBL[(c, v)], c, v, i, n, "SBL")


def g(c, v, i, n):
    return "%s (rp:Rev.%d.%d)" % (rq(c, v, i, n), c, v)


def s(c, v, i, n):
    return "%s (sbl:Rev.%d.%d)" % (sq(c, v, i, n), c, v)


def gq(c, v, i, n):
    return rq(c, v, i, n)


def sqq(c, v, i, n):
    return sq(c, v, i, n)


def w(c, v, phrase):
    t = WEB[(c, v)].replace("[fn]", "")
    assert phrase in t, (c, v, phrase)
    review.append("WEB %d:%d %s" % (c, v, phrase))
    return "\u201c%s\u201d (web:Rev.%d.%d)" % (phrase, c, v)


def signs_in(a, b):
    order = [(c, x) for c in sorted(R.LAST_VERSE) for x in range(1, R.LAST_VERSE[c] + 1)]
    i, j = order.index(a), order.index(b)
    return ["%d:%d" % x for x in order[i:j + 1] if x in SIGNS]


def lst(items):
    return items[0] if len(items) == 1 else ", ".join(items[:-1]) + " and " + items[-1]


sk = lambda t: R.skeleton(t).split()

# ---------------- MEASURED facts (asserted) ----------------
# M1: the sealing stem of 7:3 recurs in 7:4
stem = sk(rq(7, 3, 13, 1))[0][:7]
assert any(stem in t for t in sk(rq(7, 4, 0, 6))), "M1"
# M2: the participle that ends 7:5's first item ends the list at 7:8
assert sk(rq(7, 5, 0, 6))[-1] == sk(rq(7, 8, 10, 6))[-1], "M2"
# M3: the robe words of 7:9 recur in 7:13
r9, r13 = sk(rq(7, 9, 28, 3)), sk(rq(7, 13, 9, 6))
assert r9[1] in r13 and r9[2] in r13 and r9[0][:12] == r13[1][:12], "M3"
# M4: the phrase of 8:2 recurs at the end of 8:4
assert sk(rq(8, 2, 6, 3)) == sk(rq(8, 4, 14, 3)), "M4"
# M5: the angel and trumpet words of 8:2 recur in 8:6
a86, a82 = sk(rq(8, 6, 0, 9)), sk(rq(8, 2, 0, 5)) + sk(rq(8, 2, 10, 5))
for k in (sk(rq(8, 2, 3, 1))[0], sk(rq(8, 2, 4, 1))[0][:6], sk(rq(8, 2, 14, 1))[0][:7]):
    assert any(t.startswith(k) for t in a86), ("M5", k)
# M6: mid-verse pilcrow offsets in 7:5-7:8 each stand at the start of a token, before the words of 7:5's item head
head = sk(rq(7, 5, 6, 2))
mids = pm["rp_paragraph_midverse_offsets"]
MID = {}
for v in (5, 6, 7, 8):
    offs = mids["Rev.7.%d" % v]
    t = RP[(7, v)]
    toks = t.split(" ")
    starts, pos = [], 0
    for i, tk in enumerate(toks):
        if sk(" ".join(toks[i:i + 2]))[:2] == head:
            starts.append(pos)
        pos += len(tk) + 1
    assert len(starts) == 3, ("M6 item count", v, starts)
    for o in offs:
        assert any(0 < abs(o - st) <= 3 or o == st for st in starts[1:]), ("M6 near head", v, o, starts)
    MID[v] = offs
# M7: no legein-pattern form and no form of the speech verb of 7:14 in 7:15-7:17
lg = [sk(rq(6, 10, 4, 1))[0][:6], sk(rq(6, 16, 1, 1))[0][:6]]
lw = sk(rq(7, 3, 0, 1))[0]
ep = sk(rq(7, 14, 8, 1))[0][:3]
for v in (15, 16, 17):
    for t in sk(RP[(7, v)]):
        assert not (t.startswith(tuple(lg)) or t == lw or t.startswith(ep)), ("M7", v, t)

REG = "6:1 6:3 6:5 6:7 6:9 6:12 8:1"


LEADS = ["There is no RP pilcrow at ", "No RP pilcrow stands at ", "I find no RP pilcrow at "]


def _vary(n, txt):
    parts = txt.split("There is no RP pilcrow at ")
    out = parts[0]
    for k, p in enumerate(parts[1:]):
        out += LEADS[(n + k) % 3] + p
    return out


EXTRA = {
    2: ["web:Rev.6.1-Rev.6.8 [ANCHOR] the rival grouping of the four horsemen argued against here, from book_strategy_Rev.md (EXTRACTED)"],
    3: ["web:Rev.6.1-Rev.6.8 [ANCHOR] the four-horsemen grouping this row sets aside (INFERRED)"],
    5: ["rp:Rev.6.10 [QUOTE] the souls cry out and ask how long, in Rev_rp.txt (EXTRACTED)"],
    6: ["sbl:Rev.6.13 [ANCHOR] an SBL sign verse inside the span, per pmarks_Rev.json (EXTRACTED)",
        "rp:Rev.6.14 [QUOTE] the departure verse with its plural verb and pronoun, in Rev_rp.txt (EXTRACTED)",
        "rp:Rev.6.15 [QUOTE] a new subject at the head of the verse with no formula, in Rev_rp.txt (EXTRACTED)",
        "rp:Rev.6.16 [QUOTE] the speech of the kings is introduced, in Rev_rp.txt (EXTRACTED)"],
    7: ["rp:Rev.7.2 [ANCHOR] a vision formula that stays row-internal under limit (a) of book_strategy_Rev.md (EXTRACTED)",
        "rp:Rev.7.3 [QUOTE] the command to wait for the sealing, in Rev_rp.txt (EXTRACTED)",
        "rp:Rev.7.4 [QUOTE] the count of the sealed is heard, in Rev_rp.txt (EXTRACTED)",
        "rp:Rev.7.5 [ANCHOR] the tribe list starts here, in Rev_rp.txt (EXTRACTED)",
        "rp:Rev.7.6 [ANCHOR] a verse of three tribe items, in Rev_rp.txt (EXTRACTED)",
        "rp:Rev.7.7 [ANCHOR] three more tribe items, in Rev_rp.txt (EXTRACTED)"],
    8: ["rp:Rev.7.10 [QUOTE] the multitude's loud cry, in Rev_rp.txt (EXTRACTED)",
        "rp:Rev.7.11 [QUOTE] the angels enter as a new subject, in Rev_rp.txt (EXTRACTED)"],
    9: ["rp:Rev.7.14 [QUOTE] the seer replies and the elder speaks again, in Rev_rp.txt (EXTRACTED)",
        "rp:Rev.7.15 [QUOTE] a link back to the elder's words before it, in Rev_rp.txt (EXTRACTED)",
        "rp:Rev.7.16 [QUOTE] verbs I read as future, cited for the rival (INFERRED)"],
    11: ["rp:Rev.8.3 [QUOTE] another angel comes to the altar, in Rev_rp.txt (EXTRACTED)",
         "rp:Rev.8.4 [QUOTE] the setting phrase of 8:2 returns, in Rev_rp.txt (EXTRACTED)"],
}


def row(n, span, parent, unit, conf, ltg, rat, refs, sra, notes, oss, frontier):
    rat, sra, notes = [_vary(n, x) for x in rat], [_vary(n + 1, x) for x in sra], [_vary(n + 2, x) for x in notes]
    return {"decision_id": "W4-%03d" % n, "book": "Rev", "model_id": "M8_fable", "chunk_index_in_book": n,
            "span": span, "boundary_rationale": " ".join(rat), "boundary_evidence_refs": refs + EXTRA.get(n, []),
            "strongest_rejected_alternative": " ".join(sra), "literature_type_guess": ltg, "confidence": conf,
            "strong_or_hebrew_tags_used": [], "wj_or_red_letter_considered": False,
            "frontier_flag_considered": frontier, "non_authorizing": True, "review_status": "pending",
            "parent_collection": parent, "unit_type": unit, "writer_part": "W4", "writer_decision_id": "W4-%d" % n,
            "writer_attempt_id": "rev_writer_W4_a1", "observed_substrate_signals": oss,
            "device_notes": " ".join(notes + [ATTR_G + ".", ATTR_E + "."]), "language": "G"}


P13 = "P13 (The first six seals)"
P14 = "P14 (The sealing and the great multitude)"
P15 = "P15 (The seventh seal, the seven trumpets given, the altar (transition))"
rows = []

# ---------------- W4-001 6:1-6:2 ----------------
rows.append(row(1, "Rev.6.1-Rev.6.2", P13, "septet_member", "medium",
    "seal vision: the first seal and the white horse",
    ["Onset, near side of 5:14/6:1: rev_device_inventory.json lists AMEN at 5:14, where RP reads %s, and narrative verbs with the elders as subject follow, %s, closing the throne scene before it (EXTRACTED)." % (g(5, 14, 4, 3), g(5, 14, 7, 6)),
     "SBLGNT prints those words as %s and %s, per Rev_sbl.txt (EXTRACTED)." % (s(5, 14, 4, 2), s(5, 14, 6, 6)),
     "Onset, far side: 6:1 heads with the VISION and SEAL formulae, %s, and the Lamb opens %s, which rev_device_inventory.json lists as the first SEAL verse (EXTRACTED)." % (g(6, 1, 0, 4), g(6, 1, 6, 5)),
     "SBLGNT reads %s there, and both forms fall under the SEAL patterns of rev_device_inventory.json (EXTRACTED)." % s(6, 1, 0, 4),
     "Against the onset, the Lamb and the scroll of chapter 5 continue as participants (INFERRED).",
     "There is no RP pilcrow at 6:1, where a chapter starts, in pmarks_Rev.json, and I conclude nothing from that (EXTRACTED).",
     "Close, near side of 6:2/6:3: the first rider is crowned and goes out, %s, and rev_device_inventory.json lists no closing-family formula in 6:2 (EXTRACTED)." % g(6, 2, 11, 6),
     "Close, far side: 6:3 heads with the SEAL formula and its ordinal, %s, and a summons follows, %s, read from Rev_rp.txt (EXTRACTED)." % (g(6, 3, 0, 6), g(6, 3, 6, 5)),
     "The RP pilcrow at 6:3 informs this close and decides nothing alone (INFERRED).",
     "The row is one septet member: the first seal with the horse and rider its formula governs (INFERRED)."],
    ["rp:Rev.6.1 [WARRANT-onset:near] VISION and SEAL formulae head the verse in Rev_rp.txt: %s (EXTRACTED)" % gq(6, 1, 0, 4),
     "rp:Rev.5.14 [WARRANT-onset:far] AMEN and the prostration close the throne scene, in Rev_rp.txt: %s (EXTRACTED)" % gq(5, 14, 7, 6),
     "rp:Rev.6.2 [WARRANT-close:near] the first rider is crowned and goes out, in Rev_rp.txt: %s (EXTRACTED)" % gq(6, 2, 11, 6),
     "rp:Rev.6.3 [WARRANT-close:far] SEAL formula with its ordinal heads the verse in Rev_rp.txt: %s (EXTRACTED)" % gq(6, 3, 0, 6),
     "sbl:Rev.6.3 [DISCLOSURE-device] SBLGNT word order at the same SEAL formula, in Rev_sbl.txt: %s (EXTRACTED)" % sqq(6, 3, 0, 7)],
    ["Rival: 6:1-6:8 as one row for the first four seals, since rev_device_inventory.json lists SEAL_ERCHOU at 6:1, 6:3, 6:5 and 6:7, a creature's summons, %s in the first of them (SBLGNT %s), and a horse with its rider follows each summons (EXTRACTED)." % (g(6, 1, 22, 3), s(6, 1, 22, 1)),
     "I reject it because book_strategy_Rev.md section 6 keeps a septet member to one row by default, and 6:3, 6:5 and 6:7 each head with their own SEAL formula and ordinal (EXTRACTED).",
     "The grouping stays a live rival, which is why this row holds medium (INFERRED)."],
    ["SBLGNT sign verses in this span, per pmarks_Rev.json: 6:1 and 6:2 (EXTRACTED).",
     "No staged apparatus says what stands behind either sign (UNAVAILABLE).",
     "At 6:2 SBLGNT prints %s where RP reads %s, so the VISION form there is SBLGNT's own and no seam rests on it, per rev_device_inventory.json (EXTRACTED)." % (s(6, 2, 0, 6), g(6, 2, 0, 4)),
     "RP pilcrow at 6:3, the verse after this row, as pmarks_Rev.json records (EXTRACTED).",
     "That pilcrow informs the close beside the seal formula and decides nothing by itself (INFERRED).",
     "There is no RP pilcrow at 6:1 or 6:2 in pmarks_Rev.json (EXTRACTED).",
     "Series register (book_strategy_Rev.md section 5): the seals stand at %s, and this row holds the first, which the text gives as %s (EXTRACTED)." % (REG, g(6, 1, 6, 5)),
     "For Fable's end review: whether the four horsemen take a row each or one row together, the one-row-per-member question of strategy_plan_Rev.json (EXTRACTED)."],
    ["VISION at 6:1", "SEAL at 6:1", "SEAL_ERCHOU at 6:1", "AUDITION at 6:1", "KAI_IDOU at 6:2", "KAI_EDOTHE at 6:2",
     "VISION in SBLGNT at 6:2", "AMEN at 5:14", "RP pilcrow at 6:3", "SBL signs at 6:1 and 6:2"], True))

# ---------------- W4-002 6:3-6:4 ----------------
rows.append(row(2, "Rev.6.3-Rev.6.4", P13, "septet_member", "medium",
    "seal vision: the second seal and the red horse",
    ["Onset, near side of 6:2/6:3: the first member ends as its rider goes out, %s, with no closing-family formula in 6:2 by rev_device_inventory.json (EXTRACTED)." % g(6, 2, 11, 6),
     "Onset, far side: 6:3 heads with the SEAL formula and the ordinal, %s, which Rev_sbl.txt prints as %s (EXTRACTED)." % (g(6, 3, 0, 6), s(6, 3, 0, 7)),
     "At 6:3 an RP pilcrow stands, and it informs this onset without settling it (INFERRED).",
     "Inside the row the summons %s and the red horse, %s, fall under the second seal's formula (INFERRED)." % (g(6, 3, 6, 5), g(6, 4, 0, 5)),
     "Close, near side of 6:4/6:5: the second rider receives a great sword, %s, and 6:4 holds no closing-family formula in rev_device_inventory.json (EXTRACTED)." % g(6, 4, 21, 5),
     "Close, far side: 6:5 heads with the next SEAL formula and ordinal, %s, printed by SBLGNT as %s, per Rev_sbl.txt (EXTRACTED)." % (g(6, 5, 0, 7), s(6, 5, 0, 7)),
     "The RP pilcrow at 6:5 informs this reading and decides nothing by itself (INFERRED)."],
    ["rp:Rev.6.3 [WARRANT-onset:near] SEAL formula with the ordinal heads the verse in Rev_rp.txt: %s (EXTRACTED)" % gq(6, 3, 0, 6),
     "rp:Rev.6.2 [WARRANT-onset:far] the first rider goes out, closing the first member, in Rev_rp.txt: %s (EXTRACTED)" % gq(6, 2, 11, 6),
     "rp:Rev.6.4 [WARRANT-close:near] the second rider is given a sword, in Rev_rp.txt: %s (EXTRACTED)" % gq(6, 4, 21, 5),
     "rp:Rev.6.5 [WARRANT-close:far] SEAL formula with the ordinal heads the verse in Rev_rp.txt: %s (EXTRACTED)" % gq(6, 5, 0, 7),
     "sbl:Rev.6.5 [DISCLOSURE-device] the same SEAL formula in Rev_sbl.txt: %s (EXTRACTED)" % sqq(6, 5, 0, 7)],
    ["Rival: one row 6:1-6:8 for the four horsemen, on the summons %s at 6:3 that rev_device_inventory.json lists as SEAL_ERCHOU at 6:1, 6:3, 6:5 and 6:7 (EXTRACTED)." % g(6, 3, 11, 1),
     "I reject it because the default of book_strategy_Rev.md section 6 is one row per septet member, and the second seal has its own formula, ordinal and rider (EXTRACTED).",
     "A narrower rival, 6:3-6:6 pairing two horsemen, has no signal at 6:6/6:7 that 6:5 lacks, and I set it aside (INFERRED)."],
    ["SBLGNT carries a critical sign in both verses of the span, 6:3 and 6:4, as pmarks_Rev.json records them (EXTRACTED).",
     "Which reading stands behind each sign is UNAVAILABLE, no apparatus being staged (UNAVAILABLE).",
     "At 6:4 SBLGNT prints %s for RP %s, as Rev_sbl.txt and Rev_rp.txt give them (EXTRACTED)." % (s(6, 4, 0, 5), g(6, 4, 0, 5)),
     "RP pilcrow at 6:3, at the head of this row, in pmarks_Rev.json (EXTRACTED).",
     "RP pilcrow at 6:5, the verse after this row, as pmarks_Rev.json records (EXTRACTED).",
     "There is no RP pilcrow at 6:4 in pmarks_Rev.json (EXTRACTED).",
     "Each of the two pilcrows informs a seam beside a seal formula and decides nothing by itself (INFERRED).",
     "The series register of book_strategy_Rev.md section 5 lists the seals at %s, and this row holds the second, given in the text as %s (EXTRACTED)." % (REG, g(6, 3, 4, 1)),
     "For Fable's end review: one row for each horseman or one for the four, as strategy_plan_Rev.json queues it (EXTRACTED)."],
    ["SEAL at 6:3", "SEAL_ERCHOU at 6:3", "KAI_EDOTHE at 6:4", "RP pilcrow at 6:3", "RP pilcrow at 6:5",
     "SBL signs at 6:3 and 6:4"], True))

# ---------------- W4-003 6:5-6:6 ----------------
rows.append(row(3, "Rev.6.5-Rev.6.6", P13, "septet_member", "medium",
    "seal vision: the third seal, the black horse and a voice",
    ["Onset, near side of 6:4/6:5: the second member ends on the sword given to its rider, %s, and rev_device_inventory.json has no closing-family formula in 6:4 (EXTRACTED)." % g(6, 4, 21, 5),
     "Onset, far side: 6:5 heads with the SEAL formula and the ordinal, %s, which SBLGNT prints as %s, from Rev_sbl.txt (EXTRACTED)." % (g(6, 5, 0, 7), s(6, 5, 0, 7)),
     "The RP pilcrow at 6:5 informs this onset and decides nothing alone (INFERRED).",
     "Close, near side of 6:6/6:7: a voice speaks from among the creatures, %s, and its saying ends %s, read from Rev_rp.txt (EXTRACTED)." % (g(6, 6, 0, 3), g(6, 6, 17, 8)),
     "The saying prices what the balance of 6:5 weighs, so it stays inside the third seal and opens no new scene (INFERRED).",
     "Close, far side: 6:7 heads with the SEAL formula and the ordinal, %s, in Rev_rp.txt (EXTRACTED)." % g(6, 7, 0, 7),
     "At 6:7 an RP pilcrow stands, and it informs the close without settling it (INFERRED)."],
    ["rp:Rev.6.5 [WARRANT-onset:near] SEAL formula with the ordinal heads the verse in Rev_rp.txt: %s (EXTRACTED)" % gq(6, 5, 0, 7),
     "rp:Rev.6.4 [WARRANT-onset:far] the second rider's sword closes the second member, in Rev_rp.txt: %s (EXTRACTED)" % gq(6, 4, 21, 5),
     "rp:Rev.6.6 [WARRANT-close:near] the voice's saying ends the verse, in Rev_rp.txt: %s (EXTRACTED)" % gq(6, 6, 17, 8),
     "rp:Rev.6.7 [WARRANT-close:far] SEAL formula with the ordinal heads the verse in Rev_rp.txt: %s (EXTRACTED)" % gq(6, 7, 0, 7),
     "sbl:Rev.6.6 [DISCLOSURE-device] AUDITION in SBLGNT's wording, in Rev_sbl.txt: %s (EXTRACTED)" % sqq(6, 6, 0, 4)],
    ["Rival: a row boundary at 6:5/6:6, where AUDITION heads 6:6, %s, as rev_device_inventory.json lists it (EXTRACTED)." % g(6, 6, 0, 3),
     "I reject it because book_strategy_Rev.md section 2 counts AUDITION as evidence that needs a new speaker or scene to open a row, and the voice comments on the rider of 6:5 inside the same seal (EXTRACTED).",
     "The longer rival, 6:1-6:8 as one row, is set aside here on the ground stated for the first seal (INFERRED)."],
    ["Verses of this span where SBLGNT prints a sign, from pmarks_Rev.json: 6:5 and 6:6 (EXTRACTED).",
     "The variant behind each sign cannot be recovered from the witness texts at hand (UNAVAILABLE).",
     "At 6:6 SBLGNT prints %s for RP %s, from Rev_sbl.txt (EXTRACTED)." % (s(6, 6, 0, 4), g(6, 6, 0, 3)),
     "At 6:5 SBLGNT prints %s where RP has %s, so the VISION form there is SBLGNT's and bears no seam, per rev_device_inventory.json (EXTRACTED)." % (s(6, 5, 13, 6), g(6, 5, 15, 4)),
     "RP pilcrow at 6:5, at the head of this row, in pmarks_Rev.json (EXTRACTED).",
     "RP pilcrow at 6:7, the verse after the span, in pmarks_Rev.json (EXTRACTED).",
     "There is no RP pilcrow at 6:6 in pmarks_Rev.json (EXTRACTED).",
     "Both pilcrows inform their seams beside the seal formulae, and neither decides a seam alone (INFERRED).",
     "Per the series register of book_strategy_Rev.md section 5 (%s), this row holds the third seal, whose ordinal the text gives as %s (EXTRACTED)." % (REG, g(6, 5, 6, 1)),
     "For Fable's end review: whether the third seal stands as its own row or inside one row of the four horsemen (INFERRED)."],
    ["SEAL at 6:5", "SEAL_ERCHOU at 6:5", "KAI_IDOU at 6:5", "VISION in SBLGNT at 6:5", "AUDITION at 6:6",
     "RP pilcrow at 6:5", "RP pilcrow at 6:7", "SBL signs at 6:5 and 6:6"], True))

# ---------------- W4-004 6:7-6:8 ----------------
rows.append(row(4, "Rev.6.7-Rev.6.8", P13, "septet_member", "medium",
    "seal vision: the fourth seal, Death and Hades",
    ["Onset, near side of 6:6/6:7: the voice's saying ends 6:6 with %s, and no closing-family formula stands there in rev_device_inventory.json (EXTRACTED)." % g(6, 6, 17, 8),
     "Onset, far side: 6:7 heads with the SEAL formula and the ordinal, %s, read from Rev_rp.txt (EXTRACTED)." % g(6, 7, 0, 7),
     "The RP pilcrow at 6:7 informs this reading and decides nothing by itself (INFERRED).",
     "Close, near side of 6:8/6:9: the fourth rider is given authority %s, and 6:8 carries no closing-family formula per rev_device_inventory.json (EXTRACTED)." % g(6, 8, 22, 5),
     "Close, far side: 6:9 heads with the SEAL formula and the ordinal, %s, from Rev_rp.txt (EXTRACTED)." % g(6, 9, 0, 6),
     "Seen from the far side as well, rev_device_inventory.json lists SEAL_ERCHOU at 6:1, 6:3, 6:5 and 6:7 and not at 6:9, so the run of summonses ends with this row (EXTRACTED).",
     "The RP pilcrow at 6:9 informs this close and decides nothing alone (INFERRED)."],
    ["rp:Rev.6.7 [WARRANT-onset:near] SEAL formula with the ordinal heads the verse in Rev_rp.txt: %s (EXTRACTED)" % gq(6, 7, 0, 7),
     "rp:Rev.6.6 [WARRANT-onset:far] the voice's saying ends the third member, in Rev_rp.txt: %s (EXTRACTED)" % gq(6, 6, 17, 8),
     "rp:Rev.6.8 [WARRANT-close:near] the fourth rider's grant of authority, in Rev_rp.txt: %s (EXTRACTED)" % gq(6, 8, 22, 5),
     "rp:Rev.6.9 [WARRANT-close:far] SEAL formula with the ordinal heads the verse in Rev_rp.txt: %s (EXTRACTED)" % gq(6, 9, 0, 6)],
    ["Rival: the four horsemen 6:1-6:8 as one row closing where this row closes, on the summons SEAL_ERCHOU lists at 6:1, 6:3, 6:5 and 6:7 in rev_device_inventory.json, here %s (SBLGNT %s) (EXTRACTED)." % (g(6, 7, 12, 3), s(6, 7, 13, 1)),
     "I reject it as at the first seal: book_strategy_Rev.md section 6 keeps each seal to one row by default, and the fourth seal has its own formula, ordinal and rider (EXTRACTED).",
     "That rival is the strongest because the close it would share with this row is the end of the summons run (INFERRED)."],
    ["The SBL sign sites inside the span, from pmarks_Rev.json: 6:7 and 6:8 (EXTRACTED).",
     "Their content is UNAVAILABLE, as no apparatus is staged (UNAVAILABLE).",
     "At 6:8 SBLGNT prints %s for RP %s, an SBLGNT VISION form that bears no seam, per rev_device_inventory.json (EXTRACTED)." % (s(6, 8, 0, 6), g(6, 8, 0, 4)),
     "RP pilcrow at 6:7, at the head of this row, in pmarks_Rev.json (EXTRACTED).",
     "RP pilcrow at 6:9, the verse after this row, as pmarks_Rev.json records (EXTRACTED).",
     "There is no RP pilcrow at 6:8 in pmarks_Rev.json (EXTRACTED).",
     "I take each of the two as informing its seam beside a seal formula, and neither decides a seam (INFERRED).",
     "Citing the series register of book_strategy_Rev.md section 5, whose seals are %s: the fourth stands here, %s in the text (EXTRACTED)." % (REG, g(6, 7, 6, 1)),
     "For Fable's end review: whether 6:1-6:8 is one unit of four members or four rows (INFERRED)."],
    ["SEAL at 6:7", "SEAL_ERCHOU at 6:7", "KAI_IDOU at 6:8", "KAI_EDOTHE at 6:8", "VISION in SBLGNT at 6:8",
     "RP pilcrow at 6:7", "RP pilcrow at 6:9", "SBL signs at 6:7 and 6:8"], True))

# ---------------- W4-005 6:9-6:11 ----------------
rows.append(row(5, "Rev.6.9-Rev.6.11", P13, "septet_member", "high",
    "seal vision: the fifth seal, the souls under the altar and their cry",
    ["Onset, near side of 6:8/6:9: the fourth rider's grant ends 6:8, %s, and rev_device_inventory.json lists no closing-family formula in 6:8 (EXTRACTED)." % g(6, 8, 22, 5),
     "Onset, far side: 6:9 heads with the SEAL formula and the ordinal, %s, and the seer reports what he saw, %s, in Rev_rp.txt (EXTRACTED)." % (g(6, 9, 0, 6), g(6, 9, 6, 4)),
     "From the near side too, rev_device_inventory.json lists SEAL_ERCHOU at 6:1, 6:3, 6:5 and 6:7, so the pattern of the first four members does not run into 6:9 (EXTRACTED).",
     "At 6:9 an RP pilcrow stands, and it informs this onset without settling it (INFERRED).",
     "Inside the row the souls cry out, %s, asking %s, and receive an answer, %s and %s, from Rev_rp.txt (EXTRACTED)." % (g(6, 10, 0, 5), g(6, 10, 5, 2), g(6, 11, 0, 6), g(6, 11, 6, 3)),
     "Close, near side of 6:11/6:12: the answer completes the exchange that the cry of 6:10 began (INFERRED).",
     "Close, far side: 6:12 heads with the VISION and SEAL formulae and the ordinal, %s, from Rev_rp.txt (EXTRACTED)." % g(6, 12, 0, 8),
     "The RP pilcrow at 6:12 informs this close and decides nothing alone (INFERRED).",
     "Both seams carry a seal formula with its ordinal at the head of the verse and an RP pilcrow, and the row holds one exchange between the souls and the answer they receive, which is why it stands at high (INFERRED)."],
    ["rp:Rev.6.9 [WARRANT-onset:near] SEAL formula with the ordinal heads the verse in Rev_rp.txt: %s (EXTRACTED)" % gq(6, 9, 0, 6),
     "rp:Rev.6.8 [WARRANT-onset:far] the fourth rider's grant closes the fourth member, in Rev_rp.txt: %s (EXTRACTED)" % gq(6, 8, 22, 5),
     "rp:Rev.6.11 [WARRANT-close:near] the souls are answered and told to rest, in Rev_rp.txt: %s (EXTRACTED)" % gq(6, 11, 6, 3),
     "rp:Rev.6.12 [WARRANT-close:far] VISION and SEAL formulae with the ordinal head the verse in Rev_rp.txt: %s (EXTRACTED)" % gq(6, 12, 0, 8)],
    ["Rival: a row boundary at 6:10/6:11 on KAI_EDOTHE, %s, which rev_device_inventory.json lists at 6:11 (EXTRACTED)." % g(6, 11, 0, 6),
     "I reject it because book_strategy_Rev.md section 2 lists KAI_EDOTHE as row-internal evidence, and 6:11 answers the question %s with %s (EXTRACTED)." % (g(6, 10, 5, 2), g(6, 11, 11, 2)),
     "A second rival joins the fifth seal to the sixth, but 6:12 heads with its own formula and ordinal (INFERRED)."],
    ["SBLGNT sign verses here, read from pmarks_Rev.json: 6:9 and 6:11 (EXTRACTED).",
     "No staged apparatus tells what stands behind these signs (UNAVAILABLE).",
     "At 6:11 SBLGNT prints %s where RP has %s, per Rev_sbl.txt (EXTRACTED)." % (s(6, 11, 11, 3), g(6, 11, 11, 2)),
     "RP pilcrow at 6:9, at the head of this row, in pmarks_Rev.json (EXTRACTED).",
     "RP pilcrow at 6:12, the verse after this row, as pmarks_Rev.json records (EXTRACTED).",
     "There is no RP pilcrow at 6:10 or 6:11 in pmarks_Rev.json (EXTRACTED).",
     "The two pilcrows each inform a seam that a seal formula also carries, and neither decides it (INFERRED).",
     "The fifth seal, the text's %s, stands in the series register of book_strategy_Rev.md section 5 (%s) (EXTRACTED)." % (g(6, 9, 4, 1), REG)],
    ["SEAL at 6:9", "KAI_EDOTHE at 6:11", "RP pilcrow at 6:9", "RP pilcrow at 6:12", "SBL signs at 6:9 and 6:11"], False))

# ---------------- W4-006 6:12-6:17 ----------------
rows.append(row(6, "Rev.6.12-Rev.6.17", P13, "septet_member", "medium",
    "seal vision: the sixth seal, cosmic upheaval and the kings' question",
    ["Onset, near side of 6:11/6:12: the souls are told to rest %s, which closes the fifth member's exchange, and rev_device_inventory.json lists no closing-family formula in 6:11 (EXTRACTED)." % g(6, 11, 11, 2),
     "Onset, far side: 6:12 heads with the VISION and SEAL formulae and the ordinal, %s, and an earthquake follows, %s, from Rev_rp.txt (EXTRACTED)." % (g(6, 12, 0, 8), g(6, 12, 8, 4)),
     "The RP pilcrow at 6:12 informs this reading and decides nothing by itself (INFERRED).",
     "Inside the row, the sky and the earth's people answer the sixth seal with no new formula: %s and %s, in Rev_rp.txt (EXTRACTED)." % (g(6, 14, 7, 10), g(6, 15, 0, 5)),
     "Close, near side of 6:17/7:1: the kings speak, %s, and their words end on a question, %s, which the WEB renders %s, per Rev_rp.txt and Rev_web_clean.txt (EXTRACTED)." % (g(6, 16, 0, 7), g(6, 17, 9, 4), w(6, 17, "who is able to stand?")),
     "rev_device_inventory.json lists no closing-family formula in 6:17, so the near side of this parent seam rests on the end of the speech (EXTRACTED).",
     "Close, far side: 7:1 heads with VISION_META_TAUTA, %s, where SBLGNT prints %s, and four new participants enter, from Rev_rp.txt and Rev_sbl.txt (EXTRACTED)." % (g(7, 1, 0, 6), s(7, 1, 0, 5)),
     "There is no RP pilcrow at 7:1, where a chapter starts, in pmarks_Rev.json, and I conclude nothing from that (EXTRACTED).",
     "With no closing device at 6:17 the close leans on the far side's formula, and that is why the row holds medium (INFERRED)."],
    ["rp:Rev.6.12 [WARRANT-onset:near] VISION and SEAL formulae with the ordinal head the verse in Rev_rp.txt: %s (EXTRACTED)" % gq(6, 12, 0, 8),
     "rp:Rev.6.11 [WARRANT-onset:far] the fifth member's answer ends its exchange, in Rev_rp.txt: %s (EXTRACTED)" % gq(6, 11, 6, 3),
     "rp:Rev.6.17 [WARRANT-close:near] the kings' speech ends on a question, in Rev_rp.txt: %s (EXTRACTED)" % gq(6, 17, 9, 4),
     "rp:Rev.7.1 [WARRANT-close:far] VISION_META_TAUTA heads the verse in Rev_rp.txt: %s (EXTRACTED)" % gq(7, 1, 0, 6),
     "sbl:Rev.7.1 [DISCLOSURE-device] the same formula without its first word, in Rev_sbl.txt: %s (EXTRACTED)" % sqq(7, 1, 0, 5)],
    ["Rival: a row boundary at 6:14/6:15, where a new subject heads 6:15, %s, from Rev_rp.txt (EXTRACTED)." % g(6, 15, 0, 5),
     "There is no RP pilcrow at 6:15 in pmarks_Rev.json (EXTRACTED).",
     "I reject that boundary because rev_device_inventory.json lists no formula at 6:15, and the flight of the people answers the signs the sixth seal opened (EXTRACTED).",
     "The parent-level rival that would keep 7:1-7:17 with the sixth seal cannot be a row, since a row never straddles a parent seam, and it stays a parent question for Fable (INFERRED)."],
    ["SBLGNT carries a sign at 6:12, 6:13 and 6:17, the sign verses of this span in pmarks_Rev.json (EXTRACTED).",
     "No seam here rests on a sign, and the sign content is UNAVAILABLE with no apparatus staged (UNAVAILABLE).",
     "At 6:17 SBLGNT prints %s where RP has %s, per Rev_sbl.txt (EXTRACTED)." % (s(6, 17, 0, 9), g(6, 17, 0, 9)),
     DEP["Rev.6.14"],
     "RP reads %s, where the WEB has %s, and the plural verb and plural pronoun of RP are my reading of the bytes (INFERRED)." % (g(6, 14, 7, 10), w(6, 14, "Every mountain and island was moved out of its place")),
     "No seam of this row rests on 6:14 (INFERRED).",
     "RP pilcrow at 6:12, at the head of this row, in pmarks_Rev.json (EXTRACTED).",
     "There is no RP pilcrow at 6:13, 6:14, 6:15, 6:16 or 6:17 in pmarks_Rev.json (EXTRACTED).",
     "That pilcrow informs the onset beside the seal formula and decides nothing by itself (INFERRED).",
     "The sixth seal, %s in RP, stands at 6:12 in the series register of book_strategy_Rev.md section 5, among %s (EXTRACTED)." % (g(6, 12, 7, 1), REG),
     "For Fable: the boundary risk of book_strategy_Rev.md section 7 at 7:1, whether the sealing and the multitude face the sixth seal, is a parent question this row cannot settle (EXTRACTED)."],
    ["VISION at 6:12", "SEAL at 6:12", "VISION_META_TAUTA at 7:1", "RP pilcrow at 6:12", "SBL signs at 6:12, 6:13 and 6:17",
     "departure verse 6:14"], True))

# ---------------- W4-007 7:1-7:8 ----------------
mid_s = ["RP pilcrow mid-verse at 7:%d, twice, at offsets %d and %d in pmarks_Rev.json (EXTRACTED)." % (v, MID[v][0], MID[v][1]) for v in (5, 6, 7, 8)]
rows.append(row(7, "Rev.7.1-Rev.7.8", P14, "vision_report", "medium",
    "vision report: four angels, the sealing and the number of the sealed",
    ["Onset, near side of 6:17/7:1: the kings' speech ends on its question, %s, and rev_device_inventory.json lists no closing-family formula in 6:17 (EXTRACTED)." % g(6, 17, 9, 4),
     "Onset, far side: 7:1 heads with VISION_META_TAUTA, %s, and four angels holding the winds enter as new participants, from Rev_rp.txt (EXTRACTED)." % g(7, 1, 0, 6),
     "SBLGNT opens the verse without the first word, %s, so the formula stands in both witnesses, per Rev_sbl.txt (EXTRACTED)." % s(7, 1, 0, 5),
     "There is no RP pilcrow at 7:1, where a chapter starts, in pmarks_Rev.json, and I conclude nothing from that (EXTRACTED).",
     "The onset therefore rests on the far side's formula, which is one reason the row holds medium (INFERRED).",
     "Inside the row 7:2 heads with VISION, %s, but the four angels of 7:1 continue as the ones addressed, %s, so under limit (a) of book_strategy_Rev.md section 2 it is row-internal (EXTRACTED)." % (g(7, 2, 0, 4), g(7, 2, 16, 3)),
     "The command %s is answered by the number heard at 7:4, %s, and gen_w4_rows.py finds the sealing stem in both verses on the RP skeleton (MEASURED)." % (g(7, 3, 13, 3), g(7, 4, 0, 6)),
     "The tribe list opens and closes on the same participle, %s and %s, as gen_w4_rows.py confirms on the skeleton (MEASURED)." % (g(7, 5, 0, 6), g(7, 8, 10, 6)),
     "Close, near side of 7:8/7:9: the list ends at 7:8 with that participle (INFERRED).",
     "Close, far side: 7:9 heads with VISION_META_TAUTA and KAI_IDOU, %s, and the multitude enters as a new participant, in Rev_rp.txt (EXTRACTED)." % g(7, 9, 0, 7),
     "At 7:9 an RP pilcrow stands, and it informs this close without settling it (INFERRED)."],
    ["rp:Rev.7.1 [WARRANT-onset:near] VISION_META_TAUTA heads the verse in Rev_rp.txt: %s (EXTRACTED)" % gq(7, 1, 0, 6),
     "rp:Rev.6.17 [WARRANT-onset:far] the kings' speech ends on a question, in Rev_rp.txt: %s (EXTRACTED)" % gq(6, 17, 9, 4),
     "rp:Rev.7.8 [WARRANT-close:near] the list ends on its framing participle, in Rev_rp.txt: %s (EXTRACTED)" % gq(7, 8, 10, 6),
     "rp:Rev.7.9 [WARRANT-close:far] VISION_META_TAUTA and KAI_IDOU head the verse in Rev_rp.txt: %s (EXTRACTED)" % gq(7, 9, 0, 7),
     "sbl:Rev.7.1 [DISCLOSURE-device] the formula in SBLGNT's wording, in Rev_sbl.txt: %s (EXTRACTED)" % sqq(7, 1, 0, 5)],
    ["Rival: a row boundary at 7:3/7:4, where AUDITION heads 7:4, %s, turning from what is seen to what is heard, per rev_device_inventory.json (EXTRACTED)." % g(7, 4, 0, 6),
     "I reject it because book_strategy_Rev.md section 2 treats AUDITION as evidence that needs a new speaker or scene, and 7:4 counts the sealed whom 7:3 orders to be sealed (EXTRACTED).",
     "A second rival puts a boundary at the RP pilcrow of 7:5, but book_strategy_Rev.md section 6 reads the pilcrows of the tribe list as list items (EXTRACTED).",
     "A third rival takes the whole chapter as one row, but 7:9 heads with its own formula and brings a new participant (INFERRED)."],
    ["SBLGNT signs fall in this span at %s, per pmarks_Rev.json (EXTRACTED)." % lst(signs_in((7, 1), (7, 8))),
     "Which manuscripts stand behind these signs is not derivable from the witness texts at hand (UNAVAILABLE).",
     "At 7:5 SBLGNT prints %s for RP %s, and at 7:8 it prints %s for RP %s, per Rev_sbl.txt (EXTRACTED)." % (s(7, 5, 0, 6), g(7, 5, 0, 6), s(7, 8, 10, 6), g(7, 8, 10, 6)),
     "The number heard is %s in the WEB, and RP prints %s where SBLGNT prints %s, per Rev_sbl.txt (EXTRACTED)." % (w(7, 4, "one hundred forty-four thousand"), g(7, 4, 6, 5), s(7, 4, 6, 4)),
     "RP pilcrow at the verse start of 7:5, 7:6, 7:7 and 7:8, in pmarks_Rev.json (EXTRACTED)."]
    + mid_s +
    ["gen_w4_rows.py counts three tribe items opening %s in each of 7:5, 7:6, 7:7 and 7:8, and finds each recorded mid-verse offset within three characters of the head of the second or third item (MEASURED)." % g(7, 5, 6, 2),
     "These pilcrows sit on list items: each informs the list and decides nothing about the row (INFERRED).",
     "RP pilcrow at 7:9, the verse after this row, as pmarks_Rev.json records (EXTRACTED).",
     "There is no RP pilcrow at 7:1, 7:2, 7:3 or 7:4 in pmarks_Rev.json (EXTRACTED)."],
    ["VISION_META_TAUTA at 7:1", "VISION at 7:2", "AUDITION at 7:4", "RP pilcrows at 7:5 to 7:8, start and mid-verse",
     "RP pilcrow at 7:9", "SBL signs at %s" % lst(signs_in((7, 1), (7, 8)))], False))

# ---------------- W4-008 7:9-7:12 ----------------
rows.append(row(8, "Rev.7.9-Rev.7.12", P14, "throne_scene", "high",
    "throne scene: the multitude and the angels' acclamations",
    ["Onset, near side of 7:8/7:9: the tribe list ends %s, closing the count of the sealed, in Rev_rp.txt (EXTRACTED)." % g(7, 8, 10, 6),
     "Onset, far side: 7:9 heads with VISION_META_TAUTA and KAI_IDOU, %s, and the multitude, a new participant, stands %s, in Rev_rp.txt (EXTRACTED)." % (g(7, 9, 0, 7), g(7, 9, 21, 3)),
     "The RP pilcrow at 7:9 informs this onset and decides nothing alone (INFERRED).",
     "Inside the row the multitude cries out, %s, and the angels respond as another group with narrative verbs of a new subject, %s and %s, before they speak, %s, from Rev_rp.txt (EXTRACTED)." % (g(7, 10, 0, 5), g(7, 11, 0, 5), g(7, 11, 24, 2), g(7, 12, 0, 2)),
     "Close, near side of 7:12/7:13: the angels' speech ends on AMEN after the duration phrase of DOXOLOGY, %s and %s, both families listed at 7:12 in rev_device_inventory.json (EXTRACTED)." % (g(7, 12, 25, 5), g(7, 12, 30, 1)),
     "Close, far side: 7:13 opens with a narrative verb of a new subject and a speech formula addressed to the seer, %s, an amen followed by a change of addressee (INFERRED)." % g(7, 13, 0, 8),
     "At 7:13 an RP pilcrow stands, and it informs the close without settling it (INFERRED).",
     "The acclamations of 7:10 and 7:12 stay with the scene they answer, opened by the vision formula of 7:9, so the row is a throne scene and not a hymn row (INFERRED).",
     "Each edge carries a formula or an amen on one side and a new participant or speaker with an RP pilcrow on the other, which is why the row stands at high (INFERRED)."],
    ["rp:Rev.7.9 [WARRANT-onset:near] VISION_META_TAUTA and KAI_IDOU head the verse in Rev_rp.txt: %s (EXTRACTED)" % gq(7, 9, 0, 7),
     "rp:Rev.7.8 [WARRANT-onset:far] the tribe list ends on its framing participle, in Rev_rp.txt: %s (EXTRACTED)" % gq(7, 8, 10, 6),
     "rp:Rev.7.12 [WARRANT-close:near] AMEN ends the angels' acclamation, in Rev_rp.txt: %s (EXTRACTED)" % gq(7, 12, 30, 1),
     "rp:Rev.7.13 [WARRANT-close:far] a new speaker and a speech formula to the seer, in Rev_rp.txt: %s (EXTRACTED)" % gq(7, 13, 0, 8)],
    ["Rival: 7:9-7:17 as one row, since the elder's question returns to the robes of 7:9, %s and %s, whose robe words gen_w4_rows.py finds in both verses (MEASURED)." % (g(7, 9, 28, 3), g(7, 13, 9, 6)),
     "I reject it because 7:13 turns from the scene to a dialogue with the seer after an amen, and book_strategy_Rev.md section 6 names 7:13-7:17 among its interpretation examples (EXTRACTED).",
     "A second rival splits the acclamations, 7:9-7:10 against 7:11-7:12, but item 3 of section 2 in book_strategy_Rev.md keeps a hymn in the row of the scene it answers, and 7:11 heads with no formula (EXTRACTED)."],
    ["SBLGNT prints a sign at 7:9, the sign verse of this span in pmarks_Rev.json (EXTRACTED).",
     "There is no SBL sign at 7:10, 7:11 or 7:12 in pmarks_Rev.json (EXTRACTED).",
     "The content behind the sign is UNAVAILABLE, no apparatus being staged (UNAVAILABLE).",
     "At 7:10 SBLGNT prints %s for RP %s, and at 7:11 %s for RP %s, per Rev_sbl.txt (EXTRACTED)." % (s(7, 10, 0, 5), g(7, 10, 0, 5), s(7, 11, 15, 2), g(7, 11, 15, 2)),
     "The tribe list closing at 7:8 reads %s in SBLGNT for RP %s, per Rev_sbl.txt (EXTRACTED)." % (s(7, 8, 10, 6), g(7, 8, 10, 6)),
     "RP pilcrow at 7:9, at the head of this row, in pmarks_Rev.json (EXTRACTED).",
     "RP pilcrow at 7:13, the verse after this row, as pmarks_Rev.json records (EXTRACTED).",
     "There is no RP pilcrow at 7:10, 7:11 or 7:12 in pmarks_Rev.json (EXTRACTED).",
     "Both pilcrows inform seams that formulae and speakers also carry, and neither decides one (INFERRED)."],
    ["VISION_META_TAUTA at 7:9", "KAI_IDOU at 7:9", "NATIONS_LIST at 7:9", "AMEN at 7:12", "DOXOLOGY at 7:12",
     "RP pilcrow at 7:9", "RP pilcrow at 7:13", "SBL sign at 7:9"], False))

# ---------------- W4-009 7:13-7:17 ----------------
rows.append(row(9, "Rev.7.13-Rev.7.17", P14, "interpretation", "medium_low",
    "interpretive dialogue: an elder explains the robed ones",
    ["Onset, near side of 7:12/7:13: the angels' acclamation ends on AMEN, %s, as rev_device_inventory.json lists AMEN and DOXOLOGY at 7:12 (EXTRACTED)." % g(7, 12, 30, 1),
     "Onset, far side: 7:13 opens with a narrative verb whose subject is new, an elder, and a speech formula with the seer as addressee, %s, from Rev_rp.txt (EXTRACTED)." % g(7, 13, 0, 8),
     "The RP pilcrow at 7:13 informs this reading and decides nothing by itself (INFERRED).",
     "The elder asks about the robed ones, %s, the seer answers, %s, and the elder speaks again, %s, in Rev_rp.txt (EXTRACTED)." % (g(7, 13, 9, 6), g(7, 14, 0, 3), g(7, 14, 7, 3)),
     "gen_w4_rows.py finds no legein-pattern form and no form of the speech verb of 7:14 in 7:15-7:17 (MEASURED).",
     "7:15 is tied to 7:14 by %s, so I read 7:15-7:17 as the elder's speech running on (INFERRED)." % g(7, 15, 0, 2),
     "Close, near side of 7:17/8:1: the speech ends %s, a clause about God in the third person (INFERRED)." % g(7, 17, 17, 10),
     "Close, far side: 8:1 heads with the SEAL formula and the ordinal, %s, a narrative verb with a new subject, one of the speech-ending signals that rule 6 of section 8 in book_strategy_Rev.md names (EXTRACTED)." % g(8, 1, 0, 7),
     "There is no RP pilcrow at 8:1 in pmarks_Rev.json, and book_strategy_Rev.md section 5 grades this parent seam C (EXTRACTED).",
     "Two endings of the elder's answer remain possible: at 7:14, where no narrative verb or speech formula follows, or at 7:17, where the narrative verb of 8:1 follows, and with the C-graded close this keeps my confidence moderate to low (INFERRED)."],
    ["rp:Rev.7.13 [WARRANT-onset:near] a narrative verb of a new subject and a speech formula to the seer, in Rev_rp.txt: %s (EXTRACTED)" % gq(7, 13, 0, 8),
     "rp:Rev.7.12 [WARRANT-onset:far] AMEN ends the angels' acclamation, in Rev_rp.txt: %s (EXTRACTED)" % gq(7, 12, 30, 1),
     "rp:Rev.7.17 [WARRANT-close:near] the elder's speech ends on a clause about God, in Rev_rp.txt: %s (EXTRACTED)" % gq(7, 17, 17, 10),
     "rp:Rev.8.1 [WARRANT-close:far] SEAL formula with the ordinal heads the verse in Rev_rp.txt: %s (EXTRACTED)" % gq(8, 1, 0, 7),
     "sbl:Rev.8.1 [DISCLOSURE-device] the SEAL formula in SBLGNT's wording, in Rev_sbl.txt: %s (EXTRACTED)" % sqq(8, 1, 0, 7)],
    ["Rival: the elder's words end at 7:14, and 7:15-7:17 stand as a row of their own about the robed ones in the third person, with verbs I read as future, %s (INFERRED)." % g(7, 16, 0, 3),
     "I reject it because no narrative verb, speech formula or change of addressee stands at 7:14/7:15, and %s links the verses (INFERRED)." % g(7, 15, 0, 2),
     "The recorded rival of book_strategy_Rev.md section 5 at this C-graded seam keeps the seventh seal with the six and so sets no seam at 7:17/8:1, and its other rival seam is 8:1/8:2, parent questions this row leaves to Fable (EXTRACTED)."],
    ["SBLGNT sign verses in this span, after pmarks_Rev.json: 7:14, 7:15, 7:16 and 7:17 (EXTRACTED).",
     "No SBL sign stands at 7:13 in pmarks_Rev.json (EXTRACTED).",
     "Which reading stands behind each sign is UNAVAILABLE without a staged apparatus (UNAVAILABLE).",
     "At 7:14 SBLGNT prints %s for RP %s, per Rev_sbl.txt (EXTRACTED)." % (s(7, 14, 0, 3), g(7, 14, 0, 3)),
     "At 7:17 RP reads %s where SBLGNT reads %s, a tense difference by my reading that moves no seam (INFERRED)." % (g(7, 17, 8, 1), s(7, 17, 8, 1)),
     "At 8:1 SBLGNT prints %s, per Rev_sbl.txt (EXTRACTED)." % s(8, 1, 0, 7),
     "RP pilcrow at 7:13, at the head of this row, in pmarks_Rev.json (EXTRACTED).",
     "There is no RP pilcrow at 7:14, 7:15, 7:16 or 7:17 in pmarks_Rev.json (EXTRACTED).",
     "That pilcrow informs the onset beside the new speaker and decides nothing by itself (INFERRED).",
     "The WEB footnote marker in 7:14 is no evidence and is not weighed (EXTRACTED from pmarks_Rev.json web_footnote_verses).".replace(" (EXTRACTED from pmarks_Rev.json web_footnote_verses).", ", per pmarks_Rev.json (EXTRACTED)."),
     "For Fable's end review: where the elder's answer ends, at 7:14 or at 7:17, the voice-extent question book_strategy_Rev.md section 7 lists for this span (EXTRACTED)."],
    ["speech formula at 7:13", "RP pilcrow at 7:13", "SEAL at 8:1", "SBL signs at 7:14, 7:15, 7:16 and 7:17"], True))

# ---------------- W4-010 8:1 ----------------
rows.append(row(10, "Rev.8.1-Rev.8.1", P15, "septet_member", "medium_low",
    "seal vision: the seventh seal and the silence",
    ["Onset, near side of 7:17/8:1: the elder's speech ends on %s, and rev_device_inventory.json lists no closing-family formula in 7:17 (EXTRACTED)." % g(7, 17, 17, 10),
     "Onset, far side: 8:1 heads with the SEAL formula and its ordinal, %s, where SBLGNT prints %s, from Rev_rp.txt and Rev_sbl.txt (EXTRACTED)." % (g(8, 1, 0, 7), s(8, 1, 0, 7)),
     "There is no RP pilcrow at 8:1, where a chapter starts, in pmarks_Rev.json, and I conclude nothing from that (EXTRACTED).",
     "The seal's content is one clause, %s, in the WEB %s, the text's own time words, from Rev_rp.txt and Rev_web_clean.txt (EXTRACTED)." % (g(8, 1, 7, 7), w(8, 1, "there was silence in heaven for about half an hour")),
     "Close, near side of 8:1/8:2: the silence clause completes the verse (INFERRED).",
     "Close, far side: 8:2 heads with VISION, %s, and seven angels enter as new participants, and the device-onset rule of strategy_plan_Rev.json lets such a formula open a row when what precedes it has closed (EXTRACTED)." % g(8, 2, 0, 5),
     "There is no RP pilcrow at 8:2 in pmarks_Rev.json (EXTRACTED).",
     "By pmarks_Rev.json the RP paragraph that starts at 7:13 runs on through 8:2, since the next RP pilcrow is at 8:3 (EXTRACTED).",
     "That layout informs both seams of this row against it and decides nothing by itself (INFERRED).",
     "A one-verse row here is a candidate of book_strategy_Rev.md section 6, and its warrant is its own SEAL formula and ordinal on the near face and the VISION formula of 8:2 on the far face (EXTRACTED).",
     "My confidence is moderate to low because the onset stands on a C-graded parent seam whose recorded rival keeps 8:1 with the six seals, and two rivals inside this parent contest the close (INFERRED)."],
    ["rp:Rev.8.1 [WARRANT-onset:near] SEAL formula with the ordinal heads the verse in Rev_rp.txt: %s (EXTRACTED)" % gq(8, 1, 0, 7),
     "rp:Rev.7.17 [WARRANT-onset:far] the elder's speech ends, in Rev_rp.txt: %s (EXTRACTED)" % gq(7, 17, 17, 10),
     "rp:Rev.8.1 [WARRANT-close:near] the silence clause completes the seventh seal, in Rev_rp.txt: %s (EXTRACTED)" % gq(8, 1, 7, 7),
     "rp:Rev.8.2 [WARRANT-close:far] VISION heads the verse with new participants, in Rev_rp.txt: %s (EXTRACTED)" % gq(8, 2, 0, 5),
     "sbl:Rev.8.1 [DISCLOSURE-device] the SEAL formula in SBLGNT's wording, in Rev_sbl.txt: %s (EXTRACTED)" % sqq(8, 1, 0, 7)],
    ["Rival: 8:1-8:2 as one row, following the RP layout, so that the trumpets given at 8:2, %s, stand in the seventh seal's row (INFERRED)." % g(8, 2, 10, 5),
     "No RP pilcrow stands at 8:2 in that layout, by pmarks_Rev.json (EXTRACTED).",
     "RP pilcrow at 8:3 in pmarks_Rev.json, where the RP layout breaks next (EXTRACTED).",
     "Section 1 of book_strategy_Rev.md leaves open whether a septet contains what stands between its members, and rule 12 of section 8 there keeps a series row to its ordinal and the register (EXTRACTED).",
     "I reject the rival because joining 8:2 to the seventh seal would assert by grouping that the giving of the trumpets belongs to that seal, which is a containment claim (INFERRED).",
     "The rival 8:1-8:5 whole falls on the same ground, and 8:2 stands in the cal_no_onset list of strategy_plan_Rev.json, where a vision formula at the head of its verse may open a row (EXTRACTED).",
     "The parent-level rival at 7:17/8:1 that keeps the seventh seal with the six cannot be a row here and stays with Fable (INFERRED)."],
    ["SBLGNT prints a sign at 8:1, the one sign verse of this one-verse span in pmarks_Rev.json (EXTRACTED).",
     "What stands behind it is UNAVAILABLE, as no apparatus is staged (UNAVAILABLE).",
     "There is no RP pilcrow at 8:1 or 8:2 in pmarks_Rev.json (EXTRACTED).",
     "The series register of book_strategy_Rev.md section 5 (%s) carries the seventh seal here, the text's %s, and this row says nothing of what the series holds between members (EXTRACTED)." % (REG, g(8, 1, 6, 1)),
     "For Fable's end review: which way 8:1 faces, toward the six seals, alone, or toward 8:2-8:5, one of the for_fable_end_review questions of strategy_plan_Rev.json (EXTRACTED)."],
    ["SEAL at 8:1", "VISION at 8:2", "SBL sign at 8:1"], True))

# ---------------- W4-011 8:2-8:5 ----------------
rows.append(row(11, "Rev.8.2-Rev.8.5", P15, "vision_report", "low",
    "vision report: seven angels given trumpets, the altar angel and the censer",
    ["Onset, near side of 8:1/8:2: the seventh seal's clause ends 8:1, %s, in Rev_rp.txt (EXTRACTED)." % g(8, 1, 7, 7),
     "Onset, far side: 8:2 heads with VISION, %s, the seven angels enter as new participants, and they receive %s, from Rev_rp.txt (EXTRACTED)." % (g(8, 2, 0, 5), g(8, 2, 10, 5)),
     "There is no RP pilcrow at 8:2 in pmarks_Rev.json (EXTRACTED).",
     "The usage notes of rev_device_inventory.json call the bare vision formula frequent and weak evidence alone (EXTRACTED).",
     "This onset therefore rests on that weak formula together with the new participants (INFERRED).",
     "Inside the row another angel comes, %s, and stands at the altar, %s, from Rev_rp.txt (EXTRACTED)." % (g(8, 3, 0, 4), g(8, 3, 4, 5)),
     "The RP pilcrow at 8:3 is interior: it informs a turn to the altar angel and decides nothing alone (INFERRED).",
     "The phrase %s of 8:2 stands again at the end of 8:4, %s, which gen_w4_rows.py finds on the RP skeleton, so the altar scene keeps the setting that 8:2 names (MEASURED)." % (g(8, 2, 6, 3), g(8, 4, 14, 3)),
     "Close, near side of 8:5/8:6: the angel casts the censer down, %s, and THEOPHANY_CATALOGUE ends the verse, %s, which book_strategy_Rev.md section 2 counts as closing-side texture at 8:5 (EXTRACTED)." % (g(8, 5, 14, 5), g(8, 5, 19, 9)),
     "Close, far side: 8:6 resumes the seven angels and their trumpets, %s, with no family of rev_device_inventory.json at its head (EXTRACTED)." % g(8, 6, 0, 9),
     "gen_w4_rows.py finds the angel and trumpet words of 8:2 again in 8:6 (MEASURED).",
     "This close is the C-graded parent seam 8:5/8:6 of book_strategy_Rev.md section 5, whose recorded rival runs 8:2-8:6 on with the altar scene inside, so my confidence in this row is weak (EXTRACTED)."],
    ["rp:Rev.8.2 [WARRANT-onset:near] VISION heads the verse in Rev_rp.txt: %s (EXTRACTED)" % gq(8, 2, 0, 5),
     "rp:Rev.8.1 [WARRANT-onset:far] the seventh seal's silence clause, in Rev_rp.txt: %s (EXTRACTED)" % gq(8, 1, 7, 7),
     "rp:Rev.8.5 [WARRANT-close:near] THEOPHANY_CATALOGUE ends the verse in Rev_rp.txt: %s (EXTRACTED)" % gq(8, 5, 19, 9),
     "rp:Rev.8.6 [WARRANT-close:far] the seven angels of 8:2 resume, in Rev_rp.txt: %s (EXTRACTED)" % gq(8, 6, 0, 9)],
    ["Rival: 8:3-8:5 as the row, with 8:2 joined to 8:1, following the RP pilcrow at 8:3 and the new participant %s, per pmarks_Rev.json (EXTRACTED)." % g(8, 3, 0, 4),
     "By section 1 of book_strategy_Rev.md the spine says nothing of what a septet contains between its members, and its section 8 rule 12 keeps a series row from saying what the series contains (EXTRACTED).",
     "I reject this rival because it would put the giving of the trumpets in the seventh seal's row, a containment claim made by grouping, and would part 8:2 from the 8:6 that resumes it (INFERRED).",
     "The recorded parent rival 8:2-8:6 cannot be a row because 8:6 heads the next parent, and it remains the strongest reading against this close (INFERRED)."],
    ["SBLGNT sign verse here, per pmarks_Rev.json: 8:3 (EXTRACTED).",
     "pmarks_Rev.json lists no SBL sign at 8:2, 8:4 or 8:5 (EXTRACTED).",
     "The reading behind that sign is UNAVAILABLE, no apparatus being staged (UNAVAILABLE).",
     "The WEB closes the verse %s, from Rev_web_clean.txt (EXTRACTED)." % w(8, 5, "Thunders, sounds, lightnings, and an earthquake followed"),
     "RP pilcrow at 8:3, inside this row, in pmarks_Rev.json (EXTRACTED).",
     "RP pilcrow at 8:6, the verse after this row, as pmarks_Rev.json records (EXTRACTED).",
     "There is no RP pilcrow at 8:2, 8:4 or 8:5 in pmarks_Rev.json (EXTRACTED).",
     "The pilcrow at 8:6 informs the parent seam beside the resumption and decides nothing by itself (INFERRED).",
     "For Fable's end review: which way 8:2-8:5 faces, and whether the parent seam belongs at 8:5/8:6 or the angels of 8:2 and 8:6 hold one unit (INFERRED)."],
    ["VISION at 8:2", "KAI_EDOTHE at 8:3", "THEOPHANY_CATALOGUE at 8:5", "RP pilcrow at 8:3", "RP pilcrow at 8:6",
     "SBL sign at 8:3"], True))

QV = ["gen_w4_rows.py re-checks the quotations of this row against the witness files: %d Greek runs and %d WEB quotes, %d of %d found byte-exact (MEASURED).",
      "Re-check by gen_w4_rows.py: of %d Greek runs and %d WEB quotes in this row, %d of %d match Rev_rp.txt, Rev_sbl.txt or Rev_web_clean.txt byte for byte (MEASURED).",
      "For the %d Greek runs and %d WEB quotes here, gen_w4_rows.py finds %d of %d byte-exact in the witness texts (MEASURED)."]
ALLG = list(RP.values()) + list(SBL.values())
ALLW = [t.replace("[fn]", "") for t in WEB.values()]
for k, r in enumerate(rows):
    blob = " ".join([r["boundary_rationale"], r["strongest_rejected_alternative"], r["device_notes"]] + r["boundary_evidence_refs"])
    gr = [m.group(0).strip(" ,.\u00b7\u0387;") for m in R.GREEK_RUN.finditer(blob)]
    gr = [x for x in gr if len(x) >= 2]
    wq = re.findall("\u201c([^\u201d]+)\u201d", blob)
    okg = sum(1 for x in gr if any(x in v for v in ALLG))
    okw = sum(1 for x in wq if any(x in v for v in ALLW))
    tot, ok = len(gr) + len(wq), okg + okw
    assert ok == tot, (r["decision_id"], ok, tot)
    sent = QV[k % 3] % (len(gr), len(wq), ok, tot)
    r["device_notes"] = r["device_notes"].replace(ATTR_G + ".", sent + " " + ATTR_G + ".", 1)
    review.append("QCHK %s greek=%d web=%d ok=%d" % (r["decision_id"], len(gr), len(wq), ok))

out = WORK + r"\W4_rows.work.jsonl"
with open(out, "w", encoding="utf-8", newline="\n") as f:
    for r in rows:
        f.write(json.dumps(r, ensure_ascii=False) + "\n")
with open(WORK + r"\gen_review.txt", "w", encoding="utf-8", newline="\n") as f:
    f.write("\n".join(review) + "\n")
print("rows", len(rows), "slices", len(review))
