# -*- coding: utf-8 -*-
# PB W8 boss lane: re-measure, build corrections, write draft, run pinned tools on private copies, write the ruling.
import hashlib, json, os, re, subprocess, sys, unicodedata

SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
OUT = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_PB_W8"
W = OUT + "\\work"
T = SP + "\\Rev\\tools\\"
BASE = "451afa3a3307c50ddd4b36d911d7de9b1012a7a00a8b38c134453c2c8b152481"
LENSD = {"L1": "bb5c7e2c726d5faa74ca21f77af77f629e79a1d961dc3172cf8efa9f17369947", "L1F": "18f04358f40866529f11724497f131e64781facdf4b43167350d9ed6b3260d09",
         "L2": "fe760a1ccf95dffd169ce31864ebbb04a6362e790ae2a00b80de6b196ce4e119", "L2O": "f53b5a68fe30bc6f54a1e6dbf092223a5ccd5646f3a5c32873847c7f84c54469"}
OTHER = {SP + r"\Rev\Rev_rp.txt": "fd99547277308430ac12d16823daae05aca70b98c7ae0bc6c26e9ee6f6894319", SP + r"\Rev\Rev_sbl.txt": "f7dbfab52dd14181e7bc7ecc6344fef4f0cada35e8248510362048dd9626b473",
         SP + r"\Rev\review\extracts\W8_word_study.v1.jsonl": "080be45bbb44ca679df85cdda651230f16e16e672ca992bff17f3add3f5352af", SP + r"\Rev\pmarks_Rev.json": "3f8a30213fe180780ddf3cbb63ac5cd8fa3862a6c0c4f4a981772682921c9a9b",
         SP + r"\Rev\rev_device_inventory.json": "639dc5e5a78310dc93ebaa72c84d3c14d03b3fd1622118871872e4ede9a1e33f"}

def rd(p):
    return open(p, "rb").read()
def sha(b):
    return hashlib.sha256(b).hexdigest()
def wr(p, s):
    b = s.encode("utf-8") if isinstance(s, str) else s
    assert b"\r" not in b
    open(p, "wb").write(b)

rehash_ok = 0
raw = rd(W + "\\W8_rows.jsonl")
assert sha(raw) == BASE
rehash_ok += 1
LJ = {}
for L, dg in LENSD.items():
    b = rd(SP + r"\Rev\review\landed\lens_%s_W8.json" % L)
    assert sha(b) == dg, L
    rehash_ok += 1
    LJ[L] = json.loads(b.decode("utf-8"))
for p, dg in OTHER.items():
    assert sha(rd(p)) == dg, p
    rehash_ok += 1

def loadw(p):
    d = {}
    for line in rd(p).decode("utf-8").split("\n"):
        if "\t" in line:
            k, t = line.split("\t", 1)
            d[k] = t.rstrip("\r")
    return d
RP = loadw(SP + r"\Rev\Rev_rp.txt")
SB = loadw(SP + r"\Rev\Rev_sbl.txt")
def foldw(s):
    s = unicodedata.normalize("NFD", s)
    s = "".join(c for c in s if unicodedata.category(c) != "Mn").lower().replace("\u03c2", "\u03c3")
    return "".join(c for c in s if c.isalpha())
def words(t):
    return [w for w in (foldw(x) for x in t.split()) if w]
def vl(wit, pred, sel=None):
    out = []
    for k, t in wit.items():
        p = k.split(".")
        c, v = int(p[1]), int(p[2])
        if sel and not sel(c, v):
            continue
        if pred(words(t)):
            out.append((c, v))
    return ["%d:%d" % x for x in sorted(out)]
def seq(s):
    return lambda ws: any(ws[i:i + len(s)] == s for i in range(len(ws) - len(s) + 1))
def word(w):
    return lambda ws: w in ws
def stem(s):
    return lambda ws: any(s in w for w in ws)

EX, LEM = {}, {}
for line in rd(SP + r"\Rev\review\extracts\W8_word_study.v1.jsonl").decode("utf-8").split("\n"):
    if not line.strip():
        continue
    o = json.loads(line)
    if isinstance(o.get("id"), str) and re.match(r"^(rp|sbl):Rev\.\d+\.\d+:\d+$", o["id"]):
        EX[o["id"]] = o
    elif "key" in o and "kind" in o:
        LEM[o["key"]] = o
def code(i):
    return EX[i]["parse_code"]["value"]
PM = json.loads(rd(SP + r"\Rev\pmarks_Rev.json").decode("utf-8"))
INV = json.loads(rd(SP + r"\Rev\rev_device_inventory.json").decode("utf-8"))
def findkey(o, name):
    if isinstance(o, dict):
        if name in o:
            return o[name]
        for v in o.values():
            r = findkey(v, name)
            if r is not None:
                return r
    elif isinstance(o, list):
        for v in o:
            r = findkey(v, name)
            if r is not None:
                return r
    return None
def q(key, ref):
    return ('"%s"' % ref) in json.dumps(PM[key])

CH = []
def chk(key, claim, how, fn):
    try:
        r = fn()
        ok, det = (r if isinstance(r, tuple) else (r, ""))
    except Exception as e:
        ok, det = False, "EXC %r" % (e,)
    CH.append({"key": key, "claim": claim, "how": how, "ok": bool(ok), "detail": str(det)[:300]})
def eq(a, b):
    return (a == b, "got %s" % (a,))
r1719 = lambda c, v: 17 <= c <= 19
rng = lambda c, v: (17, 1) <= (c, v) <= (19, 11)
h1 = lambda c, v: c == 19 and 1 <= v <= 8
F3 = words(" ".join(RP["Rev.17.15"].split()[:3]))
chk("stem", "harlot stem in Rev_rp.txt chapters 17-19 stands at 17:1 17:2 17:4 17:5 17:15 17:16 18:3 18:9 19:2", "gen_ruling.py accent-folded stem sweep of Rev_rp.txt",
    lambda: eq(vl(RP, stem("\u03c0\u03bf\u03c1\u03bd"), r1719), ["17:1", "17:2", "17:4", "17:5", "17:15", "17:16", "18:3", "18:9", "19:2"]))
chk("formula", "the three-word speech formula sliced from the head of rp 17:15 stands in Rev_rp.txt at 10:9 17:15 19:9 19:10 21:5 22:6 22:9 22:10 and in Rev_sbl.txt at the same verses except 21:5 and 22:6",
    "gen_ruling.py folded word-sequence sweep of both witness files", lambda: (vl(RP, seq(F3)) == ["10:9", "17:15", "19:9", "19:10", "21:5", "22:6", "22:9", "22:10"] and vl(SB, seq(F3)) == ["10:9", "17:15", "19:9", "19:10", "22:9", "22:10"] and len(F3) == 3, "rp %s sbl %s" % (vl(RP, seq(F3)), vl(SB, seq(F3)))))
chk("possessive", "first-person plural possessive within 19:1-19:8: Rev_rp.txt 19:1 19:5 19:6; Rev_sbl.txt 19:1 19:5", "gen_ruling.py folded whole-word sweep of both witness files",
    lambda: (vl(RP, word("\u03b7\u03bc\u03c9\u03bd"), h1) == ["19:1", "19:5", "19:6"] and vl(SB, word("\u03b7\u03bc\u03c9\u03bd"), h1) == ["19:1", "19:5"], "rp %s sbl %s" % (vl(RP, word("\u03b7\u03bc\u03c9\u03bd"), h1), vl(SB, word("\u03b7\u03bc\u03c9\u03bd"), h1))))
chk("judgeform", "the form of the judging verb printed at 18:20 stands in two verses of the book, 18:20 and 19:2, in both witness files", "gen_ruling.py folded whole-word sweep of both witness files",
    lambda: (vl(RP, word("\u03b5\u03ba\u03c1\u03b9\u03bd\u03b5\u03bd")) == ["18:20", "19:2"] and vl(SB, word("\u03b5\u03ba\u03c1\u03b9\u03bd\u03b5\u03bd")) == ["18:20", "19:2"], ""))
chk("judgelemma", "extract lemma row G2919 lists the verb in 9 verses of RP, 18:8 among them; rp:Rev.18.20:14, rp:Rev.19.2:8 and rp:Rev.18.8:24 carry G2919", "gen_ruling.py read of W8_word_study.v1.jsonl (lemma row G2919 book_occurrences; strongs of the three word rows)",
    lambda: (all("G2919" in EX[i]["strongs"]["value"] for i in ("rp:Rev.18.20:14", "rp:Rev.19.2:8", "rp:Rev.18.8:24")) and "18.8" in json.dumps(LEM["G2919"]["book_occurrences"]) and re.search(r'"count":\s*9\b', json.dumps(LEM["G2919"]["book_occurrences"])) is not None, json.dumps(LEM["G2919"]["book_occurrences"], ensure_ascii=False)[:260]))
chk("eides", "the second-person seeing verb stands in chapter 17 of Rev_rp.txt at 17:8 17:12 17:15 17:16 17:18", "gen_ruling.py folded whole-word sweep", lambda: eq(vl(RP, word("\u03b5\u03b9\u03b4\u03b5\u03c3"), lambda c, v: c == 17), ["17:8", "17:12", "17:15", "17:16", "17:18"]))
chk("hear", "first-person hearing verb in Rev_rp.txt 17:1-19:11 stands at 18:4 19:1 19:6 only", "gen_ruling.py folded whole-word sweep", lambda: eq(vl(RP, word("\u03b7\u03ba\u03bf\u03c5\u03c3\u03b1"), rng), ["18:4", "19:1", "19:6"]))
chk("see", "first-person seeing verb in Rev_rp.txt 17:1-19:11 stands at 17:3 17:6 18:1 19:11 only", "gen_ruling.py folded whole-word sweep", lambda: eq(vl(RP, word("\u03b5\u03b9\u03b4\u03bf\u03bd"), rng), ["17:3", "17:6", "18:1", "19:11"]))
chk("spirit", "the phrase 'in the Spirit' stands at 1:10 4:2 17:3 21:10 in both witness files", "gen_ruling.py folded word-sequence sweep", lambda: (vl(RP, seq(["\u03b5\u03bd", "\u03c0\u03bd\u03b5\u03c5\u03bc\u03b1\u03c4\u03b9"])) == ["1:10", "4:2", "17:3", "21:10"] == vl(SB, seq(["\u03b5\u03bd", "\u03c0\u03bd\u03b5\u03c5\u03bc\u03b1\u03c4\u03b9"])), ""))
chk("onehour", "the one-hour phrase stands in chapter 18 of Rev_rp.txt at 18:10 18:17 18:19", "gen_ruling.py folded word-sequence sweep", lambda: eq(vl(RP, seq(["\u03bc\u03b9\u03b1", "\u03c9\u03c1\u03b1"]), lambda c, v: c == 18), ["18:10", "18:17", "18:19"]))
chk("v1817", "Rev_rp.txt and Rev_sbl.txt both end a sentence at a full stop after the seventh word of 18:17; rp 17:14 ends at a full stop", "gen_ruling.py token read of the three verse lines",
    lambda: (RP["Rev.18.17"].split()[6].endswith(".") and SB["Rev.18.17"].split()[6].endswith(".") and RP["Rev.17.14"].rstrip().endswith("."), ""))
CODES = {"rp:Rev.18.8:5": "V-FAI-3P", "rp:Rev.18.8:17": "V-FPI-3S", "rp:Rev.18.8:24": "V-AAP-NSM", "rp:Rev.18.7:6": "V-2AAM-2P", "rp:Rev.18.9:1": "V-FAI-3P", "rp:Rev.18.9:3": "V-FDI-3P",
         "rp:Rev.18.21:25": "V-APS-3S", "rp:Rev.18.22:11": "V-APS-3S", "rp:Rev.18.22:22": "V-APS-3S", "rp:Rev.18.22:31": "V-APS-3S", "rp:Rev.18.23:5": "V-2APS-3S", "rp:Rev.18.23:16": "V-APS-3S",
         "sbl:Rev.18.22:11": "V- 3APS-S--", "sbl:Rev.18.22:22": "V- 3APS-S--", "sbl:Rev.18.22:31": "V- 3APS-S--", "sbl:Rev.18.23:16": "V- 3APS-S--", "sbl:Rev.18.23:5": "V- 3AAS-S--", "rp:Rev.18.21:17": "V-FPI-3S",
         "rp:Rev.19.3:1": "ADV", "sbl:Rev.19.3:1": "A- ----ASN-", "rp:Rev.19.3:2": "V-RAI-3S-ATT", "sbl:Rev.19.3:2": "V- 3XAI-P--", "rp:Rev.19.8:1": "V-API-3S", "rp:Rev.19.6:23": "P-1GP",
         "rp:Rev.18.15:9": "V-FDI-3P", "rp:Rev.18.17:25": "V-2AAI-3P", "rp:Rev.19.10:15": "V-PAI-1S", "rp:Rev.18.20:0": "V-PPM-2S", "rp:Rev.18.20:3": "N-VSM"}
