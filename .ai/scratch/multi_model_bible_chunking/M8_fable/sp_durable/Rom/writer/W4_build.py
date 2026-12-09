#!/usr/bin/env python3
"""W4 builder: every Greek byte is sliced from the witness files; this source holds no Greek."""
import json, re, sys, unicodedata
from pathlib import Path
M8 = Path("/home/user/logos-scripture-graph/.ai/scratch/multi_model_bible_chunking/M8_fable")
D = M8 / "sp_durable/Rom"
SRC = Path(__file__).read_text(encoding="utf-8")
GK = "[" + chr(0x370) + "-" + chr(0x3ff) + chr(0x1f00) + "-" + chr(0x1fff) + "]"
assert not re.search(GK, SRC), "Greek typed in builder source"

def load(w):
    d = {}
    for l in (D / f"Rom_{w}.txt").read_text(encoding="utf-8").splitlines():
        r, _, t = l.partition("\t"); _, c, v = r.split("."); d[(int(c), int(v))] = t
    return d
W = {w: load(w) for w in ("rp", "sbl", "web")}
QUOTES = []
TPL = re.compile(r"\{(rp|sbl):(\d+)\.(\d+):(-?\d*):(-?\d*)(?:\|([^}]+))?\}")

def expand(s):
    def f(m):
        w, c, v, a, b, tag = m.group(1), int(m.group(2)), int(m.group(3)), m.group(4), m.group(5), m.group(6)
        words = W[w][(c, v)].split()
        sl = words[(int(a) if a else None):(int(b) if b else None)]
        assert sl, m.group(0)
        q = " ".join(sl).rstrip(",.;:" + chr(0xb7) + chr(0x387))
        assert unicodedata.normalize("NFC", q) in unicodedata.normalize("NFC", W[w][(c, v)]), m.group(0)
        QUOTES.append((f"{w}:Rom.{c}.{v}", q))
        return f"{w}:Rom.{c}.{v} " + (f"[{tag}] " if tag else "") + q
    out = TPL.sub(f, s)
    assert "{" not in out and "}" not in out, out
    return out

SIGN = re.compile("[" + chr(0x2e00) + "-" + chr(0x2e05) + "]")
def signs(a, b):
    return [f"{c}:{v}" for (c, v) in sorted(W["sbl"]) if a <= (c, v) <= b and SIGN.search(W["sbl"][(c, v)])]

def count_initial(word, a, b):
    """verses in [a,b] of RP whose first word (punctuation stripped) equals `word`"""
    return [k for k in sorted(W["rp"]) if a <= k <= b and W["rp"][k].split()[0].strip(",.;") == word]

# ---- measured facts (all derived from the files) ----
PARAKALO = W["rp"][(12, 1)].split()[0]
par_census = [f"{c}:{v}" for c, v in count_initial(PARAKALO, (1, 1), (16, 24))]
ASP = W["rp"][(16, 3)].split()[0]
asp_n = sum(W["rp"][k].count(ASP) for k in W["rp"] if (16, 3) <= k <= (16, 16))
asp_12 = sum(W["rp"][k].count(ASP) for k in W["rp"] if (16, 1) <= k <= (16, 2))
asp_rest = sum(W["rp"][k].count(ASP) for k in W["rp"] if not ((16, 3) <= k <= (16, 16)))
EXOUS = W["rp"][(13, 1)].split()[2][:6]
ex_a = sum(W["rp"][k].count(EXOUS) for k in W["rp"] if (13, 1) <= k <= (13, 7))
ex_b = sum(W["rp"][k].count(EXOUS) for k in W["rp"] if (13, 8) <= k <= (13, 14))
rp_last = max(W["rp"]); sbl_last = max(W["sbl"])
assert rp_last == (16, 24) and sbl_last == (16, 24) and W["web"][(16, 25)] == ""
for k in [(14, 24), (14, 25), (14, 26)]:
    assert k in W["rp"] and k in W["web"] and k not in W["sbl"]
assert par_census == ["12:1", "15:30", "16:17"], par_census
M = dict(par=", ".join(par_census), asp_n=asp_n, asp_12=asp_12, asp_rest=asp_rest, ex_a=ex_a, ex_b=ex_b)

P8, P9, P10 = "P08 (Exhortation)", "P09 (The weak and the strong)", "P10 (Travel plans and greetings)"
ROWS = []
def row(span, rat, refs, rej, lit, ut, pc, conf, notes):
    ROWS.append(dict(span=span, rat=rat, refs=refs, rej=rej, lit=lit, ut=ut, pc=pc, conf=conf, notes=notes))

# 1
row(((12, 1), (12, 2)),
    "Onset near: the exhortation opens on the appeal formula with vocative, {rp:12.1:0:4} (EXTRACTED); verse-initial instances of this appeal verb in RP Romans stand at %(par)s only (MEASURED, count over Rom_rp.txt). Onset far: the previous unit ends on the doxology close {rp:11.36:-1:} (EXTRACTED), so the appeal follows a finished doxology. Seam grade A (formula after a doxology). Close near: 12:2 runs on from the appeal with {rp:12.2:0:3}, which I read as a second infinitive under the appeal verb beside {rp:12.1:9:10} (INFERRED, my reading of the forms; no morphology layer is staged), and ends on the triad {rp:12.2:-5:} (EXTRACTED). Close far: 12:3 starts a new speech act with its own verb of saying, {rp:12.3:0:2}, addressed to each member about self-estimate (EXTRACTED). Seam grade B: the connective at 12:3 ties the next unit back, so the cut rests on the change from the general appeal to a named topic (INFERRED)." % M,
    ["web:Rom.12.1-Rom.12.2 general appeal: bodies as sacrifice, renewed mind",
     "{rp:12.1:0:4|WARRANT-onset:near} appeal formula with vocative",
     "{rp:11.36:-1:|WARRANT-onset:far} doxology close of the preceding unit",
     "{rp:12.2:-5:|WARRANT-close:near} triad ending the purpose clause",
     "{rp:12.3:0:2|WARRANT-close:far} new verb of saying",
     "{sbl:12.2:0:3} SBLGNT form of the second verb, disclosed"],
    "Read 12:1-12:8 as one row, since {rp:12.3:0:2} grounds the appeal and the renewed mind of 12:2 is taken up by the thinking verbs of 12:3 (EXTRACTED). Set aside: 12:1-2 states the appeal for the whole exhortation without naming a case, while 12:3 opens a first case (self-estimate and gifts in the one body) with a fresh speech verb and an appeal to the writer's own grace; keeping the heading apart lets it stand over all of 12:3-13:14 and not only over the gifts paragraph (INFERRED).",
    "Pauline paraenesis: opening appeal that heads the exhortation section", "exhortation", P8, "medium",
    "Devices: appeal formula with vocative; cultic vocabulary of sacrifice and service; inferential particle linking back to chapters 9-11 (INFERRED). Witness pair at 12:2: RP reads {rp:12.2:0:3} and SBLGNT prints {sbl:12.2:0:3} with a critical sign, a different verb form at the same place; under either form 12:2 belongs with 12:1 and the seam after 12:2 does not depend on the reading (INFERRED). WEB prints 12:1 and 12:2 as two sentences; that is translation layout and carries no weight here.")
