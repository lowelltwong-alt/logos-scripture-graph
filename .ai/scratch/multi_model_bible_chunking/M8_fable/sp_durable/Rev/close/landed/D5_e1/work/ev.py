import os, re, json, hashlib, sys
from collections import Counter

SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
M8 = os.path.dirname(SP)
BRIEF = SP + r"\Rev\review\BRIEF_D5.md"
OUT = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_close\rev_close_D5"
MAN = SP + r"\Rev\close\rev_landed_outputs_manifest.frozen_for_close_lanes.v1.json"
UU = "unresolved_uncertainty"
L = "sp_durable/Rev/review/landed/"
C = "sp_durable/Rev/review/coverage/"
ST = "sp_durable/Rev/book_strategy_Rev.md"
BA = "sp_durable/Rev/review/rev_boss_audit.v1.json"


def sha_b(b):
    return hashlib.sha256(b).hexdigest()


def rd(p):
    with open(p, "rb") as f:
        return f.read()


pinned = {}
with open(BRIEF, encoding="utf-8") as f:
    for line in f:
        m = re.match(r"\| `SP\\(.+?)` \| `([0-9a-f]{64})` \|", line)
        if m:
            p = os.path.normpath(os.path.join(SP, m.group(1)))
            pinned[os.path.relpath(p, M8).replace("\\", "/")] = m.group(2)

man = json.loads(rd(MAN).decode("utf-8"))
mpaths = {}
for o in man["outputs"]:
    mpaths.setdefault(o["path"], set()).add(o["sha256"])

opened = {}


def openf(rel):
    """returns (bytes, sha, source) or (None, None, reason)"""
    if rel in opened:
        return opened[rel]
    src = None
    exp = set()
    if rel in mpaths:
        src = "manifest"
        exp = mpaths[rel]
    if rel in pinned:
        src = (src + "+pinned") if src else "pinned"
        exp = exp | {pinned[rel]}
    if not src:
        opened[rel] = (None, None, "NOT_IN_MANIFEST_NOT_PINNED")
        return opened[rel]
    b = rd(os.path.join(M8, rel.replace("/", os.sep)))
    s = sha_b(b)
    if s not in exp:
        src += ":SHA_NOT_EXPECTED"
    opened[rel] = (b, s, src)
    return opened[rel]


def walk(d, path=""):
    if isinstance(d, dict):
        for k, v in d.items():
            yield from walk(v, path + "." + k if path else k)
    elif isinstance(d, list):
        for i, v in enumerate(d):
            yield from walk(v, "%s[%d]" % (path, i))
    elif isinstance(d, str):
        yield path, d


def norm(s):
    return re.sub(r"\s+", " ", s.replace("\u2019", "'").replace("\u2018", "'"))


