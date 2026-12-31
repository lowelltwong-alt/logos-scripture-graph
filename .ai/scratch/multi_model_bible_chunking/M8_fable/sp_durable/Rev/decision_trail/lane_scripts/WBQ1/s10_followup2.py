import hashlib, json, os, re, subprocess, sys
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Rev"
OUT = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_p0\lane_WBQ1"
W = OUT + "\\work"
def load(fn):
    d = {}
    for ln in open(SP + "\\" + fn, encoding="utf-8", newline="\n").read().split("\n"):
        if "\t" in ln:
            a, b = ln.split("\t", 1); d[a] = b
    return d
RP, SBL = load("Rev_rp.txt"), load("Rev_sbl.txt")
verb = RP["Rev.19.5"].split()[7]
assert verb in RP["Rev.19.5"] and verb in SBL["Rev.19.5"], verb
print("verb copied from rp 19:5 word 7:", verb, "| in sbl 19:5:", verb in SBL["Rev.19.5"])
ADD = (" For the one-row reading, TBESG's entries for the two words, which follow Abbott-Smith, say that the acclamation word of 19:1, 19:3, "
       "19:4 and 19:6 is a Hebrew phrase that means praise the Lord, and that the verb of the command at 19:5 is one the old Greek "
       "translators chiefly used for two Hebrew verbs (REPORTED). The first of those two is the verb inside the acclamation phrase, so the "
       "command %s (rp:Rev.19.5) takes up the acclamation in Greek and ties 19:5 to the turns before it as well as to the answer of 19:6 "
       "(INFERRED)." % verb)
A10 = "but 19:5 calls for the praise that 19:6 gives (INFERRED)."
A11 = "A second rival joins 19:5-19:8 to 19:1-19:4 as one throne scene (INFERRED)."
corr = [{"row_id": "W8-010", "field": "strongest_rejected_alternative", "old": A10, "new": A10 + ADD},
        {"row_id": "W8-011", "field": "strongest_rejected_alternative", "old": A11, "new": A11 + ADD}]
src = open(OUT + "\\draft_W8_rows.jsonl", "rb").read()
src_sha = hashlib.sha256(src).hexdigest()
rows = [json.loads(x) for x in src.decode("utf-8").split("\n") if x.strip()]
assert ("\n".join(json.dumps(r, ensure_ascii=False) for r in rows) + "\n").encode("utf-8") == src
open(W + "\\vbase_W8_rows.jsonl", "wb").write(src)
for c in corr:
    r = [x for x in rows if x["decision_id"] == c["row_id"]][0]
    assert r[c["field"]].count(c["old"]) == 1, c["row_id"]
    r[c["field"]] = r[c["field"]].replace(c["old"], c["new"])
b = ("\n".join(json.dumps(r, ensure_ascii=False) for r in rows) + "\n").encode("utf-8")
open(W + "\\vF_W8_rows.jsonl", "wb").write(b)
sha = hashlib.sha256(b).hexdigest()
ENV = dict(os.environ, PYTHONDONTWRITEBYTECODE="1", PYTHONUTF8="1", PYTHONIOENCODING="utf-8")
def run(tool, args):
    p = subprocess.run([sys.executable, "-B", tool] + args, cwd=W, env=ENV, capture_output=True, text=True, encoding="utf-8")
    return p.returncode, (p.stdout or "") + (p.stderr or "")
res = {}
for name in ("base", "F"):
    path = W + "\\v%s_W8_rows.jsonl" % name
    rc1, o1 = run(SP + r"\writer_lanes\_validate_writer_part_rev.py", [path, "--part", "W8"])
    rc2, o2 = run(SP + r"\tools\run_validator_suite.py", [path])
    res[name] = {"part_rc": rc1, "verdict": re.findall(r'"verdict": "(\w+)"', o1), "suite_rc": rc2, "triage": re.findall(r'"triage_flags": (\d+)', o2),
                 "per": dict(re.findall(r'"(citation_sweep|greek_normalize_dryrun|web_quotes|refs_mirror|mark_symmetry|universals|ngram7|cap_sweep|register|role_tokens|placeholders)": "([^"]*)"', o2)),
                 "part_problem_lines": [x.strip()[:200] for x in o1.split("\n") if "W8-010" in x or "W8-011" in x][:6]}
    print(name, json.dumps(res[name], ensure_ascii=False))