# 2
row(((12, 3), (12, 8)),
    "Onset near: {rp:12.3:0:2} with the authority phrase {rp:12.3:2:8} opens the case of sober self-estimate (EXTRACTED). Onset far: the general appeal has closed on {rp:12.2:-5:} (EXTRACTED). Seam grade B. Inside the unit the body comparison {rp:12.4:0:2} grounds 12:3, and {rp:12.6:0:3} draws the list of gifts from it; the grace phrase of 12:3 returns as {rp:12.6:3:9}, framing the unit (EXTRACTED). Close near: the list of gifts ends on its seventh member, {rp:12.8:-4:} (EXTRACTED; seven members by my count of the list, INFERRED). Close far: 12:9 opens without a connective on a verbless heading, {rp:12.9:0:3}, and the subject changes from differing gifts to love (EXTRACTED for the words, INFERRED for the topic change). Seam grade B.",
    ["web:Rom.12.3-Rom.12.8 sober thinking, one body, differing gifts",
     "{rp:12.3:0:2|WARRANT-onset:near} verb of saying opens the case",
     "{rp:12.2:-5:|WARRANT-onset:far} close of the general appeal",
     "{rp:12.8:-4:|WARRANT-close:near} last member of the gift list",
     "{rp:12.9:0:3|WARRANT-close:far} connective-free heading on love",
     "{rp:12.6:0:3|WARRANT-rival:near} participle opening the gift list"],
    "Cut at 12:5/12:6, giving 12:3-12:5 (one body) and 12:6-12:8 (gifts): RP ends 12:5 with a full stop and 12:6 begins {rp:12.6:0:3} (EXTRACTED). Set aside: the gifts are the differing functions that the body comparison of 12:4 announces, the grace phrase of 12:3 recurs in 12:6, and WEB runs 12:4-12:6 as one sentence, so a row ending at 12:5 would end mid-sentence on the WEB face (EXTRACTED for the punctuation, INFERRED for the dependence).",
    "Pauline paraenesis: self-estimate, body comparison and gift list", "exhortation", P8, "high",
    "Devices: wordplay on the thinking verb in 12:3; body comparison 12:4-5; list of seven gifts with repeated disjunctive particle 12:6-8 (INFERRED). WEB carries 12:4-12:8 as a single sentence; the row keeps it whole. SBLGNT has a critical-sign site in 12:4 (two words in the other order) and one in 12:5 (a different article); neither touches a seam (EXTRACTED from Rom_sbl.txt by reading).")
# 3
row(((12, 9), (12, 21)),
    "Onset near: the verbless heading {rp:12.9:0:3} stands without a connective and is followed at once by the pair {rp:12.9:3:9} (EXTRACTED). Onset far: the gift list has ended at {rp:12.8:-4:} (EXTRACTED). Seam grade B. The unit is a chain of short maxims, most of them carried by participles such as {rp:12.13:-3:}, {rp:12.16:0:5} and {rp:12.17:0:5} (EXTRACTED for the words; the participial form is my reading, INFERRED). Close near: the chain ends on the maxim {rp:12.21:0:} (EXTRACTED), whose evil and good pair answers the pair of 12:9, so the unit is ringed (INFERRED). Close far: 13:1 changes to a third-person command about a new subject, {rp:13.1:0:5} (EXTRACTED). Seam grade B.",
    ["web:Rom.12.9-Rom.12.21 maxims on sincere love, blessing persecutors, no retaliation",
     "{rp:12.9:0:3|WARRANT-onset:near} verbless heading on love",
     "{rp:12.8:-4:|WARRANT-onset:far} end of the gift list",
     "{rp:12.21:0:|WARRANT-close:near} closing maxim, evil and good",
     "{rp:13.1:0:5|WARRANT-close:far} third-person command on the authorities",
     "{rp:12.14:0:4|WARRANT-rival:near} finite command at the rival seam 12:13/12:14",
     "{rp:12.13:-3:|WARRANT-rival:far} catchword before the rival seam"],
    "Cut at 12:13/12:14, giving 12:9-12:13 (life among the saints) and 12:14-12:21 (conduct toward opponents): at 12:14 the form changes to a finite command, {rp:12.14:0:4}, and WEB starts a paragraph there (EXTRACTED). Set aside: the same word group bridges the cut ({rp:12.13:-3:} and then {rp:12.14:0:4}), the participle chain resumes after 12:14 in {rp:12.16:0:5}, {rp:12.17:0:5} and {rp:12.19:0:3}, and 12:15-16 again concern relations inside the community, so 12:14 does not divide insiders from outsiders (EXTRACTED for the words, INFERRED for the reading).",
    "Pauline paraenesis: maxim chain on love and non-retaliation", "paraenetic_list", P8, "medium",
    "Devices: heading on love; participle chain; catchword link across 12:13-14; scripture citation introduced by {rp:12.19:9:11} and continued through 12:20; closing maxim ringed with 12:9 (INFERRED). WEB paragraph starts at 12:14 and 12:21 fall inside the row and are not used as seams (MEASURED from Rom_web_paras.txt). The citation 12:19-20 is kept whole. Witness pair at the rival seam: RP reads {rp:12.14:0:4} and SBLGNT prints {sbl:12.14:0:3} with a critical sign and no pronoun after it (EXTRACTED).")
