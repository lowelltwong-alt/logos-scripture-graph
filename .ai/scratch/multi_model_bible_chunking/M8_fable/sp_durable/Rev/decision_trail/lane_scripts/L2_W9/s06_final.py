# s06_final.py -- executed by "s05_build.py final" in its namespace. Builds the checks, end_review, target answers and
# tool_runs, saves items/cursor, writes the deliverable and re-collates its Greek. Exact paths only. No Greek is typed here.
import ast
PUNC = ",.;··;"
def TT(i):
    o = byid[i]; return "%s (%s, %s)" % (o["token"].strip(PUNC), i, code(i))
def L(c, v, k): return words[("rp", refs((c, v)))][k]["id"]
def rowtext(r):
    out = []
    for k, v in r.items():
        if isinstance(v, str): out.append(v)
        elif isinstance(v, list): out += [x for x in v if isinstance(x, str)]
    return " ".join(out)
def vlist(xs): return ", ".join(xs) if xs else "none"
with open(WORK + "\\pins.json", encoding="utf-8") as fh: pins = json.load(fh)
def pin(name):
    c = [p["path"] for p in pins if p["path"].replace("/", "\\").endswith("\\" + name)]
    assert len(c) == 1, (name, c); return c[0]
F = {f["id"]: f for f in findings}
RIDS = [r["decision_id"] for r in rows]

# ---- fresh reads behind the citations
with open(pin("book_strategy_Rev.md"), encoding="utf-8") as fh: SL = fh.read().split("\n")
GR = {}
for p in ("P32", "P33", "P34", "P35", "P36"):
    ln = [i + 1 for i, l in enumerate(SL) if l.startswith("| %s |" % p)]
    g = re.search(r"\[([A-D])\]", SL[ln[0] - 1]) if ln else None
    GR[p] = (ln[0] if ln else None, g.group(1) if g else None)
print("strategy plan lines/grades:", GR, "| 'no parent seam' in P33 line:", ("no parent seam" in SL[GR["P33"][0] - 1]) if GR["P33"][0] else None)
sblw = g_213sbl.split(" ")[-1]
l213 = [i + 1 for i, l in enumerate(SL) if "21:3" in l and sblw in l]
print("strategy lines with 21:3 and SBLGNT's word:", l213)
assert l213
e = F[FID["title7"]]["evidence"]; assert "book_strategy_Rev.md line 125" in e[1]
e[1] = e[1].replace("book_strategy_Rev.md line 125", "book_strategy_Rev.md line %d" % l213[0])
F[FID["title7"]]["tier"] = "row"
with open(pin("rev_web_departures.v1.json"), encoding="utf-8") as fh: dep = json.load(fh)
DL = {d["ref"]: d for d in dep["departure_list"]}
DIN = [col(tuple(int(x) for x in k.split(".")[1:])) for k in DL if tuple(int(x) for x in k.split(".")[1:]) in PART]
d13, d7 = DL["Rev.20.13"], DL["Rev.21.7"]
assert d13["disclosure_line"] in ROW["W9-006"][DN] and d13["disclosure_line"].endswith(old5) and d13["disclosure_line"].count(". ") + 1 == 4
assert d7["disclosure_line"] in ROW["W9-008"][DN] and d7["disclosure_line"].endswith(old8) and d7["disclosure_line"].count(". ") + 1 == 2
W13 = "each one according to his works"; W7 = "I will give him these things"; W15 = "that with it he should strike the nations"
assert W13 in W["web"][(20, 13)] and W7 in W["web"][(21, 7)] and W13 in d13["disclosure_line"] and W7 in d7["disclosure_line"]
w15 = W15 in W["web"][(19, 15)]; print("WEB 19:15 phrase found:", w15)
with open(SP + r"\Rev\review\BRIEF_L2_W9.md", encoding="utf-8") as fh:
    TARGETS = [m.group(1) for m in re.finditer(r"(?m)^\*\*(.+?)\*\* \(§7;", fh.read())]
print("targets:", len(TARGETS), [t[:28] for t in TARGETS]); assert len(TARGETS) == 3

# ---- findings: evidence adjusted to what was re-read
e = F[FID["person8"]]["evidence"]; assert "Rev_rp.txt has " in e[1] and "Rev_sbl.txt has " in e[1]
e[1] = e[1].replace("Rev_rp.txt has ", "Rev_rp.txt Rev.21.6 has ").replace("Rev_sbl.txt has ", "Rev_sbl.txt Rev.21.6 has ")
RID = P("[[rp:Rev.19.11:21]], [[rp:Rev.19.11:23]], [[rp:Rev.19.15:12]], [[rp:Rev.19.15:17]], [[rp:Rev.19.15:24]] and [[rp:Rev.19.16:1]]")
e = F[FID["verbs"]]["evidence"]
e[1] = ("The subject of that verb is the rider by my reading of the bytes (INFERRED): a third singular beside the pronoun that takes up the sword"
        + ("; Rev_web_clean.txt Rev.19.15 has '" + W15 + "'" if w15 else "") + ". The row's sentence says the verbs whose subject is the rider are present or future in form and lists "
        + P("[[rp:Rev.19.11:21]], [[rp:Rev.19.11:23]], [[rp:Rev.19.15:17]] and [[rp:Rev.19.15:24]]") + "; those four labels hold, the general statement does not.")
e[2] = ("s03_analyze.py J1 lists the verb rows of 19:11-19:16 from the extract. The finite forms whose subject is the rider by my reading (INFERRED) are " + RID
        + ": every indicative among them is present or future, and the one subjunctive is aorist. The correction limits the sentence to the indicatives and adds no Greek.")
a6 = {x["path"]: x["quote"] for x in rep["web_quotes"]["flags"] if x.get("issue", "").startswith("a6_")}
e15 = [x for x in rep["web_quotes"]["flags"] if x.get("issue", "").startswith("e15b")]
assert a6 == {"[5].device_notes": "each one according to his", "[7].device_notes": "I will give him these"} and len(e15) == 3
for key, path in (("dep6", "[5].device_notes"), ("dep8", "[7].device_notes")):
    F[FID[key]]["evidence"].append("run_validator_suite.py, member web_quotes, flags the WEB words '" + a6[path] + "' in this field as a6_web_wording_without_the_convention "
        "(five or more WEB words owe curly double quotes and an in-field web: ref). The words stand inside the copied line. The flag is a question for the BOSS; the correction does not touch the copied line, "
        "and the same question arises wherever a row carries a disclosure line whole.")

# ---- earlier outputs of this lane's own scripts, re-read
with open(WORK + "\\s03_out.txt", encoding="utf-8") as fh: s03 = fh.read().split("\n")
def sect(a, b):
    i = next(n for n, l in enumerate(s03) if l.startswith("== " + a)); j = next(n for n, l in enumerate(s03) if l.startswith("== " + b))
    return s03[i:j]
B3 = {}
for l in sect("B.", "C."):
    m = re.match(r"\s+(W9-\d+) runs (\d+) ok (\d+) \(rp (\d+), sbl (\d+); by cite (\d+), by head (\d+)\)", l)
    if m: B3[m.group(1)] = [int(x) for x in m.groups()[1:]]
BH = [int(x) for x in re.search(r"total (\d+); byte-found at cited verse (\d+); failures (\d+); unbound (\d+)", sect("B.", "C.")[0]).groups()]
C3 = {}; CO = {}
for l in sect("C.", "D."):
    m = re.match(r"\s+(W9-\d+)\s+(\S+)\s+(\d+:\d+)\s+(\S+)\s+\|", l)
    if m:
        d = re.search(r"sbl disclosures at verse (\d+)", l); C3.setdefault(m.group(1), []).append((m.group(3), m.group(4), int(d.group(1))))
    m = re.search(r"duty cases \(distinct row/verse/quote\): (\d+); without a covering disclosure: (\d+)", l)
    if m: CO["duty"] = (int(m.group(1)), int(m.group(2)))
    m = re.search(r"sbl-bound runs (\d+), all byte-found: (\w+)", l)
    if m: CO["sbl"] = (int(m.group(1)), m.group(2))
    m = re.search(r"sign-only verse, quote crosses the sign: (W9-\d+) \S+ (\d+:\d+)", l)
    if m: CO.setdefault("signonly", set()).add((m.group(1), m.group(2)))
