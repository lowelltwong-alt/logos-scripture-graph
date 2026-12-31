"""Build lens_L1_W10.json, items.jsonl and cursor.json. Greek in evidence is sliced from the witnesses by word index
and asserted; Greek in corrections is copied from the row strings by replacement. Final collation runs on the output."""
import hashlib, importlib.util, json, re
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
OUT = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_L1_W10"
W = OUT + r"\work"
spec = importlib.util.spec_from_file_location("rev_lib", SP + r"\Rev\tools\rev_lib.py")
rl = importlib.util.module_from_spec(spec); spec.loader.exec_module(rl)
wit = rl.load_witnesses(); RP, SBL = wit["rp"], wit["sbl"]
rows_bytes = open(W + r"\W10_rows.jsonl", "rb").read()
ROWS_SHA = hashlib.sha256(rows_bytes).hexdigest()
assert ROWS_SHA == "a0fb94f416379eb48cf863f73552ec54e6cb1d94fa4bd65ab0bedef72f95e573"
rows = {json.loads(l)["decision_id"]: json.loads(l) for l in rows_bytes.decode("utf-8").splitlines() if l.strip()}

def sl(src, c, v, i, j):
    words = src[(c, v)].split(" ")
    s = " ".join(words[i:j + 1]).strip(" ,.;\u00B7\u0387")
    assert s and s in src[(c, v)], (c, v, i, j, s)
    return s

def RPq(c, v, i, j): return "'%s'" % sl(RP, c, v, i, j)

findings = []
def F(row, field, kind, tier, evidence, old=None, new=None, reason=None, repl=None, idx=None):
    cur = rows[row][field]
    if repl is not None:  # list field: replace substring inside entry idx; old/new = whole lists
        o, n = repl
        assert isinstance(cur, list) and cur[idx].count(o) == 1, (row, field, idx)
        newlist = list(cur); newlist[idx] = cur[idx].replace(o, n)
        corr = {"field": field, "old": cur, "new": newlist}
    elif old is not None:
        if isinstance(cur, str):
            assert cur.count(old) == 1, (row, field, old)
        else:
            assert cur == old, (row, field)
        corr = {"field": field, "old": old, "new": new}
    else:
        corr = None
    f = {"id": "L1-W10-%03d" % (len(findings) + 1), "row_id": row, "field": field, "kind": kind, "tier": tier,
         "evidence": evidence, "exact_correction": corr}
    if corr is None:
        f["no_correction_reason"] = reason
    findings.append(f)

S3 = "s3_check.py (work/s3_check.py) on work/W10_rows.jsonl with rev_device_inventory.json"
# 1 W10-002 observed signals
old_sig = rows["W10-002"]["observed_substrate_signals"]
new_sig = [x if x != "no device family at 21:15 or 21:22" else "no device family at 21:15" for x in old_sig]
new_sig.insert(new_sig.index("no device family at 21:15") + 1, "PANTOKRATOR_TITLE, an evidence family, at 21:22 (the verse after the row)")
F("W10-002", "observed_substrate_signals", "DEFECT", "byte",
  [S3 + ": formula keys at Rev.21.22 in both witnesses are kyrios_ho_theos_ho_pantokrator (family hymn), pantokrator_any (hymn_control) and eidon_any (vision_control); citation_sweep_constants PANTOKRATOR_TITLE_PAIRS holds [21, 22] and family_role gives PANTOKRATOR_TITLE: evidence (MEASURED).",
   "Rev_rp.txt Rev.21.22: " + RPq(21, 22, 11, 12) + " (Robinson-Pierpont, Unlicense); row W10-003 itself names PANTOKRATOR_TITLE at 21:22, so the two rows disagree on the same verse.",
   "No formula key stands at Rev.21.15 (s3_check.py), so the 21:15 half of the signal is right."],
  old=old_sig, new=new_sig)
