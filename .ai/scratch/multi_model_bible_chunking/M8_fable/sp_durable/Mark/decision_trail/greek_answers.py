"""greek_disagreements.v3.json: v2 with an answer for every word the two editions parse differently, and rows named as they now stand.
Each answer was written by the orchestrating session (claude-opus-5-5) after reading the row's reasons for both edges beside the two parsings.
usage: greek_answers.py V2 ROWS OUT"""
import hashlib, json, re, sys
A = {("Mark.3.29", "αἰωνίου"): "NO: the word goes with a different noun in each edition, judgement or sin; the edges stand on the scribes' arrival at 3:22 and on 3:30, which gives the reason for the saying",
 ("Mark.4.8", "ἀναβαίνοντα"): "NO: the word goes with the crop in RP and with the seeds in SBLGNT, inside the parable; the edges stand on the lakeside opening at 4:1 and the refrain at 4:9",
 ("Mark.4.11", "τὸ"): "NO: the mystery is what they are given to know in RP and what is given in SBLGNT; the edges stand on the private setting at 4:10 and the new question at 4:13",
 ("Mark.4.11", "μυστήριον"): "NO: the mystery is what they are given to know in RP and what is given in SBLGNT; the edges stand on the private setting at 4:10 and the new question at 4:13",
 ("Mark.4.40", "Τί"): "NO: the question is the same question under either parsing, inside the scene; the edges stand on the evening crossing at 4:35 and the arrival at 5:1",
 ("Mark.5.5", "παντός"): "NO: it belongs to a phrase for at all times, inside the description of the man; the edges stand on the arrival at 5:1 and the herdsmen's flight at 5:14",
 ("Mark.5.13", "αὐτοῖς"): "NO: 5:13 is the last verse, but the word stands in its first clause and means the spirits under either parsing; the edge at 5:13/5:14 stands on the herdsmen as new subject",
 ("Mark.9.26", "πολλὰ"): "NO: it says how hard the spirit tore the boy, inside the scene; the edges stand on the return to the crowd at 9:14 and the entry into a house at 9:28",
 ("Mark.10.40", "τὸ"): "NO: 10:40 is the last verse, but the word only opens the clause about sitting at his right hand; the edge at 10:40/10:41 stands on the ten hearing of it",
 ("Mark.11.8", "τῶν"): "NO: the article goes with trees in RP and with fields in SBLGNT, inside the procession; no edge stands at 11:8, and the outer edges stand on 11:1 and 11:12",
 ("Mark.13.4", "τί"): "NO: 13:4 is the last verse, but the sign asked for is the same under either parsing; the edge at 13:4/13:5 stands on Jesus beginning to speak",
 ("Mark.14.3", "ἀλάβαστρον"): "NO: the editions give the word for the flask another gender and the same meaning; the edge at 14:2/14:3 stands on the new place and the woman's coming",
 ("Mark.14.3", "αὐτοῦ"): "NO: it is the word for him in the pouring over his head, after the scene has opened; the edge at 14:2/14:3 stands on the new place and the woman's coming"}
b = open(sys.argv[1], "rb").read(); r = open(sys.argv[2], "rb").read(); d = json.loads(b); R = [json.loads(x) for x in r.decode("utf-8").splitlines() if x]; c = lambda q: tuple(map(int, q.split(".")[1:])); n = 0  # noqa: E731
for x in d["disagreements"]:
    v = c(x["verse"]); q = [q for q in R if c(q["span"].split("-")[0]) <= v <= c(q["span"].split("-")[-1])]; assert len(q) == 1; q = q[0]
    if (x["row"], x["row_span"]) != (q["decision_id"], q["span"]): x["row_before_the_fix_pass"] = "%s %s" % (x["row"], x["row_span"]); x["row"], x["row_span"] = q["decision_id"], q["span"]; x["in_first_verse"], x["in_last_verse"] = v == c(q["span"].split("-")[0]), v == c(q["span"].split("-")[-1])
    if not re.match(r"(YES|NO): \w", x["boundary_rests_on_it"]): x["boundary_rests_on_it"] = A[(x["verse"], re.sub(r"[^\w]", "", x["rp"]["word"]))]; x["answered_by"] = "the orchestrating session (claude-opus-5-5), 2026-12-21"; n += 1
d["schema"] = "m8_mark_greek_disagreements.v3"; d["supersedes"] = "greek_disagreements.v2.json " + hashlib.sha256(b).hexdigest()[:12]; d["rows_sha256"] = hashlib.sha256(r).hexdigest()
open(sys.argv[3], "w", encoding="utf-8", newline="\n").write(json.dumps(d, ensure_ascii=False, indent=1) + "\n"); print(n, "answered;", [(x["verse"], x["row"], x["boundary_rests_on_it"][:60]) for x in d["disagreements"] if "answered_by" not in x])
