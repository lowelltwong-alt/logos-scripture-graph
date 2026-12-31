"""gen_w5_rows.py (rev_writer_W5_a1#e1): builds the W5 rows (Rev 8:6-11:14).
Every Greek and WEB quotation is sliced from the witness files by token index; nothing is typed.
Usage: python -B gen_w5_rows.py OUT.jsonl
"""
import sys, json, re
sys.dont_write_bytecode = True
SPR = "C:/wt/logos-t423-m8-fable/.ai/scratch/multi_model_bible_chunking/M8_fable/sp_durable/Rev/"
sys.path.insert(0, SPR + "tools")
import rev_lib as R

W = R.load_witnesses(); RP, SBL = W["rp"], W["sbl"]
WEB = R.load_web_clean()
PM = R.load_pmarks()
INV = json.load(open(SPR + "rev_device_inventory.json", encoding="utf-8"))
GA, EA = INV["attribution"]["greek"], INV["attribution"]["english"]
DEPS = json.load(open(SPR + "rev_web_departures.v1.json", encoding="utf-8"))
DEP = {d["ref"]: d["disclosure_line"] for d in DEPS["departure_list"]}


def cvk(s):
    m = re.match(r"Rev\.(\d+)\.(\d+)$", s)
    return (int(m.group(1)), int(m.group(2)))


PIL = {cvk(s) for s in PM["rp_paragraph_starts"]}
MID = {cvk(s) for s in PM["rp_paragraph_midverse"]}
SIGNV = {cvk(s) for s in PM["sbl_variant_sites"]}
DIFF = {cvk(s) for s in PM["rp_sbl_differences"]}
FN = {cvk(s) for s in PM["web_footnote_verses"]}
ORDER = [(c, v) for c in sorted(R.LAST_VERSE) for v in range(1, R.LAST_VERSE[c] + 1)]
POS = {x: i for i, x in enumerate(ORDER)}

TRAIL = ",·;.:"


def gslice(wit, c, v, i, j):
    text = (RP if wit == "rp" else SBL)[(c, v)]
    toks = text.split()
    n = len(toks)
    i = i + n if i < 0 else i
    j = j + n if j < 0 else j
    s = " ".join(toks[i:j + 1]).rstrip(TRAIL)
    assert s and s in text and R.GREEK_RUN.search(s), (wit, c, v, i, j, s)
    return s


def wslice(c, v, i, j):
    text = WEB[(c, v)]
    toks = [t.replace("[fn]", "") for t in text.split()]
    s = " ".join(toks[i:j + 1]).lstrip("“‘").rstrip(",.;:!?”’")
    assert s and s in text.replace("[fn]", ""), (c, v, i, j, s)
    return s


TOK = re.compile(r"\{([GgSsEe]):(\d+):(\d+):(-?\d+):(-?\d+)\}")
QUOTES = []


def expand(t, rid):
    def f(m):
        k, c, v, i, j = m.group(1), int(m.group(2)), int(m.group(3)), int(m.group(4)), int(m.group(5))
        if k in "Gg":
            s = gslice("rp", c, v, i, j); QUOTES.append((rid, "rp", c, v, s))
            return s + (" (rp:Rev.%d.%d)" % (c, v) if k == "G" else "")
        if k in "Ss":
            s = gslice("sbl", c, v, i, j); QUOTES.append((rid, "sbl", c, v, s))
            return s + (" (sbl:Rev.%d.%d)" % (c, v) if k == "S" else "")
        s = wslice(c, v, i, j); QUOTES.append((rid, "web", c, v, s))
        return "“%s”" % s + (" (web:Rev.%d.%d)" % (c, v) if k == "E" else "")
    return TOK.sub(f, t)


def p(s):
    a, b = s.split(":")
    return (int(a), int(b))


def cvs(x):
    return "%d:%d" % x


SIGN_T = ["SBLGNT sign verses in this span: {L} (EXTRACTED), from the sbl_variant_sites list in pmarks_Rev.json.",
          "pmarks_Rev.json, under sbl_variant_sites, puts an SBLGNT sign at {L} inside this row (EXTRACTED).",
          "Within these verses SBLGNT prints a sign at {L}, read from sbl_variant_sites in pmarks_Rev.json (EXTRACTED)."]
PY_T = ["pmarks_Rev.json gives RP a pilcrow at {cv} (EXTRACTED).",
        "An RP pilcrow stands at {cv} in rp_paragraph_starts of pmarks_Rev.json (EXTRACTED).",
        "RP pilcrow at {cv}, read from pmarks_Rev.json (EXTRACTED)."]
PN_T = ["pmarks_Rev.json has no RP pilcrow at {cv} (EXTRACTED).",
        "Read from pmarks_Rev.json: no RP pilcrow at {cv} (EXTRACTED).",
        "In pmarks_Rev.json there is no RP pilcrow at {cv} (EXTRACTED)."]
NAMED = {}


def py(k, s):
    x = p(s); assert x in PIL, s
    NAMED.setdefault(k, set()).add(x)
    return PY_T[k % 3].format(cv=s)


def pn(k, s):
    x = p(s); assert x not in PIL and x not in MID, s
    return PN_T[(k + 1) % 3].format(cv=s)


def pn_list(k, ss):
    for s in ss:
        assert p(s) not in PIL and p(s) not in MID, s
    lst = ", ".join(ss[:-1]) + " or " + ss[-1]
    return PN_T[(k + 1) % 3].format(cv=lst)


ROWS = []
P16 = "P16 (The first four trumpets)"
P17 = "P17 (The eagle's three woes and the fifth trumpet)"
P18 = "P18 (The sixth trumpet)"
P19 = "P19 (The angel with the small scroll, the measuring, the two witnesses)"


def add(span, parent, unit, conf, lit, rat, refs, rej, notes, sig, wj=False, fr=True, ea=False):
    k = len(ROWS)
    a, b = p(span[0]), p(span[1])
    vs = ORDER[POS[a]:POS[b] + 1]
    signs = [cvs(x) for x in vs if x in SIGNV]
    head = [SIGN_T[k % 3].format(L=", ".join(signs))] if signs else []
    tail = [GA] + ([EA] if ea else [])
    ROWS.append(dict(k=k, a=a, b=b, vs=vs, parent=parent, unit=unit, conf=conf, lit=lit, rat=" ".join(rat),
                     refs=refs, rej=" ".join(rej), notes=" ".join(head + notes + tail), sig=sig, wj=wj, fr=fr))


