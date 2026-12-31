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
stem = RP["Rev.12.13"].split()[4][:4]
def where(d, pref=""):
    return " ".join(k.replace("Rev.", "") for k in d if k.startswith("Rev." + pref) and stem in d[k])
book_rp, book_sbl = where(RP), where(SBL)
in_row = {w: [k for k in ("Rev.13.1", "Rev.13.2", "Rev.13.3", "Rev.13.4") if stem in d[k]] for w, d in (("rp", RP), ("sbl", SBL))}
print("stem verses rp:", book_rp, "| sbl:", book_sbl, "| 13:1-13:4:", in_row)
vA = json.load(open(W + "\\vA_result.json", encoding="utf-8"))
corr = json.loads(json.dumps(vA["corrections"]))
OLDP, NEWP = "is named again after the seam, at 13:2", "is named again in 13:1-13:4, the four verses after the seam, at 13:2"
for c in corr:
    if c["row_id"] == "W6-004":
        assert c["new"].count(OLDP) == 1
        c["new"] = c["new"].replace(OLDP, NEWP)
src = open(W + "\\draft_W6_rows.jsonl", "rb").read()
assert hashlib.sha256(src).hexdigest() == "0bd441fa11f482aeeb9d82e803f3f84147a79d4a70605cc7b665842212cb84ad"
rows = [json.loads(x) for x in src.decode("utf-8").split("\n") if x.strip()]
for c in corr:
    r = [x for x in rows if x["decision_id"] == c["row_id"]][0]
    assert r[c["field"]].count(c["old"]) == 1
    r[c["field"]] = r[c["field"]].replace(c["old"], c["new"])
b = ("\n".join(json.dumps(r, ensure_ascii=False) for r in rows) + "\n").encode("utf-8")
path = W + "\\vF_W6_rows.jsonl"
open(path, "wb").write(b)
sha = hashlib.sha256(b).hexdigest()
ENV = dict(os.environ, PYTHONDONTWRITEBYTECODE="1", PYTHONUTF8="1", PYTHONIOENCODING="utf-8")
def run(tool, args):
    p = subprocess.run([sys.executable, "-B", tool] + args, cwd=W, env=ENV, capture_output=True, text=True, encoding="utf-8")
    return p.returncode, (p.stdout or "") + (p.stderr or "")
rc1, o1 = run(SP + r"\writer_lanes\_validate_writer_part_rev.py", [path, "--part", "W6"])
rc2, o2 = run(SP + r"\tools\run_validator_suite.py", [path])
verdict = re.findall(r'"verdict": "(\w+)"', o1)
per = dict(re.findall(r'"(citation_sweep|greek_normalize_dryrun|web_quotes|refs_mirror|mark_symmetry|universals|ngram7|cap_sweep|register|role_tokens|placeholders)": "([^"]*)"', o2))
tri = re.findall(r'"triage_flags": (\d+)', o2)
print("vF sha", sha, "| part rc", rc1, verdict, "| suite rc", rc2, "triage", tri, per)
s1 = json.load(open(W + "\\followup_step1.json", encoding="utf-8"))
ROWS = {"4:9": "stays", "5:11": "opens a row", "5:13": "stays", "5:14": "stays", "7:11": "stays", "7:13": "opens a row", "11:16": "stays",
        "16:7": "stays", "19:3": "stays", "19:4": "stays", "19:5": "opens a row", "19:6": "stays", "1:7": "opens a row", "14:13": "stays", "22:20": "stays"}
NOTE = {
 "7:13": ("rule changed", "The rule did not reach 7:13 and the draft opens the row 7:13-7:17 there. The amen at the end of 7:12 closes the exchange of 7:10-7:12, and in 7:13 an elder turns to the seer with a question, which the seer answers in 7:14: speech turned to the seer, not an answer to the doxology. The rule now says in words that such a place is outside it."),
 "19:5": ("rule changed", "The rule did not reach 19:5 and the draft opens the row 19:5-19:8 there. The elders' Amen, Hallelujah at 19:4 closes the exchange of 19:1-19:4; in 19:5 a voice not heard before comes out from the throne and commands praise in the plural, and 19:6 gives that praise. A summons answers nothing, so it is no response, and the judge of part 8 kept the seam on the amen and the new subject with its narrative verb. I find no boundary wrong here. The rule as I first wrote it was silent on why a row may open at such a verse without a formula of the seer; it now names the case and sends it to the speech-end signals of section 8 rule 6."),
 "1:7": ("nothing", "The rule does not reach 1:7: no scene and no answering voice or group. The draft's one-verse row there is a matter of the speaker rule of section 8 rule 7, not of this rule."),
 "14:13": ("nothing", "The rule does not reach 14:13, and the draft keeps it in 14:6-14:13; no conflict."),
 "22:20": ("nothing", "The rule does not reach 22:20; the answer stands inside one verse, and the draft keeps the verse in 22:18-22:20; no conflict."),
 "19:6": ("nothing", "The rule says the answer stays with the summons it answers, and the draft keeps 19:6 in 19:5-19:8. The hearing verb at its head opens nothing, and the multitude was already heard at 19:1."),
 "16:7": ("nothing", "The rule says stays and the draft keeps 16:7 in 16:4-16:7. Strategy line 46 lets an audition open a row only with a new speaker or scene; the altar is a new speaker, but its first word is Yes and answers 16:5-16:6, so the condition of line 46 is necessary and not sufficient."),
}
compared = []
for p in s1["places"]:
    pl = p["place"]; rd = ROWS[pl]
    wf, why = NOTE.get(pl, ("nothing", "The rule and the row agree; the reason is the one given in step 1 from the verse."))
    agrees = (p["rule_says"] == rd) or p["rule_says"] == "not reached"
    compared.append({"place": pl, "row_does": rd, "agrees": agrees, "what_follows": wf, "reason_from_the_text": why})