# 2 W10-003 confidence reasoning
F("W10-003", "boundary_rationale", "DEFECT", "row",
  ["book_strategy_Rev.md §8 rule 9 (binding): conclude nothing from the absence of a pilcrow at a chapter's first verse; §4: that absence counts neither for nor against a seam. Rev.22.1 is chapter 22's first verse and pmarks_Rev.json rp_paragraph_starts holds no Rev.22.1 (EXTRACTED).",
   "The same rationale names PANTOKRATOR_TITLE at Rev.21.22, the onset edge, as an evidence family, so 'neither edge carries a device family' contradicts the row's own sentence; s3_check.py finds no onset_candidate or closing_candidate family key at 21:21, 21:22, 21:27 or 22:1 (MEASURED)."],
  old="Its confidence is lowered because neither edge carries a device family or a mark (INFERRED).",
  new="Its confidence is lowered because neither edge carries an onset or closing family (INFERRED). 21:22 carries no RP pilcrow (EXTRACTED). No pilcrow stands at 22:1, a chapter's first verse, and under book_strategy_Rev.md §8 rule 9 that absence counts neither way (EXTRACTED).")
# 3 W10-003 case count
F("W10-003", "boundary_rationale", "CONCERN", "byte",
  ["Rev_rp.txt Rev.21.10 prints " + RPq(21, 10, 10, 12) + " with a lower-case first word; the capitalised slice the row quotes from Rev.22.1 stands byte-exact in 1 RP verse (Rev.22.1) and in 2 (21:10, 22:1) only after case folding (s3_check.py: byte 1 verse, skeleton 2 verses; MEASURED).",
   "boundary_evidence_refs entry 4 repeats the count ('in 2 RP verses'); strategy §6 states the pair at 21:10 and 22:1 in the lower-case form (EXTRACTED)."],
  old="which stands in 2 RP verses, 21:10 and 22:1",
  new="which stands, case aside, in 2 RP verses, 21:10 and 22:1")
# 4 W10-004 chapter-first absence
F("W10-004", "boundary_rationale", "DEFECT", "row",
  ["book_strategy_Rev.md §8 rule 9: conclude nothing from the absence of a pilcrow at a chapter's first verse (EXTRACTED); Rev.22.1 is chapter 22's first verse and the row's confidence sentence counts 'no ... mark' at its onset against it.",
   "The confidence stays supported without it: the close is the C-graded parent seam 22:5/22:6 (book_strategy_Rev.md §5, P37 row, EXTRACTED)."],
  old="the onset rests on an act of the guide with no device or mark",
  new="the onset rests on an act of the guide with no device, and no pilcrow stands at 22:1, a chapter's first verse, which under book_strategy_Rev.md §8 rule 9 counts neither way")
# 5 W10-004 'a verb ... only'
F("W10-004", "boundary_rationale", "DEFECT", "byte",
  ["Rev_rp.txt prints other forms of the same verb of showing inside this part: Rev.21.9 " + RPq(21, 9, 24, 24) + ", Rev.22.6 " + RPq(22, 6, 21, 21) + ", Rev.22.8 " + RPq(22, 8, 20, 20) + " (Robinson-Pierpont, Unlicense); s3_check.py finds the stem in RP 1:1, 4:1, 17:1, 21:9, 22:6 and 22:8 and the aorist form only at 21:10 and 22:1 (MEASURED).",
   "The row's own strongest_rejected_alternative calls the 22:8 form 'the showing participle', so the sentence 'a verb that RP prints only at 21:10 and 22:1' is false as written and true only of the form."],
  old="a verb that RP prints only at 21:10 and 22:1",
  new="a verb form that RP prints, case aside, only at 21:10 and 22:1")
# 6, 7 BEATITUDE as closer tagged EXTRACTED
beat_old = " closes the coming saying (Rev_rp.txt) (EXTRACTED)"
beat_new = ", a family that rev_device_inventory.json labels onset_candidate (EXTRACTED), read here as closing the coming saying (Rev_rp.txt) (INFERRED)"
ev_beat = ["rev_device_inventory.json citation_sweep_constants family_role: BEATITUDE onset_candidate (s3_check.py, MEASURED); book_strategy_Rev.md §2 device table: BEATITUDE 'opens no parent ... the other five are interior' (EXTRACTED).",
           "That the beatitude at Rev.22.7 closes the coming saying is the row's reading of " + RPq(22, 7, 4, 6) + " (Rev_rp.txt, Robinson-Pierpont, Unlicense), not a fact any pinned file states, so EXTRACTED is stronger than its evidence (§8 rule 3)."]
