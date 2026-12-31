import hashlib, json, os, re, subprocess, sys, unicodedata
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
OUT = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_PB_W9"
WK = os.path.join(OUT, "work")
ROWS_SHA = "f4613567689e657cc1a5ee9c3217d92477e739366dc2c5fb57d14672ab6534c3"
def rd(rel): return open(os.path.join(SP, rel), encoding="utf-8").read()
def sha(b): return hashlib.sha256(b).hexdigest()
def load(rel):
    d = {}
    for L in rd(rel).split("\n"):
        if "\t" in L:
            a, b = L.split("\t", 1); d[a] = b
    return d
RP = load(r"Rev\Rev_rp.txt"); SB = load(r"Rev\Rev_sbl.txt")
RPALL = "\n".join(RP.values()); SBALL = "\n".join(SB.values())
WEBALL = rd(r"Rev\Rev_web_clean.txt")
def g(ref, i, j):
    s = " ".join(RP[ref].split(" ")[i:j]).rstrip(",.·;")
    assert s and s in RP[ref], (ref, i, j)
    return s
# ---- layer
LW = {}
with open(os.path.join(SP, r"Rev\review\extracts\W9_word_study.v1.jsonl"), encoding="utf-8") as f:
    for L in f:
        r = json.loads(L)
        if "witness" in r and "ref" in r: LW[r["id"]] = r
def pc(i): return LW[i]["parse_code"]["value"]
def tok(i): return LW[i]["token"].rstrip(",.·;")
ver = []
def V(claim, how, ok):
    ver.append({"claim": claim, "how": how, "result": "confirmed" if ok else "refuted"})
    if not ok: print("REFUTED:", claim)
LEGON = g("Rev.19.17", 11, 12); SKENE = g("Rev.21.3", 9, 16); G1 = g("Rev.20.6", 20, 21); G2 = g("Rev.20.6", 27, 29)
print("slices:", LEGON, "|", SKENE, "|", G1, "|", G2)
V("the four new Greek slices equal the layer tokens at rp:Rev.19.17:11, rp:Rev.21.3:9-15, rp:Rev.20.6:20 and rp:Rev.20.6:27-28", "s6_build.py g() on Rev_rp.txt against W9_word_study.v1.jsonl tokens",
  LEGON == tok("rp:Rev.19.17:11") and G1 == tok("rp:Rev.20.6:20") and G2.split(" ")[1] == tok("rp:Rev.20.6:28") and SKENE.split(" ")[1] == tok("rp:Rev.21.3:10") and SKENE.split(" ")[-1] == tok("rp:Rev.21.3:15"))
exp = {"rp:Rev.19.15:12": "V-AAS-3S", "sbl:Rev.19.15:11": "V- 3AAS-S--", "rp:Rev.19.11:21": "V-PAI-3S", "rp:Rev.19.11:23": "V-PAI-3S", "rp:Rev.19.15:17": "V-FAI-3S", "rp:Rev.19.15:24": "V-PAI-3S", "rp:Rev.19.16:1": "V-PAI-3S",
       "rp:Rev.19.19:1": "V-2AAI-1S", "rp:Rev.20.5:6": "V-AAI-3P", "rp:Rev.20.6:20": "V-FDI-3P", "rp:Rev.20.6:28": "V-FAI-3P", "sbl:Rev.20.6:20": "V- 3FMI-P--", "sbl:Rev.20.6:28": "V- 3FAI-P--", "rp:Rev.20.7:6": "V-FPI-3S",
       "rp:Rev.20.8:1": "V-FDI-3S", "rp:Rev.20.8:2": "V-AAN", "rp:Rev.20.8:17": "V-2AAN", "rp:Rev.20.4:50": "V-AAI-3P", "rp:Rev.20.4:52": "V-AAI-3P", "rp:Rev.21.5:10": "V-PAI-1S", "rp:Rev.21.5:12": "V-PAI-3S",
       "rp:Rev.21.6:3": "V-2RAI-1S", "sbl:Rev.21.6:3": "V- 3XAI-P--", "sbl:Rev.21.6:4": "RP ----NS--", "rp:Rev.21.6:17": "V-FAI-1S", "rp:Rev.21.7:2": "V-FAI-3S", "sbl:Rev.21.7:2": "V- 3FAI-S--", "rp:Rev.21.7:5": "V-FDI-1S",
       "rp:Rev.20.13:22": "V-API-3P", "rp:Rev.20.13:27": "P-GPM", "sbl:Rev.20.13:22": "V- 3API-P--", "sbl:Rev.20.13:27": "RP ----GPM-", "rp:Rev.19.17:2": "N-ASM", "rp:Rev.20.1:2": "N-ASM", "sbl:Rev.19.17:2": "A- ----ASM-",
       "rp:Rev.21.3:12": "N-GSM", "rp:Rev.21.3:17": "V-FAI-3S", "rp:Rev.21.3:6": "N-GSM", "sbl:Rev.21.3:6": "N- ----GSM-"}
