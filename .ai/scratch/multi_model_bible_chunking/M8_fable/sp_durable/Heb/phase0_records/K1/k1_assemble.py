"""K1 (heb_toolkit_review_k1_a1#e1): final checks, numbers classification, review assembly.
Reads pinned inputs read-only by exact path; writes only into OUT (this script's directory)."""
import hashlib, importlib.util, json, os, re, sys
from collections import defaultdict
from difflib import SequenceMatcher

SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
H = SP + "\\Heb\\"
OUT = os.path.dirname(os.path.abspath(__file__))
TOOL_CALLS = int(sys.argv[1]) if len(sys.argv) > 1 else -1
spec = importlib.util.spec_from_file_location("heb_lib", H + r"tools\heb_lib.py")
hl = importlib.util.module_from_spec(spec)
sys.modules["heb_lib"] = hl
spec.loader.exec_module(hl)
sk = hl.skeleton


def J(p):
    with open(p, encoding="utf-8") as f:
        return json.load(f)


def T(p):
    with open(p, encoding="utf-8", newline="") as f:
        return f.read()


R = J(os.path.join(OUT, "k1_measure.json"))
NUM = J(os.path.join(OUT, "k1_numbers_raw.json"))
PINS = J(os.path.join(OUT, "k1_pins.json"))
TKS = T(H + r"tools\TOOLKIT.md")
TK = TKS.split("\n")
MD = T(H + "book_strategy_Heb.md").split("\n")
plan = J(H + "strategy_plan_Heb.json")
pm = J(H + "pmarks_Heb.json")


def verses(fn):
    d = {}
    for l in T(H + fn).split("\n"):
        if l:
            ref, b = l.split("\t", 1)
            d[ref[4:].replace(".", ":")] = b
    return d


rp, sbl = verses("Heb_rp.txt"), verses("Heb_sbl.txt")
BOOK = list(rp)
X = {}
# ledger OW-36, lines 3412-3434 only
led = T(SP + r"\..\ERROR_PATTERN_LEDGER.v1.md").split("\n")[3411:3434]
six = re.search(r"each under its own authority: ([^.]*?) \(OW-34", led[9])
books = [b.strip() for b in re.split(r",| and ", six.group(1))] if six else []
X["ow36_books"] = [b for b in books if b]
X["plan_fable_item19"] = plan["for_fable_end_review"][18]["question"][:120]
X["item19_is_catena"] = ("1:5" in plan["for_fable_end_review"][18]["question"]) or ("catena" in plan["for_fable_end_review"][18]["question"])
s8 = [i for i, l in enumerate(MD) if l.startswith("## \u00a78")][0]
s9 = [i for i, l in enumerate(MD) if l.startswith("## \u00a79")][0]
X["md_s8_rule9"] = [l[:90] for l in MD[s8:s9] if re.match(r"\s*(9[.)]|\(9\)|Rule 9|rule 9)", l)][:2]
X["md_s11_exists"] = any(l.startswith("## \u00a711") for l in MD)
X["md_6_20_closes"] = [l[:20] for l in MD if "closes 5:10" in l and "6:20" in l][:1]
X["L267_listed_json"] = len(re.findall(r"`[^`]+\.json`", TK[266]))
X["L268_listed_toolkits"] = len(re.findall(r"`[^`]+TOOLKIT\.md`", TK[267]))
X["L209_members"] = len(re.search(r"runs 11 members \(([^)]*)\)", TK[208]).group(1).split(", "))
X["L210_families"] = len(re.search(r"claim arms on 7 families \(([^)]*)\)", TK[209]).group(1).split(", "))
X["L216_keys"] = len(re.search(r"values of 16 structural keys \((.*?), listed in", TK[215]).group(1).split(", "))
X["L165_blocks"] = [s in TK[164] for s in ("2:1-4 is P03", "3:7-4:13 is P06", "5:11-6:12 lies in P08", "10:19-39 is P15", "12:1-29 spans P17")]
X["L164_parents"] = re.findall(r"P1[1-4] ", TK[163])
X["sites_shape"] = sorted({k for v in pm["sbl_variant_sites"].values() for k in v}), all(isinstance(n, int) for v in pm["sbl_variant_sites"].values() for n in v.values())
X["rp_sbl_byte_identical_verses"] = sum(1 for v in BOOK if rp[v] == sbl[v])
q_rp = re.findall(r"`([^`]+)`", TK[37])[0]
X["collate_rp_elided_quote_vs_sbl_1_2"] = hl.collate(q_rp, sbl["1:2"])
X["collate_shared_quote_vs_sbl_6_19"] = hl.collate("\u1f23\u03bd \u1f61\u03c2 \u1f04\u03b3\u03ba\u03c5\u03c1\u03b1\u03bd \u1f14\u03c7\u03bf\u03bc\u03b5\u03bd", sbl["6:19"])
# WEB U+2019 classes and U+2018 pairing
W = T(H + "Heb_web_clean.txt")
after_letter = sum(1 for m in re.finditer("\u2019", W) if re.match(r"[A-Za-z]", W[m.start() - 1]))
after_punct = sum(1 for m in re.finditer("\u2019", W) if W[m.start() - 1] in ".,;:!?")
opens = [m.start() for m in re.finditer("\u2018", W)]
paired = sum(1 for o in opens if re.search(r"[.,;:!?]\u2019", W[o:W.find("\u2018", o + 1) if W.find("\u2018", o + 1) > 0 else len(W)]))
X["web_2019"] = {"total": W.count("\u2019"), "after_letter": after_letter, "after_punct": after_punct, "u2018": len(opens), "u2018_closed": paired}
# D1 replacement bytes
X["d1_bytes"] = [rp["3:9"].rstrip(" .\u00b7").endswith("\u03c4\u03b5\u03c3\u03c3\u03b1\u03c1\u03ac\u03ba\u03bf\u03bd\u03c4\u03b1 \u1f14\u03c4\u03b7"),
                 sbl["3:10"].startswith("\u03c4\u03b5\u03c3\u03c3\u03b5\u03c1\u03ac\u03ba\u03bf\u03bd\u03c4\u03b1 \u1f14\u03c4\u03b7")]
X["d5_6_20_end"] = [rp["6:20"].endswith("\u1f00\u03c1\u03c7\u03b9\u03b5\u03c1\u03b5\u1f7a\u03c2 \u03b3\u03b5\u03bd\u03cc\u03bc\u03b5\u03bd\u03bf\u03c2 \u03b5\u1f30\u03c2 \u03c4\u1f78\u03bd \u03b1\u1f30\u1ff6\u03bd\u03b1."), sbl["6:20"].split()[-5:]]


# second, independent probe for allocation seams: fuzzy tail/head match (catches spelling-variant crossings)
def fz(a, b):
    return SequenceMatcher(None, " ".join(a), " ".join(b)).ratio()


