# Lane L1F W2 build: findings with exact corrections (validated), a patched private copy for tool tests,
# then the saved items, the cursor and the deliverable. Greek is never typed here: every Greek string is
# sliced from a witness file, the inventory or a row and asserted to be an exact substring of its verse line.
import copy
import hashlib
import importlib.util
import json
import re
import sys

sys.dont_write_bytecode = True
MODE = sys.argv[1]
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
SPREV = SP + r"\Rev"
OUT = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_L1F_W2"
WORK = OUT + "\\work"
ROWS_SHA = "e0df9368edd03594eeaffa26d6cc305d6b027774ecf28995341ff390e8b53526"
ATTEMPT, EXEC = "rev_review_l1f_w2_a1", "rev_review_l1f_w2_a1#e1"

spec = importlib.util.spec_from_file_location("rev_lib", SPREV + r"\tools\rev_lib.py")
rev_lib = importlib.util.module_from_spec(spec)
sys.modules["rev_lib"] = rev_lib
spec.loader.exec_module(rev_lib)
W = rev_lib.load_witnesses()
RP, SBL, WEB = W["rp"], W["sbl"], W["web"]
raw = open(WORK + "\\W2_rows.jsonl", "rb").read()
assert hashlib.sha256(raw).hexdigest() == ROWS_SHA
lines = [x for x in raw.decode("utf-8").split("\n") if x.strip()]
rows = [json.loads(x) for x in lines]
BY = {r["decision_id"]: r for r in rows}
inv = json.load(open(SPREV + "\\rev_device_inventory.json", encoding="utf-8"))
strategy = open(SPREV + "\\book_strategy_Rev.md", encoding="utf-8").read()
STRAT_LINES = strategy.split("\n")
PUNCT = ",.;\u00b7\u0387"
SIG = "\u2e00\u2e01\u2e02\u2e03\u2e04\u2e05"
G = "[\u0370-\u03ff\u1f00-\u1fff\u0300-\u036f]"
RUN = re.compile("(?:[%s]*%s+\u2019?(?:[,\u00b7;.]?[ ](?=[%s]*%s))?)+" % (SIG, G, SIG, G))
LEAD = re.compile(r"^(web|rp|sbl):Rev\.(\d+)\.(\d+)")
AFTER = re.compile(r"\s*\((web|rp|sbl):Rev\.(\d+)\.(\d+)\)")


def tok(src, c, v, i, j):
    s = " ".join(src[(c, v)].split(" ")[i:j]).rstrip(PUNCT)
    assert s and s in src[(c, v)], (c, v, i, j)
    return s


def rpc(c, v, i, j):
    return "%s (rp:Rev.%d.%d)" % (tok(RP, c, v, i, j), c, v)


def sq(text):
    """A strategy quotation: asserted verbatim in book_strategy_Rev.md; returns it with its line number."""
    assert text in strategy, text
    n = [i for i, ln in enumerate(STRAT_LINES, 1) if text in ln]
    return "book_strategy_Rev.md line %d: '%s'" % (n[0], text)


R14 = sq("Length and balance are never reasons.")
G6 = sq("A row is a literary unit and never a verse count; length and balance license nothing. As guidance only: most rows should run from three to nine verses.")
G6B = sq("A proclamation of four to seven verses is one row or two; the two longest (P07, P10) may take three.")
R3 = sq("Give each denial its own sentence.")
R3B = sq("EXTRACTED (name the file)")
R6 = sq("A change of person or addressee inside a speech that goes on (12:12) ends nothing by itself.")
RUL1 = sq("A proclamation runs from its commission verse to its hearing verse.")
TEXTURE = sq("Texture signals (KAI_IDOU, KAI_EDOTHE, NATIONS_LIST, THEOPHANY_CATALOGUE, COMING_SOON, SEAL_ERCHOU, the hode sayings) never open a parent.")
HOWTO = "Where RP and SBLGNT disagree on a hit, quote RP (primary) and disclose the SBLGNT reading; never prefer one."
assert HOWTO in inv["how_these_are_used"]
cs = inv["formulae"]["coming_soon_any"]
dis = [d for d in cs["witness_disagreements"] if d["verse"] == "Rev.2.5"][0]
assert dis["rp"] is True and dis["sbl"] is False
CSQ = dis["rp_quote"]
assert CSQ in RP[(2, 5)] and CSQ in RP[(2, 16)] and CSQ not in SBL[(2, 5)]
csc = inv["citation_sweep_constants"]
assert [2, 16] in csc["COMING_SOON_PAIRS"] and [2, 5] in csc["COMING_SOON_PAIRS"]
first_word = CSQ.split(" ")[0]
sbl_toks = SBL[(2, 5)].split(" ")
k = sbl_toks.index(first_word)
SBLQ = tok(SBL, 2, 5, k, k + 2)
assert SBLQ[len(first_word) + 1] in SIG

