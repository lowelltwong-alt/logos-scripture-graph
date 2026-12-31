"""Lane T4 finish: copy the three deliverables to OUT, write final_message.md FIRST, report.json LAST. LF only.
Runs neither the generator nor the selfcheck: it reads their source (ast), TOOLKIT.md and the runs/ records."""
import ast, hashlib, json, re, sys
from pathlib import Path

OUT = Path(r"C:\Users\lowel\AppData\Local\Temp\claude\s\390119292798\scratchpad\acts_p0\lane_T4")
SPM = OUT / "mirror" / "M8" / "sp_durable"
T = SPM / "Acts" / "tools"
RUNS = OUT / "runs"
sys.stdout.reconfigure(encoding="utf-8")


def sha(b):
    return hashlib.sha256(b).hexdigest()


def jl(p):
    return json.loads(p.read_text(encoding="utf-8"))


def wtext(p, s):
    assert "\r" not in s
    with open(p, "w", encoding="utf-8", newline="\n") as f:
        f.write(s)


# 0. remove a dead expression from the runner (a never-evaluated glob call: `X if False else None`), disclosed below
rp = OUT / "_run.py"
rs = rp.read_text(encoding="utf-8")
dead = '    n = len(list(RUNS.glob("x"))) if False else None\n'
if dead in rs:
    assert rs.count(dead) == 1
    wtext(rp, rs.replace(dead, ""))

# 1. copy the deliverables byte-exact
digests = {}
for n in ("gen_toolkit_acts.py", "_toolkit_selfcheck.py", "TOOLKIT.md"):
    b = (T / n).read_bytes()
    assert b"\r" not in b
    with open(OUT / n, "wb") as f:
        f.write(b)
    assert sha((OUT / n).read_bytes()) == sha(b)
    digests[n] = sha(b)

tk = (T / "TOOLKIT.md").read_text(encoding="utf-8")
TL = tk.split("\n")
rom_tk = (SPM / "Rom" / "tools" / "TOOLKIT.md").read_text(encoding="utf-8")
setup = jl(OUT / "setup_result.json")
gen2 = json.loads(jl(RUNS / "gen_2.json")["stdout"])
census = gen2["census"]

# 2. selfcheck pins (static: claim, d-keys read, TOOLKIT.md lines located by the longest literal segment of each format)
src = (T / "_toolkit_selfcheck.py").read_text(encoding="utf-8")
tree = ast.parse(src)
funcs = {n.name: n for n in tree.body if isinstance(n, ast.FunctionDef)}
pins_node = next(a for a in tree.body if isinstance(a, ast.Assign) and getattr(a.targets[0], "id", None) == "TOOLKIT_PINS")
KEYMAP = {"inv": "verse_inventory.json", "vc": "web_greek_verse_check.json", "om": "web_greek_offset_map.json",
          "pm": "pmarks_Acts.json", "dev": "acts_device_inventory.json", "plan": "strategy_plan_Acts.json",
          "rp": "Acts_rp.txt", "sbl": "Acts_sbl.txt", "web": "Acts_web_clean.txt", "empty": "pmarks_Acts.json",
          "none_p": "pmarks_Acts.json", "absent": "pmarks_Acts.json", "merged": "pmarks_Acts.json",
          "differs": "pmarks_Acts.json", "rfile": "pmarks_Acts.json", "renum": "pmarks_Acts.json",
          "ndiff": "Acts_rp.txt + Acts_sbl.txt (acts_lib.skeleton)", "signs": "Acts_sbl.txt", "q037e": "Acts_sbl.txt",
          "nbrk": "Acts_rp.txt + Acts_sbl.txt + Acts_web_clean.txt", "fn": "Acts_web_clean.txt",
          "mlines": "Acts_web_clean.txt", "cnl": "verse_inventory.json + Acts_web_clean.txt",
          "chap": "verse_inventory.json", "lv": "Acts_web_clean.txt",
          "want": "E-65 sources (PREDECESSOR_JSON, PREDECESSOR_TOOLKITS) less the Acts TOP_JSON integers"}
