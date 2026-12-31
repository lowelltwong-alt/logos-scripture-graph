import json, re, sys, hashlib, copy
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
OUT = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_L1_W2"
W = OUT + r"\work"
MODE = sys.argv[1]
EXEC = "rev_review_l1_w2_a1#e1"
ROWS_SHA = "e0df9368edd03594eeaffa26d6cc305d6b027774ecf28995341ff390e8b53526"

def load_wit(fn):
    d = {}
    for ln in open(SP + "\\Rev\\" + fn, encoding="utf-8").read().split("\n"):
        if "\t" in ln:
            a, b = ln.split("\t", 1); d[a] = b
    return d
RP, SB = load_wit("Rev_rp.txt"), load_wit("Rev_sbl.txt")
raw = open(W + r"\W2_rows.jsonl", "rb").read()
assert hashlib.sha256(raw).hexdigest() == ROWS_SHA
rows = [json.loads(l) for l in raw.decode("utf-8").split("\n") if l.strip()]
R = {r["decision_id"]: r for r in rows}
pm = json.load(open(SP + r"\Rev\pmarks_Rev.json", encoding="utf-8"))
diffs = set(pm["rp_sbl_differences"])
di = json.load(open(SP + r"\Rev\rev_device_inventory.json", encoding="utf-8"))
csc = di["citation_sweep_constants"]
FAM = {k[:-6]: {"%d:%d" % (p[0], p[1]) for p in v} for k, v in csc.items() if k.endswith("_PAIRS") and not k.endswith("_SBL_ONLY_PAIRS")}

G = r"[\u0370-\u03FF\u1F00-\u1FFF]"
RUN = re.compile(G + r"(?:[\u0370-\u03FF\u1F00-\u1FFF\u0300-\u036F\u2019\u00B7\u0387, ]*" + G + r")?")
def bind(s, m, in_refs):
    c = re.search(r"\((rp|sbl):(Rev\.\d+\.\d+)\)", s[m.end():m.end() + 200])
    pre = re.match(r"^(rp|sbl):(Rev\.\d+\.\d+)", s)
    if in_refs and pre: return pre.group(1), pre.group(2)
    if c: return c.group(1), c.group(2)
    if pre: return pre.group(1), pre.group(2)
    return None, None
def walk(v, path=""):
    if isinstance(v, str): yield path, v
    elif isinstance(v, list):
        for i, x in enumerate(v): yield from walk(x, path + "[%d]" % i)
    elif isinstance(v, dict):
        for k, x in v.items(): yield from walk(x, path + "." + k)
def collate(obj):
    n, bad = 0, []
    for path, s in walk(obj):
        in_refs = "boundary_evidence_refs" in path or re.match(r"^(rp|sbl):Rev", s) is not None
        for m in RUN.finditer(s):
            g = m.group(0).strip(" ,")
            if not re.search(G, g): continue
            face, ref = bind(s, m, in_refs)
            n += 1
            src = SB if face == "sbl" else RP
            if not (ref and ref in src and g in src[ref]):
                bad.append((path, g, face, ref))
    return n, bad

# ---------- findings ----------
F = []
def fnd(row, field, kind, tier, evidence, old=None, new=None, reason=None):
    F.append({"row_id": row, "field": field, "kind": kind, "tier": tier, "evidence": evidence,
              "exact_correction": ({"field": field, "old": old, "new": new} if old is not None else None),
              **({"no_correction_reason": reason} if old is None else {})})
def refs_replace(row, idx, new_entry):
    old = R[row]["boundary_evidence_refs"]
    new = list(old); new[idx] = new_entry
    return old, new

LEN = "book_strategy_Rev.md §8 rule 14 reads 'Length and balance are never reasons.' and §6 reads 'A row is a literary unit and never a verse count; length and balance license nothing.' (EXTRACTED, the pinned strategy)"
GRAN = "book_strategy_Rev.md §6 granularity reads, as guidance only, 'most rows should run from three to nine verses. A proclamation of four to seven verses is one row or two; the two longest (P07, P10) may take three.' (EXTRACTED); it sets no ceiling"

# W2-001 tier: 2:4 reading tiered INFERRED
sra = R["W2-001"]["strongest_rejected_alternative"]
m = re.search(r"The turn reads (.+?) \(rp:Rev\.2\.4\) \(INFERRED\)\.", sra); g24 = m.group(1)
assert g24 in RP["Rev.2.4"]
fnd("W2-001", "strongest_rejected_alternative", "DEFECT", "tier",
    ["Rev_rp.txt Rev.2.4 holds %s byte-exact (rp:Rev.2.4) (MEASURED, s04_analyze.py: 142 of 142 Greek runs in the rows exact in their cited verses)" % g24,
     "book_strategy_Rev.md §8 rule 3 gives a witness reading its tier word with the file named (EXTRACTED (name the file)); the sentence states only a reading and tiers it INFERRED",
     "W2-003 tiers the same kind of sentence at 2:14 as 'per Rev_rp.txt and Rev_sbl.txt (EXTRACTED)' (row text, MEASURED by s02_show.py)"],
    m.group(0), "The turn reads %s (rp:Rev.2.4), per Rev_rp.txt (EXTRACTED)." % g24)
# W2-001 length sentence
old = "Seven verses make one unit, inside the four-to-seven range the granularity guidance gives one proclamation, per book_strategy_Rev.md (EXTRACTED)."
fnd("W2-001", "boundary_rationale", "CONCERN", "wording",
    [LEN, GRAN + "; the row's sentence says the guidance 'gives one proclamation' one unit, where it says one row or two",
     "the row's seams already stand on formulas: LETTER_OPENING at 2:1, HEARING and VICTOR at 2:7, LETTER_OPENING at 2:8 (MEASURED, s04_analyze.py on rev_device_inventory.json pairs)"],
    old, "The span runs seven verses; the granularity guidance lets a proclamation of four to seven verses take one row or two, and length is no reason for a seam, per book_strategy_Rev.md (EXTRACTED).")
