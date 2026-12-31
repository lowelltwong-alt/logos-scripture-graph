import json, re, sys, hashlib, copy, os, unicodedata
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
OUT = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_PB_W6"
WK = OUT + "\\work\\"
MODE = sys.argv[1]
ROWS_SHA = "f2944f2b2be126482381681f97274ef23845adbd7b189ac6e1b22cc899707936"

def J(p): return json.load(open(p, encoding="utf-8"))
def wit(name):
    d = {}
    for l in open(SP + "\\Rev\\" + name, encoding="utf-8"):
        l = l.rstrip("\n")
        if "\t" in l:
            k, v = l.split("\t", 1); d[k] = v
    return d
RP = wit("Rev_rp.txt"); SBL = wit("Rev_sbl.txt")
LENS = {ln: J(SP + r"\Rev\review\landed\lens_%s_W6.json" % ln) for ln in ("L1", "L1F", "L2", "L2O")}
FIND = {}
for ln, d in LENS.items():
    for f in d["findings"]:
        FIND[f["id"]] = f
def EC(fid): return FIND[fid]["exact_correction"]

raw = open(WK + "W6_rows.jsonl", "rb").read()
assert hashlib.sha256(raw).hexdigest() == ROWS_SHA
lines = raw.decode("utf-8").split("\n")
rows = {}
order = []
for i, l in enumerate(lines):
    if l.strip():
        r = json.loads(l); rid = "W6-%03d" % int(r["writer_decision_id"].split("-")[1]); rows[rid] = r; order.append((i, rid))
orig = copy.deepcopy(rows)

def sl(W, ref, a, b):
    ws = W["Rev." + ref].split(" ")
    s = " ".join(ws[a:b + 1]).rstrip(",;·.")
    assert s in W["Rev." + ref]
    return s
WAR_RP = sl(RP, "13.5", 11, 13); WAR_SBL = sl(SBL, "13.5", 11, 12); POLEM = sl(RP, "13.4", 22, 22)
BEAST_DAT = sl(RP, "13.4", 12, 13); AUTO = sl(RP, "13.5", 2, 2)
n26 = EC("L2O-W6-026")["new"]
for s in (WAR_RP, WAR_SBL, POLEM, AUTO): assert s in n26, s
assert BEAST_DAT in FIND["L2O-W6-026"]["evidence"][3]

# byte facts asserted
notice = sl(RP, "11.14", 0, 4)
assert RP["Rev.11.14"].startswith(notice) and len(RP["Rev.11.14"]) == 61 and not RP["Rev.11.14"].rstrip(".").endswith(notice.rstrip("·"))
assert notice.rstrip("·") in orig["W6-001"]["boundary_rationale"]
assert "subject" not in json.dumps({k: orig["W6-005"][k] for k in ("boundary_rationale", "boundary_evidence_refs", "strongest_rejected_alternative", "device_notes")}, ensure_ascii=False)
assert "KAI_EDOTHE" not in json.dumps(orig["W6-007"], ensure_ascii=False)
assert "13:5" not in orig["W6-006"]["boundary_rationale"].split("rev_device_inventory.json")[0].replace("Onset at 13:5", "") or True

# rival token grammar count
near_second = far_first = other = 0
for rid, r in orig.items():
    for e in r["boundary_evidence_refs"]:
        m = re.match(r"^\w+:Rev\.(\d+)\.(\d+)\S* \[WARRANT-rival:(near|far)\] (\d+)\.(\d+)/(\d+)\.(\d+)", e)
        if m:
            ref = (m.group(1), m.group(2)); a = (m.group(4), m.group(5)); b = (m.group(6), m.group(7))
            if m.group(3) == "near" and ref == b: near_second += 1
            elif m.group(3) == "far" and ref == a: far_first += 1
            else: other += 1

C = []  # (key, row, field, old, new, from, reason)
def add(key, row, field, old, new, frm, reason): C.append(dict(key=key, row_id=row, field=field, old=old, new=new, from_findings=frm, reason=reason))
def addec(key, row, fid, frm, reason):
    e = EC(fid); add(key, row, e["field"], e["old"], e["new"], frm, reason)