CHECKS = [
    ("P01", ST, "line:339", "the annotation form is not fixed here, because the campaign's form is not pinned to this lane"),
    ("P01", ST, "line:326", "this lane does not know that form (UNAVAILABLE) and fixes none"),
    ("P01", L + "lens_L1_W1.json", UU + "[0]", "The annotation form of C9 (one tier word per sentence) is UNAVAILABLE to this lane"),
    ("P01", L + "ruling_PB_W10.json", UU + "[3]", "the tier-form class (13)"),
    ("P01", L + "ruling_PB_W7.json", UU + "[1]", "16 findings of this class are in for_fable_end_review"),
    ("P01", C + "ruling_WBC.json", "summary", "Of the 1040 listed statements 808 are kept, 23 have their two side words swapped and 209 are shown rewritten"),
    ("P01", C + "ruling_WBC_followup.json", "summary", "61 of the 503 listed sentences take INFERRED after a function word and 442 are kept"),
    ("P01", BA, "conditions", "157 fields in 79 rows; span, unit type, confidence and parent are equal in all 95 rows"),
    ("P01", C + "confirm_WBF.json", "summary", "Of the 90 changed statements 84 hold, 5 hold with a remark and 1 is refuted"),
    ("P01", BA, UU + "[1]", "442 function-word sentences rest on one judge's reading"),
    ("P02", ST, "line:284", "conclude nothing from the absence of a pilcrow at a chapter's first verse (no chapter's first verse carries one in this staging; the cause is UNAVAILABLE)"),
    ("P02", ST, "line:171", "no pilcrow at 8:1 or 8:2"),
    ("P02", ST, "line:145", "read it as that disclosure and not as counter-evidence"),
    ("P02", L + "lens_L2O_W5.json", UU + "[0]", "check_marks.py reports GREEN on both rows and does not test for a conclusion drawn from such an absence"),
    ("P02", L + "lens_L2_W4.json", UU + "[1]", "while section 8 rule 9 forbids a row to conclude from the absence at a chapter's first verse"),
    ("P02", L + "lens_L2O_W1.json", UU + "[0]", "This lane's brief (step 5) says never; strategy §8 rule 9 bars it in terms only at a chapter's first verse"),
    ("P02", L + "ruling_PB_W4.json", UU + "[4]", "the strategy's own line may need the same care in its next version"),
    ("P02", L + "lens_L2_W2.json", UU + "[0]", "one character past its first letter at 2:8, 2:12, 2:18, 3:7 and 3:14, the five verses that also carry a verse-start pilcrow"),
    ("P02", L + "lens_L1F_W2.json", UU + "[3]", "a consumer who slices Rev_rp.txt by the offset is one character late at five verses"),
    ("P02", L + "lens_L1_W2.json", UU + "[2]", "the T3B denial list has no tool-safe form for a verse with a mid-verse mark and no verse-start mark"),
    ("P03", C + "notes_WBN6.json", "summary", "Fifteen stood only in a note"),
    ("P03", C + "notes_WBN10.json", "summary", "Of the 7 that were never filed"),
    ("P03", C + "notes_WBN8.json", "summary", "Two were not carried by any finding"),
    ("P03", C + "notes_WBN9.json", "summary", "The notes report 44 problems or doubts across the eight passages"),
    ("P03", C + "notes_WBN5.json", "summary", "they report 29 problems in all"),
    ("P03", L + "lens_L1F_W7.json", UU + "[2]", "If the other lens does not carry C8 either, the omission goes unruled across the part"),
    ("P03", L + "lens_L1F_W10.json", UU + "[2]", "Convention C8 is outside this lens's list"),
    ("P03", L + "ruling_PB_W7.json", UU + "[2]", "the point was raised by a lens only at W7-002 and is corrected only there"),
    ("P03", C + "ruling_WBC.json", "classes", "In 25 rows of parts 7, 8 and 10 the mark is disclosed and nothing is concluded from it at all, at 37 marks"),
    ("P03", L + "ruling_PB_W2.json", UU + "[3]", "No lens filed a finding and the rows say something true"),
    ("P04", ST, "line:341", "done by reading: rule 3 asks for a file or script name beside a tier word and no rule bars one"),
    ("P04", L + "lens_L1_W6.json", UU + "[2]", "The register triage and the binding tier rule pull against each other"),
    ("P04", L + "lens_L2O_W8.json", UU + "[1]", "the 175 triage flags of the validator suite (universals, register) were not adjudicated one by one"),
    ("P04", L + "lens_L1_W4.json", UU + "[3]", "The 489 suite triage flags (register 450, universals 39) were read by class, not one by one"),
    ("P04", C + "confirm_WBF.json", UU + "[3]", "their flag count rose from 3679 in BEFORE to 3700 in AFTER"),
    ("P04", C + "confirm_WBF.json", "summary", "the suite is RED only in its ngram7 member, in BEFORE as in AFTER, on file names and stock disclosure wording"),
    ("P04", C + "ruling_WBC.json", "summary", "the eight file names are allowed as breaks, four bare-record phrases are exempted by exact words"),
    ("P04", L + "ruling_PB_W7.json", UU + "[5]", "The far-side citation is the suite reading 'v1' in the file name rev_web_departures.v1.json as a verse of chapter 16"),
    ("P04", L + "lens_L1_W10.json", UU + "[3]", "T3B forbids a decimal number in a row, while §3's mandated attribution line carries CC BY 4.0 in every row"),
    ("P05", ST, "line:278", "MEASURED (name the script)"),
    ("P05", L + "lens_L2_W3.json", UU + "[0]", "a MEASURED count whose script and family list cannot be re-run is a tier claim nobody downstream can test (OW-18)"),
    ("P05", L + "ruling_PB_W3.json", UU + "[2]", "The 12 family names were given by the coordinator's message and tested here against the pinned inventory"),
    ("P05", L + "ruling_PB_W9.json", UU + "[4]", "the name will outlive the file unless the orchestrator keeps the work directory or re-points the sentence"),
    ("P05", L + "lens_L2_W8.json", UU + "[0]", "the two findings on counts (L2-W8-002, L2-W8-018) may be a script that read RP alone by design"),
    ("P05", C + "confirm_WBF.json", UU + "[1]", "The counts are confirmed; that those scripts exist and return them is not"),
    ("P06", ST, "line:278", "is your reading of the bytes and is INFERRED: no morphology layer is staged"),
    ("P06", L + "lens_L2O_W3.json", UU + "[3]", "The layer has since been installed"),
    ("P06", L + "lens_L2_W3.json", UU + "[2]", "the part's extract holds only the 25 verses 4:1-5:14"),
    ("P06", L + "lens_L2_W7.json", UU + "[0]", "If the owner's parse-disagreement rule is meant to include one-sided parses, the end-review list for this part is 20 tokens longer"),
    ("P06", L + "lens_L2O_W6.json", UU + "[3]", "Whether the tier rule for grammatical labels is now met by REPORTED, since the layer is installed"),
    ("P06", L + "ruling_PB_W6.json", UU + "[2]", "My tier corrections follow the rule as written, which is the weaker and safe tier"),
    ("P06", C + "comparison_PBRW4_amendment1.json", "reason", "no accepted row names the layer; my sentence broke that rule and I was wrong to word it so"),
    ("P06", L + "ruling_PB2_W3.json", UU + "[3]", "a row citing a review file is a provenance form the strategy does not describe"),
    ("P07", BA, UU + "[0]", "the first rulings of 1:1-3:22 and 6:1-8:5 were made on a partial reading of the packets"),
    ("P07", BA, "conditions", "the points of 6:1-8:5 that the first judge read only in part"),
    ("P07", C + "comparison_PBRW2.json", "summary", "the accepted rows need no further correction"),
    ("P07", C + "comparison_PBRW4.json", "summary", "So the accepted rows need five small corrections in three rows, all tier or disclosure, none touching a span or a quotation"),
    ("P07", C + "comparison_PBRW4B.json", "summary", "On the other points the first ruling stands: I was wrong in step one to replace the writer's reasons"),
    ("P07", C + "ruling_PBRW4B.json", UU + "[0]", "For three boundaries that was not fully possible with the packets as cut"),
    ("P07", C + "confirm_WBF.json", UU + "[2]", "The reading is measured by the orchestrator; this is what was displayed"),
    ("P07", L + "ruling_PB_W4.json", UU + "[8]", "their per-row checks through a script view cut at 700 characters a field"),
    ("P07", L + "ruling_PB2_W5.json", UU + "[7]", "The brief marks those inputs READ whole; a point that stands only in a HOLDS record or a per-row check was not seen by this lane"),
]