chk("codes", "the %d parse codes this ruling cites by word-row id are the extract's values (tier REPORTED in the extract)" % len(CODES), "gen_ruling.py read of W8_word_study.v1.jsonl parse_code.value for each id",
    lambda: (all(code(i) == c for i, c in CODES.items()), "mismatch %s" % ([(i, code(i)) for i, c in CODES.items() if code(i) != c],)))
t188 = [i for i in EX if i.startswith("rp:Rev.18.8:")]
chk("person", "no rp word row of 18:8 carries a second-person parse code", "gen_ruling.py scan of the %d rp word rows of 18:8" % len(t188), lambda: (len(t188) > 20 and not any(re.search(r"-2[SP]$|^P-2|-2[SP]-", code(i) or "") for i in t188), ""))
chk("twins", "rp:Rev.19.3:1 and sbl:Rev.19.3:1 are twins; rp:Rev.19.6:23 and rp:Rev.19.3:2 have no twin", "gen_ruling.py read of twin.value", lambda: (EX["rp:Rev.19.3:1"]["twin"]["value"] == "sbl:Rev.19.3:1" and EX["rp:Rev.19.6:23"]["twin"]["value"] is None and EX["rp:Rev.19.3:2"]["twin"]["value"] is None, ""))
chk("marks", "pmarks_Rev.json: RP paragraph starts at 18:4, 18:21 and 19:11 and none at 18:20; a WEB paragraph start at 18:4; no SBLGNT sign verse at 18:9, 18:10, 18:17 or 18:20; 18:17 not among the differences and 19:6 among them; sign verses at 19:1 to 19:8",
    "gen_ruling.py read of pmarks_Rev.json keys rp_paragraph_starts, web_paragraph_starts, sbl_variant_sites, rp_sbl_differences",
    lambda: (q("rp_paragraph_starts", "Rev.18.4") and q("rp_paragraph_starts", "Rev.18.21") and q("rp_paragraph_starts", "Rev.19.11") and not q("rp_paragraph_starts", "Rev.18.20") and q("web_paragraph_starts", "Rev.18.4")
             and not any(q("sbl_variant_sites", "Rev.18.%d" % v) for v in (9, 10, 17, 20)) and not q("rp_sbl_differences", "Rev.18.17") and q("rp_sbl_differences", "Rev.19.6") and all(q("sbl_variant_sites", "Rev.19.%d" % v) for v in range(1, 9)), ""))
chk("inventory", "rev_device_inventory.json: kai_edothe is in family vision; houtoi_hoi_logoi is in family closure_control; TRUE_WORDS_PAIRS are 21:5 and 22:6 only; AMEN_PAIRS holds 19:4; WOE_PAIRS holds 18:10, 18:16, 18:19",
    "gen_ruling.py read of rev_device_inventory.json by key name",
    lambda: (findkey(INV, "kai_edothe")["family"] == "vision" and findkey(INV, "houtoi_hoi_logoi")["family"] == "closure_control" and findkey(INV, "TRUE_WORDS_PAIRS") == [[21, 5], [22, 6]] and [19, 4] in findkey(INV, "AMEN_PAIRS")
             and all(x in findkey(INV, "WOE_PAIRS") for x in ([18, 10], [18, 16], [18, 19])), "kai_edothe=%s houtoi=%s tw=%s" % (str(findkey(INV, "kai_edothe"))[:80], str(findkey(INV, "houtoi_hoi_logoi"))[:80], findkey(INV, "TRUE_WORDS_PAIRS"))))
bad = [c for c in CH if not c["ok"]]
if bad:
    for c in bad:
        print("CHECK FAILED", c["key"], "|", c["detail"])
    sys.exit(3)
ID1P = ", ".join(i for i in sorted(EX, key=lambda x: int(x.split(":")[-1])) if i.startswith("rp:Rev.19.7:") and (code(i) or "").endswith("-1P"))
ID3S = ", ".join(i for i in sorted(EX, key=lambda x: int(x.split(":")[-1])) if i.startswith("rp:Rev.19.7:") and (code(i) or "").startswith("V-") and (code(i) or "").endswith("-3S"))

lines = raw.decode("utf-8").split("\n")
rows = [json.loads(l) for l in lines if l.strip()]
ST = {r["decision_id"]: json.loads(json.dumps(r)) for r in rows}
LAND = {r["decision_id"]: r for r in rows}
FIND, ORDER = {}, []
for L in ("L1", "L1F", "L2", "L2O"):
    for f in LJ[L]["findings"]:
        FIND[f["id"]] = (L, f)
        ORDER.append(f["id"])
ERR, CORR = [], []
SRA, BR, REFS, SIG, DN = "strongest_rejected_alternative", "boundary_rationale", "boundary_evidence_refs", "observed_substrate_signals", "device_notes"
def cs(rid, field, old, new, frm, reason):
    cur = ST[rid][field]
    if not isinstance(cur, str) or cur.count(old) != 1:
        ERR.append("corr %d %s %s: old count %s" % (len(CORR) + 1, rid, field, cur.count(old) if isinstance(cur, str) else "notstr"))
        return
    ST[rid][field] = cur.replace(old, new, 1)
    CORR.append({"n": len(CORR) + 1, "row_id": rid, "field": field, "old": old, "new": new, "from_findings": frm, "reason": reason})
def cl(rid, field, old, new, frm, reason):
    cur = ST[rid][field]
    hits = [i for i, x in enumerate(cur) if old in x]
    if len(hits) != 1 or cur[hits[0]].count(old) != 1:
        ERR.append("corr %d %s %s: list hits %s" % (len(CORR) + 1, rid, field, hits))
        return
    nw = list(cur)
    nw[hits[0]] = cur[hits[0]].replace(old, new, 1)
    ST[rid][field] = nw
    CORR.append({"n": len(CORR) + 1, "row_id": rid, "field": field, "old": list(cur), "new": nw, "from_findings": frm, "reason": reason})
G198 = " ".join(RP["Rev.19.8"].split()[:3])
if G198 not in RP["Rev.19.8"] or G198 not in LAND["W8-011"][BR]:
    ERR.append("G198 slice not in rp 19:8 or not in the row's own quotation")
E7 = FIND["L1F-W8-007"][1]["exact_correction"]
cs("W8-001", SRA, ", binding both halves to one figure (MEASURED).", " (MEASURED). That recurrence binds both halves to one figure (INFERRED).", ["L1-W8-001", "L1F-W8-001"],
   "The count of the stem keeps MEASURED; the reading that it binds both halves to one figure gets its own sentence under INFERRED (§8 rule 3). Re-measured: the stem stands at 17:1, 17:2, 17:4 and 17:5 inside the row. L1F-W8-001's exact text.")
cl("W8-001", REFS, "inside the one showing that the harlot stem binds per m_w8.py (MEASURED)", "a verse where m_w8.py finds the harlot stem (MEASURED)", ["L2O-W8-001"],
   "The entry keeps the measured fact (the stem stands at 17:4, re-measured) and drops the reading, which correction 1 tiers in the rival paragraph. Whole-list replacement; one entry changed.")
cs("W8-002", SRA, " That span would run to twelve verses, past the three to nine that book_strategy_Rev.md gives as guidance (REPORTED).", "", ["L1-W8-002", "L1F-W8-002", "L2-W8-001", "L2O-W8-002"],
   "A verse count is a barred reason (§8 rule 14: 'Length and balance are never reasons'); the sentence is struck whole. L2-W8-001's exact text.")
cs("W8-003", BR, " and 22:10 in the book (MEASURED).", " and 22:10 in the book as RP prints it (MEASURED). At 21:5 and 22:6 Rev_sbl.txt does not print that formula (EXTRACTED).", ["L2-W8-002"],
   "The eight-verse list is RP's; Rev_sbl.txt lacks the formula at 21:5 and 22:6 (re-measured in both files). The witness is named and the SBLGNT fact gets its own sentence and tier.")
cs("W8-004", SRA, "It is not taken because the speaker changes at 18:4 from the descending angel to a voice from heaven, the seer reports a fresh hearing there, and pmarks_Rev.json records a paragraph mark at that verse (EXTRACTED).",
   "It is not taken because the speaker changes at 18:4 from the descending angel to a voice from heaven and the seer reports a fresh hearing there (INFERRED). pmarks_Rev.json records an RP pilcrow at 18:4 (EXTRACTED).", ["L1-W8-004", "L1F-W8-004", "L2-W8-003", "L2O-W8-003"],
   "The two readings (the speaker changes; a fresh hearing) move from EXTRACTED to INFERRED; the mark is named as an RP pilcrow at 18:4 in a sentence of its own, so it informs and is no reason (§2 ruling 5; §8 rules 3 and 9). Re-measured: 18:4 is an RP paragraph start and also a WEB one.")
cs("W8-005", SRA, "because such a row would run to seventeen verses and because book_strategy_Rev.md", "because book_strategy_Rev.md", ["L1-W8-005", "L1F-W8-005", "L2-W8-004", "L2O-W8-004"],
   "A verse count is a barred reason (§8 rule 14); the strategy's division of the laments by their refrains stays as the reason. L1F-W8-005's exact text.")
cl("W8-005", SIG, "third-person turn at 18:9 (verse after)", "new subject at 18:9 (verse after)", ["L1F-W8-006", "L2-W8-005", "L2O-W8-005"],
   "No turn of grammatical person stands at 18:8/18:9: third-person futures stand on both sides (extract parse codes, REPORTED). The signal there is a new subject. L2O-W8-005's exact text. Whole-list replacement; one item changed.")
cs("W8-006", BR, E7["old"], E7["new"], ["L1-W8-006", "L1F-W8-007", "L2-W8-007", "L2O-W8-006"],
   "18:8 holds no second-person form, and 18:9 changes the subject and not the person (extract parse codes, REPORTED). L1F-W8-007's exact text, copied by script from the lens file; it adds no ref token and no Greek the row did not already quote.")
cl("W8-006", SIG, "change of person at 18:9", "new subject at 18:9", ["L1-W8-007", "L1F-W8-008", "L2-W8-008", "L2O-W8-007"],
   "Same fact as correction 8, at its second place in the row. The exact text of L2-W8-008 and L2O-W8-007. Whole-list replacement; one item changed.")
cs("W8-007", SRA, "and its larger part, from", "and its second sentence, from", ["L1-W8-009", "L1F-W8-009", "L2-W8-010"],
   "A proportion ('its larger part') is a barred reason (§8 rule 14). Rev_rp.txt prints a full stop after the seventh word of 18:17 and a second sentence that opens with the third group (re-measured). L1F-W8-009's exact text.")
cs("W8-008", SRA, "counts the verb of judging of 18:20 in two verses, 18:20 and 19:2, which ties 18:20 forward to the acclamation (MEASURED).",
   "counts the form of the verb of judging printed at 18:20 in two verses, 18:20 and 19:2 (MEASURED). That shared form ties 18:20 forward to the acclamation (INFERRED). Another form of that verb stands at 18:8, in the speech of the voice of 18:4 (INFERRED).", ["L1-W8-010", "L1F-W8-011", "L2-W8-011"],
   "The two-verse count is true of the form printed at 18:20 and false of the verb, which the extract's lemma row lists in nine verses; the reading drawn from the count gets INFERRED; the other form at 18:8 is disclosed as the row's own reading of the bytes (a grammatical label in a row is INFERRED, §8 rule 3).")
cs("W8-009", BR, "heaps up negated futures with the phrase", "heaps up negated subjunctives with the phrase", ["L2-W8-013", "L2O-W8-008"],
   "The verbs after the double negative in 18:21-18:23 carry aorist subjunctive parse codes in both editions (REPORTED); none is a future. L2-W8-013's exact text.")
cl("W8-009", REFS, "the repeated negated future (INFERRED)", "the repeated negated subjunctive (INFERRED)", ["L2-W8-014"], "Same label as correction 12, in the refs entry at rp:Rev.18.22. L2-W8-014's exact text. Whole-list replacement; one entry changed.")
cl("W8-009", SIG, "negated-future series 18:21-18:23", "negated-subjunctive series 18:21-18:23", ["L2-W8-015"], "Same label as correction 12, in the signal list. L2-W8-015's exact text. Whole-list replacement; one item changed.")
cs("W8-011", BR, " and 19:6 within 19:1-19:8 (MEASURED).", " and 19:6 within 19:1-19:8 as RP prints it (MEASURED). At 19:6 Rev_sbl.txt prints no such possessive (EXTRACTED).", ["L2-W8-018"],
   "The three-verse count is RP's; Rev_sbl.txt prints the possessive at 19:1 and 19:5 only within 19:1-19:8 (re-measured in both files). The witness is named and the SBLGNT fact gets its own sentence and tier.")
cl("W8-011", REFS, " with its gloss ends the hymn, per rev_device_inventory.json (EXTRACTED)", " with its gloss, which the row reads as closing the hymn (INFERRED)", ["L1-W8-013"],
   "rev_device_inventory.json lists kai_edothe in its vision family and says nothing of a hymn's end (re-read); that the formula closes the hymn is the row's reading and carries INFERRED. L1-W8-013's exact text. Whole-list replacement; one entry changed.")
