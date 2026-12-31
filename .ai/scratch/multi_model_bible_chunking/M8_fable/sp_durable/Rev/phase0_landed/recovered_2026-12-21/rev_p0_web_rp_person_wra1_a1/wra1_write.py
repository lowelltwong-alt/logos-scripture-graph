# Writes wr_check_wra1.json (LF). Every Greek and WEB string is sliced by code from the mirrored witnesses.
import json, hashlib, re, sys
import wra1_signal as S
key = lambda r: tuple(map(int, r.split(".")))
ALLEN = set().union(*S.EN.values()); ALLGP = set().union(*S.GP.values())
def sl(r, sp, a=None, b=None):
    c, v = key(r); t = S.W[sp][(c, v)].split()
    if sp == "web": t = S.rev_lib.norm_english(S.W[sp][(c, v)]).split()
    if a is None and len(t) > 22:
        if sp == "web": idx = [i for i, w in enumerate(t) if re.sub(r"[^a-z']", "", w.lower()) in ALLEN]
        else:
            g = S.gsig(S.W[sp][(c, v)]); mark = set(x for d in (g["vfirm"], g["vamb"]) for l in d.values() for x in l)
            idx = [i for i, w in enumerate(t) if S.gkey(w) in ALLGP or w in mark]
        text = S.window(t, idx, 3) if idx else " ".join(t[:12])
        return {"witness": sp, "ref": "Rev." + r, "slice": text[:330], "how": "signal words with 3 words of context, by code"}
    return {"witness": sp, "ref": "Rev." + r, "slice": " ".join(t[slice(a, b)]), "how": "words [%s:%s] of %d, by code" % (a, b, len(t))}
OV = {"8.7": {"web": (4, 20), "rp": (4, 17), "sbl": (4, 17)}, "6.14": {"web": (11, 22), "rp": (-9, None), "sbl": (-9, None)},
      "13.14": {"web": (0, 8), "rp": (0, 6), "sbl": (0, 6)}, "20.13": {"web": (-13, None), "rp": (-7, None), "sbl": (-7, None)},
      "11.12": {"web": (0, 8), "rp": (0, 9), "sbl": (0, 9)}, "21.5": {"web": (0, 22), "rp": (0, 16), "sbl": (0, 14)}}
def ev(r, extra=()):
    e = [sl(r, sp, *OV.get(r, {}).get(sp, (None, None))) for sp in ("web", "rp", "sbl")]
    return e + list(extra)
LANDED = {"2.24": "false_positive", "2.27": "translation_choice", "5.10": "translation_choice", "6.14": "translation_choice",
          "7.2": "false_positive", "8.7": "translation_choice", "12.8": "follows_other_greek", "13.14": "false_positive",
          "16.4": "translation_choice", "17.6": "false_positive", "17.9": "false_positive", "21.7": "translation_choice",
          "21.26": "false_positive"}
MINE = {"2.24": ("false_positive", "WEB repeats its first-person clause of saying; RP and SBLGNT have it once. Person and number agree."),
 "2.27": ("translation_choice", "Both Greek witnesses have a neuter plural subject with a singular passive verb; WEB makes the ruler the agent and adds a plural object pronoun. The first-person clause WEB and RP print here stands in SBLGNT 2:28 (verse division)."),
 "5.10": ("translation_choice", "WEB first person plural object and subject; RP and SBLGNT third person plural pronoun and verb ending. By the two-witness definition only; a third Greek text is not staged."),
 "6.14": ("translation_choice", "RP and SBLGNT plural possessive pronoun and plural verb; WEB singular possessive and singular verb."),
 "7.2": ("false_positive", "The Greek plural pronoun is resumptive after the relative; WEB keeps the plural referent."),
 "8.7": ("translation_choice", "Both Greek witnesses have a singular passive verb after a compound subject; WEB has a plural subject pronoun and verb."),
 "12.8": ("follows_other_greek", "RP singular pronoun, SBLGNT plural pronoun, WEB plural: the pronoun follows SBLGNT. The verb is singular in both Greek witnesses and plural in WEB."),
 "13.14": ("false_positive", "WEB first-person possessive matches RP's possessive form (SBLGNT lacks it); WEB's plural subject renders an infinitive's implied plural subject."),
 "16.4": ("translation_choice", "Both Greek witnesses have a singular verb of becoming; WEB a plural subject pronoun and verb."),
 "17.6": ("false_positive", "WEB renders a participle with a finite first-person clause; person and number agree."),
 "17.9": ("false_positive", "The Greek plural pronoun is resumptive after the relative adverb; WEB's relative clause keeps the plural referent."),
 "21.7": ("translation_choice", "Both Greek witnesses have a third singular future verb with the victor as subject; WEB a first singular subject with a third singular object. A real person departure; a third Greek text is not staged."),
 "21.26": ("translation_choice", "WEB ends with a plural purpose clause that neither Greek witness prints. I classed it a departure of rendering before reading WR; WR's false_positive (a wording plus, person and number of the shared clause agree) is consistent with its 2:24 class. Not settled by the witnesses: a judgement for the BOSS.")}