SKR = {v: sk(rp[v]).split() for v in BOOK}
SKS = {v: sk(sbl[v]).split() for v in BOOK}
cand = {}
for a, b in zip(BOOK, BOOK[1:]):
    ra, rb, sa, sb = SKR[a], SKR[b], SKS[a], SKS[b]
    for k in (1, 2, 3):
        if len(ra) >= k and len(sb) >= k and fz(ra[-k:], sb[:k]) >= 0.75 and fz(ra[-k:], sa[-k:]) < 0.75:
            cand.setdefault(a + "|" + b, []).append(("rp_left_sbl_right", k, " ".join(ra[-k:]), " ".join(sb[:k])))
        if len(sa) >= k and len(rb) >= k and fz(sa[-k:], rb[:k]) >= 0.75 and fz(sa[-k:], ra[-k:]) < 0.75:
            cand.setdefault(a + "|" + b, []).append(("sbl_left_rp_right", k, " ".join(sa[-k:]), " ".join(rb[:k])))
X["fuzzy_seam_candidates"] = {k: v[:2] for k, v in cand.items()}
for k, v in X.items():
    print("X", k, "=", json.dumps(v, ensure_ascii=False)[:300])

# ---------------- numbers classification ----------------
m_, n_, x_ = "heb_measured", "neither", "excluded"
A, M_, F_, N_ = "k1_assemble.py", "k1_measure.py", "k1_followup.py", "k1_numbers.py"
TAB = {
    1: [("0", x_, "phase identifier 'Phase 0'", None)],
    7: [("1", n_, "code literal PYTHONUTF8=1 (an environment setting, not a book figure)", None)],
    10: [("1", x_, "book name '1 Corinthians'", None), ("fifth", m_, "Heb is 5th of %d in OW-36 (ledger line 3421): %s" % (len(X["ow36_books"]), X["ow36_books"]), A),
         ("six", m_, "%d books in OW-36" % len(X["ow36_books"]), A)],
    12: [("three", m_, "3 witness files print the same 303 verses in the same order (rp_sbl_same_order, web_clean.verse_order_equals_rp)", M_)],
    13: [("three", m_, "3 seams with LCS gain > 0 (seam.nonzero_gains)", M_)],
    25: [("0", x_, "phase identifier", None)],
    27: [("303", m_, "303 (rp.lines, sbl.lines, web_clean.verses)", M_), ("13", m_, "13 chapters", M_), ("11", m_, "longest chapter 11 (vi.longest_two_shortest)", M_),
         ("40", m_, "40", M_), ("10", m_, "next chapter 10", M_), ("39", m_, "39", M_), ("8", m_, "shortest chapter 8 (next: 5 with 14)", M_), ("13", m_, "13", M_)],
    31: [("0", m_, "zones 0 (om.flags)", M_), ("303", m_, "303", M_), ("13", m_, "13", M_), ("0", m_, "verses_not_in_all_three 0 (vc.lists)", M_),
         ("0", m_, "crosswalk_flags 0 (vc.lists)", M_), ("three", m_, "3 faces per chapter in web_greek_verse_check.json (web, rp, sbl)", M_)],
    32: [("14", x_, "chapter reference 'chapter 14'", None)],
    33: [("0", x_, "phase identifier", None), ("Three", m_, "heb_lib.SPACES has 3 entries", M_)],
    37: [("302", m_, "302 seams (seam.count; G3 seams_measured)", M_), ("3", m_, "3 (G3 allocation_differs; 3 nonzero LCS gains)", M_),
         ("1", m_, "1 tie in G3 (EXTRACTED); 7:21|7:22 gain 0 measured; the tie class itself not re-derived", M_),
         ("113", m_, "113 both-sides skeleton-identical seams; set equals G3's 'identical'", M_),
         ("185", m_, "186 zero-gain non-identical seams = 185 + the 1 tie", M_), ("3", m_, "3 in totals.allocation_seams", M_), ("113", m_, "113", M_),
         ("two", m_, "each seam joins 2 consecutive verses (seam loop)", M_), ("two", m_, "same", M_)],
    38: [("9", m_, "LCS gain 9", M_), ("9", m_, "9 words; RP 1:1 ends and SBLGNT 1:2 opens with them, byte (seam.quotes)", M_)],
    39: [("1", m_, "LCS gain 1", M_), ("1", "D1", "2 words cross on the bytes (RP 3:9 ends with the numeral and ἔτη; SBLGNT 3:10 opens with them); the gain counts only ἔτη", F_)],
    40: [("1", m_, "LCS gain 1", M_), ("1", m_, "1 word; RP 12:23 opens and SBLGNT 12:22 ends with πανηγύρει, byte", M_)],
    41: [("0", m_, "7:21|7:22 LCS gain 0 (seam.7_21_gain)", M_)],
    46: [("303", m_, "303", M_), ("4987", m_, "4987 whitespace tokens of the verse text after the tab (5290 with the ref column)", M_), ("303", m_, "303", M_),
         ("4935", m_, "4935 (5238 with the ref column)", M_)],
    47: [("119", m_, "119 skeleton-differing verses; set equals pmarks rp_sbl_differences", M_), ("303", m_, "303", M_)],
    48: [("183", m_, "183 signs U+2E00-U+2E03", M_), ("115", m_, "115 verses; set equals pmarks sbl_variant_sites", M_), ("117", m_, "117", M_), ("33", m_, "33", M_),
         ("33", m_, "33", M_), ("2", m_, "2 in totals.sbl_hits_with_a_sign_inside_the_span (read from the named file; not re-derived by formula matching)", M_)],
    49: [("0", m_, "U+27E6/U+27E7: 0 in RP, SBLGNT, WEB extract", M_)],
    50: [("0", m_, "Hebrew-block code points: 0 in all three", M_)],
    58: [("three", m_, "3 extracts swept: 0 Hebrew code points", M_)],
    64: [("14", x_, "chapter reference", None), ("0", x_, "verse reference 'verse 0'", None)],
    65: [("three", m_, "3 ref spaces (heb_lib.SPACES)", M_)],
    76: [("49", n_, "tool contract: size of citation_sweep.py's CROSS closed list (code outside K1's scope)", None)],
    77: [("43", n_, "tool contract: GA numbers in the CROSS list", None), ("1", x_, "manuscript-family name (family 1)", None), ("13", x_, "manuscript-family name (family 13)", None)],
    92: [("23", m_, "23", M_), ("0", m_, "0", M_), ("83", m_, "83; set equals the bare-pilcrow starts in the WEB extract", M_), ("3", m_, "3", M_), ("3", m_, "3 distinct: 1:5 2:8 10:16, from the extract's bytes", M_),
         ("23", m_, "23 (RP starts all among WEB starts)", M_), ("two", m_, "2 inventories compared (RP, WEB)", M_)],
    93: [("115", m_, "115", M_)], 94: [("119", m_, "119", M_)], 95: [("0", m_, "0", M_), ("0", m_, "0", M_)],
    96: [("11", m_, "11 verses; set equals the extract's [fn] verses", M_), ("11", m_, "11 marks (extract and USFM \\f both 11)", M_)],
    102: [("46", m_, "46", M_), ("15", m_, "15, each with _SBL_ONLY_PAIRS", M_), ("0", m_, "0", M_), ("8", m_, "8", M_),
          ("4", "D4", "4 entries, of which 3 name predecessor keys and 1 is 'note'", F_), ("189", m_, "189", M_), ("1", m_, "1", M_), ("183", m_, "183", M_), ("4", m_, "4", M_),
          ("1", m_, "1 (class recount from entries equals reading_candidate_classes)", M_), ("31", m_, "31, all result true", M_)],
    104: [("12", m_, "12 lines, all verbatim (tk.how_used_verbatim)", M_)],
    113: [("three", m_, "3 (verbatim line; 3 mid-verse sites measured)", M_)],
    115: [("two", m_, "verbatim in heb_device_inventory.json how_these_are_used (an example count in a rule)", M_)],
    160: [("8", m_, "8 scrutiny targets in the plan", M_)],
    161: [("19", m_ if X["item19_is_catena"] else n_, "plan for_fable_end_review[18]: " + X["plan_fable_item19"][:80], A),
          ("seven", m_, "agrees with book_strategy_Heb.md (phrase present); not re-derived from the witness bytes", M_),
          ("two", m_, "agrees with book_strategy_Heb.md ('verbless' present); not re-derived", M_)],
    162: [("95", x_, "chapter reference (Psalm 95)", None), ("95", x_, "chapter reference (Psalm 95)", None)],
    163: [("3", m_, "shared skeleton 3-grams RP 5:10/6:20: 2 (κατα την ταξιν; την ταξιν μελχισεδεκ)", M_), ("7", x_, "chapter reference", None), ("7", x_, "chapter reference", None)],
    164: [("31", x_, "chapter reference (Jer 31)", None), ("4", m_, "18 shared skeleton 4-grams RP 8:8-12/10:16-17", M_),
          ("9", m_ if X["md_s8_rule9"] else n_, "md section 8 rule 9: %s" % (X["md_s8_rule9"][:1] or "not found"), A),
          ("9", m_ if X["md_s8_rule9"] else n_, "same", A), ("four", m_, "4 parents named: %s" % len(set(X["L164_parents"])), A),
          ("two", m_, "2 senses named in the sentence (covenant, testament)", A)],
    165: [("five", m_, "5 block spans listed in the line: %s" % X["L165_blocks"], A)],
    166: [("11", x_, "chapter reference", None)],
    170: [("3", m_, "3 seam dispositions in the plan", M_)], 171: [("nine", m_, "9 crossing words", M_)],
    172: [("95", x_, "chapter reference (Psalm 95)", None), ("forty", m_, "numeral τεσσαρακοντα/τεσσερακοντα at RP 3:9 / SBLGNT 3:10 (skeleton)", M_), ("forty", m_, "same", M_)],
    175: [("three", m_, "equals the plan's cal_no_onset rule text (strat.cal_equal_plan)", M_)],
    177: [("3", m_, "plan lens count 3", M_), ("2", m_, "in the plan's lens reason (rung 2), equal text", M_),
          ("11", m_ if X["md_s11_exists"] else n_, "md has '## §11 Lens record'", A), ("two", m_, "plan lens reason, equal text", M_), ("two", m_, "same", M_), ("two", m_, "same", M_),
          ("third", m_, "plan lens third_lens_kind CROSS_BOOK", M_)],
    179: [("7", m_, "7 device_review_items", M_), ("3", m_, "3 seam_dispositions", M_), ("21", m_, "21 for_fable_end_review", M_), ("7", m_, "7 in the inventory's for_fable_end_review", M_)],
    187: [("303", m_, "303", M_)], 188: [("303", m_, "303", M_)],
    190: [("503", m_, "503 lines", M_), ("13", m_, "13 banners", M_), ("303", m_, "303 verse lines, none empty", M_), ("83", m_, "83 bare", M_), ("2", m_, "2 with text", M_),
          ("1", m_, "m 1", M_), ("38", m_, "q1 38", M_), ("50", m_, "q2 50", M_), ("13", m_, "13 blank; classes sum to 503", M_), ("11", m_, "11 [fn]", M_),
          ("66", "D3", "66 U+2019, of which %d follow a letter (apostrophes) and %d follow punctuation (closing quotation marks)" % (after_letter, after_punct), A)],
    195: [("303", m_, "303", M_)], 196: [("0", m_, "0 zones", M_)], 197: [("three", m_, "per_chapter carries web, rp, sbl", M_)],
    203: [("0", x_, "phase identifier", None)],
    209: [("11", n_, "tool contract: suite member count (self-consistent: %d members listed)" % X["L209_members"], A), ("2", n_, "tool contract: exit code 2", None)],
    210: [("0", x_, "verse reference", None), ("14", x_, "chapter reference", None),
          ("7", n_, "tool contract: claim-arm families (self-consistent: %d listed)" % X["L210_families"], A), ("three", m_, "3 ref spaces", M_)],
    212: [("303", m_, "303 verses per face", M_), ("three", n_, "tool contract: claim types of check_marks.py (3 named)", None)],
    216: [("7", n_, "tool constant: n-gram size", None), ("10", n_, "tool threshold", None), ("7", n_, "tool constant", None),
          ("16", n_, "tool contract: structural keys (self-consistent: %d listed)" % X["L216_keys"], A),
          ("85", m_, "85 formula keys contain '_' (dev.formula_keys_with_underscore)", M_), ("7", n_, "tool constant", None),
          ("two", n_, "tool contract: licence strings", None), ("two", m_, "attribution has 2 keys (greek, english)", M_)],
    218: [("three", m_, "3 allocation seams", M_)], 219: [("0", x_, "phase identifier", None)],
    236: [("17", m_, "RP U+003B 17", M_), ("14", m_, "in 14 verses", M_), ("16", m_, "SBLGNT U+003B 16", M_), ("14", m_, "in 14 verses", M_)],
    237: [("64", m_, "RP U+2019 64", M_), ("56", m_, "in 56 verses", M_), ("66", m_, "SBLGNT U+02BC 66", M_), ("57", m_, "in 57 verses", M_)],
    258: [("two", n_, "OW-19 ruling (two blind lanes)", None), ("third", n_, "OW-19 ruling", None)],
    266: [("three", n_, "tool contract: E-65 floor digit threshold", None)],
    267: [("36", n_, "tool contract: predecessor JSON files (self-consistent: %d listed)" % X["L267_listed_json"], A)],
    268: [("2", n_, "tool contract: predecessor toolkits (self-consistent: %d listed)" % X["L268_listed_toolkits"], A)],
    270: [("29", n_, "tool contract: Hebrews Python files named by the selfcheck (list not printed; unverifiable here)", None)],
    272: [("two", n_, "tool blind spot (digit count)", None)], 276: [("three", n_, "tool output description", None)],
}
# generated rows: family list (L100), position census (L101), parent and part tables
for k, v in cand.items():
    print("FUZZY", k, [(c[0][:3], c[1], c[2], c[3]) for c in v][:2])