cs("W8-011", DN, "The speech has two possible endings, at 19:7/19:8 or at 19:8/19:9, and the row takes the later one (INFERRED).",
   "The speech has two possible endings, at 19:7/19:8 or at 19:8/19:9, and the row takes the later one (INFERRED).\nThe signal for the earlier ending is the third-person verb at the head of 19:8, " + G198 + " (rp:Rev.19.8), after the first-person plural verbs of 19:7, and the signal for the later ending is the speech formula turned to the seer at 19:9 (INFERRED).",
   ["L1-W8-014", "L1F-W8-012"], "§8 rule 6: where two endings remain possible, name the signal for each. L1F-W8-012's text with 'narrative verb' changed to 'third-person verb', so the open question is not prejudged; the Greek is sliced by script from Rev_rp.txt 19:8 and is the row's own quotation.")
if ERR:
    for e in ERR:
        print("CORRECTION ERROR", e)
    sys.exit(4)
changed = {c["row_id"] for c in CORR}
ol = []
for l in lines:
    if l.strip():
        rid = json.loads(l)["decision_id"]
        ol.append(json.dumps(ST[rid], ensure_ascii=False) if rid in changed else l)
    else:
        ol.append(l)
cb = "\n".join(ol).encode("utf-8")
os.makedirs(W + "\\corrected", exist_ok=True)
wr(W + "\\corrected\\W8_rows.jsonl", cb)
AFTER = sha(cb)

# ---------------- rulings ----------------
R14 = "book_strategy_Rev.md §8 rule 14 says 'Length and balance are never reasons', and §6 Granularity says 'length and balance license nothing' and offers three to nine verses 'As guidance only'."
GH = "My sweep of Rev_rp.txt finds the harlot stem at 17:1, 17:2, 17:4 and 17:5 inside the row, as the row says (and at 17:15, 17:16, 18:3, 18:9 and 19:2 outside it). That list is a count and is MEASURED; 'binding both halves to one figure' is a reading drawn from it, and §8 rule 3 gives a reading its own tier word."
GM = "pmarks_Rev.json lists Rev.18.4 under rp_paragraph_starts and also under web_paragraph_starts, so 'a paragraph mark' did not say which mark was meant; §8 rule 9 forbids conflating an RP pilcrow with a WEB paragraph start, and §2 ruling 5 says WEB paragraphing never drives or corroborates while an RP pilcrow informs and never decides."
GM2 = " Correction 5 names the mark as an RP pilcrow at 18:4 and moves it out of the 'because' clause into its own sentence, so that it informs and is no reason. The 18:3/18:4 seam does not rest on the mark: a first-person hearing verb and a new speaker stand at 18:4 (my sweep; AUDITION 18:4 in the inventory)."
GP = "In the word-study extract (parse codes REPORTED, src A:REV.csv) the finite verbs of 18:8 are rp:Rev.18.8:5 (V-FAI-3P) and rp:Rev.18.8:17 (V-FPI-3S), and no word row of 18:8 carries a second-person code; the last second-person verb before the seam is rp:Rev.18.7:6 (V-2AAM-2P); 18:9 opens with rp:Rev.18.9:1 (V-FAI-3P) and rp:Rev.18.9:3 (V-FDI-3P). Third-person futures stand on both sides of 18:8/18:9, so the grammatical person does not change there; what 18:9 brings is a new subject, the kings of the earth."
GP2 = " The seam is kept on other grounds (the strategy's division of P30 and the new subject), written out in seam_decision_18_8_18_9."
G17 = "Rev_rp.txt prints two sentences in 18:17: the first ends at a full stop after its seventh word and completes the merchants' cry of 18:16, and the second opens with the shipmasters and runs on into 18:18. Rev_sbl.txt divides the verse at the same word, and pmarks_Rev.json records neither a sign nor a difference at 18:17, so no edition difference bears on the point."
GJ = "The form printed at rp:Rev.18.20:14 stands in two verses of the book, 18:20 and 19:2, in both editions (my sweep), so the count is right for that form. The row, though, said 'the verb of judging of 18:20' stands in two verses, and the extract's lemma row G2919 lists that verb in nine verses of RP (6:10, 11:18, 16:5, 18:8, 18:20, 19:2, 19:11, 20:12, 20:13), one of them rp:Rev.18.8:24 (V-AAP-NSM) inside the speech of the voice of 18:4. The count is true of one inflected form and false of the verb, and 'which ties 18:20 forward to the acclamation' is a reading that stood under MEASURED."
GJ2 = " Correction 11 limits the count to the form, gives the reading its own sentence under INFERRED, and discloses the other form at 18:8, which is evidence for the rival the sentence describes. No edge of the row moves on this; where 18:20 belongs is in seam_decision_18_19_18_20."
GS = "After the double negative the verbs of 18:21-18:23 are, in the extract (REPORTED, src A:REV.csv), rp:Rev.18.21:25, rp:Rev.18.22:11, rp:Rev.18.22:22, rp:Rev.18.22:31 and rp:Rev.18.23:16, all V-APS-3S, and rp:Rev.18.23:5, V-2APS-3S: aorist subjunctives, none a future. The SBLGNT twins are subjunctive too (V- 3APS-S--), with sbl:Rev.18.23:5 coded aorist active subjunctive (V- 3AAS-S--); the only future nearby is the un-negated rp:Rev.18.21:17 (V-FPI-3S). So 'negated future' names a tense that neither edition's parsing gives these forms."
GS2 = " The boundary does not rest on the label or on the one word the editions parse differently (18:23:5): the row's edges rest on the new participant with narrative verbs at 18:21 and the hearing formula at 19:1, and both editions agree on the mood."
GK = "rev_device_inventory.json lists kai_edothe in its vision family, with 19:8 among its verses, and says nothing about a hymn's end. The refs entry said the formula 'with its gloss ends the hymn, per rev_device_inventory.json (EXTRACTED)': a reading of the row's own, stated at a file's tier (§8 rule 3)."
GE = "§8 rule 6 says that where two endings of a speech remain possible the row must 'say so and name the signal for each'. W8-011 said so ('at 19:7/19:8 or at 19:8/19:9') and named no signal for either in that place. The signals are in the bytes: 19:8 opens with a third-person verb, rp:Rev.19.8:1 (V-API-3S), after the first-person plural verbs of 19:7 (" + ID1P + "), and 19:9 opens with a speech formula turned to the seer."
GQ = "The possessive the row counts stands in Rev_rp.txt at 19:1, 19:5 and 19:6 within 19:1-19:8 and in Rev_sbl.txt at 19:1 and 19:5 only (my sweep of both files); rp:Rev.19.6:23 (P-1GP) has no twin in the extract, and pmarks_Rev.json lists 19:6 among its differences. The row gave the three-verse count as found 'within 19:1-19:8' and named no witness, at a verse where the editions differ on that very word."
GF = "My sweep finds the three-word formula in Rev_rp.txt at 10:9, 17:15, 19:9, 19:10, 21:5, 22:6, 22:9 and 22:10, the row's eight verses, and in Rev_sbl.txt at the same verses except 21:5 and 22:6. The row said 'in the book' and named no witness, so its list read as true of both editions when it is RP's."
G9 = "§8 rule 9 asks a row to disclose the RP pilcrow on its first verse, each interior one and the one on the verse after its last, and to 'say what you conclude from each separately'. pmarks_Rev.json has RP paragraph starts at 18:4, 18:21 and 19:11 in this part's range (re-read)."
G9b = " Adding the missing sentence changes no fact, and it would be the writer's own judgement, which I cannot supply as an exact correction; OW-40 sends wording that changes no fact to the end review."
S9 = "One class ruling for the book on whether a bare, true disclosure meets rule 9 when the row draws nothing from the mark; or a writer's one-line conclusion for each mark."
GD = "t3_ruling_t3b.json writer_brief_bindings[1] allows a denial only as 'no pilcrow', 'no RP pilcrow', 'no WEB paragraph', 'no SBL sign', 'no critical sign' or '<mark> is absent'. W8-006 device_notes writes 'no SBLGNT sign'. The fact is right: pmarks_Rev.json records no sign verse at 18:9 or 18:10 (re-read). Only the spelling of the bound form differs, and replacing it changes no fact, so OW-40 routes it to the end review and not to a correction. No edge rests on it."
SD = "A class ruling on whether 'no SBLGNT sign' is an accepted spelling of the bound form 'no SBL sign'; if it is not, one mechanical replacement across the book."
G3 = "A parse disagreement: the identical form at 19:3 is coded ADV on the RP side (rp:Rev.19.3:1, src A:REV.csv) and A- ----ASN- on the SBLGNT side (sbl:Rev.19.3:1, src B:87-Re-morphgnt.txt); the two word rows are twins (rule W1). Neither code is a nominative, so neither parsing makes the word the subject of the verb that follows, which is singular in RP (rp:Rev.19.3:2, V-RAI-3S-ATT) and plural in SBLGNT (sbl:Rev.19.3:2, V- 3XAI-P--; the two verb rows are not twins because the editions print different forms). The WEB's 'A second said' reads the word as a subject; the row quotes RP, discloses the WEB wording as rule 10 asks, and says the question 'stays open'."
S3 = "The end review's handling of the parse disagreement at rp:Rev.19.3:1 / sbl:Rev.19.3:1. If either code is accepted the word is not a subject, and the row's note could then say that a second speaker rests on the WEB's rendering and not on the Greek."
W3 = "The owner's rule sends every disagreement between the two editions' parsings to the end review, and a row may not cite the layer (§8 rule 3: no morphology layer is staged for writers), so I install no text. No boundary rests on the word: it lies inside W8-010, whose edges are the hearing formula at 19:1 and the amen of 19:4."
RUL = {}
def R(fid, disp, ref, reason, what=None, why=None, settle=None):
    RUL[fid] = {"disp": disp, "ref": ref, "reason": reason, "what": what, "why": why, "settle": settle}
def E(fid, what, why, settle):
    R(fid, "for_fable_end_review", None, what + " " + why + " What would settle it: " + settle, what, why, settle)