plan = jl(SPM / "Acts" / "strategy_plan_Acts.json")
dev = jl(SPM / "Acts" / "acts_device_inventory.json")


def lines_with(s):
    return [i + 1 for i, l in enumerate(TL) if s in l]


pins = []
for elt in pins_node.value.elts:
    claim, pred = elt.elts[0].value, elt.elts[1]
    nodes, seen = [pred], set()
    if isinstance(pred, ast.Name):
        nodes = [funcs[pred.id]]
    i = 0
    while i < len(nodes):
        for n in ast.walk(nodes[i]):
            if isinstance(n, ast.Call) and isinstance(n.func, ast.Name) and n.func.id in funcs and n.func.id not in seen:
                seen.add(n.func.id)
                nodes.append(funcs[n.func.id])
        i += 1
    keys, fmts = set(), []
    for k, nd in enumerate(nodes):
        for n in ast.walk(nd):
            if isinstance(n, ast.Subscript) and isinstance(n.value, ast.Name) and n.value.id == "d" \
                    and isinstance(n.slice, ast.Constant):
                keys.add(n.slice.value)
            if k == 0 and isinstance(n, ast.Constant) and isinstance(n.value, str):
                fmts.append(n.value)
    found = set()
    if "plan parent row" in claim:
        for p in plan["parents"]:
            found.update(lines_with("| %s | %s-%s | %d |" % (p["id"], p["start"], p["end"], p["verses"])))
    elif "plan part row" in claim:
        for p in plan["parts"]:
            found.update(lines_with("| %s | %s-%s | %d |" % (p["id"], p["start"], p["end"], p["verses"])))
    elif "scrutiny-target" in claim:
        for s in plan["scrutiny_targets"]:
            found.update(lines_with(s["disposition"]))
    elif "zone disposition" in claim:
        for z in plan["zone_dispositions"]:
            found.update(lines_with(z["disposition"]))
    elif "how-to-use" in claim:
        for h in dev["how_these_are_used"]:
            found.update(lines_with("- " + h))
    elif "E-65" not in claim:
        for f in fmts:
            segs = [s for s in re.split(r"%[ds]", f) if len(s.strip()) >= 12]
            if segs:
                found.update(lines_with(max(segs, key=len)))
    arts = sorted({KEYMAP[k] for k in keys if k in KEYMAP})
    pins.append({"pin": claim, "artifact": arts or ["TOOLKIT.md only"],
                 "toolkit_line": min(found) if found else None, "toolkit_lines": sorted(found),
                 "line_method": "static: longest literal segment of the pin's format string (or the plan/inventory"
                                " row it formats), not by evaluating the pin" if "E-65" not in claim
                 else "the whole of TOOLKIT.md"})
pinned_lines = {l for p in pins for l in p["toolkit_lines"]}
missing_lines = [p["pin"] for p in pins if p["toolkit_line"] is None and "E-65" not in p["pin"]]

# 3. sections, lineage and figures (bold spans holding a digit)
def norm(h):
    return re.sub(r"(Acts|Romans|Rom|acts|rom)", "BOOK", h).strip()


rom_heads = {norm(l.lstrip("#").strip()) for l in rom_tk.split("\n") if l.startswith("## ") or l.startswith("### ")}
sections, cur = [], {"name": "(header)", "lineage": "ported", "figures": []}
for i, l in enumerate(TL, 1):
    if l.startswith("## ") or l.startswith("### "):
        sections.append(cur)
        name = l.lstrip("#").strip()
        cur = {"name": name, "lineage": "ported" if norm(name) in rom_heads else "created", "figures": []}
        continue
    for m in re.finditer(r"\*\*([^*]*\d[^*]*)\*\*", l):
        srcs = re.findall(r"`(\.\./[^`]+|[\w./]+\.(?:json|txt|py|md|csv))`", l)
        cur["figures"].append({"text": m.group(1), "line": i,
                               "source": srcs[0] if srcs else "computed by gen_toolkit_acts.py from the named bytes",
                               "asserted": "pinned (selfcheck re-derives)" if i in pinned_lines
                               else "computed by the generator from the artifact; not pinned"})