print("W8 source sha", src_sha, "| corrected sha", sha)
ok = res["F"]["part_rc"] == 0 and res["F"]["verdict"] == ["GREEN"] and res["F"]["suite_rc"] == 0 and \
     {k: v for k, v in res["F"]["per"].items() if k != "greek_normalize_dryrun"} == {k: v for k, v in res["base"]["per"].items() if k != "greek_normalize_dryrun"}
print("corrections keep the validators as the baseline:", ok)
if not ok or (len(sys.argv) > 1 and sys.argv[1] == "test"):
    sys.exit(0)
s3 = json.load(open(W + "\\followup_step3.json", encoding="utf-8"))
EDGE = {"1:7": True, "1:8": True, "1:19": False, "5:14": False, "6:1": True, "22:21": True}
after = []
for p in s3["q4_after_an_amen"]:
    if p["place"] in EDGE:
        o = EDGE[p["place"]]
        agrees = (p["sentence_says"] == "not reached") or (p["sentence_says"] == "not an answer") == o
        after.append({"place": p["place"], "sentence_says": p["sentence_says"], "reason_from_the_words": p["reason_from_the_words"], "draft_opens_a_row": o, "agrees": agrees})
after.append({"place": "7:13", "sentence_says": "not an answer", "reason_from_the_words": "An elder turns to the seer (the verse says to me) with a question, and the seer replies in 7:14: speech turned to the seer, after the angels' words have ended on an amen.", "draft_opens_a_row": True, "agrees": True})
after.append({"place": "19:5", "sentence_says": "not an answer", "reason_from_the_words": "The sentence classes the summons as words that answer nothing. That is not true of 19:5: its command is the acclamation of 19:4 put into Greek, so it takes up what was just said, and the amen of 19:4 is followed by that acclamation and is not the elders' last word. The sentence reaches the draft's result here on a description that the words do not bear.", "draft_opens_a_row": True, "agrees": False})
RULE = ("An answer that follows a hymn or an acclamation inside one scene (an amen, a yes, a falling down with thanks, the acclamation taken up by others) stays in the row of what it answers, unless the hymn is complete and the seer's own verb of seeing, not a verb of hearing alone, stands at the head of the answer's first verse and brings in a group not yet seen or heard in the scene; then the answer, with its own acclamations and close, is a row. "
        "One place is a named exception and not a case of the rule: at 19:4/19:5 the draft opens a row on words that are both a summons and a taking up of the acclamation, for the reasons stated at that place.")