D3 = {}
for l in sect("D.", "E."):
    m = re.match(r"\s+(W9-\d+) span (\S+) \((\d+) vv\) parent (P\d+) inside=(\w+) title_matches_plan=(\w+) ref tokens (\d+) bad (\[.*?\]); web:/dual tokens (\d+)", l)
    if m: D3[m.group(1)] = m.groups()[1:]
E3 = {}
for l in sect("E.", "F."):
    m = re.match(r"\s+(W9-\d+) pilcrow set (\{.*?\}) row claims (\{.*?\}) problems (\[.*?\]) \| midverse (\[.*?\]) \| signs ok=(\w+) diffs ok=(\w+) \| sign-only (\[.*?\]) claimed (\[.*?\]) \| WEB-paragraph mentions (\d+)", l)
    if m: E3[m.group(1)] = [ast.literal_eval(m.group(2)), ast.literal_eval(m.group(3)), m.group(4), m.group(5), m.group(6), m.group(7), ast.literal_eval(m.group(8)), ast.literal_eval(m.group(9)), int(m.group(10))]
FS = sect("F.", "G."); f_false = sum(l.count("=False") for l in FS if " signals:" in l); f_n = sum(l.count("=True") + l.count("=False") for l in FS if " signals:" in l)
J4 = int(re.search(r"case/gender/number/person: (\d+)", "\n".join(sect("J4.", "J5."))).group(1))
print("s03 parsed: B %s %d rows | C %s rows %d | D %d | E %d | F lines %d with False %d | J4 %d" % (BH, len(B3), CO, len(C3), len(D3), len(E3), len(FS), f_false, J4))
assert len(B3) == len(C3) == len(D3) == len(E3) == 8 and CO["duty"][1] == 0 and sum(len(v) for v in C3.values()) == CO["duty"][0]
with open(WORK + "\\runs.json", encoding="utf-8") as fh: RUNS = json.load(fh)
RJ = {}
for x in RUNS: RJ.setdefault((x["row"], x["field"], x["run"]), []).append(x)

# ---- spans and per-row facts
SPAN = {}; row_of = {}
for r in rows:
    g = [int(x) for x in re.search(r"(\d+)[.:](\d+)\D+?(\d+)[.:](\d+)", r["span"] if isinstance(r["span"], str) else json.dumps(r["span"])).groups()]
    SPAN[r["decision_id"]] = S(*g)
    for cv in SPAN[r["decision_id"]]: row_of[cv] = r["decision_id"]
assert sorted(row_of) == PART
STARTS = set(pm["rp_paragraph_starts"]); SIGNS = set(pm["sbl_variant_sites"]); DIFFS = set(pm["rp_sbl_differences"]); MIDV = set(pm["rp_paragraph_midverse"])
def vset(wit, key): return [col(cv) for cv in PART if any(key in o.get("lexeme_keys", []) for o in words[(wit, refs(cv))])]
def last_tier(t):
    m = re.findall(r"\((MEASURED|EXTRACTED|INFERRED|REPORTED|ASSUMED|UNAVAILABLE|TRANSCRIBED)\)", t); return m[-1] if m else "none"
bad = []
def chk(i, rx, key=None):
    if not re.search(rx, code(i)) or (key and key not in byid[i]["lexeme_keys"]): bad.append((i, code(i), rx, key))
for cv in ((19, 11), (19, 17), (19, 19), (20, 1), (20, 4), (20, 11), (20, 12), (21, 1)): chk(R(cv[0], cv[1], 1), r"^V-2AAI-1S$", "G3708")
for i, rx in ((R(19, 17, 2), "^N-ASM$"), (R(20, 1, 2), "^N-ASM$"), (R(20, 4, 2), "^N-APM$"), (R(20, 11, 2), "^N-ASM$"), (R(21, 1, 2), "^N-ASM$"), (R(21, 1, 3), "^A-ASM$"), (R(20, 12, 2), "^T-"),
              (L(19, 21, -5), "^V-API-3P$"), (L(20, 3, -5), "^V-PAI-3S$"), (L(20, 3, -3), "^V-APN$"), (L(20, 15, -6), "^V-API-3S$"), (L(21, 4, -4), "^CONJ$"), (L(21, 4, -1), "^V-2AAI-3P$"),
              (R(20, 4, 56), "^T-"), (R(20, 4, 4), "^V-AAI-3P$"), (R(19, 16, 1), "^V-PAI-3S$"), (R(21, 5, 9), "^A-APN$"), (R(20, 10, 22), "^V-FPI-3P$"), (R(19, 11, 6), "^V-2AMM-2S$")): chk(i, rx)