cands = []
for r, lc in LANDED.items():
    mc, why = MINE[r]
    extra = [sl("2.28", "sbl", 0, 7)] if r == "2.27" else []
    cands.append({"ref": "Rev." + r, "landed_class": lc, "my_class": mc, "agree": lc == mc, "my_reading": why, "evidence": ev(r, extra)})
s1 = json.load(open("wra1_signals.json", encoding="utf-8")); s2 = json.load(open("wra1_stage2.json", encoding="utf-8"))
myr = sorted(set(s1["raised_firm"]) | set(r for r, d in s2.items() if d["rp"]), key=key)
landed = set(LANDED)
DISP = {"2.9": "my false positive: WEB repeats the second-person possessive over a list RP governs with one pronoun",
 "2.13": "observation, not a person change: WEB has a first-person possessive at the last title that RP lacks and SBLGNT prints",
 "2.20": "my false positive: my first-person list lacked the accusative plural possessive form RP has here",
 "3.8": "my false positive: resumptive pronoun after a relative", "3.18": "my false positive: WEB reflexive renders a middle verb",
 "6.9": "my false positive: ambiguous 3pl ending held", "6.10": "my false positive: 3pl aorist ending outside my firm list",
 "9.9": "my false positive: ambiguous 3pl ending", "9.11": "my false positive: RP plural participle, SBLGNT 3pl verb; WEB plural",
 "16.10": "my false positive: 3pl ending outside my firm list", "16.21": "my false positive: RP's singular pronoun is rendered by a WEB demonstrative",
 "17.16": "my false positive: my rules have no 2sg aorist ending; the 2sg verb of seeing is in RP and SBLGNT",
 "17.18": "my false positive: same 2sg verb of seeing", "18.18": "my false positive: ambiguous 3pl ending",
 "20.13": "MISS: number departure of the same kind as landed 6:14", "21.5": "observation, not a person change: RP's first-person dative after the verb of saying is absent from WEB and from SBLGNT"}