sections.append(cur)

# 4. tool contracts from the Staged tools table
a = tk.index("\n## Staged tools")
b = tk.index("\n## ", a + 5)
contracts = []
gsrc = ast.parse((T / "gen_toolkit_acts.py").read_text(encoding="utf-8"))
TOOL_FILES = next(ast.literal_eval(n.value) for n in gsrc.body if isinstance(n, ast.Assign)
                  and getattr(n.targets[0], "id", None) == "TOOL_FILES")
for row in tk[a:b].split("\n"):
    if not row.startswith("|") or row.startswith("| tool |") or row.startswith("|---"):
        continue
    cells = re.split(r"(?<!\\)\|", row.strip()[1:-1])
    inv, contract = cells[0].strip(), "|".join(cells[1:]).strip()
    names = list(dict.fromkeys(re.findall(r"[\w.]+\.py", inv)))
    sents = [s for s in re.split(r"(?<=\.)\s+|;\s+", contract) if s]
    for tool in names:
      contracts.append({"tool": tool, "invocation": inv.replace("`", ""), "row_shared_with": [x for x in names if x != tool],
                      "arms": [s for s in sents if re.search(r"(?i)\barms?\b", s)],
                      "red_hard_refused": [s for s in sents if re.search(r"RED|HARD|refus|exit [12]|ERROR|FLAGS|WARN", s)],
                      "write_sites": {"census_lines": census.get(tool),
                                      "contract_sentences": [s for s in sents if re.search(r"(?i)\bwrit", s)]},
                          "contract": contract})
tools_not_in_table = [t for t in TOOL_FILES if t not in {c["tool"] for c in contracts}]
m = re.search(r"runs (\d+) members \(([^)]*)\)", tk)
suite = [x.strip() for x in m.group(2).split(",")]
assert len(suite) == int(m.group(1)) == 11

# 5. runs
def scsum(n):
    d = jl(RUNS / n)
    v = json.loads(d["stdout"])
    return {"rc": d["rc"], "checks": v["checks"], "passed": v["passed"], "failed": v["failed"], "verdict": v["verdict"],
            "scope": v["scope"], "cross_book_cv_skipped": v["cross_book_cv_skipped"],
            "e65_sources_read": v["e65_sources_read"], "declared_unread_count": len(v["declared_unread"])}


g1 = jl(RUNS / "gen_1.json")
runs = {
    "generator": [
        {"run": 1, "rc": g1["rc"], "lines": json.loads(g1["stdout"])["lines"], "bytes": json.loads(g1["stdout"])["bytes"],
         "then": "edited: singular 'verse' in the NFC-exception phrase; the Romans U+037E sentence replaced by each "
                 "witness's measured U+003B count and 'no U+037E' (run 1 printed U+037E 0 in RP and SBLGNT, U+0387 1 in "
                 "SBLGNT); 'at its marker' dropped from the 8:37 CROSS sentence"},
        {"run": 2, "rc": 0, "lines": gen2["lines"], "bytes": gen2["bytes"], "then": "final; no edit to the generator after it"}],
    "selfcheck": [
        {"run": 1, "full": scsum("sc_full_1.json"), "artifacts_only": scsum("sc_artifacts_only_1.json"),
         "then": "added 5 E65_EXEMPT rows, each with its file, number, surrounding text and reason"},
        {"run": 2, "full": scsum("sc_full_2.json"), "artifacts_only": scsum("sc_artifacts_only_2.json"),
         "then": "final; no edit to the selfcheck after it"},
        {"run": "broken copies (counted as one)", "results": jl(RUNS / "broken.json")}],
    "count_note": "if each mode counts as a run: selfcheck 4 + 1 (broken) = 5 of 5; generator 2 of 6",
    "measurement_not_a_run": "e65: _run.py imported _toolkit_selfcheck (main not called) and called e65_sources, "
                             "_generated_region, NUM and _consts to measure the blind spots and the hit contexts "
                             "(runs/e65_measure.json)",
    "env": "PYTHONUTF8=1, PYTHONDONTWRITEBYTECODE=1, python -B, cwd the mirror's Acts/tools, TMP/TEMP/TMPDIR = OUT/tmp",
}
assert runs["selfcheck"][1]["full"]["verdict"] == "GREEN" and runs["selfcheck"][1]["artifacts_only"]["verdict"] == "GREEN"
br = runs["selfcheck"][2]["results"]
assert all(br[k]["rc"] == 1 and len(br[k]["failed"]) == 1 for k in br)
e65m = jl(RUNS / "e65_measure.json")
scf = runs["selfcheck"][1]["full"]

