import json, os, re, hashlib, unicodedata, difflib, copy
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
W = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_PB_W4\work"
ROWS_SHA = "00a16dc98635cc5c64ccc4b17c69717d4625e936f08f47db5d4b9041a6237a09"
def sha(b): return hashlib.sha256(b).hexdigest()
def wit(name):
    d = {}
    for ln in open(os.path.join(SP, "Rev", name), encoding="utf-8").read().split("\n"):
        if "\t" in ln:
            k, v = ln.split("\t", 1); d[k] = v
    return d
rp = wit("Rev_rp.txt"); sbl = wit("Rev_sbl.txt")
base = open(os.path.join(W, "W4_rows.jsonl"), "rb").read()
assert sha(base) == ROWS_SHA and b"\r" not in base
lines = base.decode("utf-8").split("\n")
rows = [json.loads(l) for l in lines if l.strip()]
byid = {r["decision_id"]: r for r in rows}
lens = {}
for L in ("L1", "L1F", "L2", "L2O"):
    p = os.path.join(SP, "Rev", "review", "landed", "lens_%s_W4.json" % L)
    lens[L] = json.load(open(p, encoding="utf-8"))
find = {f["id"]: f for L in lens for f in lens[L]["findings"]}
lane_of = {f["id"]: L for L in lens for f in lens[L]["findings"]}
def ec(fid):
    e = find[fid]["exact_correction"]; return find[fid]["row_id"], e["field"], e["old"], e["new"]
C = []
def add(row_id, field, old, new, frm, reason):
    C.append({"n": len(C) + 1, "row_id": row_id, "field": field, "old": old, "new": new, "from_findings": frm, "reason": reason})
def addl(fid, frm, reason):
    r, f, o, n = ec(fid); add(r, f, o, n, frm, reason)
addl("L2O-W4-001", ["L2O-W4-001", "L2-W4-002"], "The row's own voice glosses the RP words of 6:4 as red; word row rp:Rev.6.4:4 is parsed N-GSN under G4442 (REPORTED) and only sbl:Rev.6.4:4 is the colour adjective. The neutral wording follows the RP words the row already quotes and chooses no reading.")
addl("L2O-W4-003", ["L2O-W4-003"], "The row prints both witnesses' wording at a sign site and yet calls the reading UNAVAILABLE; strategy section 8 rule 10 keeps UNAVAILABLE for a sign without a difference, and TOOLKIT.md lines 76-78 name the manuscripts behind a sign as what no staged file gives.")
addl("L2O-W4-004", ["L2O-W4-004"], "Same class: the two pinned witnesses print both forms at the sign sites of 6:5 and 6:6; what cannot be recovered is the manuscript support.")
add("W4-003", "strongest_rejected_alternative",
    "I reject it because book_strategy_Rev.md section 2 counts AUDITION as evidence that needs a new speaker or scene to open a row, and the voice comments on the rider of 6:5 inside the same seal (EXTRACTED).",
    "I reject it because book_strategy_Rev.md section 2 counts AUDITION as evidence that needs a new speaker or scene to open a row (EXTRACTED). I read the voice as commenting on the rider of 6:5 inside the same seal (INFERRED).",
    ["L1F-W4-002"], "One EXTRACTED covered a statement of the strategy (line 46, measured) and the row's own reading of the saying, which no file states; the reading is given its own sentence and tier. The lens's longer rewrite is not installed: whether the new-speaker arm keeps the rival live is left open (see unresolved_uncertainty).")
