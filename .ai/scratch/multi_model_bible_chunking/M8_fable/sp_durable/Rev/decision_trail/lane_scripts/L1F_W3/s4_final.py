# L1F W3 lane script 4: saves each row's record (items.jsonl + cursor.json), then builds the deliverable.
# Every Greek string is sliced from the witness files or from the rows' own text and re-collated before writing.
import hashlib, importlib.util, json, re, sys, unicodedata

SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
OUT = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_L1F_W3"
WORK = OUT + "\\work"
BK = SP + "\\Rev"
ATT, EXE = "rev_review_l1f_w3_a1", "rev_review_l1f_w3_a1#e1"

spec = importlib.util.spec_from_file_location("rev_lib", BK + r"\tools\rev_lib.py")
rev_lib = importlib.util.module_from_spec(spec)
sys.modules["rev_lib"] = rev_lib
spec.loader.exec_module(rev_lib)
_skel = getattr(rev_lib, "skeleton", None) or sys.modules["greek_lib"].skeleton
def skel(s):
    return _skel(s).strip()

def sha(p):
    return hashlib.sha256(open(p, "rb").read()).hexdigest()
def read_tsv(p):
    d = {}
    for line in open(p, encoding="utf-8", newline="").read().split("\n"):
        if line:
            ref, text = line.split("\t", 1)
            m = re.match(r"Rev\.(\d+)\.(\d+)$", ref)
            d[(int(m[1]), int(m[2]))] = text
    return d
W = {"rp": read_tsv(BK + r"\Rev_rp.txt"), "sbl": read_tsv(BK + r"\Rev_sbl.txt")}
ROWS_SHA = sha(BK + r"\writer_landed\W3\W3_rows.jsonl")
assert ROWS_SHA == "026d5f8865e28e02c89b8eddc38308326c2cc8df827d373447a05a98fd77ad32"
assert sha(WORK + r"\W3_rows.jsonl") == ROWS_SHA
rows = {}
for l in open(WORK + r"\W3_rows.jsonl", encoding="utf-8").read().split("\n"):
    if l.strip():
        r = json.loads(l)
        rows[r["decision_id"]] = r
IDS = ["W3-001", "W3-002", "W3-003", "W3-004"]
assert list(rows) == IDS

TRAIL = " .,;\u00b7\u0387\u037e"
def toks(face, c, v):
    line = W[face][(c, v)]
    return line, [(m.start(), m.end(), m.group(0)) for m in re.finditer(r"\S+", line)]
def tok_slice(face, c, v, i, j):
    line, t = toks(face, c, v)
    if i < 0:
        i += len(t)
    if j <= 0:
        j += len(t)
    s = line[t[i][0]:t[j - 1][1]].rstrip(TRAIL)
    assert s and s in line
    return s

# ---- Greek-run scanner and collation (same scanner as s2_checks.py)
def is_gl(ch):
    o = ord(ch)
    return (0x370 <= o <= 0x3FF or 0x1F00 <= o <= 0x1FFF) and unicodedata.category(ch)[0] == "L"
def is_sig(ch):
    return 0x2E00 <= ord(ch) <= 0x2E05
def is_comb(ch):
    return unicodedata.category(ch)[0] == "M"
INNER = set(" ,.;\u00b7\u0387\u037e\u2019\u02bc\u1fbd\u1fbf'")
def greek_runs(s):
    runs, i, n = [], 0, len(s)
    while i < n:
        if is_gl(s[i]) or is_sig(s[i]):
            j = last = i
            while j < n and (is_gl(s[j]) or is_sig(s[j]) or is_comb(s[j]) or s[j] in INNER):
                if is_gl(s[j]) or is_comb(s[j]) or s[j] in "\u1fbd\u1fbf":
                    last = j
                j += 1
            runs.append((i, last + 1, s[i:last + 1]))
            i = last + 1
        else:
            i += 1
    return runs
REFTOK = re.compile(r"\s*\((rp|sbl):Rev\.(\d+)\.(\d+)\)")
def collate(obj):
    n = bad = 0
    def walk(x):
        nonlocal n, bad
        if isinstance(x, str):
            for (a, b, q) in greek_runs(x):
                n += 1
                m = REFTOK.match(x, b)
                if not m or q not in W[m[1]].get((int(m[2]), int(m[3])), ""):
                    bad += 1
                    print("COLLATION FAIL:", repr(q), "| after:", repr(x[b:b + 30]))
        elif isinstance(x, list):
            for y in x:
                walk(y)
        elif isinstance(x, dict):
            for y in x.values():
                walk(y)
    walk(obj)
    return n, bad

# ---- slices from the witnesses
rp41tail = tok_slice("rp", 4, 1, -5, 0)
sbl41tail = tok_slice("sbl", 4, 1, -5, 0)
sbl42head = tok_slice("sbl", 4, 2, 0, 2)
rp49head = tok_slice("rp", 4, 9, 0, 6)
rp410head = tok_slice("rp", 4, 10, 0, 1)
leg410 = tok_slice("rp", 4, 10, -1, 0)
rp58head = tok_slice("rp", 5, 8, 0, 5)
epeson58 = tok_slice("rp", 5, 8, 13, 14)
l41, t41 = toks("rp", 4, 1)
s41, u41 = toks("sbl", 4, 1)
assert t41[-1][2].endswith(".") and t41[-3][2][-1] not in TRAIL and len(t41) == 33
assert u41[-3][2].endswith(".") and s41[-1] not in TRAIL and is_gl(s41[-1])
assert [skel(x[2]) for x in t41[-5:]] == [skel(x[2]) for x in u41[-5:]]
l410, t410 = toks("rp", 4, 10)
assert len(t410) == 29 and skel(leg410).startswith("\u03bb\u03b5\u03b3\u03bf\u03bd\u03c4")
assert not any(skel(x[2]).startswith(("\u03bb\u03b5\u03b3\u03bf\u03bd\u03c4", "\u03bb\u03b5\u03b3\u03bf\u03c5\u03c3")) or skel(x[2]) == "\u03bb\u03b5\u03b3\u03c9\u03bd" for x in toks("rp", 4, 9)[1])
l56, t56 = toks("rp", 5, 6)
k = [i for i, x in enumerate(t56) if skel(x[2]) == "\u03b1\u03c1\u03bd\u03b9\u03bf\u03bd"][0]
arnion = tok_slice("rp", 5, 6, k, k + 1)