chk(R(21, 5, 9), "^A-", "G2537")
print("index checks failed:", bad); assert not bad
form = skel(" ".join(byid[R(19, 11, k)]["token"] for k in (0, 1))).strip()
KE = {w: [col(cv) for cv in PART if skel(W[w][cv]).strip().startswith(form + " ")] for w in ("rp", "sbl")}
print("formula verses:", KE); assert KE["rp"] == KE["sbl"] and len(KE["rp"]) == 8 and KE["rp"][-1] == "21:1"
BAN = r"sequel|flashback|recapitulat|parallel account|cycle restart|preterist|historicist|futurist|idealist|millennial|millennium|NA28|Nestle|Textus|Majority"
banhits = {r["decision_id"]: len(re.findall(BAN, rowtext(r), flags=re.I)) for r in rows}
print("banned-word hits per row:", banhits)
t56 = twin(R(20, 4, 56)); t13 = twin(R(21, 5, 13)); ti = twin(R(19, 11, 6)); td = twin(R(19, 17, 19))
print("twins: 20:4:56 %s | 21:5:13 %s | 19:11:6 %s | 19:17:19 %s" % (t56, t13, ti, td))
g33 = ("book_strategy_Rev.md line %d grades the seam before P33 [%s]." % GR["P33"]) if GR["P33"][1] else "the strategy's grade for this seam was not re-read."
ANA = "with an object that has no article, "
A4 = {
 "W9-001": "Onset 19:11: after " + TT(R(19, 11, 0)) + " the seer's own verb " + TT(R(19, 11, 1)) + " takes up first-person narrative with a new object, and " + TT(R(19, 11, 5)) + " " + TT(R(19, 11, 6))
   + " follows (SBLGNT parses the twin of that last word as a particle, " + P("[[%s]]" % ti) + "; the editions differ on its part of speech and neither is chosen). Close of the unit before, 19:10: the verse ends on the words "
   + g_1910 + " (rp:Rev.19.10), the clause that closes the exchange between the angel and the seer; whether that clause is the angel's or the narrator's is not decided here, and 19:10 lies outside the part's extract, so the layer gives no parse and the reading is mine (INFERRED). The Greek bears the seam: an exchange in speech gives way to a first-person aorist of seeing.",
 "W9-002": "Onset 19:17: " + TT(R(19, 17, 0)) + " " + TT(R(19, 17, 1)) + " " + ANA + TT(R(19, 17, 2)) + ". Close of the unit before, 19:16: the present " + TT(R(19, 16, 1)) + " and the written name that ends on " + TT(L(19, 16, -1))
   + ". The Greek bears the seam: description in the present gives way to the aorist of seeing and a new participant without the article. The same two opening words stand at 19:19 inside the row (" + TT(R(19, 19, 1))
   + "), so the formula alone does not rank the seam; the row carries confidence medium_low and a merge-role refs entry at its far edge.",
 "W9-003": "Onset 20:1: " + TT(R(20, 1, 0)) + " " + TT(R(20, 1, 1)) + " " + ANA + TT(R(20, 1, 2)) + " " + TT(R(20, 1, 3)) + ". Close of the unit before, 19:21: the aorist passive " + TT(L(19, 21, -5))
   + " ends the battle scene. The Greek bears a seam. Its signal is the same as at 19:17 (W9-002), so the Greek is neutral on whether this seam outranks that one, which is the question at the parent seam 19:21/20:1; " + g33
   + " The row carries confidence medium_low, frontier_flag_considered true and a merge-role refs entry at 19.21/20.1.",
 "W9-004": "Onset 20:4: " + TT(R(20, 4, 0)) + " " + TT(R(20, 4, 1)) + " " + ANA + TT(R(20, 4, 2)) + ", and a new plural verb " + TT(R(20, 4, 4)) + ". Close of the unit before, 20:3: " + TT(L(20, 3, -5)) + " with the infinitive " + TT(L(20, 3, -3))
   + " and the time phrase that ends on " + TT(L(20, 3, -1)) + ". The Greek bears the seam. One RP word tells toward linkage: the article " + TT(R(20, 4, 56)) + " before the thousand-years phrase of 20:4 "
   + ("has no SBLGNT twin in the extract and, " if t56 is None else "(twin " + str(t56) + ") ") + "by my reading (INFERRED), points back to the phrase of 20:2-20:3; the row quotes RP there, discloses SBLGNT's wording at 20:4 (s03_analyze.py C) and names the rival row 20:1-20:6.",
 "W9-005": "Onset 20:7: " + TT(R(20, 7, 0)) + " " + TT(R(20, 7, 1)) + " " + TT(R(20, 7, 2)) + " opens a temporal clause, and the main clause brings a new subject, " + TT(R(20, 7, 8)) + ", with the future " + TT(R(20, 7, 6))
   + ". Close of the unit before, 20:6: the future " + TT(R(20, 6, 28)) + " and the phrase that ends on " + TT(L(20, 6, -1)) + ". The clause and the new subject bear the seam; the tense is neutral, since future forms stand on both sides of 20:6/20:7 (findings "
   + FID["close4"] + " and " + FID["change5"] + ").",
 "W9-006": "Onset 20:11: " + TT(R(20, 11, 0)) + " " + TT(R(20, 11, 1)) + " " + ANA + TT(R(20, 11, 2)) + ". Close of the unit before, 20:10: the future passive " + TT(R(20, 10, 22)) + " and the duration phrase that ends on " + TT(L(20, 10, -1))
   + ". The Greek bears the seam: a future gives way to the aorist of seeing and a new object. Inside the row the formula returns at 20:12 with an object that has the article (" + TT(R(20, 12, 1)) + " " + TT(R(20, 12, 2)) + "), which fits a row-internal reading of 20:12.",
 "W9-007": "Onset 21:1: " + TT(R(21, 1, 0)) + " " + TT(R(21, 1, 1)) + " with objects that have no article, " + TT(R(21, 1, 2)) + " " + TT(R(21, 1, 3)) + ". Close of the unit before, 20:15: the aorist passive " + TT(L(20, 15, -6))
   + " and the lake phrase that ends on " + TT(L(20, 15, -1)) + ". The Greek bears the seam: a judgment scene closes and the verb of seeing takes new objects.",
 "W9-008": "Onset 21:5: " + TT(R(21, 5, 0)) + " " + TT(R(21, 5, 1)) + " with a named subject that has the article, " + TT(R(21, 5, 2)) + " " + TT(R(21, 5, 3)) + ". Close of the unit before, 21:4: the clause opened by " + TT(L(21, 4, -4)) + " ends on " + TT(L(21, 4, -1))
   + ", the last words of the voice of 21:3. The Greek bears a turn of speaker and no more: no verb of seeing or hearing stands at 21:5, and " + TT(R(21, 5, 9)) + " takes up the stem of 21:1 and 21:2 (lemma row G2537), which ties the row to the one before; the row names the rival that keeps 21:1-21:8 whole. Far edge, 21:8/21:9: Rev_rp.txt Rev.21.9 opens "
   + G("rp", 21, 9, 0, 1) + " (rp:Rev.21.9) with a new subject; 21:9 lies outside the extract, so the layer is UNAVAILABLE there.",
}
A6 = {
 "W9-006": "Departure verse 20:13 (rev_web_departures.v1.json departure_list, class %s, subclass %s): the row quotes RP, " % (d13.get("class"), d13.get("subclass")) + g_2013 + " (rp:Rev.20.13), discloses the WEB wording '" + W13
   + "' (found in Rev_web_clean.txt Rev.20.13) and argues from the Greek plural: " + P("[[rp:Rev.20.13:22]] and [[rp:Rev.20.13:27]], twins [[%s]] and [[%s]]" % (twin(R(20, 13, 22)), twin(R(20, 13, 27)))) + ", beside the singular " + P("[[rp:Rev.20.13:23]]")
   + ". The file's disclosure line stands whole in device_notes. No WEB-only feature is offered as Greek evidence. Finding " + FID["dep6"] + " concerns the copied line's missing tier word.",
 "W9-008": "Departure verse 21:7 (rev_web_departures.v1.json departure_list, class %s): the row quotes RP, " % d7.get("class") + g_217 + " (rp:Rev.21.7), discloses the WEB wording '" + W7 + "' (found in Rev_web_clean.txt Rev.21.7) and argues from the third person: "
   + P("[[rp:Rev.21.7:2]] with twin [[%s]]" % twin(R(21, 7, 2))) + ". The file's disclosure line stands whole in device_notes, and the file routes 21:7 to the end review (item I-15). Finding " + FID["dep8"] + " concerns the copied line's missing tier word.",
}
A7 = {
 "W9-001": "Finding " + FID["verbs"] + ": the tense sentence carries INFERRED, the right tier for a label of the writer's own, but its general statement is contradicted by " + P("[[rp:Rev.19.15:12]]") + ".",
 "W9-002": "No tier finding: the speech and summons readings of 19:17 carry INFERRED and the stem counts carry MEASURED with the script named.",
 "W9-003": "No tier finding. The sentence on the time words of 20:3 carries EXTRACTED for the sliced words; the gloss of lemma rows G5507, G2094 and G5550 is REPORTED (TBESG) and is used here only to confirm that these are words of time.",
 "W9-004": "The label 'temporal clause' at 20:7 rides in a sentence whose tier word is EXTRACTED for the sliced words; the tense reading in the next sentence carries INFERRED. Not filed as a tier finding, since the reading gets its own tier there; finding " + FID["close4"] + " concerns what that sentence leaves out.",
 "W9-005": "Findings " + FID["change5"] + " and " + FID["plural5"] + " concern what the INFERRED sentences state, not their tier word.",
 "W9-006": "Finding " + FID["dep6"] + ": the copied disclosure line states a witness reading, a WEB wording and a mark claim with no tier word; the same reading carries INFERRED in boundary_rationale.",
 "W9-007": "Where the sentence on the AUDITION formula of 21:3 labels a form, the label rides under that sentence's EXTRACTED (the device pair); the third-person reading that follows carries INFERRED. Not filed as a tier finding.",
 "W9-008": "Finding " + FID["person8"] + ": the first-person labels at 21:5 and 21:6 ride only under EXTRACTED, where rule 3 asks INFERRED. Finding " + FID["dep8"] + ": the copied disclosure line carries no tier word.",
}
A8 = {
 "W9-001": "The conflict is the general statement on the rider's verbs against " + P("[[rp:Rev.19.15:12]]") + " (finding " + FID["verbs"] + "). The name, call, seated and mouth stems stand in the verses the row gives (lemma rows G3686, G2564, G2521, G4750; book_occurrences MEASURED).",
 "W9-002": "The gathering stem (G4863) stands at 19:17, 19:19 and 20:8, flesh (G4561) at 19:18 and 19:21, bird (G3732) at 19:17 and 19:21, as the row says. The first word of the summons at 19:17 is parsed as a verb in RP and as an adverb in SBLGNT ("
   + P("[[rp:Rev.19.17:19]] | [[%s]]" % td) + "); both are cited and neither is chosen (end_review).",
 "W9-003": "False prophet (G5578) at 19:20 and 20:10; beast (G2342) at 19:19, 19:20, 20:4 and 20:10; the dragon, devil and Satan keys together at 20:2, 20:7 and 20:10; thousand (G5507) and year (G2094) in 20:2 to 20:7: all as the row says.",
 "W9-004": "Every label holds. The future forms of 20:6 that the tense sentence leaves out (" + P("[[rp:Rev.20.6:20]], [[rp:Rev.20.6:28]]") + ") are the subject of finding " + FID["close4"] + ".",
 "W9-005": "Two conflicts: 'the change to future verbs' at the onset against the future forms of 20:6 (finding " + FID["change5"] + "), and 'future verbs in 20:8' against the one future form there, " + P("[[%s]]" % FUT8[0]) + " (finding " + FID["plural5"]
   + "). The SBLGNT verb of 20:9 has lemma row G6059, whose Abbott-Smith entry is attached under K_AS_LEMMA_UNNUMBERED; no record cites that entry.",
 "W9-006": "The judging verb (G2919) stands at 20:12 and 20:13 with one code; the lake stem (G3041) at 19:20, 20:10, 20:14, 20:15 and 21:8; at 20:13 the verb and the possessive are plural in both editions beside the singular distributive word.",
 "W9-007": "The verb of seeing at 21:2 stands after its object; new (G2537) at 21:1, 21:2 and 21:5; the passed-away stem (G0565) at 21:1 and 21:4; God in the third person at 21:3.",
 "W9-008": "The person and number labels of 21:5 to 21:7 hold. The two UNAVAILABLE records are the claims about 21:9 and 19:9, which lie outside the part's extract; that is never evidence against them, and the witness bytes of both were collated in step 1. At 21:6 the self-naming verb differs between the witnesses in person and number ("
   + P("[[rp:Rev.21.6:3]] | [[sbl:Rev.21.6:3]]") + "), which the row discloses.",
}
STEPS = ["1. Splices", "2. Witness differences (rule 10; C6)", "3. Numbering and the standing clause (rules 1 and 11; C5, C10)", "4. The seam in Greek, from both sides",
         "5. Marks in both directions (rule 9; C8)", "6. The versional face (rules 10 and 13)", "7. Tiers on Greek claims (rule 3; C9)", "8. Layer re-check (F-03)"]