addl("L1F-W4-003", ["L1F-W4-003"], "Section 8 rule 3 gives each denial its own sentence; SEAL_ERCHOU_PAIRS in rev_device_inventory.json holds 6:1, 6:3, 6:5 and 6:7 and no 6:9 (re-measured), and the conclusion drawn is the row's inference.")
addl("L2O-W4-006", ["L2O-W4-006"], "Same class as correction 2: the row itself quotes the SBLGNT wording at 6:7 and 6:8.")
addl("L1-W4-004", ["L1-W4-004", "L1F-W4-004", "L2O-W4-011"], "Two sentences state witness readings with no tier and no source; they equal the 6:14 disclosure_line of rev_web_departures.v1.json byte for byte (re-measured). The copied line is left intact and its file and tier are named.")
addl("L2O-W4-012", ["L2O-W4-012"], "Same class as correction 2: the next sentence of the row prints the SBLGNT and RP wording at the sign of 6:17.")
addl("L2-W4-004", ["L2-W4-004", "L2O-W4-010"], "Entry 7 tiers a grammatical number label EXTRACTED against Rev_rp.txt, which holds no grammar; section 8 rule 3 makes it INFERRED, the tier the row's own device_notes give the same label. The layer reports rp:Rev.6.14:16 V-API-3P and rp:Rev.6.14:15 P-GPN (REPORTED).")
addl("L2-W4-005", ["L2-W4-005", "L2O-W4-014"], "The quoted clause is a first-person plural subjunctive (rp:Rev.7.3:13 V-AAS-1P, twin sbl:Rev.7.3:12, REPORTED); the order to the four angels is the prohibition at rp:Rev.7.3:2 (V-AAS-2P). Both Greek lenses record CONFLICTS; the shorter of the two corrections is installed.")
addl("L2O-W4-015", ["L2O-W4-015"], "A skeleton comparison measures that the two words are the same, not their part of speech; MEASURED may cover only the identity (rp:Rev.7.5:5 and rp:Rev.7.8:15 carry the same token, re-measured).")
addl("L2O-W4-016", ["L2O-W4-016", "L2-W4-006"], "7:3 orders no sealing (same layer rows as correction 10); the neutral verb is installed.")
addl("L2-W4-007", ["L2-W4-007", "L1F-W4-005", "L2O-W4-017"], "book_strategy_Rev.md line 231 speaks of the eight mid-verse pilcrows only; pmarks_Rev.json holds a verse-start pilcrow at 7:5 and two mid-verse offsets in each of 7:5-7:8 (re-measured). Extending the reading to the verse-start mark is the row's own step and is tiered INFERRED.")
addl("L2O-W4-018", ["L2O-W4-018"], "pmarks_Rev.json sbl_variant_sites gives Rev.7.9 three sign sites (re-measured), and each meets a difference between the witnesses; the count and the UNAVAILABLE object are corrected.")
add("W4-009", "boundary_rationale",
    ", a narrative verb with a new subject, one of the speech-ending signals that rule 6 of section 8 in book_strategy_Rev.md names (EXTRACTED).",
    ", in Rev_rp.txt (EXTRACTED). I read a narrative verb with a new subject there, one of the speech-ending signals that rule 6 of section 8 in book_strategy_Rev.md names (INFERRED).",
    ["L2-W4-008", "L2O-W4-019"], "One EXTRACTED covered a quotation and a description of subject that no file states (the layer has no syntax; rp:Rev.8.1:2 V-AAI-3S has no written subject and the one nominative of the verse is rp:Rev.8.1:8). The tiers are parted; which verb of 8:1 carries the signal is not chosen here.")
addl("L2O-W4-021", ["L2O-W4-021"], "In RP four indicatives of 7:15-7:17 are parsed present (rp:Rev.7.15:2, 7.15:9, 7.17:8, 7.17:11) and four future (7.15:24, 7.16:1, 7.16:4, 7.17:18), all REPORTED; the description of the rival's verses as future fits 7:16 alone.")
addl("L2O-W4-022", ["L2O-W4-022"], "Same class as correction 2: the row prints the readings at 7:14 and 7:17.")
addl("L2O-W4-023", ["L2O-W4-023"], "The sentence states what the seventh seal holds and tiers it EXTRACTED; Rev_rp.txt gives the words of the verse, and section 8 rule 12 keeps a series row from saying what the series contains.")
addl("L1F-W4-007", ["L1F-W4-007", "L2-W4-009", "L2O-W4-024"], "pmarks_Rev.json records paragraph first verses only: 7:13 and 8:3 with none between, and no chapter's first verse among its 65 starts (re-measured). A paragraph extent across 8:1 is not in the file, and section 8 rule 9 bars concluding from the absence at 8:1; the absence at 8:2 may inform the close. Of three offered corrections the one that keeps the row's weighing of its close is installed.")
addl("L2O-W4-025", ["L2O-W4-025"], "Entry 3 says the clause completes the seventh seal at EXTRACTED; the bytes show that the quoted clause ends the verse (re-measured), which is what the rationale itself says.")
addl("L2O-W4-027", ["L2O-W4-027"], "MEASURED covered a recurrence and the conclusion drawn from it; the phrase stands in 8:2 and ends 8:4 and is not the setting phrase of 8:3 (re-measured), and the conclusion is tiered INFERRED.")
addl("L2O-W4-028", ["L2O-W4-028"], "Same class as correction 2: both forms at the sign of 8:3 are in the pinned witnesses.")
# apply
cur = copy.deepcopy(byid); touched = set()
for c in C:
    r = cur[c["row_id"]]; v = r[c["field"]]
    assert c["field"] != "span"
    if isinstance(v, str):
        assert isinstance(c["new"], str) and v.count(c["old"]) == 1, ("match", c["n"], v.count(c["old"]))
        r[c["field"]] = v.replace(c["old"], c["new"])
    else:
        assert v == c["old"], ("whole", c["n"])
        r[c["field"]] = c["new"]
    touched.add(c["row_id"])