# W2-002 length as sole reason
fnd("W2-002", "strongest_rejected_alternative", "DEFECT", "row",
    [LEN, "the rival 2:9/2:10 is rejected on verse count alone: 'each half would hold two verses, under the three-to-nine range' (row text)",
     "2:10 is in no family's pairs (MEASURED, s04_analyze.py over the 39 _PAIRS sets), so no device grounds the split; RP 2:10 opens %s (rp:Rev.2.10) and goes on in the second person to the same assembly (the person label INFERRED)" % " ".join(RP["Rev.2.10"].split(" ")[:2])],
    "Rejected because each half would hold two verses, under the three-to-nine range the granularity guidance gives most rows, per book_strategy_Rev.md (EXTRACTED).",
    "Rejected because 2:10 goes on addressing the same assembly before the hearing formula of 2:11, so the split would cut the commands from the assessment they answer (INFERRED).")
o, n = refs_replace("W2-002", 5, "rp:Rev.2.10 [WARRANT-rival:near] 2.9/2.10 split before the commands, rejected because 2:10 goes on addressing the same assembly (INFERRED)")
assert o[5] == "rp:Rev.2.10 [WARRANT-rival:near] 2.9/2.10 split before the commands, rejected for two-verse halves (INFERRED)"
fnd("W2-002", "boundary_evidence_refs", "DEFECT", "row",
    [LEN, "entry [5] reads 'rejected for two-verse halves' (row text), a verse-count reason"], o, n)
fnd("W2-002", "boundary_rationale", "CONCERN", "wording",
    [LEN, GRAN, "the formulas on both faces of both seams are MEASURED (HEARING and VICTOR 2:7, LETTER_OPENING 2:8, HEARING and VICTOR 2:11, LETTER_OPENING 2:12; s04_analyze.py) and carry the seams without the verse count"],
    "Both edges carry the full formula on both sides, and four verses make one unit within the four-to-seven range for a proclamation, per book_strategy_Rev.md (EXTRACTED).",
    "Both edges carry the full formula on both sides, per rev_device_inventory.json (EXTRACTED). The span runs four verses; the granularity guidance lets a proclamation of four to seven verses take one row or two, and length is no reason for a seam, per book_strategy_Rev.md (EXTRACTED).")
# W2-003
fnd("W2-003", "boundary_rationale", "CONCERN", "wording", [LEN, GRAN],
    "Six verses make one unit within the four-to-seven range for a proclamation, per book_strategy_Rev.md (EXTRACTED).",
    "The span runs six verses; the granularity guidance lets a proclamation of four to seven verses take one row or two, and length is no reason for a seam, per book_strategy_Rev.md (EXTRACTED).")
sig = R["W2-003"]["observed_substrate_signals"]; new = list(sig); new.insert(sig.index("REPENT 2:16") + 1, "COMING_SOON 2:16")
assert "2:16" in FAM["COMING_SOON"]
fnd("W2-003", "observed_substrate_signals", "CONCERN", "row",
    ["rev_device_inventory.json COMING_SOON_PAIRS holds [2, 16] (MEASURED, s04_analyze.py); RP 2:16 reads %s (rp:Rev.2.16)" % RP["Rev.2.16"][RP["Rev.2.16"].index(",") + 2:RP["Rev.2.16"].index(",") + 2 + len(RP["Rev.2.16"].split(", ")[1])],
     "the row names REPENT at 2:16 and argues its rival from that verse, but names no COMING_SOON there, while W2-001 names COMING_SOON at 2:5 and W2-007 at 3:11 (row texts); COMING_SOON is texture under §2 and moves no seam here (INFERRED), so the omission is one of disclosure"],
    sig, new)
# W2-004 length / ceiling
fnd("W2-004", "boundary_rationale", "DEFECT", "row",
    [LEN, GRAN + "; the row's 'nine-verse ceiling', tagged EXTRACTED from book_strategy_Rev.md, is not in the file",
     "the internal seam 2:23/2:24 has no family on either verse and no RP verse-start pilcrow at 2:24 (MEASURED, s04_analyze.py), so the verse count is offered as a reason for the split"],
    "The proclamation runs twelve verses, above the nine-verse ceiling, and the granularity guidance",
    "The proclamation runs twelve verses, and the granularity guidance")
fnd("W2-004", "strongest_rejected_alternative", "DEFECT", "row",
    [LEN, "the one-row rival 2:18-2:29 is rejected first because 'twelve verses exceed the nine-verse guidance' (row text)"],
    "Rejected because twelve verses exceed the nine-verse guidance and 2:24 carries a clear change of addressee (INFERRED).",
    "Rejected because 2:24 carries a clear change of addressee (INFERRED).")
o, n = refs_replace("W2-004", 7, "rp:Rev.2.24-Rev.2.29 [WARRANT-rival:merge] 2.23/2.24 one row for the twelve verses, rejected because 2:24 turns to new addressees (INFERRED)")
assert o[7] == "rp:Rev.2.24-Rev.2.29 [WARRANT-rival:merge] 2.23/2.24 one row for the twelve verses, above the nine-verse guidance, per book_strategy_Rev.md (EXTRACTED)"
fnd("W2-004", "boundary_evidence_refs", "DEFECT", "row",
    [LEN, "entry [7] answers the merge rival with 'above the nine-verse guidance, per book_strategy_Rev.md (EXTRACTED)' (row text): a verse-count reason under an EXTRACTED tag"], o, n)
# W2-005
fnd("W2-005", "strongest_rejected_alternative", "DEFECT", "row",
    [LEN, "the merge rival is 'rejected as above the nine-verse guidance' (row text), a verse-count reason"],
    "rejected as above the nine-verse guidance, per book_strategy_Rev.md (EXTRACTED).",
    "rejected because 2:24 turns to new addressees (INFERRED).")