F = []


def add(row_id, field, kind, tier, evidence, corr=None, why=None):
    f = {"id": "L1F-W2-%03d" % (len(F) + 1), "row_id": row_id, "field": field, "kind": kind, "tier": tier, "evidence": evidence,
         "exact_correction": corr}
    if corr is None:
        f["no_correction_reason"] = why
    F.append(f)
    return f["id"]


def strcorr(row_id, field, old, new):
    cur = BY[row_id][field]
    assert cur.count(old) == 1, (row_id, field, cur.count(old), old[:50])
    assert old != new
    return {"field": field, "old": old, "new": new}


def listcorr(row_id, field, new):
    assert BY[row_id][field] != new
    return {"field": field, "old": copy.deepcopy(BY[row_id][field]), "new": new}


def sent(row_id, field, pattern):
    m = re.findall(pattern, BY[row_id][field])
    assert len(m) == 1, (row_id, field, pattern, len(m))
    return m[0]


# ---- W2-001
refs = copy.deepcopy(BY["W2-001"]["boundary_evidence_refs"])
i5 = [i for i, e in enumerate(refs) if e.startswith("rp:Rev.2.5 [DISCLOSURE-device] REPENT")]
assert len(i5) == 1 and refs[i5[0]].count("with COMING_SOON later in the verse, per") == 1
old_entry = refs[i5[0]]
refs[i5[0]] = old_entry.replace("with COMING_SOON later in the verse, per", "with COMING_SOON %s later in the verse, a hit in RP and not in SBLGNT, per" % CSQ)
refs.insert(i5[0] + 1, "sbl:Rev.2.5 [DISCLOSURE-note] SBLGNT reads %s at a sign, without the word that closes the RP formula, per Rev_sbl.txt (EXTRACTED)" % SBLQ)
ID_CS5 = add("W2-001", "boundary_evidence_refs", "CONCERN", "wording", [
    "rev_device_inventory.json formulae.coming_soon_any.witness_disagreements holds {verse Rev.2.5, rp true, sbl false, rp_quote %s (rp:Rev.2.5), sbl_quote null} (s3_followup.py section 4): the COMING_SOON hit at 2:5 stands in RP and not in SBLGNT." % CSQ,
    "Rev_sbl.txt Rev.2.5 reads %s (sbl:Rev.2.5), a sign and no further word of the formula; Rev_rp.txt Rev.2.5 reads %s (rp:Rev.2.5) (s4_build.py slices, each asserted a substring of its verse line)." % (SBLQ, CSQ),
    "W2_rows.jsonl W2-001 boundary_evidence_refs[%d] names the device with no RP words and no SBLGNT reading: '%s'; observed_substrate_signals carries 'COMING_SOON 2:5' unqualified." % (i5[0], old_entry),
    "rev_device_inventory.json how_these_are_used: '%s' The device moves no seam of this row (%s), so this is a disclosure gap and not a seam defect." % (HOWTO, TEXTURE),
], listcorr("W2-001", "boundary_evidence_refs", refs))
old = sent("W2-001", "strongest_rejected_alternative", r"The turn reads [^()]+ \(rp:Rev\.2\.4\) \(INFERRED\)\.")
ID_T1 = add("W2-001", "strongest_rejected_alternative", "CONCERN", "tier", [
    "W2_rows.jsonl W2-001 strongest_rejected_alternative: '%s' The words are a slice of Rev_rp.txt Rev.2.4, byte-exact there (s2_checks.py section A: 140 of 140 Greek runs found); a witness reading read from the file is EXTRACTED, and the sentence names no file." % old,
    R3B + " (the tier list of §8 rule 3). The sibling row W2-003 writes the same kind of sentence as 'per Rev_rp.txt and Rev_sbl.txt (EXTRACTED)'. INFERRED here is other than the evidence, in the weaker direction; no fact changes.",
], strcorr("W2-001", "strongest_rejected_alternative", old, old[:-len(" (INFERRED).")] + ", per Rev_rp.txt (EXTRACTED)."))