out_lines = []
for l in lines:
    if l.strip():
        rid = json.loads(l)["decision_id"]
        out_lines.append(json.dumps(cur[rid], ensure_ascii=False) if rid in touched else l)
    else:
        out_lines.append(l)
corrected = "\n".join(out_lines).encode("utf-8")
open(os.path.join(W, "W4_rows_corrected.jsonl"), "wb").write(corrected)
after = sha(corrected)
# ---- measurements
V = []
def ver(claim, how, ok): V.append({"claim": claim, "how": how, "result": "confirmed" if ok else "refuted"})
want = {}
as_rows = []
with open(os.path.join(SP, "Rev", "review", "extracts", "W4_word_study.v1.jsonl"), encoding="utf-8") as f:
    for i, ln in enumerate(f):
        if i == 0: continue
        r = json.loads(ln)
        if "parse_code" in r: want[r["id"]] = (r["token"], r["parse_code"]["value"], r["parse_code"]["tier"], (r.get("twin") or {}).get("value"))
        if "K_AS_LEMMA_UNNUMBERED" in ln:
            j = ln.find("K_AS_LEMMA_UNNUMBERED")
            as_rows.append((r.get("id") or r.get("key"), r.get("kind"), ln[max(0, j - 120): j + 60]))
def pc(i): return want[i][1]
ver("rp:Rev.6.4:4 is parsed N-GSN and sbl:Rev.6.4:4 as an adjective, neither with a W1 twin", "s4.py over W4_word_study.v1.jsonl word rows (tier REPORTED in the rows)", pc("rp:Rev.6.4:4") == "N-GSN" and pc("sbl:Rev.6.4:4").startswith("A-") and want["rp:Rev.6.4:4"][3] is None)
ver("rp:Rev.6.8:20 is P-DSM and sbl:Rev.6.8:23 is RP ----DPM-", "s4.py over the extract", pc("rp:Rev.6.8:20") == "P-DSM" and pc("sbl:Rev.6.8:23") == "RP ----DPM-")
ver("rp:Rev.6.14:15 is P-GPN and rp:Rev.6.14:16 is V-API-3P", "s4.py over the extract", pc("rp:Rev.6.14:15") == "P-GPN" and pc("rp:Rev.6.14:16") == "V-API-3P")
ver("rp:Rev.7.3:13 is V-AAS-1P (twin sbl:Rev.7.3:12, V- 1AAS-P--) and rp:Rev.7.3:2 is V-AAS-2P", "s4.py over the extract", pc("rp:Rev.7.3:13") == "V-AAS-1P" and want["rp:Rev.7.3:13"][3] == "sbl:Rev.7.3:12" and pc("sbl:Rev.7.3:12") == "V- 1AAS-P--" and pc("rp:Rev.7.3:2") == "V-AAS-2P")
ver("rp:Rev.7.5:5 and rp:Rev.7.8:15 carry the same token, both V-RPP-NPF", "s4.py over the extract", want["rp:Rev.7.5:5"][0].strip("·.,;") == want["rp:Rev.7.8:15"][0].strip("·.,;") and pc("rp:Rev.7.5:5") == pc("rp:Rev.7.8:15") == "V-RPP-NPF")
pres = [pc(x) for x in ("rp:Rev.7.15:2", "rp:Rev.7.15:9", "rp:Rev.7.17:8", "rp:Rev.7.17:11")]
fut = [pc(x) for x in ("rp:Rev.7.15:24", "rp:Rev.7.16:1", "rp:Rev.7.16:4", "rp:Rev.7.17:18")]
allind = [k for k in want if re.match(r"rp:Rev\.7\.(15|16|17):", k) and re.match(r"V-\d?[A-Z]+I-", pc(k))]
ver("RP indicatives of 7:15-7:17: four present, four future, eight in all; SBLGNT has futures at sbl:Rev.7.17:8 and :11", "s4.py over the extract; indicatives found: %s" % sorted(allind), all(p.startswith("V-PAI") for p in pres) and all(p.startswith("V-FAI") for p in fut) and len(allind) == 8 and "FAI" in pc("sbl:Rev.7.17:8") and "FAI" in pc("sbl:Rev.7.17:11"))
nom81 = [k for k in want if k.startswith("rp:Rev.8.1:") and re.search(r"-N[SP][MFN]", pc(k))]
ver("rp:Rev.8.1:2 is V-AAI-3S and the only nominative-coded token of rp 8:1 is rp:Rev.8.1:8", "s4.py over the extract", pc("rp:Rev.8.1:2") == "V-AAI-3S" and nom81 == ["rp:Rev.8.1:8"])
acc_after = [k for k in want if k.startswith("rp:Rev.8.5:") and int(k.rsplit(":", 1)[1]) > 15 and int(k.rsplit(":", 1)[1]) < 19 and re.search(r"-A[SP][MFN]", pc(k))]
ver("rp:Rev.8.5:15 is V-2AAI-3S and the accusative tokens right after it are the two of the phrase to the earth (words 17 and 18)", "s4.py over the extract", pc("rp:Rev.8.5:15") == "V-2AAI-3S" and acc_after == ["rp:Rev.8.5:17", "rp:Rev.8.5:18"])
ver("the twin pair rp:Rev.7.11:5 / sbl:Rev.7.11:5 is parsed N-DSM by one edition and as a preposition by the other", "s4.py over the extract", pc("rp:Rev.7.11:5") == "N-DSM" and pc("sbl:Rev.7.11:5").startswith("P-") and want["rp:Rev.7.11:5"][3] == "sbl:Rev.7.11:5")
pm = json.load(open(os.path.join(SP, "Rev", "pmarks_Rev.json"), encoding="utf-8"))
st = pm["rp_paragraph_starts"]; mo = pm["rp_paragraph_midverse_offsets"]
def cv(x):
    m = re.match(r"Rev\.(\d+)\.(\d+)", x); return int(m.group(1)), int(m.group(2))