# ---------------------------------------------------------------- row 1: 8:6-8:7
k = 0
add(("8:6", "8:7"), P16, "vision_report", "medium_low", "vision report: the trumpets readied and the opening sounding",
    ["Onset, far side: in Rev_rp.txt 8:5 ends on the storm catalogue {G:8:5:19:27}, filed as THEOPHANY_CATALOGUE in rev_device_inventory.json (EXTRACTED).",
     "Onset, near side: 8:6 begins {G:8:6:0:8} in Rev_rp.txt (EXTRACTED), taking up the seven angels whom 8:2 brought in with {G:8:2:0:4} and {G:8:2:10:14} (INFERRED).",
     "rev_device_inventory.json records no device family at 8:6 (EXTRACTED).",
     "The sounding itself stands at 8:7, {G:8:7:0:3}, which rev_device_inventory.json lists under TRUMPET (EXTRACTED).",
     "Across the seven TRUMPET verses w5_measure.py finds the noun {G:8:8:3:3} right after the ordinal at six of them and not at 8:7, in RP and in SBLGNT alike (MEASURED).",
     "This row reads the noun-less ordinal at 8:7 as leaning on {G:8:6:3:3} of 8:6, so the readiness and the sounding it prepares stand in one row (INFERRED).",
     "Close, near side: 8:7 ends on {G:8:7:29:33} in Rev_rp.txt, the third burning (EXTRACTED).",
     "Close, far side: 8:8 opens {G:8:8:0:4}, a TRUMPET verse with its ordinal in rev_device_inventory.json (EXTRACTED).",
     "The seam 8:5/8:6 is graded C in book_strategy_Rev.md, and its recorded rival keeps 8:2-8:6 continuous with the altar scene inside it (EXTRACTED).",
     "That rival is weighed and held open here: this row cannot take in 8:5, which sits in the preceding parent, and the resumption of 8:2 at 8:6 is the rival's own best evidence (INFERRED)."],
    ["web:Rev.8.6-Rev.8.7 [ANCHOR] this row's span on the WEB face (INFERRED)",
     "rp:Rev.8.5 [WARRANT-onset:far] {g:8:5:19:27} ends the verse, the THEOPHANY_CATALOGUE hit in rev_device_inventory.json (EXTRACTED)",
     "rp:Rev.8.6 [WARRANT-onset:near] {g:8:6:0:8} takes up the seven angels of 8:2, sliced from Rev_rp.txt (EXTRACTED)",
     "rp:Rev.8.2 [QUOTE] {g:8:2:0:4} and {g:8:2:10:14}, sliced from Rev_rp.txt (EXTRACTED)",
     "rp:Rev.8.7 [WARRANT-onset:interior] trumpet formula {g:8:7:0:3} with an ordinal and no noun after it, measured by w5_measure.py against the six other TRUMPET verses (MEASURED)",
     "rp:Rev.8.7 [WARRANT-close:near] {g:8:7:29:33} ends the verse, sliced from Rev_rp.txt (EXTRACTED)",
     "rp:Rev.8.8 [WARRANT-close:far] TRUMPET with its ordinal, {g:8:8:0:4}, in rev_device_inventory.json (EXTRACTED)",
     "web:Rev.8.7 [DISCLOSURE-note] WEB departure at 8:7 in rev_web_departures.v1.json and a WEB footnote site in pmarks_Rev.json (EXTRACTED)",
     "web:Rev.8.6-Rev.8.12 [DISCLOSURE-note] the grouped rival that takes the four soundings as one row (INFERRED)"],
    ["Rival one: 8:6 as a row by itself, then 8:7 by itself (INFERRED).",
     py(k, "8:7"),
     "book_strategy_Rev.md lists 8:7 among its one-verse candidates, and 8:6 stands outside that list (EXTRACTED).",
     "It is set aside because 8:6 narrates readiness, {G:8:6:9:12}, and the sounding it prepares comes at 8:7 with an ordinal that names no noun (INFERRED).",
     "Rival two: 8:6-8:12 as one row for the four soundings, told in one repeated formula (INFERRED).",
     "This attempt keeps one row per numbered sounding and leaves that grain to review (ASSUMED)."],
    [py(k, "8:6"), "That pilcrow at 8:6 informs the onset drawn here and decides nothing by itself (INFERRED).",
     "The interior pilcrow at 8:7 informs the rival that splits 8:6 from 8:7, and it decides nothing (INFERRED).",
     py(k, "8:8"), "The pilcrow at 8:8 informs the close and agrees with the numbered formula there (INFERRED).",
     "In the series register of book_strategy_Rev.md 8:7 is a trumpet verse, and the text numbers its sounding {G:8:7:1:2} (EXTRACTED).",
     DEP["Rev.8.7"],
     "pmarks_Rev.json lists 8:7 among its WEB footnote verses, and this row takes no evidence from that footnote (EXTRACTED).",
     "Question for Fable's end review: whether 8:6 goes with 8:7, stands alone, or heads one row for the four soundings (INFERRED)."],
    ["THEOPHANY_CATALOGUE 8:5", "TRUMPET 8:7", "TRUMPET 8:8", "RP pilcrow 8:6", "RP pilcrow 8:7", "RP pilcrow 8:8",
     "SBLGNT sign 8:6", "WEB departure 8:7"], ea=True)

# ---------------------------------------------------------------- row 2: 8:8-8:9
k = 1
add(("8:8", "8:9"), P16, "septet_member", "medium", "septet member: the second trumpet",
    ["Onset, far side: 8:7 closes the opening sounding on {G:8:7:29:33}, as Rev_rp.txt prints it (EXTRACTED).",
     "Onset, near side: rev_device_inventory.json lists TRUMPET at 8:8, where {G:8:8:0:4} heads the verse (EXTRACTED).",
     "8:9 goes on with the sea's losses, {G:8:9:0:5}, under the same sounding and with no new formula (INFERRED).",
     "Close, near side: 8:9 ends on {G:8:9:12:17} in Rev_rp.txt (EXTRACTED).",
     "Close, far side: 8:10 opens {G:8:10:0:4}, the next TRUMPET verse with its ordinal in rev_device_inventory.json (EXTRACTED).",
     "A numbered formula stands on both edges, so the extent follows the text's own count (INFERRED).",
     "Medium rather than high confidence, because one row per sounding against one row for the four is a grain the text leaves open (INFERRED)."],
    ["web:Rev.8.8-Rev.8.9 [ANCHOR] this row's span on the WEB face (INFERRED)",
     "rp:Rev.8.7 [WARRANT-onset:far] {g:8:7:29:33} ends the opening sounding, sliced from Rev_rp.txt (EXTRACTED)",
     "rp:Rev.8.8 [WARRANT-onset:near] TRUMPET with its ordinal, {g:8:8:0:4}, in rev_device_inventory.json (EXTRACTED)",
     "rp:Rev.8.9 [WARRANT-close:near] {g:8:9:12:17} ends the verse, sliced from Rev_rp.txt (EXTRACTED)",
     "rp:Rev.8.10 [WARRANT-close:far] TRUMPET with its ordinal, {g:8:10:0:4}, in rev_device_inventory.json (EXTRACTED)",
     "web:Rev.8.6-Rev.8.12 [DISCLOSURE-note] the grouped rival that takes the four soundings as one row (INFERRED)"],
    ["One row for 8:6-8:12, the four soundings told with one repeated formula (INFERRED).",
     "pmarks_Rev.json gives RP pilcrows at 8:7, 8:8, 8:10 and 8:12 (EXTRACTED).",
     "This row keeps the second sounding apart, since its formula carries an ordinal of its own and its scene is the sea (INFERRED).",
     "A narrower split, 8:8 alone, is set aside because 8:9 has no formula and carries the same plague on (INFERRED)."],
    [py(k, "8:8"), "This pilcrow at 8:8 informs the onset and agrees with the formula, deciding nothing alone (INFERRED).",
     pn(k, "8:9"),
     py(k, "8:10"), "The pilcrow at 8:10 informs the close (INFERRED).",
     "Series register (book_strategy_Rev.md): 8:8 is a trumpet verse, and the text gives its ordinal as {G:8:8:2:2} (EXTRACTED).",
     "Question for Fable's end review: one row per numbered sounding, or one row for 8:6-8:12 (INFERRED)."],
    ["TRUMPET 8:8", "TRUMPET 8:10", "RP pilcrow 8:8", "RP pilcrow 8:10", "SBLGNT sign 8:8", "SBLGNT sign 8:9"])

