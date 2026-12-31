import json, sys, re, hashlib, subprocess, copy
sys.path.insert(0, r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_L2O_W1\work")
from common import *
PART = json.load(open(R + r"\strategy_plan_Rev.json", encoding="utf-8"))
items = [json.loads(l) for l in open(WK + r"\items.jsonl", encoding="utf-8")]
assert [i["row_id"] for i in items] == list(ROWS)
FIELDS = list(ROWS["W1-001"])
finds = [f for i in items for f in i["findings"]]
assert [f["id"] for f in finds] == [f"L2O-W1-{n:03d}" for n in range(1, len(finds) + 1)]
# ---- corrected private copy
cor = copy.deepcopy(ROWS)
for f in finds:
    assert f["field"] in FIELDS
    c = f["exact_correction"]
    if c is None: continue
    v = cor[f["row_id"]][f["field"]]
    if isinstance(c["old"], str):
        assert v.count(c["old"]) == 1, f["id"]
        cor[f["row_id"]][f["field"]] = v.replace(c["old"], c["new"])
    else:
        assert v == c["old"], f["id"]; cor[f["row_id"]][f["field"]] = c["new"]
CP = WK + r"\W1_rows_corrected.jsonl"
with open(CP, "w", encoding="utf-8", newline="\n") as h:
    for r in cor.values(): h.write(json.dumps(r, ensure_ascii=False) + "\n")
def run(tool, *a):
    p = subprocess.run([sys.executable, "-B", tool, *a], capture_output=True, text=True, encoding="utf-8", cwd=WK)
    return p.returncode, p.stdout
res = {}
for n, t, a in [("suite", R + r"\tools\run_validator_suite.py", [CP]), ("cite", R + r"\tools\citation_sweep.py", [CP]), ("marks", R + r"\tools\check_marks.py", [CP]), ("tiling", R + r"\tools\check_tiling.py", [CP, "--range", "Rev.1.1-Rev.1.20"]), ("part", R + r"\writer_lanes\_validate_writer_part_rev.py", [CP, "--part", "W1"])]:
    rc, o = run(t, *a); j = json.loads(o); res[n] = (rc, j)
    print(n, rc, j.get("hard_status") or j.get("status") or j.get("verdict"), j.get("per_check", ""), j.get("flags", "") or j.get("problems", ""))
# ---- target answers
tg = [x if isinstance(x, str) else (x.get("target") or x.get("item") or x.get("text")) for x in PART["scrutiny_targets"]]
pick = lambda s: next(t for t in tg if t and s in t)
T1, T2, T3 = pick("1:1-8 title"), pick("hymns as unit closers"), pick("Majority-text")
targets = [
 {"target": T1, "rows": list(ROWS), "follows_disposition": True, "evidence": [
   "Parents: W1-001 is P01 (1:1-1:3), W1-002 to W1-004 tile P02 (1:4-1:8), W1-005 to W1-007 tile P03 (1:9-1:20); check_tiling.py GREEN, 20 of 20 verses, no row across 1:3/1:4 or 1:8/1:9.",
   "The beatitude at 1:3 closes W1-001 and is no row of its own; the row argues it from the device rule and from the clause that ends rp:Rev.1.3.",
   "W1-003 (1:7) and W1-004 (1:8) carry medium_low. W1-003 writes its speaker contested (John or God); no RP word of 1:7 has a first-person parse in the layer. W1-004 names God on the formula inside rp:Rev.1.8.",
   "Both rows cite the grade B of the seams they touch. Findings L2O-W1-001 and L2O-W1-004 to L2O-W1-009 touch labels, tiers and one mark conclusion, and move none of this."]},
 {"target": T2, "rows": ["W1-002", "W1-005"], "follows_disposition": True, "evidence": [
   "No row of W1 is typed hymn and none of the ten hymns of strategy §7 lies in 1:1-1:20. The doxology at 1:6 stays in the epistolary row W1-002 and closes it on the amen; the doxology opens no unit.",
   "The marker at 1:10 (EN_PNEUMATI_PAIRS of rev_device_inventory.json, one pair in chapter 1) stands inside W1-005, the second verse of P03. The row says that it opens nothing by itself and corroborates P03, and rests its onset on 1:9.",
   "The same words open 1:10 in both witnesses, contiguous and unsigned in sbl:Rev.1.10 (s02_bytes.py)."]},
 {"target": T3, "rows": ["W1-002", "W1-005", "W1-006", "W1-007"], "follows_disposition": True, "evidence": [
   "Recomputed with rev_lib.skeleton, RP and SBLGNT differ in W1 at 1:4, 1:5, 1:9, 1:10, 1:12, 1:13, 1:15, 1:16, 1:18 and 1:20, the same ten verses as pmarks_Rev.json; the rows list each of them in its own span.",
   "SBLGNT's wording is disclosed with its signs wherever a row quotes RP across the difference: 1:4 and 1:5 (W1-002), 1:10 (W1-005), 1:12 and 1:13 (W1-006), 1:18 and 1:20 (W1-007). At 1:5 the WEB follows RP's verb, and W1-002 quotes and tiers that.",
   "The rows name no Nestle-Aland reading. At 1:9, 1:15 and 1:16 the rows record a difference without its wording; no RP words are quoted across those differences, so rule 10 is met.",
   "One sentence of W1-002 misreports its own quotation at 1:5 (L2O-W1-002), and RP's adverb at 1:12 is disclosed without its bearing on the seam 1:11/1:12 (L2O-W1-011, L2O-W1-015)."]},
]
TB = "SP/Rev/tools/"; CPY = "work/W1_rows_copy.jsonl"; CPC = "work/W1_rows_corrected.jsonl"
s = res["suite"][1]
tool_runs = [
 {"tool": "work/s00_pins.py", "args": "", "rc": 0, "result": "26 pins read, 26 digests match"},
 {"tool": TB + "run_validator_suite.py", "args": CPY, "rc": 0, "result": "hard_status GREEN; 9 of 11 members GREEN or clean (greek_normalize_dryrun ok=129, defects=0); universals 12 FLAGS and register 304 FLAGS, triage only (316)"},
 {"tool": TB + "check_tiling.py", "args": CPY + " --range Rev.1.1-Rev.1.20", "rc": 0, "result": "GREEN, 20 of 20 verses, 7 decisions, 0 problems"},
 {"tool": TB + "citation_sweep.py", "args": CPY, "rc": 0, "result": "GREEN, 0 problems"},
 {"tool": TB + "check_marks.py", "args": CPY, "rc": 0, "result": "GREEN, 0 flags"},
 {"tool": "SP/Rev/writer_lanes/_validate_writer_part_rev.py", "args": CPY + " --part W1", "rc": 0, "result": "verdict GREEN, tiling EXACT, 2 warnings (one-verse rows W1-003 and W1-004)"},
 {"tool": "work/s02_bytes.py", "args": "", "rc": 0, "result": "122 Greek runs of the rows collated to the cited verse and witness, 0 bad; 2 WEB quotations found; marks, offset 41, signs and 10 difference verses recomputed"},
 {"tool": "work/s03_layer.py, s04_tokens.py, s05_lex.py, s06_flags.py", "args": "", "rc": 0, "result": "945 word rows and 170 lemma rows read; no twin pair of 1:1-1:20 differs in decoded case, gender, number, person or mood; 17 pairs differ in part-of-speech label; one finite verb in 1:13-1:16 in each edition"},
 {"tool": "work/s07_assemble.py: the five tools again", "args": CPC + " (every exact_correction applied)", "rc": max(v[0] for v in res.values()), "result": f"suite {s['hard_status']}, citation_sweep {res['cite'][1]['status']}, check_marks {res['marks'][1]['status']}, check_tiling {res['tiling'][1]['status']}, part validator {res['part'][1]['verdict']}; the corrections apply together without overlap. First pass: the part validator returned RED (rc 1, C6) on the first wording of the correction in L2O-W1-011, which quoted RP at 1:12 without SBLGNT's wording; the wording was repaired and all five tools were run again"},
 {"tool": "work/show.py, s01_context.py, rows_a.py, rows_b.py, common.py, fix011.py", "args": "", "rc": 0, "result": "views of the rows and pinned sources, the seven saved row records (items.jsonl, cursor DONE), and the repair of the L2O-W1-011 wording"},
]
from collections import Counter
bt = Counter(f["tier"] for f in finds)
doc = {"attempt_id": "rev_review_l2o_w1_a1", "execution_id": "rev_review_l2o_w1_a1#e1", "book": "Rev", "lane": "L2O", "part": "W1", "model_ordered": "claude-opus-5-5",
 "rows_file": {"path": "Rev/writer_landed/W1/W1_rows.jsonl", "sha256": hashlib.sha256(open(R + r"\writer_landed\W1\W1_rows.jsonl", "rb").read()).hexdigest()},
 "rows_reviewed": list(ROWS), "findings": finds,
 "rows_checked": [{"row_id": i["row_id"], "checks": i["checks"], "layer_recheck": i["layer_recheck"]} for i in items],
 "target_answers": targets, "tool_runs": tool_runs, "greek_collation": None,
 "end_review": [e for i in items for e in i["end_review"]],
 "summary": {"defects": sum(f["kind"] == "DEFECT" for f in finds), "concerns": sum(f["kind"] == "CONCERN" for f in finds), "by_tier": {k: bt.get(k, 0) for k in ("byte", "row", "tier", "wording")}},
 "unresolved_uncertainty": [
  {"what": "Whether an RP pilcrow's absence at a verse that is not a chapter's first may be weighed. This lane's brief (step 5) says never; strategy §8 rule 9 bars it in terms only at a chapter's first verse, and strategy §5 itself lists 'no pilcrow' at 8:2 in an against cell. Where the two differ the strategy wins, so this is also a finding against the brief.", "why_it_matters": "L2O-W1-003, L2O-W1-010 and L2O-W1-016 turn on it; they are CONCERN and not DEFECT for that reason."},
  {"what": "The syntax of the first words of 1:20. Both editions' parses say nominative (REPORTED), the neuter form would also fit an accusative, and the noun joined to it is accusative. No syntax layer is staged.", "why_it_matters": "L2O-W1-019: the row uses the object reading against a rival; the rejection stands without it."},
  {"what": "The force of RP's adverb at 1:12 as a link back to 1:9. The lexicon entries give the place sense (REPORTED); that it binds the seam is a reading (INFERRED), and only RP has the word.", "why_it_matters": "It is the one Greek signal in RP against the onset of W1-006, whose grade medium already allows for doubt."},
  {"what": "Rev 2:1 lies outside this part's word-study extract (header verse_range 1:1 to 1:20), and the unit file of the 18 parse disagreements is not pinned to this lane, so claims on 2:1 were tested on bytes only and the parse disagreements were recomputed from the extract.", "why_it_matters": "end_review lists every twin pair of 1:1-1:20 whose part-of-speech label differs and whose Byzantine code is decoded; the two pairs coded HEB on the Byzantine side (1:6 and 1:7) are left out because the layer rules bar decoding them."},
  {"what": "Strategy §8 rule 2 asks for the count of quotations checked; the rows carry none, and the writer's own report is not pinned to this lane (UNAVAILABLE).", "why_it_matters": "No finding is made; the recount here is 122 Greek runs and 2 WEB quotations, all found."}],
 "e19_selfreport": "I ran no listing, no glob and no recursive search; every file was opened by its exact path, and everything I wrote is inside my OUT directory. One slip to report: the save helper in work/common.py called os.path.exists on one exact path, my own work/items.jsonl, before each append; it probed no directory and no other file. A second slip, against the brief's Python rule: one five-line repair script (work/fix011.py) and one read-only print of the finished findings were entered through a shell heredoc and not through the file-writing tool. I ran no git command and opened no transcript.",
 "limit": "one lens; candidate-only, non-authorizing research review"}
# ---- Greek collation of the deliverable
G = r"\u0370-\u03ff\u1f00-\u1fff\u2e00-\u2e05\u0300-\u036f"
RUN = re.compile(f"[{G}](?:[{G} ,.;\u00b7\u2019\u02bc\u2014]*[{G}])?")
def strs(v):
    if isinstance(v, str): yield v
    elif isinstance(v, list):
        for x in v: yield from strs(x)
    elif isinstance(v, dict):
        for x in v.values(): yield from strs(x)
allv = {w: "\n".join(t.values()) for w, t in TX.items()}
def ok(q, src): return re.search(r"(?<![^\W\d_])" + re.escape(q) + r"(?![^\W\d_])", src) is not None
n = cited = split = 0; bad = []
for t in strs(doc):
    for m in RUN.finditer(t):
        q = m.group(0); n += 1
        c = re.match(r"\s*\((rp|sbl):Rev\.(\d+\.\d+)", t[m.end():])
        if c:
            cited += 1
            if not ok(q, TX[c.group(1)]["Rev." + c.group(2)]): bad.append(("cited", q, c.group(0)))
        elif not (ok(q, allv["rp"]) or ok(q, allv["sbl"])):
            split += 1
            for p in q.split(", "):
                if not (ok(p, allv["rp"]) or ok(p, allv["sbl"])): bad.append(("free", q, p))
print("deliverable greek runs", n, "cited", cited, "lists split at comma", split, "bad", bad)
assert not bad
doc["greek_collation"] = {"strings_checked": n, "all_found": True, "method": f"work/s07_assemble.py: every Greek-script run in every string of this deliverable, word-bounded and byte-exact, against SP/Rev/Rev_rp.txt and SP/Rev/Rev_sbl.txt; {cited} runs followed by a ref were tested against that verse of that witness; {split} runs are comma lists of single slices and were tested piece by piece; the rows' own 122 runs were tested the same way by work/s02_bytes.py"}
for f in finds: assert ("no_correction_reason" in f) == (f["exact_correction"] is None)
b = (json.dumps(doc, ensure_ascii=False, indent=1) + "\n").encode("utf-8")
assert b"\r" not in b
open(OUT + r"\lens_L2O_W1.json", "wb").write(b)
print(hashlib.sha256(b).hexdigest(), len(b), doc["summary"], "recheck", sum(len(i["layer_recheck"]) for i in items), "end_review", len(doc["end_review"]))
for i in ("sbl:Rev.1.20:0", "sbl:Rev.1.20:12", "sbl:Rev.1.20:14"): print(i, W[i]["token"], W[i]["parse_code"]["value"])