bad = {k: pc(k) for k, v in exp.items() if pc(k) != v}
print("layer parse mismatches:", bad, "| 21.3:29", pc("rp:Rev.21.3:29"), tok("rp:Rev.21.3:29"))
V("the %d layer parse codes this ruling cites (word rows of Rev 19:11-21:7, both witnesses, each tier REPORTED in the extract) read as cited" % len(exp), "s6_build.py over W9_word_study.v1.jsonl parse_code.value", not bad)
tiers = {LW[k]["parse_code"]["tier"] for k in exp}
V("every cited parse code carries tier REPORTED in the extract", "s6_build.py parse_code.tier", tiers == {"REPORTED"})
# finite indicative verbs of 19:11-19:16 in RP
ind = [(k, pc(k)) for k in LW if k.startswith("rp:Rev.19.1") and int(k.split(".")[2].split(":")[0]) in range(11, 17) and re.match(r"V-\d?[A-Z]{2}I-", pc(k))]
print("RP indicatives 19:11-16:", [(k[3:], p, tok(k)) for k, p in ind])
tw = LW["rp:Rev.19.15:12"].get("twin"); print("twin sample:", json.dumps(tw, ensure_ascii=False)[:300])
# ---- strategy facts
sl = rd(r"Rev\book_strategy_Rev.md").split("\n")
n = 267
while n > 0 and sl[n].startswith("- "): n -= 1
print("strategy ctx:", [(i + 1, sl[i][:150]) for i in range(255, 267) if sl[i].strip() and not sl[i].startswith("- ")], [(i + 1, sl[i][:60]) for i in range(200, 267) if sl[i].startswith("#")])
print("line 268 has 21:5-21:8:", "21:5-21:8" in sl[267], "| line 46:", sl[45][:60], "...", sl[45][-110:])
V("book_strategy_Rev.md line 46 gives AUDITION as 'opens a row only with a new speaker or scene'", "s6_build.py substring test on line 46", "opens a row only with a new speaker or scene" in sl[45])
dep = {e["ref"]: e["disclosure_line"] for e in json.loads(rd(r"Rev\rev_web_departures.v1.json"))["departure_list"]}
pm = json.loads(rd(r"Rev\pmarks_Rev.json"))
V("pmarks_Rev.json rp_paragraph_starts holds 19:17 and 19:19 and 20:7 and not 20:1, 21:1 or 21:5", "s6_build.py on pmarks_Rev.json",
  all(("Rev.%s" % x) in json.dumps(pm["rp_paragraph_starts"]) for x in ("19.17\"", "19.19\"", "20.7\"")) and not any(("Rev.%s\"" % x) in json.dumps(pm["rp_paragraph_starts"]) for x in ("20.1", "21.1", "21.5")))
V("pmarks_Rev.json web_footnote_verses holds 20:13", "s6_build.py on pmarks_Rev.json", "Rev.20.13" in json.dumps(pm["web_footnote_verses"]))
V("the WEB words of the two departure lines stand in Rev_web_clean.txt", "s6_build.py substring test", "each one according to his works" in WEBALL and "I will give him these things" in WEBALL)
def strip(s): return "".join(c for c in unicodedata.normalize("NFD", s) if unicodedata.category(c) != "Mn").lower()
def stemv(stem, T):
    return [k[4:] for k in T if re.search(stem, strip(T[k])) and ((k.startswith("Rev.19.") and int(k.split(".")[2]) >= 11) or k.startswith("Rev.20.") or (k.startswith("Rev.21.") and int(k.split(".")[2]) <= 9))]