def build_row(r):
    rid = r["decision_id"]; vs = SPAN[rid]; t = rowtext(r); recs = [c["rec"] for c in C if c["rid"] == rid]
    b = B3[rid]; rv = sorted(set(x["where"] for x in RUNS if x["row"] == rid and x["where"]), key=lambda s: tuple(int(k) for k in s.split(":")))
    c1 = ("%d Greek runs in the row's fields (%d cited to rp, %d to sbl), at verses %s to %s; each is an exact substring of the verse it cites in Rev_rp.txt or Rev_sbl.txt (s03_analyze.py B: found %d of %d; bound by a cite %d, by a single-verse refs head %d). citation_sweep.py GREEN, problems []."
          % (b[0], b[2], b[3], rv[0], rv[-1], b[1], b[0], b[4], b[5]))
    if rid == "W9-008": c1 += " Three of the runs in device_notes stand inside curly double quotes, which the suite member web_quotes flags (e15b, 3 flags); their bytes collate, and the delimiter is left as an open question (unresolved_uncertainty)."
    signs = [col(cv) for cv in vs if refs(cv) in SIGNS]; diffs = [col(cv) for cv in vs if refs(cv) in DIFFS]
    e3 = E3[rid]; assert e3[4] == "True" and e3[5] == "True" and e3[2] == "[]", (rid, e3)
    cs = C3[rid]; cv_ = sorted(set(x[0] for x in cs), key=lambda s: tuple(int(k) for k in s.split(":"))); assert min(x[2] for x in cs) >= 1
    keys = sorted(set(x["row"] for rec in recs for x in rec["layer_rows"] if x["field"] == "book_occurrences"))
    kdiff = [k for k in keys if vset("rp", k) != vset("sbl", k)]
    c2 = ("SBLGNT sign verses inside the span (pmarks_Rev.json sbl_variant_sites): %s. Verses where RP and SBLGNT differ (rp_sbl_differences): %s. The row lists both sets exactly (s03_analyze.py E). %d RP quotation(s) at difference verses (%s) fall on a sign or are not contiguous in SBLGNT (%s), and each has an SBLGNT disclosure at its verse (s03_analyze.py C)."
          % (vlist(signs), vlist(diffs), len(cs), vlist(cv_), ", ".join(sorted(set(x[1] for x in cs)))))
    so = [s for s in signs if s not in diffs]
    if so: c2 += " %s: a sign verse where the wording does not differ; the row says its content is UNAVAILABLE, and rule 10 asks no disclosure there." % vlist(so)
    ext = sorted(v for (rr, v) in CO.get("signonly", set()) if rr == rid and v not in so)
    if ext: c2 += " The row also quotes RP at %s, outside its span, across a sign of a verse where the wording does not differ." % vlist(ext)
    if keys: c2 += " The stems the row weighs stand in the same verses of the part in both witnesses for lemma keys %s%s (extract word rows; the SBLGNT side rests on INFERRED Strong's links)." % (vlist(keys), "" if not kdiff else ", except " + vlist(kdiff))
    d = D3[rid]; assert d[3] == "True" and d[4] == "True" and d[6] == "[]" and d[7] == "0", (rid, d)
    c3 = ("Span %s (%s verses) lies inside parent %s, and parent_collection equals the plan's id and title (strategy_plan_Rev.json). %s ref tokens in the row's fields: 0 off the WEB numbering at offset zero, 0 web: or dual tokens (s03_analyze.py D). The span touches none of 12:17, 12:18 and 13:1, so rule 11 asks nothing of this row. check_tiling.py GREEN: 34 of 34 verses of Rev.19.11-Rev.21.8 covered once."
          % (d[0], d[1], d[2], d[5]))
    if rid in ("W9-007", "W9-008"): c3 += " The parent's title is the subject of finding " + FID["title7"] + "."
    after = ORDER[POS[vs[-1]] + 1]
    pil = [(vs[0], "the row's first verse")] + [(cv, "interior") for cv in vs[1:] if refs(cv) in STARTS] + [(after, "the verse after the row")]
    mine = {col(cv): (refs(cv) in STARTS) for cv, _ in pil}; assert mine == e3[0], (rid, mine, e3[0])
    nopil = [col(cv) for cv, _ in pil if refs(cv) not in STARTS]
    c5 = ("RP pilcrows on the disclosure set (pmarks_Rev.json rp_paragraph_starts): %s. The row states each with that polarity, at the verse that carries it (s03_analyze.py E: problems []). No mid-verse pilcrow lies in the span (%d of its verses in rp_paragraph_midverse)."
          % ("; ".join("%s %s (%s)" % (col(cv), "pilcrow" if refs(cv) in STARTS else "no pilcrow", w) for cv, w in pil), sum(1 for cv in vs if refs(cv) in MIDV)))
    if nopil: c5 += " For the %d verse(s) without a pilcrow (%s) the words 'nothing is concluded from that absence' stand %d time(s) in the row." % (len(nopil), vlist(nopil), t.count("nothing is concluded from that absence"))
    c5 += " SBLGNT signs are listed as bare locations (step 2) and are not mixed with pilcrows; %d mention(s) of WEB paragraphing. check_marks.py GREEN: flags 0, warns 0." % e3[8]
    c6 = A6.get(rid) or ("No entry of rev_web_departures.v1.json's departure_list lies in %s to %s (its entries inside the part: %s). The row has %d web: token(s) and %d curly-quoted English string(s), so no WEB wording is offered as Greek evidence; RP's grammar is quoted as printed, every run being a byte copy (step 1)."
          % (col(vs[0]), col(vs[-1]), vlist(DIN), len(re.findall(r"web:Rev", t)), len(re.findall("“[A-Za-z]", t))))
    if rid == "W9-007": c6 += " At 21:3 Rev_web_clean.txt has 'out of heaven', with RP; the parent title's phrase is the subject of finding " + FID["title7"] + "."
    tw = {w: len(re.findall(r"\(%s\)" % w, t)) for w in ("MEASURED", "EXTRACTED", "INFERRED", "UNAVAILABLE")}
    lt = {}
    for rec in recs: lt[last_tier(rec["claim"]["text"])] = lt.get(last_tier(rec["claim"]["text"]), 0) + 1
    c7 = ("Tier words in the row: MEASURED %d (measure_w9.py named %d time(s)), EXTRACTED %d, INFERRED %d, UNAVAILABLE %d. Of the %d claims of step 8, the last tier word of the claim text is %s. The layer rows behind them give parse, lemma and gloss at REPORTED and book_occurrences at MEASURED; no claim cites the layer or a lexicon as its source. "
          % (tw["MEASURED"], t.count("measure_w9.py"), tw["EXTRACTED"], tw["INFERRED"], tw["UNAVAILABLE"], len(recs), ", ".join("%s in %d" % (k, v) for k, v in sorted(lt.items()))) + A7[rid])
    vc = {v: sum(1 for rec in recs if rec["verdict"] == v) for v in ("HOLDS", "CONFLICTS", "UNAVAILABLE")}
    c8 = "%d records over the verses %s to %s: %d HOLDS, %d CONFLICTS, %d UNAVAILABLE. " % (len(recs), col(vs[0]), col(vs[-1]), vc["HOLDS"], vc["CONFLICTS"], vc["UNAVAILABLE"]) + A8[rid]
    res = [c1, c2, c3, A4[rid], c5, c6, c7, c8]
    return {"row_id": rid, "checks": [{"step": STEPS[i], "result": res[i]} for i in range(8)], "layer_recheck": recs}