# ---- the extract's parses (labels carried at the layer's own tier)
ex = {}
with open(BK + r"\review\extracts\W3_word_study.v1.jsonl", encoding="utf-8") as f:
    for n, line in enumerate(f, 1):
        if n > 1 and line.strip():
            o = json.loads(line)
            if "ref" in o:
                ex[o["id"]] = (n, o)
def parse_line(xid, c, v, i):
    n, o = ex[xid]
    tok = tok_slice("rp", c, v, i, i + 1)
    assert o["token"].rstrip(TRAIL) == tok and o["witness"] == "rp" and o["index"] == i
    pc, pd = o["parse_code"], o["parse_decoded"]
    return "line %d, id %s, %s (rp:Rev.%d.%d), parse_code %s (%s, %s), decoded '%s' (%s, %s)" % (
        n, xid, tok, c, v, pc["value"], pc["tier"], pc["src"], pd.get("summary"), pd["tier"], pd["src"])
parses = "; ".join([parse_line("rp:Rev.4.9:2", 4, 9, 2), parse_line("rp:Rev.4.10:0", 4, 10, 0), parse_line("rp:Rev.4.10:12", 4, 10, 12), parse_line("rp:Rev.4.10:21", 4, 10, 21)])
assert "V-2AAS-3P" in parses and "V-FNI-3P" in parses and parses.count("V-FAI-3P") == 2

# ---- inventory, plan and strategy facts
inv = json.load(open(BK + r"\rev_device_inventory.json", encoding="utf-8"))
csc = inv["citation_sweep_constants"]
fam49 = sorted(k[:-6] for k, v in csc.items() if k.endswith("_PAIRS") and not k.endswith("_SBL_ONLY_PAIRS") and [4, 9] in v)
assert fam49 == ["DOXOLOGY"] and csc["family_role"]["DOXOLOGY"] == "closing_candidate"
assert inv["formulae"]["eis_tous_aionas_ton_aionon"]["positions_rp"]["Rev.4.9"] == ["internal"]
onset_fams = sorted(f for f, r in csc["family_role"].items() if r == "onset_candidate")
assert not any([4, 9] in csc.get(f + "_PAIRS", []) for f in onset_fams)
plan = json.load(open(BK + r"\strategy_plan_Rev.json", encoding="utf-8"))
vw = plan["cal_no_onset"]["verses_web"]
assert "4:9" not in vw and all(x in vw for x in ("4:1", "5:1", "5:2", "5:6", "5:11")) and "5:14" not in vw
slines = open(BK + r"\book_strategy_Rev.md", encoding="utf-8").read().split("\n")
def sent(start, end):
    for i, l in enumerate(slines, 1):
        a = l.find(start)
        if a >= 0:
            e = l.find(end, a)
            assert e >= 0, start
            return i, l[a:e + len(end)]
    raise AssertionError(start)
n6h, S6h = sent("A hymn is a row of its own only when", "the row of the scene it answers.")
n23, S2r3 = sent("A hymn stays in the row of the scene it answers", "speech-introduction verse.")
n81, S8r1 = sent("A row never straddles a parent seam.", "A row never straddles a parent seam.")
n89, S8r9 = sent("WEB paragraphing, chapter and verse numbers", "are never evidence.")
n814, S8r14 = sent("Length and balance are never reasons.", "Length and balance are never reasons.")
n6g, S6g = sent("A row is a literary unit and never a verse count", "license nothing.")
n85, S8r5 = sent("In your own voice, name figures by the text", "period or doctrine.")
n86, S8r6 = sent("Where two endings remain possible", "name the signal for each.")
strad = [i for i, l in enumerate(slines, 1) if "straddl" in l]
head = {l.split(" ")[1]: i for i, l in enumerate(slines, 1) if l.startswith("## \u00a7")}
assert strad == [7, 276, 293] and head["\u00a75"] == 151 and head["\u00a76"] == 206 and (n6h, n23, n81) == (229, 87, 276)
assert not any(not all(ord(ch) < 0x370 or ord(ch) > 0x1FFF for ch in s) for s in (S6h, S2r3, S8r1, S8r9, S8r14, S6g, S8r5, S8r6))

# ---- slices from the rows and the corrections
def cut(text, a, b, keep):
    i, j = text.find(a), text.find(b)
    assert text.count(a) == 1 and text.count(b) == 1 and 0 <= i < j
    return text[i:j + len(keep)]
r1, r2, r3, r4 = (rows[x] for x in IDS)
old1 = cut(r1["device_notes"], "end with the verse, where a narrative verb in the first person follows,", "(rp:Rev.4.2) (INFERRED). The creatures speak after", "(rp:Rev.4.2) (INFERRED).")
g42 = greek_runs(old1)[0][2]
new1 = ("end with the verse as RP prints it, where a narrative verb in the first person follows, " + g42 + " (rp:Rev.4.2) (INFERRED). "
        "SBLGNT prints a full stop before the last two words of 4:1 (EXTRACTED) from Rev_sbl.txt. It prints no stop after them at the end of the verse (EXTRACTED) from Rev_sbl.txt. "
        "On that pointing the speech ends two words sooner; the first-person verb of 4:2 shows only that the speech has ended by then, so under \u00a78 rule 6 both endings stay open (INFERRED).")
old2 = cut(r2["boundary_rationale"], "Under \u00a76 of book_strategy_Rev.md a hymn with its introduction may stand as a row when a narrative verb closes the scene after it, as", "(rp:Rev.5.1) does (EXTRACTED). Confidence is", "(rp:Rev.5.1) does (EXTRACTED).")
g51 = greek_runs(old2)[0][2]
new2 = ("\u00a76 of book_strategy_Rev.md makes a hymn a row of its own only when its introduction verse opens it and a narrative verb closes the scene after it, and otherwise keeps it in the row of the scene it answers (EXTRACTED). "
        + g51 + " (rp:Rev.5.1) meets the second condition, and the first is met only if the sentence of 4:9-4:10 counts as the introduction, since the legein form stands in 4:10 (INFERRED).")
old3 = cut(r2["strongest_rejected_alternative"], "lets a hymn with its introduction stand as a row when a narrative verb closes the scene after it, as", "(rp:Rev.5.1) does (EXTRACTED). A rival opening at 4:10", "(rp:Rev.5.1) does (EXTRACTED).")
new3 = ("makes a hymn a row of its own only when its introduction verse opens it and a narrative verb closes the scene after it, and otherwise keeps it in the row of the scene it answers (EXTRACTED). "
        + greek_runs(old3)[0][2] + " (rp:Rev.5.1) meets the second condition, and the first is met only if the sentence of 4:9-4:10 counts as the introduction (INFERRED).")