o, n = refs_replace("W2-005", 8, "rp:Rev.2.18-Rev.2.23 [WARRANT-rival:merge] 2.23/2.24 one twelve-verse row, rejected because 2:24 turns to new addressees (INFERRED)")
assert o[8] == "rp:Rev.2.18-Rev.2.23 [WARRANT-rival:merge] 2.23/2.24 one twelve-verse row, above the nine-verse guidance, per book_strategy_Rev.md (EXTRACTED)"
fnd("W2-005", "boundary_evidence_refs", "DEFECT", "row", [LEN, "entry [8] answers the merge rival with 'above the nine-verse guidance' (row text)"], o, n)
sig5 = R["W2-005"]["observed_substrate_signals"]; new5 = [("change of addressee 2:24 (onset; no device family)" if x == "speech formula 2:24 (onset)" else x) for x in sig5]
lego = RP["Rev.2.24"].split(",")[0]
assert lego in RP["Rev.2.24"]
fnd("W2-005", "observed_substrate_signals", "CONCERN", "wording",
    ["2:24 is in no family's pairs (MEASURED, s04_analyze.py over the 39 _PAIRS sets); the row itself says its opening verse belongs to no onset family",
     "book_strategy_Rev.md §2 reads that the legein pattern 'also takes the finite legousin at 2:24' (EXTRACTED): the measured speech-form hit at 2:24 is that later verb, not the row's %s (rp:Rev.2.24), whose verb lies outside the pattern's stated prefixes (INFERRED)" % lego,
     "a signals entry 'speech formula 2:24 (onset)' can be read as a measured onset device; the onset rests on the change of addressee the row argues (INFERRED)"],
    sig5, new5)
dep = json.load(open(SP + r"\Rev\rev_web_departures.v1.json", encoding="utf-8"))
dl = [d for d in dep["departure_list"] if d["ref"] == "Rev.2.27"][0]["disclosure_line"]
assert dl in R["W2-005"]["device_notes"]
fnd("W2-005", "device_notes", "CONCERN", "tier",
    ["the departure line in device_notes equals rev_web_departures.v1.json departure_list Rev.2.27 disclosure_line byte for byte (MEASURED, s04_analyze.py: True); its sentences carry person, number and voice labels and no tier word of their own",
     "book_strategy_Rev.md §8 rule 3: 'A grammatical label (mood, tense, person, case) is your reading of the bytes and is INFERRED' and 'A value taken from ... another lane's file is EXTRACTED as to what the file says and REPORTED as to its truth, until you measure it.' (EXTRACTED)"],
    "The departure line above stands per rev_web_departures.v1.json (EXTRACTED).",
    "The departure line above stands per rev_web_departures.v1.json (EXTRACTED). Its person, number and voice labels are as that file reports them and are not measured, no morphology layer being staged (REPORTED).")
# W2-006
fnd("W2-006", "boundary_rationale", "CONCERN", "wording", [LEN, GRAN],
    "Six verses make one unit within the four-to-seven range for a proclamation, per book_strategy_Rev.md (EXTRACTED).",
    "The span runs six verses; the granularity guidance lets a proclamation of four to seven verses take one row or two, and length is no reason for a seam, per book_strategy_Rev.md (EXTRACTED).")
# W2-007
sra7 = R["W2-007"]["strongest_rejected_alternative"]
m7 = re.search(r"The formula reads (.+?) \(rp:Rev\.3\.11\) \(INFERRED\)\.", sra7); g311 = m7.group(1)
assert g311 in RP["Rev.3.11"]
fnd("W2-007", "strongest_rejected_alternative", "DEFECT", "tier",
    ["Rev_rp.txt Rev.3.11 holds %s byte-exact (rp:Rev.3.11) (MEASURED, s04_analyze.py)" % g311,
     "book_strategy_Rev.md §8 rule 3 gives a witness reading its tier word with the file named (EXTRACTED); the sentence states only a reading and tiers it INFERRED"],
    m7.group(0), "The formula reads %s (rp:Rev.3.11), per Rev_rp.txt (EXTRACTED)." % g311)
fnd("W2-007", "boundary_rationale", "CONCERN", "wording", [LEN, GRAN],
    "Seven verses make one unit within the four-to-seven range for a proclamation, per book_strategy_Rev.md (EXTRACTED).",
    "The span runs seven verses; the granularity guidance lets a proclamation of four to seven verses take one row or two, and length is no reason for a seam, per book_strategy_Rev.md (EXTRACTED).")
# W2-008
fnd("W2-008", "boundary_rationale", "CONCERN", "wording", [LEN, GRAN, "the row's next sentence gives the reason that stands: the interior turns stay inside one argument to one assembly (row text, INFERRED there)"],
    "Nine verses make one unit at the top of the three-to-nine range, and the guidance lets this long proclamation take up to three rows, per book_strategy_Rev.md (EXTRACTED).",
    "The span runs nine verses; the guidance lets P07 and P10 take up to three rows, and length is no reason for a seam, per book_strategy_Rev.md (EXTRACTED).")

order = {d: i for i, d in enumerate(R)}
F.sort(key=lambda f: order[f["row_id"]])
for i, f in enumerate(F): f["id"] = "L1-W2-%03d" % (i + 1)
F = [{k: f[k] for k in ("id", "row_id", "field", "kind", "tier", "evidence", "exact_correction") if k in f} | ({"no_correction_reason": f["no_correction_reason"]} if "no_correction_reason" in f else {}) for f in F]

# apply corrections to a private copy
corr = copy.deepcopy(rows); CR = {r["decision_id"]: r for r in corr}
for f in F:
    c = f["exact_correction"]
    if c is None: continue
    cur = CR[f["row_id"]][c["field"]]
    if isinstance(cur, str):
        assert cur.count(c["old"]) == 1, (f["id"], c["old"][:60])
        CR[f["row_id"]][c["field"]] = cur.replace(c["old"], c["new"])
    else:
        assert cur == c["old"], f["id"]
        CR[f["row_id"]][c["field"]] = c["new"]
with open(W + r"\W2_rows_corrected.jsonl", "w", encoding="utf-8", newline="\n") as fh:
    for r in corr: fh.write(json.dumps(r, ensure_ascii=False) + "\n")

if MODE == "copy":
    print("findings", len(F), "corrected copy written"); sys.exit(0)

# ---------- measured facts for rows_checked ----------
def vs(span):
    a, b = span.split("-"); keys = list(RP)
    i, j = keys.index(a), keys.index(b)
    return keys[i:j + 1], keys[i - 1], keys[j + 1]
gcount = {}
for r in rows:
    n, bad = collate(r); assert not bad, bad; gcount[r["decision_id"]] = n
def fams(v):
    k = v[4:].replace(".", ":"); return sorted(f for f, s in FAM.items() if k in s)