# ---- judge and save row by row
open(WORK + "\\items.jsonl", "wb").close()
rows_checked = []
for n, r in enumerate(rows):
    rc_ = build_row(r); rows_checked.append(rc_)
    item = dict(rc_); item["findings"] = [f for f in findings if f["row_id"] == r["decision_id"]]
    with open(WORK + "\\items.jsonl", "ab") as fh: fh.write((json.dumps(item, ensure_ascii=False) + "\n").encode("utf-8"))
    with open(WORK + "\\cursor.json", "wb") as fh: fh.write((json.dumps({"next": RIDS[n + 1] if n + 1 < len(RIDS) else "DONE", "saved": n + 1}) + "\n").encode("utf-8"))

# ---- end_review
def dec(i): return byid[i]["parse_decoded"]["value"] or {}
ER = {}
for cv in PART:
    for o in words[("rp", refs(cv))]:
        t = twin(o["id"]); tw = byid.get(t) if t else None
        if not tw or skel(o["token"]) != skel(tw["token"]): continue
        a, b = dec(o["id"]), dec(t); pa, pb = str(a.get("part_of_speech")), str(b.get("part_of_speech"))
        cgn = [k for k in ("case", "gender", "number") if a.get(k) is not None and b.get(k) is not None and str(a[k]).lower() != str(b[k]).lower()]
        one = [k for k in ("case", "gender", "number") if (a.get(k) is None) != (b.get(k) is None)]
        if cgn: kind = ("cgn", ", ".join(cgn), "")
        elif pa.lower() != pb.lower(): kind = ("pos", pa, pb)
        elif one: kind = ("one", ", ".join(one), "")
        else: continue
        ER.setdefault((row_of[cv], kind), []).append((o["id"], t))
end_review = []
for (rid, kind), prs in sorted(ER.items(), key=lambda kv: (kv[0][0], kv[1][0][0])):
    pairs = "; ".join("%s | %s, %s" % (TT(a), b, code(b)) for a, b in prs)
    if kind[0] == "pos":
        what = "The two editions give an identical form a different part of speech (RP: %s; SBLGNT: %s): %s. " % (kind[1], kind[2], pairs)
        if kind[1] == "Verb": what += "RP alone states a person, number and mood for the form. "
        what += "No case, gender or number value conflicts, and no harmonisation of the two schemes' classes is staged. Both parsings are cited and neither is chosen."
    elif kind[0] == "one":
        what = "For an identical form one edition states %s and the other does not: %s. No value conflicts. Listed so that the end review can say whether this counts as a parse disagreement; neither is chosen." % (kind[1], pairs)
    else:
        what = "The twins' decoded %s differ for an identical form: %s. Both parsings are cited, they disagree, and neither is chosen." % (kind[1], pairs)
    ids = [a for a, b in prs] + [b for a, b in prs]
    end_review.append({"rule": "parse_disagreement", "row_id": rid, "tokens": ids, "layer_rows": ids, "what": what})
ntok = sum(len(v) for v in ER.values()); kinds = {}
for (rid, kind), prs in ER.items(): kinds[kind[0]] = kinds.get(kind[0], 0) + len(prs)
print("end_review entries %d, twin pairs %d, by kind %s" % (len(end_review), ntok, kinds))