C = "correction"
R("L1-W8-001", C, "correction 1", GH + " Correction 1 closes the count at its tier word and puts the reading in its own sentence under INFERRED. This lens's longer replacement is not installed: it cites the lens's own script inside a row, and the row's list is confined to its span and is true there. No edge of the row rests on the sentence. L1F-W8-001 shares this ground.")
R("L1F-W8-001", C, "correction 1", GH + " Correction 1 installs this lens's exact text, which matched once in the field: the count keeps MEASURED and the reading gets INFERRED. No edge of the row rests on the sentence; it stands in the rival paragraph. L1-W8-001 shares this ground.")
R("L2O-W8-001", C, "correction 2", "The refs entry at rp:Rev.17.4 said the verse lies 'inside the one showing that the harlot stem binds per m_w8.py (MEASURED)'. That the stem stands at 17:4 is a count, and my sweep of Rev_rp.txt confirms it; that the stem binds the showing is a reading, and §8 rule 3 gives a reading its own tier word. Correction 2 keeps only the measured fact in the entry and leaves the reading to the rival paragraph, where correction 1 tiers it INFERRED. The lens's two-tier parenthesis is not used because it would leave an inference inside an entry tagged ANCHOR. The entry anchors a verse inside the row and no edge rests on it. L2 raised nothing here; that difference is ruled in layer_rulings.")
R("L1-W8-002", C, "correction 3", "The rival paragraph rejected the one-row reading 17:7-17:18 first because 'That span would run to twelve verses, past the three to nine' of the guidance. The count is right, but " + R14 + " A verse count is therefore a barred reason, and correction 3 strikes the sentence whole. What is left to carry the split is the speech formula renewed at the head of 17:15; whether that is enough is ruled under L1-W8-003 and written out in seam_decision_17_14_17_15. L1F-W8-002, L2-W8-001 and L2O-W8-002 share this ground.")
R("L1F-W8-002", C, "correction 3", "The sentence 'That span would run to twelve verses, past the three to nine that book_strategy_Rev.md gives as guidance (REPORTED)' is the first reason W8-002 gives against the rival 17:7-17:18. " + R14 + " The count is right and its use as a reason is what the strategy bars, so correction 3 strikes the sentence; the words left around it read exactly as this lens proposed. L1-W8-002, L2-W8-001 and L2O-W8-002 share this ground.")
R("L2-W8-001", C, "correction 3", "W8-002 rejects the rival 17:7-17:18 on a verse count ('twelve verses, past the three to nine'). " + R14 + " Correction 3 installs this lens's exact text: the sentence is struck and nothing is put in its place. The lens adds that the only Greek signal at 17:14/17:15 is the renewed formula with no named subject; my sweep confirms the formula stands at the head of 17:15 in both editions, and that signal is weighed in seam_decision_17_14_17_15. L1-W8-002, L1F-W8-002 and L2O-W8-002 share this ground.")
R("L2O-W8-002", C, "correction 3", "W8-002 rejects the rival 17:7-17:18 partly because the span 'would run to twelve verses'. " + R14 + " A verse count cannot be a reason for or against a row, so correction 3 strikes the sentence whole; the same words are struck that this lens named, with the space before them rather than after. The seam itself is ruled in seam_decision_17_14_17_15. L1-W8-002, L1F-W8-002 and L2-W8-001 share this ground.")
R("L1-W8-003", "dismissed", None, "I weighed the concern and keep the seam. For one row: 17:14 and 17:15 are spoken by one speaker to one hearer, the verb 'you saw' runs through 17:8, 17:12, 17:15, 17:16 and 17:18 (my sweep of Rev_rp.txt), §6's table gives 17:7-17:18 as its example of an interpretation, and none of rule 6's end signals stands at 17:14. For the seam: a speech formula stands again at the head of 17:15 in Rev_rp.txt and in Rev_sbl.txt alike (my sweep), 17:14 ends at a full stop, and the strategy's device-onset rule (§2) lets a formula at the head of its verse open a row after a completed speech, as it does by name at 19:9. §6's '17:7-17:18' shows where the type occurs and prescribes no row, and §7 says none is pre-decided. Both rows carry medium_low and name the merge as their rival, and the one barred reason for the split is struck (correction 3). The split has a Greek signal and breaks no rule, so I order no merge. Full weighing, and what would change it, in seam_decision_17_14_17_15. L1F-W8-003 shares this ground.")
R("L1F-W8-003", "dismissed", None, "This lens shows what binds the two rows: 17:16 takes up the ten horns of 17:12 again, and one speaker addresses one hearer from 17:7 to 17:18. That is a fair case for one row, and it is why both rows carry medium_low and name the merge as their rival. The seam is kept on one Greek signal that both editions print: the speech formula renewed at the head of 17:15 (my sweep: Rev_rp.txt and Rev_sbl.txt both have it there). The strategy's device-onset rule (§2) allows a formula at the head of its verse to open a row after a completed speech and names 19:9 as such a place; §6's '17:7-17:18' is an example of the type, and §7 pre-decides nothing. The lens itself says the rows 'may stand'. With the verse-count reason struck (correction 3) the split rests on the formula alone, and seam_decision_17_14_17_15 says so and says what would change it. L1-W8-003 shares this ground.")
R("L1-W8-004", C, "correction 5", GM + GM2 + " The lens's added sentence quoting ruling 5 is not installed: once the pilcrow no longer stands as a reason, the row needs no rule quoted at it. L1F-W8-004, L2-W8-003 and L2O-W8-003 share this ground.")
R("L1F-W8-004", C, "correction 5", GM + GM2 + " This lens's three-word replacement ('records an RP pilcrow at') is inside correction 5's text; the verse is named instead of 'that verse' because t3_ruling_t3b.json binding I01 asks for the verse number beside an RP claim. L1-W8-004, L2-W8-003 and L2O-W8-003 share this ground.")
R("L2-W8-003", C, "correction 5", GM + " The lens adds a tier point: one tier word, EXTRACTED, stood over three reasons, two of which (the speaker changes; the seer reports a fresh hearing) are readings and not file facts. Correction 5 gives those two INFERRED and leaves EXTRACTED on the file fact alone, in its own sentence." + " The 18:3/18:4 seam does not rest on the mark: a first-person hearing verb and a new speaker stand at 18:4. L1-W8-004, L1F-W8-004 and L2O-W8-003 share the ground about the mark.")
R("L2O-W8-003", C, "correction 5", GM + GM2 + " This lens's replacement ('records an RP pilcrow at') is inside correction 5's text. L1-W8-004, L1F-W8-004 and L2-W8-003 share this ground.")
GL5 = "W8-005 rejected the single row 18:4-18:20 'because such a row would run to seventeen verses and because book_strategy_Rev.md divides the laments into rows by their woe refrains'. The first reason is a verse count; " + R14 + " The second reason is the strategy's own (§6: the three laments 'which their woe refrains (18:10 18:16 18:19) divide into rows and not into parents') and stands without the first. Correction 6 strikes the count and keeps the strategy's division."
R("L1-W8-005", C, "correction 6", GL5 + " L1F-W8-005, L2-W8-004 and L2O-W8-004 share this ground.")
R("L1F-W8-005", C, "correction 6", GL5 + " Correction 6 installs this lens's exact text. L1-W8-005, L2-W8-004 and L2O-W8-004 share this ground.")
R("L2-W8-004", C, "correction 6", GL5 + " The lens adds that no speech formula stands at 18:9, so the Greek does not end the voice of 18:4 there and the count 'is doing work'. That is so (my sweep finds no first-person hearing or seeing verb between 18:4 and 19:1), and with the count gone the seam rests on the strategy's division and the new subject; seam_decision_18_8_18_9 says so. L1-W8-005, L1F-W8-005 and L2O-W8-004 share the ground about the count.")
R("L2O-W8-004", C, "correction 6", GL5 + " The words struck are the ones this lens named. L1-W8-005, L1F-W8-005 and L2-W8-004 share this ground.")
R("L1F-W8-006", C, "correction 7", GP + " W8-005's signal 'third-person turn at 18:9 (verse after)' therefore names a turn of person that is not at its close seam. Correction 7 replaces it with 'new subject at 18:9 (verse after)'; this lens's 'new group as subject' says the same and the shorter wording was installed. The lens is right that the unbroken futures are evidence for the rival that runs the voice of 18:4 on." + GP2 + " L2-W8-005 and L2O-W8-005 share this ground.")
R("L2-W8-005", C, "correction 7", GP + " The signal 'third-person turn at 18:9 (verse after)' is true of the person of 18:9's verbs and false as a turn, since 18:8 is third person already. Correction 7 replaces it with 'new subject at 18:9 (verse after)'; this lens's wording added 'with third-person futures', which a signal label does not need." + GP2 + " L1F-W8-006 and L2O-W8-005 share this ground.")
R("L2O-W8-005", C, "correction 7", GP + " The signal 'third-person turn at 18:9 (verse after)' names a change of person the Greek does not make at 18:8/18:9. Correction 7 installs this lens's exact text, 'new subject at 18:9 (verse after)'." + GP2 + " L1F-W8-006 and L2-W8-005 share this ground.")
R("L1-W8-006", C, "correction 8", GP + " A change of grammatical person is one of rule 6's end signals, and W8-006 claimed it as its onset signal ('addressed in the second person', 'a change of person'); the seam does not have it. Correction 8 removes the first phrase and replaces the second with a new subject whose verbs stay in the third person. This lens's own replacement would add a quotation from 18:7; L1F-W8-007's was installed because it adds no ref token and no Greek the row had not already quoted." + GP2 + " L1F-W8-007, L2-W8-007 and L2O-W8-006 share this ground.")
R("L1F-W8-007", C, "correction 8", GP + " W8-006 said of 18:8 'addressed in the second person' and of 18:9 'a change of person'; neither is in the Greek at this seam, and a change of person is a rule 6 end signal the seam cannot claim. Correction 8 installs this lens's exact text, copied by script from the lens file; its `old` matched once." + GP2 + " L1-W8-006, L2-W8-007 and L2O-W8-006 share this ground.")
R("L2-W8-007", C, "correction 8", GP + " So the one grammatical signal W8-006 offered for its onset is not in the Greek. Correction 8 removes it. This lens's replacement states the same facts; L1F-W8-007's was installed because it changes the fewest words and keeps the row's sentence frame." + GP2 + " L1-W8-006, L1F-W8-007 and L2O-W8-006 share this ground.")
R("L2O-W8-006", C, "correction 8", GP + " W8-006 offered 'a change of person' as its seam signal, and that signal is absent; only the new subject remains. Correction 8 says so. This lens's replacement cites the word-study extract inside the row; §8 rule 3 says no morphology layer is staged for writers and a grammatical label in a row is INFERRED, so the row text does not cite the layer and the layer check stays in this ruling." + GP2 + " L1-W8-006, L1F-W8-007 and L2-W8-007 share this ground.")
GP9 = " W8-006's signal 'change of person at 18:9' repeats in the signal list the claim that correction 8 removes from the rationale. Correction 9 replaces it with 'new subject at 18:9'."
R("L1-W8-007", C, "correction 9", GP + GP9 + " This lens's 'new subject with verbs of weeping at 18:9' says the same; the shorter label was installed." + GP2 + " L1F-W8-008, L2-W8-008 and L2O-W8-007 share this ground.")
R("L1F-W8-008", C, "correction 9", GP + GP9 + " This lens's 'new group as subject at 18:9' says the same; the shorter label was installed." + GP2 + " L1-W8-007, L2-W8-008 and L2O-W8-007 share this ground.")
R("L2-W8-008", C, "correction 9", GP + GP9 + " The text installed is this lens's and L2O-W8-007's." + GP2 + " L1-W8-007, L1F-W8-008 and L2O-W8-007 share this ground.")
R("L2O-W8-007", C, "correction 9", GP + GP9 + " The text installed is this lens's and L2-W8-008's." + GP2 + " L1-W8-007, L1F-W8-008 and L2-W8-008 share this ground.")
E("L1-W8-008", GD, "L2-W8-009 shares this ground.", SD)
E("L2-W8-009", GD, "L1-W8-008 shares this ground.", SD)
R("L1-W8-009", C, "correction 10", G17 + " W8-007 said all of 18:17 goes with the next row because 'its larger part' belongs to the third group: a proportion, which rule 14 bars ('Length and balance are never reasons'). Correction 10 replaces the proportion with the sentence division the bytes show ('its second sentence'). This lens's replacement also cites the strategy's refrain division; that ground is true and is what decides the seam, and it is recorded in seam_decision_18_16_18_17 rather than added to the row. L1F-W8-009 and L2-W8-010 share this ground.")
R("L1F-W8-009", C, "correction 10", G17 + " W8-007 argued which side the undivided verse joins from the size of its parts ('its larger part'), and §8 rule 14 says 'Length and balance are never reasons'. Correction 10 installs this lens's exact text, 'its second sentence', which states the division Rev_rp.txt prints. The seam is kept; seam_decision_18_16_18_17. L1-W8-009 and L2-W8-010 share this ground.")
R("L2-W8-010", C, "correction 10", G17 + " The lens is right on each point: the first sentence of 18:17 completes the cry of 18:16, the other two laments keep their one-hour clause in the refrain verse (my sweep: the phrase stands at 18:10, 18:17, 18:19), and 'its larger part' is a reason of length, barred by rule 14. Correction 10 removes the length reason. The lens's uncited signal is confirmed in the extract: the third group's verb rp:Rev.18.17:25 is an aorist (V-2AAI-3P) where the merchants' rp:Rev.18.15:9 is a future (V-FDI-3P); it supports the row's reading of the second sentence and is recorded in the seam decision, not written into the row. The Greek does not settle which verse seam is better, and the seam is kept on the strategy's refrain division: seam_decision_18_16_18_17. L1-W8-009 and L1F-W8-009 share the ground about 'larger part'.")
E("L1F-W8-010", "Whether 18:20 belongs with the third lament (the row's choice), stands alone, or resumes the voice of 18:4. W8-008's stated reason against a one-verse row is that 18:20 'would stand outside the one-verse candidates listed', but §6 Granularity calls those candidates 'each to be argued and none prescribed', so the list alone does not exclude 18:20. The row's other reason is confirmed: no speech formula stands at 18:20 (no first-person hearing or seeing verb between 18:4 and 19:1 in my sweep, and the row's own statement that 18:20 lacks a speech formula), and RP's pilcrow is at 18:21, not 18:20.",
  "The placement turns on who speaks 18:20 and how far the voice of 18:4 runs, which §7 lists as open ('18:4-18:24, how far the voice of 18:4 runs'; '18:20 and 18:21 at the end of the laments'). That is a divided reading; a BOSS ruling may not adjudicate one or move a seam. The row is rated low and names both rivals, so it misleads no one meanwhile. The weighing is in seam_decision_18_19_18_20.",
  "An end-review ruling on the speaker of 18:20; or a strategy revision that either admits 18:20 as a one-verse candidate, attaches it to 18:21-18:24, or says the call to rejoice closes the third lament.")