between = [x for x in st if (7, 13) <= cv(x) <= (8, 3)]
ver("pmarks_Rev.json rp_paragraph_starts: 65 entries, none at a chapter's first verse; from 7:13 to 8:3 only Rev.7.13 and Rev.8.3", "s4.py over pmarks_Rev.json", len(st) == 65 and not [x for x in st if cv(x)[1] == 1] and between == ["Rev.7.13", "Rev.8.3"])
ver("Rev.7.5 is a verse-start pilcrow and 7:5-7:8 carry two mid-verse offsets each (eight)", "s4.py over pmarks_Rev.json", "Rev.7.5" in st and sum(len(mo["Rev.7.%d" % i]) for i in (5, 6, 7, 8)) == 8)
sv = pm["sbl_variant_sites"]
ver("sbl_variant_sites gives Rev.7.9 three sites and none at 7:10, 7:11 or 7:12", "s4.py over pmarks_Rev.json", sum(sv["Rev.7.9"].values()) == 3 and not any(("Rev.7.%d" % i) in sv for i in (10, 11, 12)))
inv = json.load(open(os.path.join(SP, "Rev", "rev_device_inventory.json"), encoding="utf-8"))
se = [x for x in inv["citation_sweep_constants"]["SEAL_ERCHOU_PAIRS"] if (5, 14) <= (x[0], x[1]) <= (8, 6)]
ver("SEAL_ERCHOU_PAIRS in 5:14-8:6 are 6:1, 6:3, 6:5 and 6:7, with no 6:9", "s4.py over rev_device_inventory.json", se == [[6, 1], [6, 3], [6, 5], [6, 7]])
dep = json.load(open(os.path.join(SP, "Rev", "rev_web_departures.v1.json"), encoding="utf-8"))
dl = [d["disclosure_line"] for d in dep["departure_list"] if d.get("ref") == "Rev.6.14"]
ver("the two untiered sentences of W4-006 device_notes equal the Rev.6.14 disclosure_line of rev_web_departures.v1.json", "s4.py: exact substring, count 1", len(dl) == 1 and byid["W4-006"]["device_notes"].count(dl[0]) == 1 and dl[0].endswith("The referent is unchanged."))
strat = open(os.path.join(SP, "Rev", "book_strategy_Rev.md"), encoding="utf-8").read().split("\n")
ver("book_strategy_Rev.md line 46 (AUDITION): opens a row only with a new speaker or scene; line 231: eight mid-verse pilcrows mark list items and not units; line 171 lists no pilcrow at 8:1 or 8:2 under against", "s4.py over book_strategy_Rev.md by line", "AUDITION" in strat[45] and "opens a row only with a new speaker or scene" in strat[45] and "eight mid-verse pilcrows mark list items and not units" in strat[230] and "no pilcrow at 8:1 or 8:2" in strat[170])
q81 = byid["W4-010"]["boundary_evidence_refs"][2].split("in Rev_rp.txt: ")[1].replace(" (EXTRACTED)", "")
ver("the silence clause quoted in W4-010 refs entry 3 ends rp 8:1", "s4.py: rp line ends with the quotation and a full stop", rp["Rev.8.1"].endswith(q81 + "."))
ph = " ".join(rp["Rev.8.4"].rstrip(".").split()[-3:])
ver("the last three words of rp 8:4 stand in rp 8:2 and not in rp 8:3", "s4.py over Rev_rp.txt", ph in rp["Rev.8.2"] and ph not in rp["Rev.8.3"] and byid["W4-011"]["boundary_rationale"].count(ph) == 2)
# sign sites against witness differences
SIG = "\u2e00\u2e01\u2e02\u2e03\u2e04\u2e05"
def norm(t):
    t = "".join(ch for ch in unicodedata.normalize("NFD", t) if unicodedata.category(ch)[0] == "L").casefold().replace("ς", "σ")
    return t