# ---- target answers
s213 = [o["id"] for o in words[("sbl", "Rev.21.3")] if re.search("[⸀-⸅]", o["token"])]
t7 = rowtext(ROW["W9-007"]); q213 = [i for i in s213 if byid[i]["token"].strip(PUNC) in t7]
firsts = {rid: col(SPAN[rid][0]) for rid in RIDS}
onform = [rid for rid in RIDS if firsts[rid] in KE["rp"]]; inner = [v for v in KE["rp"] if v not in firsts.values()]
conf = {r["decision_id"]: (r["confidence"], r["frontier_flag_considered"]) for r in rows}
target_answers = [
 {"target": TARGETS[0], "rows": RIDS[:7], "follows_disposition": True, "evidence": [
   "Verses of 19:11-21:8 whose skeleton (rev_lib.skeleton) opens with the two words that open Rev_rp.txt Rev.19.11: in Rev_rp.txt %s; in Rev_sbl.txt the same %d verses. Seven stand in 19:11-20:15 and an eighth at 21:1, as the disposition says (MEASURED, s05_build.py final; the same lists in s04_supp.py section 8)." % (vlist(KE["rp"]), len(KE["sbl"])),
   "Rows open on that formula at %s (%s). The formula verses %s are row-internal (%s). W9-005 opens at 20:7 on a temporal clause, " % (vlist([firsts[x] for x in onform]), vlist(onform), vlist(inner), vlist(sorted(set(row_of[tuple(int(k) for k in v.split(":"))] for v in inner))))
     + TT(R(20, 7, 1)) + " " + TT(R(20, 7, 2)) + ". s03_analyze.py F tested every device claim of observed_substrate_signals against rev_device_inventory.json: %d of the %d claims it tested came out False." % (f_false, f_n),
   "Rule 4 and C7: s05_build.py final found %d hit(s) in the 8 rows for sequel, flashback, recapitulation, parallel account, cycle restart, a school name or a millennial term. s04_supp.py section 7 swept the rows for words of event order; its hits are mark disclosures ('the verse after the row'), 'A second rival', positions in the text ('an earlier verse of the part', 'before 21:9', 'before the throne') and the order of narration inside one row. No row says that one vision's events come before, after, during or again with another's. The text's own time words are quoted and cited: 20:3 in W9-003 and W9-004, 20:10 in W9-005." % sum(banhits.values()),
   "The recapitulation question stays open in the rows. W9-002 and W9-003 meet at the parent seam 19:21/20:1; they carry confidence %s and %s with frontier_flag_considered %s and %s, and each has a merge-role refs entry at 19.21/20.1 (named in the hand-inspect list of _validate_writer_part_rev.py). %s In Greek the onset of 20:1 is the same formula with an object without the article as at 19:17, so the Greek bears a seam and is neutral on its rank (step 4, W9-003)."
     % (conf["W9-002"][0], conf["W9-003"][0], str(conf["W9-002"][1]).lower(), str(conf["W9-003"][1]).lower(), g33[0].upper() + g33[1:]),
   "Findings " + FID["close4"] + " and " + FID["change5"] + " touch how W9-004 and W9-005 weigh the rival row 20:4-20:10 (no tense changes at 20:6/20:7); they do not touch the disposition."]},
 {"target": TARGETS[1], "rows": ["W9-007", "W9-008"], "follows_disposition": True, "evidence": [
   "P35 is 21:1-21:8: W9-007 holds 21:1-21:4 and W9-008 holds 21:5-21:8, both inside the parent (s03_analyze.py D). P36 to P38 lie in part W10 and are not reviewed here.",
   "Rule 7 names 21:5-21:8. W9-008 names its speakers from the closed list: 'contested (the one seated on the throne or the angel)' for the command to write in 21:5, and the one seated on the throne for 21:6-21:8. Each rests on a quoted signal that collates to Rev_rp.txt: the formula with a named subject, "
     + TT(R(21, 5, 1)) + " " + TT(R(21, 5, 2)) + " " + TT(R(21, 5, 3)) + "; the formula without a subject word, " + TT(R(21, 5, 12)) + " " + TT(R(21, 5, 13)) + ", before " + TT(R(21, 5, 14)) + "; the self-naming verb " + TT(R(21, 6, 3)) + ".",
   "The second candidate rests on Rev_rp.txt Rev.19.9, which holds the words of the 21:5 formula with the command to write (s03_analyze.py G: True); 19:9 lies outside the extract, so the layer is UNAVAILABLE there. "
     + ("SBLGNT at 21:5 has no twin for " + P("[[rp:Rev.21.5:13]]") + "; " if t13 is None else "") + "the row discloses SBLGNT's wording at 21:5 (s03_analyze.py C).",
   "W9-007 holds no verse of rule 7's list. It names the voice of 21:3 by the text's words and reads that the voice speaks of God in the third person as far as 21:4: " + TT(R(21, 3, 12)) + ", " + TT(R(21, 3, 17)) + ", " + TT(R(21, 3, 29)) + ".",
   "Open points: finding " + FID["title7"] + " (the parent title's 'voice from the throne' against RP and the WEB at 21:3) and finding " + FID["person8"] + " (person labels at 21:5 and 21:6 under EXTRACTED). At 21:6 the witnesses differ in the self-naming verb ("
     + P("[[rp:Rev.21.6:3]] | [[sbl:Rev.21.6:3]]") + "); the row discloses it."]},
 {"target": TARGETS[2], "rows": RIDS, "follows_disposition": True, "evidence": [
   "Rule 10 and C6: %d RP quotations at verses where the witnesses differ fall on a sign or are not contiguous in SBLGNT (rev_lib skeletons; s03_analyze.py C, distinct row, verse and quotation); %d of them lack an SBLGNT disclosure at the verse. The %d runs cited to sbl: are exact substrings of Rev_sbl.txt with their signs (all byte-found: %s)." % (CO["duty"][0], CO["duty"][1], CO["sbl"][0], CO["sbl"][1]),
   "Each of the 8 rows lists its SBLGNT sign verses and its difference verses exactly as pmarks_Rev.json gives them (s03_analyze.py E). The two sign verses of the part where the wording does not differ, 20:6 and 20:14, are said to be UNAVAILABLE as to content.",
   "Of the readings the target names, 21:3 lies in this part. W9-007 quotes Rev_rp.txt Rev.21.3 and discloses SBLGNT there: %d of the %d sign-bearing words of Rev_sbl.txt Rev.21.3 stand in the row (%s). Rev_web_clean.txt Rev.21.3 has 'out of heaven', with RP." % (len(q213), len(s213), vlist(q213)),
   "No row names the Nestle-Aland text, NA28, the Textus Receptus, the Majority text or a manuscript (s04_supp.py section 7 and s05_build.py final: 0 hits). What is disclosed is SBLGNT's wording, as the disposition says.",
   "One caveat, finding " + FID["title7"] + ": the parent title of W9-007 and W9-008 says 'the voice from the throne', which is SBLGNT's wording at 21:3 and not RP's or the WEB's."]},
]

# ---- tool runs
def jload(name):
    with open(WORK + "\\" + name, encoding="utf-8") as fh: t = fh.read()
    try: return json.loads(t[t.find("{"):t.rfind("}") + 1])
    except Exception: return {"_unparsed": t[:160]}
def fk(o, key):
    if isinstance(o, dict):
        if key in o: return o[key]
        for v in o.values():
            x = fk(v, key)
            if x is not None: return x
    elif isinstance(o, list):
        for v in o:
            x = fk(v, key)
            if x is not None: return x
    return None
def summ(name, keys):
    o = jload(name); out = []
    for k in keys:
        v = fk(o, k)
        if v is not None: out.append("%s=%s" % (k, len(v) if isinstance(v, list) and len(v) > 3 else json.dumps(v, ensure_ascii=False)))
    return "; ".join(out) if out else json.dumps(o, ensure_ascii=False)[:200]
def rcf(n):
    with open(WORK + "\\rc_%s.txt" % n, encoding="utf-8") as fh: return int(fh.read().strip())
KS = {"suite": ("hard_status", "nfd_hard_e01", "triage_flags", "dead_members", "per_check"), "tiling": ("status", "verdict", "expected", "covered", "expected_verses", "covered_verses", "decisions", "problems"),
      "citation": ("status", "rows", "problems", "prose_pair_problem_count", "nfd_degraded_count"), "marks": ("status", "rows_checked", "rows_citing_marks", "flag_count", "warn_count"),
      "part": ("verdict", "tiling", "check_tiling", "rows", "covered_verses", "problems", "warnings")}
TOOL = {"suite": ("Rev/tools/run_validator_suite.py", "%s"), "tiling": ("Rev/tools/check_tiling.py", "%s --range Rev.19.11-Rev.21.8"), "citation": ("Rev/tools/citation_sweep.py", "%s"),
        "marks": ("Rev/tools/check_marks.py", "%s"), "part": ("Rev/writer_lanes/_validate_writer_part_rev.py", "%s --part W9")}