R("L1-W8-010", C, "correction 11", GJ + GJ2 + " This lens's replacement would add that the tie crosses the parent seam and 'moves no edge of the row'; that is true (no row straddles 18:24/19:1) but it is argument the writer did not make, and the row's missing answer to this rival belongs to the open question of 18:20. L1F-W8-011 and L2-W8-011 share this ground.")
R("L1F-W8-011", C, "correction 11", GJ + GJ2 + " This lens's tier split ('That shared verb form ties 18:20 forward to the acclamation (INFERRED)') is inside correction 11 nearly word for word. L1-W8-010 and L2-W8-011 share this ground.")
R("L2-W8-011", C, "correction 11", GJ + GJ2 + " This lens's replacement kept the reading under MEASURED and credited m_w8.py with a count of 'seven more verses' that I cannot confirm that script made, so correction 11 uses separate sentences with their own tiers. L1-W8-010 and L1F-W8-011 share this ground.")
R("L1-W8-011", "dismissed", None, "The lens is right about the bytes: no first-person seeing verb stands in 18:4-18:24 (the last is at 18:1) and the hearing verb stands only at 18:4 (my sweep). But §6's list of unit types is closed (§8 rule 14: 'unit_type comes from the list of §6'), and no other type fits 18:21-18:24 better. audition is 'a report of what was heard where no vision formula governs', and what 18:21 narrates is an act, an angel lifting and throwing a stone, before any words; prophetic_act is 'an act the seer is told to perform', and this act is the angel's; proclamation is tied to P04 to P10; dirge is 'the laments over the city', and this is an angel's act and saying, not a lament of the three groups. vision_report, 'a first-person report of what was seen', is the nearest, loosely: the act is something seen though no seeing verb introduces it. The lens offered no other type, the row is medium_low, and no edge rests on the type. The gap in the list (a narrated act with no seeing or hearing verb) is recorded in unresolved_uncertainty for the strategy's next version.")
R("L1-W8-012", "dismissed", None, "I weighed the concern and keep the seam at 19:4/19:5. Against it: §7 calls 19:1-19:8 the hardest hymn passage because its four speech introductions (19:1 19:4 19:5 19:6) 'make four turns in one scene', and §2 ruling 3 keeps a hymn in the row of the scene it answers. For it: two of rule 6's three end signals stand exactly here, 'an amen or a response by another group' at 19:4 (AMEN_PAIRS holds 19:4 in rev_device_inventory.json, re-read) and 'a narrative verb with a new subject' at 19:5, where a voice comes out from the throne; and each row opens at a speech-introduction verse (19:1; 19:5), as rule 6 asks of a hymn row. §7 says none of these is pre-decided. The lens says the amen is 'the split's one rule-6 signal'; the new subject with its narrative verb at 19:5 is a second. Both rows are medium_low and W8-010 names the one-row reading as its rival. Nothing is wrong enough to order a merge. Full weighing in seam_decision_19_4_19_5.")
R("L1-W8-013", C, "correction 16", GK + " Correction 16 installs this lens's exact text: the entry now says the row reads the formula and its gloss as closing the hymn, under INFERRED. The close edge 19:8/19:9 does not rest on this entry alone: the next row opens on the speech formula at the head of 19:9. Whether 19:8 is still the hymn is left open (seam_decision_19_8_19_9).")
R("L1-W8-014", C, "correction 17", GE + " Correction 17 adds one line naming both. This lens's replacement would also quote 19:9 and add a sentence on WEB quotation marks; the shorter text of L1F-W8-012 was installed, with 'narrative verb' changed to 'third-person verb' because whether 19:8 is narration or still hymn is the very point left open. L1F-W8-012 shares this ground.")
R("L1F-W8-012", C, "correction 17", GE + " Correction 17 installs this lens's added line with one word changed: 'narrative verb' became 'third-person verb', because calling the verb narrative would decide the open question for the earlier ending, while 'third-person' names rule 6's signal (a change of grammatical person) and prejudges nothing. The lens is also right that third-person verbs already stand in the ground clauses of 19:7 (" + ID3S + "), which is why the later ending stays possible. L1-W8-014 shares this ground.")
GSPK = "W8-012 names its speaker 'contested (the angel or Jesus)' and quotes its signal, so §8 rule 7's form is met (contested, two candidates, the signal quoted)."
SSPK = "An end-review ruling on which two candidates rule 7's 'contested' should carry at 19:9-19:10, given the speaker's own words at 19:10; or a writer's restatement of the candidates with a Greek signal for each."
E("L1-W8-015", GSPK + " The lens asks whether the second candidate rests on a sound signal. The command to write, which the row says points to the speaker of chapters 1 to 3, stands in twelve verses, and at two of them the text gives another speaker: a voice from heaven at 14:13 and the one seated on the throne at 21:5 (both read from Rev_rp.txt by s03_verify.py). The refusal with the fellow-servant clause stands at 19:10 and 22:9 (the row's own count).",
  "Choosing between candidate speakers is adjudicating a divided reading (rule 7 itself lists 19:9-19:10 among its contested places), and a BOSS ruling may not do that or identify a figure. The row's label is honest as it stands and no edge rests on the speaker's name: the row opens on the speech formula at the head of 19:9 and ends at the parent seam before 19:11. L1F-W8-013 shares this ground.", SSPK)
E("L1F-W8-013", GSPK + " The lens shows two weaknesses. First, in Rev_rp.txt 19:10 the speaker calls himself a fellow servant of the seer and of those who hold the testimony of Jesus and says to worship God (first-person verb rp:Rev.19.10:15, V-PAI-1S); he names Jesus in the third person, which tells against Jesus as the speaker of 19:10. Second, the rival paragraph names a third candidate, 'the voice from the throne', that is neither of the two in device_notes nor on rule 7's list as worded ('the one seated on the throne').",
  "The lens calls this a defect, and the row's candidates are not consistent with each other. But the cure is to choose which candidates stand, and that is adjudicating a divided reading, which a BOSS ruling may not do; I cannot write an exact correction without choosing. No edge rests on the speaker's name. L1-W8-015 shares this ground.", SSPK)
R("L1-W8-016", "dismissed", None, "The lens asks whether the true-words phrase in 19:9 should have been tested as a unit's last verse, since TOOLKIT.md says a closing_candidate family, 'the true-words formula' among them, 'is tested as the last verse of a unit, never as an opening'. Three facts answer it. In rev_device_inventory.json the closing-candidate pairs TRUE_WORDS_PAIRS are 21:5 and 22:6 only; 19:9 is listed under the control key houtoi_hoi_logoi (family closure_control), not as a pair of the closing family (re-read). The strategy's device-onset rule (§2, item d) names 19:9 as a verse where a beatitude opens a row because a speech formula stands at the head of its verse. And if 19:9 closed the hymn row, 19:10 would be left as a row of one verse whose opening words (he fell before 'his' feet) depend on the speaker of 19:9, with the parent seam directly after it. So the test, made here, comes out for the row as landed: 19:9 opens W8-012 on its formula and the phrase stands inside the row. The row is medium_low. Nothing remains open on this point.")
R("L2-W8-002", C, "correction 4", GF + " Correction 4 names RP as the witness of the list and adds, in its own sentence, what Rev_sbl.txt does at the two verses. The lens's single sentence under MEASURED is not used because it would credit m_w8.py with a sweep of SBLGNT that I cannot confirm that script made. Does the boundary rest on the difference? No: the formula at the head of 17:15, on which the 17:14/17:15 seam rests, stands in both editions, and the two verses that differ (21:5, 22:6) lie outside the part. L2O raised nothing here; that difference is ruled in layer_rulings.")
E("L2-W8-006", G9 + " W8-005 discloses the pilcrow on its first verse, 18:4, truthfully, and adds no sentence saying what it concludes from it." + G9b, "The onset 18:3/18:4 does not rest on the mark: it rests on the hearing formula and the new speaker at 18:4. L2-W8-012, L2-W8-016 and L2-W8-019 share this ground.", S9)
E("L2-W8-012", G9 + " W8-008 discloses the pilcrow at 18:21, the verse after its last, truthfully, and adds no sentence saying what it concludes from it." + G9b, "The close 18:20/18:21 does not rest on the mark: it rests on the new participant with narrative verbs at 18:21. L2-W8-006, L2-W8-016 and L2-W8-019 share this ground.", S9)
E("L2-W8-016", G9 + " W8-009 discloses the pilcrow on its first verse, 18:21, truthfully, and adds no sentence saying what it concludes from it." + G9b, "The onset 18:20/18:21 does not rest on the mark: it rests on the new participant with narrative verbs at 18:21. L2-W8-006, L2-W8-012 and L2-W8-019 share this ground.", S9)
E("L2-W8-019", G9 + " W8-012 discloses the pilcrow at 19:11, the verse after its last, truthfully, and adds no sentence saying what it concludes from it." + G9b, "The close 19:10/19:11 does not rest on the mark: it is a parent seam, and a first-person seeing verb stands at 19:11. L2-W8-006, L2-W8-012 and L2-W8-016 share this ground.", S9)
R("L2-W8-013", C, "correction 12", GS + " Correction 12 installs this lens's exact text ('negated subjunctives')." + GS2 + " L2O-W8-008 shares this ground; L2-W8-014 and L2-W8-015 are the same label at its other two places.")
R("L2-W8-014", C, "correction 13", GS + " The refs entry at rp:Rev.18.22 carried the same label, 'the repeated negated future'; correction 13 installs this lens's exact text there, and the entry keeps INFERRED, the tier §8 rule 3 gives a grammatical label in a row." + GS2 + " L2-W8-013 is the same label in the rationale.")
R("L2-W8-015", C, "correction 14", GS + " The signal 'negated-future series 18:21-18:23' carried the same label; correction 14 installs this lens's exact text there." + GS2 + " L2-W8-013 is the same label in the rationale.")
R("L2O-W8-008", C, "correction 12", GS + " Correction 12 replaces 'negated futures' with 'negated subjunctives'. This lens's replacement would cite the word-study extract inside the row; §8 rule 3 says no morphology layer is staged for writers and a grammatical label in a row is INFERRED, so the one-word text of L2-W8-013 was installed and the layer check stays in this ruling. Corrections 13 and 14 make the same change in the refs entry and the signal list, which this lens also named." + GS2 + " L2-W8-013 shares this ground.")
E("L2-W8-017", G3, W3 + " L2O-W8-009 shares this ground and differs on the remedy; that difference is ruled in layer_rulings.", S3)
E("L2O-W8-009", G3 + " This lens offers a replacement for the row's note that cites both parse codes.", W3 + " L2-W8-017 shares this ground and offered no correction.", S3)
R("L2-W8-018", C, "correction 15", GQ + " Correction 15 names RP as the witness of the count and adds, in its own sentence, what Rev_sbl.txt prints at 19:6. The lens's single sentence under MEASURED is not used because it would credit m_w8.py with a sweep of SBLGNT that I cannot confirm that script made. Does a boundary rest on the word? No: the count is offered as a tie between the call of 19:5 and the answer of 19:6 inside the row, and neither edge (19:4/19:5, 19:8/19:9) is argued from it. L2O raised no finding on the count; that difference is ruled in layer_rulings.")
E("L2O-W8-010", "W8-011 lists the signal 'PANTOKRATOR_TITLE 19:6 (SBLGNT, not RP)'. The label reports the inventory correctly: rev_device_inventory.json gives the three-word title sequence at 19:6 for SBLGNT only, because RP prints a possessive between its words (rp:Rev.19.6:23, P-1GP, with no twin). The lens's concern is that the bare label can be read as RP lacking the title at 19:6.",
  "The label states no false fact, and rewording it changes none, so OW-40 sends it to the end review and not to a correction. Correction 15 now tells the reader that the possessive at 19:6 is RP's and that Rev_sbl.txt prints none there. No edge rests on the signal. L2 raised nothing here.",
  "A class ruling on how a signal should label a family pair that stands in one edition only (the inventory's own constant is PANTOKRATOR_TITLE_SBL_ONLY_PAIRS), applied to every such signal in the book.")
miss = [f for f in ORDER if f not in RUL] + [f for f in RUL if f not in FIND]
if miss or len(ORDER) != 58 or len(set(ORDER)) != 58:
    print("RULING COVERAGE ERROR", miss, len(ORDER))
    sys.exit(4)
cn = {c["n"]: c for c in CORR}
for fid, r in RUL.items():
    if r["disp"] == C:
        n = int(r["ref"].split()[1])
        if fid not in cn[n]["from_findings"] or FIND[fid][1]["row_id"] != cn[n]["row_id"]:
            print("REF MISMATCH", fid, r["ref"], FIND[fid][1]["row_id"], cn[n]["row_id"])
            sys.exit(4)
for c in CORR:
    for fid in c["from_findings"]:
        if RUL[fid]["ref"] != "correction %d" % c["n"]:
            print("FROM MISMATCH", c["n"], fid)
            sys.exit(4)
rulings = [{"finding_id": f, "lane": FIND[f][0], "disposition": RUL[f]["disp"], "ref": RUL[f]["ref"], "reason": RUL[f]["reason"]} for f in ORDER]
dismissed = [{"finding_id": f, "lane": FIND[f][0], "reason": RUL[f]["reason"]} for f in ORDER if RUL[f]["disp"] == "dismissed"]
endrev = [{"finding_id": f, "lane": FIND[f][0], "what": RUL[f]["what"], "why": RUL[f]["why"], "what_would_settle_it": RUL[f]["settle"]} for f in ORDER if RUL[f]["disp"] == "for_fable_end_review"]
wr(W + "\\items.jsonl", "".join(json.dumps({"finding_id": x["finding_id"], "lane": x["lane"], "row_id": FIND[x["finding_id"]][1]["row_id"], "disposition": x["disposition"], "ref": x["ref"], "reason": x["reason"]}, ensure_ascii=False) + "\n" for x in rulings))
wr(W + "\\cursor.json", json.dumps({"next": "DONE", "saved": len(rulings)}) + "\n")