st = {s: (stemv(s, RP), stemv(s, SB)) for s in ("αγγελ", "αβυσσ", "συναγ|συνηγ|συναχθ", "ορνε", "σαρκ", "βασιλε", "απηλθ", "θρον")}
V("accent-stripped stems in 19:11-21:9: angel 19:17, 20:1, 21:9; abyss 20:1, 20:3; gather 19:17, 19:19, 20:8; bird 19:17, 19:21; flesh 19:18, 19:21; king 19:16, 19:18, 19:19, 20:4, 20:6; passed-away 21:1, 21:4 (RP and SBLGNT alike); throne 20:4, 20:11, 20:12, 21:5 in RP and also 21:3 in SBLGNT",
  "s6_build.py stemv() on Rev_rp.txt and Rev_sbl.txt (the same lists printed by s4_measure.py)",
  st["αγγελ"][0] == ["19.17", "20.1", "21.9"] == st["αγγελ"][1] and st["αβυσσ"][0] == ["20.1", "20.3"] and st["συναγ|συνηγ|συναχθ"][0] == ["19.17", "19.19", "20.8"] and st["ορνε"][0] == ["19.17", "19.21"] and st["σαρκ"][0] == ["19.18", "19.21"]
  and st["βασιλε"][0] == ["19.16", "19.18", "19.19", "20.4", "20.6"] and st["απηλθ"][0] == ["21.1", "21.4"] == st["απηλθ"][1] and st["θρον"][0] == ["20.4", "20.11", "20.12", "21.5"] and st["θρον"][1] == ["20.4", "20.11", "20.12", "21.3", "21.5"])
V("Rev_rp.txt 19:9 opens with the same formula and command to write as the second formula of 21:5", "s6_build.py: words 11-14 of RP 21:5 equal the first four words of RP 19:9, end punctuation apart", " ".join(RP["Rev.21.5"].split(" ")[11:15]).rstrip("·") == " ".join(RP["Rev.19.9"].split(" ")[0:4]).rstrip(","))
# ---- rows and corrections
raw = open(os.path.join(WK, "W9_rows.jsonl"), "rb").read()
assert sha(raw) == ROWS_SHA
lines = raw.decode("utf-8").split("\n")
rows = {}
for i, L in enumerate(lines):
    if L.strip():
        r = json.loads(L); rows[r["decision_id"]] = (i, r)
def cur(rid, field): return rows[rid][1][field]
def sl_(rid, field, a, b):
    s = cur(rid, field); i = s.index(a); j = s.index(b, i) + len(b); return s[i:j]
def lst(rid, idx, a, b):
    old = list(cur(rid, "boundary_evidence_refs")); assert old[idx].count(a) == 1
    new = list(old); new[idx] = old[idx].replace(a, b); return old, new
C = []
def add(rid, field, old, new, ff, reason): C.append({"n": len(C) + 1, "row_id": rid, "field": field, "old": old, "new": new, "from_findings": ff, "reason": reason})
add("W9-001", "boundary_rationale", "the verbs whose subject is the rider are present or future in form", "the indicative verbs whose subject is the rider are present or future in form", ["L1F-W9-001", "L2-W9-001", "L2O-W9-001"],
    "Rev 19:15 holds an aorist subjunctive with the rider as subject (rp:Rev.19.15:12, V-AAS-3S; twin sbl:Rev.19.15:11), so the unlimited sentence was false; limited to the indicatives it is true of all five (rp:Rev.19.11:21, 19.11:23, 19.15:17, 19.15:24, 19.16:1).")
add("W9-002", "boundary_rationale", "a VISION pair in rev_device_inventory.json (EXTRACTED). It is read as row-internal",
    "a VISION pair in rev_device_inventory.json (EXTRACTED). The seer's own verb of seeing there is a narrative verb in the first person, and it is the end signal of the speech begun in 19:17 with " + LEGON + " (rp:Rev.19.17) (INFERRED). It is read as row-internal", ["L1-W9-001", "L1F-W9-004"],
    "Strategy §8 rule 6 requires a speech's end signal to be named in the row where it stands; the speech of 19:17-19:18 ends where 19:19 opens with the first-person aorist of seeing (rp:Rev.19.19:1, V-2AAI-1S).")
add("W9-002", "boundary_rationale", "answer the summons", "repeat the stem of the summons", ["L1F-W9-002"],
    "The summons of 19:17 is spoken to the birds; the gathered ones of 19:19 are the beast, the kings and their armies. What is MEASURED is the recurrence of the gather stem (19:17, 19:19, 20:8), not an answer; the tier word now fits the claim.")