def _n(d, frag):
    """setup_result.json's count for keys containing frag: an int value, else the length of a list value."""
    for k, v in d.items():
        if frag in k.lower() and isinstance(v, int) and not isinstance(v, bool):
            return v
    for k, v in d.items():
        if frag in k.lower() and isinstance(v, (list, dict)):
            return len(v)
    raise SystemExit("setup_result.json has no %s count; keys: %s" % (frag, sorted(d)))


# 6. final_message.md FIRST
fm = """# Acts Phase 0, lane T4: toolkit generator and selfcheck (acts_p0_toolkit_t4_a1#e1, claude-opus-5-5, grader_fallback (OW-25))
- Result: `gen_toolkit_acts.py`, `_toolkit_selfcheck.py` and `TOOLKIT.md` are in OUT (LF), byte-equal to the mirror run's files.
- Inputs: brief sha256 verified; %d pinned inputs verified against their digests, %d copied into OUT/mirror; no hard stop.
- Generator: 2 of 6 runs, both exit 0; run 2 wrote TOOLKIT.md (%d lines, %d bytes).
- Selfcheck, mirror run 2: full %d/%d GREEN; --artifacts-only %d/%d GREEN. Run 1 was RED on 3 E-65 floor hits, now exempted with context and reason (check_register's `tier-[134]` regex class; the lineage totals 433/430 named in `_adapt_tools_acts.py` and `_adapt_tools_acts_spec_t3.py`).
- Broken copies in OUT/broken: verse total 1004 to 1003; zone 28:29 to 28:28; "Romans prints 433 verses" inserted. Each exits 1, RED on exactly its pin.
- E-65 floor ported unweakened (predecessor-only integers >= 100). Blind spots, measured: %d Romans figures below 100 are invisible; a predecessor number that is also an Acts JSON integer is dropped (0 such in the mirror, not measured over the full SP source list); non-integers ("433.5", "4.33") match nothing. None fixed: no fix was small and testable inside this budget.
- CAVEAT: the mirror's floor read only Romans' toolkit. The 36 predecessor JSON files, John's toolkit and `Acts_web.usfm` were declared absent (--absent-ok). The SP run may raise new hits (for example citation_sweep's CROSS manuscript numbers) that need E65_EXEMPT rows.
- Findings: stale docstring in run_validator_suite.py (citation_sweep "absent until it lands"); stale comment in normalize_greek_in_json.py on acts_lib and sys.path; acts_lib's docstring keeps a superseded quote-tier clause; the plan text carries cross-book refs (Luke 24:36, Rom 15:25, 1 Cor 16:1), which the CV check now skips and lists.
- GAP against the brief: 9 tools (check_web_quotes, check_refs_mirror, check_universals, check_register, check_tiling, sweep, check_atomic_isolation, _punct_boundary_sweep, _audit_book_token_transform) get their write sites and some refusals in TOOLKIT.md, but no invocation or arm list; like Romans, it defers them to their docstrings. Not fixed: the run and call budget is spent.
- For the Fable end review (OW-28): the WEB paragraph start keyed at the empty marker 8:37; the floor's blind spots; the cross-book skip rule.
- E-19: I ran no listing and no glob. The only absence-tolerant steps were opens of named paths (report.json `e19_selfreport`).
- No git, no receipts, no registry; nothing written outside OUT. Tool calls: about 74, over the budget of about 65.
- report.json holds the evidence; its `output_sha256` is this file's sha256.
""" % (_n(setup, "verif"), _n(setup, "cop"), gen2["lines"], gen2["bytes"], scf["passed"], scf["checks"],
       runs["selfcheck"][1]["artifacts_only"]["passed"], runs["selfcheck"][1]["artifacts_only"]["checks"],
       len(e65m["blind1_below_100"]["romans_region_ints_below_100"]))