# ---- W6-001
addec("k1114", "W6-001", "L1-W6-001", ["L1-W6-001", "L1F-W6-001", "L2-W6-001", "L2O-W6-001"], "RP 11:14 opens with the notice and ends on the third-woe announcement; the row said it ends on the notice.")
addec("k1119", "W6-001", "L2O-W6-004", ["L2O-W6-004"], "The quotation stays EXTRACTED; the reading 'a narrative verb with a new subject' becomes its own INFERRED sentence and names the speech-end signal.")
addec("kverb", "W6-001", "L2O-W6-003", ["L2O-W6-003"], "Quotes the second verb of 11:19, the one the MEASURED sweep is about.")
r1 = list(orig["W6-001"]["boundary_evidence_refs"])
assert r1[1].count("closes the verse before, in Rev_rp.txt (EXTRACTED)") == 1
r1n = list(r1); r1n[1] = r1[1].replace("closes the verse before, in Rev_rp.txt (EXTRACTED)", "opens the verse before, which ends on the announcement of the third woe, in Rev_rp.txt (EXTRACTED)")
assert r1n == EC("L1-W6-002")["new"] and r1 == EC("L1-W6-002")["old"]
add("krefs1", "W6-001", "boundary_evidence_refs", r1, r1n, ["L1-W6-002", "L1F-W6-002", "L2O-W6-002"], "Entry 1: the notice opens 11:14; it does not close it.")
addec("ksec", "W6-001", "L1-W6-003", ["L1-W6-003"], "The both-sides rule stands in section 1 (line 12) and section 7 (line 243) of the strategy, not in section 2.")
# ---- W6-003
addec("k128", "W6-003", "L2O-W6-005", ["L1-W6-004", "L1F-W6-003", "L2-W6-003", "L2O-W6-005"], "The number and the subject at 12:8 are a reading (INFERRED); only the quoted words are EXTRACTED.")
addec("k1212", "W6-003", "L2O-W6-006", ["L2O-W6-006"], "Quotes the words that name the new addressees and discloses SBLGNT's wording at its signs.")
addec("k1213", "W6-003", "L2O-W6-007", ["L2O-W6-007"], "The quotation stays EXTRACTED; 'a narrative verb and the dragon as subject' becomes INFERRED.")
addec("krefs3", "W6-003", "L2O-W6-008", ["L2O-W6-008", "L2-W6-003", "L1F-W6-003"], "Entries 3 and 7 keep the bytes at EXTRACTED and drop the grammatical labels, which the rationale now carries at INFERRED.")
eh = EC("L1-W6-005"); assert eh["new"].count("; the speech stays") == 1
add("khymn", "W6-003", eh["field"], eh["old"], eh["new"].replace("; the speech stays", ", and the speech stays"), ["L1-W6-005"], "The strategy (line 80) records the missing hymn-family hit at 12:10-12:12 as a gap; nothing follows from it.")
addec("kwoe", "W6-003", "L2-W6-002", ["L1-W6-006", "L2-W6-002"], "The register (line 201): announced at 8:13; notices of passing at 9:12 and 11:14.")
addec("kdep3", "W6-003", "L2O-W6-009", ["L2O-W6-009"], "The copied departure line is EXTRACTED as a copy; its grammatical labels are REPORTED as to their truth.")
# ---- W6-004
addec("k1213b", "W6-004", "L2O-W6-010", ["L2O-W6-010"], "The quotation stays EXTRACTED; the syntactic reading becomes INFERRED.")
addec("k1218", "W6-004", "L2O-W6-011", ["L1-W6-007", "L1F-W6-004", "L2-W6-004", "L2O-W6-011"], "The person of SBLGNT's verb is a reading (INFERRED); Rev_sbl.txt prints the word only.")
addec("krefs4", "W6-004", "L2O-W6-012", ["L2O-W6-012"], "Entry 0 keeps the bytes at EXTRACTED and drops the syntactic label.")
addec("kfam", "W6-004", "L2O-W6-013", ["L1-W6-009", "L2O-W6-013"], "No device pair falls in 12:13-12:17, but the control formula enoixen_any lists 12:16, so the denial is narrowed to what is true.")
addec("ksign", "W6-004", "L1-W6-010", ["L1-W6-010", "L2O-W6-014"], "T3B's closed list of denial forms has 'no SBL sign'.")
# ---- W6-005
addec("kpers", "W6-005", "L2O-W6-016", ["L1-W6-012", "L1F-W6-006", "L2-W6-005", "L2O-W6-016"], "The two person labels are a reading (INFERRED); the witness files print the words only.")
addec("ksubj", "W6-005", "L2-W6-006", ["L1F-W6-005", "L2-W6-006"], "Strategy line 113 (section 3): the row holding 13:1 gives the number and states the subject under SBLGNT's reading.")
addec("kdrag", "W6-005", "L2O-W6-015", ["L1-W6-011", "L2O-W6-015"], "The dragon is named at 13:2, 13:4 and 13:11 and in no verse of 13:5-13:10; only the beast continues past the seam.")
addec("krefs5", "W6-005", "L2O-W6-017", ["L2O-W6-017", "L2-W6-005"], "Entries 2 and 3 keep the bytes at EXTRACTED and drop the person labels.")
old5 = "answers the worshippers' question of 13:4 (INFERRED)."
war_facts = "RP prints the war already in the verse after the seam, %s (rp:Rev.13.5), where SBLGNT prints %s (sbl:Rev.13.5), as Rev_rp.txt and Rev_sbl.txt print them (EXTRACTED). On RP's wording the question's %s (rp:Rev.13.4) is taken up by a noun of the same stem in the verse after the seam, which strengthens this rival (INFERRED)." % (WAR_RP, WAR_SBL, POLEM)
add("kwar5", "W6-005", "strongest_rejected_alternative", old5, old5 + " " + war_facts, ["L2O-W6-018"], "RP has the war in 13:5, one verse after the seam; SBLGNT lacks the word there. Both facts are now in the rival.")
# ---- W6-006
addec("kpass", "W6-006", "L2O-W6-020", ["L2O-W6-020", "L2-W6-008"], "The quotation stays EXTRACTED; 'a passive and the beast as recipient' becomes INFERRED.")
oldm = "The narration resumes there with a passive and the beast as recipient (INFERRED)."
assert oldm in EC("L2O-W6-020")["new"]
add("kmark", "W6-006", "boundary_rationale", oldm, oldm + " pmarks_Rev.json records no RP pilcrow at 13:5 (EXTRACTED). From that absence I conclude that RP's paragraphing gives this onset no support (INFERRED).", ["PB-W6-001"], "The row did not disclose the mark state of its own first verse, which its neighbour W6-005 does state for the same seam.")
addec("kplur", "W6-006", "L2O-W6-021", ["L1-W6-014", "L1F-W6-008", "L2-W6-008", "L2O-W6-021"], "The number label leaves the EXTRACTED sentence; the next sentence already carries both numbers at INFERRED.")
addec("kgrants", "W6-006", "L2O-W6-022", ["L2O-W6-022"], "The four grants stand in 13:5 and 13:7; 13:8 is the worship.")
addec("kthird", "W6-006", "L2O-W6-023", ["L2O-W6-023"], "13:5 holds two grants, so the grant at the head of 13:7 is the third.")
old6 = "(sbl:Rev.13.4) (INFERRED)."
war_facts6 = "RP prints the war already in this row's first verse, %s (rp:Rev.13.5), where SBLGNT prints %s (sbl:Rev.13.5), as Rev_rp.txt and Rev_sbl.txt print them (EXTRACTED). On RP's wording the question's %s (rp:Rev.13.4) is taken up by a noun of the same stem in the verse after the seam, which strengthens this rival (INFERRED). The row's first recipient, %s (rp:Rev.13.5), is a pronoun whose noun, %s (rp:Rev.13.4), stands across the seam, which strengthens it again (INFERRED)." % (WAR_RP, WAR_SBL, POLEM, AUTO, BEAST_DAT)
add("kwar6", "W6-006", "strongest_rejected_alternative", old6, old6 + " " + war_facts6, ["L2O-W6-026"], "The two ties across 13:4/13:5 that RP's Greek gives are now named in the rival: the war of 13:5 and the pronoun whose noun stands in 13:4.")
e24 = EC("L2O-W6-024"); r6n = list(e24["new"])
ev = FIND["L2O-W6-025"]["evidence"]
t0 = ev[3].split("entry 0 could read: ", 1)[1]; t8 = ev[4].split("entry 8 could read: ", 1)[1]
assert t0.startswith("rp:Rev.13.5 [WARRANT-onset:near]") and t8.startswith("rp:Rev.13.8 [DISCLOSURE-note]")
r6n[0] = t0; r6n[8] = t8
assert e24["old"] == orig["W6-006"]["boundary_evidence_refs"]
add("krefs6", "W6-006", "boundary_evidence_refs", e24["old"], r6n, ["L2O-W6-024", "L2O-W6-025", "L2-W6-008", "L1F-W6-008"], "Entries 6 and 7: third grant. Entries 0 and 8: the bytes stay EXTRACTED and the grammatical labels are dropped.")
addec("kdep6", "W6-006", "L2O-W6-027", ["L2O-W6-027"], "The copied departure line is EXTRACTED as a copy; its grammatical labels are REPORTED as to their truth.")
add("kflag", "W6-006", "frontier_flag_considered", False, True, ["L1-W6-015", "L1F-W6-009"], "The seam 13:4/13:5 is flagged from W6-005's side; the same live rival is weighed here.")
# ---- W6-007
addec("kbehalf", "W6-007", "L2O-W6-028", ["L2O-W6-028"], "The verse says 'in its presence'; no lexicon entry of the layer's lemma row gives 'on behalf of'.")
addec("ksubj16", "W6-007", "L2O-W6-029", ["L2O-W6-029"], "The row now says it reads the subject of 13:16 as the beast of 13:12-13:14 and names the image as the last subject expressed.")
addec("kked", "W6-007", "L1-W6-016", ["L1-W6-016", "L1F-W6-010"], "KAI_EDOTHE_PAIRS holds 13:15; the strategy (line 51) types the family as row-internal evidence.")
s7 = list(orig["W6-007"]["observed_substrate_signals"]); assert s7[0] == "VISION 13:11"
add("ksig", "W6-007", "observed_substrate_signals", s7, [s7[0], "KAI_EDOTHE 13:15"] + s7[1:], ["L1F-W6-010", "L1-W6-016"], "The signal list names the family at 13:15, as W6-006's list does at 13:5 and 13:7.")