REASON = ("The row weighs the one-row reading 19:1-19:8 as its rival and does not state a link that speaks for it. As the coordinator's file quotes them (REPORTED to me; I did not read the layer), TBESG's entries G239 and G134, after Abbott-Smith, give the acclamation word of 19:1, 19:3, 19:4 and 19:6 as a Hebrew phrase meaning praise the Lord, and the verb of 19:5 as chiefly standing for two Hebrew verbs in the old Greek translation; the first is printed with the letters of the verb in the acclamation phrase (my comparison, INFERRED). The addition paraphrases this under REPORTED and draws the link under INFERRED. It quotes one word, sliced from Rev_rp.txt 19:5 and standing in SBLGNT 19:5 as well, before the place where the two editions differ. It changes no seam and no confidence.")
doc = {
 "attempt_id": "rev_review_wbq1_a1", "step": "follow-up 2", "book": "Rev",
 "word_at_19:5": {"summons_or_answer": s3["q1_word_at_19:5"]["summons_or_answer"], "why": s3["q1_word_at_19:5"]["why"]},
 "seam_19:4/19:5": s3["q2_seam_19:4/19:5"],
 "rows_state_the_link": True,
 "after_an_amen": after,
 "second_sentence": {"ruling": "dropped",
  "why": "Tested on every verse that follows an amen, the sentence does no work a reader can rely on. Its condition, an amen that has closed the exchange, is not a signal one can read off the text: the answer runs on past the amen at 22:20 and at 19:4, the amen stands at the head as well as the end of the angels' words at 7:12, and at 1:18 and 5:13 only one edition prints it. Its two kinds, a summons by a new voice and a speech turned to the seer, fit none of the other places where the draft opens a row after an amen (1:7, 1:8, 22:21 are neither, and 6:1 is the seer's narrative), so it was cut to the two edges I already knew. And at one of those two, 19:5, its description is wrong: the command takes up the acclamation and so does not answer nothing. A sentence that covers two places, was written knowing both, and misdescribes one is not a rule. The draft's rows after an amen all agree with what the words show, but they agree for reasons of their own at each place, which section 8 rule 6 and the device-onset rule already state.",
  "if_dropped_7:12/7:13_rests_on": "Its own reasons from the text: the angels' doxology ends in 7:12; in 7:13 one of the elders speaks to the seer, a change of addressee, and asks a question that the seer answers in 7:14 and the elder then explains; the matter turns from acclamation to explanation of who the white-robed are. Those are speech-end signals of section 8 rule 6 (a new subject with a narrative verb, a change of addressee), and the first sentence of the rule does not reach the verse because the elder answers no hymn.",
  "if_dropped_19:4/19:5_rests_on": "Its own reasons, as a named exception to the first sentence: the elders' amen at 19:4; a voice not heard before, from the throne, with its own narrative verb; a plural command to new addressees; and a second hymn in 19:6-19:8 with a new ground. Against it, and now to be stated in both rows: the command is the acclamation in Greek, the multitude of 19:1 is heard again at 19:6, and no formula of the seer stands at 19:5. The seam stands at medium_low at its lower edge with the one-row reading as its named rival."},
 "q2_rule_final": RULE,
 "for_the_next_strategy_q2": "Replace the Q2 line of the first ruling and of the follow-up with this, at line 93 limit (a) and beside lines 87 and 229: An answer that follows a hymn or an acclamation inside one scene stays in the row of what it answers, unless the hymn is complete and the seer's own verb of seeing, not hearing alone, stands at the head of the answer's first verse and brings in a group new to the scene (5:11, the one exception to limit (a) where participants continue). The answer stays at 4:9, 5:13, 5:14, 7:11, 11:16, 16:7, 19:3, 19:4 and 19:6. State no rule about what follows an amen: 7:13 opens a row on a speech turned to the seer, and 19:5 is a named exception, a summons that also takes up the acclamation, kept as a row onset at medium_low with the one-row reading 19:1-19:8 as its rival. At line 255 add that the command of 19:5 renders the acclamation word. At line 46 add that a new speaker heard opens no row where its words answer the words before (16:7).",
 "corrections_added": [{"n": n, "part": "W8", "row_id": c["row_id"], "field": c["field"], "old": c["old"], "new": c["new"], "reason": REASON} for n, c in enumerate(corr, 3)],
 "draft_rows_sha256_after": {"W8": sha},
 "tool_runs": [
  "s10_followup2.py (my script), rc 0: private copies of draft_W8_rows.jsonl (sha256 %s) made in work; each old occurs once; corrected copy sha256 %s; the quoted word is an exact substring of Rev_rp.txt 19:5 and of Rev_sbl.txt 19:5" % (src_sha, sha),
  "_validate_writer_part_rev.py <copy> --part W8 (pinned path): baseline rc %d verdict %s; corrected rc %d verdict %s" % (res["base"]["part_rc"], ",".join(res["base"]["verdict"]), res["F"]["part_rc"], ",".join(res["F"]["verdict"])),
  "run_validator_suite.py <copy> (pinned path): baseline rc %d triage_flags %s per_check %s; corrected rc %d triage_flags %s per_check %s" % (res["base"]["suite_rc"], ",".join(res["base"]["triage"]), json.dumps(res["base"]["per"]), res["F"]["suite_rc"], ",".join(res["F"]["triage"]), json.dumps(res["F"]["per"]))],
 "boundary_changes": [],
 "summary": "19:5 is both a summons and a taking up of the acclamation: by the lexicon as quoted to me, its command says in Greek what the acclamation word says in Hebrew. The seam 19:4/19:5 stands at medium_low at its lower edge, as a named exception to the rule and with the one-row reading 19:1-19:8 close to even with it; I do not judge the boundary wrong. Two corrections add the link to the rival in both rows of 19:1-19:8. The second sentence of my rule is dropped: tested on every verse after an amen it fits only the two edges I knew when I wrote it, and it misdescribes one of them. The rule is its first sentence alone, and 4:8/4:9 and 5:10/5:11 are as ruled, since that sentence is unchanged.",
 "unresolved_uncertainty": [
  {"what": "Whether 19:1-19:8 is one row or two is close to even on my reading. I keep the draft's seam because I cannot say it is wrong, not because the evidence favours it.", "why_it_matters": "A reader who weighs the acclamation link more than the amen and the new voice would merge the two rows; the rows now say so themselves."},
  {"what": "The lexicon entries reached me as quoted in the coordinator's file. The word-study extract of part 8 is not pinned to me, so I did not check them against the layer, and the step from the lexicon's two Hebrew verbs to the verb in the acclamation phrase is my comparison of the printed letters.", "why_it_matters": "The REPORTED sentence in the two corrections rests on that quotation; the orchestrator should collate it with the layer rows before applying, and should check whether the Abbott-Smith attachment of either entry is of the unnumbered kind, which the layer rules send to the end review."},
  {"what": "The corrections name TBESG and Abbott-Smith in prose and leave the field strong_or_hebrew_tags_used as it is; I wrote no Strong's number into the rows.", "why_it_matters": "If the campaign wants that field to carry the two numbers when a row cites the layer, that is one more correction for the orchestrator to order."},
  {"what": "I knew where the draft opens rows after an amen (1:7, 1:8, 6:1, 22:21) before I answered question 4.", "why_it_matters": "My three not an answer entries there could be steered; the ruling to drop the sentence does not depend on them, since it rests on the sentence's failure to describe those places and on 19:5."},
  {"what": "Triage flag counts of the suite on the corrected copy are given in tool_runs beside the baseline's; I did not inspect any added flags.", "why_it_matters": "Flags are not problems in the suite's terms, but they should be looked at on applying."}],
 "e19_selfreport": "I ran no listing and no glob, and no existence check or recursive search. I opened followup_3_word.md whole, wrote followup_step3.json, and only then opened followup_4_edges.md whole, each by its exact path with the file-reading tool. draft_W8_rows.jsonl was read by script, for the test only. I wrote only under my OUT directory and its work subdirectory and overwrote neither earlier deliverable. No git, no receipt, no registry."}