old5 = "under book_strategy_Rev.md \u00a75 (EXTRACTED)"
new5 = "under book_strategy_Rev.md \u00a78 rule 1 (EXTRACTED)"
sra2 = r2["strongest_rejected_alternative"]
q5 = sra2[sra2.find("A rival joining 4:9-4:11 to 5:1"):]
assert sra2.count("A rival joining 4:9-4:11 to 5:1") == 1 and q5.endswith(old5 + ".")
old6 = " Such a row would hold the whole of chapter 4, which cap_sweep.py treats as a whole-chapter fallback unit capped below medium (EXTRACTED), so it would claim no more than this row (INFERRED)."
old7 = old6.replace("chapter 4", "chapter 5")
old8 = "since the Lamb speaks no words in 5:6-5:10"
new8 = "since the speakers the text names are the angel of 5:2, an elder at 5:5 and the singers of 5:9"
wj3 = re.search(r"Words-of-Jesus layer:[^.]*\.", r3["device_notes"]).group(0)
assert old8 in wj3 and "since the speakers named are the creatures and the elders" in r2["device_notes"]
sra3 = r3["strongest_rejected_alternative"]
q4 = cut(sra3, "A third rival,", "(rp:Rev.5.7), and that seam would part", "(rp:Rev.5.7)")
assert "takes up the act of 4:8 (INFERRED)" in r2["boundary_rationale"] and "rests on speech signals and on no device" in r2["boundary_rationale"]
for rid, f, o in (("W3-001", "device_notes", old1), ("W3-002", "boundary_rationale", old2), ("W3-002", "strongest_rejected_alternative", old3), ("W3-002", "strongest_rejected_alternative", old5),
                  ("W3-001", "strongest_rejected_alternative", old6), ("W3-004", "strongest_rejected_alternative", old7), ("W3-003", "device_notes", old8)):
    assert rows[rid][f].count(o) == 1, (rid, f)
assert sra2.find(old3) + len(old3) < sra2.find(old5)

S6cite = "book_strategy_Rev.md line %d (\u00a76, Granularity): '%s'" % (n6h, S6h)
F = []
F.append({"id": "L1F-W3-001", "row_id": "W3-001", "field": "device_notes", "kind": "CONCERN", "tier": "row", "evidence": [
    "Rev_rp.txt Rev.4.1: the last five of the verse's 33 words are " + rp41tail + " (rp:Rev.4.1), followed only by the verse's final full stop; no stop stands inside them (MEASURED by s4_final.py on the verse line).",
    "Rev_sbl.txt Rev.4.1: the last five words are " + sbl41tail + " (sbl:Rev.4.1), with a full stop after the third of them and no stop at the end of the verse; Rev_sbl.txt Rev.4.2 then opens " + sbl42head + " (sbl:Rev.4.2) (MEASURED by s4_final.py on the two verse lines; after the skeleton the five words are the same in both witnesses).",
    "W3-001 device_notes says of the voice of 4:1 that its words 'end with the verse' (INFERRED) and quotes the speech only as far as the third of those five words. The row's disclosure at 4:1 names the participle of the door only, and at 4:2 the missing conjunction and the sign; SBLGNT's pointing of the last two words of 4:1 is not disclosed.",
    "book_strategy_Rev.md line %d (\u00a78 rule 6): '%s' The row names one ending where the two editions point two. No seam is touched: both verses lie inside W3-001, and SBLGNT's pointing binds 4:2 to 4:1, as the row's rejection of a one-verse row at 4:1 does." % (n86, S8r6)],
    "exact_correction": {"field": "device_notes", "old": old1, "new": new1}})
F.append({"id": "L1F-W3-002", "row_id": "W3-002", "field": "boundary_rationale", "kind": "DEFECT", "tier": "tier", "evidence": [
    S6cite,
    "W3-002 boundary_rationale: '" + old2 + "' The tier word EXTRACTED stands on a restatement that turns 'only when its introduction verse opens it and a narrative verb closes the scene after it' into 'may stand as a row when a narrative verb closes the scene after it' and leaves out the default clause that follows the semicolon.",
    "The condition left out is the one the row's own measurement bears on: the sentence before it says that 4:9, the row's opening verse, lacks a speech-introducing legein form while 4:10 has one (MEASURED, in the row). Re-measured by s2_checks.py on Rev_rp.txt through rev_lib's skeleton: tokens of the \u00a72 legein pattern in Rev.4.9: 0; in Rev.4.10: 1, the last of its 29 tokens, " + leg410 + " (rp:Rev.4.10)."],
    "exact_correction": {"field": "boundary_rationale", "old": old2, "new": new2}})
F.append({"id": "L1F-W3-003", "row_id": "W3-002", "field": "strongest_rejected_alternative", "kind": "DEFECT", "tier": "tier", "evidence": [
    S6cite,
    "W3-002 strongest_rejected_alternative: '\u00a76 of book_strategy_Rev.md " + old3 + "' The same restatement as in boundary_rationale (L1F-W3-002), again tiered EXTRACTED, and here given as a reason against the one-row rival, which is the shape the default clause of \u00a76 points to when its first condition is not met."],
    "exact_correction": {"field": "strongest_rejected_alternative", "old": old3, "new": new3}})