# ---- W2-002
old = ("Rejected because each half would hold two verses, under the three-to-nine range the granularity guidance gives most rows, per book_strategy_Rev.md (EXTRACTED). "
       "No device family stands at the head of 2:10, per rev_device_inventory.json (EXTRACTED).")
new = "Rejected because no device family stands at the head of 2:10, per rev_device_inventory.json (EXTRACTED)."
ID_L2 = add("W2-002", "strongest_rejected_alternative", "DEFECT", "wording", [
    "W2_rows.jsonl W2-002 strongest_rejected_alternative gives a verse count as the reason against the 2:9/2:10 rival: 'Rejected because each half would hold two verses, under the three-to-nine range the granularity guidance gives most rows, per book_strategy_Rev.md (EXTRACTED).'",
    R14 + " (§8 rule 14).",
    G6 + " (§6): the range is guidance and licenses nothing.",
    "The row's second ground stands by itself: s2_checks.py section C on rev_device_inventory.json citation_sweep_constants prints 'families at 2:10: []' (no family pair at 2:10), so the correction keeps that sentence as the reason and drops the count.",
], strcorr("W2-002", "strongest_rejected_alternative", old, new))
refs = copy.deepcopy(BY["W2-002"]["boundary_evidence_refs"])
ix = [i for i, e in enumerate(refs) if e.endswith("rejected for two-verse halves (INFERRED)")]
assert len(ix) == 1 and refs[ix[0]].startswith("rp:Rev.2.10 [WARRANT-rival:near] 2.9/2.10 split before the commands,")
old_entry = refs[ix[0]]
hv = sorted({tuple(p) for k9, v9 in csc.items() if k9.endswith("_PAIRS") and not k9.endswith("_SBL_ONLY_PAIRS") for p in v9 if (2, 8) <= tuple(p) <= (2, 11)})
assert hv == [(2, 8), (2, 9), (2, 11)], hv
# worded without a negation: the part validator's FXB-F02 arm refuses a denial beside the entry's dotted rival pair
refs[ix[0]] = old_entry.replace("rejected for two-verse halves (INFERRED)", "rejected because the row's device hits stand at 2:8, 2:9 and 2:11, per rev_device_inventory.json (EXTRACTED)")
add("W2-002", "boundary_evidence_refs", "DEFECT", "wording", [
    "Field mirror of %s (the same fact in a second field): W2_rows.jsonl W2-002 boundary_evidence_refs[%d] reads '%s'." % (ID_L2, ix[0], old_entry),
    R14 + " (§8 rule 14).",
    "s2_checks.py section C: 'families at 2:10: []'.",
], listcorr("W2-002", "boundary_evidence_refs", refs))