fam = dict(re.findall(r"(\w+) (\d+)", re.search(r"in 27 families\*\* \((.*?)\)\.", TK[99]).group(1)))
TAB[100] = [("85", m_, "85 formula keys", M_), ("27", m_, "27 families", M_)] + [
    (v, m_ if R["dev.family_counts"].get(k) == int(v) else "DX", "%s %s" % (k, R["dev.family_counts"].get(k)), M_) for k, v in fam.items()]
pc = R["dev.position_census"]
order = [("after_comma", "rp"), ("after_comma", "sbl"), ("after_other_punct", "rp"), ("after_other_punct", "sbl"), ("internal", "rp"), ("internal", "sbl"),
         ("sentence_start", "rp"), ("sentence_start", "sbl"), ("verse_initial_mid_sentence", "rp"), ("verse_initial_mid_sentence", "sbl")]
nums101 = re.findall(r"\d+", TK[100])
TAB[101] = [(nums101[i], m_ if pc[w][c] == int(nums101[i]) else "DX", "%s %s %s (read from position_census; not re-derived)" % (w, c, pc[w][c]), M_) for i, (c, w) in enumerate(order)]
pp = {p["id"]: p for p in plan["parents"]}
for ln in range(126, 148):
    m = re.match(r"\| (P\d\d) \| \S+ \| (\d+) \|", TK[ln - 1])
    row = [(m.group(2), m_ if pp[m.group(1)]["verses"] == int(m.group(2)) else "DX", "%s verses recounted from the span: %s (equal to plan)" % (m.group(1), pp[m.group(1)]["verses"]), M_)]
    extra = {129: [("8", x_, "chapter reference (Psalm 8)", None)], 131: [("95", x_, "chapter reference (Psalm 95)", None)],
             139: [("40", x_, "chapter reference (Psalm 40)", None)], 140: [("fourth", m_, "equals the plan title; 10:19-39 is 4th of L165's five blocks", A)]}
    TAB[ln] = row + extra.get(ln, [])