F.append({"id": "L1F-W3-004", "row_id": "W3-002", "field": "span", "kind": "CONCERN", "tier": "row", "evidence": [
    "Rev_rp.txt Rev.4.9 opens " + rp49head + " (rp:Rev.4.9): a temporal clause at the head of the verse, whose main verb stands at the head of Rev.4.10, " + rp410head + " (rp:Rev.4.10). W3-002 itself records that the clause 'takes up the act of 4:8' (INFERRED, in the row), and the elders were named at 4:4, as W3-001 quotes them from rp:Rev.4.4: no new place and no new participant stands at 4:8/4:9.",
    "rev_device_inventory.json citation_sweep_constants: the only family pair at 4:9 is DOXOLOGY (family_role closing_candidate; member eis_tous_aionas_ton_aionon, positions_rp internal); none of the %d families with the role onset_candidate has a pair at 4:9; strategy_plan_Rev.json cal_no_onset.verses_web does not hold 4:9 (MEASURED by s2_checks.py and s4_final.py)." % len(onset_fams),
    S6cite + " and line %d (\u00a72 ruling 3): '%s' In the sense of convention C2 the introduction verse of the hymn of 4:11 is 4:10, which holds the one legein-pattern token as its last word, and W3-002 itself rejects a row opening at 4:10 because 4:9 and 4:10 are one sentence. A hymn row that opens at its introduction verse cannot be cut here, and the default of \u00a76 is the row of the scene the hymn answers: P11 as one row, 4:1-4:11, the rival both rows reject. The row is typed throne_scene, so C2 does not test it." % (n23, S2r3),
    "The same form is treated the other way inside the part. Rev_rp.txt Rev.5.8 opens " + rp58head + " (rp:Rev.5.8), a temporal clause at the head of the verse that leads to a prostration, " + epeson58 + " (rp:Rev.5.8), and to a song. W3-003 rejects a seam there: '" + q4 + "'. At 4:9 the same take-up is recorded as counter-evidence and the seam is kept.",
    "W3_word_study.v1.jsonl (the part's extract; each label carried at the layer's own tier and source): " + parses + ". The main verbs of 4:10 are labelled futures after a clause of the whenever kind; whether the 'narrative verb with a new subject' of \u00a78 rule 6 covers them is not settled by the rule's words (INFERRED, this lane).",
    "W3-002 states its own limit: confidence medium_low and an onset that 'rests on speech signals and on no device'. The signals of \u00a78 rule 6 show where the speech of 4:8 ends; the rule is one of speech extent, and the row gives no other signal for a row seam at that point."],
    "exact_correction": None,
    "no_correction_reason": "The remedy is not a replacement of text. Either W3-001 and W3-002 are merged into one row for 4:1-4:11, which needs new prose and, the span then being the whole of chapter 4 on the WEB face, the whole-chapter disclosure that TOOLKIT.md's cap_sweep row describes; or the BOSS rules that the two-verse sentence of 4:9-4:10 counts as the hymn's introduction under \u00a76, and the row stands with the wording of L1F-W3-002 and L1F-W3-003. The choice is the BOSS's."})
F.append({"id": "L1F-W3-005", "row_id": "W3-002", "field": "strongest_rejected_alternative", "kind": "DEFECT", "tier": "wording", "evidence": [
    "W3-002 strongest_rejected_alternative: '" + q5 + "'",
    "book_strategy_Rev.md: the stem 'straddl' stands on three lines, 7 (\u00a71), 276 (\u00a78 rule 1: '" + S8r1 + "') and 293 (\u00a79); none lies in \u00a75, lines 151 to 205 (Grep on the exact file path; line scan by s4_final.py). The rule the row cites is in the file, in another section."],
    "exact_correction": {"field": "strongest_rejected_alternative", "old": old5, "new": new5}})
def capf(fid, rid, old, chap, parent, bounds, dec, lines_):
    return {"id": fid, "row_id": rid, "field": "strongest_rejected_alternative", "kind": "CONCERN", "tier": "wording", "evidence": [
        rid + " strongest_rejected_alternative, in its reasons against the one-row rival: '" + old.strip() + "'",
        "book_strategy_Rev.md line %d (\u00a78 rule 9): '%s' Line %d (\u00a78 rule 14): '%s' Line %d (\u00a76): '%s' A validator's cap on a span that equals a WEB chapter is a fact about a tool and a chapter number, not a signal of the text, and it stands among the row's reasons against a rival." % (n89, S8r9, n814, S8r14, n6g, S6g),
        "run_validator_suite.py on the private copy, member register (triage, flags only): a flag of class launch_assignment_staged_actor, match 'cap_sweep', decision %s, field strongest_rejected_alternative (lines %s of the report the suite wrote beside the copy)." % (dec, lines_),
        "The rival is the parent unit %s, whose bounds \u00a75 of book_strategy_Rev.md argues from %s, not from chapter %d." % (parent, bounds, chap)],
        "exact_correction": {"field": "strongest_rejected_alternative", "old": old, "new": ""}}
F.append(capf("L1F-W3-006", "W3-001", old6, 4, "P11 (4:1-4:11)", "HEARING at 3:22, VISION_META_TAUTA at 4:1 and HYMN_AXIOS at 4:11", "W3-1", "451-456"))
F.append(capf("L1F-W3-007", "W3-004", old7, 5, "P12 (5:1-5:14)", "HYMN_AXIOS at 4:11, VISION at 5:1 and AMEN with the prostration at 5:14", "W3-4", "2787-2792"))
F.append({"id": "L1F-W3-008", "row_id": "W3-003", "field": "device_notes", "kind": "CONCERN", "tier": "wording", "evidence": [
    "W3-003 device_notes: '" + wj3 + "' The reason makes the Lamb's silence decide whether words of Jesus stand in the row, which carries, in the row's own voice and at the tier INFERRED, an identification of the figure the text names " + arnion + " (rp:Rev.5.6).",
    "book_strategy_Rev.md line %d (\u00a78 rule 5): '%s'" % (n85, S8r5),
    "Rev_rp.txt 4:1-5:14: skeleton tokens beginning with the stem of the name Jesus: 0; with the stem of the title Christ: 0 (MEASURED by s3_probe.py through rev_lib's skeleton).",
    "The other three rows word the same sentence without the tie: W3-002 'since the speakers named are the creatures and the elders'; W3-001 rests on the words the text gives the voice of 4:1; W3-004 gives no reason."],
    "exact_correction": {"field": "device_notes", "old": old8, "new": new8}})

STEPS = ["1 the seam from both sides (OW-3)", "2 devices", "3 hymns, speech extent and speakers", "4 series, transitions and proclamations",
         "5 parents, typing and confidence", "6 narrated order, reception and allusions", "7 quotations and tiers"]