doc = {
 "attempt_id": "rev_p0_web_rp_person_wra1_a1", "execution_id": "rev_p0_web_rp_person_wra1_a1#e1", "lane": "WRA1 (blind Fable CHECKER, OW-42)",
 "verdict": "not_fit",
 "verdict_basis": "One DEFECT stands (D1: Rev.20.13, a number departure of the landed 6:14 kind that the sweep did not raise). All 19 pinned digests matched; the re-run is byte-identical; 12 of 13 classes agree and the 13th is a judgement, not a defect.",
 "rerun": {"command": "PYTHONUTF8=1 python -B SP\\Rev\\phase0_landed\\WR\\_build_web_rp_person_rev.py --root SP\\Rev --out OUT\\rerun\\rev_web_rp_person.json",
           "sha256": hashlib.sha256(open("rerun/rev_web_rp_person.json", "rb").read()).hexdigest(), "matches_landed": None,
           "selftest": {"command": "... --root SP\\Rev --selftest --selftest-out OUT\\rerun\\selftest.json", "result": "GREEN 32/32",
                        "selftest_out_sha256": hashlib.sha256(open("rerun/selftest.json", "rb").read()).hexdigest(),
                        "identical_to_landed_selftest_result": None,
                        "case_review": ["Cases 1-3 (5:10 raised with SBLGNT agreeing with RP; 22:16 not raised; standing clause raised, SBLGNT against RP, WEB with RP) test what they claim; I confirmed each from my own slices.",
                                        "Cases 4-26, 28-29: each shows one witness token reaching the named ambiguity rule and adding nothing to the definite (MIN) count. They test the hold mechanism, on one token each; several fixtures are non-verbs, which is what an ending rule must hold.",
                                        "Case 27 (GR-AMB-THI-IMPV) is vacuous: no witness token reaches the rule, and it is counted as a pass. 31 cases carry a test; WR's final message says so.",
                                        "Case 18 holds an augmented first singular aorist of hearing as ambiguous with a participle ending. That hold is why 11:12 is absent from WR's RP/SBLGNT list.",
                                        "No case covers a verse where WEB has a plural pronoun elsewhere and a singular for a Greek plural (the D1 pattern)."]},
           "builder_runs_used": 2},
 "my_rules": {
   "written_before_reading": "wra1_signal.py and wra1_rules2.py were written before I read the builder's rules, the landed classes or evidence. The builder's stdout at the re-run printed the 13 raised references and trigger ids before my rules ran; I had seen those.",
   "english": "Lower-cased WEB words after rev_lib.norm_english. 1sg i/me/my/mine/myself; 1pl we/us/our/ours/ourselves; 2 you/your/yours (number HELD: English 'you' never decides singular or plural); yourself 2sg, yourselves 2pl; 3sg he/him/his/she/her/hers/it/its and the -self forms; 3pl they/them/their/theirs/themselves.",
   "greek_pronouns": "On rev_lib's skeleton, lower-cased, final sigma folded: first, second and third person personal pronouns, the reflexives, and first-person possessive forms. The feminine form that is also a demonstrative is counted but never raises alone. Plural reflexives count as 3pl only.",
   "greek_verbs": "Endings on the skeleton. FIRM: 1sg -mai/-omen/-amen, -mi, the verbs 'I am' and 'I know', and -o when the stem has no nominal sibling in either witness and no article or preposition precedes; 1pl -men/-metha; 2pl -sthe and long -te; 3pl -ousi(n), -osi(n), -ontai, -ontai (long), -onto, -esan, -asi(n), -kan. AMBIGUOUS (held, never raises): past forms in -sa/-xa/-psa/-ka/-on/-en/-a, 2sg endings shared with nominals and imperatives, 3pl -san/-an/-on/-en on an augmented word.",
   "raise_rules": {"A1": "WEB shows a person (1sg, 1pl, 2) and RP has no pronoun and no verb ending of it: FIRM if not even an ambiguous ending, HELD otherwise", "A2": "RP has a 1sg, 1pl or 2nd-person pronoun and WEB has none of that person",
                   "B": "WEB has a 3pl pronoun and RP has no plural pronoun, 3pl verb or plural article or demonstrative", "D1": "RP has a 3pl pronoun, WEB no 3pl pronoun and no plural demonstrative or relative", "D2": "RP has a 3sg pronoun, WEB none",
                   "E/E2/F": "count swap: plural pronouns and singular oblique pronouns differ between WEB and RP in opposite directions", "C": "oblique pronoun counts differ for 1sg or 1pl, or WEB has more second-person possessives than RP has genitives",
                   "G": "WEB 'they' with no RP 3pl verb and no nominative plural marker", "R": "refinement of the 1sg hold: an augmented sigmatic or kappa aorist is firm 1sg; an augmented form in -on/-en/-a is compatible; anything else stays held"},
   "known_gaps_in_my_rules": ["my 1sg list lacked the accusative plural possessive (cost: false positives at 2:20 and 13:14)", "no 2sg aorist ending and no long 3pl middle imperfect ending (cost: false positives)", "verse-level presence and counts, no word alignment: my rules did not raise 21:7, a real departure WR's rule caught", "speaker changes and noun number are outside my measure"]},
 "my_raised": {"count": len(myr), "refs": ["Rev." + r for r in myr], "also_landed": ["Rev." + r for r in myr if r in landed],
               "landed_not_raised_by_mine": ["Rev." + r for r in sorted(landed - set(myr), key=key)],
               "mine_not_landed": [{"ref": "Rev." + r, "tags": s1["raised_firm"].get(r, []) + s2[r]["rp"], "disposition": DISP[r]} for r in myr if r not in landed],
               "held_only_stage1": len(s1["held_only"]), "held_note": "71 verses held at stage one (59 on the 1sg hold, 12 on second person, 1 on 3pl); after refinement R, 22 are firm, 33 compatible, 4 held. I read the 4 and the 12 second-person holds by their tokens: each has a first singular present verb, a relative before the verb of seeing, or a 2sg verb or imperative in RP. No departure."},
 "candidates": cands,
 "misses": [{"ref": "Rev.20.13", "evidence": ev("20.13"),
             "reading": "RP and SBLGNT end the verse with a plural possessive pronoun after the distributive; WEB has a singular possessive. Both Greek witnesses agree, so the class is translation_choice, as WR classed the same pattern at 6:14. WEB 20:13 carries an [fn] marker; its text is not staged.",
             "rule_that_should_have_caught_it": "T3b. As the builder states it (line 226), T3b fires only when the Greek shows a definite 3pl pronoun and WEB shows no 3pl pronoun at all. WEB 20:13 has two other 3pl pronouns, so presence masks the singular. WR's own per-verse record shows web 3sg 1, 3pl 2 against rp 3pl [3,4].",
             "my_rule": "F (count swap). Over the whole book F raises exactly three verses: 6:14, 12:8 and 20:13."}],
 "standing_clause_and_11_12": {
   "standing_clause": {"agree_with_WR": True, "evidence": [sl("13.1", "web", 0, 9), sl("13.1", "rp", 0, 7), sl("12.18", "sbl", 0, 7), sl("13.1", "sbl", 0, 3)],
                       "reading": "RP's head has a first singular passive aorist; SBLGNT 12:18 the same verb in the third singular, with a sign on it; WEB's first sentence is first person and follows RP. One word differs on the skeleton. WR's zone case is correct."},
   "11.12": {"evidence": ev("11.12"), "reading": "RP has a first singular verb of hearing, SBLGNT the third plural (a sign stands on it); WEB is first person and follows RP. Not a WEB departure from RP, so correctly not a candidate. It is a real RP/SBLGNT person difference, and it is absent from WR's rp_sbl_person_differences (32 verses), as WR reports: WR holds both endings as ambiguous and lists definite signals only.",
             "my_measure": "My RP/SBLGNT comparison lists 11:12. Comparing per-class counts, 10 further verses differ in my signals and are not in WR's list: 3:9, 8:9, 9:11, 14:4, 15:6, 17:9, 17:10, 18:4, 18:14, 19:3. I read two: 3:9 (SBLGNT adds an emphatic 1sg pronoun; no person change) and 18:4 (RP 2sg imperative, SBLGNT 2pl; a second-person NUMBER difference WEB cannot show). The other eight are unread; most are 3pl verb-ending counts, which WR's list excludes by rule."}},
 "report_claims": [
  {"claim": "inputs_verified all_match", "checked_by": "sha256 of the 19 inputs pinned to me, which include WR's 14", "agree": True},
  {"claim": "builder_sha256 18ff9ad0...", "checked_by": "sha256sum", "agree": True},
  {"claim": "output_sha256_json 9339aa12...", "checked_by": "sha256sum of the landed file and of my re-run on --root SP\\Rev", "agree": True},
  {"claim": "selftest GREEN 32/32", "checked_by": "my run; selftest.json byte-identical to the landed _selftest_result.json", "agree": True, "note": "one case is vacuous (27)"},
  {"claim": "rerun_identical", "checked_by": "my run reproduces the same sha256 on the real inputs", "agree": True},
  {"claim": "counts: 404 verses, 13 candidates, by_class 6/1/6, by_trigger, sbl_agrees_with rp 12 partial 1, held_verses 133", "checked_by": "re-derived from the landed JSON by script; report counts equal the JSON's", "agree": True, "note": "133 is verses with any held entry; 131 of them are not raised"},
  {"claim": "recall sample: 49 not-raised verses, 2 per chapter plus the stretches, 12 stretches, no departure", "checked_by": "script: 49 distinct, none raised, every chapter has at least 2, every stretch has a sampled verse; my rules raise 3 of the 49 (2:13, 3:8, 3:18), read by slices", "agree": True, "note": "No departure in the sample. 2:13 was sampled and its extra WEB possessive (with SBLGNT, against RP) is not among WR's recorded observations, though the like case 3:3 is. The sample did not include 20:13."},
  {"claim": "standing clause raised; SBLGNT against RP; WEB follows RP", "checked_by": "my slices", "agree": True},
  {"claim": "11:12 missing from rp_sbl_person_differences because both endings are ambiguous", "checked_by": "landed per-verse record and my slices", "agree": True},
  {"claim": "5:10 translation_choice by the two-witness definition", "checked_by": "my slices", "agree": True},
  {"claim": "12:8 mixed; 21:7 a person departure both Greek witnesses oppose; 2:27, 6:14, 8:7, 16:4 agreement-driven", "checked_by": "my slices", "agree": True, "note": "20:13 belongs with 6:14 in that group"},
  {"claim": "2:27 note: WEB follows RP's verse division", "checked_by": "slices of RP 2:27, SBLGNT 2:27 and 2:28", "agree": True},
  {"claim": "model, tool_calls_used 38, e19_selfreport", "checked_by": "not reachable by measurement", "agree": None},
  {"claim": "output_sha256 = digest of final_message.md", "checked_by": "sha256sum of the pinned file", "agree": True}],
 "defects": [{"id": "D1", "finding": "Rev.20.13 is a WEB number departure from RP (and SBLGNT) that the sweep did not raise. It is the pattern WR raised and classed translation_choice at 6:14.",
              "evidence": ev("20.13"),
              "judgement": {"why_no_exact_correction": "The candidate list is built by rule and the classes are keyed by reference in the builder; adding a verse needs a rule change, a class entry and a re-run, which is the build lane's work.",
                            "options": ["(a) Widen T3b with a count test (Greek 3pl pronouns exceed WEB 3pl pronouns other than 'they' while WEB singular possessives or objects exceed Greek 3sg pronouns), re-run, and class 20:13 translation_choice. My rule F of this shape raises 6:14, 12:8 and 20:13 and nothing else.",
                                        "(b) Leave the builder, and carry 20:13 into the writer-brief list by hand as a known number departure, with the presence-only limit of T3b stated.",
                                        "(c) If the BOSS exempts agreement-driven number renderings from disclosure, as WR suggests for 2:27, 6:14, 8:7 and 16:4, 20:13 falls in the same group and only the list's completeness is at stake."]}}],
 "for_fable_end_review": [
  "21:26: I class it translation_choice, WR false_positive. Either way the writer list should carry it as a WEB wording plus against both Greek witnesses.",
  "2:13 and 21:5: a first-person pronoun present or absent where WEB sides with SBLGNT against RP (2:13 WEB has a possessive RP lacks; 21:5 WEB lacks RP's dative). No person changes, so by WR's treatment of 3:3 they are observations, not candidates. A writer quoting RP at either place meets a WEB wording difference.",
  "2:27/2:28: RP and WEB end 2:27 with the first-person clause that SBLGNT prints at the head of 2:28. The offset map declares two zones and this is not one of them; WR noted it in the 2:27 class note.",
  "18:4: RP has a 2sg imperative where SBLGNT has the 2pl; English cannot show it. 11:12 and 18:4 are both absent from WR's RP/SBLGNT list.",
  "WR's Greek verb endings are almost all held (the self-test shows even augmented aorists held), so the sweep's raises rest on pronouns. A departure carried by a verb ending alone would sit among the 133 held verses; WR read only those its recall sample drew.",
  "5:10, 21:7 and 21:26 look like renderings of a Greek text other than the two staged; that source is UNAVAILABLE here."],
 "what_i_could_not_verify": ["footnote texts (not staged)", "speaker changes", "noun number", "the 133 held verses one by one (I read my own 16 residual holds, not WR's)", "eight of the ten RP/SBLGNT count differences outside WR's list", "the builder's logic clause by clause (the other lane's method); I read only its stdout, its T3 rule lines by search and its outputs", "which model produced lane WR's work"],
 "e19_selfreport": "I ran no directory listing, no glob, no recursive search and no existence test, on SP, on OUT or anywhere else. Every path was opened by the exact path in the brief or one I wrote. Directories in OUT were created with mkdir -p only. Two tool results were saved by the harness to its own tool-results files, which I read by the exact paths it gave.",
 "tool_calls_used": int(sys.argv[1]),
 "limit": "Tier INFERRED throughout: surface forms only, no morphology staged. My rules are verse-level presence and count rules without word alignment; they are a second measure, not a complete one. I did not run git, write a receipt or touch a registry; I wrote only in OUT."}