add("W9-002", "strongest_rejected_alternative", sl_("W9-002", "strongest_rejected_alternative", "Rejected because the summons of 19:17-19:18", "(INFERRED)."),
    "For this cut, the angel's speech ends at 19:18 and the seer's first-person verb of seeing follows at 19:19 (INFERRED). An RP pilcrow also stands at 19:19, recorded in pmarks_Rev.json rp_paragraph_starts (EXTRACTED). Rejected because the summons of 19:17-19:18 is spoken to the birds and is answered at 19:21, where the birds are filled, and the kings whose flesh the summons names in 19:18 stand in 19:19, so the cut would part a summons from its answer (INFERRED).",
    ["L1F-W9-004", "L1F-W9-002"], "The rival at 19:18/19:19 was credited with one of its four coinciding signals; the speech end, the first-person verb and the RP pilcrow are now weighed, and the rejection rests on what the bytes show (bird stem 19:17 and 19:21, flesh stem 19:18 and 19:21, king stem 19:18 and 19:19).")
add("W9-002", "device_notes", "The pilcrows inform and decide nothing (INFERRED).",
    "The RP pilcrow at 19:17 informs the onset and decides nothing (INFERRED). The RP pilcrow at 19:19 stands where the rejected two-row rival would cut, informs that rival and decides nothing (INFERRED).", ["L1F-W9-003"],
    "Strategy §8 rule 9 asks for a separate conclusion from each mark; the 19:19 pilcrow stands at the row's own rejected interior seam, a fact the joint sentence hid.")
add("W9-003", "boundary_rationale", "Against the rival, the participant of 20:1 is new to 19:11-19:21, and so is the abyss's key he holds (INFERRED).",
    "Against the rival, the participant of 20:1 is new to 19:11-19:21 by his descent and by the abyss's key he holds, and not by his noun, for an angel also stands at 19:17 after the same formula (INFERRED). The noun has no article at 20:1 or at 19:17, a reading of the bytes (INFERRED). The abyss stem stands in 20:1 and 20:3, measured by s4_measure.py of the PB ruling lane (MEASURED). It stands in no verse of 19:11-19:21, measured by s4_measure.py of the PB ruling lane (MEASURED).",
    ["L1-W9-002", "L1F-W9-005"], "The one stated ground against the recorded rival at a C-graded seam passed over the angel of 19:17; the ground is now what the bytes carry (angel stem 19:17 and 20:1; abyss stem 20:1 and 20:3 only).")
o, nw = lst("W9-003", 6, "the parent whose participants the recorded rival carries on", "the verses of the parent before the recorded rival's run, whose participants the recorded rival carries on")
add("W9-003", "boundary_evidence_refs", o, nw, ["L1F-W9-006"], "19:11-19:18 is not the parent: strategy_plan_Rev.json gives P32 as 19:11-19:21. The annotation stated a false extent.")
o8 = sl_("W9-004", "boundary_rationale", "beside the aorists of the onset, ", "(INFERRED).")
add("W9-004", "boundary_rationale", o8, o8 + " Future verbs already stand in 20:6, the row's closing verse, " + G1 + " (rp:Rev.20.6) and " + G2 + " (rp:Rev.20.6), so the tense does not change at the close itself, a reading of the bytes (INFERRED).", ["L2-W9-002", "L1F-W9-007"],
    "The sentence set the futures of 20:7-20:8 beside the aorists of 20:4 as close evidence and passed over the futures of 20:6 (rp:Rev.20.6:20, 20.6:28); the last aorist indicative before the seam is rp:Rev.20.5:6.")
o9 = sl_("W9-005", "boundary_rationale", "The onset therefore rests on", "(INFERRED).")
assert o9.count("the change to future verbs") == 1
add("W9-005", "boundary_rationale", o9, o9.replace("the change to future verbs", "the future verbs of the narration") + " Future verbs already stand in the beatitude of 20:6, " + G1 + " (rp:Rev.20.6) and " + G2 + " (rp:Rev.20.6), so the tense does not change at the seam itself, a reading of the bytes (INFERRED).",
    ["L2-W9-003", "L1F-W9-007"], "No tense changes at 20:6/20:7: rp:Rev.20.6:20 and 20.6:28 are future and rp:Rev.20.7:6 carries the future on. The onset keeps the temporal clause and the new subject.")