# ---------------- layer rulings ----------------
LR = {"L2-W8-007": ("upheld", GP + " The claim conflicts with the layer; corrections 8 and 9 remove it."), "L2-W8-008": ("upheld", GP + " The signal repeats the claim; correction 9 replaces it."),
      "L2-W8-011": ("upheld", GJ + " Correction 11."), "L2-W8-013": ("upheld", GS + " Correction 12."), "L2-W8-014": ("upheld", GS + " Correction 13."), "L2-W8-015": ("upheld", GS + " Correction 14."),
      "L2O-W8-005": ("upheld", GP + " 'Turn' claims a change of person that the layer does not show at 18:8/18:9; correction 7."), "L2O-W8-006": ("upheld", GP + " Correction 8."), "L2O-W8-007": ("upheld", GP + " Correction 9."),
      "L2O-W8-008": ("upheld", GS + " Correction 12 (and 13, 14 at the label's other places)."), "L2O-W8-009": ("for_fable_end_review", G3 + " " + W3)}
layer = []
for L in ("L2", "L2O"):
    for rc in LJ[L]["rows_checked"]:
        for rec in rc.get("layer_recheck") or []:
            if rec.get("verdict") == "CONFLICTS":
                fid = rec.get("finding_id")
                cl_ = rec.get("claim") or {}
                layer.append({"lane": L, "row_id": rc["row_id"], "claim": "%s: %s" % (cl_.get("field"), cl_.get("text")), "what": "CONFLICTS", "ruling": LR[fid][0], "finding_ids": [fid], "reason": LR[fid][1] + " Layer rows named by the lens: " + ", ".join(rec.get("tokens") or []) + "."})
nconf = len(layer)
def D(row, field, text, ruling, fids, reason):
    v = LAND[row][field]
    if text not in (v if isinstance(v, str) else json.dumps(v, ensure_ascii=False)):
        ERR.append("disagreement claim text not in row: %s %s" % (row, text[:40]))
    layer.append({"lane": "both", "row_id": row, "claim": "%s: %s" % (field, text), "what": "DISAGREEMENT", "ruling": ruling, "finding_ids": fids, "reason": reason})
D("W8-005", SIG, "third-person turn at 18:9 (verse after)", "upheld", ["L2-W8-005", "L2O-W8-005"], "L2 marked this claim HOLDS in its layer recheck and raised a wording finding; L2O marked it CONFLICTS. Both are right in part: rp:Rev.18.9:1 (V-FAI-3P) and rp:Rev.18.9:3 (V-FDI-3P) are third person, so 'third-person' holds, but rp:Rev.18.8:5 (V-FAI-3P) and rp:Rev.18.8:17 (V-FPI-3S) are third person too, so there is no 'turn'. L2O's verdict is upheld; correction 7.")
D("W8-008", SRA, "counts the verb of judging of 18:20 in two verses, 18:20 and 19:2", "upheld", ["L2-W8-011"], "L2 marked this CONFLICTS; L2O has no layer record and no finding on it. L2 is upheld: lemma row G2919 lists the verb in nine verses of RP and rp:Rev.18.8:24 carries it (V-AAP-NSM), while the bytes of the form at rp:Rev.18.20:14 stand at 18:20 and 19:2 only. Correction 11.")
D("W8-010", DN, "whether a second voice or a second saying is meant stays open (INFERRED)", "for_fable_end_review", ["L2-W8-017", "L2O-W8-009"], "L2 marked the claim HOLDS (not contradicted) and offered no correction; L2O marked it CONFLICTS and offered a replacement citing both parse codes. The codes are as both say: rp:Rev.19.3:1 ADV, sbl:Rev.19.3:1 A- ----ASN-, twins by W1; neither is a nominative. The disagreement between the editions' parsings goes to the end review by the owner's rule, and a row may not cite the layer, so neither lens's remedy is installed. No boundary rests on the word.")
D("W8-009", BR, "heaps up negated futures with the phrase", "upheld", ["L2-W8-013", "L2O-W8-008"], "Both lenses mark the claim CONFLICTS; they differ in weight (L2 DEFECT, L2O CONCERN) and in remedy (L2 one word, L2O a sentence citing the extract). The six verbs after the double negative are subjunctive in both editions' codes (rp:Rev.18.21:25, 18.22:11, 18.22:22, 18.22:31, 18.23:16 V-APS-3S; rp:Rev.18.23:5 V-2APS-3S). L2's one-word text is installed (corrections 12 to 14) because a row does not cite the layer.")
D("W8-006", BR, "addressed in the second person (INFERRED)", "upheld", ["L2-W8-007", "L2O-W8-006"], "Both lenses mark the claim CONFLICTS and differ only in the replacement text. No word row of 18:8 carries a second-person code; rp:Rev.18.7:6 (V-2AAM-2P) is the last second-person verb. L1F-W8-007's text is installed (correction 8): it adds no token and does not cite the layer inside the row, as L2O's would.")
D("W8-011", BR, "m_w8.py finds the first-person plural possessive at 19:1, 19:5 and 19:6 within 19:1-19:8 (MEASURED)", "upheld", ["L2-W8-018"], "Both lenses mark the claim HOLDS against the layer; L2 alone raised that the count names no witness. L2 is upheld: rp:Rev.19.6:23 (P-1GP) has no twin, and Rev_sbl.txt has the possessive at 19:1 and 19:5 only within 19:1-19:8. Correction 15. No boundary rests on the word.")
D("W8-001", REFS, "inside the one showing that the harlot stem binds per m_w8.py (MEASURED)", "upheld", ["L2O-W8-001"], "L2O raised a tier finding; L2 found no tier word stronger than its evidence in this row. L2O is upheld: the entry put a reading under MEASURED. This is a byte and tier point, not a layer one (the stem sweep is of Rev_rp.txt). Correction 2.")
D("W8-003", BR, "22:9 and 22:10 in the book (MEASURED)", "upheld", ["L2-W8-002"], "L2 alone raised that the formula list names no witness. Upheld: Rev_sbl.txt lacks the formula at 21:5 and 22:6 (my sweep of both files; a byte point, not a layer one). Correction 4. The 17:14/17:15 boundary does not rest on those two verses.")
D("W8-011", SIG, "PANTOKRATOR_TITLE 19:6 (SBLGNT, not RP)", "for_fable_end_review", ["L2O-W8-010"], "L2O alone raised the label's wording. The label matches the inventory and states no false fact (rp:Rev.19.6:23, P-1GP, stands between the title's words in RP); rewording changes no fact, so it goes to the end review under OW-40.")
D("W8-006", DN, "records no SBLGNT sign anywhere in this row", "for_fable_end_review", ["L2-W8-009"], "L2 alone (with L1) raised the form of the denial. The fact is right (no sign verse at 18:9 or 18:10 in pmarks_Rev.json); only the bound spelling differs. End review under OW-40.")
D("W8-007", SRA, "and its larger part, from", "upheld", ["L2-W8-010"], "L2 alone raised that the Greek does not settle 18:16/18:17 and that 'larger part' is a reason of length. Upheld as to the wording (correction 10). The extract confirms the lens's signal: rp:Rev.18.17:25 V-2AAI-3P against rp:Rev.18.15:9 V-FDI-3P. The seam is kept: seam_decision_18_16_18_17.")
for row, fid in (("W8-005", "L2-W8-006"), ("W8-008", "L2-W8-012"), ("W8-009", "L2-W8-016"), ("W8-012", "L2-W8-019")):
    D(row, BR, "RP pilcrow at", "for_fable_end_review", [fid], "L2 alone raised that the row discloses its RP pilcrow and does not say what it concludes from it (§8 rule 9); L2O raised nothing. The disclosure is true (pmarks_Rev.json: RP starts at 18:4, 18:21, 19:11); the missing sentence changes no fact and is the writer's to write. End review under OW-40. This is a mark point, not a layer one.")
if ERR:
    for e in ERR:
        print("LAYER ERROR", e)
    sys.exit(4)
er = []
for L in ("L2", "L2O"):
    for e in LJ[L].get("end_review") or []:
        er.append((L, e))
ertok = sorted({t for _, e in er for t in (e.get("tokens") or [])})
end_review = [{"rule": "parse_disagreement", "row_id": "W8-010", "tokens": ertok, "from": sorted({L for L, _ in er}),
               "what": "The identical form at 19:3 is coded ADV on the RP side (rp:Rev.19.3:1, src A:REV.csv) and A- ----ASN- on the SBLGNT side (sbl:Rev.19.3:1, src B:87-Re-morphgnt.txt); the word rows are twins by rule W1 (all re-read from the extract). Both lenses carried this entry and I carry it unchanged in substance. No boundary of W8-010 rests on the word. What would settle it: the end review's choice between the two codes, or its ruling that the difference is one of labelling only; under either code the word is not a nominative."}]
if not (len(er) == 2 and all(e.get("rule") == "parse_disagreement" and e.get("row_id") == "W8-010" for _, e in er) and ertok == ["rp:Rev.19.3:1", "sbl:Rev.19.3:1"]):
    print("END_REVIEW SHAPE UNEXPECTED", json.dumps(er, ensure_ascii=False)[:600])
    sys.exit(4)

# ---------------- tools ----------------
env = dict(os.environ, PYTHONDONTWRITEBYTECODE="1", PYTHONUTF8="1", PYTHONIOENCODING="utf-8")
def run(args):
    p = subprocess.run([sys.executable, "-B"] + args, capture_output=True, text=True, encoding="utf-8", env=env, cwd=W)
    return p.returncode, (p.stdout or "").replace("\r", ""), (p.stderr or "").replace("\r", "")
def parse(out):
    try:
        return json.loads(out)
    except ValueError:
        pass
    for line in reversed([x for x in out.split("\n") if x.strip()]):
        try:
            return json.loads(line)
        except ValueError:
            continue
    return None
def summ(o):
    if not isinstance(o, dict):
        return str(o)[:300]
    parts = []
    for k, v in o.items():
        if isinstance(v, (str, int, float, bool)) or v is None:
            if len(str(v)) <= 70 and not re.search(r"[\\/]", str(v)):
                parts.append("%s=%s" % (k, v))
        elif isinstance(v, list):
            parts.append("%s[%d]" % (k, len(v)))
            if v and k in ("problems", "flags", "warnings", "warns", "errors", "refusals", "hard", "failures"):
                parts.append("first=%s" % json.dumps(v[0], ensure_ascii=False)[:200])
        elif isinstance(v, dict):
            inner = []
            for a, b in v.items():
                if isinstance(b, (str, int, float, bool)):
                    inner.append("%s=%s" % (a, str(b)[:24]))
                elif isinstance(b, dict):
                    inner.append("%s:%s" % (a, b.get("status") or b.get("verdict") or b.get("count") or ".."))
                elif isinstance(b, list):
                    inner.append("%s[%d]" % (a, len(b)))
            parts.append("%s{%s}" % (k, ", ".join(inner)[:260]))
    return "; ".join(parts)[:520]
TR = []
def tools(which, f, rel):
    for name, args in (("check_tiling.py", [T + "check_tiling.py", f, "--range", "Rev.17.1-Rev.19.10"]), ("citation_sweep.py", [T + "citation_sweep.py", f]), ("check_marks.py", [T + "check_marks.py", f]),
                       ("_validate_writer_part_rev.py", [SP + "\\Rev\\writer_lanes\\_validate_writer_part_rev.py", f, "--part", "W8"]), ("run_validator_suite.py", [T + "run_validator_suite.py", f])):
        rc, out, err = run(args)
        wr(W + "\\tool_%s_%s.txt" % (name.replace(".py", ""), which), out + "\n--STDERR--\n" + err)
        o = parse(out)
        TR.append({"tool": name, "args": rel + ((" " + " ".join(args[2:])) if len(args) > 2 else ""), "rc": rc, "result": summ(o) if o is not None else ("UNPARSED: " + (out.strip() or err.strip())[-300:]), "copy": which})
def applier(path, rel):
    rc, out, err = run([SP + "\\Rev\\review\\apply_part_ruling.py", "--part", "W8", "--ruling", path, "--digest-only"])
    o = parse(out) or {}
    res = "verdict=%s; writes=%s; corrections_applied=%s; result_sha256=%s; equals_expected=%s%s" % (o.get("verdict"), o.get("writes"), len(o.get("corrections_applied") or []), o.get("result_sha256"), o.get("equals_expected"),
          ("; stage=%s; reason=%s" % (o.get("stage"), str(o.get("reason"))[:300])) if o.get("verdict") == "REFUSED" or not o else "")
    TR.append({"tool": "apply_part_ruling.py", "args": "--part W8 --ruling %s --digest-only" % rel, "rc": rc, "result": res if o else "UNPARSED: " + (out.strip() or err.strip())[-300:], "copy": rel})
    return rc, o