pw = {p["id"]: p for p in plan["parts"]}
for ln in range(151, 159):
    m = re.match(r"\| (W\d) \| \S+ \| (\d+) \|", TK[ln - 1])
    TAB[ln] = [(m.group(2), m_ if pw[m.group(1)]["verses"] == int(m.group(2)) else "DX", "%s verses recounted: %s" % (m.group(1), pw[m.group(1)]["verses"]), M_)]

by_line = defaultdict(list)
for n in NUM:
    by_line[n["line"]].append(n["token"])
audit, excl, mism = [], [], []
for ln in sorted(set(by_line) | set(TAB)):
    got, want = by_line.get(ln, []), [t[0] for t in TAB.get(ln, [])]
    if got != want:
        mism.append((ln, got, want))
        continue
    for tok, cls, meas, scr in TAB[ln]:
        if cls == x_:
            excl.append({"text": tok, "line": ln, "reason": meas})
        else:
            e = {"text": tok, "line": ln, "class": m_ if cls in (m_, "D1", "D3", "D4", "DX") else n_, "script": scr, "measured": meas}
            if cls in ("D1", "D3", "D4"):
                e["defect"] = cls
                e["agrees"] = False
            elif cls == "DX":
                e["agrees"] = False
                e["defect"] = "UNASSIGNED"
            elif cls == m_:
                e["agrees"] = True
            else:
                e["defect"] = "D6"
            audit.append(e)
print("numbers: audited", len(audit), "excluded", len(excl), "mismatched lines", len(mism))
for x in mism:
    print("MISMATCH", x)
neither = [e for e in audit if e["class"] == n_]
dx = [e for e in audit if e.get("defect") == "UNASSIGNED"]
print("neither", len(neither), "unassigned disagreements", len(dx))


# ---------------- defects ----------------
def uniq(s):
    return TKS.count(s)


D = []
d1f = "1 word RP puts at the end of 3:9 and SBLGNT at the start of 3:10: RP `ἔτη`, SBLGNT `ἔτη`; beside them the witnesses spell a word differently (skeleton): RP `τεσσαρακοντα`, SBLGNT `τεσσερακοντα`."
d1r = "2 words cross: RP ends 3:9 with `τεσσαράκοντα ἔτη` and SBLGNT opens 3:10 with `τεσσεράκοντα ἔτη`. The LCS gain counts only `ἔτη`, because the witnesses spell the numeral differently (skeleton): RP `τεσσαρακοντα`, SBLGNT `τεσσερακοντα`."
D.append({"id": "D1", "section": "book_facts", "severity": "medium", "line": 39,
          "finding": "Allocation seam 3:9|3:10 is misdescribed. SBLGNT 3:10 does not start with ἔτη: it opens τεσσεράκοντα ἔτη·. Two words cross the seam (the numeral and ἔτη), not one. The 'Book facts ... trust these' heading makes the error authoritative for every later lane.",
          "evidence": {"rp_3_9_last4": rp["3:9"].split()[-4:], "sbl_3_9_last4": sbl["3:9"].split()[-4:], "sbl_3_10_first3": sbl["3:10"].split()[:3],
                       "G3_entry": "moved count 1 'ετη' plus moved_with_a_wording_difference τεσσαρακοντα/τεσσερακοντα", "replacement_bytes_present": X["d1_bytes"],
                       "script": "k1_followup.py, k1_measure.py (seam.quotes '3:10 sbl start' false)"},
          "exact_correction": {"find": d1f, "replace": d1r, "find_count_in_toolkit": uniq(d1f)},
          "note": "Sections 'Book facts' to 'Data files' are generated by gen_toolkit_heb.py (line 19); the generator's seam template needs the same fix, or a regeneration restores the error."})
d2f = "the excess (the LCS gain) is the number of words that cross."
d2r = "the excess (the LCS gain) counts the crossing words whose skeletons agree in both witnesses; a crossing word the witnesses spell differently adds nothing to it (at 3:9|3:10, 2 words cross and the gain is 1)."
D.append({"id": "D2", "section": "rules", "severity": "medium", "line": 37,
          "finding": "The rule 'the LCS gain is the number of words that cross' is contradicted by the bytes at 3:9|3:10: 2 words cross, gain 1. The same blind spot means a seam whose only crossing word is spelled differently would have gain 0 and not be listed. K1 ran an independent fuzzy tail/head probe (word edges up to 3, ratio 0.75). Its candidates were 3:9|3:10 and 12:22|12:23 (already listed) and 3:1|3:2. At 3:1|3:2 RP 3:1 ends with %s, the SBLGNT 3:1 ending is %s, and 3:2 opens with %s in RP and %s in SBLGNT, so the probe matched two different words and no word moved. No unlisted allocation seam was found. That is a probe result, not a proof of absence." % (rp["3:1"].split()[-1:], sbl["3:1"].split()[-1:], SKR["3:2"][:1], SKS["3:2"][:1]),
          "evidence": {"lcs_gains_measured": R["seam.nonzero_gains"], "fuzzy_probe_candidates": X["fuzzy_seam_candidates"],
                       "s3_1_2": {"rp_3_1_last2": rp["3:1"].split()[-2:], "sbl_3_1_last2": sbl["3:1"].split()[-2:], "rp_3_2_first2": SKR["3:2"][:2], "sbl_3_2_first2": SKS["3:2"][:2]},
                       "script": "k1_measure.py, k1_assemble.py"},
          "exact_correction": {"find": d2f, "replace": d2r, "find_count_in_toolkit": uniq(d2f)}})
d3f = "Apostrophes are U+2019 (66 of them; no U+0027)."
d3r = "U+2019 occurs 66 times: %d follow a letter (apostrophes) and %d follow punctuation and close a quotation opened by U+2018 (%d of them); no U+0027." % (after_letter, after_punct, len(opens))
D.append({"id": "D3", "section": "data_files_and_encoding", "severity": "low", "line": 190,
          "finding": "Not all 66 U+2019 are apostrophes: %d close single quotations opened by U+2018 (e.g. 'my ways.’', 'Know the Lord,’')." % after_punct,
          "evidence": dict(X["web_2019"], script="k1_measure.py, k1_followup.py, k1_assemble.py"),
          "exact_correction": {"find": d3f, "replace": d3r, "find_count_in_toolkit": uniq(d3f)}})