# ---- W2-003
sig = copy.deepcopy(BY["W2-003"]["observed_substrate_signals"])
assert sig.count("REPENT 2:16") == 1 and not any("COMING_SOON" in s for s in sig)
blob3 = json.dumps(BY["W2-003"], ensure_ascii=False)
assert "COMING_SOON" not in blob3
sig.insert(sig.index("REPENT 2:16") + 1, "COMING_SOON 2:16")
add("W2-003", "observed_substrate_signals", "CONCERN", "wording", [
    "rev_device_inventory.json citation_sweep_constants.COMING_SOON_PAIRS holds [2, 16]; Rev_rp.txt Rev.2.16 reads %s (rp:Rev.2.16), after the REPENT word that heads the verse (s2_checks.py section C: 'W2-003 inventory hits in span: 10 ... in span, not in signals list: [(COMING_SOON, 2:16, family name in prose: False)]')." % CSQ,
    "The family name stands nowhere in row W2-003 (s4_build.py: the string COMING_SOON is absent from the row's JSON), while W2-001 lists 'COMING_SOON 2:5' and W2-007 lists 'COMING_SOON 3:11' and weighs it as its chief rival. Every other inventory pair in the eight spans is listed by its row (60 pairs, 59 listed).",
    TEXTURE + " The hit is mid-verse and bears on no seam of this row; the list is incomplete, and no seam claim is wrong. The refs entry for 2:16 names REPENT only.",
], listcorr("W2-003", "observed_substrate_signals", sig))

# ---- W2-004
ID_CEIL = add("W2-004", "boundary_rationale", "DEFECT", "tier", [
    "W2_rows.jsonl W2-004 boundary_rationale: 'The proclamation runs twelve verses, above the nine-verse ceiling, and the granularity guidance lets this proclamation and the one opening at 3:14 take up to three rows, per book_strategy_Rev.md (EXTRACTED).'",
    G6 + " (§6). The file gives a range as guidance for most rows and no ceiling; the tier EXTRACTED attaches to a limit the file does not state. The same row's strongest_rejected_alternative and row W2-005 write 'nine-verse guidance'.",
], strcorr("W2-004", "boundary_rationale", "above the nine-verse ceiling", "above the nine-verse guidance"))
old = "Rejected because twelve verses exceed the nine-verse guidance and 2:24 carries a clear change of addressee (INFERRED)."
ID_L4 = add("W2-004", "strongest_rejected_alternative", "DEFECT", "wording", [
    "W2_rows.jsonl W2-004 strongest_rejected_alternative gives a verse count as the first reason against the one-row rival for P07: '%s'" % old,
    R14 + " (§8 rule 14). " + G6 + " (§6).",
    "The correction keeps the row's text reason and drops the count; it also drops the word 'clear', because the second person plural already stands on the near side of the seam (finding L1F-W2-%03d)." % (len(F) + 3),
], strcorr("W2-004", "strongest_rejected_alternative", old, "Rejected because 2:24 carries a change of addressee (INFERRED)."))
refs = copy.deepcopy(BY["W2-004"]["boundary_evidence_refs"])
ix = [i for i, e in enumerate(refs) if e.startswith("rp:Rev.2.24-Rev.2.29 [WARRANT-rival:merge]")]
assert len(ix) == 1 and refs[ix[0]].endswith("one row for the twelve verses, above the nine-verse guidance, per book_strategy_Rev.md (EXTRACTED)")
old_entry = refs[ix[0]]
refs[ix[0]] = old_entry.replace("above the nine-verse guidance, per book_strategy_Rev.md (EXTRACTED)", "rejected for the change of addressee at 2:24 (INFERRED)")
add("W2-004", "boundary_evidence_refs", "DEFECT", "wording", [
    "Field mirror of %s (the same fact in a second field): W2_rows.jsonl W2-004 boundary_evidence_refs[%d] reads '%s'." % (ID_L4, ix[0], old_entry),
    R14 + " (§8 rule 14).",
], listcorr("W2-004", "boundary_evidence_refs", refs))
close_near = sent("W2-004", "boundary_rationale", r"Close near side: 2:23 rounds off.*?\(INFERRED\)\.")
ID_SEAM = add("W2-004", "boundary_rationale", "CONCERN", "row", [
    "The internal seam 2:23/2:24 of P07 (close of W2-004, onset of W2-005). W2-004 boundary_rationale: '%s' and then 'Close far side: 2:24 turns with ... to new addressees'; W2-005 boundary_rationale: 'the onset rests on that change of addressee inside the continuing speech'." % close_near,
    "Rev_rp.txt Rev.2.23 ends %s; Rev.2.24 opens %s. Word-study extract W2_word_study.v1.jsonl (s3_followup.py section 6): rp:Rev.2.23:22 P-2DP and rp:Rev.2.23:27 P-2GP, rp:Rev.2.24:0 P-2DP and rp:Rev.2.24:2 V-PAI-1S (each tier REPORTED, src A:REV.csv, decoded by C:TEGMC); the last second person singular before them is rp:Rev.2.20:3 P-2GS and rp:Rev.2.20:5 V-PAI-2S. So the plural address begins on the near side, in the row's own close quotation, and the same pronoun links the two verses across the seam. What 2:24 adds is the particle, the first-person verb and the named group %s." % (rpc(2, 23, 20, 28), rpc(2, 24, 0, 3), rpc(2, 24, 3, 8)),
    "The rows reject the 2:25/2:26 rival because two phrases 'bind the charge to its promise across that verse line', and do not weigh the like link across their own seam.",
    "No device stands at the seam: s2_checks.py section C prints 'families at 2:24: []'; section D prints no RP paragraph start at 2:24 (starts in 1:17..4:2: 2:8 2:12 2:18 3:7 3:14). 'speech formula 2:24' in both rows' observed_substrate_signals is the rows' own label: the §2 legein pattern's hit in 2:24 is the finite form at rp:Rev.2.24:22 (V-PAI-3P, REPORTED), not the first-person verb.",
    R6 + " (§8 rule 6). " + RUL1 + " (§2 ruling 1).",
    "Like turns are kept inside one row elsewhere in the part: W2-002 holds 2:10 with rp:Rev.2.10:12 P-2GP, :16 V-APS-2P and :18 V-FAI-2P between singulars at :1 and :22 (REPORTED, same sources); W2-008 keeps the 3:19/3:20 turn, which it describes as widening the address, because 'the interior turns stay inside one argument to one assembly'. The only ground the rows state that tells P07 from P10 is the verse count (twelve against nine), which §6 and §8 rule 14 bar as a reason (findings %s, %s).".replace("%s, %s", "%s and its mirror") % ID_L4,
    G6B + " (§6): the split is permitted, so the seam may stand as a part of one proclamation, and medium is not above its evidence. What is open is whether the turn at 2:24 carries a row seam once the count is set aside.",
], None, "The remedy is either a merge of W2-004 and W2-005 into one row for P07 (commission verse to hearing verse) or both rows kept with a warrant that discloses the plural of 2:23 and rests on the named group; that is a row decision for the BOSS, no byte of the row is wrong, and a merged row needs prose this lane cannot ground in the bytes alone.")