C14 = {}
for r in rows:
    v, b, a = vs(r["span"]); C14[r["decision_id"]] = (fams(v[0]), fams(v[-1]))
LO = {"Rev.2.1", "Rev.2.8", "Rev.2.12", "Rev.2.18", "Rev.3.1", "Rev.3.7", "Rev.3.14"}
HE = {"Rev.2.7", "Rev.2.11", "Rev.2.17", "Rev.2.29", "Rev.3.6", "Rev.3.13", "Rev.3.22"}
par = {}
for r in rows: par.setdefault(r["parent_collection"].split(" ")[0], []).append(r)
c14_ok = all((ps[0]["span"].split("-")[0] in LO) and (ps[-1]["span"].split("-")[1] in HE) for ps in par.values())
procs = [("Rev.2.1", "Rev.2.7"), ("Rev.2.8", "Rev.2.11"), ("Rev.2.12", "Rev.2.17"), ("Rev.2.18", "Rev.2.29"), ("Rev.3.1", "Rev.3.6"), ("Rev.3.7", "Rev.3.13"), ("Rev.3.14", "Rev.3.22")]
keys = list(RP); fam_in = {}
for a, b in procs:
    span = keys[keys.index(a):keys.index(b) + 1]
    for f, s in FAM.items():
        if any(x[4:].replace(".", ":") in s for x in span): fam_in[f] = fam_in.get(f, 0) + 1
all7 = sorted(f for f, n in fam_in.items() if n == 7); some = sorted("%s %d" % (f, n) for f, n in fam_in.items() if n < 7)
# C6 casefold check
SIGNS = re.compile("[\u2E00-\u2E05]")
c6 = []
for r in rows:
    for path, s in walk(r):
        in_refs = "boundary_evidence_refs" in path
        for m in RUN.finditer(s):
            g = m.group(0).strip(" ,"); face, ref = bind(s, m, in_refs)
            if face != "rp" or ref not in diffs: continue
            sb = SB[ref]; sbn = SIGNS.sub("", sb)
            if g in sb: continue
            st = "case_only" if g.casefold() in sbn.casefold() else "wording"
            c6.append((r["decision_id"], ref, st, ("sbl:" + ref) in json.dumps(r, ensure_ascii=False)))
c6_wording = [x for x in c6 if x[2] == "wording"]
c6_undisclosed = [x for x in c6_wording if not x[3]]

LEX = "lexicon scan of every string field for sequel, flashback, recapitulat-, parallel account, cycle, restart, chronolog-, preterist, historicist, futurist, idealist, millenn- and 36 book, person and institution names: 0 hits outside the words-of-Jesus layer note; every before/after/then hit is a positional or quotation-order word (MEASURED, s04_analyze.py)"
def common6(d):
    return ("no event-order or school word in the row's own voice, no figure identified, no other book named and no allusion claimed; " + LEX)
def q7(d, extra):
    return ("%d Greek runs, each byte-exact in the verse it cites (MEASURED, s04_analyze.py on Rev_rp.txt and Rev_sbl.txt); both attribution lines of §3 stand in device_notes; " % gcount[d]) + extra