CH = {
 "W3-001": [
  "Onset 3:22/4:1: far side HEARING at 3:22 (closing_candidate), near side VISION_META_TAUTA with VISION at the head of 4:1 (inventory position sentence_start); 4:1 is in cal_no_onset.verses_web; the row gives the counter-signal too, the voice of 4:1 as one heard at 1:10 (REPORTED from \u00a75). Close 4:8/4:9: both sides are given with the row's own counter-evidence (no onset family at 4:9; the clause of 4:9 takes up 4:8); that seam is L1F-W3-004.",
  "Inventory pairs in 4:1-4:8: VISION and VISION_META_TAUTA at 4:1, KAI_IDOU at 4:1 and 4:2, EN_PNEUMATI at 4:2, THEOPHANY_CATALOGUE at 4:5, TRISAGION, PANTOKRATOR_TITLE and DIVINE_TITLE_HO_ON at 4:8; the row names each and no other, and HEARING at 3:22 on the far side. The control key deixo_soi also hits 4:1; the row quotes those words as speech and claims no device for them.",
  "The hymn of 4:8 stays in the row of its scene with its form (legein-pattern token 23 of 40 in 4:8), as \u00a72 ruling 3 asks; its end signals are named (a new subject at 4:10 and a response by another group). The speech of 4:1 opens at legein-pattern token 22 of 33; the row ends it with the verse, which holds for RP as printed and not for SBLGNT's pointing: L1F-W3-001. No verse of 4:1-4:8 lies in a speaker span of \u00a78 rule 7, so C3 reaches this row not at all.",
  "No SEAL, TRUMPET, BOWL or LETTER_OPENING pair stands in 4:1-4:8; the row holds no register member and makes no series claim, so C4 and C14 do not reach it.",
  "Span 4:1-4:8 lies inside P11 (4:1-4:11) and crosses no parent seam; unit_type throne_scene is in the \u00a76 list and P11 is one of its named parents; 8 verses; confidence medium_low stands on an A-graded parent seam at 3:22/4:1 and a close at 4:8/4:9 with no device, and is not above that evidence; no C-graded seam, so C12 is not engaged.",
  "Lexicon sweep of the prose fields at 4:1-4:8: no event-order word, no school name, no book name and no allusion; 'returns' (1:10 and 4:1) is the word of \u00a75 carried as REPORTED; the words-of-Jesus sentence names the speaker of 4:1 by the text's words only.",
  "41 Greek runs, each an exact word-bounded substring of the verse it cites (4:1 to 4:10 and 3:22, rp or sbl), and 1 WEB quotation exact at 4:1; both counts equal the row's own; the two attribution lines stand verbatim at the head of device_notes; all 36 sentences of the three prose fields carry a tier word. The cap_sweep sentence of the rejected alternative is L1F-W3-006."],
 "W3-002": [
  "Onset 4:8/4:9: near side a temporal clause at the head of 4:9 and no family (the one pair at 4:9 is DOXOLOGY, a closing family whose member stands inside the verse and not at its head, so limit (c) of the device-onset rule is not touched); far side the end of the speech of 4:8. The row records its own counter-evidence; see L1F-W3-004. Close 4:11/5:1: HYMN_AXIOS at the head of 4:11 and VISION at the head of 5:1 (sentence_start); both sides are given, with the continuing seated figure quoted from 5:1.",
  "Inventory pairs in 4:9-4:11: DOXOLOGY at 4:9 and 4:10 (member eis_tous_aionas_ton_aionon, which \u00a72 reads as a duration phrase) and HYMN_AXIOS at 4:11; the row names each and misdescribes none; VISION at 5:1 on the far side is named.",
  "The elders' speech: legein-pattern token 28 of 29 in 4:10 and none in 4:9; the hymn runs from the head of 4:11 to the verse's last words, and its end signal is named (the first-person narrative verb at 5:1). The row cites the hymn-row licence of \u00a76 in half, twice: L1F-W3-002 and L1F-W3-003.",
  "No register member stands in 4:9-4:11 and the row makes no series claim.",
  "Span 4:9-4:11 lies inside P11 and ends at the parent seam 4:11/5:1 (graded B) without crossing it; the no-straddle rule is cited to \u00a75 and stands in \u00a78 rule 1: L1F-W3-005. unit_type throne_scene is in the list; the row says it is not typed hymn because 4:9 lacks the form, so C2 tests no row. 3 verses. Confidence medium_low is not above the evidence.",
  "No event-order word, school name, book name or allusion in the prose of 4:9-4:11; the words-of-Jesus sentence names only the creatures and the elders.",
  "34 Greek runs exact and word-bounded in the verses cited (4:8 to 5:1) and no WEB quotation; both counts equal the row's own; attribution lines verbatim; all 33 sentences of the three prose fields carry a tier word; two of the EXTRACTED sentences misstate \u00a76 (L1F-W3-002, L1F-W3-003)."],
 "W3-003": [
  "Onset 4:11/5:1: VISION at the head of 5:1 (sentence_start), 5:1 in verses_web; far side the hymn of 4:11; the counter-evidence, the same seated figure, is quoted from 5:1 and one scene or two is left to Fable. Close 5:10/5:11: the song's last words end 5:10 in RP; VISION with AUDITION at 5:11 and new participants; the counter-evidence is given (the place continues at 5:11; the over-split warning of \u00a76).",
  "Inventory pairs in 5:1-5:10: VISION at 5:1, 5:2 and 5:6; HYMN_AXIOS and NATIONS_LIST at 5:9; the row names each; 5:2 and 5:6 are held row-internal under \u00a72 limit (a), which names those two verses; VISION and AUDITION at 5:11 are named on the far side.",
  "Speech introductions: the angel at 5:2 (no legein-pattern token), the elder at 5:5 (a finite form outside the \u00a72 pattern), the song at 5:9 (legein-pattern token 4 of 35); the song's end signals are named (first-person narrative verbs at 5:11 and a response by another group); the turn of the object from first to third person between 5:9 and 5:10 is said to end nothing, as \u00a78 rule 6 says of such a turn; that the singers are those of 5:8 is tiered INFERRED. At 5:10, a departure verse, the row quotes RP, discloses the WEB wording, argues from the Greek and carries the pinned disclosure line verbatim.",
  "No register member stands inside 5:1-5:10; the row says so and cites the register of \u00a75.",
  "Span 5:1-5:10 lies inside P12 and opens at the parent seam 4:11/5:1 (graded B, so C12 is not engaged); unit_type throne_scene is in the list; 10 verses, one above the guidance of \u00a76, which the row states; the rivals at 5:5/5:6 and 5:7/5:8 are weighed, and the unit holds under \u00a72 limit (a) and the over-split warning of \u00a76; confidence medium_low is what \u00a77 expects for 5:9-5:10.",
  "No event-order word, school name, book name or allusion in the prose of 5:1-5:10. The words-of-Jesus sentence ties its denial to the Lamb's silence in 5:6-5:10, which implies an identification the text of the part does not state: L1F-W3-008.",
  "72 Greek runs exact and word-bounded in the verses cited (4:11 to 5:11); 3 WEB quotations exact (two at 5:10, one at 5:9); both counts equal the row's own; attribution lines verbatim; of 47 sentences in the three prose fields, 2 carry no tier word and both are pinned text (the attribution lines; the last sentence of the departure's disclosure_line at 5:10)."],
 "W3-004": [
  "Onset 5:10/5:11: VISION (sentence_start) and AUDITION (after_comma) at 5:11, 5:11 in verses_web; far side the completed song of 5:9-5:10; the counter-evidence is given (the place continues at 5:11; 5:12 names the Lamb; the warning of \u00a76). Close 5:14/6:1: AMEN at 5:14 in both witnesses and the elders' prostration; VISION with SEAL at the head of 6:1; \u00a75 grades that seam A.",
  "Inventory pairs in 5:11-5:14: VISION and AUDITION at 5:11, HYMN_AXIOS at 5:12, DOXOLOGY and AMEN at 5:13, AMEN at 5:14; the row names each; its DOXOLOGY quotation at 5:13 is the inventory's member doxa_kai_kratos; AMEN at 5:13 is RP's alone (the inventory's witness_disagreements) and the row rests its close on 5:14. At 6:1 it names VISION and SEAL and not AUDITION or SEAL_ERCHOU, which stand later in that verse and bear on no seam of this row.",
  "Legein-pattern tokens at 5:12 (token 0), 5:13 (token 26) and 5:14 (token 4), as the row says, and none at 5:11; the end signals are named (the amen and the response by another group at 5:14; the first-person narrative verb at 6:1). The row counts the amen of RP 5:13 inside the created things' speech; the bytes mark no end before or after it, and no seam of the row rests on it.",
  "The row holds no register member; it names 6:1 as the opening SEAL verse of the register of \u00a75, quotes RP for it and says nothing of what the series holds.",
  "Span 5:11-5:14 lies inside P12 and ends at the A-graded seam 5:14/6:1; unit_type throne_scene is in the list (the row is two acclamations with their introductions and the amen; typed hymn it would open at 5:11, a verse with no legein-pattern token); 4 verses; confidence medium_low rests on the in-scene onset at 5:11 and is not above the evidence.",
  "No event-order word between visions, no school name, book name or allusion in the prose of 5:11-5:14; 'then' at 5:14 orders two acts inside one verse as the text narrates them; the words-of-Jesus sentence names no figure.",
  "38 Greek runs exact and word-bounded in the verses cited (5:10 to 6:1); 1 WEB quotation exact at 5:11; both counts equal the row's own; attribution lines verbatim; all 36 sentences of the three prose fields carry a tier word. The cap_sweep sentence of the rejected alternative is L1F-W3-007."],
}