F("W10-005", "boundary_evidence_refs", "DEFECT", "tier", ev_beat + ["Entry 4 of boundary_evidence_refs; the rationale's matching sentence keeps EXTRACTED only for the listing, which is right."], repl=(beat_old, beat_new), idx=4)
F("W10-006", "boundary_evidence_refs", "DEFECT", "tier", ev_beat + ["Entry 0 of boundary_evidence_refs."], repl=(beat_old, beat_new), idx=0)
# 8, 9 one-row P37 rejected on the list alone
ev_dev = ["strategy_plan_Rev.json cal_no_onset.rule: a formula of the onset families 'may open a ROW when it stands at the head of its verse and the row before it has closed ... the device alone never decides' (EXTRACTED).",
          "The rival is the whole transition parent P37 (22:6-22:9, strategy_plan_Rev.json parents); the rejection sentence rests on list membership only, while the near side (the beatitude ending 22:7) and the RP pilcrow at 22:8 (pmarks_Rev.json) stand in the row's own rationale."]
F("W10-005", "strongest_rejected_alternative", "CONCERN", "row", ev_dev,
  old="names as an onset verse (EXTRACTED).",
  new="names as an onset verse (EXTRACTED), with the beatitude of 22:7 on the near side and an RP pilcrow and first-person narration at 22:8, since under that list's rule the device alone never decides (INFERRED).")
F("W10-006", "strongest_rejected_alternative", "CONCERN", "row", ev_dev,
  old="because the self-naming of 22:8 is a cal_no_onset verse in strategy_plan_Rev.json (EXTRACTED).",
  new="because the self-naming of 22:8 is a cal_no_onset verse in strategy_plan_Rev.json (EXTRACTED), with the beatitude of 22:7 on the near side and an RP pilcrow and first-person narration at 22:8, since under that list's rule the device alone never decides (INFERRED).")
# 10 W10-006 confidence vs expectation
F("W10-006", "confidence", "CONCERN", "row",
  ["book_strategy_Rev.md §7 stress list: '22:5/22:6 and 22:9/22:10 (P37). §1, paired cities. Expected low for any row that takes 22:6-22:9 with either neighbour's argument' (EXTRACTED).",
   "W10-006 lies in P37 and argues its close with the paired-cities refusal (22:9 sharing 13 skeleton words with 19:10, reproduced by s3_check.py, MEASURED), the P36-side rival's argument, and its close is the C-graded seam 22:9/22:10 (§5 P38 row, EXTRACTED); the row is medium_low, one step above the stated expectation, and gives no reason for the difference."],
  old="medium_low", new="low")
# 11 W10-007 22:12 vs W10-005 22:7
F("W10-007", "device_notes", "CONCERN", "row",
  ["Rev_rp.txt Rev.22.7 " + RPq(22, 7, 0, 3) + " and Rev.22.12 " + RPq(22, 12, 0, 2) + " (Robinson-Pierpont, Unlicense): the same refrain, each after an unnamed speech formula (Rev.22.6 and Rev.22.10 both open " + RPq(22, 10, 0, 2) + ") and each with no new formula; s3_check.py finds the formula in 21:9-22:21 at 22:6, 22:9 and 22:10 only (MEASURED).",
   "W10-005 device_notes write 22:7 'contested (Jesus or the angel)' while citing the answer at Rev.22.20 " + RPq(22, 20, 9, 11) + "; W10-007 names Jesus at 22:12 on that same answer. One signal, two speaker records (§8 rule 7, C3)."],
  reason="The remedy is to make W10-005 (22:7) and W10-007 (22:12) agree; which way is a speaker ruling on one signal for the BOSS, and any new wording would be authored, not sliced.")