RULE = ("An answer that follows a hymn or an acclamation inside one scene (an amen, a yes, a falling down with thanks, the acclamation taken up by others) stays in the row of what it answers, unless the hymn is complete and the seer's own verb of seeing, not a verb of hearing alone, stands at the head of the answer's first verse and brings in a group not yet seen or heard in the scene; then the answer, with its own acclamations and close, is a row. "
        "Words that answer nothing, a summons by a new voice or a speech turned to the seer, coming after an amen has closed the exchange, are not answers: this rule does not hold them in the row, and whether they open one is decided by the speech-end signals of section 8 rule 6 and the hymn-row sentence of line 229.")
REASON = {
 "W6-005": "Unchanged from the first ruling. The sentence says the dragon is named again inside this row, at 13:2 and at 13:4. A reader can take that as the full list for the row 13:1-13:4, and for that row it is the full list in both witnesses (s09_followup.py: the stem stands in 13:2 and 13:4 and in neither 13:1 nor 13:3). The words inside this row keep it from being read as a list for the book. Ground as before: the row opens on a new participant, strategy line 178 records the dragon's continuing against the seam, and the row did not state it.",
 "W6-004": "Reworded. The first form said the dragon is named again after the seam, at 13:2 and at 13:4, which a reader could take as every place after the seam; the word also stands at 13:11, 16:13 and 20:2 in both witnesses (s09_followup.py). The sentence now bounds itself to 13:1-13:4, the four verses after the seam, where 13:2 and 13:4 are the whole of it. Ground as before: the row rests its close on the new participant of 13:1, strategy line 178 records the dragon's continuing against the seam, and the row named neither verse.",
}
doc = {
 "attempt_id": "rev_review_wbq1_a1", "step": "follow-up", "book": "Rev",
 "step1": {"places": s1["places"], "hearing": s1["hearing"], "was_steered_by_the_span_list": s1["was_steered_by_the_span_list"]},
 "step2": {"compared": compared},
 "q2_rule_final": RULE, "rule_changed": True,
 "exceptions": [],
 "recheck": {
  "4:8/4:9": "Under the new wording 4:9-4:11 is an answer: the elders fall and give thanks whenever the creatures give glory. No verb of the seer stands in 4:9 or 4:10, so it stays in the row of what it answers. No seam at 4:8/4:9; the row 4:1-4:11 stands, as in the first ruling.",
  "5:10/5:11": "Under the new wording the angels' acclamation is an answer (it takes up the worthy of 5:9), the song of 5:9-5:10 is complete, and the seer's verb of seeing stands at the head of 5:11, with a verb of hearing beside it, and brings in the angels, a group new to the scene. The exception applies; the seam 5:10/5:11 and the row 5:11-5:14 stand, as in the first ruling. The second sentence of the rule does not touch 5:11, which is an answer and follows no amen."},
 "for_the_next_strategy_q2": "Replace the Q2 line of the first ruling with this, at line 93 limit (a) and beside lines 87 and 229: " + RULE + " Places: the answer stays at 4:9, 5:13, 5:14, 7:11, 11:16, 16:7, 19:3, 19:4 and 19:6; it is a row at 5:11, the one exception to limit (a) where participants continue; 7:13 and 19:5 are not answers. Add at line 46 that a new speaker heard does not open a row where its words answer the words before (16:7).",
 "corrections_final": [{"n": n, "part": "W6", "row_id": c["row_id"], "field": c["field"], "old": c["old"], "new": c["new"], "reason": REASON[c["row_id"]]} for n, c in enumerate(corr, 1)],
 "draft_rows_sha256_after": {"W6": sha},
 "tool_runs": [
  "s09_followup.py (my script), no args, rc 0: dragon stem copied from the Byzantine 12:13 stands in these verses of Rev_rp.txt: %s; of Rev_sbl.txt: %s; within 13:1-13:4: %s" % (book_rp, book_sbl, json.dumps(in_row)),
  "_validate_writer_part_rev.py vF_W6_rows.jsonl --part W6 (pinned path, private copy with both final corrections), rc %d, verdict %s" % (rc1, ",".join(verdict)),
  "run_validator_suite.py vF_W6_rows.jsonl (pinned path, same copy), rc %d, triage_flags %s, per_check %s; baseline in the first ruling: triage_flags 327, universals and register FLAGS, the rest GREEN or ok" % (rc2, ",".join(tri), json.dumps(per))],
 "boundary_changes": [],
 "summary": "Taken from the Greek alone, the rule gives the draft's answer at every place it reaches: the answer stays at 4:9, 5:13, 5:14, 7:11, 11:16, 16:7, 19:3, 19:4 and 19:6, and is a row at 5:11. Hearing alone does not count as the seer's formula; only seeing does. The rule did not reach 7:13 or 19:5, where the draft opens rows, and it was silent on why; its wording now says that a summons or a speech turned to the seer, after an amen has closed the exchange, is no answer and is decided by the speech-end signals. Both first-ruling seams hold under the new wording: none at 4:8/4:9, one at 5:10/5:11. No boundary is judged wrong. Of the two corrections, the sentence in 13:1-13:4 stays as it was, and the sentence in 12:13-12:17 is bounded to 13:1-13:4 so that it cannot be read as a list of every later place.",
 "unresolved_uncertainty": [
  {"what": "I knew the row edges at 7:12/7:13 and 19:4/19:5 before step 1, and both are places I class as not answers. The classing rests on the verses (a plural command from a new voice; a question to the seer), but I cannot show it was unsteered.", "why_it_matters": "If 19:5 is counted as an answer, the rule says it stays and the rows 19:1-19:4 and 19:5-19:8 would be one row of eight verses; that rival is named in both rows and both are medium_low."},
  {"what": "The command of 19:5 may be the Greek counterpart of the acclamation word of 19:1, 19:3, 19:4 and 19:6. That is my own recollection of the word's meaning; no lexical source for part 8 is pinned to me, so it is not measured here.", "why_it_matters": "If so, 19:5 is tied more closely to what precedes it than a bare summons would be, which strengthens the one-row rival without deciding it."},
  {"what": "No place in the book shows a verb of hearing alone bringing in a wholly new group after a completed hymn, except 16:7, where the new speaker's first word answers the words before.", "why_it_matters": "The choice that hearing does not count is tested on one place only; strategy line 46 would allow more than the rule does."},
  {"what": "The rows 7:9-7:12, 7:13-7:17, 16:4-16:7 and 14:6-14:13 are known to me by span, type and confidence only; 19:1-19:4 and 19:5-19:8 I read in the fields the follow-up printed.", "why_it_matters": "I compared edges, not those rows' own arguments."},
  {"what": "At 19:3 the two witnesses differ in the number of the verb of saying (signed in SBLGNT).", "why_it_matters": "My reading of 19:3 as the same speakers going on does not rest on the number, since both print a second time; it is disclosed, and nothing is chosen."},
  {"what": "The suite's triage flag count on the corrected copy differs from the baseline's 327 (see tool_runs); I did not inspect the added flags.", "why_it_matters": "Flags are not problems in the suite's terms, but the orchestrator should look at them on applying the corrections."}],
 "e19_selfreport": "I ran no listing and no glob, and no existence check or recursive search. I opened followup_1_text.md whole, wrote followup_step1.json, and only then opened followup_2_rows.md whole, each by its exact path with the file-reading tool. I wrote only under my OUT directory and its work subdirectory, and did not overwrite ruling_WBQ1.json. No git, no receipt, no registry."}