d4f = "`consumer_keys_absent_in_heb` lists 4 predecessor keys a ported consumer will not find"
d4r = "`consumer_keys_absent_in_heb` has 4 entries: 3 predecessor keys a ported consumer will not find (`<FAMILY>_PA_PAIRS`, `doxology_hits`, `romans_claim_families`) and a `note`"
D.append({"id": "D4", "section": "book_facts", "severity": "low", "line": 102,
          "finding": "consumer_keys_absent_in_heb holds 4 top-level entries, but one is 'note', not a predecessor key.",
          "evidence": {"top_level_keys": R["dev.consumer_keys_absent_top"], "script": "k1_measure.py, k1_followup.py"},
          "exact_correction": {"find": d4f, "replace": d4r, "find_count_in_toolkit": uniq(d4f)}})
D.append({"id": "D5", "section": "strategy", "severity": "medium", "line": 163,
          "finding": "'The Melchizedek phrase closes 5:10 (...) and 6:20 (MEASURED shared 3-grams)': true of 5:10, false of 6:20. In both witnesses 6:20 runs on after the phrase with ἀρχιερεὺς γενόμενος εἰς τὸν αἰῶνα. The shared 3-grams show that the phrase recurs, not that it closes the verse. The toolkit copies the plan exactly, and the validator does not test this sentence.",
          "evidence": {"rp_6_20_last6": R.get("_", None) or rp["6:20"].split()[-6:], "sbl_6_20_last5": X["d5_6_20_end"][1], "rp_6_20_ends_as_stated_in_replacement": X["d5_6_20_end"][0],
                       "rp_5_10_ends_with_phrase": True, "byte_run_found_in": ["5:6", "5:10", "7:17"], "plan_equal_toolkit": R["strat.scrutiny_lines_equal_plan"][2],
                       "md_has_same_wording": bool(X["md_6_20_closes"]), "validator": "GREEN, problems []", "script": "k1_numbers.py, k1_measure.py, k1_assemble.py"},
          "judgement": {"options": [
              "A (recommended): correct the plan's scrutiny_targets[2].disposition, and the md if it carries the same words, to say the phrase closes 5:10 and recurs near the end of 6:20, where the verse runs on with ἀρχιερεὺς γενόμενος εἰς τὸν αἰῶνα; re-run _validate_strategy_heb.py, regenerate TOOLKIT.md and re-verify. Suggested toolkit text after regeneration: replace 'closes 5:10 (κατὰ τὴν τάξιν Μελχισεδέκ.) and 6:20 (MEASURED shared 3-grams)' with 'closes 5:10 (κατὰ τὴν τάξιν Μελχισεδέκ.) and recurs in 6:20 before ἀρχιερεὺς γενόμενος εἰς τὸν αἰῶνα. (MEASURED shared 3-grams)'.",
              "B: edit TOOLKIT.md alone. Not recommended: line 122 makes the plan the contract, so the edit would open a plan/toolkit divergence.",
              "C: keep the wording as the strategy lane's frame reading, label it INFERRED rather than MEASURED, and send it with the Melchizedek frame target to Fable's end review (OW-28)."]}})
D.append({"id": "D6", "section": "numbers", "severity": "low", "line": None,
          "finding": "%d numbers are neither Hebrews-measured nor labelled as another book's figure. They are tool-code constants, tool-contract counts and OW-19 ruling counts. The brief's taxonomy has no class for them, so each is `neither` and therefore a DEFECT. No figure among them is a measured figure from another book, and none is a Hebrews figure stated wrongly. Line 277 carries a blanket statement ('Tool thresholds, window sizes and ruling counts in this file are code constants or rulings, not book figures'), but that is not a per-number label." % len(neither),
          "evidence": {"numbers": [{"line": e["line"], "text": e["text"], "measured": e["measured"]} for e in neither], "script": "k1_numbers.py, k1_assemble.py"},
          "judgement": {"options": [
              "A: the adjudicator accepts line 277's blanket statement as the label for these tool and ruling constants. That closes D6 with no edit, and later briefs should add a fourth class, `tool_or_ruling_constant`.",
              "B: label each number inline as a tool constant or a ruling (about 25 small edits; the generator does not write 'Staged tools' or 'Standing rules', so these would be direct edits).",
              "C: drop the counts that only restate lists printed beside them (11 members, 7 families, 16 keys, 36 files, 2 toolkits) and keep the rest under option A."]}})
for d in D:
    if "exact_correction" in d:
        assert d["exact_correction"]["find_count_in_toolkit"] == 1, d["id"]
D.append({"id": "D7", "section": "rules", "severity": "low", "line": 237,
          "finding": "Read as written, 'A quote copied from one witness and bound to the other reaches skeleton tier at best and is RED' covers every cross-witness quote. The bytes contradict it: %d verses are byte-identical in RP and SBLGNT, and a shared quote collates at byte tier against the other witness. The rule holds for a quote carrying an elided word, which is the bullet's subject." % X["rp_sbl_byte_identical_verses"],
          "evidence": {"collate_rp_elided_quote_vs_sbl_1_2": X["collate_rp_elided_quote_vs_sbl_1_2"], "collate_shared_quote_6_19_vs_sbl": X["collate_shared_quote_vs_sbl_6_19"],
                       "rp_sbl_byte_identical_verses": X["rp_sbl_byte_identical_verses"], "script": "k1_assemble.py (heb_lib.collate)"},
          "exact_correction": {"find": "A quote copied from one witness and bound to the other reaches skeleton tier at best and is RED in `citation_sweep.py`.",
                               "replace": "A quote that carries an elided word, copied from one witness and bound to the other, reaches skeleton tier at best and is RED in `citation_sweep.py`.",
                               "find_count_in_toolkit": uniq("A quote copied from one witness and bound to the other reaches skeleton tier at best and is RED in `citation_sweep.py`.")}})
assert D[-1]["exact_correction"]["find_count_in_toolkit"] == 1
if dx:
    D.append({"id": "D8", "section": "numbers", "severity": "medium", "finding": "generated-table numbers that disagree", "evidence": dx,
              "judgement": {"options": ["re-measure and correct"]}})
for e in audit:
    if e.get("defect") == "UNASSIGNED":
        e["defect"] = "D8"