# ---------------------------------------------------------------- row 3: 8:10-8:11
k = 2
add(("8:10", "8:11"), P16, "septet_member", "medium", "septet member: the third trumpet",
    ["Onset, far side: 8:9 ends on {G:8:9:12:17} in Rev_rp.txt (EXTRACTED).",
     "Onset, near side: rev_device_inventory.json lists TRUMPET at 8:10, where {G:8:10:0:4} heads the verse (EXTRACTED).",
     "8:11 names the fallen star, {G:8:11:0:7}, and tells what befell the waters, so it stays under the third sounding (INFERRED).",
     "Close, near side: 8:11 ends on {G:8:11:16:25} in Rev_rp.txt (EXTRACTED).",
     "Close, far side: 8:12 opens {G:8:12:0:4}, a TRUMPET verse with its ordinal in rev_device_inventory.json (EXTRACTED).",
     "With the numbered formula on both edges, the extent follows the text's count (INFERRED).",
     "Confidence is medium and not high because the grain, one row per sounding or one for the four, remains a judgment (INFERRED)."],
    ["web:Rev.8.10-Rev.8.11 [ANCHOR] this row's span on the WEB face (INFERRED)",
     "rp:Rev.8.9 [WARRANT-onset:far] {g:8:9:12:17} ends the second sounding's verse, sliced from Rev_rp.txt (EXTRACTED)",
     "rp:Rev.8.10 [WARRANT-onset:near] TRUMPET with its ordinal, {g:8:10:0:4}, in rev_device_inventory.json (EXTRACTED)",
     "rp:Rev.8.11 [WARRANT-close:near] {g:8:11:16:25} ends the verse, sliced from Rev_rp.txt (EXTRACTED)",
     "rp:Rev.8.12 [WARRANT-close:far] TRUMPET with its ordinal, {g:8:12:0:4}, in rev_device_inventory.json (EXTRACTED)",
     "web:Rev.8.6-Rev.8.12 [DISCLOSURE-note] the grouped rival that takes the four soundings as one row (INFERRED)"],
    ["8:10 alone, with 8:11 as a row on the star's name (INFERRED).",
     "That split is set aside because 8:11 carries on with {G:8:11:0:4}, the star of 8:10, and rev_device_inventory.json lists no family at 8:11 (EXTRACTED).",
     "The grouped rival 8:6-8:12 is weighed as for the second sounding and left to review (INFERRED)."],
    [py(k, "8:10"), "The pilcrow at 8:10 informs the onset and agrees with the formula there (INFERRED).",
     pn(k, "8:11"),
     py(k, "8:12"), "The pilcrow at 8:12 informs the close (INFERRED).",
     "At 8:11 the sign stands with no recorded difference between the witnesses, so the variant's content is UNAVAILABLE, no apparatus being at hand (UNAVAILABLE).",
     "In the series register of book_strategy_Rev.md, 8:10 is a trumpet verse whose ordinal the text gives as {G:8:10:2:2} (EXTRACTED).",
     "Question for Fable's end review: the grain question raised for the second sounding applies here too (INFERRED)."],
    ["TRUMPET 8:10", "TRUMPET 8:12", "RP pilcrow 8:10", "RP pilcrow 8:12", "SBLGNT sign 8:11"])

# ---------------------------------------------------------------- row 4: 8:12
k = 3
add(("8:12", "8:12"), P16, "septet_member", "medium_low", "septet member: the fourth trumpet",
    ["Onset, far side: 8:11 ends on {G:8:11:16:25} in Rev_rp.txt (EXTRACTED).",
     "Onset, near side: rev_device_inventory.json lists TRUMPET at 8:12, where {G:8:12:0:4} heads the verse (EXTRACTED).",
     "Close, near side: 8:12 ends on {G:8:12:34:37}, the night's share in the darkening (INFERRED).",
     "Close, far side: 8:13 begins {G:8:13:0:3}, listed under VISION and AUDITION in rev_device_inventory.json, and the eagle's cry {G:8:13:12:14} follows in that verse (EXTRACTED).",
     "8:12 holds one sounding whole, opened by its own numbered formula and followed at 8:13 by a vision formula, so it stands as a one-verse row (INFERRED).",
     "book_strategy_Rev.md names 8:12 among its one-verse candidates (EXTRACTED).",
     "The seam 8:12/8:13 is graded C in book_strategy_Rev.md, and its recorded rival lets 8:13 close the four soundings with the TRUMPET formula at 9:1 opening the next (EXTRACTED).",
     "That rival is answered here by the notice at 9:12, {G:9:12:0:4}, which counts off a woe that 8:13 announced, so 8:13 reads with what follows it (INFERRED)."],
    ["web:Rev.8.12-Rev.8.12 [ANCHOR] this row's span on the WEB face (INFERRED)",
     "rp:Rev.8.11 [WARRANT-onset:far] {g:8:11:16:25} ends the verse, sliced from Rev_rp.txt (EXTRACTED)",
     "rp:Rev.8.12 [WARRANT-onset:near] TRUMPET with its ordinal, {g:8:12:0:4}, in rev_device_inventory.json (EXTRACTED)",
     "rp:Rev.8.12 [WARRANT-close:near] {g:8:12:34:37} ends the verse, sliced from Rev_rp.txt (EXTRACTED)",
     "rp:Rev.8.13 [WARRANT-close:far] VISION and AUDITION, {g:8:13:0:3}, in rev_device_inventory.json (EXTRACTED)",
     "rp:Rev.9.1 [DISCLOSURE-note] TRUMPET with its ordinal, {g:9:1:0:4}, the recorded rival's onset (EXTRACTED)",
     "rp:Rev.9.12 [QUOTE] {g:9:12:0:4}, WOE_DEPARTED in rev_device_inventory.json (EXTRACTED)"],
    ["8:12-8:13 as one row, the eagle's cry closing the four soundings before the TRUMPET formula at 9:1 (INFERRED).",
     "This is the rival book_strategy_Rev.md records for the seam 8:12/8:13 (EXTRACTED).",
     "It is set aside because 8:13 opens with {G:8:13:0:3}, a vision formula and an audition formula, and announces woes that 9:12 counts off (INFERRED).",
     "strategy_plan_Rev.json draws a parent seam at 8:12/8:13, which bars the join in any case (EXTRACTED)."],
    [py(k, "8:12"), "The pilcrow at 8:12 informs this onset and decides nothing alone (INFERRED).",
     py(k, "8:13"), "The pilcrow at 8:13 informs the close and stands with the vision formula there (INFERRED).",
     "8:12 is a trumpet verse in the series register of book_strategy_Rev.md, with the ordinal {G:8:12:2:2} (EXTRACTED).",
     "Question for Fable's end review: 8:12 alone, against the recorded rival 8:12-8:13 (INFERRED)."],
    ["TRUMPET 8:12", "VISION 8:13", "AUDITION 8:13", "WOE 8:13", "RP pilcrow 8:12", "RP pilcrow 8:13", "SBLGNT sign 8:12"])