res = []
for pid, rel, where, q in CHECKS:
    b, s, src = openf(rel)
    r = {"proposal": pid, "path": rel, "sha256": s, "source": src, "looked_for": q, "where_claimed": where}
    if b is None:
        r.update(holds=None, found="file not openable by this lane: " + src)
        res.append(r)
        continue
    t = b.decode("utf-8")
    nq = norm(q)
    if where.startswith("line:"):
        n = int(where[5:])
        lines = t.split("\n")
        at = nq in norm(lines[n - 1]) if n <= len(lines) else False
        other = [i + 1 for i, x in enumerate(lines) if nq in norm(x)]
        r.update(holds=bool(other), at_claimed_place=at, found="lines containing the words: %s" % other)
    else:
        d = json.loads(t)
        hits = [p for p, v in walk(d) if nq in norm(v)]
        at = any(p == where or p.startswith(where) for p in hits)
        r.update(holds=bool(hits), at_claimed_place=at, found="json paths containing the words: %s" % hits[:4])
    res.append(r)

# ---- recounts
M = {}
lens = sorted(p for p in mpaths if re.search(r"review/landed/lens_[^/]+\.json$", p))
M["lens_packets"] = len(lens)
tc = Counter()
nf = 0
rule9 = 0
uu_n = 0
verd = {"L2O": Counter(), "L2": Counter()}
notpinned_py = 0
for p in lens:
    b, s, src = openf(p)
    d = json.loads(b.decode("utf-8"))
    fs = d.get("findings") or []
    nf += len(fs)
    for f in fs:
        tc[str(f.get("tier"))] += 1
        if "rule 9" in json.dumps(f, ensure_ascii=False):
            rule9 += 1
    uu_n += len(d.get(UU) or [])
    m = re.search(r"lens_(L2O|L2)_W\d+\.json$", p)
    if m:
        def wv(x):
            if isinstance(x, dict):
                v = x.get("verdict")
                if v in ("HOLDS", "CONFLICTS", "UNAVAILABLE"):
                    verd[m.group(1)][v] += 1
                for y in x.values():
                    wv(y)
            elif isinstance(x, list):
                for y in x:
                    wv(y)
        wv(d)