# 12 W10-007 22:13 not written contested
F("W10-007", "device_notes", "CONCERN", "row",
  ["Rev_rp.txt Rev.22.13 " + RPq(22, 13, 0, 5) + " (Robinson-Pierpont, Unlicense), a first-person title the row itself says is spoken at 21:6 by the speaker introduced at 21:5; the row records that rival and leaves the speaker of 22:13 'not decided'.",
   "book_strategy_Rev.md §8 rule 7: in 22:6-22:21 every row names its speaker from the closed list or 'contested (with the two candidates)' (EXTRACTED); God is on the closed list."],
  old="so a reader may hear God in 22:13, and that rival reading is recorded, not decided (INFERRED)",
  new="so a reader may hear God in 22:13, and the speaker of 22:13 is written contested (Jesus or God) (INFERRED)")
# 13 W10-008 rom_control at 22:16
F("W10-008", "boundary_rationale", "CONCERN", "byte",
  [S3 + ": formula key rom_ego_eimi (family rom_control) hits Rev.22.16 in both witnesses; rom_control has no entry in citation_sweep_constants family_role (MEASURED).",
   "Rev_rp.txt Rev.22.16 " + RPq(22, 16, 12, 13) + " (Robinson-Pierpont, Unlicense), the second first-person self-predication of the verse; it bears on the speaker signal the row already names and on no seam by itself (INFERRED)."],
  old="rev_device_inventory.json lists no family at 22:16 (EXTRACTED).",
  new="rev_device_inventory.json lists at 22:16 only the control key rom_ego_eimi, of the family rom_control, which has no entry in its family_role table (EXTRACTED).")
# 14 W10-009 participle 'names'
F("W10-009", "strongest_rejected_alternative", "CONCERN", "row",
  ["Rev_rp.txt Rev.22.20 " + RPq(22, 20, 0, 3) + " and Rev.22.18 " + RPq(22, 18, 0, 1) + " (Robinson-Pierpont, Unlicense): the participle repeats the verb; the row's rationale says it 'takes up the verb of 22:18' (INFERRED).",
   "device_notes write 22:18-22:19 'contested (Jesus or John)' and 22:20 'Jesus'; if the participle named the one who testifies in 22:18, the 22:18 speaker would follow, so the rejection sentence asserts an identification the speaker record withholds (§8 rule 7)."],
  old="the participle of 22:20 names the one who testifies in 22:18",
  new="the participle of 22:20 takes up the verb of 22:18")
# 15 mark conclusions pattern
F("W10-009", "boundary_rationale", "CONCERN", "wording",
  ["book_strategy_Rev.md §8 rule 9: disclose the first-verse, interior and next-verse RP pilcrows and 'say what you conclude from each separately' (EXTRACTED).",
   "Read in work/rows_dump.txt (from the row copy): W10-009 discloses RP pilcrows at 22:18, 22:20 and 22:21 with no conclusion for any; the same holds at 22:6 (W10-004), 22:6 and 22:8 (W10-005), 22:8 and 22:10 (W10-006), 22:10 and 22:16 (W10-007), 22:16 and 22:18 (W10-008) and 22:21 (W10-010): 13 sites in 7 rows. W10-001 (21:9) and W10-008 (22:17) state one. check_marks.py is GREEN because it tests disclosure, not conclusion."],
  reason="13 sites in 7 rows need authored sentences of conclusion; one sweep under strategy §10 (method record section 5, item 5) is the remedy, and no slice of the bytes supplies the wording.")

summary = {"defects": sum(f["kind"] == "DEFECT" for f in findings), "concerns": sum(f["kind"] == "CONCERN" for f in findings),
           "by_tier": {t: sum(f["tier"] == t for f in findings) for t in ("byte", "row", "tier", "wording")}}