# ---------------------------------------------------------------- row 5: 8:13
k = 4
add(("8:13", "8:13"), P17, "vision_report", "medium_low", "vision report with audition: the eagle's three woes announced",
    ["Onset, far side: in Rev_rp.txt 8:12 ends the fourth sounding on {G:8:12:34:37} (EXTRACTED).",
     "Onset, near side: 8:13 opens {G:8:13:0:3}, which rev_device_inventory.json lists under VISION and AUDITION, with WOE in the same verse (EXTRACTED).",
     "A speech form, {G:8:13:9:11}, brings in the eagle's cry {G:8:13:12:14}, and the cry runs to {G:8:13:20:31} at the verse's end (INFERRED).",
     "Close, near side: the cry ends with 8:13 (INFERRED).",
     "Close, far side: 9:1 opens {G:9:1:0:4}, a narrative verb with a new subject, listed under TRUMPET and VISION in rev_device_inventory.json (EXTRACTED).",
     "This is a one-verse row because 8:13 has a numbered sounding on both sides and is a heard announcement that belongs to neither sounding (INFERRED).",
     "The seam 8:12/8:13 is graded C in book_strategy_Rev.md, whose rival lets 8:13 close the four soundings with 9:1 opening the next (EXTRACTED)."],
    ["web:Rev.8.13-Rev.8.13 [ANCHOR] this row's span on the WEB face (INFERRED)",
     "rp:Rev.8.12 [WARRANT-onset:far] {g:8:12:34:37} ends the fourth sounding, sliced from Rev_rp.txt (EXTRACTED)",
     "rp:Rev.8.13 [WARRANT-onset:near] VISION with AUDITION, {g:8:13:0:3}, in rev_device_inventory.json (EXTRACTED)",
     "rp:Rev.8.13 [WARRANT-close:near] the cry ends the verse with {g:8:13:20:31}, sliced from Rev_rp.txt (EXTRACTED)",
     "rp:Rev.9.1 [WARRANT-close:far] TRUMPET with its ordinal, {g:9:1:0:4}, in rev_device_inventory.json (EXTRACTED)",
     "rp:Rev.9.12 [QUOTE] {g:9:12:0:4}, the notice that answers the announced woes (INFERRED)",
     "rp:Rev.9.13 [DISCLOSURE-note] the next RP paragraph start after 8:13, from pmarks_Rev.json (EXTRACTED)"],
    ["8:13-9:12 as one row, following RP's paragraphing (INFERRED).",
     pn(k, "9:1"),
     "The woes announced at 8:13 are answered by the notice {G:9:12:0:4}, which binds 8:13 to that stretch (INFERRED).",
     "It is set aside because the fifth sounding has its own numbered formula at 9:1 and a place in the series register, and a row opening on the eagle would hide that member's head (INFERRED).",
     "The other rival, 8:12-8:13, would cross the parent seam that strategy_plan_Rev.json draws at 8:12/8:13 (EXTRACTED)."],
    [py(k, "8:13"), "The pilcrow at 8:13 informs this onset and decides nothing by itself (INFERRED).",
     "RP's paragraph thus runs on from the eagle's cry into the fifth sounding, which informs the rival above and decides nothing (INFERRED).",
     "In the series register of book_strategy_Rev.md, 8:13 is where the woes are announced: the text cries {G:8:13:12:14} and gives the woes no ordinal there (EXTRACTED).",
     "Question for Fable's end review: whether 8:13 stands alone or leads 9:1-9:12 as RP's paragraph does (INFERRED)."],
    ["VISION 8:13", "AUDITION 8:13", "WOE 8:13", "TRUMPET 9:1", "RP pilcrow 8:13", "SBLGNT sign 8:13"])

# ---------------------------------------------------------------- row 6: 9:1-9:12
k = 5
add(("9:1", "9:12"), P17, "septet_member", "medium", "septet member: the fifth trumpet with the notice that a woe has passed",
    ["Onset, far side: 8:13 ends the eagle's cry on {G:8:13:20:31}, as Rev_rp.txt prints it (EXTRACTED).",
     "Onset, near side: 9:1 opens {G:9:1:0:4}, then {G:9:1:5:6}, and rev_device_inventory.json lists TRUMPET, VISION and KAI_EDOTHE there (EXTRACTED).",
     "Inside the span rev_device_inventory.json lists KAI_EDOTHE at 9:3 and 9:5 and no onset family from 9:2 to 9:11 (EXTRACTED).",
     "w5_measure.py finds the phrase {G:9:5:10:11} at 9:5 and again, as {G:9:10:18:19}, at 9:10, so the locusts' term of torment spans the middle of the row (MEASURED).",
     "Close, near side: 9:12 is the notice {G:9:12:0:4}, filed as WOE and WOE_DEPARTED in rev_device_inventory.json, with {G:9:12:5:11} after it (EXTRACTED).",
     "Close, far side: 9:13 opens {G:9:13:0:4}, TRUMPET with its ordinal in rev_device_inventory.json (EXTRACTED).",
     "The row runs to 12 verses as one unit: one numbered sounding governs 9:1-9:11 with no new formula, and 9:12 is a notice with no scene of its own (INFERRED)."],
    ["web:Rev.9.1-Rev.9.12 [ANCHOR] this row's span on the WEB face (INFERRED)",
     "rp:Rev.8.13 [WARRANT-onset:far] the cry ends with {g:8:13:20:31}, sliced from Rev_rp.txt (EXTRACTED)",
     "rp:Rev.9.1 [WARRANT-onset:near] TRUMPET with its ordinal, {g:9:1:0:4}, in rev_device_inventory.json (EXTRACTED)",
     "rp:Rev.9.5 [WARRANT-onset:interior] KAI_EDOTHE in rev_device_inventory.json, and {g:9:5:10:11}, measured by w5_measure.py as shared with 9:10 (MEASURED)",
     "rp:Rev.9.10 [QUOTE] {g:9:10:18:19}, sliced from Rev_rp.txt (EXTRACTED)",
     "rp:Rev.9.12 [WARRANT-close:near] WOE_DEPARTED, {g:9:12:0:4}, in rev_device_inventory.json (EXTRACTED)",
     "rp:Rev.9.13 [WARRANT-close:far] TRUMPET with its ordinal, {g:9:13:0:4}, in rev_device_inventory.json (EXTRACTED)",
     "rp:Rev.9.7 [DISCLOSURE-note] {g:9:7:0:4}, the onset of the rejected cut at 9:6/9:7 (INFERRED)",
     "web:Rev.9.6 [DISCLOSURE-note] the verse behind the rejected cut (INFERRED)",
     "web:Rev.11.14 [DISCLOSURE-note] the other notice, set as a one-verse row (INFERRED)"],
    ["Rival one: a cut at 9:6/9:7, where {G:9:7:0:4} turns from what the locusts may do to what they look like (INFERRED).",
     "It is set aside because the phrase measured at 9:5 and 9:10 spans that cut, and rev_device_inventory.json lists no family at 9:7 (EXTRACTED).",
     "Rival two: 9:12 as a row of its own, like the notice at 11:14 (INFERRED).",
     "It is set aside because 9:12 has no scene of its own, book_strategy_Rev.md places this notice as the close of the parent that 8:13 begins, and its one-verse candidates name 11:14 and leave 9:12 out (EXTRACTED)."],
    [pn_list(k, ["9:1", "9:2", "9:3", "9:4", "9:5", "9:6", "9:7", "9:8", "9:9", "9:10", "9:11", "9:12"]),
     "So RP's paragraph begun at the eagle runs through this whole row, which informs the rival that keeps the eagle with it and decides nothing (INFERRED).",
     py(k, "9:13"), "The pilcrow at 9:13 informs the close and agrees with the numbered formula (INFERRED).",
     "In the series register of book_strategy_Rev.md, 9:1 is a trumpet verse with the ordinal {G:9:1:2:2}, and 9:12 is a woe notice whose ordinal the text gives as {G:9:12:3:3} (EXTRACTED).",
     "Question for Fable's end review: one row of 12 verses here, against the cut at 9:6/9:7 or a separate notice row (INFERRED)."],
    ["TRUMPET 9:1", "VISION 9:1", "KAI_EDOTHE 9:1", "KAI_EDOTHE 9:3", "KAI_EDOTHE 9:5", "WOE 9:12", "WOE_DEPARTED 9:12",
     "TRUMPET 9:13", "RP pilcrow 9:13"])