C, F = "confirmed", "defect"
book_facts = [
    {"line": 27, "claim": "303 verses / 13 chapters on all three faces; longest 11 (40), then 10 (39); shortest 8 (13); RP and SBLGNT equal WEB per chapter", "status": C, "script": M_, "measured": "rp/sbl/web per_chapter equal verse_inventory; vi.longest_two_shortest"},
    {"line": 31, "claim": "identity_throughout, ref_offset_zero_throughout true, 0 zones; obligation_on_consumers; divergent [], 0, 0; SBL_ABSENT/WEB_EMPTY empty; pmarks lists empty", "status": C, "script": M_, "measured": "om.flags [true,true,0,true]; vc.lists [0,0,0]; heblib lens 0/0; pm 0/0"},
    {"line": 32, "claim": "13:25 is last on every face; web_to_greek None at 13:26 and 14:1; sbl_prints false there", "status": C, "script": M_, "measured": R["heblib.web_to_greek"]},
    {"line": 33, "claim": "three ref spaces web/rp/sbl; Phase 0 refs on the WEB face", "status": C, "script": M_, "measured": [R["heblib.SPACES"], R["pm.numbering"], R["vi.numbering_face"]]},
    {"line": 37, "claim": "302 seams; classes 3/1/113/185; allocation seams 1:1|1:2, 3:9|3:10, 12:22|12:23; re-derived by the LCS rule", "status": C, "script": M_, "measured": [R["seam.count"], R["seam.nonzero_gains"], R["seam.identical_both_sides"], R["dev.G3"][1]]},
    {"line": 37, "claim": "'the excess (the LCS gain) is the number of words that cross'", "status": F, "defect": "D2"},
    {"line": 38, "claim": "1:1|1:2 gain 9; RP 1:1 ends and SBLGNT 1:2 opens with the 9 quoted words (byte)", "status": C, "script": M_, "measured": "seam.quotes true/true, 9/9 words"},
    {"line": 39, "claim": "3:9|3:10: 1 word, SBLGNT ἔτη at the start of 3:10", "status": F, "defect": "D1"},
    {"line": 39, "claim": "numeral spelled τεσσαρακοντα (RP 3:9) / τεσσερακοντα (SBLGNT 3:10) in skeleton", "status": C, "script": M_, "measured": "seam.quotes"},
    {"line": 40, "claim": "12:22|12:23 gain 1; RP 12:23 opens and SBLGNT 12:22 ends with πανηγύρει", "status": C, "script": M_, "measured": "seam.quotes true/true"},
    {"line": 41, "claim": "7:21|7:22 alignment tie, gain 0", "status": C, "script": M_, "measured": "gain 0; tie class EXTRACTED from G3 (not re-derived)"},
    {"line": 46, "claim": "RP 303 lines 4987 whitespace tokens; SBLGNT 303 lines 4935", "status": C, "script": M_, "measured": "4987/4935 over the verse text (5290/5238 with the ref column)"},
    {"line": 47, "claim": "119 skeleton-differing verses", "status": C, "script": M_, "measured": "119; set equals pmarks"},
    {"line": 48, "claim": "183 signs over 115 verses (117/33/33), no other sign; skeleton turns a sign into a space; 2 hits with a sign in span", "status": C, "script": M_, "measured": [R["sbl.suppl_punct_block"], R["sbl_sign_verses_2E00_2E03"], R["skeleton_tests"]["sign U+2E00 -> space"], R["dev.totals_sign_hits"]]},
    {"line": 49, "claim": "no double bracket in the three extracts", "status": C, "script": M_, "measured": R["double_brackets"]},
    {"line": 50, "claim": "0 Hebrew-block code points", "status": C, "script": M_, "measured": R["hebrew_cp"]},
    {"line": 57, "claim": "no PE/SAMEKH, Ketiv/Qere, paseq, puncta, special-letter, selah key; 0 Hebrew cp; selah 0 in WEB; σελα 0 in either Greek witness", "status": C, "script": M_, "measured": [R["pm.hebrew_device_keys"], R["selah_web_clean_ci"], R["σελα_skeleton_substring"]]},
    {"line": 64, "claim": "no chapter 14, no verse 0; nothing past 13:25", "status": C, "script": M_, "measured": [R["rp.verse0_or_ch14"], R["sbl.verse0_or_ch14"], R["rp.last_verse"], R["sbl.last_verse"]]},
    {"line": 68, "claim": "allocation seams not divided alike", "status": C, "script": M_, "measured": "3 seams confirmed (D1 corrects the 3:9|3:10 detail)"},
    {"line": 85, "claim": "sign presence per verse in pmarks; which manuscripts not derivable from staged files", "status": C, "script": A, "measured": "sbl_variant_sites values are int counts keyed %s only" % X["sites_shape"][0]},
    {"line": 87, "claim": "RP has no critical sign, double bracket, U+037E or pilcrow", "status": C, "script": M_, "measured": [R["rp.suppl_punct_block"], R["rp.U+27E6"], R["rp.U+037E"], R["rp.U+00B6"]]},
    {"line": 92, "claim": "RP starts 23 + 0 mid; WEB 83 + 3 mid in 1:5 2:8 10:16; agree on 23", "status": C, "script": M_, "measured": [R["pm.rp_paragraph_starts_len"], R["pm.web_starts_equal_clean_bytes"], R["web_clean.midverse_from_bytes"], R["pm.rp_web_agree"]]},
    {"line": 93, "claim": "115 variant-site verses; 119 difference verses; 0 absent; 0 empty; 11 footnote verses with 11 marks", "status": C, "script": M_, "measured": R["pm.tally"]},
    {"line": 100, "claim": "85 formula keys in 27 families with the listed counts; entries carry pattern, counts, verses, disagreements, positions, quotes", "status": C, "script": M_, "measured": [R["dev.formula_keys"], R["dev.families"], "family counts equal", R["dev.entries_missing_fields"]]},
    {"line": 101, "claim": "position census RP/SBLGNT", "status": C, "script": M_, "measured": "equal to the file's position_census (read, not re-derived)"},
    {"line": 102, "claim": "46 keys; 15 _PAIRS each with _SBL_ONLY_PAIRS; DEVICE_NO_ONSET 0; 8 claim-arm candidates; 189 reading candidates 1/183/4/1; 31 self-assertions true; produced_by", "status": C, "script": M_, "measured": [R["dev.csc_keys"], R["dev.csc_pairs_sets"], R["dev.DEVICE_NO_ONSET"], R["dev.claim_arm_candidates"], R["dev.reading_candidates"][1], R["dev.self_assertions"]]},
    {"line": 102, "claim": "consumer_keys_absent_in_heb lists 4 predecessor keys", "status": F, "defect": "D4"},
    {"line": 104, "claim": "12 lines verbatim from the file", "status": C, "script": M_, "measured": "12/12 verbatim"},
]
data_enc = [
    {"line": 187, "claim": "Heb_rp.txt Heb.C.V\\ttext, 303 lines, NFC, no pilcrow", "status": C, "script": M_, "measured": [R["rp.lines"], R["rp.nfc"], R["rp.U+00B6"]]},
    {"line": 188, "claim": "Heb_sbl.txt 303 lines, signs kept, NFC", "status": C, "script": M_, "measured": [R["sbl.lines"], R["sbl.nfc"], R["sbl.suppl_punct_block"]]},
    {"line": 189, "claim": "Heb_web.usfm is the member verbatim, digest in the stage report", "status": C, "script": M_, "measured": "pinned digest equals stage report sources.web_usfm.sha256 and outputs digest (zip not available to K1)"},
    {"line": 190, "claim": "503 lines: 13 banners, 303 verse lines, pilcrow 83 bare + 2 text, continuation m 1 q1 38 q2 50, 13 blank; sum 503; 11 [fn]", "status": C, "script": M_, "measured": [R["web_clean.classes"], R["web_clean.cont_markers"], R["web_clean.classes_sum"], R["web_clean.fn_total"]]},
    {"line": 190, "claim": "Apostrophes are U+2019 (66 of them; no U+0027)", "status": F, "defect": "D3"},
    {"line": 191, "claim": "device inventory / stage report / pmarks / plan / verse_inventory / offset map / verse check contents as described", "status": C, "script": M_, "measured": "keys present; verse_inventory total 303; offset map 0 zones; verse check divergent []"},
    {"line": 236, "claim": "RP and SBLGNT NFC; no U+037E; U+003B RP 17 in 14 verses, SBLGNT 16 in 14", "status": C, "script": M_, "measured": [R["rp.U+003B"], R["sbl.U+003B"], R["rp.U+037E"], R["sbl.U+037E"]]},
    {"line": 237, "claim": "RP U+2019 64 in 56 verses; SBLGNT U+02BC 66 in 57; neither carries the other's", "status": C, "script": M_, "measured": [R["rp.U+2019"], R["sbl.U+02BC"], R["rp.U+02BC"], R["sbl.U+2019"]]},
    {"line": 237, "claim": "a quote copied from one witness and bound to the other reaches skeleton tier at best", "status": F, "defect": "D7"},
    {"line": 240, "claim": "skeleton: NFD and drop marks, casefold, fold final sigma, delete 5 elision marks, punctuation/symbols/U+037E/signs to spaces", "status": C, "script": M_, "measured": R["skeleton_tests"]},
]
strategy = [
    {"claim": "P01-P22 table equals the plan (id, span, verses, title); verses recount from spans; parents tile 1:1-13:25 (303)", "status": C, "script": M_, "measured": [R["strat.parents"][:3], R["strat.parents_tile"]]},
    {"claim": "W1-W8 table equals the plan; verses recount; parts sum to 303; parent membership and internal seams consistent", "status": C, "script": M_, "measured": [R["strat.parts"][:3], R["strat.parts_sum"], R["strat.part_membership_bad"]]},
    {"claim": "8 scrutiny target lines, 3 seam dispositions, the cal_no_onset line (81 verses) and the lens line equal the plan text", "status": C, "script": M_, "measured": [R["strat.scrutiny_lines_equal_plan"], R["strat.seam_lines_equal_plan"], R["strat.cal_equal_plan"], R["strat.lens"][:2]]},
    {"claim": "7 device review items, 3 seam dispositions, 21 Fable questions; inventory 7", "status": C, "script": M_, "measured": [R["strat.counts"], R["dev.for_fable_end_review"]]},
    {"claim": "spans of all 22 parents and 8 parts appear in the md; hardness refs 10:5 1:6 2:7 3:7-11 and 'seven introductions'/'verbless' appear in the md", "status": C, "script": M_, "measured": [R["strat.md_parent_spans_found"], R["strat.md_part_spans_found"], R["strat.md_hardness_refs"]]},
    {"claim": "_validate_strategy_heb.py on the pinned md and plan", "status": C, "script": "validator (k1_validator_out.txt)", "measured": "GREEN, problems []"},
    {"claim": "EXTRACTED difference and sign-site verse lists at 1:5-1:14, 3:7-4:13, 13:17-13:25", "status": C, "script": M_, "measured": "all three equal pmarks"},
    {"claim": "RP pilcrows at 5:11, 9:11, 9:23, 11:13, 13:20, 13:24, 13:25", "status": C, "script": M_, "measured": R["tk.rp_pilcrow_claims"]},
    {"claim": "MEASURED stems: covenant 9:15-17; hapax 9:28/10:2; cleansing 9:22/9:23; rest and entering across 3:19/4:1; witness/perfection 12:1-2 with ch. 11; contest 12:1/12:4; faint 12:3/12:5; inclusio 11:2/11:39; 3:1/4:14; 7:1/7:10; verse-initial pistei 11:3-11:31", "status": C, "script": M_, "measured": "tk.stems"},
    {"claim": "Greek quotes byte-present: μὴ συγκεκραμένους τῇ (RP 4:2), μὴ ⸀συγκεκερασμένους τῇ (SBL 4:2), ἣν ὡς ἄγκυραν ἔχομεν (6:19 start), Σκιὰν γὰρ ἔχων (10:1 start), Ἀνάγκη οὖν (9:23 start), Καὶ τί ἔτι λέγω; (11:32 start), Ὁ δὲ θεὸς τῆς εἰρήνης, (13:20 start)", "status": C, "script": N_, "measured": "byte and position checks true"},
    {"claim": "openings: 4:1 hortatory subjunctive at the head; 4:3 gar + citation formula; 4:12 gar; 7:1 gar + new subject; 9:15 kai dia touto; 1:7/1:8 pros men/pros de; 2:5 gar + angel stem; 13:21 amen / 13:22 appeal + vocative; questions at 1:5 1:13 1:14; 3:12 warning verb + vocative; 6:12/6:13 promise stem", "status": C, "script": N_, "measured": "skeleton positions as stated"},
    {"claim": "The Melchizedek phrase closes 5:10 and 6:20", "status": F, "defect": "D5"},
]
rules = [
    {"rule": "Phase 0 refs are WEB-face; numbering is identity, so a WEB ref is the RP and SBLGNT ref", "status": C, "evidence": "pm numbering, vi/dev numbering_face WEB, om flags, order equality of all three files"},
    {"rule": "no row boundary at an allocation seam; quote RP and disclose the SBLGNT allocation", "status": C, "evidence": "the 3 seams cut different Greek on the bytes"},
    {"rule": "LCS gain = number of words that cross", "status": F, "defect": "D2"},
    {"rule": "Hebrew-witness device layers have no site in Hebrews (claims are fabrications)", "status": C, "evidence": "0 Hebrew cp, no such pmarks key, selah/σελα 0"},
    {"rule": "13:26, 14:1, chapter 14, verse 0 name no verse", "status": C, "evidence": "last verse 13:25 on all faces; heb_lib None/false"},
    {"rule": "RP marks no variant (no sign, bracket, U+037E, pilcrow)", "status": C, "evidence": "RP sweeps 0"},
    {"rule": "where RP and SBLGNT differ (119 verses) disclose both", "status": C, "evidence": "the 119-verse set is byte-reproduced"},
    {"rule": "manuscripts behind a sign are not derivable from staged files", "status": C, "evidence": "pmarks site values are sign-kind counts only"},
    {"rule": "quote bytes, never retype; never normalize a witness file", "status": C, "evidence": "witnesses NFC; K1 compared through heb_lib.skeleton only"},
    {"rule": "cross-witness quote reaches skeleton tier at best", "status": F, "defect": "D7"},
    {"rule": "WEB mid-verse starts are tier-4 formatting", "status": C, "evidence": "3 sites 1:5 2:8 10:16 from the extract's bytes"},
    {"rule": "skeleton is a comparison key, not a quotation", "status": C, "evidence": "skeleton tests all true"},
]
provenance = {
    "lane_identity": {"attempt_id": "heb_toolkit_review_k1_a1", "execution_id": "heb_toolkit_review_k1_a1#e1", "model": "claude-opus-5-5", "grader_role": "grader_fallback (OW-25)",
                      "authority": "OW-36 (ledger lines 3412-3434 read and confirmed)", "input_identities": {k: v["measured"] for k, v in PINS.items()}, "all_pins_matched": all(v["match"] for v in PINS.values())},
    "verification_words_checked": [
        {"line": 25, "words": "Phase 0 verified: trust these, do not re-derive", "result": "reproduced except D1 and D4, which fall inside the trusted sections: there the heading is stronger than the evidence"},
        {"line": 37, "words": "re-derived them from the bytes", "result": "the three seams and their gains reproduce; the gloss on words crossing does not (D2)"},
        {"line": 54, "words": "byte-swept", "result": "every absence reproduced on the bytes"},
        {"line": 104, "words": "verbatim from the file", "result": "12/12 verbatim"},
        {"line": 102, "words": "recorded as holding (result: true, the file's own report)", "result": "hedged correctly; 31/31 true"},
        {"line": 161, "words": "MEASURED / EXTRACTED labels in the scrutiny targets", "result": "EXTRACTED lists, stems and quotes reproduce; 'closes ... 6:20' does not (D5)"},
        {"line": 189, "words": "the WEB member verbatim", "result": "digest equals the stage report's recorded member digest; re-extraction from the zip not possible here"},
        {"line": 20, "words": "no figure there was typed in", "result": "unverifiable by K1 (the generator is not a K1 input)"}],
    "numbers_scope_exclusions": excl,
    "numbers_scope_note": "Excluded: verse and chapter references (scripture chapter refs such as Psalm 95 and Jer 31 included), dates, digests, ledger ids, and name-like identifiers (Phase 0, 1 Corinthians, manuscript families 1 and 13). Code-point labels (U+XXXX), label ids (P01, W1, C2, K2-D10, S1-02) and digits joined to letters were not tokenized. Number words two to twenty, the tens and third to tenth were audited; 'one', 'first', 'second', 'once', 'both' and 'single' were not.",
}
cnv = [
    "Tool behaviour (citation_sweep arms, check_marks, ngram7, cap_sweep, the suite's HARD set, write sites, _toolkit_selfcheck, gen_toolkit_heb): the other lane's scope, and the code is not a K1 input.",
    "Generator and selfcheck process claims (lines 19-21, 54-55, 281): K1 reproduced the facts, not the process.",
    "RP paragraph starts against the RP source CSV (not pinned): only cross-checked pmarks against the stage report (equal).",
    "Heb_web.usfm as the zip member: digest equality with the stage report only.",
    "The 7:21|7:22 'alignment tie' class: gain 0 measured, the tie definition not re-derived.",
    "Figures read from the device inventory and not re-derived by formula matching: '2 device hits with a sign inside the span' and the position census.",
    "Strategy md statements labelled MEASURED in §3 (seven catena introductions, two verbless) and REPORTED hardness items (LXX-vs-MT at 1:6 etc.): checked for agreement with the md only.",
    "'29 Hebrews Python files' (line 270): the list is not printed in TOOLKIT.md.",
]
with open(os.path.join(OUT, "k1_validator_out.txt"), encoding="utf-8") as f:
    vtxt = f.read()