REPL = [
    ("(legein-pattern token 23 of 40 in 4:8)", "(legein-pattern token at index 23 of 40 in 4:8, counting from 0)", 1),
    ("opens at legein-pattern token 22 of 33", "opens at the legein-pattern token at index 22 of 33", 1),
    ("legein-pattern token 28 of 29 in 4:10", "legein-pattern token at index 28 of 29 in 4:10 (counting from 0; its last word)", 1),
    ("(legein-pattern token 4 of 35)", "(legein-pattern token at index 4 of 35, counting from 0)", 1),
    ("at 5:12 (token 0), 5:13 (token 26) and 5:14 (token 4)", "at 5:12 (index 0), 5:13 (index 26) and 5:14 (index 4), counting from 0", 1),
    ("all 36 sentences of the three prose fields carry a tier word", "none of the 36 sentences that s2_checks.py splits out of the three prose fields lacks a tier word", 2),
    ("all 33 sentences of the three prose fields carry a tier word", "none of the 33 sentences that s2_checks.py splits out of the three prose fields lacks a tier word", 1),
    ("of 47 sentences in the three prose fields, 2 carry no tier word", "of the 47 sentences that s2_checks.py splits out of the three prose fields, 2 carry no tier word", 1),
]
for a, b, want in REPL:
    got = sum(c.count(a) for v in CH.values() for c in v)
    assert got == want, (a, got)
    for rid in CH:
        CH[rid] = [c.replace(a, b) for c in CH[rid]]

REPL = [
    ("(legein-pattern token 23 of 40 in 4:8)", "(legein-pattern token at index 23 of 40 in 4:8, counting from 0)", 1),
    ("opens at legein-pattern token 22 of 33", "opens at the legein-pattern token at index 22 of 33", 1),
    ("legein-pattern token 28 of 29 in 4:10", "legein-pattern token at index 28 of 29 in 4:10 (counting from 0; its last word)", 1),
    ("(legein-pattern token 4 of 35)", "(legein-pattern token at index 4 of 35, counting from 0)", 1),
    ("at 5:12 (token 0), 5:13 (token 26) and 5:14 (token 4)", "at 5:12 (index 0), 5:13 (index 26) and 5:14 (index 4), counting from 0", 1),
    ("all 36 sentences of the three prose fields carry a tier word", "none of the 36 sentences that s2_checks.py splits out of the three prose fields lacks a tier word", 2),
    ("all 33 sentences of the three prose fields carry a tier word", "none of the 33 sentences that s2_checks.py splits out of the three prose fields lacks a tier word", 1),
    ("of 47 sentences in the three prose fields, 2 carry no tier word", "of the 47 sentences that s2_checks.py splits out of the three prose fields, 2 carry no tier word", 1),
]
for a, b, want in REPL:
    got = sum(c.count(a) for v in CH.values() for c in v)
    assert got == want, (a, got)
    for rid in CH:
        CH[rid] = [c.replace(a, b) for c in CH[rid]]

# ---- save as you go: one line per judged row, cursor after each
items = []
for n, rid in enumerate(IDS, 1):
    rec = {"schema": "l1f_w3_item.v1", "reviewer_id": "L1F", "attempt_id": ATT, "execution_id": EXE, "row_id": rid,
           "input_identities": {"rows_sha256": ROWS_SHA, "brief_sha256": "c94c42310eb8b03d08bb466b61ca79b154976c3c92a4ce217a61e78c9b6600ea",
                                "strategy_sha256": "7902ee4a24f0436bd200117607fee75a76da516f5a27877694ba92dc1fbc5faf"},
           "findings": [f for f in F if f["row_id"] == rid],
           "checks": [{"step": s, "result": c} for s, c in zip(STEPS, CH[rid])], "accepted": False}
    assert len(CH[rid]) == 7
    items.append(rec)
    with open(WORK + "\\items.jsonl", "w" if n == 1 else "a", encoding="utf-8", newline="\n") as f:
        f.write(json.dumps(rec, ensure_ascii=False) + "\n")
    with open(WORK + "\\cursor.json", "w", encoding="utf-8", newline="\n") as f:
        f.write(json.dumps({"next": IDS[n] if n < len(IDS) else "DONE", "saved": n}) + "\n")