# ---------------------------------------------------------------- row 7: 9:13-9:21
k = 6
add(("9:13", "9:21"), P18, "septet_member", "medium", "septet member: the sixth trumpet",
    ["Onset, far side: 9:12 closes on the notice {G:9:12:0:4}, WOE_DEPARTED in rev_device_inventory.json (EXTRACTED).",
     "Onset, near side: 9:13 opens {G:9:13:0:4} and goes on {G:9:13:5:7}, listed under TRUMPET and AUDITION in rev_device_inventory.json (EXTRACTED).",
     "The voice speaks to the sixth angel, {G:9:14:0:7}, and its command {G:9:14:8:11} ends with 9:14, after which 9:15 narrates with a new subject, {G:9:15:0:4} (INFERRED).",
     "At 9:17 {G:9:17:0:7} restates the seeing inside the scene, and rev_device_inventory.json lists no VISION hit at 9:17 (EXTRACTED).",
     "Close, near side: 9:20 opens on {G:9:20:0:4} and their refusal {G:9:20:12:13}, and 9:21 ends the list on {G:9:21:17:21} with no closing device in rev_device_inventory.json (EXTRACTED).",
     "Close, far side: 10:1 opens {G:10:1:0:3}, a VISION verse in rev_device_inventory.json with a new participant, where SBLGNT reads {S:10:1:0:4} (EXTRACTED).",
     "book_strategy_Rev.md grades the onset seam A and the close seam B (EXTRACTED)."],
    ["web:Rev.9.13-Rev.9.21 [ANCHOR] this row's span on the WEB face (INFERRED)",
     "rp:Rev.9.12 [WARRANT-onset:far] WOE_DEPARTED, {g:9:12:0:4}, in rev_device_inventory.json (EXTRACTED)",
     "rp:Rev.9.13 [WARRANT-onset:near] TRUMPET with its ordinal, {g:9:13:0:4}, in rev_device_inventory.json (EXTRACTED)",
     "rp:Rev.9.14 [QUOTE] {g:9:14:0:7} and {g:9:14:8:11}, sliced from Rev_rp.txt (EXTRACTED)",
     "rp:Rev.9.15 [QUOTE] {g:9:15:0:4}, sliced from Rev_rp.txt (EXTRACTED)",
     "rp:Rev.9.17 [DISCLOSURE-note] {g:9:17:0:7}, a seeing verb with no VISION hit in rev_device_inventory.json (EXTRACTED)",
     "rp:Rev.9.21 [WARRANT-close:near] {g:9:21:17:21} ends the list, sliced from Rev_rp.txt (EXTRACTED)",
     "rp:Rev.10.1 [WARRANT-close:far] VISION, {g:10:1:0:3}, in rev_device_inventory.json (EXTRACTED)",
     "sbl:Rev.10.1 [DISCLOSURE-note] {s:10:1:0:4}, sliced from Rev_sbl.txt (EXTRACTED)",
     "rp:Rev.9.20 [DISCLOSURE-note] {g:9:20:0:4}, the onset of the rejected split (INFERRED)",
     "web:Rev.10.1-Rev.11.14 [DISCLOSURE-note] the stretch the second rival would add (INFERRED)"],
    ["Rival one: 9:13-9:19, with 9:20-9:21 as a row on the survivors who stay unrepentant (INFERRED).",
     "It is set aside because 9:20 opens with {G:9:20:0:4}, those whom this sounding's plagues spared, so it stays under the sixth sounding, and rev_device_inventory.json lists no family at 9:20 (EXTRACTED).",
     "Rival two: no seam at 9:21/10:1, the narration running on to the notice at 11:14 (INFERRED).",
     "It is set aside because 10:1 brings a vision formula and a new participant, and strategy_plan_Rev.json draws a parent seam at 9:21/10:1 (EXTRACTED)."],
    [py(k, "9:13"), "The pilcrow at 9:13 informs this onset and agrees with the numbered formula (INFERRED).",
     pn(k, "10:1"),
     "Since 10:1 heads chapter 10, this row concludes nothing from that, the cause being UNAVAILABLE (UNAVAILABLE).",
     "9:13 is a trumpet verse in the series register of book_strategy_Rev.md, the text giving the ordinal {G:9:13:2:2} (EXTRACTED).",
     "Question for Fable's end review: whether 9:20-9:21 belong here or stand apart (INFERRED)."],
    ["TRUMPET 9:13", "AUDITION 9:13", "VISION 10:1", "RP pilcrow 9:13", "SBLGNT sign 9:13", "SBLGNT sign 9:21"])

# ---------------------------------------------------------------- row 8: 10:1-10:7
k = 7
add(("10:1", "10:7"), P19, "vision_report", "medium_low", "vision report: the mighty angel, the thunders and the oath",
    ["Onset, far side: 9:21 ends on {G:9:21:17:21}, a list with no closing device in rev_device_inventory.json (EXTRACTED).",
     "Onset, near side: 10:1 opens {G:10:1:0:3}, the VISION formula of rev_device_inventory.json with a new participant, where SBLGNT reads {S:10:1:0:4} (EXTRACTED).",
     "The angel's open scroll, {G:10:2:6:7}, and the thunders, {G:10:3:10:13}, follow (INFERRED).",
     "At 10:4 {G:10:4:8:9} brings in a voice from heaven, AUDITION in rev_device_inventory.json, which forbids the writing with {G:10:4:15:15} (EXTRACTED).",
     "At 10:5 {G:10:5:0:5} takes the angel of 10:1 back up by a relative clause, so 10:5-10:7 continue the same scene (INFERRED).",
     "10:6 holds the oath, with a duration phrase that rev_device_inventory.json files under DOXOLOGY (EXTRACTED).",
     "Close, near side: 10:7 ends the oath's content with {G:10:7:12:17} and {G:10:7:18:24} (INFERRED).",
     "Close, far side: at 10:8 {G:10:8:0:8} brings back the voice heard at 10:4, and it turns from the oath to a command laid on the seer (INFERRED)."],
    ["web:Rev.10.1-Rev.10.7 [ANCHOR] this row's span on the WEB face (INFERRED)",
     "rp:Rev.9.21 [WARRANT-onset:far] {g:9:21:17:21} ends a list with no closing device in rev_device_inventory.json (EXTRACTED)",
     "rp:Rev.10.1 [WARRANT-onset:near] VISION, {g:10:1:0:3}, in rev_device_inventory.json (EXTRACTED)",
     "sbl:Rev.10.1 [DISCLOSURE-note] {s:10:1:0:4}, sliced from Rev_sbl.txt (EXTRACTED)",
     "rp:Rev.10.4 [WARRANT-onset:interior] AUDITION in rev_device_inventory.json, {g:10:4:8:9} (EXTRACTED)",
     "rp:Rev.10.5 [WARRANT-onset:interior] {g:10:5:0:5} resumes the angel of the vision by a relative clause (INFERRED)",
     "rp:Rev.10.7 [WARRANT-close:near] {g:10:7:18:24} ends the oath's content, sliced from Rev_rp.txt (EXTRACTED)",
     "rp:Rev.10.8 [WARRANT-close:far] {g:10:8:0:8}, the voice of the audition speaking again (INFERRED)",
     "web:Rev.10.8-Rev.10.11 [DISCLOSURE-note] the stretch the wider rival would add (INFERRED)"],
    ["A cut at 10:4/10:5, the voice's ban closing one row and the angel's oath opening another (INFERRED).",
     "It is set aside because 10:5 opens with {G:10:5:0:5}, a relative clause that points back to the angel of 10:1, and the oath of 10:6-10:7 is that angel's act (INFERRED).",
     "A wider rival takes 10:1-10:11 as one row, the voice of 10:4 returning at 10:8 (INFERRED).",
     "It is set aside because at 10:8 the seer is given a command and acts on it, which is a new kind of action in the narration (INFERRED)."],
    [pn(k, "10:1"),
     "Because 10:1 heads chapter 10, nothing is concluded from that, its cause being UNAVAILABLE (UNAVAILABLE).",
     pn(k, "10:8"),
     "RP thus runs its paragraph on into the commission, which informs the wider rival and decides nothing (INFERRED).",
     "At 10:1 SBLGNT reads {S:10:1:0:4}, with a sign at a word RP's 10:1 does not have (EXTRACTED, from Rev_sbl.txt).".replace(" (EXTRACTED, from Rev_sbl.txt).", ", as Rev_sbl.txt prints it (EXTRACTED)."),
     "At 10:2 SBLGNT names the scroll {S:10:2:4:5}, where RP has {G:10:2:5:7} (EXTRACTED).",
     "At 10:6 the sign stands with no recorded difference, so its content is UNAVAILABLE (UNAVAILABLE).",
     "Question for Fable's end review: the cut at 10:4/10:5 and how far the angel's scene runs (INFERRED)."],
    ["VISION 10:1", "AUDITION 10:4", "DOXOLOGY 10:6", "SBLGNT sign 10:1", "SBLGNT sign 10:2", "SBLGNT sign 10:6",
     "SBLGNT sign 10:7"])