# 4
row(((13, 1), (13, 7)),
    "Onset near: {rp:13.1:0:5} opens without a connective, in the third person, on a subject not yet named in the letter's exhortation (EXTRACTED). Onset far: the maxim chain has closed on {rp:12.21:0:} (EXTRACTED). Seam grade B. The authority word of 13:1 (stem taken from its third word) occurs %(ex_a)d times in 13:1-13:7 and %(ex_b)d times in 13:8-13:14 (MEASURED over Rom_rp.txt). The argument turns at {rp:13.5:0:3} and the tax case {rp:13.6:0:6} (EXTRACTED). Close near: the concluding command {rp:13.7:0:5} with its fourfold list ending {rp:13.7:-5:} sums up the unit (EXTRACTED). Close far: 13:8 keeps the debt word but changes the object from rulers to one another, {rp:13.8:0:3} (EXTRACTED). Seam grade B, with a catchword running across it." % M,
    ["web:Rom.13.1-Rom.13.7 subjection to the governing authorities, taxes",
     "{rp:13.1:0:5|WARRANT-onset:near} third-person command, new subject",
     "{rp:12.21:0:|WARRANT-onset:far} closing maxim of the love chain",
     "{rp:13.7:0:5|WARRANT-close:near} concluding command with fourfold list",
     "{rp:13.8:0:3|WARRANT-close:far} debt word redirected to mutual love"],
    "Read 13:1-13:10 as one row, because {rp:13.7:0:5} and {rp:13.8:0:3} share the debt word group and 13:8 could be heard as widening the same command (EXTRACTED). Set aside: the authority word is absent from 13:8-13:14 (MEASURED), 13:8-10 has its own ring on love fulfilling the law, and 13:7 already closes its unit with an inferential particle and a rounded list; the catchword is a stitch between two units (INFERRED).",
    "Pauline paraenesis: instruction on civil authorities", "exhortation", P8, "high",
    "Devices: third-person command; second-person singular address in 13:3-4; inferential particles at 13:2, 13:5 and 13:7; fourfold list at 13:7 (INFERRED). SBLGNT at 13:7 prints a critical sign on the first word and lacks the particle after it; the close is the same in both texts (EXTRACTED from Rom_sbl.txt by reading). WEB runs 13:3-13:4 as one sentence; both verses are inside the row.")
# 5
row(((13, 8), (13, 10)),
    "Onset near: {rp:13.8:0:3} opens without a connective and turns the debt word of 13:7 into the one standing debt of mutual love (EXTRACTED for the words, INFERRED for the turn). Onset far: {rp:13.7:-5:} has ended the fourfold list (EXTRACTED). Seam grade B. Close near: the unit is ringed, {rp:13.8:-2:} at its start answered by {rp:13.10:-5:} at its end (EXTRACTED). Close far: 13:11 moves to the time, {rp:13.11:0:5}, and the law and love vocabulary of 13:8-10 does not return in 13:11-14 (EXTRACTED for the words, INFERRED for the absence, which I checked by reading the four verses). Seam grade B; this is one of the book's listed hard seams.",
    ["web:Rom.13.8-Rom.13.10 love as the fulfilment of the law",
     "{rp:13.8:0:3|WARRANT-onset:near} debt command redirected to love",
     "{rp:13.7:-5:|WARRANT-onset:far} end of the fourfold list",
     "{rp:13.10:-5:|WARRANT-close:near} ring close on fulfilment",
     "{rp:13.8:-2:|WARRANT-close:near} first member of the ring",
     "{rp:13.11:0:5|WARRANT-close:far} turn to the time"],
    "Read 13:8-13:14 as one row: {rp:13.11:0:2} has no finite verb of its own and points back to what precedes, so 13:11-14 can be heard as the motive for the love command (EXTRACTED for the words, INFERRED for the syntax). Set aside with moderate weight: the ring of 13:8 and 13:10 closes the love unit on its own terms, and 13:11-14 has its own field (night and day, sleep and waking, putting off and putting on) and its own first-person plural exhortations; the backward pointer is read as covering the whole exhortation since 12:1 and not 13:8-10 alone (INFERRED).",
    "Pauline paraenesis: love command with decalogue citation", "exhortation", P8, "medium",
    "Devices: catchword from 13:7; decalogue commandments and the neighbour command cited in 13:9; ring on fulfilment (INFERRED). SBLGNT at 13:8 has the two words before the raised dot in the other order inside critical signs, and 13:9 has two sign sites; none touches a seam (EXTRACTED from Rom_sbl.txt by reading). The citation series of 13:9 is inside the row and whole.")
# 6
row(((13, 11), (13, 14)),
    "Onset near: {rp:13.11:0:5} turns from what to do to the hour in which it is done (EXTRACTED for the words, INFERRED for the turn). Onset far: the love unit has closed on its ring, {rp:13.10:-5:} (EXTRACTED). Seam grade B. The time statement {rp:13.12:0:7} yields the first-person plural exhortations of 13:12-13 (EXTRACTED). Close near: the last command, {rp:13.14:0:6}, takes up {rp:13.12:14:15} from 13:12 and the unit ends on {rp:13.14:-2:} (EXTRACTED). Close far: 14:1 opens a new subject with a fronted object, {rp:14.1:0:6}, the first mention of the weak in faith (EXTRACTED). Seam grade B; it is also the seam between parents P08 and P09.",
    ["web:Rom.13.11-Rom.13.14 knowing the time: night far gone, put on the Lord Jesus Christ",
     "{rp:13.11:0:5|WARRANT-onset:near} turn to the time",
     "{rp:13.10:-5:|WARRANT-onset:far} ring close of the love unit",
     "{rp:13.14:0:6|WARRANT-close:near} closing command, clothing verb repeated",
     "{rp:14.1:0:6|WARRANT-close:far} new subject: the weak in faith"],
    "Cut inside the unit after the time statement, making 13:11 with the first half of 13:12 a statement and the rest a separate exhortation. Set aside: the cut would fall inside verse 13:12, whose second half draws the exhortation from the first with an inferential particle, {rp:13.12:7:9} (EXTRACTED); statement and exhortation are one movement, and the rival merge with 13:8-10 is argued on the previous row (INFERRED).",
    "Pauline paraenesis: eschatological motive, night and day", "exhortation", P8, "medium",
    "Devices: night and day, sleep and waking; clothing verb twice; three paired vices in 13:13 (INFERRED). SBLGNT at 13:11 has a different pronoun and order inside critical signs (EXTRACTED from Rom_sbl.txt by reading). At 13:12 RP reads {rp:13.12:7:9} and SBLGNT prints {sbl:13.12:7:9}, a different verb under a critical sign, and it has the clothing verb inside signs with a different connective; the inferential particle and the clothing verb stand in both, and the seams do not depend on these readings (EXTRACTED).")