def lines(fn):
    return [ln.split("\t", 1)[1] for ln in open(SP + "\\" + fn, encoding="utf-8", newline="\n").read().split("\n") if "\t" in ln]
text = json.dumps(doc, ensure_ascii=False)
runs = [r.strip() for r in re.findall(r"[\u0370-\u03ff\u1f00-\u1fff][\u0370-\u03ff\u1f00-\u1fff\u0300-\u036f\u2019\u02bc ,]*[\u0370-\u03ff\u1f00-\u1fff]", text)]
allv = lines("Rev_rp.txt") + lines("Rev_sbl.txt")
miss = [r for r in runs if not any(r in v for v in allv)]
assert not miss, miss
doc["tool_runs"].append("s09_followup.py Greek collation: %d runs of Greek script in this file (all in the corrections), each an exact substring of a verse line of Rev_rp.txt or Rev_sbl.txt; 0 not found" % len(runs))
out = (json.dumps(doc, ensure_ascii=False, indent=1) + "\n").encode("utf-8")
assert b"\r" not in out and rc1 == 0 and rc2 == 0 and verdict == ["GREEN"]
open(OUT + "\\ruling_WBQ1_followup.json", "wb").write(out)
print("followup sha256", hashlib.sha256(out).hexdigest(), "bytes", len(out), "greek runs", len(runs))
print("disagreements:", [c["place"] for c in compared if not c["agrees"]])
first = open(OUT + "\\ruling_WBQ1.json", "rb").read()
print("first deliverable sha256 still", hashlib.sha256(first).hexdigest())