# ---------------- document ----------------
BAN = sum(len(re.findall(r"sequel|flashback|recapitulat|parallel account|cycle", json.dumps(r, ensure_ascii=False), re.I)) for r in rows)
ENP = "EN_PNEUMATI" in json.dumps(LAND["W8-001"], ensure_ascii=False)
LEX = sum(len(re.findall(r"Abbott|lexicon", json.dumps(r, ensure_ascii=False), re.I)) for r in rows)
def build(final):
    tl = {(t["tool"], t["copy"]): t for t in TR}
    def tres(n, c):
        t = tl.get((n, c))
        return "rc=%s; %s" % (t["rc"], t["result"]) if t else "not yet run"
    ver = [{"claim": c["claim"], "how": c["how"], "result": "confirmed"} for c in CH]
    ver.append({"claim": "the rows ruled on are the landed rows at digest %s; the four lens files, both witness files, the extract, pmarks_Rev.json and rev_device_inventory.json are at their pinned digests" % BASE, "how": "s01_pins.py hashed all 31 pinned inputs at the start (31 of 31 matched); gen_ruling.py re-hashed these %d files when the ruling was built" % rehash_ok, "result": "confirmed"})
    ver.append({"claim": "each of the 17 corrections matches exactly once in order (string fields) or equals the whole current value (list fields), and the corrected rows hash to %s" % AFTER, "how": "gen_ruling.py applied them to a private copy under work\\corrected\\; apply_part_ruling.py --digest-only on the draft: " + tres("apply_part_ruling.py", "work\\draft_ruling_PB_W8.json"), "result": "confirmed" if final else "refuted"})
    for n in ("check_tiling.py", "citation_sweep.py", "check_marks.py", "_validate_writer_part_rev.py", "run_validator_suite.py"):
        ver.append({"claim": "%s on the private copy of the landed rows and on the corrected copy" % n, "how": "landed: " + tres(n, "landed") + " || corrected: " + tres(n, "corrected"), "result": "confirmed" if final else "refuted"})
    doc = {"attempt_id": "rev_review_pb_w8_a1", "execution_id": "rev_review_pb_w8_a1#e1", "book": "Rev", "lane": "PB", "part": "W8",
           "rows_file": {"path": "Rev/writer_landed/W8/W8_rows.jsonl", "sha256": BASE},
           "lens_inputs": [{"lane": L, "path": "Rev/review/landed/lens_%s_W8.json" % L, "sha256": LENSD[L]} for L in ("L1", "L1F", "L2", "L2O")],
           "verdict": "ACCEPT_WITH_CORRECTIONS", "rulings": rulings, "corrections_in_order": CORR, "expected_rows_sha256_after": AFTER, "fixup_orders": [], "dismissed": dismissed, "for_fable_end_review": endrev,
           "layer_rulings": layer, "end_review": end_review, "verification": ver}
    doc["unresolved_uncertainty"] = [
        {"what": "Where 18:20 belongs and who speaks it.", "why_it_matters": "W8-008 is rated low and its last verse may belong to another row or stand alone; nothing in the Greek at 18:20 settles it.", "what_would_settle_it": "An end-review ruling on the speaker of 18:20 or a strategy revision (see seam_decision_18_19_18_20)."},
        {"what": "Which two candidates the contested speaker of 19:9-19:10 should carry.", "why_it_matters": "W8-012's candidates are not consistent with each other (device_notes says the angel or Jesus; the rival paragraph names the voice from the throne), and 19:10's speaker names Jesus in the third person.", "what_would_settle_it": "An end-review ruling under §8 rule 7, or a writer's restatement with a Greek signal for each candidate."},
        {"what": "The parse disagreement at rp:Rev.19.3:1 / sbl:Rev.19.3:1 and the WEB's 'A second said'.", "why_it_matters": "W8-010's note leaves a second speaker open; neither edition's code makes the word a subject. No boundary rests on it.", "what_would_settle_it": "The end review's handling of the parse disagreement."},
        {"what": "Whether the hymn's speech ends after 19:7 or after 19:8.", "why_it_matters": "It decides whether 19:8 is hymn or narrator's comment; the row seam 19:8/19:9 does not move either way.", "what_would_settle_it": "An end-review ruling; see seam_decision_19_8_19_9."},
        {"what": "Four rows disclose an RP pilcrow and do not say what they conclude from it (§8 rule 9).", "why_it_matters": "It is likely a class-wide pattern in the book, not four separate slips.", "what_would_settle_it": S9},
        {"what": "§6's closed list has no unit type for a narrated act with no seeing or hearing verb (18:21-18:24 is typed vision_report).", "why_it_matters": "The type fits loosely; no edge rests on it.", "what_would_settle_it": "A new type or a widened definition in the strategy's next version."},
        {"what": "The extract holds other twin pairs with identical surface and different part-of-speech labels (s03_verify.py's rough filter listed 12, among them rp:Rev.17.10:17). Only rp:Rev.19.3:1 was raised by a lens, and I did not test the others against each row's claims.", "why_it_matters": "If a row's grammatical claim rests on one of those words, it would be a parse disagreement owed to the end review.", "what_would_settle_it": "A scripted cross-check of the twelve pairs against the grammatical claims of W8's rows."},
        {"what": "Limits of this lane's reading and running.", "why_it_matters": "A reader should know what was not checked.", "what_would_settle_it": "Not applicable.",
         "detail": ["ERROR_PATTERN_LEDGER.v1.md: lines 3412-3434 read; lines 3974-4012 and 4132-4163 not read.", "The rows_checked narratives of L1F, L2 and L2O were read in part only (steps 4 and 8 of L2 and L2O); every finding, every exact correction and every layer_recheck record was read.", "sweep.py was not run; strategy_plan_Rev.json, web_greek_offset_map.json, verse_inventory.json, rev_web_departures.v1.json, greek_lib.py and rev_lib.py were hashed and not opened; the two target dispositions are taken from the brief's copy.",
                    "The validator suite's triage flags (not hard failures) were counted, not reviewed one by one: 175 on the landed copy and 177 on the corrected copy, hard_status GREEN on both. s05_flagdiff.py on the two report files shows the difference is two more register flags of class staged_file_stem (58 against 56); the corrections add two sentences that name Rev_sbl.txt, as §8 rule 3 requires of an EXTRACTED claim, and I take those to be the two (an inference; the flags were not opened one by one).", "My context was compacted once mid-task. I opened no transcript, .output or summary path; the facts this ruling states were re-measured by gen_ruling.py at the end or re-read from my own files under work\\.",
                    "items.jsonl and cursor.json were written in one pass by gen_ruling.py after all findings were judged, not after each one.", "Tool calls ran to about 54 against a budget of roughly 40; the overrun came from rebuilding after the compaction and from one failed self-check in my own script (a final-sigma fold), fixed and re-run."]}]
    doc["target_answers"] = [
        {"target": "17:1-19:10 Babylon and the 18:9-19 dirge (§7)", "follows_disposition": True, "all_four_lenses_answered": True,
         "evidence": "The twelve rows tile P29, P30 and P31 and none crosses a parent seam (check_tiling.py on my copy: " + tres("check_tiling.py", "landed") + "). The laments are three rows inside P30: W8-006 ends on the refrain verse 18:10, W8-007 on the refrain verse 18:16, and W8-008 holds the third refrain at 18:19 and runs one verse on to 18:20, whose placement is open (seam_decision_18_19_18_20). After corrections 6 to 10 no lament row rests on a verse count, a proportion or a change of person. Recapitulation: a scan of the twelve rows for the words §8 rule 4 bars (sequel, flashback, recapitulation, parallel account, cycle) finds %d." % BAN},
        {"target": "hymns as unit closers at every candidate seam; the four 'in the Spirit' markers (§7)", "follows_disposition": True, "as_landed": False, "lens_answers": {"L1": False, "L1F": False, "L2": True, "L2O": True},
         "evidence": "As landed, not fully: W8-011 said its hymn has two possible endings and named a signal for neither, which §8 rule 6 requires; L1 and L1F answered false for that reason. After correction 17 both signals are named and I answer true. Otherwise the rows follow the disposition: P31 opens at 19:1 on its hearing formula (first-person hearing verb at 19:1, my sweep) and not on a hymn; W8-010 and W8-011 each open at a speech-introduction verse (19:1; 19:5) and no hymn opens a parent. The marker 'in the Spirit' stands at 1:10, 4:2, 17:3 and 21:10 in both editions (my sweep); 17:3 lies inside W8-001 and not at P29's first verse, 17:1 (W8-001 names the family EN_PNEUMATI: %s)." % ("yes" if ENP else "no")}]
    doc["seam_decision_17_14_17_15"] = {"decision": "Keep the row seam at 17:14/17:15 (W8-002 = 17:7-17:14, W8-003 = 17:15-17:18).",
        "case_for_the_seam": "A speech formula stands again at the head of 17:15, in Rev_rp.txt and in Rev_sbl.txt alike. 17:14 ends at a full stop in RP, and 17:15 turns to the waters. The strategy's device-onset rule (§2) lets a formula at the head of its verse open a row after a completed speech and names 19:9 as such a place.",
        "case_against_the_seam": "One speaker addresses one hearer from 17:7 to 17:18 and no new speaker is named at 17:15; the verb 'you saw' recurs at 17:8, 17:12, 17:15, 17:16 and 17:18; 17:16 takes up the ten horns of 17:12 again (L1F-W8-003); §6's table gives 17:7-17:18 as its example of an interpretation; none of rule 6's end signals stands at 17:14 (L1-W8-003).",
        "what_decided_it": "The seam has a Greek signal that both editions print and that the strategy accepts as a row onset elsewhere. The rival breaks no rule either, so this is a choice between two defensible divisions, and the rows disclose it: both carry medium_low and each names the merge as its rival. The one barred reason for the split, a verse count, is struck by correction 3. A merge needs a writer and a fix-up round, and nothing here is wrong enough to order one.",
        "what_would_change_it": "An end-review or strategy ruling that a speech formula renewed by the same speaker to the same hearer opens no row unless one of rule 6's end signals stands before it; or a ruling that §6's '17:7-17:18' prescribes one row. Either would merge W8-002 and W8-003.",
        "edition_or_parse_difference": "None at the seam: the formula stands at 17:15 in both editions. The row's list of the formula's verses differs between editions at 21:5 and 22:6 (correction 4), outside the part; the boundary does not rest on those verses.", "findings": ["L1-W8-003", "L1F-W8-003", "L1-W8-002", "L1F-W8-002", "L2-W8-001", "L2O-W8-002", "L2-W8-002"]}
    doc["seam_decision_18_8_18_9"] = {"decision": "Keep the row seam at 18:8/18:9 (W8-005 = 18:4-18:8, W8-006 = 18:9-18:10). The signal the rows gave for it is corrected (corrections 7, 8, 9).",
        "case_for_the_seam": "18:9 brings a new subject, the kings of the earth, and begins the first of three laments that each end on a woe refrain (WOE_PAIRS 18:10, 18:16, 18:19). The strategy (§6) gives 18:4-18:8 as its audition example and says the refrains divide the laments into rows. The last second-person verb of the summons is rp:Rev.18.7:6.",
        "case_against_the_seam": "No speech formula stands at 18:9 and no speaker is named, so the voice of 18:4 may run on (the row's own second rival; L2-W8-004). Third-person futures stand on both sides (rp:Rev.18.8:5, rp:Rev.18.8:17; rp:Rev.18.9:1, rp:Rev.18.9:3), so there is no change of grammatical person, the one rule-6 signal the row had claimed.",
        "what_decided_it": "The strategy's own division of P30 (the audition 18:4-18:8, then lament rows divided by their refrains) and the new subject at 18:9. The seam does not rest on a change of person, and after the corrections the rows no longer say it does.",
        "what_would_change_it": "A ruling on how far the voice of 18:4 runs (§7 lists 18:4-18:24 as open) would change the rows' speaker notes; only a strategy revision joining 18:9-18:10 to 18:4-18:8 would move the seam.",
        "edition_or_parse_difference": "None bears on it: pmarks_Rev.json records no sign verse at 18:9 or 18:10, and the parse codes cited are RP's (src A:REV.csv).", "findings": ["L1-W8-006", "L1-W8-007", "L1F-W8-006", "L1F-W8-007", "L1F-W8-008", "L2-W8-004", "L2-W8-005", "L2-W8-007", "L2-W8-008", "L2O-W8-005", "L2O-W8-006", "L2O-W8-007"]}
    doc["seam_decision_18_16_18_17"] = {"decision": "Keep the row seam at 18:16/18:17 (W8-007 = 18:11-18:16, W8-008 = 18:17-18:20). The reason the row gave is corrected (correction 10).",
        "case_for_the_seam": "The strategy (§6) says the woe refrains at 18:10, 18:16 and 18:19 divide the laments into rows, and 18:16 holds the second refrain. The third group, the shipmasters, enters in the second sentence of 18:17, which runs on into 18:18; its verb rp:Rev.18.17:25 is an aorist (V-2AAI-3P) where the merchants' verb rp:Rev.18.15:9 is a future (V-FDI-3P) (L2-W8-010).",
        "case_against_the_seam": "The first sentence of 18:17 (seven words, ending at a full stop in both editions) gives the reason for the merchants' cry of 18:16 and belongs to the second lament; the other two laments keep their one-hour clause in the refrain verse (the phrase stands at 18:10, 18:17, 18:19). A seam at 18:17/18:18 would keep the merchants' cry whole.",
        "what_decided_it": "Rows stand on the verse face and a verse cannot be divided. Either verse seam cuts a sentence: 18:16/18:17 parts the merchants' cry from its reason clause, and 18:17/18:18 parts the shipmasters' subject and first verb from the cry they utter. The Greek does not settle which cut is the lesser. The strategy names 18:16 as the dividing refrain verse, and that decides it. The row's own reason ('its larger part') was a proportion, barred by rule 14.",
        "what_would_change_it": "A strategy revision naming 18:17 as the last verse of the second lament; or an end-review ruling that a lament row ends with its one-hour clause and not with its refrain verse.",
        "edition_or_parse_difference": "None: Rev_rp.txt and Rev_sbl.txt divide 18:17 at the same word, and pmarks_Rev.json records neither a sign nor a difference at 18:17.", "findings": ["L1-W8-009", "L1F-W8-009", "L2-W8-010"]}
    doc["seam_decision_18_19_18_20"] = {"decision": "Leave 18:20 where the row puts it, as the last verse of W8-008 (18:17-18:20), and send the question to the end review. No seam is moved.",
        "case_for_keeping_18_20_with_the_third_lament": "No speech formula stands at 18:20, so nothing in the Greek opens a row there; RP's pilcrow is at 18:21 and not at 18:20 (it informs only); a new participant with narrative verbs comes at 18:21.",
        "case_for_a_seam_at_18_19_18_20": "The third refrain ends at 18:19, where the strategy says the refrains divide the laments; 18:20 turns from lament to a call to rejoice and changes its addressee (rp:Rev.18.20:0, V-PPM-2S, and the vocative rp:Rev.18.20:3, N-VSM; L2's layer recheck marked that claim HOLDS); the form at rp:Rev.18.20:14 recurs at 19:2 and another form of the same verb stands at 18:8, so the verse has ties forward to the acclamation and back to the voice of 18:4.",
        "what_decided_it": "Nothing in the Greek settles it, and the row says as much: it is rated low and names both rivals. Who speaks 18:20, and whether the voice of 18:4 is still speaking, is a divided reading that §7 lists as open; a BOSS ruling may not adjudicate it or move a seam. The row's reason that 18:20 lies outside the listed one-verse candidates is weak, because §6 calls that list 'none prescribed'; its other reason, the lack of a speech formula, is confirmed.",
        "what_would_change_it": "An end-review ruling on the speaker of 18:20; or a strategy revision that admits 18:20 as a one-verse row or attaches it to 18:21-18:24.",
        "edition_or_parse_difference": "None bears on it: pmarks_Rev.json records no sign verse at 18:20, and the form at rp:Rev.18.20:14 stands at 18:20 and 19:2 in both editions.", "findings": ["L1F-W8-010", "L1-W8-010", "L1F-W8-011", "L2-W8-011", "L2-W8-012"]}
    doc["seam_decision_19_4_19_5"] = {"decision": "Keep the row seam at 19:4/19:5 (W8-010 = 19:1-19:4, W8-011 = 19:5-19:8).",
        "case_for_the_seam": "Two of rule 6's end signals stand here: an amen and a response by another group at 19:4 (AMEN_PAIRS 19:4), and at 19:5 a narrative verb with a new subject, a voice from the throne. Each row opens at a speech-introduction verse (19:1; 19:5), as rule 6 asks of a hymn row.",
        "case_against_the_seam": "§7 calls 19:1-19:8 the hardest hymn passage because its four speech introductions (19:1 19:4 19:5 19:6) 'make four turns in one scene'; §2 ruling 3 keeps a hymn in the row of the scene it answers; the acclamation word recurs through the passage and binds it (L1-W8-012).",
        "what_decided_it": "§7 says none of these is pre-decided, and the seam chosen is the one place in 19:1-19:8 where two of rule 6's signals coincide: the first acclamation is answered and closed by the amen of 19:4 before a new voice calls for praise at 19:5. Both rows are medium_low and W8-010 names the one-row reading as its rival.",
        "what_would_change_it": "An end-review ruling that 'the scene it answers' in §2 ruling 3 forbids a row seam between speech turns of one heavenly scene; that would merge the two rows.",
        "edition_or_parse_difference": "Sign verses stand at 19:1 to 19:8 on the SBLGNT face; the seam is argued from the amen and the new subject and from no word at a sign. The parse disagreement at rp:Rev.19.3:1 lies inside W8-010 and no edge rests on it.", "findings": ["L1-W8-012"]}
    doc["seam_decision_19_8_19_9"] = {"decision": "The row seam 19:8/19:9 stands and no finding contests it. What stays open is inside W8-011: whether the hymn's speech ends after 19:7 or after 19:8. Both signals are now named in the row (correction 17).",
        "case_for_the_speech_ending_after_19_7": "19:8 opens with a third-person aorist passive, rp:Rev.19.8:1 (V-API-3S), after the first-person plural verbs of 19:7 (" + ID1P + "); the formula is KAI_EDOTHE, which rev_device_inventory.json lists in its vision family.",
        "case_for_the_speech_ending_after_19_8": "Third-person verbs already stand in the ground clauses of 19:7 (" + ID3S + "), so 19:8 can continue the hymn's ground; the first speech formula after the hymn stands at the head of 19:9, turned to the seer.",
        "what_decided_it": "Nothing needed deciding for the row seam: on either reading 19:8 stays in the hymn row, because §2 ruling 3 keeps a hymn with the scene it answers and the next row opens on the formula of 19:9. Where the speech ends is a divided reading, and rule 6 lets a row leave it open if it names the signal for each ending.",
        "what_would_change_it": "An end-review ruling that 19:8 is the narrator's: the refs entry at rp:Rev.19.8 would then be reworded from a close of the hymn to a comment on it. The row seam would not move.",
        "edition_or_parse_difference": "19:8 is a sign verse on the SBLGNT face; the signals named are RP's verb forms and no edge rests on a word at a sign.", "findings": ["L1-W8-013", "L1-W8-014", "L1F-W8-012"]}
    doc["tool_runs"] = TR
    doc["counts"] = {"findings": len(rulings), "corrections": len(CORR), "fixup_orders": 0, "dismissed": len(dismissed), "for_fable_end_review": len(endrev), "layer_rulings": len(layer), "layer_conflicts_ruled": nconf, "end_review": len(end_review), "rows_changed": len(changed)}
    doc["abbott_smith"] = "No lens raised an abbott_smith_attachment item and I add none: a scan of the twelve rows for 'Abbott' or 'lexicon' finds %d, so no row attaches a lexicon entry." % LEX
    doc["decision"] = "ACCEPT_WITH_CORRECTIONS. The twelve rows tile 17:1-19:10 soundly and every seam is kept. Seventeen exact corrections remove three barred reasons (two verse counts, one proportion), one false signal (a change of person at 18:8/18:9 that the Greek does not have), one false grammatical label (negated futures), one false count (the judging verb), six tier or witness overstatements, and add the two signals rule 6 requires at the hymn's end. Five findings are dismissed with the seams weighed; twelve go to the end review because they change no fact or touch a divided reading."
    doc["greek_collation"] = None
    doc["e19_selfreport"] = "I ran no listing and no glob. Every Read and Grep call named one exact file path, either written in the brief or created by me under work\\; none named a directory. My scripts open every file by its exact path and use no wildcard, directory listing or walk; one of them created the directory work\\corrected\\ by exact path."
    doc["limit"] = "one BOSS ruling on one part; candidate-only, non-authorizing research"
    return doc