S = ["1 seam from both sides (OW-3)", "2 devices", "3 hymns, speech extent and speakers", "4 series, transitions and proclamations", "5 parents, typing and confidence", "6 narrated order, reception and allusions", "7 quotations and tiers"]
NOSPK = "2:1-3:22 lies in none of the speaker spans of §8 rule 7 (22:6-22:21, 1:7-1:8, 16:15, 19:9-19:10, 21:5-21:8) (EXTRACTED, book_strategy_Rev.md), so C3 asks no speaker; no hymn in the span and the row is not typed hymn, so C2 does not apply"
chk = {
 "W2-001": [
  "onset 1:20/2:1: 2:1 holds %s and 1:20 holds no family of the 39 pair sets (MEASURED, s04_analyze.py); the row argues the near side from the commission and the far side from the explanation of 1:20 inside the speech opened at 1:17 (INFERRED), matching P04's grade B and the 1:20/2:1 entry of §7 (EXTRACTED). close 2:7/2:8: 2:7 holds %s and 2:8 holds LETTER_OPENING with a verse-start RP pilcrow (MEASURED); both sides argued" % (", ".join(C14["W2-001"][0]), ", ".join(C14["W2-001"][1])),
  "the ten family hits in 2:1-2:7 (ALLA_ECHO 2:4, COMING_SOON 2:5, GRAPSON 2:1, HEARING 2:7, LETTER_COMMISSION 2:1, LETTER_OPENING 2:1, OIDA 2:2, REPENT 2:5, TADE_LEGEI 2:1, VICTOR 2:7) are all named in observed_substrate_signals (MEASURED); the rivals at 1:19 (GRAPSON) and 2:3/2:4 (ALLA_ECHO) are weighed",
  NOSPK + "; the row leaves the speech begun at 1:17 open past 2:7, as §7 records",
  "no septet member; 2:1 cited on the Proclamations line of §5 without an ordinal; C14: first verse 2:1 is a LETTER_OPENING verse and last verse 2:7 a HEARING verse (MEASURED); 2:7 holds VICTOR and HEARING together, so ruling 1's victor-verse bar is met",
  "span equals P04 2:1-2:7 (EXTRACTED, strategy_plan_Rev.json part facts); unit_type proclamation is on the §6 list; P04 is graded B, not C, so C12 sets no cap, and medium matches §7's expected medium; a length sentence supports the one-row choice (finding)",
  common6("W2-001"),
  q7("W2-001", "no WEB quotation; the 2:4 reading is tiered INFERRED (finding)")],
 "W2-002": [
  "onset 2:7/2:8: 2:7 holds HEARING and VICTOR, 2:8 holds %s with a verse-start RP pilcrow and a mid-verse one at [47] (MEASURED, s04_analyze.py on the pairs and pmarks_Rev.json). close 2:11/2:12: 2:11 holds %s, 2:12 holds LETTER_OPENING with a verse-start RP pilcrow (MEASURED); both sides argued" % (", ".join(C14["W2-002"][0]), ", ".join(C14["W2-002"][1])),
  "the seven family hits in 2:8-2:11 are all named (MEASURED); the denial that a family stands at the head of 2:10 holds: 2:10 is in no family's pairs (MEASURED)",
  NOSPK,
  "C14: first verse 2:8 LETTER_OPENING, last verse 2:11 HEARING with VICTOR (MEASURED); Proclamations line cited, no ordinal",
  "span equals P05 2:8-2:11; proclamation on the §6 list; both seams graded A (EXTRACTED, §5) with formulas on both faces, so high is within the evidence for the seams; the one rival is rejected on verse count alone (findings)",
  common6("W2-002"),
  q7("W2-002", "no WEB quotation")],
 "W2-003": [
  "onset 2:11/2:12: HEARING and VICTOR at 2:11, %s at 2:12 with a verse-start RP pilcrow (MEASURED). close 2:17/2:18: %s at 2:17, LETTER_OPENING at 2:18 with a verse-start RP pilcrow (MEASURED); both sides argued" % (", ".join(C14["W2-003"][0]), ", ".join(C14["W2-003"][1])),
  "nine of the ten family hits in 2:12-2:17 are named; COMING_SOON at 2:16 is not (MEASURED; finding); the ALLA_ECHO rival at 2:13/2:14 is weighed with its SBLGNT wording disclosed",
  NOSPK,
  "C14: first verse 2:12 LETTER_OPENING, last verse 2:17 HEARING with VICTOR (MEASURED); Proclamations line cited, no ordinal",
  "span equals P06 2:12-2:17; proclamation on the §6 list; both seams graded A (EXTRACTED, §5); high within the evidence; a length sentence supports the one-row choice (finding)",
  common6("W2-003"),
  q7("W2-003", "no WEB quotation; the RP/SBLGNT wording at 2:14 is disclosed with sbl:Rev.2.14")],
 "W2-004": [
  "onset 2:17/2:18: HEARING and VICTOR at 2:17, %s at 2:18 with a verse-start RP pilcrow and a mid-verse one at [51] (MEASURED). close 2:23/2:24, an internal seam of P07: no family on either verse and no RP verse-start pilcrow at 2:24 (MEASURED); the row argues the near side from the closing clause of 2:23 and the far side from the turn to new addressees at 2:24 (both INFERRED), so both sides are argued, on INFERRED signals only" % ", ".join(C14["W2-004"][0]),
  "the six family hits in 2:18-2:23 (GRAPSON, LETTER_COMMISSION, LETTER_OPENING, TADE_LEGEI 2:18; OIDA 2:19; ALLA_ECHO 2:20) are named (MEASURED); §2 gives OIDA the role 'a row onset only in the longer ones' (EXTRACTED) and no 2:18/2:19 rival is weighed, which would leave a one-verse row the §6 guidance does not list (INFERRED)",
  NOSPK + "; the row says the addressee change at 2:24 ends no speech, as §8 rule 6 requires",
  "C14: the first row of P07 opens at 2:18, a LETTER_OPENING verse (MEASURED); Proclamations line cited, no ordinal",
  "span 2:18-2:23 inside P07 2:18-2:29, no straddle; proclamation on the §6 list; P07 may take up to three rows (EXTRACTED, §6); medium; the split and the rejection of the one-row rival lean on a 'nine-verse ceiling' the strategy does not hold (findings)",
  common6("W2-004"),
  q7("W2-004", "no WEB quotation; the RP quotes at 2:23, a difference verse, are contiguous in SBLGNT 2:23 (MEASURED, s06_build.py); the SBLGNT wording at 2:20 is disclosed")],
 "W2-005": [
  "onset 2:23/2:24: as W2-004's close, no family and no RP verse-start pilcrow (MEASURED), argued from the change of addressee (INFERRED); C1 does not bar 2:24, which holds no closing family. close 2:29/3:1: %s at 2:29; LETTER_OPENING at 3:1, which has no verse-start RP pilcrow and a mid-verse one at [48] (MEASURED, pmarks_Rev.json); both sides argued" % ", ".join(C14["W2-005"][1]),
  "VICTOR 2:26 and HEARING 2:29 are the only family hits in 2:24-2:29 and both are named (MEASURED); the signals entry 'speech formula 2:24 (onset)' names no family (finding)",
  NOSPK + "; the change of addressee at 2:24 is said to end no speech (§8 rule 6)",
  "C14: the last row of P07 ends at 2:29, a HEARING verse (MEASURED); VICTOR at 2:26 is followed by HEARING at 2:29 inside the row, so the row does not end on a victor verse (ruling 1)",
  "span 2:24-2:29 inside P07; proclamation on the §6 list; medium; the merge rival is rejected on verse count (findings); the rival at 2:25/2:26 is weighed on the until-phrases of 2:25 and 2:26",
  common6("W2-005"),
  q7("W2-005", "the WEB quotation at 2:27 is exact (MEASURED, s05_web_c6.py with rev_lib.load_web_clean); the 2:27 departure line is copied verbatim from rev_web_departures.v1.json (MEASURED) and its labels carry no tier (finding); the RP/SBLGNT wording and verse division at 2:27/2:28 are disclosed")],
 "W2-006": [
  "onset 2:29/3:1: HEARING at 2:29; %s at 3:1, which has a mid-verse RP pilcrow at [48] and no verse-start one (MEASURED). close 3:6/3:7: %s at 3:6, LETTER_OPENING at 3:7 with a verse-start RP pilcrow (MEASURED); both sides argued" % (", ".join(C14["W2-006"][0]), ", ".join(C14["W2-006"][1])),
  "the eight family hits in 3:1-3:6 (the letter families and OIDA at 3:1, REPENT 3:3, VICTOR 3:5, HEARING 3:6) are named (MEASURED)",
  NOSPK,
  "C14: first verse 3:1 LETTER_OPENING, last verse 3:6 HEARING; VICTOR at 3:5 is followed by HEARING at 3:6 inside the row (MEASURED)",
  "span equals P08 3:1-3:6; proclamation on the §6 list; both seams graded A (EXTRACTED, §5); high within the evidence; the 3:3/3:4 rival is rejected on the unity of charge and exception (INFERRED), not on count; a length sentence supports the one-row choice (finding)",
  common6("W2-006"),
  q7("W2-006", "no WEB quotation")],
 "W2-007": [
  "onset 3:6/3:7: HEARING at 3:6; %s at 3:7 with a verse-start RP pilcrow and a mid-verse one at [52] (MEASURED). close 3:13/3:14: %s at 3:13, LETTER_OPENING at 3:14 with a verse-start RP pilcrow (MEASURED); both sides argued" % (", ".join(C14["W2-007"][0]), ", ".join(C14["W2-007"][1])),
  "the eight family hits in 3:7-3:13 (letter families 3:7, OIDA 3:8, COMING_SOON 3:11, VICTOR 3:12, HEARING 3:13) are named (MEASURED); the COMING_SOON rival at 3:10/3:11 is weighed",
  NOSPK,
  "C14: first verse 3:7 LETTER_OPENING, last verse 3:13 HEARING; VICTOR at 3:12 is followed by HEARING at 3:13 inside the row (MEASURED)",
  "span equals P09 3:7-3:13; proclamation on the §6 list; both seams graded A (EXTRACTED, §5); high within the evidence; the rival's rejection names the formulas that follow 3:11 and a 'three-verse tail', the count being descriptive beside that reason; a length sentence supports the one-row choice (finding)",
  common6("W2-007"),
  q7("W2-007", "no WEB quotation; the 3:11 reading is tiered INFERRED (finding)")],
 "W2-008": [
  "onset 3:13/3:14: HEARING at 3:13; %s at 3:14 with a verse-start RP pilcrow and a mid-verse one at [50] (MEASURED); AMEN stands later in 3:14, which C1 limit (c) does not bar. close 3:22/4:1: HEARING at 3:22; 4:1 holds KAI_IDOU, VISION and VISION_META_TAUTA and no RP pilcrow (MEASURED); both sides argued, and the first-person narrative verb of 4:1 is named as the end signal of the speech opened at 1:17" % ", ".join(C14["W2-008"][0]),
  "the nine family hits in 3:14-3:22 (AMEN, GRAPSON, LETTER_COMMISSION, LETTER_OPENING, TADE_LEGEI 3:14; OIDA 3:15; REPENT 3:19; VICTOR 3:21; HEARING 3:22) are named (MEASURED); AMEN at 3:14 is described as a title of the speaker that closes nothing, as §2 records",
  NOSPK + "; the speech's end at 4:1 is argued from a narrative verb in the first person (§8 rule 6)",
  "C14: first verse 3:14 LETTER_OPENING, last verse 3:22 HEARING; VICTOR at 3:21 is followed by HEARING at 3:22 inside the row (MEASURED); 4:1 begins part W3 and P11",
  "span equals P10 3:14-3:22; proclamation on the §6 list; P10 may take up to three rows (EXTRACTED, §6) and one row is argued from the unity of the argument (INFERRED); both seams graded A (EXTRACTED, §5); medium is not above the evidence; a length sentence frames the choice (finding)",
  common6("W2-008"),
  q7("W2-008", "the WEB quotations at 4:1 and 3:20 are exact (MEASURED, s05_web_c6.py)")],
}
rows_checked = [{"row_id": d, "checks": [{"step": S[i], "result": chk[d][i]} for i in range(7)]} for d in R]
fid = {}
for f in F: fid.setdefault(f["row_id"], []).append(f["id"])
with open(W + r"\items.jsonl", "w", encoding="utf-8", newline="\n") as fh:
    for rc in rows_checked:
        fh.write(json.dumps({"reviewer_id": "L1", "execution_id": EXEC, "rows_sha256": ROWS_SHA, "pins": "work/pins_report.json 25 of 25", "unit": rc["row_id"], "checks": rc["checks"], "findings": [f for f in F if f["row_id"] == rc["row_id"]], "accepted": False}, ensure_ascii=False) + "\n")