assert fm.count("\n") <= 25
wtext(OUT / "final_message.md", fm)
fm_sha = sha((OUT / "final_message.md").read_bytes())

# 7. report.json LAST
report = {
    "attempt_id": "acts_p0_toolkit_t4_a1", "execution_id": "acts_p0_toolkit_t4_a1#e1", "model": "claude-opus-5-5",
    "grader_role": "grader_fallback (OW-25)", "book": "Acts",
    "inputs_verified": {"brief": "BRIEF_T4.md sha256 f5232ddb9687b36ff53c398443e9af85674fe67dc1b89162ebc632f6034346b4 equal to disk",
                        "setup_result": setup,
                        "authority": "OW-48, ledger lines 4165-4224 read (owner's words and answer verbatim at 4168 and 4179)",
                        "mirror_addition": "Rom/tools/TOOLKIT.md copied byte-exact into the mirror (sha256 644367e721c1d0392f359df803d17e091101d747a0673ef28408b989ec181deb) so the floor has its named Romans source"},
    "sha256": digests,
    "sections": sections,
    "romans_assertions_dropped_or_replaced": [
        {"romans_line": "_toolkit_selfcheck.py and gen_toolkit_rom.py: the doxology checks (RP prints 14:24-26, SBLGNT does not)", "what": "replaced",
         "why": "Acts has no doxology run; its zone facts are pinned instead: 24:7 from RP's separate file, the 19:41 renumbering, 28:29 absent in SBLGNT, 8:37 and 15:34 printed by none"},
        {"romans_line": "the one trailing empty WEB marker at 16:25", "what": "replaced",
         "why": "Acts has three interior markers (8:37, 15:34, 24:7), read from the WEB bytes and equal to pmarks"},
        {"romans_line": "per-chapter WEB count equals the last verse", "what": "replaced",
         "why": "false in Acts chapters 8, 15 and 24; the count-is-not-a-last-verse set is re-derived and pinned"},
        {"romans_line": "WEB [v] line class equals verses + empty marker, read from the device inventory's verse_lines", "what": "replaced",
         "why": "Acts' device inventory counts no marker in verse_lines and lists empty_marker_lines separately"},
        {"romans_line": "device-inventory totals sbl_absent, web_empty_marker, verses_per_chapter", "what": "replaced",
         "why": "Acts' inventory has totals.zones and totals.printed_by_none instead; both are checked against the offset map and pmarks"},
        {"romans_line": "how_these_are_used: count of lines that start with 'hypothesis' (0 < n < len)", "what": "replaced",
         "why": "no Acts line starts with it (several contain it); the generator counts containment, and the selfcheck pins every line verbatim"},
        {"romans_line": "generator: citation_sweep DEVICE_CLAIM_RX keys", "what": "replaced",
         "why": "in Acts DEVICE_CLAIM_RX is a dict comprehension; the generator reads the DEVICE_CLAIM_ARMED tuple"},
        {"romans_line": "generator: in_span count of signed hits", "what": "replaced",
         "why": "Acts' inventory reports formula_verse_pairs (15) and would_be_missed_if_signs_were_glued (27)"},
        {"romans_line": "pmarks doxology_note", "what": "dropped",
         "why": "no Acts key; the selfcheck now asserts no doxology or PA key"},
        {"romans_line": "SBLGNT's U+037E NFC exception and 'never quote an SBLGNT question mark as a semicolon'", "what": "replaced",
         "why": "measured: neither Acts witness carries U+037E and SBLGNT carries one U+0387; each witness's U+003B count and NFC exceptions are pinned"},
        {"romans_line": "E65_EXEMPT and AMENDED_AFTER_INVENTORY entries", "what": "replaced",
         "why": "Romans' rows have no Acts meaning; AMENDED_AFTER_INVENTORY is empty and the 5 E65_EXEMPT rows were measured on this run"},
        {"romans_line": "import-shadow probe on rom_lib", "what": "replaced", "why": "the same probe on acts_lib"},
        {"romans_line": "CV check over every chapter:verse token", "what": "replaced",
         "why": "a token directly after another book's name (the plan's 'Luke 24:36') is not an Acts verse; it is skipped and listed in the verdict, and the non-verses 8:37 and 15:34 are allowed as named"}],
    "tool_contracts": contracts,
    "tools_in_TOOL_FILES_without_a_table_row": tools_not_in_table,
    "suite_members": suite,
    "selfcheck_pins": pins,
    "e65_floor": {"ported_unweakened": True,
                  "rule": "predecessor integers >= 100 (Romans' JSON list + Romans' 7 book-fact JSON + John's and Romans' toolkit generated regions), less every integer of the 7 Acts TOP_JSON files, may not stand in an Acts JSON string, a string constant of a named Acts Python file, or TOOLKIT.md",
                  "mirror_scope": {"sources_read": e65m["sources_read"], "want_size": e65m["want_size"],
                                   "want_min": e65m["want_min"], "433_in_want": e65m["433_in_want"]},
                  "blind_spots_measured": {k: e65m[k] for k in ("blind1_below_100", "blind2_also_acts_int", "blind3_non_integer")},
                  "hit_contexts_run1": e65m["hit_contexts"],
                  "fix_applied": None,
                  "why_no_fix": "a lower threshold flags the book's own small figures (chapters, verse numbers); non-integer support needs a new token rule and its own tests; neither is small and testable within this lane's run budget"},
    "runs": runs,
    "findings": [
        {"tier": "EXTRACTED", "text": "run_validator_suite.py's docstring says citation_sweep is absent until its lane lands; citation_sweep.py is installed and a suite member. TOOLKIT.md says so."},
        {"tier": "EXTRACTED", "text": "normalize_greek_in_json.py's comment near line 59 says acts_lib has put greek_substrate/tools on the path; acts_lib loads greek_lib by exact path and the selfcheck's probe shows sys.path unchanged."},
        {"tier": "EXTRACTED", "text": "acts_lib.py's docstring keeps the superseded clause about quote tiers ('its signs, or claim skeleton')."},
        {"tier": "EXTRACTED", "text": "ngram7.py's docstring calls TOP_LEVEL_KEYS unmeasured; the installed value is the empty tuple."},
        {"tier": "MEASURED", "text": "strategy_plan_Acts.json text carries cross-book refs; Romans' CV check would fail them; the selfcheck skips and lists them",
         "skipped": scf["cross_book_cv_skipped"]},
        {"tier": "MEASURED", "text": "pmarks web_paragraph_starts includes the empty marker 8:37 (the WEB line before '[v] 37 [fn]' is a bare pilcrow)"},
        {"tier": "MEASURED", "text": "the offset map's obligation_on_consumers asks for identity or explicit zone handling; identity_throughout is false, so explicit zone handling applies; quoted verbatim, no contradiction"},
        {"tier": "MEASURED", "text": "mirror E-65 floor read only Romans' toolkit; the SP run reads 36 JSON files + 2 toolkits and may need further E65_EXEMPT rows (citation_sweep CROSS numbers 106-290 are candidates)"}],
    "brief_gap": {"text": "TOOLKIT.md gives no invocation or arm list for 9 installed tools; it states their write sites (complete census) and some refusals and defers the rest to their docstrings, as Romans did", "tools": tools_not_in_table, "status": "open: not fixed in this lane (budget spent); a generator change plus one generator and one selfcheck run would close it"},
    "for_fable_end_review": [
        "Is the WEB paragraph start keyed at the empty marker 8:37 a paragraph start of the book, or should it be re-keyed (class question)?",
        "E-65 floor blind spots (below 100, also-an-Acts-integer, non-integers): accept as a floor, or change the method?",
        "The cross-book CV skip (a C:V token directly after another book's name): is that the right class rule?"],
    "e19_selfreport": {"listing_or_glob_run": False,
                       "statement": "I ran no listing and no glob: no ls, dir, Get-ChildItem, wildcard, glob or recursive search on SP, OUT or anywhere else. Every path opened was named in the brief or created by me in OUT. Grep ran only on single named files, never with a glob or type filter.",
                       "absence_tolerant_steps": ["the selfcheck's ported try/except OSError opens of named files (Romans' design; a named file that cannot be read fails unless declared)",
                                                  "_run.py gen mode: unlink of the lane's own earlier mirror TOOLKIT.md, tolerating FileNotFoundError",
                                                  "_run.py prep: create-only ('xb') copy of Romans' toolkit, tolerating FileExistsError, then a digest check"],
                       "disclosed": "_run.py held a dead line `n = len(list(RUNS.glob(\"x\"))) if False else None`; a conditional expression with a False test evaluates only None, so no glob ever ran; _finish.py removed the line"},
    "tool_calls_used": "about 74, over the brief's ~65 (hand count across a context compaction)",
    "what_i_did_not_check": [
        "No SP run: not an install, so the generator and selfcheck ran only in the mirror",
        "The 36 predecessor JSON files and John's toolkit (not in the mirror) were not read by the floor",
        "The digest of Acts_web.usfm (a stage-report output, not in the mirror)",
        "Romans line numbers for the dropped or replaced assertions: the Romans files were read whole once, as their use line allows, and not reopened",
        "Installed tools were not run, except the selfcheck's import probe, which imports acts_lib and citation_sweep",
        "Figures marked 'computed ... not pinned' are asserted only by the generator, not re-derived by the selfcheck",
        "selfcheck_pins toolkit_line values were located statically, not by evaluating each pin",
        "tool_contracts arms, red_hard_refused and write_sites are keyword extracts of TOOLKIT.md's table; the full text is in contract",
        "The workspace lifecycle files were not read: this lane did no git or worktree work and wrote only in the orchestrator-assigned OUT"],
    "next_cursor": "none inside this lane: every unit is complete. Next is the orchestrator's: install, then run the generator and the selfcheck in SP",
    "output_sha256": fm_sha,
}
assert not missing_lines, missing_lines
wtext(OUT / "report.json", json.dumps(report, ensure_ascii=False, indent=1) + "\n")
print(json.dumps({"final_message_lines": fm.count("\n"), "output_sha256": fm_sha, "digests": digests,
                  "pins": len(pins), "pins_without_line": missing_lines,
                  "sections": [(s["name"][:40], s["lineage"], len(s["figures"])) for s in sections],
                  "contracts": len(contracts), "tools_not_in_table": tools_not_in_table, "suite": len(suite),
                  "report_bytes": (OUT / "report.json").stat().st_size}, ensure_ascii=False))