# 7
row(((14, 1), (14, 12)),
    "Onset near: {rp:14.1:0:6} introduces the weak in faith and the command to receive them (EXTRACTED). Onset far: the exhortation section has ended on {rp:13.14:-2:} (EXTRACTED). Seam grade B. The unit forbids two attitudes, {rp:14.3:5:7} and {rp:14.3:13:15}, and its two direct challenges, {rp:14.4:0:5} and {rp:14.10:0:7}, bracket the argument; 14:10 names both attitudes again, {rp:14.10:2:4} and {rp:14.10:10:12} (EXTRACTED). Close near: after the citation introduced by {rp:14.11:0:2}, the inference {rp:14.12:0:4} states the result, each one's account to God (EXTRACTED). Seam grade B. Close far: 14:13 is a hinge verse; its first clause, {rp:14.13:0:4}, sums up 14:1-12 and its second, {rp:14.13:8:16}, sets the next subject, the stumbling block (EXTRACTED for the words, INFERRED for the hinge reading).",
    ["web:Rom.14.1-Rom.14.12 do not despise or judge: each stands before his own Lord",
     "{rp:14.1:0:6|WARRANT-onset:near} the weak in faith introduced",
     "{rp:13.14:-2:|WARRANT-onset:far} end of the exhortation section",
     "{rp:14.12:0:4|WARRANT-close:near} inference after the citation",
     "{rp:14.13:8:16|WARRANT-close:far} stumbling-block subject set",
     "{rp:14.10:0:7|WARRANT-rival:near} challenge resuming both attitudes",
     "{sbl:14.12:0:2} SBLGNT opening of the inference, disclosed"],
    "Cut at 14:4/14:5, giving 14:1-14:4 (food) and 14:5-14:12 (days and the Lord's ownership): {rp:14.5:0:6} introduces a second case (EXTRACTED). Set aside: 14:6 treats the day and the eating together in one verse, and 14:10 resumes both verbs of 14:3, so the two cases are one argument about judging (EXTRACTED). A second rival puts 14:13 with this row because its first clause concludes it; set aside because 14:13 is one sentence in both faces and its object clause governs 14:14-23 (INFERRED).",
    "Pauline paraenesis in diatribe style: the weak and the strong, judging", "argument_step", P9, "medium",
    "Devices: second-person singular challenges at 14:4 and 14:10; paired cases of food and days; citation at 14:11 kept whole (INFERRED). Witness pair at 14:12: RP reads {rp:14.12:0:4} and SBLGNT prints {sbl:14.12:0:2} with a critical sign and without the second particle; the inference stands in both (EXTRACTED). WEB paragraph starts at 14:5, 14:10 and 14:12 fall inside the row and are not used as seams (MEASURED from Rom_web_paras.txt). WEB ends 14:10 with a full stop where SBLGNT has a comma.")
# 8
row(((14, 13), (14, 23)),
    "Onset near: {rp:14.13:0:4} with the new object {rp:14.13:8:16} turns from judging to causing a fall (EXTRACTED). Onset far: the previous unit has reached its inference, {rp:14.12:0:4} (EXTRACTED). Seam grade B, on a hinge verse. The stumbling vocabulary of 14:13 returns in {rp:14.20:-3:}, and the command {rp:14.20:0:4} repeats the point of 14:15, so 14:13-23 is one argument stated twice (EXTRACTED for the words, INFERRED for the structure). Close near: the unit ends on the maxim {rp:14.23:-8:} (EXTRACTED). Close far: in RP and WEB the next verse changes form altogether, the dative ascription {rp:14.24:0:5} (EXTRACTED); SBLGNT as staged has no 14:24-26, so its text passes from 14:23 to 15:1 (EXTRACTED, verse_check.json). Seam grade A on the RP face (a doxology follows).",
    ["web:Rom.14.13-Rom.14.23 no stumbling block: food, peace and building up, faith",
     "{rp:14.13:0:4|WARRANT-onset:near} hinge command",
     "{rp:14.12:0:4|WARRANT-onset:far} inference closing the judging unit",
     "{rp:14.23:-8:|WARRANT-close:near} closing maxim on faith",
     "{rp:14.24:0:5|WARRANT-close:far} dative ascription opens the doxology",
     "{rp:14.19:0:6|WARRANT-rival:near} inference at the rival seam 14:19/14:20"],
    "Cut at 14:19/14:20, closing a first unit on the inference {rp:14.19:0:6}, which has the same opening as the close of 14:1-12 (EXTRACTED). Set aside: 14:20 goes straight on with the same subject, {rp:14.20:0:4}, and 14:20-21 repeat the stumbling vocabulary of 14:13, so the inference of 14:19 is a midpoint in a twice-stated argument and 14:22-23 would be left without an onset of their own (INFERRED).",
    "Pauline paraenesis: the strong must not cause the weak to stumble", "argument_step", P9, "medium",
    "Devices: hinge verse 14:13; personal conviction formula in 14:14; kingdom definition in 14:17; inference in 14:19; second-person singular in 14:15 and 14:20-22; closing maxim (INFERRED). WEB carries 14:16-14:17 as one sentence, inside the row. WEB paragraph start at 14:22 falls inside the row and is not used (MEASURED from Rom_web_paras.txt). In SBLGNT the row is followed directly by 15:1; the row's own close at 14:23 is the same in both texts apart from a critical sign on its last word (EXTRACTED).")
# 9
row(((14, 24), (14, 26)),
    "Onset near: the form changes from argument to ascription with a dative of the one praised, {rp:14.24:0:5} (EXTRACTED). Onset far: the argument has ended on the maxim {rp:14.23:-8:} (EXTRACTED). Seam grade A (doxology form). Close near: the ascription resumes in {rp:14.26:0:3} and ends on {rp:14.26:-7:} (EXTRACTED). Close far: {rp:15.1:0:5} returns to exhortation and names the strong (EXTRACTED). Seam grade A (the closing word of a doxology). Placement disclosure: WEB and RP both print this doxology at 14:24-26 (EXTRACTED, Rom_web.txt and Rom_rp.txt); the staged SBLGNT has neither 14:24-26 nor 16:25-27 (EXTRACTED, verse_check.json), so its wording of the doxology is UNAVAILABLE; the book strategy records a WEB footnote at the empty key 16:25 saying that the Textus Receptus places these verses at the end of the letter as 16:25-27 (REPORTED, book_strategy/Rom.md; I did not read the USFM footnote). Where the doxology belongs is a known transmission problem (INFERRED); no apparatus is staged and this row takes no position on it. The row follows the keys of the witness pair and stands where WEB and RP print it.",
    ["web:Rom.14.24-Rom.14.26 doxology to the only wise God",
     "{rp:14.24:0:5|WARRANT-onset:near} dative ascription",
     "{rp:14.23:-8:|WARRANT-onset:far} closing maxim of the argument",
     "{rp:14.26:-7:|WARRANT-close:near} glory formula and closing word",
     "{rp:15.1:0:5|WARRANT-close:far} exhortation resumes, the strong named"],
    "Attach the doxology to 14:13-14:23 as that unit's close, so that no three-verse row interrupts the argument which 15:1 resumes; or move it to the letter's end under the other numbering. Set aside: it is a complete doxology in form, one sentence from the dative of 14:24 to the closing word of 14:26, with no syntactic tie to 14:23 (EXTRACTED for the form, INFERRED for the absence of a tie); and the convention fixed in the book strategy is that rows use WEB keys and the doxology is its own row at 14:24-14:26 (REPORTED, book_strategy/Rom.md). Moving it would assign text to a key where neither staged face prints it.",
    "Doxology (ascription of glory) standing inside the weak-and-strong section in this witness pair", "doxology", P9, "high",
    "Devices: dative ascription; mystery kept silent and now made known; glory formula with closing word (INFERRED). One sentence across the three verses in RP and WEB; 14:24 and 14:25 end in a comma and a semicolon in WEB and are inside the row. Numbering zone: WEB 14:24-26 = RP 14:24-26; SBLGNT staged has no such keys and no 16:25-27; the other numbering 16:25-27 is known here only from the strategy's report of the WEB footnote (REPORTED). Confidence is high for the row's own edges and says nothing about the original position.")