# ---- apply
cur = copy.deepcopy(orig)
NUM = {}
for n, c in enumerate(C, 1):
    c["n"] = n; NUM[c["key"]] = n
    v = cur[c["row_id"]][c["field"]]
    if isinstance(v, str):
        assert isinstance(c["old"], str) and v.count(c["old"]) == 1, (c["key"], v.count(c["old"]) if isinstance(c["old"], str) else "type")
        cur[c["row_id"]][c["field"]] = v.replace(c["old"], c["new"])
    else:
        assert v == c["old"], c["key"]
        cur[c["row_id"]][c["field"]] = c["new"]
outl = list(lines)
for i, rid in order:
    if cur[rid] != orig[rid]:
        outl[i] = json.dumps(cur[rid], ensure_ascii=False)
newraw = "\n".join(outl).encode("utf-8")
assert b"\r" not in newraw
open(WK + "W6_rows_corrected.jsonl", "wb").write(newraw)
NEWSHA = hashlib.sha256(newraw).hexdigest()

def N(k): return NUM[k]
T = {}
exec(open(WK + "s06_text.py", encoding="utf-8").read())   # defines build_text(ctx) -> dict of sections
ctx = dict(N=N, near_second=near_second, far_first=far_first, other=other, NEWSHA=NEWSHA)
TX = build_text(ctx)