# ---- W2-005
old = "The row's opening verse belongs to no onset family, so the onset rests on that change of addressee inside the continuing speech, per rev_device_inventory.json (EXTRACTED)."
new = "The row's opening verse belongs to no onset family, per rev_device_inventory.json (EXTRACTED). So the onset rests on that change of addressee inside the continuing speech (INFERRED)."
add("W2-005", "boundary_rationale", "DEFECT", "tier", [
    "W2_rows.jsonl W2-005 boundary_rationale: '%s' One sentence carries a denial and a conclusion under one tier word." % old,
    R3 + " (§8 rule 3).",
    "rev_device_inventory.json supports the denial only (s2_checks.py section C: 'families at 2:24: []'; 2:24 is not in strategy_plan_Rev.json cal_no_onset.verses_web: section F prints 'first in cal_no_onset: False'). The inventory holds no addressee data, so EXTRACTED is stronger than the evidence for the second half, which is the row's inference.",
], strcorr("W2-005", "boundary_rationale", old, new))
old = "A merge with 2:18-2:23 into one twelve-verse row is the other rival, rejected as above the nine-verse guidance, per book_strategy_Rev.md (EXTRACTED)."
new = "A merge with 2:18-2:23 into one twelve-verse row is the other rival, rejected for the change of addressee at 2:24 (INFERRED)."
ID_L5 = add("W2-005", "strongest_rejected_alternative", "DEFECT", "wording", [
    "W2_rows.jsonl W2-005 strongest_rejected_alternative rejects the merge rival on a verse count alone: '%s'" % old,
    R14 + " (§8 rule 14). " + G6 + " (§6).",
    "The correction installs the text reason the row gives elsewhere for this seam; whether that reason carries the seam is finding %s." % ID_SEAM,
], strcorr("W2-005", "strongest_rejected_alternative", old, new))
refs = copy.deepcopy(BY["W2-005"]["boundary_evidence_refs"])
ix = [i for i, e in enumerate(refs) if e.startswith("rp:Rev.2.18-Rev.2.23 [WARRANT-rival:merge]")]
assert len(ix) == 1 and refs[ix[0]].endswith("one twelve-verse row, above the nine-verse guidance, per book_strategy_Rev.md (EXTRACTED)")
old_entry = refs[ix[0]]
refs[ix[0]] = old_entry.replace("above the nine-verse guidance, per book_strategy_Rev.md (EXTRACTED)", "rejected for the change of addressee at 2:24 (INFERRED)")
add("W2-005", "boundary_evidence_refs", "DEFECT", "wording", [
    "Field mirror of %s (the same fact in a second field): W2_rows.jsonl W2-005 boundary_evidence_refs[%d] reads '%s'." % (ID_L5, ix[0], old_entry),
    R14 + " (§8 rule 14).",
], listcorr("W2-005", "boundary_evidence_refs", refs))