# 10
row(((15, 1), (15, 6)),
    "Onset near: {rp:15.1:0:5} opens in the first-person plural and names the strong as a group for the first time (EXTRACTED). Onset far: in RP the doxology has just ended on {rp:14.26:-7:} (EXTRACTED); in SBLGNT, which lacks the doxology, 15:1 follows the maxim of 14:23 directly (EXTRACTED, verse_check.json), and on either face 15:1 begins a new sentence with a new verb of obligation. Seam grade A on the RP face, B on the SBLGNT face. The step runs: duty, Christ's example with the citation introduced by {rp:15.3:8:10}, the use of scripture, then prayer. Close near: the wish-prayer {rp:15.5:0:9} with its purpose clause {rp:15.6:0:6} ends the step in common praise (EXTRACTED for the words; the label wish-prayer is my reading, INFERRED). Close far: {rp:15.7:0:3} draws a fresh command and repeats the verb of 14:1 (EXTRACTED). Seam grade B.",
    ["web:Rom.15.1-Rom.15.6 the strong bear with the weak: Christ's example, scripture, prayer for one mind",
     "{rp:15.1:0:5|WARRANT-onset:near} first-person plural duty of the strong",
     "{rp:14.26:-7:|WARRANT-onset:far} doxology close in RP",
     "{rp:15.5:0:9|WARRANT-close:near} wish-prayer",
     "{rp:15.6:0:6|WARRANT-close:near} purpose clause ending the prayer",
     "{rp:15.7:0:3|WARRANT-close:far} new command resuming the verb of 14:1"],
    "Read 15:1-15:13 as one row, since both halves follow the same order (command, Christ, scripture, wish-prayer) and 15:7 begins with an inferential particle (EXTRACTED for the particle, INFERRED for the pattern). Set aside: the parallel order is itself the evidence for two panels, each closed by its own wish-prayer ({rp:15.5:0:9} and {rp:15.13:0:6}); the first panel addresses the strong about the weak, the second addresses all about Jew and Gentile and carries the citation chain (INFERRED).",
    "Pauline paraenesis: duty of the strong with Christ's example and a wish-prayer", "exhortation", P9, "medium",
    "Devices: first-person plural obligation; Christ's example with a psalm citation in 15:3; statement on the purpose of scripture in 15:4; wish-prayer in 15:5-6 (INFERRED). WEB carries 15:5-15:6 as one sentence, inside the row. SBLGNT has the two names at the end of 15:5 in critical signs (EXTRACTED).")
# 11
row(((15, 7), (15, 13)),
    "Onset near: {rp:15.7:0:3} is a new command, and its verb is the verb of {rp:14.1:0:6}, so the section's opening command returns widened to one another (EXTRACTED for the words, INFERRED for the ring). Onset far: the first panel has ended on its prayer, {rp:15.6:0:6} (EXTRACTED). Seam grade B. The ground follows from {rp:15.8:0:2}: Christ a servant of the circumcision, and the nations, {rp:15.9:0:3}, glorifying God. The citation chain 15:9-12 has four introductions, {rp:15.9:8:10}, {rp:15.10:0:3}, {rp:15.11:0:2} and {rp:15.12:0:4} (EXTRACTED), and is kept whole. Close near: the wish-prayer {rp:15.13:0:6} takes up the hope of the last citation, {rp:15.12:-4:}, and ends on {rp:15.13:-4:} (EXTRACTED). Close far: {rp:15.14:0:4} turns to the first-person singular, a vocative, and the letter itself (EXTRACTED). Seam grade A (a wish-prayer close, then vocative and change of subject); it is also the seam between parents P09 and P10.",
    ["web:Rom.15.7-Rom.15.13 receive one another: Christ, the circumcision and the nations; four citations; prayer of hope",
     "{rp:15.7:0:3|WARRANT-onset:near} command resuming the verb of 14:1",
     "{rp:15.6:0:6|WARRANT-onset:far} end of the first panel's prayer",
     "{rp:15.13:0:6|WARRANT-close:near} wish-prayer of hope",
     "{rp:15.12:-4:|WARRANT-close:near} hope word ending the citation chain",
     "{rp:15.14:0:4|WARRANT-close:far} first-person singular with vocative",
     "{rp:15.9:8:10} first citation formula of the chain 15:9-12"],
    "Set 15:13 apart as a one-verse benediction row closing the whole section 14:1-15:13, since it is a complete wish addressed to all (EXTRACTED for the form). Set aside: its hope word answers {rp:15.12:-4:} in the verse before, and it stands to 15:7-12 as {rp:15.5:0:9} stands to 15:1-4, the prayer that ends its own panel (INFERRED). A cut anywhere inside 15:9-12 is excluded because the four citations are one chain under linked introductions (EXTRACTED).",
    "Pauline paraenesis: mutual reception grounded in Christ, with a citation chain and wish-prayer", "scriptural_catena", P9, "high",
    "Devices: ring with 14:1 on the reception verb; fourfold citation chain 15:9-12 with the nations word in each citation (INFERRED from reading the four verses); wish-prayer on hope (INFERRED). WEB carries 15:8-15:9 as one sentence, inside the row. WEB paragraph starts at 15:10, 15:11, 15:12 and 15:13 are layout for the citations and are not seams (MEASURED from Rom_web_paras.txt). Witness pair at 15:7: SBLGNT has a critical sign on the pronoun and another before an article that RP lacks in the last phrase; the command is the same (EXTRACTED from Rom_sbl.txt by reading).")