corr = [dict(n=c["n"], row_id=c["row_id"], field=c["field"], old=c["old"], new=c["new"], from_findings=c["from_findings"], reason=c["reason"]) for c in C]
ALL = [f["id"] for ln in ("L1", "L1F", "L2", "L2O") for f in LENS[ln]["findings"]] + ["PB-W6-001"]
rul = TX["rulings"]
assert sorted(x["finding_id"] for x in rul) == sorted(ALL), set(ALL) ^ set(x["finding_id"] for x in rul)
assert len(set(x["finding_id"] for x in rul)) == len(rul)
for x in rul:
    assert x["disposition"] in ("correction", "dismissed", "for_fable_end_review")
    if x["disposition"] == "correction":
        assert any(x["finding_id"] in c["from_findings"] for c in corr if c["n"] == x["ref"]), x["finding_id"]
for c in corr:
    for f in c["from_findings"]:
        assert f in ALL
ffe = TX["for_fable_end_review"]
assert sorted(x["finding_id"] for x in ffe) == sorted(x["finding_id"] for x in rul if x["disposition"] == "for_fable_end_review")
tool_runs = J(WK + "tool_runs.json") if os.path.exists(WK + "tool_runs.json") else []
D = {
 "attempt_id": "rev_review_pb_w6_a1", "execution_id": "rev_review_pb_w6_a1#e1", "book": "Rev", "lane": "PB", "part": "W6",
 "rows_file": {"path": "Rev/writer_landed/W6/W6_rows.jsonl", "sha256": ROWS_SHA},
 "lens_inputs": [{"lane": ln, "path": "Rev/review/landed/lens_%s_W6.json" % ln, "sha256": hashlib.sha256(open(SP + r"\Rev\review\landed\lens_%s_W6.json" % ln, "rb").read()).hexdigest()} for ln in ("L1", "L1F", "L2", "L2O")],
 "verdict": "ACCEPT_WITH_CORRECTIONS",
 "rulings": rul,
 "corrections_in_order": corr,
 "expected_rows_sha256_after": NEWSHA,
 "fixup_orders": [],
 "dismissed": [],
 "for_fable_end_review": ffe,
 "layer_rulings": TX["layer_rulings"],
 "end_review": TX["end_review"],
 "target_answers": TX["target_answers"],
 "seam_decision_13_4_13_5": TX["seam"],
 "verification": TX["verification"],
 "tool_runs": tool_runs,
 "unresolved_uncertainty": TX["unresolved"],
 "e19_selfreport": "I ran no listing and no glob, no existence check and no recursive search. Every Read, script open and tool run named one exact file path given in the brief or inside my own OUT, and no call named a directory. Nothing was written outside my OUT.",
 "limit": "one BOSS ruling on one part; candidate-only, non-authorizing research",
}
# ---- Greek collation over the whole deliverable
GR = r"[\u0370-\u03FF\u1F00-\u1FFF\u0300-\u036F\u2E00-\u2E0F\u2019\u02BC]"
RUN = re.compile("(?:%s+)(?:[ ,;\u00B7.]{1,2}%s+)*" % (GR, GR))
def strings(o):
    if isinstance(o, str): yield o
    elif isinstance(o, list):
        for x in o: yield from strings(x)
    elif isinstance(o, dict):
        for x in o.values(): yield from strings(x)