# ---- W2-007
old = sent("W2-007", "strongest_rejected_alternative", r"The formula reads [^()]+ \(rp:Rev\.3\.11\) \(INFERRED\)\.")
add("W2-007", "strongest_rejected_alternative", "CONCERN", "tier", [
    "W2_rows.jsonl W2-007 strongest_rejected_alternative: '%s' The words are a slice of Rev_rp.txt Rev.3.11, byte-exact there (s2_checks.py section A); a witness reading read from the file is EXTRACTED, and the sentence names no file." % old,
    R3B + " (the tier list of §8 rule 3). Same case as %s; INFERRED is other than the evidence, in the weaker direction; no fact changes." % ID_T1,
], strcorr("W2-007", "strongest_rejected_alternative", old, old[:-len(" (INFERRED).")] + ", per Rev_rp.txt (EXTRACTED)."))
assert ID_SEAM == "L1F-W2-%03d" % 9 and F[6]["evidence"][2].endswith("(finding L1F-W2-009).")

# ---- patched copy
patched = copy.deepcopy(rows)
PB = {r["decision_id"]: r for r in patched}
for f in F:
    c = f["exact_correction"]
    if c is None:
        continue
    cur = PB[f["row_id"]][c["field"]]
    if isinstance(cur, str):
        assert cur.count(c["old"]) == 1, f["id"]
        PB[f["row_id"]][c["field"]] = cur.replace(c["old"], c["new"])
    else:
        assert cur == c["old"], f["id"]
        PB[f["row_id"]][c["field"]] = c["new"]
style = None
for name, kw in (("default", {}), ("compact", {"separators": (",", ":")})):
    if all(json.dumps(r, ensure_ascii=False, **kw) == ln for r, ln in zip(rows, lines)):
        style = (name, kw)
print("row serialisation reproduced by:", style[0] if style else None)
kw = style[1] if style else {}
with open(WORK + "\\W2_rows_patched.jsonl", "wb") as fh:
    fh.write(("\n".join(json.dumps(r, ensure_ascii=False, **kw) for r in patched) + "\n").encode("utf-8"))
print("findings", len(F), [(f["id"], f["row_id"], f["field"][:12], f["kind"], f["tier"], "corr" if f["exact_correction"] else "null") for f in F])