vcount = {v: sum(1 for c in C if c["rec"]["verdict"] == v) for v in ("HOLDS", "CONFLICTS", "UNAVAILABLE")}
tool_runs = [
 {"tool": "sha256sum", "args": "BRIEF_L2_W9.md; REVIEWER_CONTINUATION_CONTRACT.v1.md", "rc": 0, "result": "both digests equal the ones given (the brief's in the launch message, the contract's in the brief)"},
 {"tool": "work/s01_setup.py", "args": "(none)", "rc": 0, "result": "%d of %d pinned digests match; %d rows with 23 fields each; private copy work/W9_rows.jsonl %d bytes, sha256 %s, CR bytes %d" % (sum(1 for p in pins if p["match"]), len(pins), len(rows), len(RAW), ROWS_SHA, RAW.count(b"\r"))},
 {"tool": "work/s02_explore.py", "args": "(none)", "rc": 0, "result": "read pmarks, departures, device inventory, plan and strategy for 19:10-21:9 and the extract's structure; wrote work/witness_lines.txt"},
 {"tool": "work/s03_analyze.py", "args": "(none)", "rc": 0, "result": "B: %d Greek runs, %d byte-found at the cited verse, %d failures, %d unbound; C: %d rule-10 cases, %d without a disclosure; D: 8 spans inside their parents, 0 bad ref tokens; E: 0 mark problems in 8 rows; F: %d False among device claims; J4: %d twin pairs differing in case, gender, number or person"
     % (BH[0], BH[1], BH[2], BH[3], CO["duty"][0], CO["duty"][1], f_false, J4)},
]
for k in ("suite", "tiling", "citation", "marks", "part"):
    tool_runs.append({"tool": TOOL[k][0], "args": TOOL[k][1] % "work/W9_rows.jsonl", "rc": 0, "result": summ("tool_%s.txt" % k, KS[k])})
tool_runs += [
 {"tool": "work/s04_supp.py", "args": "(none)", "rc": 0, "result": "lemma keys, token lists and a part-of-speech census from the extract; sweeps for event-order and cross-tradition words (0 cross-tradition hits); 8 verses open with the seeing formula in each witness; WEB 21:3 has 'out of heaven' and no 'throne'"},
 {"tool": "work/s05b_probe.py", "args": "(none)", "rc": 0, "result": "suite flags read: web_quotes %d (a6 %d, e15b %d), universals %d, register %d; decode census of identical-form twins: 0 conflicting case, gender or number values"
     % (rep["web_quotes"]["flag_count"], len(a6), len(e15), rep["universals"]["flag_count"], rep["register"]["flag_count"])},
 {"tool": "work/s05_build.py", "args": "corr", "rc": 0, "result": "%d claims re-checked against the extract: %d HOLDS, %d CONFLICTS, %d UNAVAILABLE; %d exact corrections applied to the private copy work/W9_rows_corrected.jsonl, each old text found exactly once"
     % (len(C), vcount["HOLDS"], vcount["CONFLICTS"], vcount["UNAVAILABLE"], sum(1 for f in findings if f["exact_correction"]))},
]
for k in ("suite", "tiling", "citation", "marks", "part"):
    tool_runs.append({"tool": TOOL[k][0], "args": TOOL[k][1] % "work/W9_rows_corrected.jsonl", "rc": rcf(k), "result": "on the corrected private copy: " + summ("toolc_%s.txt" % k, KS[k])})
tool_runs.append({"tool": "work/s05_build.py", "args": "final", "rc": 0, "result": "built the checks, end_review and target answers, saved work/items.jsonl and work/cursor.json, wrote this deliverable and collated its Greek (greek_collation). Run twice: the output of the first run showed that one evidence sentence had counted a non-claim line of the s03 output as a False device claim; the count was corrected and the script run again. rc 0 as observed when the first run returned"})

# ---- deliverable
bt = {k: sum(1 for f in findings if f["tier"] == k) for k in ("byte", "row", "tier", "wording")}
unresolved = [
 {"what": "The writer's script measure_w9.py is not pinned to this lane. The rows' MEASURED stem claims were re-checked through the extract's lemma rows (lexeme keys), a different instrument from a sweep of stem bytes.",
  "why_it_matters": "HOLDS on a stem claim means the lexeme's verses match what the row says, not that the writer's script output was reproduced."},
 {"what": "19:9, 19:10 and 21:9 lie outside the part's word-study extract. Two claims of W9-008 are UNAVAILABLE in the layer, and the seam facts at 19:10/19:11 and 21:8/21:9 rest on witness bytes and my own reading (INFERRED).",
  "why_it_matters": "The outer edges of the part have no layer support; the lanes for W8 and W10 hold the other side of each edge."},
 {"what": "end_review lists %d twin pairs in %d entries: %d where the two schemes give an identical form a different part-of-speech class and %d where only one edition states case, gender or number. No identical-form pair conflicts in case, gender, number or person (s03_analyze.py J4: %d); unit_02_parse_disagreements.json was not read by this lane."
     % (ntok, len(end_review), kinds.get("pos", 0), kinds.get("one", 0), J4),
  "why_it_matters": "Whether class differences between the two parsing schemes are parse disagreements is not for this lane to decide; they are listed whole so that the end review can drop them as a class."},
 {"what": "Suite triage flags on the rows as landed: web_quotes %d (a6 on the two copied disclosure lines; e15b on three Greek signals of W9-008 device_notes that stand inside curly double quotes), universals %d (the WEB word 'each' inside a copied line), register %d (file and tool names)."
     % (rep["web_quotes"]["flag_count"], rep["universals"]["flag_count"], rep["register"]["flag_count"]),
  "why_it_matters": "The a6 flags are carried as evidence in findings %s and %s. The e15b delimiter and the register flags are not filed: this lane's binding sections state no rule on them, the bytes collate, and another lens may own them." % (FID["dep6"], FID["dep8"])},
 {"what": "The 7 exact corrections were tested on a private copy with all five pinned tools: each returned rc 0 and GREEN, and the suite's triage flags rose from %s to %s because the added sentences name a file." % (fk(jload("tool_suite.txt"), "triage_flags"), fk(jload("toolc_suite.txt"), "triage_flags")),
  "why_it_matters": "The corrections install the facts; the BOSS may prefer other wording, and a deterministic pass proves form, not judgment."},
 {"what": "The %d claims of step 8 were chosen by my reading of the rows. A sentence that states only a formula, a device pair or a mark was not treated as a grammar, lemma or meaning claim." % len(C),
  "why_it_matters": "A stricter reading of 'every claim' would add records; none of the sentences left out was seen to conflict with the layer, but they were not recorded one by one."},
 {"what": "SBLGNT-side Strong's links are INFERRED in the layer, and 6 SBLGNT tokens of the part are contested and held out of the counts. The comparison of stem verses between the witnesses in step 2 rests on those links.",
  "why_it_matters": "That comparison is a pointer only; it carries no meaning claim and no finding rests on it."},
 {"what": "Finding %s: whether the plan's title phrase was meant for the voice of 21:3 or for the seated one of 21:5 is not known to this lane." % FID["title7"],
  "why_it_matters": "If it was meant for 21:5, the title names a voice where the Greek has a speech formula and no voice word; if for 21:3, it follows SBLGNT against RP and the WEB. Either way the remedy belongs to the strategy."},
 {"what": "Findings %s and %s rest on reading the future forms of the beatitude in 20:6 as part of the tense evidence at 20:6/20:7. A reader may hold that 20:6 is not narration and that narration turns future only at 20:7." % (FID["close4"], FID["change5"]),
  "why_it_matters": "On that reading the rows' sentences stand as written; the findings are therefore CONCERN, and the corrections keep both readings open."},
]
D = {"attempt_id": "rev_review_l2_w9_a1", "execution_id": "rev_review_l2_w9_a1#e1", "book": "Rev", "lane": "L2", "part": "W9", "model_ordered": "Fable",
     "rows_file": {"path": "Rev/writer_landed/W9/W9_rows.jsonl", "sha256": ROWS_SHA}, "rows_reviewed": RIDS, "findings": findings, "rows_checked": rows_checked, "target_answers": target_answers,
     "tool_runs": tool_runs, "greek_collation": None, "end_review": end_review,
     "summary": {"defects": sum(1 for f in findings if f["kind"] == "DEFECT"), "concerns": sum(1 for f in findings if f["kind"] == "CONCERN"), "by_tier": bt},
     "unresolved_uncertainty": unresolved,
     "e19_selfreport": "This lane ran no listing and no glob, and no existence check or recursive search. Every file was opened by an exact path named in the brief or created by this lane under its OUT directory. All of this lane's own writes lie inside OUT; the pinned tools were run on inputs inside OUT and never with --write. Three command outputs were saved by the harness to its own tool-results folder; none was opened.",
     "limit": "one lens; candidate-only, non-authorizing research review"}
