"""Batch 7 of Matthew's fix pass: the ten row statements the lean record readers found false (the orchestrating session's ruling, 2026-12-22: rows change
only for these ten, each a factual byte fix by the orchestrator, then one blind confirm lane, OW-40). Each fix is one exact replacement that must stand
once; spans are asserted unchanged. Every fact a new wording states was measured on Matthew's witness files first (p0_scripts/fix/witness_b7.py, 14 of 14 PASS).
usage: b7.py ROWS_B6 OUTDIR   (writes rows_fixed.jsonl, FIX_LIST.json, FIX_LOG.json; create-only)"""
import hashlib, json, sys
from pathlib import Path
raw = Path(sys.argv[1]).read_bytes(); O = Path(sys.argv[2]); O.mkdir(exist_ok=True); R = [json.loads(l) for l in raw.decode("utf-8").split("\n") if l.strip()]; spans = [r["span"] for r in R]
RC = "decision_trail/readers/%s/record_check_%s.json"
F = [  # (decision, field, list index or None, OLD, NEW, lane, wrong, evidence, should_stand)
 ("053", "device_notes", None, "Voice: the Pharisees' words end with 9:34, where the narrator names Jesus again, and no word of Jesus is reported in the unit (INFERRED).",
  "Voice: the Pharisees' words end with 9:34; the narrator names Jesus again only at 9:35, outside the unit; no word of Jesus is reported in the unit (INFERRED).", "K50",
  "The row says the narrator names Jesus again at 9:34. Record reader K50 found that 9:34 gives only the Pharisees' words and that the narrator names Jesus at 9:35, outside the unit.",
  "rp:Matt.9.34 \"Οἱ δὲ Φαρισαῖοι ἔλεγον\"; rp:Matt.9.35 \"Καὶ περιῆγεν ὁ Ἰησοῦς\"", "Say that the narrator names Jesus again only at 9:35, outside the unit."),
 ("065", "strongest_rejected_alternative", None, "since no verb of speaking returns before 11:20 (MEASURED: sweep_w04.py)", "since no fresh verb of speaking stands at 11:16 (EXTRACTED)", "K51",
  "The row says no verb of speaking returns before 11:20. Record reader K51 found \"καὶ λέγουσιν\" at 11:17, 11:18 and 11:19 (RP); what holds is that no fresh verb of speaking stands at 11:16, as row M8-Matt-066 says.",
  "rp:Matt.11.16 \"Τίνι δὲ ὁμοιώσω τὴν γενεὰν ταύτην\"; rp:Matt.11.17-11.19 \"καὶ λέγουσιν\"", "Narrow the claim to 11:16: no fresh verb of speaking stands there."),
 ("093", "strongest_rejected_alternative", None, "For it: 14:15 has a time phrase and a new set of speakers, and WEB starts its paragraph at 14:14 rather than at 14:13 (EXTRACTED).",
  "For it: 14:15 has a time phrase and a new set of speakers (EXTRACTED). WEB gives it no support: its paragraph begins at 14:14 and runs on through 14:15 (EXTRACTED).", "K54",
  "The row counts WEB's paragraph start at 14:14 as an argument for a seam at 14:14/14:15. Record reader K54 found that WEB's paragraph begins at 14:14 and runs through 14:15, so WEB does not mark 14:14/14:15.",
  "web:Matt.14.14 and web:Matt.14.15 stand in one paragraph (paragraph marks before 14:14 and before 14:16 in Matt_web_clean.txt)", "Keep the time phrase and the new speakers as the case for the rival, and say that WEB gives it no support."),
 ("098", "boundary_rationale", None, "the scene shifts from the crowd to a private exchange, and the topic from food to the offence of the Pharisees",
  "the scene shifts from the crowd to the disciples, who come and speak to him, and the topic from food to the offence of the Pharisees", "K55",
  "The row tags \"a private exchange\" EXTRACTED. Record reader K55 found that 15:12 says only that the disciples came and spoke; no witness says the exchange was private.",
  "rp:Matt.15.12 \"Τότε προσελθόντες οἱ μαθηταὶ αὐτοῦ\"; web:Matt.15.12 \"Then the disciples came and said to him\"", "Say only what 15:12 says: the disciples come and speak to him."),
 ("099", "boundary_rationale", None, "The addressees are now the disciples in private, and the subject", "The addressees are now the disciples, who come to him, and the subject", "K55",
  "The row says the addressees are the disciples \"in private\", tagged EXTRACTED. Record reader K55 found that no witness says 'in private' at 15:12; the text has only the disciples coming and speaking.",
  "rp:Matt.15.12 \"Τότε προσελθόντες οἱ μαθηταὶ αὐτοῦ\"; web:Matt.15.12 \"Then the disciples came and said to him\"", "Drop 'in private'; say that the disciples come to him."),
 ("120", "boundary_rationale", None, "the same formula opens parables at 13:24 and 22:2 (MEASURED: w07_measure.py, 3 verses with 18:23)",
  "its shorter part \"ὡμοιώθη ἡ βασιλεία τῶν οὐρανῶν\" also opens parables at 13:24 and 22:2, while \"Διὰ τοῦτο\" stands before it only here (MEASURED: w07_measure.py, 3 verses with 18:23)", "K57",
  "The row says the same formula, quoted with \"Διὰ τοῦτο\", opens parables at 13:24 and 22:2. Record reader K57 found that string only at 18:23; 13:24 and 22:2 share only the shorter \"ὡμοιώθη ἡ βασιλεία τῶν οὐρανῶν\", which the 3-verse count fits.",
  "rp:Matt.18.23 \"Διὰ τοῦτο ὡμοιώθη ἡ βασιλεία τῶν οὐρανῶν\"; rp:Matt.13.24 and rp:Matt.22.2 \"Ὡμοιώθη ἡ βασιλεία τῶν οὐρανῶν\"", "Say that the shorter part recurs at 13:24 and 22:2 and that \"Διὰ τοῦτο\" stands before it only at 18:23."),
 ("121", "boundary_rationale", None, "the formula recurs at 13:24 and 22:2 (MEASURED: w07_measure.py counts 3 verses with this one)",
  "its shorter part \"ὡμοιώθη ἡ βασιλεία τῶν οὐρανῶν\" recurs at 13:24 and 22:2, and 22:2 goes on \"ἀνθρώπῳ βασιλεῖ\" as here (MEASURED: w07_measure.py counts 3 verses with the shorter part, this one included)", "K57",
  "The row says the quoted formula, with \"Διὰ τοῦτο\", recurs at 13:24 and 22:2. Record reader K57 found that string only at 18:23; the 3-verse count fits only the shorter \"ὡμοιώθη ἡ βασιλεία τῶν οὐρανῶν\".",
  "rp:Matt.18.23 \"Διὰ τοῦτο ὡμοιώθη ἡ βασιλεία τῶν οὐρανῶν ἀνθρώπῳ βασιλεῖ\"; rp:Matt.22.2 \"Ὡμοιώθη ἡ βασιλεία τῶν οὐρανῶν ἀνθρώπῳ βασιλεῖ\"", "Say that the shorter part recurs at 13:24 and 22:2, with 22:2 going on as 18:23 does."),
 ("150", "device_notes", None, "The two morphology sets disagree on a parse within 23:13, and no boundary claim here depends on it (REPORTED: lexical_layer.py).",
  "At 23:13 the editions differ in content: SBLGNT's 23:13 holds the saying RP gives at 23:14, and SBLGNT has no 23:14, so the word list pairs two different words at 23:13 (RP \"τῶν χηρῶν\", SBLGNT \"τῶν οὐρανῶν\"), not one word parsed two ways; no boundary claim here depends on it (EXTRACTED: witness texts).", "K60",
  "The row says the two morphology sets disagree on a parse within 23:13. Record reader K60 found two different words matched by position: RP 23:13 reads \"τῶν χηρῶν\" and SBLGNT 23:13 reads \"τῶν οὐρανῶν\", because SBLGNT's 23:13 holds RP's 23:14.",
  "rp:Matt.23.13 \"τῶν χηρῶν\"; sbl:Matt.23.13 \"κλείετε τὴν βασιλείαν τῶν οὐρανῶν\"; rp:Matt.23.14 \"κλείετε\"; SBLGNT has no 23:14", "Say that the word list pairs two different words at 23:13, not one word parsed two ways."),
 ("161", "device_notes", None, "against a word that does not pass at 5:18", "against one iota or one stroke of the law that does not pass at 5:18", "K62",
  "The row says a word does not pass at 5:18. Record reader K62 found that what does not pass at 5:18 is one iota or one stroke of the law; λόγος is not in the verse.",
  "rp:Matt.5.18 \"ἰῶτα ἓν ἢ μία κεραία οὐ μὴ παρέλθῃ ἀπὸ τοῦ νόμου\"", "Say one iota or one stroke of the law."),
 ("181", "observed_substrate_signals", 3, "WEB paragraph starts 26:36, 26:39, 26:40, 26:42 in the first prayer round (EXTRACTED)",
  "WEB paragraph starts 26:36, 26:39 and 26:40 in the first prayer round, and a new one at 26:42, where the second begins (EXTRACTED)", "K64",
  "The row counts 26:42 in the first prayer round. Record reader K64 found that 26:42 begins the second round (\"Πάλιν ἐκ δευτέρου\"), and the row itself ends the first at 26:41.",
  "rp:Matt.26.42 \"Πάλιν ἐκ δευτέρου\"; WEB paragraph marks before 26:36, 26:39, 26:40 and 26:42 in Matt_web_clean.txt", "Say that WEB's paragraphs at 26:36, 26:39 and 26:40 fall in the first round and that a new one starts at 26:42, where the second begins."),
]
items, log = [], []
for n, (d, f, ix, old, new, lane, wrong, ev, should) in enumerate(F, 1):
    r = next(x for x in R if x["decision_id"] == "M8-Matt-" + d)
    if ix is None: assert r[f].count(old) == 1, (d, f); r[f] = r[f].replace(old, new)
    else: assert r[f][ix].count(old) == 1 and r[f][ix] == old, (d, f, ix); r[f][ix] = new
    items.append({"n": n, "rows": ["M8-Matt-" + d], "kind": "fact", "finding": "claims", "fields": [f], "wrong": wrong, "evidence": ev + "; " + RC % (lane, lane) + " (row statement %s)." % d, "should_stand": should, "source": "orchestrator"})
    log.append({"n": n, "status": "done", "rows": {"M8-Matt-" + d: [f]}, "note": ""})
assert [r["span"] for r in R] == spans
(O / "rows_fixed.jsonl").open("x", encoding="utf-8", newline="\n").write("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in R))
json.dump({"schema": "m8_fix_list.v1", "book": "Matt", "batch": 7, "sources": ["the lean record checks (record readers K50, K51, K54, K55, K57, K60, K62, K64)"], "rows_sha256": hashlib.sha256(raw).hexdigest(), "items": items}, (O / "FIX_LIST.json").open("x", encoding="utf-8", newline="\n"), ensure_ascii=False, indent=1)
json.dump({"items": log}, (O / "FIX_LOG.json").open("x", encoding="utf-8", newline="\n"), ensure_ascii=False, indent=1)
print("ok", len(items), hashlib.sha256((O / "rows_fixed.jsonl").read_bytes()).hexdigest()[:12])