sites = 0; atdiff = 0; nodiff = []; perverse = {}
for c, vmax in ((6, 17), (7, 17), (8, 5)):
    for v in range(1, vmax + 1):
        k = "Rev.%d.%d" % (c, v)
        st_ = [t for t in sbl[k].split() if norm(t) or any(s in t for s in SIG)]
        flags = []; inspan = False; site_of = []; sid = -1
        for t in st_:
            if "\u2e00" in t or "\u2e01" in t: sid += 1; site_of.append(sid)
            elif "\u2e02" in t or "\u2e04" in t:
                sid += 1; site_of.append(sid); inspan = not ("\u2e03" in t or "\u2e05" in t)
            elif inspan:
                site_of.append(sid)
                if "\u2e03" in t or "\u2e05" in t: inspan = False
            else: site_of.append(None)
        a = [norm(t) for t in st_]; b = [norm(t) for t in rp[k].split() if norm(t)]
        neq = set(); ins = set()
        for tag, i1, i2, j1, j2 in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
            if tag != "equal": neq.update(range(i1, i2))
            if tag == "insert": ins.add(i1)
        n_here = sid + 1; sites += n_here
        want_n = sum(n for kk, n in sv[k].items() if kk != "span_close") if k in sv else 0
        assert n_here == want_n, (k, n_here, want_n)
        for s in range(n_here):
            idx = [i for i in range(len(a)) if site_of[i] == s]
            if any(i in neq for i in idx) or idx[0] in ins or (idx[-1] + 1) in ins:
                atdiff += 1; perverse[k] = perverse.get(k, 0) + 1
            else: nodiff.append(k)
SPANS = {"W4-002": [(6, 3), (6, 4)], "W4-003": [(6, 5), (6, 6)], "W4-004": [(6, 7), (6, 8)], "W4-006": [(6, v) for v in range(12, 18)], "W4-008": [(7, v) for v in range(9, 13)], "W4-009": [(7, v) for v in range(13, 18)], "W4-011": [(8, v) for v in range(2, 6)]}
span_ok = {r: sum(perverse.get("Rev.%d.%d" % cvv, 0) for cvv in vs) for r, vs in SPANS.items()}
ver("SBLGNT sign sites in 6:1-8:5: %d, each verse's count equal to pmarks_Rev.json (span_close not counted); %d meet a token difference from RP at or beside the signed words; without one: %s; sites at a difference per corrected row: %s" % (sites, atdiff, nodiff, span_ok), "s4.py: token alignment of Rev_sbl.txt against Rev_rp.txt after stripping accents, case and punctuation (my own measure)", sites == 41 and all(n >= 1 for n in span_ok.values()))
ver("no lemma row of the extract carries an Abbott-Smith entry attached by K_AS_LEMMA_UNNUMBERED: the %d lines that hold the string (%s) hold it only in a lexicon_unresolved_abbott_smith note" % (len(as_rows), [a for a, b, c in as_rows]), "s4.py substring scan of the extract with the context of each hit", all("lexicon_unresolved_abbott_smith" in c and "no Abbott-Smith entry by" in c for a, b, c in as_rows))
print("AS rows:", as_rows)
print("signs", sites, atdiff, nodiff)
print("corrections", len(C), "after", after)
json.dump({"C": C, "V": V, "after": after}, open(os.path.join(W, "build_state.json"), "w", encoding="utf-8", newline="\n"), ensure_ascii=False)
print("refuted:", [v["claim"][:80] for v in V if v["result"] != "confirmed"])