# 12
row(((15, 14), (15, 21)),
    "Onset near: {rp:15.14:0:4} opens in the first-person singular with a vocative and speaks about the readers and then about the writing of the letter, {rp:15.15:0:4} (EXTRACTED). Onset far: the section on the weak and the strong has closed on the prayer ending {rp:15.13:-4:} (EXTRACTED). Seam grade A. From {rp:15.17:0:3} the writer accounts for his mission; RP punctuates 15:18-15:21 as one period, with raised dots at the ends of 15:19 and 15:20 (EXTRACTED for the punctuation, INFERRED for the period). Close near: that period ends on the citation introduced by {rp:15.21:0:3} and closing {rp:15.21:-5:} (EXTRACTED). Close far: {rp:15.22:0:3} turns from the mission principle to the hindered visit (EXTRACTED). Seam grade B, since 15:22 opens with an inferential particle.",
    ["web:Rom.15.14-Rom.15.21 why Paul wrote boldly: minister to the nations, from Jerusalem to Illyricum",
     "{rp:15.14:0:4|WARRANT-onset:near} first-person singular with vocative",
     "{rp:15.13:-4:|WARRANT-onset:far} end of the wish-prayer of hope",
     "{rp:15.21:-5:|WARRANT-close:near} end of the citation closing the period",
     "{rp:15.22:0:3|WARRANT-close:far} turn to the hindered visit",
     "{rp:15.21:0:3} citation formula"],
    "Keep 15:22 with this row as the consequence of the mission principle, cutting at 15:22/15:23 where the time word {rp:15.23:0:2} marks the present (EXTRACTED). Set aside: RP ends 15:22 with a raised dot and WEB with a comma, and the sentence runs on through 15:23 into 15:24, so a row ending at 15:22 would end mid-sentence on both faces (EXTRACTED). A second rival cuts at 15:16/15:17; set aside because {rp:15.17:0:3} draws the boast from the priestly service of 15:16 with an inferential particle (INFERRED).",
    "Letter-closing apostolic self-account: reason for writing and scope of mission", "argument_step", P10, "medium",
    "Devices: confidence formula with vocative; priestly vocabulary for the mission in 15:16; geographic sweep in 15:19; citation in 15:21 (INFERRED). WEB carries 15:15-15:16 and 15:18-15:20 as single sentences, all inside the row. Witness pair at 15:14: SBLGNT reads a different object in the last phrase, marked with a sign; at 15:21 the citation's first clause stands inside critical signs in SBLGNT, and the close of the verse is the same in both (EXTRACTED from Rom_sbl.txt by reading).")
# 13
row(((15, 22), (15, 29)),
    "Onset near: {rp:15.22:0:3} begins the account of the visit, hindered until now (EXTRACTED). Onset far: the mission period has ended on the citation closing {rp:15.21:-5:} (EXTRACTED). Seam grade B. The itinerary has three stages marked in the text: the present turn {rp:15.23:0:2} toward Rome and Spain, the Jerusalem journey {rp:15.25:0:5}, and the return to the plan in {rp:15.28:-6:} (EXTRACTED). Close near: the unit ends on the assured coming, {rp:15.29:8:14}, whose verb answers the coming hindered in 15:22 (EXTRACTED for the words, INFERRED for the ring). Close far: {rp:15.30:0:4} is the appeal formula with vocative, one of its three verse-initial instances in RP Romans (%(par)s; MEASURED). Seam grade A." % M,
    ["web:Rom.15.22-Rom.15.29 travel plan: Rome on the way to Spain, after Jerusalem with the collection",
     "{rp:15.22:0:3|WARRANT-onset:near} the hindered visit",
     "{rp:15.21:-5:|WARRANT-onset:far} end of the citation closing the mission period",
     "{rp:15.29:8:14|WARRANT-close:near} assured coming",
     "{rp:15.30:0:4|WARRANT-close:far} appeal formula with vocative",
     "{rp:15.25:0:5|WARRANT-rival:near} Jerusalem stage at the rival seam 15:24/15:25",
     "{sbl:15.29:-3:} SBLGNT shorter wording at the close, disclosed"],
    "Cut at 15:24/15:25, giving 15:22-15:24 (Rome and Spain) and 15:25-15:29 (Jerusalem and the collection): {rp:15.25:0:5} opens with the time word and a new destination (EXTRACTED). Set aside: 15:28 brings the Jerusalem errand back into the Spain plan with {rp:15.28:-6:}, and 15:29 ends on the coming to Rome, so Jerusalem is a stage inside one itinerary and a row 15:25-29 would close on the destination of the row before it (INFERRED).",
    "Letter-closing travel plan (apostolic visit talk)", "travel_plan", P10, "medium",
    "Devices: time word twice, at 15:23 and 15:25; debt vocabulary in 15:27; ring on the coming verb (INFERRED). WEB carries 15:22-15:24 as one sentence, inside the row. Witness pair at 15:29: RP reads {rp:15.29:8:14} and SBLGNT reads {sbl:15.29:-3:} with a critical sign, a shorter phrase; the close stands in both (EXTRACTED). SBLGNT also differs at sign sites in 15:23, 15:24, 15:27 and 15:28, none at a seam.")
# 14
row(((15, 30), (15, 33)),
    "Onset near: the appeal formula with vocative, {rp:15.30:0:4}, asks the readers to join in prayer (EXTRACTED). Onset far: the itinerary has ended on {rp:15.29:8:14} (EXTRACTED). Seam grade A. The request runs in purpose clauses to {rp:15.32:0:6} (EXTRACTED). Close near: the peace wish with its closing word, {rp:15.33:0:}, ends the unit (EXTRACTED). Close far: {rp:16.1:0:4} begins a commendation of a named person (EXTRACTED). Seam grade A (a wish ending on the closing word, then a new speech act).",
    ["web:Rom.15.30-Rom.15.33 request for prayer about Judea and Jerusalem; peace wish",
     "{rp:15.30:0:4|WARRANT-onset:near} appeal formula with vocative",
     "{rp:15.29:8:14|WARRANT-onset:far} assured coming closing the itinerary",
     "{rp:15.33:0:|WARRANT-close:near} peace wish with closing word",
     "{rp:16.1:0:4|WARRANT-close:far} commendation verb and name"],
    "Read 15:22-15:33 as one travel row, because the prayer concerns the same journey and 15:32 comes back to the visit, {rp:15.32:0:6} (EXTRACTED). Set aside: the appeal formula marks a new speech act, from telling plans to asking for prayer, and it is the same formula that opens units at 12:1 and 16:17 (MEASURED census: %(par)s); the peace wish then closes the request (INFERRED). Making 15:33 a row by itself is also set aside: it is one verse and it completes the prayer request as the wish-prayers of 15:5-6 and 15:13 complete their panels (INFERRED)." % M,
    "Letter-closing prayer request with peace wish", "exhortation", P10, "high",
    "Devices: appeal formula; three purpose clauses; peace wish with closing word (INFERRED). WEB carries 15:30-15:32 as one sentence, inside the row. Witness pair at 15:33: the closing word stands in SBLGNT too, {sbl:15.33:-1:} (EXTRACTED). SBLGNT has critical signs in 15:31 and 15:32, not at a seam.")