C = json.load(open(W + r"\rows_checked.json", encoding="utf-8"))
T = json.load(open(W + r"\targets.json", encoding="utf-8"))
doc = {"attempt_id": "rev_review_l1_w10_a1", "execution_id": "rev_review_l1_w10_a1#e1", "book": "Rev", "lane": "L1", "part": "W10",
       "model_ordered": "claude-opus-5-5",
       "rows_file": {"path": "Rev/writer_landed/W10/W10_rows.jsonl", "sha256": ROWS_SHA},
       "rows_reviewed": list(rows.keys()), "findings": findings, "rows_checked": C["rows_checked"],
       "target_answers": T["target_answers"], "tool_runs": T["tool_runs"],
       "greek_collation": None, "summary": summary, "unresolved_uncertainty": T["unresolved_uncertainty"],
       "e19_selfreport": "I ran no listing, no glob, no recursive search and no existence check; every Read, Grep and tool call named one exact file path given in the brief or written by me under OUT\\work, and I opened no transcript, .output file or compaction summary.",
       "limit": "one lens; candidate-only, non-authorizing research review"}
# NA28 / cross-tradition names in rows (T3 evidence)
cross = [rid for rid, r in rows.items() if re.search(r"NA28|Nestle|\bNU\b|Textus|\bTR\b|papyr|uncial", json.dumps(r, ensure_ascii=False))]
assert cross == [], cross
# final collation over the deliverable
GR = re.compile(r"[\u0370-\u03FF\u1F00-\u1FFF\u2E00-\u2E05][\u0370-\u03FF\u1F00-\u1FFF\u0300-\u036F\u2019\u2E00-\u2E05 ,\u00B7.;]*[\u0370-\u03FF\u1F00-\u1FFF\u0300-\u036F\u2019\u2E00-\u2E05]")
REFX = re.compile(r"(rp:|sbl:)?Rev\.(\d+)\.(\d+)")
def walk(o):
    if isinstance(o, str): yield o
    elif isinstance(o, list):
        for x in o: yield from walk(x)
    elif isinstance(o, dict):
        for x in o.values(): yield from walk(x)
n = 0; bad = []; bound = 0
for s in walk(doc):
    refs = [(m.group(1), (int(m.group(2)), int(m.group(3)))) for m in REFX.finditer(s)]
    for m in GR.finditer(s):
        run = m.group(0).rstrip(" ,.;\u00B7")
        if not re.search(r"[\u0370-\u03FF\u1F00-\u1FFF]", run): continue
        n += 1
        named = [v for _, v in refs]
        if any((v in RP and run in RP[v]) or (v in SBL and run in SBL[v]) for v in named):
            bound += 1
        elif not (any(run in t for t in RP.values()) or any(run in t for t in SBL.values())):
            bad.append(run)
doc["greek_collation"] = {"strings_checked": n, "all_found": not bad,
    "method": "s5_build.py: every Greek-script run in the finished deliverable (findings, corrections, checks) tested as an exact byte substring of Rev_rp.txt or Rev_sbl.txt lines loaded by rev_lib.load_witnesses(); %d of %d also found in a verse named in the same string; evidence slices taken by word index and asserted before writing" % (bound, n),
    "not_found": bad}
txt = json.dumps(doc, ensure_ascii=False, indent=1) + "\n"
assert "\r" not in txt
open(OUT + r"\lens_L1_W10.json", "w", encoding="utf-8", newline="\n").write(txt)
# save units + cursor
with open(W + r"\items.jsonl", "w", encoding="utf-8", newline="\n") as fh:
    for rc in C["rows_checked"]:
        fh.write(json.dumps({"schema": "l1_w10_item.v1", "reviewer": "L1", "execution_id": "rev_review_l1_w10_a1#e1",
                             "rows_sha256": ROWS_SHA, "row_id": rc["row_id"], "checks": rc["checks"],
                             "findings": [f for f in findings if f["row_id"] == rc["row_id"]], "accepted": False}, ensure_ascii=False) + "\n")
open(W + r"\cursor.json", "w", encoding="utf-8", newline="\n").write(json.dumps({"next": "DONE", "saved": len(C["rows_checked"])}) + "\n")
h = hashlib.sha256(txt.encode("utf-8")).hexdigest()
print("deliverable sha256", h, "findings", len(findings), summary, "greek", n, "bound", bound, "bad", len(bad), "rows_checked", len(C["rows_checked"]))