TARGETS = [
 {"target": "4:1-5:14 throne and scroll as one or two", "rows": IDS, "follows_disposition": True, "evidence": [
  "parent_collection: W3-001 and W3-002 carry P11 (The door in heaven and the throne), W3-003 and W3-004 carry P12 (The scroll and the Lamb); spans 4:1-4:8, 4:9-4:11, 5:1-5:10, 5:11-5:14 tile 4:1-5:14 with a row seam at 4:11/5:1 and no row across it (check_tiling.py GREEN, 25 of 25 verses; _validate_writer_part_rev.py tiling EXACT).",
  "W3-002 (close) and W3-003 (onset) each give the seam from both sides: HYMN_AXIOS at 4:11 and VISION at the head of 5:1, and against it the seated figure whom both rows quote from rp:Rev.5.1; each cites the grade B of \u00a75 and leaves one scene or two to Fable. No row decides the class question, and none rests a confidence on it beyond medium_low."]},
 {"target": "hymns as unit closers at every candidate seam; the four 'in the Spirit' markers", "rows": IDS, "follows_disposition": True, "evidence": [
  "Speech-introducing forms, re-measured by s2_checks.py on Rev_rp.txt (the \u00a72 legein pattern on rev_lib's skeleton): the hymn of 4:8 has its form in 4:8; the hymn of 4:11 in the verse before, 4:10; the song of 5:9-5:10 in 5:9; the acclamations of 5:12 and 5:13 in 5:12 and 5:13; 5:14 has one too. Each stands in the same row as its hymn.",
  "A hymn opens no parent: P11 opens at 4:1 on VISION_META_TAUTA and P12 at 5:1 on VISION; the four rows close at 4:8, 4:11, 5:10 and 5:14, each after a hymn or its amen, and each row names an end signal of \u00a78 rule 6 for it. No row is typed hymn (unit_types_used: throne_scene), so the test of C2 reaches none; W3-002 states why. The hymn-row licence of \u00a76, which the disposition does not quote, is the subject of L1F-W3-002 to L1F-W3-004.",
  "EN_PNEUMATI: the inventory's one pair in the part is 4:2; W3-001 opens at 4:1, P11's first verse, discloses the marker at 4:2 as opening nothing by itself (the wording of the plan's cal_no_onset rule) and rests its onset on the formula at the head of 4:1; no other marker of the four lies in the part."]},
]
RUNS = [
 {"tool": "s1_pins.py (this lane)", "args": "none; hashes the 26 pinned inputs and copies W3_rows.jsonl into OUT/work", "rc": 0, "result": "26 of 26 digests matched; the copy's sha256 equals the pin; 42432 bytes, 0 CR bytes, 4 rows"},
 {"tool": "s2_checks.py (this lane; imports rev_lib)", "args": "none; reads the copy, the three witness files, rev_device_inventory.json, pmarks_Rev.json, strategy_plan_Rev.json, rev_web_departures.v1.json, the three rulings' named keys and the extract", "rc": 0, "result": "185 Greek runs (41, 34, 72, 38) each an exact word-bounded substring of the verse cited, 0 not found, 0 unbound; 5 WEB quotations exact; all counts equal the rows' own; 2 sentences without a tier word, both pinned text; it also listed the RP pilcrow, WEB paragraph, SBLGNT sign and difference entries of pmarks_Rev.json and the inventory's family pairs for 3:22 to 6:1, and this lane read the rows' mark, sign, difference and device claims against those listings and found them equal"},
 {"tool": "run_validator_suite.py (through s_tools.py, python -B, cwd OUT/work)", "args": "OUT/work/W3_rows.jsonl", "rc": 0, "result": "hard_status GREEN; dead_members none; citation_sweep GREEN, greek_normalize_dryrun ok=212 fixed=0 defects=0, web_quotes GREEN, refs_mirror GREEN, mark_symmetry GREEN, universals GREEN, ngram7 GREEN, cap_sweep GREEN, role_tokens GREEN, placeholders GREEN, register FLAGS with 379 triage flags (governance_tooling 208, staged_file_stem 118, strategy_citation 49, launch_assignment_staged_actor 2, schema_vocabulary 1, mark_as_agent 1); it wrote OUT/work/W3_rows.jsonl.validator_report.json"},
 {"tool": "check_tiling.py (through s_tools.py)", "args": "OUT/work/W3_rows.jsonl --range Rev.4.1-Rev.5.14", "rc": 0, "result": "GREEN; 25 of 25 verses covered, 4 decisions, 0 problems"},
 {"tool": "citation_sweep.py (through s_tools.py)", "args": "OUT/work/W3_rows.jsonl", "rc": 0, "result": "GREEN; 4 rows, 0 problems, 0 nfd_degraded, 0 sbl_sigla_stripped, 0 zone_ref_warns, 0 web_footnote_quote_warns"},
 {"tool": "check_marks.py (through s_tools.py)", "args": "OUT/work/W3_rows.jsonl", "rc": 0, "result": "GREEN; 4 rows checked, 4 citing marks, 0 flags, 0 warns"},
 {"tool": "_validate_writer_part_rev.py (through s_tools.py)", "args": "OUT/work/W3_rows.jsonl --part W3", "rc": 0, "result": "verdict GREEN; tiling EXACT, 25 of 25 verses; confidence medium_low on all 4 rows; unit_types_used throne_scene; 0 problems; 1 warning (W3-003: 10 verses against the guidance of three to nine)"},
 {"tool": "s3_probe.py (this lane)", "args": "none; run three times: the first run's console output was cut by the harness and was not read, the second was filtered to the finite verbs and the summary lines, the third was run for its exit code alone", "rc": 0, "result": "extract parses for the finite verbs of rp 4:9, 4:10, 5:8, 5:9, 5:10 and 5:14; 0 tokens of the stems of Jesus or Christ in RP 4:1-5:14; each planned correction anchor occurs once in its field; both attribution lines verbatim at the head of all four device_notes"},
 {"tool": "Grep (harness search tool, one exact file path)", "args": "pattern straddl on SP/Rev/book_strategy_Rev.md", "rc": 0, "result": "lines 7, 276 and 293"},
]
UNC = [
 {"what": "Whether the 'introduction verse' of \u00a76 covers a two-verse introduction sentence (4:9-4:10) is not settled by the strategy: C2 reads it as the verse with the legein form, and the hymn of 4:11 has that form in 4:10.", "why_it_matters": "It decides L1F-W3-004: on the strict reading P11 is one row, on the wider reading W3-002 stands and should say so."},
 {"what": "The register member's 379 triage flags: 375 of them are names of files, tools or strategy sections, which \u00a78 rule 3 asks a row to name beside its tier words; 1 (mark_as_agent) lies in the pinned disclosure line at 5:10; 1 (schema_vocabulary) is the word medium_low in W3-003's rationale; 2 are the cap_sweep sentences of L1F-W3-006 and L1F-W3-007.", "why_it_matters": "A suite flag is a question; whether rule 3 or the register governs file names in row prose is a class question for the BOSS, and this lane filed only the two cap_sweep sentences."},
 {"what": "The writer's scripts gen_rows_w3.py and check_w3.py, which the rows name for their MEASURED claims, are not pinned to this lane, and the rows do not list the 12 onset families of their sweep.", "why_it_matters": "Those claims were re-measured with this lane's own scripts (quotation counts; no family with the role onset_candidate at 4:9, out of %d such families; no legein-pattern token at 4:9), not by running the writer's; the count of 12 families itself is unverified." % len(onset_fams)},
 {"what": "cap_sweep.py is not pinned to this lane; what it does with a whole-chapter row was read from its contract row in TOOLKIT.md only, and the suite's cap_sweep member was GREEN on rows none of which spans a chapter.", "why_it_matters": "L1F-W3-006 and L1F-W3-007 question the sentence as a reason, not the truth of what it says of the tool."},
 {"what": "The unquoted-run predicate of C13 was not re-implemented here; only the suite (ngram7, universals) and the part validator stand for it.", "why_it_matters": "A run of witness words standing unquoted would be a hygiene defect this lane's scripts could not see."},
 {"what": "The grammar labels used in L1F-W3-004 are the extract's, tier REPORTED (parse codes from A:REV.csv, decoded through C:TEGMC); this lane raised none of them.", "why_it_matters": "The reading of the futures of 4:10 rests on a reported layer, not on a measurement of the bytes."},
]
summ = {"defects": sum(f["kind"] == "DEFECT" for f in F), "concerns": sum(f["kind"] == "CONCERN" for f in F),
        "by_tier": {t: sum(f["tier"] == t for f in F) for t in ("byte", "row", "tier", "wording")}}