o10 = sl_("W9-005", "strongest_rejected_alternative", "Rejected because 20:7 brings a new subject", "(INFERRED).")
k10 = ", and a change from the aorists of 20:4 to future verbs, a reading"; assert o10.count(k10) == 1
add("W9-005", "strongest_rejected_alternative", o10, o10.replace(k10, ", a reading") + " The tense is no ground for this cut, because future verbs already stand in 20:6, inside the rival row's own span (INFERRED).",
    ["L1F-W9-007", "L2-W9-003"], "The same tense ground rejected the rival row 20:4-20:10; the change of tense falls between 20:5 and 20:6, inside that rival, so it cannot argue for a cut at 20:6/20:7.")
o, nw = lst("W9-005", 2, "future verbs in 20:8", "a future verb in 20:8")
add("W9-005", "boundary_evidence_refs", o, nw, ["L2-W9-004"], "Rev 20:8 holds one future (rp:Rev.20.8:1, V-FDI-3S) and two aorist infinitives (rp:Rev.20.8:2, 20.8:17); the plural overstated the verse.")
add("W9-006", "device_notes", "A [fn] marker stands in the WEB verse; its text is not staged.",
    "A [fn] marker stands in the WEB verse; its text is not staged. The four sentences before this one are the 20:13 disclosure line of rev_web_departures.v1.json, copied whole (EXTRACTED). The person and number labels in that line are a reading of the bytes (INFERRED). The [fn] site is recorded in pmarks_Rev.json web_footnote_verses (EXTRACTED).",
    ["L1-W9-003", "L1F-W9-008", "L2-W9-005", "L2O-W9-002"], "Four sentences stating witness readings, grammatical labels and a mark carried no tier word (§8 rule 3). They equal the pinned file's disclosure_line byte for byte, so the copied line is left whole and its tiers are stated after it.")
add("W9-007", "strongest_rejected_alternative", sl_("W9-007", "strongest_rejected_alternative", "Rejected because book_strategy_Rev.md lists AUDITION", "the verb of 21:1 (INFERRED)."),
    "book_strategy_Rev.md lists AUDITION as an evidence family that opens a row only with a new speaker or scene (EXTRACTED). The voice of 21:3 is a new speaker, so that rule permits this cut and does not reject it (INFERRED). It is rejected because the row reads the voice's words, " + SKENE + " (rp:Rev.21.3), as bound to the city seen in 21:2, and 21:4 closes on the verb of 21:1 (INFERRED).",
    ["L1-W9-005", "L1F-W9-009"], "The row cited the strategy's AUDITION rule as its reason to reject a cut that the rule in fact allows (the voice of 21:3 is a new speaker), misquoted 'only with' as 'when', and called those of 21:3 'the people of the city', words 21:3 does not have.")
o14 = sl_("W9-008", "boundary_rationale", "He goes on in his own person", "(EXTRACTED).")
add("W9-008", "boundary_rationale", o14, o14 + " The first person of the verbs in 21:5 and 21:6 is a reading of the bytes (INFERRED).", ["L2-W9-007"],
    "Three sentences stated a grammatical person under EXTRACTED alone; §8 rule 3 makes a person label INFERRED. The layer gives rp:Rev.21.5:10, 21.6:3 and 21.6:17 as first singular at tier REPORTED, and at 21:6 SBLGNT's verb is third plural.")
add("W9-008", "boundary_rationale", "lists 21:5-21:8 among its low-confidence regions, and", "lists 21:5-21:8 among its low-confidence regions (EXTRACTED), and", ["L2O-W9-007"],
    "What the strategy file lists is a fact of the file (EXTRACTED); the sentence's one tier word, INFERRED, covered only its second clause.")
add("W9-008", "device_notes", "The speaker of 21:6-21:8 is read as the one seated on the throne because the subject named in 21:5 is not replaced by another named subject before 21:9 (INFERRED).",
    "The speaker of 21:6-21:8 is read as the one seated on the throne on the self-naming of 21:6 in the speaker's own person (INFERRED). No other named subject stands before 21:9, but the speaker of the unnamed formula in 21:5 is contested above, so that continuity is no signal by itself (INFERRED). The self-naming rests on the verb in RP and on the pronoun in SBLGNT, whose verb there is in another person and number, as disclosed below (INFERRED).",
    ["L1-W9-006"], "The continuity argument assumed what the row's own contested label for the second formula of 21:5 leaves open; §8 rule 7 accepts a first-person self-naming as the signal, and 21:6 has one in both witnesses, by different words.")