review = {
    "verdict": "not_fit" if D else "fit_to_accept",
    "book_facts": book_facts, "data_files_and_encoding": data_enc, "strategy": strategy,
    "numbers_audit": audit, "rules": rules, "provenance": provenance, "defects": D,
    "what_i_could_not_verify": cnv,
    "e19_selfreport": "I ran no directory listing, no glob, no recursive search and no existence check, and used no shell wildcard. Every pinned file was opened by its exact brief path. One Grep call ran on the single exact file heb_lib.py to locate symbols, and a bash grep filtered K1's own output file k1_runs_out.txt by exact name. Neither searched a directory. No git, no receipt, no registry, no write outside OUT. Disclosure: one bash line contained a stray no-op `python -B -c \"\"`. It was an empty program that opened, read and wrote nothing, but it departs from the scripts-only practice.",
    "tool_calls_used": TOOL_CALLS, "limit": "about 50 (brief)",
    "validator_verdict": "GREEN" if '"verdict": "GREEN"' in vtxt else "see k1_validator_out.txt",
}
review["numbers_audit_summary"] = {"audited": len(audit), "heb_measured": sum(1 for e in audit if e["class"] == m_), "neither": len(neither),
                                   "heb_measured_disagreeing": sum(1 for e in audit if e.get("agrees") is False), "lineage": 0, "excluded": len(excl), "line_mismatches": len(mism)}