# ---------------------------------------------------------------- row 9: 10:8-10:11
k = 8
add(("10:8", "10:11"), P19, "prophetic_act", "medium_low", "prophetic act: the scroll taken and eaten, and the charge to prophesy",
    ["Onset, far side: 10:7 ends on {G:10:7:18:24}, the close of the angel's oath (INFERRED).",
     "Onset, near side: 10:8 opens {G:10:8:0:8}, the voice heard at 10:4 speaking again, and its command {G:10:8:14:15} begins the seer's act (INFERRED).",
     "10:9-10:10 narrate the act in the first person, {G:10:9:0:1} and {G:10:10:0:1}, and the angel's words at 10:9 come true in {G:10:10:21:28} (INFERRED).",
     "At 10:11 unnamed speakers take over with {G:10:11:0:2}, a plural verb with no subject named, and their words {G:10:11:3:6} end the commission (INFERRED).",
     "Close, near side: 10:11 ends on {G:10:11:7:16}, the peoples over whom the seer must prophesy (INFERRED).",
     "Close, far side: 11:1 opens {G:11:1:0:2}, KAI_EDOTHE in rev_device_inventory.json, a new object given to the seer (EXTRACTED).",
     "book_strategy_Rev.md draws no parent seam at 10:11/11:1 and notes that the seer acts on both sides of it (EXTRACTED)."],
    ["web:Rev.10.8-Rev.10.11 [ANCHOR] this row's span on the WEB face (INFERRED)",
     "rp:Rev.10.7 [WARRANT-onset:far] {g:10:7:18:24} ends the oath, sliced from Rev_rp.txt (EXTRACTED)",
     "rp:Rev.10.8 [WARRANT-onset:near] {g:10:8:0:8}, the voice speaking again, sliced from Rev_rp.txt (EXTRACTED)",
     "web:Rev.10.4 [DISCLOSURE-note] the audition whose voice returns here (INFERRED)",
     "rp:Rev.10.9 [QUOTE] {g:10:9:0:1}, sliced from Rev_rp.txt (EXTRACTED)",
     "rp:Rev.10.10 [QUOTE] {g:10:10:0:1} and {g:10:10:21:28}, sliced from Rev_rp.txt (EXTRACTED)",
     "rp:Rev.10.11 [WARRANT-close:near] {g:10:11:0:6}, unnamed speakers and the charge, sliced from Rev_rp.txt (EXTRACTED)",
     "rp:Rev.11.1 [WARRANT-close:far] KAI_EDOTHE, {g:11:1:0:2}, in rev_device_inventory.json (EXTRACTED)",
     "web:Rev.11.2 [DISCLOSURE-note] the close of the rejected wider row (INFERRED)",
     "web:Rev.11.3 [DISCLOSURE-note] where the speech begun at 11:1 is still first person (INFERRED)"],
    ["10:8-11:2 as one row, the eaten scroll and the measuring reed as two acts laid on the seer with no parent seam between (INFERRED).",
     "It is set aside because rev_device_inventory.json lists KAI_EDOTHE at 11:1, where {G:11:1:0:5} gives the seer a new object, and the measuring command differs in kind from the charge of 10:11 (EXTRACTED).",
     "A second rival joins this row to 10:1-10:7, because the voice of 10:4 returns at 10:8 (INFERRED)."],
    [pn(k, "10:8"), pn(k, "11:1"),
     "Since 11:1 heads chapter 11, this row concludes nothing from that, the cause being UNAVAILABLE (UNAVAILABLE).",
     "Voices here: the voice from heaven speaks at 10:8, the angel at 10:9, and at 10:11 speakers whom the text does not name (INFERRED).",
     "Where the charge of 10:11 ends is contested against a reading that runs it on into 11:1-11:3, where {G:11:1:6:6} brings in speech again (INFERRED).",
     "At 10:8 SBLGNT reads {S:10:8:8:9} after the words quoted from RP above, and at 10:9 and 10:10 the witnesses differ on the scroll's name (EXTRACTED, Rev_sbl.txt).".replace(" (EXTRACTED, Rev_sbl.txt).", ", as Rev_sbl.txt prints them (EXTRACTED)."),
     "Question for Fable's end review: the seam at 10:11/11:1, where the seer acts on both sides (INFERRED)."],
    ["AUDITION 10:4", "KAI_EDOTHE 11:1", "SBLGNT sign 10:8", "SBLGNT sign 10:9", "SBLGNT sign 10:10", "SBLGNT sign 10:11"])

# ---------------------------------------------------------------- row 10: 11:1-11:2
k = 9
add(("11:1", "11:2"), P19, "prophetic_act", "medium_low", "prophetic act: the reed given and the command to measure",
    ["Onset, far side: 10:11 ends the charge on {G:10:11:7:16} (INFERRED).",
     "Onset, near side: 11:1 opens {G:11:1:0:5}, KAI_EDOTHE in rev_device_inventory.json, and the speech form {G:11:1:6:6} brings in the command {G:11:1:7:9} (EXTRACTED).",
     "The one who speaks with {G:11:1:6:6} is not named in the text (INFERRED).",
     "11:2 carries the command on, {G:11:2:0:8}, and ends on {G:11:2:17:26}, the trampling for forty-two months (INFERRED).",
     "Close, near side: 11:2 ends the measuring command (INFERRED).",
     "Close, far side: 11:3 opens {G:11:3:0:5}, a first-person future that keeps the same speech going and turns it to the two witnesses (INFERRED).",
     "The seam at 11:2/11:3 therefore falls inside one speech, at a change of subject matter and with no change of speaker, which is why confidence here is held below medium (INFERRED)."],
    ["web:Rev.11.1-Rev.11.2 [ANCHOR] this row's span on the WEB face (INFERRED)",
     "rp:Rev.10.11 [WARRANT-onset:far] {g:10:11:7:16} ends the charge, sliced from Rev_rp.txt (EXTRACTED)",
     "rp:Rev.11.1 [WARRANT-onset:near] {g:11:1:0:5}, the KAI_EDOTHE hit of rev_device_inventory.json (EXTRACTED)",
     "rp:Rev.11.2 [WARRANT-close:near] {g:11:2:17:26} ends the command, sliced from Rev_rp.txt (EXTRACTED)",
     "rp:Rev.11.3 [WARRANT-close:far] {g:11:3:0:5}, first person inside the same speech, sliced from Rev_rp.txt (EXTRACTED)",
     "web:Rev.11.6 [DISCLOSURE-note] a candidate end of the speech begun at 11:1 (INFERRED)",
     "web:Rev.11.10 [DISCLOSURE-note] a further candidate end of that speech (INFERRED)"],
    ["11:1-11:3 as one row, carrying the speech as far as its first-person {G:11:3:4:5} (INFERRED).",
     "It is set aside because 11:3 turns from measuring to the two witnesses, who then stay the subject through 11:13, and book_strategy_Rev.md gives 11:1-11:2 as an example of an act laid on the seer (EXTRACTED).",
     "The speech's extent stays contested, since the text gives no mark of where the words begun at 11:1 stop (INFERRED)."],
    [pn(k, "11:1"),
     "Because 11:1 heads chapter 11, nothing is concluded from that, its cause being UNAVAILABLE (UNAVAILABLE).",
     pn(k, "11:3"),
     "The unnamed voice of 11:1 speaks at least into 11:3, where {G:11:3:1:5} is first person, and whether it runs on to 11:6 or 11:10 is contested (INFERRED).",
     "A words-of-Jesus reading was weighed for that first-person speaker and not adopted, because the text names no speaker and a speaker drawn from content alone would be contested (INFERRED).",
     "Question for Fable's end review: the seam at 11:2/11:3 inside one speech, against 11:1-11:3 or 11:1-11:6 (INFERRED)."],
    ["KAI_EDOTHE 11:1", "SBLGNT sign 11:1", "SBLGNT sign 11:2"], wj=True)