# 15
row(((16, 1), (16, 2)),
    "Onset near: {rp:16.1:0:4} is a commendation, a new speech act with a named third person as its object (EXTRACTED). Onset far: the prayer request has closed on {rp:15.33:0:} (EXTRACTED). Seam grade A. Close near: the request {rp:16.2:0:3} is grounded and the ground ends on {rp:16.2:-3:} (EXTRACTED). Close far: {rp:16.3:0:4} begins the chain of greeting commands; that verb form occurs %(asp_12)d times in 16:1-16:2 and %(asp_n)d times in 16:3-16:16 (MEASURED over Rom_rp.txt). Seam grade A." % M,
    ["web:Rom.16.1-Rom.16.2 commendation of Phoebe",
     "{rp:16.1:0:4|WARRANT-onset:near} commendation verb and name",
     "{rp:15.33:0:|WARRANT-onset:far} peace wish with closing word",
     "{rp:16.2:-3:|WARRANT-close:near} end of the ground clause",
     "{rp:16.3:0:4|WARRANT-close:far} first greeting command"],
    "Join the commendation to the greeting list as one row of named persons, 16:1-16:16. Set aside: the readers are asked to receive and assist someone arriving, which is a different act from greeting those already there; the greeting command is absent from 16:1-2 (MEASURED), and the commendation is a complete sentence with its own request and ground (EXTRACTED for the sentence, INFERRED for the form).",
    "Letter of commendation in brief, inside the letter closing", "commendation", P10, "high",
    "Devices: commendation verb; purpose clause with two requests; ground clause (INFERRED). WEB carries 16:1-16:2 as one sentence, the whole row. Witness pair: SBLGNT has an added particle under a sign in 16:1 and two word-order differences inside signs in 16:2, including the row's last phrase, where the same two words stand in the other order; the seam does not depend on them (EXTRACTED from Rom_sbl.txt by reading).")
# 16
row(((16, 3), (16, 16)),
    "Onset near: {rp:16.3:0:4} opens the chain; the greeting command occurs %(asp_n)d times in 16:3-16:16 and %(asp_rest)d times elsewhere in RP Romans (MEASURED over Rom_rp.txt). Onset far: the commendation has ended on {rp:16.2:-3:} (EXTRACTED). Seam grade A. Close near: the last command of the chain is general, {rp:16.16:0:5}, and the verse then changes the verb to the third person, {rp:16.16:5:} (EXTRACTED); the chain of commands and the first greeting from others end in the same verse. Close far: {rp:16.17:0:5} is the appeal formula with vocative and begins a warning (EXTRACTED). Seam grade A; 16:16/16:17 is one of the book's listed hard seams." % M,
    ["web:Rom.16.3-Rom.16.16 greetings to named persons and households; holy kiss; the assemblies greet",
     "{rp:16.3:0:4|WARRANT-onset:near} first greeting command",
     "{rp:16.2:-3:|WARRANT-onset:far} end of the commendation",
     "{rp:16.16:0:5|WARRANT-close:near} last, general greeting command",
     "{rp:16.16:5:|WARRANT-close:near} third-person greeting in the same verse",
     "{rp:16.17:0:5|WARRANT-close:far} appeal formula opening the warning"],
    "Close the list at 16:15 and let 16:16 open the greetings from others, to be read with 16:21-16:23, since {rp:16.16:5:} already has the third-person verb of {rp:16.21:0:3} (EXTRACTED). Set aside: 16:16 begins with the same command as every member of the chain, {rp:16.16:0:5}; the third-person clause is the second half of that verse and cannot be separated at verse grain; and the warning 16:17-20 stands between it and 16:21 in both witnesses (EXTRACTED). The link between 16:16 and 16:21-23 is recorded here and not cut (INFERRED).",
    "Letter-closing greeting list (second-person greeting commands)", "greeting_list", P10, "high",
    "Devices: anaphora of the greeting command; descriptive epithets and relative clauses on the persons greeted; holy kiss; greeting from all the assemblies (INFERRED). WEB carries 16:3-16:4 as one sentence, inside the row. Witness pair at 16:16: SBLGNT adds a word under a critical sign in the third-person clause (EXTRACTED). SBLGNT has further sign sites in 16:5-16:8, 16:11 and 16:14, none at a seam; at 16:5 it names a different province (EXTRACTED from Rom_sbl.txt by reading).")
# 17
row(((16, 17), (16, 20)),
    "Onset near: {rp:16.17:0:5} is the appeal formula with vocative, its third verse-initial instance in RP Romans (%(par)s; MEASURED), and it turns from greeting to warning (EXTRACTED). Onset far: the greeting chain has ended on {rp:16.16:5:} (EXTRACTED). Seam grade A. The warning gives its grounds in 16:18-19. Close near: a promise, {rp:16.20:0:8}, and a grace wish, {rp:16.20:14:}, end the unit (EXTRACTED). Close far: {rp:16.21:0:3} resumes greetings with a third-person verb and new subjects (EXTRACTED). Seam grade B: a grace wish is a closing form, but RP has a second one at 16:24, so the wish does not by that fact end the letter (EXTRACTED for both wishes, INFERRED for the weight)." % M,
    ["web:Rom.16.17-Rom.16.20 warning against those who cause divisions; God of peace; grace",
     "{rp:16.17:0:5|WARRANT-onset:near} appeal formula with vocative",
     "{rp:16.16:5:|WARRANT-onset:far} third-person greeting ending the chain",
     "{rp:16.20:0:8|WARRANT-close:near} promise of the God of peace",
     "{rp:16.20:14:|WARRANT-close:near} grace wish",
     "{rp:16.21:0:3|WARRANT-close:far} greetings resume in the third person",
     "{sbl:16.17:-3:} SBLGNT form of the last command in 16:17, disclosed"],
    "Give the grace wish, or the whole of 16:20, a row of its own as a benediction, leaving the warning as 16:17-16:19. Set aside: the wish is the second half of 16:20 and cannot be separated at verse grain, and the promise in the first half answers the warning (the deceivers of 16:18 and the adversary crushed under the readers' feet) and uses the peace title against those who make divisions (EXTRACTED for the words, INFERRED for the link). Promise and wish are read as the warning's own close.",
    "Letter-closing warning with promise and grace wish", "warning", P10, "medium",
    "Devices: appeal formula; description of the opponents; praise of the readers' obedience; promise and grace wish (INFERRED). Witness pair: at 16:17 SBLGNT prints {sbl:16.17:-3:} with a critical sign, a different form of the verb from RP {rp:16.17:-3:}; at 16:20 SBLGNT has a sign on the last name of the grace wish, which stands in both texts, {sbl:16.20:-3:} (EXTRACTED). The warning interrupts the greetings in both witnesses; this row makes no claim about why.")