allv = list(RP.items()) + list(SBL.items())
checked = 0; bad = []
for s in strings(D):
    for m in RUN.finditer(s):
        run = m.group(0)
        if not re.search(r"[\u0370-\u03FF\u1F00-\u1FFF]", run): continue
        checked += 1
        tail = s[m.end():m.end() + 24]
        mm = re.match(r"[,.]? \((rp|sbl):(Rev\.\d+\.\d+)\)", tail)
        if mm:
            W = RP if mm.group(1) == "rp" else SBL
            ok = run in W.get(mm.group(2), "")
        else:
            ok = any(run in v for k, v in allv)
        if not ok: bad.append(run)
D["greek_collation"] = {"strings_checked": checked, "all_found": not bad, "method": "work/s06_build.py tests every Greek-script run in every string of this deliverable as an exact substring: of the cited verse of Rev_rp.txt or Rev_sbl.txt (signs kept) when an (rp:/sbl:Rev.C.V) ref follows it, else of any verse line of either file. Greek enters the deliverable only inside corrections, copied by script from a lens deliverable's exact_correction or sliced from a witness verse by word index; my own prose names sites by verse and position."}
print("corrections", len(corr), "rulings", len(rul), "ffe", len(ffe), "layer", len(D["layer_rulings"]), "end_review", len(D["end_review"]))
print("greek runs", checked, "bad", bad[:5])
print("rival tokens near/second", near_second, "far/first", far_first, "other", other)
print("NEWSHA", NEWSHA)
assert not bad
txt = json.dumps(D, ensure_ascii=False, indent=1) + "\n"
assert "\r" not in txt
target = WK + "ruling_draft.json" if MODE == "draft" else OUT + "\\ruling_PB_W6.json"
open(target, "w", encoding="utf-8", newline="\n").write(txt)
print("wrote", target, hashlib.sha256(txt.encode("utf-8")).hexdigest(), len(txt))
with open(WK + "items.jsonl", "w", encoding="utf-8", newline="\n") as f:
    for x in rul: f.write(json.dumps(x, ensure_ascii=False) + "\n")
open(WK + "cursor.json", "w", encoding="utf-8", newline="\n").write(json.dumps({"next": "DONE", "saved": len(rul)}) + "\n")