def collate_text(strings):
    """Every Greek run in the strings: exact substring of the verse line its token cites, else of some RP or SBL verse line."""
    n = tokened = fallback = 0
    bad = []
    for text in strings:
        lead = LEAD.match(text)
        for m in RUN.finditer(text):
            run = m.group(0)
            n += 1
            a = AFTER.match(text, m.end())
            cite = (a.group(1), int(a.group(2)), int(a.group(3))) if a else ((lead.group(1), int(lead.group(2)), int(lead.group(3))) if lead else None)
            if cite and cite[0] in ("rp", "sbl") and run in {"rp": RP, "sbl": SBL}[cite[0]].get((cite[1], cite[2]), ""):
                tokened += 1
            elif any(run in v for v in RP.values()) or any(run in v for v in SBL.values()):
                fallback += 1
            else:
                bad.append(run)
    return n, tokened, fallback, bad


def strings_of(o):
    if isinstance(o, str):
        yield o
    elif isinstance(o, dict):
        for v in o.values():
            yield from strings_of(v)
    elif isinstance(o, list):
        for v in o:
            yield from strings_of(v)


if MODE == "stage":
    rep = json.load(open(WORK + "\\W2_rows.jsonl.validator_report.json", encoding="utf-8"))
    reg = rep["register"]
    print("register by_class:", json.dumps(reg["by_class"], ensure_ascii=False)[:600])
    seen = {}
    for fl in reg["flags"]:
        key = (fl.get("class"), fl.get("rule") or fl.get("term") or fl.get("word") or fl.get("match"))
        seen.setdefault(key, []).append(fl)
    print("register flag keys:", list(reg["flags"][0].keys()))
    for key, its in sorted(seen.items(), key=lambda kv: -len(kv[1]))[:14]:
        print("  ", key, len(its), "|", json.dumps(its[0], ensure_ascii=False)[:330])
    per_row = {}
    for fl in reg["flags"]:
        rid = fl.get("decision_id") or fl.get("row") or fl.get("id")
        per_row[rid] = per_row.get(rid, 0) + 1
    print("register flags per row:", per_row)
    print("collation of the findings so far:", collate_text(list(strings_of(F))))
    sys.exit(0)

# ---------------- final: items, cursor, deliverable
import final_data  # noqa: E402  (this lane's own data module in work\, ASCII only)

prep = json.load(open(WORK + "\\W2_rows_patched.jsonl.validator_report.json", encoding="utf-8"))
ppart = json.load(open(WORK + "\\tool_part_patched.txt", encoding="utf-8"))
orep = json.load(open(WORK + "\\W2_rows.jsonl.validator_report.json", encoding="utf-8"))
opart = json.load(open(WORK + "\\tool_part.txt", encoding="utf-8"))
per_row_runs = {}
for r in rows:
    strs = [r[f] for f in ("boundary_rationale", "strongest_rejected_alternative", "device_notes", "literature_type_guess")] + r["boundary_evidence_refs"] + r["observed_substrate_signals"]
    per_row_runs[r["decision_id"]] = collate_text(strs)
assert sum(v[0] for v in per_row_runs.values()) == 140 and all(not v[3] and v[2] == 0 for v in per_row_runs.values())
ctx = {"runs": {k: v[0] for k, v in per_row_runs.items()}, "ids": {f["id"]: f for f in F}, "CSQ": CSQ,
       "clause_ok": SBL[(2, 28)].startswith(tok(RP, 2, 27, 12, 19)) and RP[(2, 27)].rstrip(PUNCT).endswith(tok(RP, 2, 27, 12, 19)),
       "suite": orep["summary"], "suite_p": prep["summary"], "per_p": {k: (v.get("status") if isinstance(v, dict) else None) for k, v in prep.items()},
       "per_o": {k: (v.get("status") if isinstance(v, dict) else None) for k, v in orep.items()},
       "reg_o": orep["register"]["flag_count"], "reg_p": prep["register"]["flag_count"], "part_p": ppart, "part_o": opart,
       "norm_o": {k: orep["greek_normalize_dryrun"][k] for k in ("ok", "fixed", "defect_count")},
       "norm_p": {k: prep["greek_normalize_dryrun"][k] for k in ("ok", "fixed", "defect_count")}}