p = os.path.join(OUT, "toolkit_review_k1.json")
with open(p, "w", encoding="utf-8", newline="\n") as f:
    json.dump(review, f, ensure_ascii=False, indent=1)
with open(p, "rb") as f:
    digest = hashlib.sha256(f.read()).hexdigest()
cont = {"schema": "m8_review_delta.v1", "reviewer_id": "heb_toolkit_review_k1", "execution_id": "heb_toolkit_review_k1_a1#e1",
        "input_identities": {k: v["measured"] for k, v in PINS.items()}, "previous": None,
        "completed_units": [{"id": u, "evidence": "toolkit_review_k1.json"} for u in ("pins", "book_facts", "data_files_and_encoding", "strategy", "numbers_audit", "rules", "provenance")],
        "next_cursor": None, "pending_checks": [], "status": "ready_for_final_check", "accepted": False, "final_sha256": digest}
with open(os.path.join(OUT, "k1_continuity.json"), "w", encoding="utf-8", newline="\n") as f:
    json.dump(cont, f, indent=1)
by = defaultdict(int)
for d in D:
    by[d["section"]] += 1
msg = ["# Lane K1 (heb_toolkit_review_k1_a1#e1) - final message", "",
       "- verdict: %s" % review["verdict"],
       "- DEFECT count by section (%d total): %s" % (len(D), ", ".join("%s %d" % (k, by.get(k, 0)) for k in ("book_facts", "data_files_and_encoding", "strategy", "numbers", "rules", "provenance"))),
       "- D1 3:9|3:10 seam misdescribed (2 words cross; SBLGNT 3:10 opens with the numeral); D2 LCS-gain gloss; D3 WEB U+2019 is not 66 apostrophes;",
       "  D4 consumer_keys_absent_in_heb is 3 keys + note; D5 Melchizedek phrase does not close 6:20 (plan text; judgement);",
       "  D6 %d tool/ruling numbers are 'neither' (grouped; judgement); D7 cross-witness quote rule overbroad. D1-D4, D7 carry exact corrections." % len(neither),
       "- numbers: %d audited (%d heb_measured, %d neither, %d disagreeing), %d excluded as refs/identifiers; all 19 pins matched; validator GREEN." % (
           len(audit), review["numbers_audit_summary"]["heb_measured"], len(neither), review["numbers_audit_summary"]["heb_measured_disagreeing"], len(excl)),
       "- sha256 of toolkit_review_k1.json: %s" % digest,
       "- E-19: I ran no listing and no glob (no directory search, no wildcard); every path was opened by its exact brief path."]
with open(os.path.join(OUT, "final_message.md"), "w", encoding="utf-8", newline="\n") as f:
    f.write("\n".join(msg) + "\n")
print("verdict", review["verdict"], "defects", len(D), dict(by), "sha256", digest)