assert ROWS_SHA.startswith("f4613567") and ROWS_SHA.endswith("34c3")
for f in findings:
    assert (f["exact_correction"] is None) == ("no_correction_reason" in f) and f["field"] in rows[0] and f["evidence"], f["id"]
    if f["exact_correction"]: assert f["exact_correction"]["field"] == f["field"]
assert [f["id"] for f in findings] == ["L2-W9-%03d" % (i + 1) for i in range(len(findings))]
fids = set(F); assert all(c["rec"]["finding_id"] in fids or c["rec"]["finding_id"] is None for c in C)

# ---- Greek collation of the finished deliverable
GLc = "Ͱ-Ͽἀ-῿"; SIGc = "⸀-⸅"
WORD = "[%s]*[%s][%s̀-ͯ’ʼ]*[%s]*" % (SIGc, GLc, GLc, SIGc)
RUN = re.compile("%s(?:[ ,.;·]+%s)*" % (WORD, WORD))
IDC = re.compile(r"^\s*\((rp|sbl):Rev\.(\d+)\.(\d+):(\d+)[,)]")
CITE = re.compile(r"^\s*[”\"]?\s*\((rp|sbl|web):Rev\.(\d+)\.(\d+)\)")
HEAD = re.compile(r"^(rp|sbl|web):Rev\.(\d+)\.(\d+)(?:-Rev\.(\d+)\.(\d+))?\s+\[")
MENT = re.compile(r"Rev_(rp|sbl)\.txt Rev\.(\d+)\.(\d+)")
def check_string(s, ctx):
    out = []; head = HEAD.match(s); ments = [(m.start(), m.group(1), int(m.group(2)), int(m.group(3))) for m in MENT.finditer(s)]
    for m in RUN.finditer(s):
        run = m.group(0); after = s[m.end():]; mi = IDC.match(after); mc = CITE.match(after); prev = [x for x in ments if x[0] < m.start()]
        if mi:
            wit, c, v, i = mi.group(1), int(mi.group(2)), int(mi.group(3)), int(mi.group(4)); tok = byid.get("%s:Rev.%d.%d:%d" % (wit, c, v, i))
            ok = run in W[wit].get((c, v), "") and tok is not None and tok["token"].strip(PUNC) == run.strip(PUNC); mode = "word-row id"
        elif mc and mc.group(1) in ("rp", "sbl"):
            ok = run in W[mc.group(1)].get((int(mc.group(2)), int(mc.group(3))), ""); mode = "cite"
        elif head and head.group(1) in ("rp", "sbl"):
            a = (int(head.group(2)), int(head.group(3))); b = (int(head.group(4)), int(head.group(5))) if head.group(4) else a
            ok = any(run in W[head.group(1)].get(cv, "") for cv in ORDER[POS[a]:POS[b] + 1]); mode = "refs head"
        elif prev:
            p, wit, c, v = prev[-1]; ok = run in W[wit].get((c, v), ""); mode = "file mention"
        elif ctx and (ctx[0], ctx[1], run) in RJ:
            x = RJ[(ctx[0], ctx[1], run)][0]; ok = any(run in W[x["wit"]].get(tuple(int(k) for k in vv.split(":")), "") for vv in x["verses"]); mode = "row run record"
        else:
            ok = False; mode = "UNBOUND"
        out.append((run, mode, ok))
    return out
def walk(o, rid=None, field=None):
    if isinstance(o, str): yield o, ((rid, field) if rid and field else None)
    elif isinstance(o, list):
        for x in o: yield from walk(x, rid, field)
    elif isinstance(o, dict):
        rid2 = o["row_id"] if isinstance(o.get("row_id"), str) else rid; field2 = field
        if isinstance(o.get("claim"), dict): field2 = o["claim"].get("field")
        elif isinstance(o.get("field"), str) and "kind" in o: field2 = o["field"]
        for k, v in o.items(): yield from walk(v, rid2, field2)
def collate_all(obj):
    n = 0; modes = {}; fails = []
    for s, ctx in walk(obj):
        for run, mode, ok in check_string(s, ctx):
            n += 1; modes[mode] = modes.get(mode, 0) + 1
            if not ok: fails.append((mode, run, s[:70]))
    return n, modes, fails
n, modes, fails = collate_all(D)
print("GREEK COLLATION: runs %d modes %s fails %d" % (n, modes, len(fails)))
for x in fails[:12]: print("   FAIL", x)
assert not fails, "collation failures"
D["greek_collation"] = {"strings_checked": n, "all_found": True,
    "method": "work/s05_build.py final (with work/s06_final.py): every Greek-script run in every string of this deliverable was bound to the citation that goes with it and tested as an exact substring of that verse line of Rev_rp.txt or Rev_sbl.txt as loaded by rev_lib.load_witnesses(). Bindings: "
              + "; ".join("%s %d" % (k, v) for k, v in sorted(modes.items())) + ". A run followed by a word-row id was also tested equal to that row's token. 'file mention' is the nearest preceding 'Rev_rp.txt Rev.C.V' or 'Rev_sbl.txt Rev.C.V'; 'row run record' is a run of a quoted refs entry, bound through work/runs.json to the verse of its entry head. Failures: 0."}
assert not RUN.search(json.dumps(D["greek_collation"], ensure_ascii=False))
blob = (json.dumps(D, ensure_ascii=False, indent=1) + "\n").encode("utf-8")
assert b"\r" not in blob
with open(OUT + "\\lens_L2_W9.json", "wb") as fh: fh.write(blob)
with open(OUT + "\\lens_L2_W9.json", "rb") as fh: back = fh.read()
D2 = json.loads(back.decode("utf-8")); n2, modes2, fails2 = collate_all(D2)
assert back == blob and n2 == n and not fails2 and D2["summary"] == {"defects": sum(1 for f in D2["findings"] if f["kind"] == "DEFECT"), "concerns": sum(1 for f in D2["findings"] if f["kind"] == "CONCERN"), "by_tier": bt}
assert all(len(x["checks"]) == 8 for x in D2["rows_checked"]) and len(D2["rows_checked"]) == 8 and len(D2["target_answers"]) == 3
print("DELIVERABLE bytes %d CR %d sha256 %s" % (len(back), back.count(b"\r"), hashlib.sha256(back).hexdigest()))
print("summary", D["summary"], "| findings", [(f["id"], f["row_id"], f["kind"], f["tier"]) for f in findings])
print("layer_recheck per row", {x["row_id"]: len(x["layer_recheck"]) for x in rows_checked}, "| end_review", len(end_review))
for tr in tool_runs: print("  TOOL %s | %s | rc %s | %s" % (tr["tool"], tr["args"], tr["rc"], tr["result"][:230]))
for x in rows_checked:
    print("  S4 %s: %s" % (x["row_id"], x["checks"][3]["result"][:330]))
for x in rows_checked[:2] + rows_checked[7:]:
    for i in (1, 4, 6): print("  S%d %s: %s" % (i + 1, x["row_id"], x["checks"][i]["result"][:420]))
print("  ER0:", end_review[0]["what"][:300] if end_review else None)