def lines(fn):
    return [ln.split("\t", 1)[1] for ln in open(SP + "\\" + fn, encoding="utf-8", newline="\n").read().split("\n") if "\t" in ln]
text = json.dumps(doc, ensure_ascii=False)
runs = [r.strip() for r in re.findall(r"[\u0370-\u03ff\u1f00-\u1fff][\u0370-\u03ff\u1f00-\u1fff\u0300-\u036f\u2019\u02bc ,]*[\u0370-\u03ff\u1f00-\u1fff]", text)]
allv = lines("Rev_rp.txt") + lines("Rev_sbl.txt")
miss = [r for r in runs if not any(r in v for v in allv)]
assert not miss, miss
assert not re.search(r"[\u0590-\u05ff]", text)
doc["tool_runs"].append("s10_followup2.py Greek collation: %d runs of Greek script in this file, each an exact substring of a verse line of Rev_rp.txt or Rev_sbl.txt; 0 not found; no Hebrew character in the file" % len(runs))
out = (json.dumps(doc, ensure_ascii=False, indent=1) + "\n").encode("utf-8")
assert b"\r" not in out
open(OUT + "\\ruling_WBQ1_followup2.json", "wb").write(out)
print("followup2 sha256", hashlib.sha256(out).hexdigest(), "bytes", len(out), "greek runs", len(runs))
for fn in ("ruling_WBQ1.json", "ruling_WBQ1_followup.json"):
    print(fn, hashlib.sha256(open(OUT + "\\" + fn, "rb").read()).hexdigest()[:16])