D = {"attempt_id": ATT, "execution_id": EXE, "book": "Rev", "lane": "L1F", "part": "W3", "model_ordered": "fable",
     "rows_file": {"path": "Rev/writer_landed/W3/W3_rows.jsonl", "sha256": ROWS_SHA},
     "rows_reviewed": IDS, "findings": F,
     "rows_checked": [{"row_id": it["row_id"], "checks": it["checks"]} for it in items],
     "target_answers": TARGETS, "tool_runs": RUNS,
     "greek_collation": None, "summary": summ, "unresolved_uncertainty": UNC,
     "e19_selfreport": "I ran no listing and no glob: no directory listing, no existence check, no shell wildcard and no recursive search. Every Read, Grep and script open named one exact file path: a path this brief gives, a file this lane itself wrote under OUT\\work, or the validator report whose path the suite printed. I opened no transcript, no .output file and no other lane's work.",
     "limit": "one lens; candidate-only, non-authorizing research review"}
for f in F:
    assert ("no_correction_reason" in f) == (f["exact_correction"] is None)
    assert f["evidence"] and f["row_id"] in IDS
    if f["exact_correction"]:
        ec = f["exact_correction"]
        assert ec["field"] == f["field"] and rows[f["row_id"]][ec["field"]].count(ec["old"]) == 1 and ec["old"] != ec["new"]
RUNS.append({"tool": "s4_final.py (this lane; imports rev_lib)", "args": "none; writes OUT/work/items.jsonl, OUT/work/cursor.json and the deliverable", "rc": 0, "result": "PENDING"})
n, bad = collate(D)
assert bad == 0, "collation failed"
RUNS[-1]["result"] = "4 row records saved, cursor DONE; %d findings; %d Greek runs in the deliverable, each followed by its rp: or sbl: ref and found as an exact substring of that verse's line; every exact_correction's old occurs once in its field" % (len(F), n)
D["greek_collation"] = {"strings_checked": n, "all_found": True, "method": "s4_final.py: every Greek-script run in every string of this deliverable is scanned, bound to the rp: or sbl: ref written in parentheses right after it, and tested as an exact substring of that verse's line in Rev_rp.txt or Rev_sbl.txt; an unbound or unfound run stops the script before anything is written. Every run was sliced by script from a witness line or copied from the rows' own text; none was typed."}
n2, bad2 = collate(D)
assert bad2 == 0 and n2 == n
blob = (json.dumps(D, ensure_ascii=False, indent=1) + "\n").encode("utf-8")
assert b"\r" not in blob
with open(OUT + "\\lens_L1F_W3.json", "wb") as f:
    f.write(blob)
chk = json.loads(open(OUT + "\\lens_L1F_W3.json", encoding="utf-8").read())
assert chk["summary"] == summ and len(chk["rows_checked"]) == 4 and all(len(x["checks"]) == 7 for x in chk["rows_checked"])
print("deliverable bytes:", len(blob), "sha256:", hashlib.sha256(blob).hexdigest())
print("findings:", [(f["id"], f["row_id"], f["kind"], f["tier"]) for f in F])
print("summary:", summ, "| greek runs collated:", n, "| onset_candidate families:", len(onset_fams))
print("slices:", rp41tail, "|", sbl41tail, "|", sbl42head, "|", rp49head, "|", rp410head, "|", leg410, "|", rp58head, "|", epeson58, "|", arnion)
print("new1:", new1[:160])
print("items sha256:", sha(WORK + "\\items.jsonl"), "cursor:", open(WORK + "\\cursor.json", encoding="utf-8").read().strip())