# 18
row(((16, 21), (16, 23)),
    "Onset near: {rp:16.21:0:3} begins greetings sent by companions; each verse of the unit has the greeting verb with the readers as object, {rp:16.22:0:4} and {rp:16.23:0:3} (EXTRACTED). Onset far: the warning has ended on its grace wish, {rp:16.20:14:} (EXTRACTED). Seam grade B. Close near: the last greeter is named in {rp:16.23:-4:} (EXTRACTED). Close far: {rp:16.24:0:} is a grace wish with the closing word and no greeting verb (EXTRACTED). Seam grade B: the form changes from greeting to wish.",
    ["web:Rom.16.21-Rom.16.23 greetings from Timothy, Tertius, Gaius, Erastus and others",
     "{rp:16.21:0:3|WARRANT-onset:near} third-person greeting with new subject",
     "{rp:16.20:14:|WARRANT-onset:far} grace wish closing the warning",
     "{rp:16.23:-4:|WARRANT-close:near} last greeter named",
     "{rp:16.24:0:|WARRANT-close:far} grace wish with closing word",
     "{sbl:16.21:0:2} SBLGNT number of the opening verb, disclosed"],
    "Read 16:21-16:24 (with the empty key) as one closing row, greetings from companions rounded off by the grace wish. Set aside: the wish has no greeting verb and is a complete benediction with its own closing word, and its text is marked in SBLGNT with critical signs around the whole sentence, so its standing differs from that of the greetings; keeping it apart lets that be weighed separately (EXTRACTED for the signs, INFERRED for the choice). Joining these greetings to 16:3-16:16 is excluded by the change of person and by the warning between them (EXTRACTED).",
    "Letter-closing greetings from the sender's companions (third- and first-person greeting verbs)", "greeting_list", P10, "medium",
    "Devices: greeting verb in three persons and numbers across the unit; the scribe's own first-person greeting in 16:22 (INFERRED). Witness pair at 16:21: RP reads {rp:16.21:0:2} and SBLGNT prints {sbl:16.21:0:2} with a critical sign, a different number of the same verb; at 16:23 SBLGNT has the phrase about the whole assembly in another word order inside signs (EXTRACTED). The seam does not depend on either.")
# 19
row(((16, 24), (16, 25)),
    "Onset near: {rp:16.24:0:} is a grace wish with the closing word, with no connective and no greeting verb (EXTRACTED). Onset far: the companions' greetings have ended on {rp:16.23:-4:} (EXTRACTED). Seam grade B. Close near: the closing word {rp:16.24:-1:} is the last word of RP Romans, whose last verse key is 16:24 (MEASURED over Rom_rp.txt). Close far: nothing follows; the WEB key 16:25 exists with no text (EXTRACTED, Rom_web.txt) and neither RP nor the staged SBLGNT has a 16:25 (EXTRACTED, verse_check.json). This row holds that empty key because it is the last key of the book on the WEB face: 16:25 contributes no words to the row. The book strategy records that the WEB footnote at 16:25 says the Textus Receptus places 14:24-26 at the end of the letter as 16:25-27 (REPORTED, book_strategy/Rom.md); in this witness pair that doxology is the row Rom.14.24-Rom.14.26.",
    ["web:Rom.16.24 grace benediction with closing word; the following WEB key 16.25 is empty",
     "{rp:16.24:0:|WARRANT-onset:near} grace wish with closing word",
     "{rp:16.23:-4:|WARRANT-onset:far} last greeter named",
     "{rp:16.24:-1:|WARRANT-close:near} last word of RP Romans",
     "{rp:16.20:14:} the earlier grace wish, for comparison",
     "{sbl:16.24:0:} SBLGNT prints the sentence inside critical signs"],
    "Fold 16:24 into 16:21-16:23 so that the book's last row is a fuller unit and no row consists of one verse with text. Set aside: length is not a reason, the benediction is a distinct form closing the letter, and it differs in standing between the witnesses (SBLGNT prints it inside critical signs), which a merged row would hide (EXTRACTED for the signs, INFERRED for the choice). A second rival reads it as a doublet of the wish at 16:20; both stand in RP, {rp:16.20:14:} and {rp:16.24:0:}, with different endings, and the row reports both without choosing (EXTRACTED).",
    "Letter-closing grace benediction; last row of the book, holding the empty WEB key 16:25", "benediction", P10, "medium",
    "Devices: grace wish with closing word (INFERRED). Witness pair: RP reads {rp:16.24:0:} as plain text; SBLGNT prints {sbl:16.24:0:} with the sentence inside critical signs and a further sign on the closing word (EXTRACTED). Numbering zone: the WEB key 16:25 is empty and is inside this row; RP and SBLGNT as staged end at 16:24; the doxology which another numbering places at 16:25-27 is at 14:24-26 in WEB and RP and is absent from the staged SBLGNT, so its SBLGNT wording is UNAVAILABLE. The row's last WEB verse with text, 16:24, ends in a full stop, so the row does not end mid-sentence.")

out = []
for i, r in enumerate(ROWS, 1):
    (a, b) = r["span"]
    sg = signs(a, b)
    notes = expand(r["notes"]) + (" SBLGNT critical-sign verses inside the span (MEASURED over Rom_sbl.txt): " + ", ".join(sg) + "." if sg else " No SBLGNT critical-sign verse inside the span (MEASURED over Rom_sbl.txt).")
    if a == (14, 24):
        notes = expand(r["notes"]) + " SBLGNT critical-sign verses inside the span: none can be listed, the staged SBLGNT has no text for these keys (UNAVAILABLE)."
    out.append({
        "decision_id": f"W4-{i}", "book": "Rom", "model_id": "M8_fable", "writer_part": "W4",
        "span": f"Rom.{a[0]}.{a[1]}-Rom.{b[0]}.{b[1]}",
        "boundary_rationale": expand(r["rat"]),
        "boundary_evidence_refs": [expand(x) for x in r["refs"]],
        "strongest_rejected_alternative": expand(r["rej"]),
        "literature_type_guess": r["lit"], "unit_type": r["ut"], "parent_collection": r["pc"],
        "confidence": r["conf"], "device_notes": notes,
        "wj_or_red_letter_considered": False, "frontier_flag_considered": False,
        "non_authorizing": True, "language": "G", "continuation": False})

# refuse to write unless every slice collates against its verse (re-read from disk)
W2 = {w: load(w) for w in ("rp", "sbl")}
for tok, q in QUOTES:
    w, ref = tok.split(":"); _, c, v = ref.split(".")
    assert q in W2[w][(int(c), int(v))], (tok, q)
if "--show" in sys.argv:
    seen = set()
    for tok, q in QUOTES:
        if (tok, q) not in seen: seen.add((tok, q)); print(tok, "|", q)
dest = D / "writer"; dest.mkdir(exist_ok=True)
(dest / "W4.jsonl").write_text("".join(json.dumps(o, ensure_ascii=False) + "\n" for o in out), encoding="utf-8")
print("rows", len(out), "slices", len(QUOTES), "distinct", len(set(QUOTES)), M)