landed_sha = "9339aa12c52b188b7aba4c5c338bb3bbd2188353d9dcc2da642ccd518f4dcfa1"
doc["rerun"]["matches_landed"] = doc["rerun"]["sha256"] == landed_sha
doc["rerun"]["selftest"]["identical_to_landed_selftest_result"] = doc["rerun"]["selftest"]["selftest_out_sha256"] == "513b43a9c238ff83da6c39c0c5a6e2822c560d858174229f285f1f9c1a6f6cad"
doc["agree_count"] = sum(1 for c in cands if c["agree"])
b = (json.dumps(doc, ensure_ascii=False, indent=1) + "\n").encode("utf-8")
open("wr_check_wra1.json", "wb").write(b)
h = hashlib.sha256(b).hexdigest()
json.dump({"schema": "m8_review_delta.v1", "reviewer_id": "WRA1", "execution_id": "rev_p0_web_rp_person_wra1_a1#e1", "accepted": False, "status": "ready_for_final_check",
           "previous": "delta_01_my_classes.json", "completed_units": ["rerun", "selftest", "independent signal", "13 classes", "misses", "zone", "11.12", "report claims"],
           "next_cursor": None, "pending_checks": []}, open("delta_02_final_pointer.json", "w", encoding="utf-8", newline="\n"))