add("W9-008", "device_notes", "Quote RP and argue from the third person.",
    "Quote RP and argue from the third person. The two sentences before this one are the 21:7 disclosure line of rev_web_departures.v1.json, copied whole (EXTRACTED). The person and number labels in that line are a reading of the bytes (INFERRED).",
    ["L1-W9-004", "L1F-W9-010", "L2-W9-008", "L2O-W9-003"], "Two sentences of the copied 21:7 disclosure line carried no tier word (§8 rule 3); the copied line is left whole and its tiers are stated after it.")
V("the copied sentences of W9-006 and W9-008 device_notes equal the disclosure_line of rev_web_departures.v1.json at Rev.20.13 and Rev.21.7 byte for byte", "s6_build.py substring test", dep["Rev.20.13"] in cur("W9-006", "device_notes") and dep["Rev.21.7"] in cur("W9-008", "device_notes"))
# apply, with the applier's semantics
new_lines = list(lines); touched = set()
work = {rid: json.loads(json.dumps(r)) for rid, (i, r) in rows.items()}
for c in C:
    r = work[c["row_id"]]; v = r[c["field"]]
    if isinstance(v, str):
        assert v.count(c["old"]) == 1, ("count", c["n"], v.count(c["old"]))
        r[c["field"]] = v.replace(c["old"], c["new"])
    else:
        assert v == c["old"], ("whole", c["n"]); r[c["field"]] = c["new"]
    touched.add(c["row_id"])
for rid in touched: new_lines[rows[rid][0]] = json.dumps(work[rid], ensure_ascii=False)
corr = "\n".join(new_lines).encode("utf-8")
CP = os.path.join(WK, "W9_rows_corrected.jsonl")
open(CP, "wb").write(corr)
my_sha = sha(corr); print("corrections", len(C), "rows touched", sorted(touched), "my sha", my_sha)
json.dump({"corrections": C, "my_sha": my_sha}, open(os.path.join(WK, "corrections.json"), "w", encoding="utf-8", newline="\n"), ensure_ascii=False, indent=1)
# ---- tools on the corrected copy
env = dict(os.environ, PYTHONDONTWRITEBYTECODE="1", PYTHONUTF8="1", PYTHONIOENCODING="utf-8")
T = os.path.join(SP, "Rev")
def run(name, args):
    p = subprocess.run([sys.executable, "-B"] + args, capture_output=True, text=True, encoding="utf-8", env=env, cwd=WK)
    open(os.path.join(WK, "t_%s_corr.txt" % name), "w", encoding="utf-8", newline="\n").write(p.stdout + "\n--stderr--\n" + p.stderr)
    return p
res = {}
p = run("suite", [os.path.join(T, "tools", "run_validator_suite.py"), CP]); rep = json.load(open(CP + ".validator_report.json", encoding="utf-8"))
base = json.load(open(os.path.join(WK, "W9_rows.jsonl.validator_report.json"), encoding="utf-8"))
def small(d): return {k: v for k, v in d.items() if not isinstance(v, (list, dict))}
print("suite rc", p.returncode, "keys", list(rep.keys()))
for k in rep:
    if k != "rows_file": print("  ", k, "corr", json.dumps(rep[k])[:420], "\n      base", json.dumps(base.get(k))[:420])
res["suite"] = (p.returncode, rep.get("per_check"))
for name, args in (("tiling", [os.path.join(T, "tools", "check_tiling.py"), CP, "--range", "Rev.19.11-Rev.21.8"]), ("marks", [os.path.join(T, "tools", "check_marks.py"), CP]), ("cit", [os.path.join(T, "tools", "citation_sweep.py"), CP]), ("part", [os.path.join(T, "writer_lanes", "_validate_writer_part_rev.py"), CP, "--part", "W9"])):
    p = run(name, args); m = re.findall(r'"(?:status|verdict)": "(\w+)"', p.stdout)
    print(name, "rc", p.returncode, m[-1:] , "hand-inspect notes:", p.stdout.count("hand-inspect")); res[name] = (p.returncode, m[-1] if m else None)
json.dump(res, open(os.path.join(WK, "tool_results.json"), "w", encoding="utf-8", newline="\n"), indent=1)
json.dump(ver, open(os.path.join(WK, "verification.json"), "w", encoding="utf-8", newline="\n"), ensure_ascii=False, indent=1)
print("verification", len(ver), "refuted", sum(1 for v in ver if v["result"] == "refuted"))