M["lens_findings"] = nf
M["finding_tier_field"] = dict(tc)
M["findings_with_rule_9"] = rule9
M["lens_uncertainty_entries"] = uu_n
M["verdict_records"] = {k: dict(v) for k, v in verd.items()}
M["lens_sha_all_expected"] = all("SHA_NOT" not in opened[p][2] for p in lens)

# strategy
b, s, src = openf(ST)
lines = b.decode("utf-8").split("\n")
M["strategy_no_pilcrow_after_against_lines"] = [i + 1 for i, x in enumerate(lines) if re.search(r"// against:.*no pilcrow", x)]
M["strategy_lines_with_against"] = sum(1 for x in lines if "// against:" in x)

# rows
rows_rel = "sp_durable/Rev/rows_v1_final.jsonl"
b, s, src = openf(rows_rel)
rows = [json.loads(x) for x in b.decode("utf-8").split("\n") if x.strip()]
M["rows"] = len(rows)
py = Counter()
meas = 0
meas_rows = 0
for r in rows:
    t = json.dumps(r, ensure_ascii=False)
    for n in set(re.findall(r"[A-Za-z0-9_]+\.py", t)):
        py[n] += 1
    c = t.count("MEASURED")
    meas += c
    meas_rows += (c > 0)
M["py_names_in_rows"] = dict(py)
M["py_names_count"] = len(py)
M["MEASURED_occurrences"] = meas
M["rows_with_MEASURED"] = meas_rows
M["rows_with_recorded_offset"] = sum(1 for r in rows if "recorded offset" in json.dumps(r, ensure_ascii=False))
M["rows_with_no_morphology_layer"] = sum(1 for r in rows if "no morphology layer" in json.dumps(r, ensure_ascii=False))
bases = Counter(os.path.basename(p) for p in mpaths)
M["py_names_that_are_manifest_basenames"] = [n for n in py if n in bases]
wl = {}
for o in man["outputs"]:
    if re.fullmatch(r"writer_W\d+", str(o.get("lane"))):
        wl.setdefault(o["lane"], set()).add(os.path.basename(o["path"]))
M["writer_lane_outputs"] = {k: sorted(v) for k, v in sorted(wl.items())}
M["manifest_lane_names_like_writer"] = sorted({str(o.get("lane")) for o in man["outputs"] if "writer" in str(o.get("lane")).lower()})[:30]

# notes and comparisons
for n in ("5", "6", "8", "9", "10"):
    b, s, src = openf(C + "notes_WBN%s.json" % n)
    if b:
        d = json.loads(b.decode("utf-8"))
        M["notes_WBN" + n] = {k: len(d[k]) for k in ("for_end_review", "corrections_on_accepted") if k in d}
for n in ("PBRW2", "PBRW4", "PBRW4B"):
    b, s, src = openf(C + "comparison_%s.json" % n)
    if b:
        d = json.loads(b.decode("utf-8"))
        M["comparison_" + n] = {k: len(v) for k, v in d.items() if isinstance(v, list)}
    b, s, src = openf(C + "ruling_%s.json" % n)
    if b:
        d = json.loads(b.decode("utf-8"))
        M["ruling_" + n + "_boundary_rulings"] = len(d.get("boundary_rulings") or [])

files = [{"path": k, "sha256": v[1], "source": v[2]} for k, v in sorted(opened.items())]
with open(OUT + r"\work\evidence_checks.json", "w", encoding="utf-8", newline="\n") as f:
    json.dump({"checks": res, "recounts": M, "files_opened": files}, f, ensure_ascii=False, indent=1)

bad = [r for r in res if not r["holds"] or not r.get("at_claimed_place")]
print("checks", len(res), "hold", sum(1 for r in res if r["holds"]), "hold_at_claimed_place", sum(1 for r in res if r.get("at_claimed_place")))
for r in bad:
    print("NOT-CLEAN", r["proposal"], r["path"].split("/")[-1], r["where_claimed"], "|", r["looked_for"][:50], "|", r["found"][:160])
print(json.dumps(M, ensure_ascii=False)[:3500])
print("files opened", len(files), "unexpected sha", [f["path"] for f in files if f["source"] and "SHA_NOT" in f["source"]])