GR = "\u0370-\u03FF\u1F00-\u1FFF\u0300-\u036F\u2E00-\u2E05"
RUN = re.compile("[" + GR + "]+(?:[ ,.;:\u00B7\u2019']+[" + GR + "]+)*\u2019?")
def collate(doc):
    strs = []
    def walk(o):
        if isinstance(o, str):
            strs.append(o)
        elif isinstance(o, dict):
            for v in o.values():
                walk(v)
        elif isinstance(o, list):
            for v in o:
                walk(v)
    walk(doc)
    res = {"cited_verse": 0, "leading_token_verse": 0, "elsewhere_in_witness": 0}
    fail, seen = [], set()
    for s in strs:
        lead = re.match(r"^(rp|sbl):Rev\.(\d+)\.(\d+) ", s)
        for m in RUN.finditer(s):
            core = m.group(0).strip(" ,.;:\u00B7\u0387\u037E")
            if not core:
                continue
            seen.add(core)
            c = re.match(r"\s*\((rp|sbl):Rev\.(\d+)\.(\d+)\)", s[m.end():])
            ok = False
            for tok, lab in ((c, "cited_verse"), (lead, "leading_token_verse")):
                if tok and not ok:
                    wit = RP if tok.group(1) == "rp" else SB
                    if core in wit.get("Rev.%s.%s" % (tok.group(2), tok.group(3)), ""):
                        res[lab] += 1
                        ok = True
            if not ok:
                if any(core in t for t in RP.values()) or any(core in t for t in SB.values()):
                    res["elsewhere_in_witness"] += 1
                else:
                    fail.append(core)
    return {"method": "gen_ruling.py took every Greek-script run in every string of this deliverable and tested it as an exact substring of the verse line of the token cited after it, else of the entry's leading token, else of any verse line of Rev_rp.txt or Rev_sbl.txt. This ruling's own prose holds no Greek; every run is inside a correction's old or new text or a layer claim copied from a lens file, and the one new quotation (correction 17) was sliced by script from Rev_rp.txt 19:8.",
            "runs_checked": sum(res.values()) + len(fail), "distinct_runs": len(seen), "matched_in_cited_verse": res["cited_verse"], "matched_in_leading_token_verse": res["leading_token_verse"], "matched_elsewhere_in_a_witness_file": res["elsewhere_in_witness"], "failed": fail}

draft = build(False)
wr(W + "\\draft_ruling_PB_W8.json", json.dumps(draft, ensure_ascii=False, indent=1) + "\n")
tools("landed", W + "\\W8_rows.jsonl", "work\\W8_rows.jsonl")
tools("corrected", W + "\\corrected\\W8_rows.jsonl", "work\\corrected\\W8_rows.jsonl")
rc_a, oa = applier(W + "\\draft_ruling_PB_W8.json", "work\\draft_ruling_PB_W8.json")
wr(W + "\\tool_results.json", json.dumps(TR, ensure_ascii=False, indent=1) + "\n")
by = {}
for t in TR[:10]:
    by.setdefault(t["tool"], {})[t["copy"]] = t
gate = True
for n, d in by.items():
    a, b = d["landed"], d["corrected"]
    same = a["result"] == b["result"] and a["rc"] == b["rc"]
    print("%s | landed rc=%d | %s" % (n, a["rc"], a["result"][:330]))
    print("   corrected rc=%d | %s" % (b["rc"], "SAME SUMMARY" if same else b["result"][:480]))
    if b["rc"] != 0:
        gate = False
print("applier draft | rc=%d | %s" % (rc_a, TR[10]["result"]))
print("my corrected sha", AFTER, "| corrections", len(CORR), "| rows changed", sorted(changed))
if not (rc_a == 0 and oa.get("result_sha256") == AFTER and oa.get("equals_expected") is True):
    gate = False
if not gate or "--draft-only" in sys.argv:
    print("STOP before final: gate=%s" % gate)
    sys.exit(5 if not gate else 0)
final = build(True)
final["greek_collation"] = collate(final)
if final["greek_collation"]["failed"]:
    print("COLLATION FAILED", final["greek_collation"]["failed"][:5])
    sys.exit(6)
fb = (json.dumps(final, ensure_ascii=False, indent=1) + "\n").encode("utf-8")
wr(OUT + "\\ruling_PB_W8.json", fb)
wr(W + "\\final_copy_ruling_PB_W8.json", fb)
rc_f, of = applier(W + "\\final_copy_ruling_PB_W8.json", "work\\final_copy_ruling_PB_W8.json")
back = json.loads(rd(OUT + "\\ruling_PB_W8.json").decode("utf-8"))
ids = [x["finding_id"] for x in back["rulings"]]
print("applier final copy | rc=%d | %s" % (rc_f, TR[-1]["result"]))
print("deliverable sha256", sha(fb), "| bytes", len(fb), "| CR", fb.count(b"\r"), "| rulings", len(ids), "unique", len(set(ids)), "| counts", json.dumps(back["counts"]))
gc = back["greek_collation"]
print("collation", {k: v for k, v in gc.items() if k != "method"})
print("checks confirmed", len(CH), "| rehash", rehash_ok, "| BAN", BAN, "| ENP", ENP, "| LEX", LEX, "| ID1P", ID1P, "| ID3S", ID3S)