# ---------------------------------------------------------------- row 11: 11:3-11:6
k = 10
add(("11:3", "11:6"), P19, "sign_narrative", "medium_low", "two-witness narrative: the witnesses and their powers",
    ["Onset, far side: 11:2 ends the measuring command on {G:11:2:17:26} (INFERRED).",
     "Onset, near side: 11:3 opens {G:11:3:0:5}, bringing in the two witnesses with a first-person future (INFERRED).",
     "11:4 names them by a deictic, {G:11:4:0:1}, and 11:6 does so again with {G:11:6:0:1}, the witnesses staying the subject throughout (INFERRED).",
     "Close, near side: 11:6 ends the account of their powers on {G:11:6:29:34} (INFERRED).",
     "Close, far side: 11:7 opens {G:11:7:0:5}, a temporal clause that moves the narration to the end of their testimony, and the beast, {G:11:7:6:7}, enters there as a new participant (INFERRED).",
     "The opening edge is weak, because it falls inside a speech that goes on from 11:1, at a change of subject matter (INFERRED)."],
    ["web:Rev.11.3-Rev.11.6 [ANCHOR] this row's span on the WEB face (INFERRED)",
     "rp:Rev.11.2 [WARRANT-onset:far] {g:11:2:17:26} ends the command, sliced from Rev_rp.txt (EXTRACTED)",
     "rp:Rev.11.3 [WARRANT-onset:near] {g:11:3:0:5}, the witnesses brought in, sliced from Rev_rp.txt (EXTRACTED)",
     "rp:Rev.11.4 [QUOTE] {g:11:4:0:1}, sliced from Rev_rp.txt (EXTRACTED)",
     "rp:Rev.11.6 [WARRANT-close:near] {g:11:6:29:34} ends the powers, sliced from Rev_rp.txt (EXTRACTED)",
     "rp:Rev.11.7 [WARRANT-close:far] {g:11:7:0:5} and {g:11:7:6:7}, sliced from Rev_rp.txt (EXTRACTED)",
     "web:Rev.11.1 [DISCLOSURE-note] where the speech that runs into this row begins (INFERRED)",
     "web:Rev.11.7-Rev.11.13 [DISCLOSURE-note] the stretch the wider rival would add (INFERRED)"],
    ["11:3-11:13 as one row for the witnesses' whole narrative (INFERRED).",
     "It is set aside because 11:7 turns, with {G:11:7:0:5}, from what the witnesses can do to what befalls them, and the tense moves from the present of {G:11:6:0:1} to the future of {G:11:7:13:13} (INFERRED).",
     "A second rival, 11:1-11:6, follows the speech of 11:1 as far as 11:6 (INFERRED)."],
    [pn(k, "11:3"), pn(k, "11:7"),
     "At 11:3 the sign stands with no recorded difference, so its content is UNAVAILABLE (UNAVAILABLE).",
     "Whether 11:3-11:6 are still the words of the unnamed voice of 11:1 or the narrator's is contested: 11:3 is first person, and this lane reads no first person in 11:4-11:6 (INFERRED).",
     "A words-of-Jesus reading of the speaker of 11:3 was weighed and set aside, since no speaker is named there (INFERRED).",
     "Question for Fable's end review: where the voice of 11:1 stops, at 11:3, 11:6 or 11:10 (INFERRED)."],
    ["SBLGNT sign 11:3", "SBLGNT sign 11:4", "SBLGNT sign 11:5", "SBLGNT sign 11:6"], wj=True)

# ---------------------------------------------------------------- row 12: 11:7-11:13
k = 11
add(("11:7", "11:13"), P19, "sign_narrative", "medium_low", "two-witness narrative: death, exposure, rising and ascent",
    ["Onset, far side: 11:6 ends the witnesses' powers on {G:11:6:29:34} (INFERRED).",
     "Onset, near side: 11:7 opens {G:11:7:0:5}, and the beast, {G:11:7:6:7}, comes into the narrative (INFERRED).",
     "11:8-11:10 keep the bodies in view, and rev_device_inventory.json lists NATIONS_LIST at 11:9 (EXTRACTED).",
     "11:9 and 11:11 both give the span of days, {G:11:9:14:16} and {G:11:11:1:6} (INFERRED).",
     "At 11:11 the narration turns to aorists with a new subject, {G:11:11:7:12}, and at 11:12 the first-person {G:11:12:0:1}, AUDITION in rev_device_inventory.json, brings a voice whose call {G:11:12:9:10} is answered by {G:11:12:11:12}, a narrative verb with a new subject (EXTRACTED).",
     "Close, near side: 11:13 ends with a response by another group, {G:11:13:23:34} (INFERRED).",
     "Close, far side: 11:14 is the notice {G:11:14:0:4}, WOE_DEPARTED in rev_device_inventory.json (EXTRACTED)."],
    ["web:Rev.11.7-Rev.11.13 [ANCHOR] this row's span on the WEB face (INFERRED)",
     "rp:Rev.11.6 [WARRANT-onset:far] {g:11:6:29:34} ends the powers, sliced from Rev_rp.txt (EXTRACTED)",
     "rp:Rev.11.7 [WARRANT-onset:near] {g:11:7:0:5}, a temporal clause, sliced from Rev_rp.txt (EXTRACTED)",
     "rp:Rev.11.9 [WARRANT-onset:interior] NATIONS_LIST in rev_device_inventory.json, and {g:11:9:14:16} (EXTRACTED)",
     "rp:Rev.11.12 [WARRANT-onset:interior] AUDITION in rev_device_inventory.json, {g:11:12:0:1} (EXTRACTED)",
     "sbl:Rev.11.12 [DISCLOSURE-note] {s:11:12:0:1}, sliced from Rev_sbl.txt (EXTRACTED)",
     "rp:Rev.11.13 [WARRANT-close:near] {g:11:13:23:34}, a response by another group, sliced from Rev_rp.txt (EXTRACTED)",
     "rp:Rev.11.14 [WARRANT-close:far] WOE_DEPARTED, {g:11:14:0:4}, in rev_device_inventory.json (EXTRACTED)",
     "web:Rev.11.1-Rev.11.3 [DISCLOSURE-note] the speech whose end is contested (INFERRED)",
     "web:Rev.11.12 [DISCLOSURE-note] {e:11:12:0:1}, the WEB following RP's person, from Rev_web_clean.txt (EXTRACTED)"],
    ["A cut at 11:10/11:11, the witnesses' death and the rejoicing over it in one row and their rising in another (INFERRED).",
     "It is set aside because the days named at 11:9 are taken up again at 11:11 with {G:11:11:1:6}, which ties the rising to the time the bodies lie exposed (INFERRED).",
     "A second rival, 11:7-11:14, would keep the notice with this narrative, and it is weighed in the notice's own row (INFERRED)."],
    [pn(k, "11:7"),
     py(k, "11:14"), "The pilcrow at 11:14 informs the close and decides nothing alone (INFERRED).",
     "At 11:12 SBLGNT reads {S:11:12:0:1}, a third-person plural where RP's {G:11:12:0:1} is first person, and the WEB has {E:11:12:0:1} with RP (EXTRACTED, Rev_sbl.txt).".replace(" (EXTRACTED, Rev_sbl.txt).", ", as Rev_sbl.txt prints it (EXTRACTED)."),
     "The speech begun at 11:1 ends at the latest where 11:11 resumes narration in the aorist, and the earlier candidate ends are 11:3, 11:6 and 11:10 (INFERRED).",
     "Question for Fable's end review: the cut at 11:10/11:11, and whether the voice of 11:1 still speaks in 11:7-11:10 (INFERRED)."],
    ["NATIONS_LIST 11:9", "AUDITION 11:12", "WOE_DEPARTED 11:14", "RP pilcrow 11:14", "SBLGNT sign 11:9",
     "SBLGNT sign 11:12"], ea=True)