fm = """# Lane WRA1 (rev_p0_web_rp_person_wra1_a1#e1): blind Fable check of lane WR by re-run and re-measurement - COMPLETE
Verdict: not_fit. One DEFECT stands (D1, a missed verse); everything else in lane WR's work held.
Inputs: 19/19 pinned digests MATCH; mirror copies byte-exact under OUT\\mirror\\M8.
Re-run on --root SP\\Rev: sha256 %s; matches the landed output: %s.
Self-test: GREEN 32/32, selftest.json byte-identical to the landed result. Case 27 is vacuous (no token reaches its rule); 31 cases carry a test.
DEFECT count: 1. Classes: I agree with %d of 13. The 13th is 21:26 (mine translation_choice, WR false_positive): a judgement for the BOSS, not a defect.
Departure the sweep did not raise: Rev.20.13 (RP and SBLGNT plural possessive, WEB singular; the pattern WR raised at 6:14). T3b is presence-only and the verse's other plural pronouns mask it.
Not misses, for the BOSS: 2:13 and 21:5 (a first-person pronoun where WEB sides with SBLGNT against RP; no person changes).
Standing clause: WR is right (RP 13:1 head first singular, SBLGNT 12:18 third singular, WEB follows RP).
11:12: RP first singular, SBLGNT third plural, WEB with RP; not a candidate, and absent from WR's RP/SBLGNT list as WR says. 18:4 (RP 2sg, SBLGNT 2pl imperative) is absent too.
Report claims: 13 of 14 checked agree; model, tool-call count and E-19 self-report are not reachable.
My rules raised 22 verses: 6 landed, 13 my own false positives, 1 miss, 2 observations. They did not raise 21:7, which WR's rule caught.
Builder runs used: 2 of 4. Tier INFERRED throughout (no morphology staged).
wr_check_wra1.json sha256: %s
E-19: I ran no listing and no glob, and no existence test. No git, no receipt, no registry write; writes only in OUT.
""" % (doc["rerun"]["sha256"], doc["rerun"]["matches_landed"], doc["agree_count"], h)
open("final_message.md", "wb").write(fm.encode("utf-8"))
print("agree", doc["agree_count"], "my_raised", len(myr), "match", doc["rerun"]["matches_landed"], doc["rerun"]["selftest"]["identical_to_landed_selftest_result"], "sha", h, "fm_lines", fm.count("\n"))
print("mine_not_landed", len(doc["my_raised"]["mine_not_landed"]), "also_landed", doc["my_raised"]["also_landed"])
print("CR in outputs:", b.count(b"\r"), fm.count("\r"))
print("20.13 ev:", json.dumps(doc["misses"][0]["evidence"], ensure_ascii=False)[:600])