with open(W + r"\cursor.json", "w", encoding="utf-8", newline="\n") as fh:
    json.dump({"next": "DONE", "saved": len(rows_checked)}, fh)

def tool_out(fn):
    try: return open(W + "\\" + fn, encoding="utf-8-sig").read()
    except Exception: return ""
post = {}
for fn in ("out_suite_corr.txt", "out_cite_corr.txt", "out_marks_corr.txt", "out_partval_corr.txt", "out_tiling_corr.txt"):
    t = tool_out(fn)
    st = re.findall(r'"(?:hard_status|status|verdict)": "(\w+)"', t)
    post[fn] = st[-1] if st else "NOT_RUN"
_st = tool_out("out_suite_corr.txt")
_pc = re.findall(r'"(citation_sweep|web_quotes|refs_mirror|mark_symmetry|universals|ngram7|cap_sweep|register|role_tokens|placeholders)": "(\w+)"', _st)
_tf = re.search(r'"triage_flags": (\d+)', _st)
class _R:
    def group(self, i): return ", ".join("%s %s" % x for x in _pc) + "; triage_flags %s" % (_tf.group(1) if _tf else "?")
regs = _R() if _pc else None
tool_runs = [
 {"tool": "work/s01_pins.py", "args": "(none)", "rc": 0, "result": "25 of 25 pinned digests matched; rows copied to work/W2_rows.jsonl with the pinned digest"},
 {"tool": "Rev/tools/run_validator_suite.py", "args": "work/W2_rows.jsonl", "rc": 0, "result": "hard_status GREEN, dead_members none; citation_sweep, web_quotes, refs_mirror, mark_symmetry, universals, ngram7, cap_sweep, role_tokens, placeholders GREEN; greek_normalize_dryrun ok=142 fixed=0 defects=0; register FLAGS, 266 triage flags (governance_tooling 197, staged_file_stem 69: file names in row prose)"},
 {"tool": "Rev/tools/check_tiling.py", "args": "work/W2_rows.jsonl --range Rev.2.1-Rev.3.22", "rc": 0, "result": "GREEN; 51 of 51 verses covered by 8 decisions; 0 problems"},
 {"tool": "Rev/tools/citation_sweep.py", "args": "work/W2_rows.jsonl", "rc": 0, "result": "GREEN; 0 problems, 0 nfd_degraded, 0 sbl_sigla_stripped, 0 web_footnote_quote_warns, 0 zone_ref_warns"},
 {"tool": "Rev/tools/check_marks.py", "args": "work/W2_rows.jsonl", "rc": 0, "result": "GREEN; rows_checked 8, rows_citing_marks 8, 0 flags, 0 warns"},
 {"tool": "Rev/writer_lanes/_validate_writer_part_rev.py", "args": "work/W2_rows.jsonl --part W2", "rc": 0, "result": "verdict GREEN; 0 problems; 13 warnings, all T3B-2 dotted pairs in boundary_evidence_refs, each hand-inspected as a WARRANT-rival seam-pair token (1.20/2.1, 2.3/2.4, 2.9/2.10, 2.13/2.14, 2.23/2.24 twice, 2.25/2.26 twice, 2.19/2.20, 3.3/3.4, 3.10/3.11, 3.19/3.20, 3.18/3.19), not a decimal"},
 {"tool": "work/s02_show.py", "args": "keys; 0..7", "rc": 0, "result": "8 rows, 23 fields each; rows dumped to work/rows_dump.txt for reading"},
 {"tool": "work/s03_probe.py", "args": "(none)", "rc": 0, "result": "structures of pmarks_Rev.json, rev_device_inventory.json (39 _PAIRS sets), rev_web_departures.v1.json (9 entries); the three ruling keys written to work/rulings_keys.txt"},
 {"tool": "work/s04_analyze.py", "args": "(none)", "rc": 0, "result": "142 Greek runs, 0 not byte-exact in the cited verse; marks per row equal the rows' disclosures; family hits per row against observed_substrate_signals: 1 unnamed (COMING_SOON 2:16 in W2-003); 'wj' occurs 0 times in Rev_web_clean.txt; W2-005's departure line is a verbatim substring of rev_web_departures.v1.json Rev.2.27; lexicon scan clean"},
 {"tool": "work/s05_web_c6.py", "args": "(none)", "rc": 0, "result": "3 WEB quotations (2:27, 4:1, 3:20) exact in rev_lib.load_web_clean verses; 1:20 carries no RP or WEB paragraph start"},
 {"tool": "work/s06_build.py", "args": "copy, then final", "rc": 0, "result": "%d findings; every exact_correction applied once to work/W2_rows_corrected.jsonl; RP quotes at difference verses not byte-contiguous in SBLGNT: %d, of them %d differ only in case and %d in wording, %d of these undisclosed" % (len(F), len(c6), len(c6) - len(c6_wording), len(c6_wording), len(c6_undisclosed))},
 {"tool": "suite members on a first corrected copy (run_validator_suite.py, check_marks.py, _validate_writer_part_rev.py --part W2, citation_sweep.py, check_tiling.py)", "args": "work/W2_rows_corrected.jsonl, first build", "rc": 1, "result": "check_marks FLAGS 3 (false_mark_absence_claim at 2:1 and 3:1 on three trial denial rewrites 'A verse-start RP pilcrow is absent at ...'), universals FLAGS 4 (the same three 'absent' plus 'longest' in a trial W2-008 text), part validator RED once (C9: a trial W2-005 clause after a semicolon read as untiered); hard_status GREEN, citation_sweep and tiling GREEN; the three denial rewrites were withdrawn and the two trial texts reworded before the run below"},
 {"tool": "suite members on a first corrected copy (run_validator_suite.py, check_marks.py, _validate_writer_part_rev.py --part W2, citation_sweep.py, check_tiling.py)", "args": "work/W2_rows_corrected.jsonl, first build", "rc": 1, "result": "check_marks FLAGS 3 (false_mark_absence_claim at 2:1 and 3:1 on three trial denial rewrites 'A verse-start RP pilcrow is absent at ...'), universals FLAGS 4 (the same three 'absent' plus 'longest' in a trial W2-008 text), part validator RED once (C9: a trial W2-005 clause after a semicolon read as untiered); hard_status GREEN, citation_sweep and tiling GREEN; the three denial rewrites were withdrawn and the two trial texts reworded before the run below"},
 {"tool": "Rev/tools/run_validator_suite.py", "args": "work/W2_rows_corrected.jsonl", "rc": 0, "result": "post-correction hard_status %s; members: %s" % (post["out_suite_corr.txt"], regs.group(1) if regs else "NOT_RUN")},
 {"tool": "Rev/tools/citation_sweep.py", "args": "work/W2_rows_corrected.jsonl", "rc": 0, "result": "post-correction status %s" % post["out_cite_corr.txt"]},
 {"tool": "Rev/tools/check_marks.py", "args": "work/W2_rows_corrected.jsonl", "rc": 0, "result": "post-correction status %s" % post["out_marks_corr.txt"]},
 {"tool": "Rev/writer_lanes/_validate_writer_part_rev.py", "args": "work/W2_rows_corrected.jsonl --part W2", "rc": 0, "result": "post-correction verdict %s" % post["out_partval_corr.txt"]},
 {"tool": "Rev/tools/check_tiling.py", "args": "work/W2_rows_corrected.jsonl --range Rev.2.1-Rev.3.22", "rc": 0, "result": "post-correction status %s" % post["out_tiling_corr.txt"]},
]
ta = [{"target": "2:1-3:22 seven proclamations: the seven-part formula as the tier-1 seam law",
       "rows": list(R), "follows_disposition": bool(c14_ok),
       "evidence": [
        "C14 MEASURED (s06_build.py on the rows and the LETTER_OPENING and HEARING pairs of rev_device_inventory.json): each of P04 to P10 has its first row opening at 2:1, 2:8, 2:12, 2:18, 3:1, 3:7, 3:14 and its last row ending at 2:7, 2:11, 2:17, 2:29, 3:6, 3:13, 3:22; result %s" % c14_ok,
        "families standing in all seven proclamations (MEASURED, s06_build.py over the 39 _PAIRS sets): %s; in some: %s; this agrees with §2 ruling 1's count of OIDA and VICTOR in all seven, ALLA_ECHO in three and REPENT in four (EXTRACTED)" % (", ".join(all7), ", ".join(some)),
        "grades EXTRACTED from book_strategy_Rev.md §5: P04 B (1:20/2:1), P05 to P10 A; REPORTED as to their truth",
        "no row straddles an internal parent seam (2:7/2:8, 2:11/2:12, 2:17/2:18, 2:29/3:1, 3:6/3:7, 3:13/3:14); P07 alone takes two rows, split at 2:23/2:24 on INFERRED signals; no row ends on a VICTOR verse that a HEARING verse follows (MEASURED)",
        "the disposition is followed in the rows' seams; the findings of this lane concern reasons, tiers and wording inside the rows, not the C14 shape"]}]