# ---------------------------------------------------------------- row 13: 11:14
k = 12
add(("11:14", "11:14"), P19, "vision_report", "medium_low", "notice: the second woe past and the third announced",
    ["Onset, far side: 11:13 ends with the survivors' response, {G:11:13:28:34} (INFERRED).",
     "Onset, near side: 11:14 opens {G:11:14:0:4}, filed as WOE and WOE_DEPARTED in rev_device_inventory.json (EXTRACTED).",
     "The verse then announces the third, {G:11:14:5:11}, where SBLGNT reads {S:11:14:5:11} (EXTRACTED).",
     "Close, near side: the notice is complete within 11:14 (INFERRED).",
     "Close, far side: 11:15 opens {G:11:15:0:4}, TRUMPET with its ordinal in rev_device_inventory.json, and book_strategy_Rev.md grades the parent seam 11:14/11:15 A (EXTRACTED).",
     "book_strategy_Rev.md lists 11:14 among its one-verse candidates, and the notice stands alone here so that the row claims nothing about how far the second woe reaches (EXTRACTED)."],
    ["web:Rev.11.14-Rev.11.14 [ANCHOR] this row's span on the WEB face (INFERRED)",
     "rp:Rev.11.13 [WARRANT-onset:far] {g:11:13:28:34}, the response that ends the narrative, sliced from Rev_rp.txt (EXTRACTED)",
     "rp:Rev.11.14 [WARRANT-onset:near] WOE_DEPARTED, {g:11:14:0:4}, in rev_device_inventory.json (EXTRACTED)",
     "rp:Rev.11.14 [WARRANT-close:near] the announcement {g:11:14:5:11} completes the notice, sliced from Rev_rp.txt (EXTRACTED)",
     "sbl:Rev.11.14 [DISCLOSURE-note] {s:11:14:5:11}, sliced from Rev_sbl.txt (EXTRACTED)",
     "rp:Rev.11.15 [WARRANT-close:far] TRUMPET with its ordinal, {g:11:15:0:4}, in rev_device_inventory.json (EXTRACTED)",
     "rp:Rev.9.12 [DISCLOSURE-note] {g:9:12:0:4}, the other notice, held inside its trumpet row (INFERRED)",
     "web:Rev.11.3-Rev.11.13 [DISCLOSURE-note] the narrative the rival would join to the notice (INFERRED)"],
    ["11:7-11:14 or 11:3-11:14, the notice closing the witnesses' narrative (INFERRED).",
     "It is set aside because the notice tells no event of that narrative, and joining them would make the row say which events the second woe holds, which the series register leaves unsaid (INFERRED).",
     "Joining 11:14 to the seventh sounding is barred by the parent seam that strategy_plan_Rev.json draws at 11:14/11:15 (EXTRACTED)."],
    [py(k, "11:14"), "The pilcrow at 11:14 informs this onset and decides nothing by itself (INFERRED).",
     py(k, "11:15"), "The pilcrow at 11:15 informs the close, with the numbered formula there (INFERRED).",
     pn(k, "9:12"),
     "So RP sets the notice at 9:12 inside a paragraph and starts a new one with the notice at 11:14, which informs the different handling of the two notices in these rows and decides nothing (INFERRED).",
     "In the series register of book_strategy_Rev.md, 11:14 is a woe notice: the text numbers the departed woe {G:11:14:3:3} and announces the next as {G:11:14:8:8} (EXTRACTED).",
     "The unit type chosen here is ASSUMED, since no type in the list is made for a notice (ASSUMED).",
     "Question for Fable's end review: the notice as its own row here against the notice held inside its trumpet row at 9:12 (INFERRED)."],
    ["WOE 11:14", "WOE_DEPARTED 11:14", "TRUMPET 11:15", "RP pilcrow 11:14", "RP pilcrow 11:15", "SBLGNT sign 11:14"])


# ---------------------------------------------------------------- build, self-checks, write
def needs_sbl(c, v, s):
    if (c, v) not in DIFF:
        return False
    rs = R.skeleton(s).split()
    st = SBL[(c, v)].split()
    idx = [(i, R.skeleton(t)) for i, t in enumerate(st) if R.skeleton(t)]
    seq = [x for _, x in idx]
    for a in range(len(seq) - len(rs) + 1):
        if seq[a:a + len(rs)] == rs:
            lo, hi = idx[a][0], idx[a + len(rs) - 1][0]
            return any(ch in R.SIGLA for t in st[lo:hi + 1] for ch in t)
    return True


out = []
problems = []
for r in ROWS:
    n = r["k"] + 1
    rid = "W5-%03d" % n
    rat = expand(r["rat"], rid)
    rej = expand(r["rej"], rid)
    notes = expand(r["notes"], rid)
    refs = [expand(x, rid) for x in r["refs"]]
    row = {"decision_id": rid, "book": "Rev", "model_id": "M8_fable", "chunk_index_in_book": n,
           "span": "Rev.%d.%d-Rev.%d.%d" % (r["a"] + r["b"]), "boundary_rationale": rat,
           "boundary_evidence_refs": refs, "strongest_rejected_alternative": rej,
           "literature_type_guess": r["lit"], "confidence": r["conf"], "strong_or_hebrew_tags_used": [],
           "wj_or_red_letter_considered": r["wj"], "frontier_flag_considered": r["fr"], "non_authorizing": True,
           "review_status": "pending", "parent_collection": r["parent"], "unit_type": r["unit"], "writer_part": "W5",
           "writer_decision_id": rid, "writer_attempt_id": "rev_writer_W5_a1",
           "observed_substrate_signals": r["sig"], "device_notes": notes, "language": "G"}
    out.append(row)
    # disclosure set of RP pilcrows
    vs = r["vs"]
    nxt = ORDER[POS[vs[-1]] + 1]
    dset = {x for x in vs if x in PIL} | ({nxt} if nxt in PIL else set())
    miss = dset - NAMED.get(r["k"], set())
    if miss:
        problems.append("%s: pilcrow disclosure set not named %s" % (rid, sorted(miss)))
    # SBL disclosure for quotes at difference verses
    rq = [(c, v, s) for (i, w, c, v, s) in QUOTES if i == rid and w == "rp"]
    sq = [(c, v, s) for (i, w, c, v, s) in QUOTES if i == rid and w == "sbl"]
    for c, v, s in rq:
        if needs_sbl(c, v, s) and not any(c2 == c and v2 == v and s2 not in RP[(c, v)] for c2, v2, s2 in sq):
            problems.append("%s: RP quote at %d:%d needs SBLGNT wording: %s" % (rid, c, v, s))
    # departure line
    for x in vs:
        key = "Rev.%d.%d" % x
        if key in DEP and DEP[key] not in json.dumps(row, ensure_ascii=False):
            problems.append("%s: departure line missing for %s" % (rid, key))
# tiling
allv = [x for r in ROWS for x in r["vs"]]
exp = ORDER[POS[(8, 6)]:POS[(11, 14)] + 1]
if allv != exp:
    problems.append("tiling mismatch")
with open(sys.argv[1], "w", encoding="utf-8", newline="\n") as fh:
    for row in out:
        fh.write(json.dumps(row, ensure_ascii=False) + "\n")
print(json.dumps({"rows": len(out), "verses": len(allv), "quotes": len(QUOTES), "problems": problems}, ensure_ascii=False, indent=0))