assert ctx["clause_ok"]
rows_checked = final_data.rows_checked(ctx)
assert [x["row_id"] for x in rows_checked] == [r["decision_id"] for r in rows] and all(len(x["checks"]) == 7 for x in rows_checked)
summary = {"defects": sum(1 for f in F if f["kind"] == "DEFECT"), "concerns": sum(1 for f in F if f["kind"] == "CONCERN"),
           "by_tier": {t: sum(1 for f in F if f["tier"] == t) for t in ("byte", "row", "tier", "wording")}}
deliv = {"attempt_id": ATTEMPT, "execution_id": EXEC, "book": "Rev", "lane": "L1F", "part": "W2", "model_ordered": final_data.MODEL,
         "rows_file": {"path": "Rev/writer_landed/W2/W2_rows.jsonl", "sha256": ROWS_SHA},
         "rows_reviewed": [r["decision_id"] for r in rows], "findings": F, "rows_checked": rows_checked,
         "target_answers": final_data.target_answers(ctx), "tool_runs": final_data.tool_runs(ctx),
         "greek_collation": None, "summary": summary, "unresolved_uncertainty": final_data.uncertainty(ctx),
         "e19_selfreport": final_data.E19, "limit": "one lens; candidate-only, non-authorizing research review"}
n, tokened, fallback, bad = collate_text([s for k, v in deliv.items() if k != "greek_collation" for s in strings_of(v)])
deliv["greek_collation"] = {"strings_checked": n, "all_found": not bad,
                            "method": "s4_build.py collate_text over every string of this deliverable: each Greek-script run must be an exact substring of the verse line named by the rp: or sbl: token that follows it or leads its entry in Rev_rp.txt or Rev_sbl.txt (%d runs), else of some verse line of Rev_rp.txt or Rev_sbl.txt (%d runs, each a run inside a copied row sentence or list whose token stands further on); not found: %d. No Greek is typed in the scripts: each string is sliced from a witness line, the inventory or a row." % (tokened, fallback, len(bad))}
assert not bad, bad
if MODE == "final":
    fh = open(WORK + "\\items.jsonl", "x", encoding="utf-8", newline="\n")
    fh.close()
    ids = [r["decision_id"] for r in rows]
    for i, rc in enumerate(rows_checked):
        item = {"schema": "l1f_item.v1", "reviewer_id": "L1F", "execution_id": EXEC, "input_identities": {"W2_rows.jsonl": ROWS_SHA}, "row_id": rc["row_id"],
                "checks": rc["checks"], "findings": [f for f in F if f["row_id"] == rc["row_id"]], "status": "complete", "accepted": False}
        with open(WORK + "\\items.jsonl", "a", encoding="utf-8", newline="\n") as fh:
            fh.write(json.dumps(item, ensure_ascii=False) + "\n")
        with open(WORK + "\\cursor.json", "w", encoding="utf-8", newline="\n") as fh:
            fh.write(json.dumps({"next": ids[i + 1] if i + 1 < len(ids) else "DONE", "saved": i + 1}) + "\n")
body = (json.dumps(deliv, ensure_ascii=False, indent=1) + "\n").encode("utf-8")
assert b"\r" not in body
with open(OUT + "\\lens_L1F_W2.json", "wb") as fh:
    fh.write(body)
back = json.loads(open(OUT + "\\lens_L1F_W2.json", "rb").read().decode("utf-8"))
assert back["summary"] == summary and len(back["findings"]) == len(F)
for f in back["findings"]:
    assert (f["exact_correction"] is None) == ("no_correction_reason" in f) and f["evidence"]
print("deliverable sha256", hashlib.sha256(body).hexdigest(), "bytes", len(body), "CR", body.count(b"\r"))
print("summary", summary, "greek", deliv["greek_collation"]["strings_checked"], deliv["greek_collation"]["all_found"], "tokened", tokened, "fallback", fallback)