summ = {"defects": sum(f["kind"] == "DEFECT" for f in F), "concerns": sum(f["kind"] == "CONCERN" for f in F),
        "by_tier": {t: sum(f["tier"] == t for f in F) for t in ("byte", "row", "tier", "wording")}}
deliv = {"attempt_id": "rev_review_l1_w2_a1", "execution_id": EXEC, "book": "Rev", "lane": "L1", "part": "W2",
 "model_ordered": "claude-opus-5-5",
 "rows_file": {"path": "Rev/writer_landed/W2/W2_rows.jsonl", "sha256": ROWS_SHA},
 "rows_reviewed": list(R), "findings": F, "rows_checked": rows_checked, "target_answers": ta, "tool_runs": tool_runs,
 "greek_collation": {"strings_checked": 0, "all_found": False, "method": ""},
 "summary": summ,
 "unresolved_uncertainty": [
  {"what": "Once the verse-count reasons are struck, the P07 split at 2:23/2:24 rests on two INFERRED signals (the closing clause of 2:23 and the turn to new addressees at 2:24), with no family on either verse and no RP verse-start pilcrow at 2:24 (MEASURED); the one-row rival 2:18-2:29 is bounded by LETTER_OPENING and HEARING.", "why_it_matters": "whether medium stands for W2-004 and W2-005, or the one-row rival is preferred, is a BOSS question this lens does not settle"},
  {"what": "§2 gives OIDA the role 'a row onset only in the longer ones' (EXTRACTED); neither P07's nor P10's rows weigh an OIDA onset rival (2:18/2:19, 3:14/3:15).", "why_it_matters": "such a rival leaves a one-verse commission row the §6 guidance does not list (INFERRED); the strategy's wording may need a ruling on what an OIDA row onset means"},
  {"what": "W2-001 (2:1), W2-005 and W2-006 (3:1) deny with 'No verse-start pilcrow at ...', a form outside T3B's denial list ('no pilcrow', 'no RP pilcrow', ..., '<mark> is absent'; t3_ruling_t3b.json, EXTRACTED). The listed forms are false or flagged at 2:1 and 3:1, which carry mid-verse RP pilcrows at [41] and [48] (pmarks_Rev.json): a trial rewrite 'A verse-start RP pilcrow is absent at ...' drew check_marks false_mark_absence_claim three times and universals 'absent' three times (MEASURED on work/W2_rows_corrected.jsonl, first build).", "why_it_matters": "the T3B denial list has no tool-safe form for a verse with a mid-verse mark and no verse-start mark; the writer's wording is left standing and the gap goes to the binding's next version"},
  {"what": "W2-001 (2:1), W2-005 and W2-006 (3:1) deny with 'No verse-start pilcrow at ...', a form outside T3B's denial list ('no pilcrow', 'no RP pilcrow', ..., '<mark> is absent'; t3_ruling_t3b.json, EXTRACTED). The listed forms are false or flagged at 2:1 and 3:1, which carry mid-verse RP pilcrows at [41] and [48] (pmarks_Rev.json): a trial rewrite 'A verse-start RP pilcrow is absent at ...' drew check_marks false_mark_absence_claim three times and universals 'absent' three times (MEASURED on work/W2_rows_corrected.jsonl, first build).", "why_it_matters": "the T3B denial list has no tool-safe form for a verse with a mid-verse mark and no verse-start mark; the writer's wording is left standing and the gap goes to the binding's next version"},
  {"what": "chunk_index_in_book runs 1 to 8 on rows that open at 2:1; whether the field is part-local is not checkable blind (W1's rows are not pinned: UNAVAILABLE). The part validator passed it.", "why_it_matters": "a book-level index would need renumbering at merge"},
  {"what": "The register member FLAGS 266 file names in row prose (rev_device_inventory.json, book_strategy_Rev.md, pmarks_Rev.json, Rev_rp.txt and others) that §8 rule 3 requires beside EXTRACTED.", "why_it_matters": "a triage flag that the binding strategy itself causes; a tool-versus-strategy question, not a row defect"},
  {"what": "RP quotes at RP/SBLGNT difference verses that are not byte-contiguous in SBLGNT: %d; %d differ only in letter case (edition capitals), %d in wording, and every wording case carries its sbl: disclosure (%d undisclosed) (MEASURED, s06_build.py).", "why_it_matters": "the original-language lens owns the Greek; this lens records only that no form claim here rests on an undisclosed difference"}  ],
 "e19_selfreport": "This lane ran no listing and no glob: no directory listing, no existence check, no Glob tool, no Grep or Read on a directory and no shell wildcard; every file was opened by its exact path from the brief or in this lane's own work directory.",
 "limit": "one lens; candidate-only, non-authorizing research review"}
for u in deliv["unresolved_uncertainty"]:
    if u["what"].startswith("RP quotes at RP/SBLGNT"):
        u["what"] = u["what"] % (len(c6), len(c6) - len(c6_wording), len(c6_wording), len(c6_undisclosed))
n, bad = collate(deliv)
deliv["greek_collation"] = {"strings_checked": n, "all_found": not bad,
   "method": "work/s06_build.py collate(): every Greek-script run in every string of this deliverable, bound to the nearest following (rp:Rev.C.V) or (sbl:Rev.C.V) cite or to its entry's rp:/sbl: prefix, tested as an exact substring of that verse line in Rev_rp.txt or Rev_sbl.txt"}
if bad: print("COLLATION BAD", bad[:5])
txt = json.dumps(deliv, ensure_ascii=False, indent=1) + "\n"
assert "\r" not in txt
open(OUT + r"\lens_L1_W2.json", "w", encoding="utf-8", newline="\n").write(txt)
print("findings", len(F), summ, "collation", n, not bad, "c14", c14_ok, "post", post, "c6", len(c6), len(c6_wording), len(c6_undisclosed))
print("sha256", hashlib.sha256(txt.encode("utf-8")).hexdigest())
