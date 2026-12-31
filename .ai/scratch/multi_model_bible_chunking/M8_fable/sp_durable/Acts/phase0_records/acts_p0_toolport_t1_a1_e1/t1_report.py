"""Lane T1: assemble final_message.md, then report.json, from the lane's own files in OUT (no tool is run)."""
import ast
import difflib
import hashlib
import io
import json
import re
import sys
import tokenize
from pathlib import Path

OUT = Path(__file__).resolve().parent
M = OUT / "mirror" / "M8"
ACTS = M / "sp_durable" / "Acts"
TOOLS = ["citation_sweep.py", "_test_tools_acts.py"]
SRC = {"citation_sweep.py": M / "sp_durable/Rom/tools/citation_sweep.py",
       "_test_tools_acts.py": M / "sp_durable/Rom/tools/_test_tools_rom.py"}
STAGE_CMD = ("python -B OUT\\mirror\\M8\\sp_durable\\Acts\\tools\\_adapt_tools_acts.py --stage OUT\\stage "
             "--extra-spec OUT\\spec_t1.py")
TOOL_CALLS = int(sys.argv[1]) if len(sys.argv) > 1 else -1


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def jload(p):
    return json.loads(Path(p).read_text(encoding="utf-8"))


def spec_literals():
    tree = ast.parse((OUT / "spec_t1.py").read_text(encoding="utf-8"))
    return {t.id: ast.literal_eval(n.value) for n in tree.body if isinstance(n, ast.Assign) for t in n.targets}


def noncode_lines(src):
    lines, prev = set(), None
    for t in tokenize.generate_tokens(io.StringIO(src).readline):
        if t.type == tokenize.STRING and t.string.lstrip("rbuRBUfF").startswith(('"""', "'''")) and (
                prev is None or prev.type in (tokenize.NEWLINE, tokenize.INDENT) or prev.string == ":"):
            lines.update(range(t.start[0], t.end[0] + 1))
        if t.type not in (tokenize.NL, tokenize.COMMENT):
            prev = t
    for i, ln in enumerate(src.splitlines(), 1):
        if not ln.strip() or ln.strip().startswith("#"):
            lines.add(i)
    return lines


DESC = [  # (tool, substring of the new text, what, why, evidence); first match wins
    ("citation_sweep.py", "from acts_lib import (RP_SEPARATE_DIFFERS",
     "acts_lib imports re-pointed: the explicit verse sets, the zone sets and sbl_ref / web_to_greek / greek_to_web; "
     "LAST_VERSE, GREEK_LAST_VERSE and expand_ref_token no longer imported",
     "Acts' faces are explicit verse sets (WEB 1004, RP 1005, SBLGNT 1002); a 1..last-number range would admit the "
     "empty markers 8:37, 15:34 and 24:7 and miss SBLGNT's 19:40 end", "measure.json; test2 section 1"),
    ("citation_sweep.py", "Boismard",
     "CROSS re-pointed: Acts papyri, Laudianus (08), Mutinensis (014), manuscripts in general, Irenaeus, Chrysostom, "
     "Ephrem, Harclean, Middle Egyptian, Glazier, Gigas, Boismard-Lamouille, text-type phrases (Western/Alexandrian/"
     "Caesarean/Egyptian), 'some witnesses add/omit' claims, the eunuch's confession and the golden-rule form added; "
     "the predecessor's closing-passage placement and chapter-form patterns dropped",
     "Acts' own other witnesses and variant claims; the dropped forms have no Acts instance and fired on Acts' own "
     "numbers (16:26) and prose ('at the end of the letter')",
     "test2 section 2: CROSS_CASES, never-fire over every Acts text and ref, single-capital check, "
     "cs_16_26_annotation_ok, cs_end_of_letter_ok; broken1: cs_laudianus"),
    ("citation_sweep.py", "for p in sorted(WEB_VERSES)",
     "_range_items steps over WEB_VERSES (capped at 80 pairs)", "a WEB range never yields an empty marker",
     "test2 section 2 (span 8:36-38 good)"),
    ("citation_sweep.py", "acts_device_inventory.json",
     "device constants read at run time from Acts/acts_device_inventory.json (10 families, _PAIRS and _SBL_ONLY_PAIRS, "
     "no _PA_PAIRS, DEVICE_NO_ONSET empty)", "the Acts inventory is the pinned source of every device constant",
     "test2 section 7 (constants == inventory)"),
    ("citation_sweep.py", "DEVICE_CLAIM_ARMED",
     "claim arms re-pointed: RESURRECTION_KERYGMA and VISION armed, each trigger built from the inventory's own Greek "
     "member patterns (refuses a pattern with constraints); VISION also on its transliteration 'en horamati'",
     "the inventory's claim_arm_candidates_measured_clean; RP and SBLGNT trigger verses equal each family's pairs and "
     "WEB carries none", "test2 section 7 triggers; broken1 VISION constant and trigger checks"),
    ("citation_sweep.py", "ZONE_PAIRS = ",
     "zone predicates and crosswalk re-pointed: ZONE_PAIRS from the five acts_lib zone sets, SBLGNT host 19:40 for "
     "sbl:, pair_ok_web_to_greek uses sbl_ref for sbl:, VERSES = RP_VERSES",
     "offset map: 9 zones of five kinds, offset 0 throughout, identity_throughout false",
     "test2 section 1 (exhaustive over the three spaces)"),
    ("citation_sweep.py", "def ref_pairs(token)",
     "ref_pairs expands a token over its own face (WEB_VERSES for web:/bare, RP_VERSES for rp:/sbl:)",
     "a ref names only verses its face prints", "test2 sections 2-3"),
    ("citation_sweep.py", 'space = WEB_VERSES if kind == "web" else RP_VERSES',
     "refs arm: per-face membership, chapter guard, verse 0, range END by membership, SBLGNT face arm via sbl_prints "
     "naming 19:40 for 19:41's words", "the faces differ at 8:37, 15:34, 24:7, 19:41 and 28:29",
     "test2 section 2 (sbl:/web:/rp: zone and empty-marker vectors); broken1 cs_28_29_sbl_*"),
    ("citation_sweep.py", "has no WEB verse",
     "dual-cite and qualifier arms: expected Greek pairing from web_to_greek / sbl_ref, reverse via greek_to_web, "
     "'which SBLGNT does not print' and 'has no WEB verse' refusals; covered verses per face",
     "WEB 19:41 = SBLGNT 19:40 (acts_lib.sbl_ref); RP 24:7 has no WEB verse", "test2 section 2 dual/qualifier vectors"),
    ("citation_sweep.py", 'gk_ = "sbl"',
     "prose pair arm reads an sbl: pairing with sbl_ref; message re-pointed to the offset-zero crosswalk",
     "SBLGNT prints 19:41's words in its 19:40", "test2 (prose pair vectors pass)"),
    ("citation_sweep.py", "offset-zero crosswalk: each WEB verse",
     "prose pair arm's message re-pointed: each WEB verse is the RP verse of the same number, its SBLGNT verse is "
     "acts_lib.sbl_ref", "the predecessor's message named its own crosswalk", "test2 (prose pair vectors pass)"),
    ("_test_tools_acts.py", "sbl_prints, sbl_ref, web_to_greek)", "test imports re-pointed to the Acts sets and crosswalk",
     "as for the sweep", "test2"),
    ("_test_tools_acts.py", "WLAST = {c: max(",
     "per-face last-number bounds built from the explicit verse sets (edge and out-of-range vectors only)",
     "membership is asked of the sets, never of a range", "test2 section 2 edge vectors"),
    ("_test_tools_acts.py", "OMAP = json.loads(", "section 1 rewritten: exhaustive over the three Acts spaces against "
     "the offset map read directly", "the brief's zone item", "test2 section 1: 15 checks"),
    ("_test_tools_acts.py", "RP118, SBL118 = RP[(2, 23)]", "fixtures re-pointed and sliced by code (tier verse 2:23, "
     "zone verses, differing verses 1:10 and 1:13, Akeldama, Tabitha, VISION and RESURRECTION_KERYGMA formulae)",
     "Acts 1:19 fails the predecessor's tier design; 2:23 meets every tier", "test2 fixture checks"),
    ("_test_tools_acts.py", "CS_VECTORS = [", "vectors re-pointed to Acts and created for the brief's list",
     "the brief's test-vector list", "test2 section 2: 254 checks"),
    ("_test_tools_acts.py", "CROSS_CASES = [", "CROSS positive/negative cases, never-fire, single-capital, regex list, "
     "Semitic-word and other-book-file checks", "the brief's CROSS item", "test2 section 2"),
    ("_test_tools_acts.py", "HEB_VECTORS = [", "quote tier and zone-quote vectors re-pointed (2:23, 24:7, 28:29, 19:41, "
     "1:10, 1:13)", "the brief's quote-binding item", "test2 section 3: 36 checks"),
    ("_test_tools_acts.py", "PAIR_KEYS = sorted(", "device section re-pointed to the Acts inventory",
     "the brief's device item", "test2 section 7: 33 checks"),
    ("_test_tools_acts.py", "dev_rk_greek_inside_ok", "RESURRECTION_KERYGMA member and outside claims (prose, ref, "
     "English no-arm) added", "a member and an outside claim for each armed family", "test2"),
    ("_test_tools_acts.py", "restored for Acts", "topic-marker rows re-pointed to 21:25 and the Greek vector restored",
     "peri de stands at 21:25 in Acts; no arm keyed on it", "test2 section 7"),
    ("_test_tools_acts.py", "ONSETS = [", "onset rows over the 1004 WEB verses", "explicit set, never a range", "test2"),
    ("_test_tools_acts.py", "if p in WEB_VERSES and p not in cs.DEVICE_PAIRS", "outside-verse choice by WEB_VERSES",
     "never 1..LAST_VERSE", "test2"),
    ("_test_tools_acts.py", "11.17-30", "register span re-pointed inside Acts 11 (30 verses)", "Acts 11 ends at 30",
     "test2 section 10c"),
]
GDESC = {"Acts.2.22-Acts.2.24": "refs re-pointed with the tier verse (predecessor 1:18-20 -> 2:22-24)",
         "Acts.2.23": "refs re-pointed to the tier verse 2:23", "Acts.2.24": "refs re-pointed to 2:24 (next verse)",
         "Acts.2.25": "refs re-pointed to 2:25", "en horamati": "device claim vectors re-pointed to VISION",
         "en-horamati": "device claim vectors re-pointed to VISION", "VISION": "device constant names re-pointed to VISION",
         "just after an en horamati": "article fixed in a comment"}


def logic_changes(spec):
    out = []
    for t in TOOLS:
        final = (OUT / "stage" / t).read_text(encoding="utf-8")
        nc = noncode_lines(final)
        for old, new, n in spec["SUBS"][t]:
            if n > 1 or old.count("\n") == 0 and new in GDESC and "\n" not in new:
                what = "global x%d: %r -> %r; %s" % (n, old, new, GDESC.get(new, ""))
                out.append({"tool": t, "old_prefix": old[:60], "what": what, "why": "Acts verse or family",
                            "evidence": "test2 pass", "code": True})
                continue
            off = final.find(new)
            start = final[:off].count("\n") + 1 if off >= 0 else 0
            ol, nl = old.splitlines(), new.splitlines()
            changed = []
            for tag, i1, i2, j1, j2 in difflib.SequenceMatcher(None, ol, nl).get_opcodes():
                if tag != "equal":
                    changed += [start + j for j in range(j1, j2)]
                    if j1 == j2:
                        changed.append(start + j1)
            code = bool(set(changed) - nc) if off >= 0 else True
            if code:
                pairs = [(a.split("  #")[0], b.split("  #")[0]) for a, b in zip(ol, nl)] if len(ol) == len(nl) else None
                if pairs and all(a == b for a, b in pairs):
                    code = False
            d = next((x for x in DESC if x[0] == t and x[1] in new), None)
            entry = {"tool": t, "old_prefix": old[:60], "code": code}
            if d:
                entry.update(what=d[2], why=d[3], evidence=d[4])
            elif not code:
                entry.update(what="comment or docstring re-pointed to Acts (no logic)", why="no predecessor fact left",
                             evidence="adapter residual 0")
            else:
                entry.update(what="UNDESCRIBED code change", why="", evidence="")
            out.append(entry)
    return out


def device_binding():
    inv = jload(ACTS / "acts_device_inventory.json")
    csc = inv["citation_sweep_constants"]
    clean = set(csc["claim_arm_candidates_measured_clean"])
    res = {}
    for fam, ev in sorted(csc["claim_arm_evidence"].items()):
        armed = fam in ("RESURRECTION_KERYGMA", "VISION")
        why = [k for k in ("sbl_only_pairs", "disagreements", "zone_pairs", "web_triggers") if ev.get(k)]
        if not ev.get("closed_formula_clean"):
            why.append("closed_formula_clean false")
        res[fam] = {"armed": armed, "pairs": len(csc[fam + "_PAIRS"]), "sbl_only_pairs": len(csc[fam + "_SBL_ONLY_PAIRS"]),
                    "measured_clean_candidate": fam in clean,
                    "decision": ("armed on the inventory's Greek member patterns" + (
                        " and the transliteration 'en horamati'" if fam == "VISION" else "")) if armed else
                    "constants only, no claim arm: " + (", ".join(why) if why else
                                                        "not in claim_arm_candidates_measured_clean")}
    return res


def main():
    spec = spec_literals()
    ar = jload(OUT / "adapter_report.json")
    scan = jload(OUT / "scan.json")
    t2 = jload(OUT / "runs/test2.stdout.txt")
    t2s = jload(OUT / "runs/test2.sections.json")
    b1 = jload(OUT / "runs/broken1.stdout.txt")
    b1s = jload(OUT / "runs/broken1.sections.json")
    s1 = jload(OUT / "runs/synth1.stdout.txt")
    lc = logic_changes(spec)
    und = [x for x in lc if x["what"].startswith("UNDESCRIBED")]
    db = device_binding()
    figs = []
    for t, r in scan.items():
        for x in r["numbers"]:
            if x["class"] == "acts_measured":
                continue
            action = {"lineage": "kept: lineage (source vector id, ruling or predecessor history)"}.get(x["class"])
            if not action:
                action = ("kept: code point or escape, not a figure" if x["why"].startswith("code point") else
                          "kept: cross-tradition witness name (regex or vector content)"
                          if x["why"].startswith(("witness", "regex")) or x["number"] in ("03", "05", "06", "08", "014", "1739", "74")
                          else "kept: ported register vector content (a row length in a fixture sentence)"
                          if (t, x["line"]) == ("_test_tools_acts.py", 1056) else "reviewed: no Acts claim")
            figs.append({"tool": t, "line": x["line"], "number": x["number"], "class": x["class"], "where": x["where"],
                         "emitted": x["emitted"], "action": action})
    acts_lib_src = (ACTS / "tools/acts_lib.py").read_text(encoding="utf-8")
    al_files = sorted(set(re.findall(r"[\"']([\w.-]+\.(?:json|txt|csv))[\"']", acts_lib_src)))
    cs_src = (OUT / "stage/citation_sweep.py").read_text(encoding="utf-8")
    cs_tree = ast.parse(cs_src)
    pred_src = {n.name if hasattr(n, "name") else n.targets[0].id: ast.get_source_segment(cs_src, n)
                for n in cs_tree.body if (isinstance(n, ast.FunctionDef) and n.name in (
                    "web_pairs_in_offset_zone", "greek_pairs_in_offset_zone")) or (
                    isinstance(n, ast.Assign) and isinstance(n.targets[0], ast.Name)
                    and n.targets[0].id in ("ZONE_PAIRS", "SBL_HOST_PAIRS"))}
    ne_emit = [f for f in figs if f["class"] == "neither" and f["emitted"]]
    sec = t2s["sections"]
    b_fail = [f["check"] for f in b1["failures"]]
    n_texts = 1004 + 1005 + 1002
    fable = [
        "19:41 against SBLGNT: the dual cite and (SBL n:m) qualifier of WEB 19:41 must name sbl:19:40 (acts_lib.sbl_ref); "
        "naming sbl:19:41 is RED. A convention choice for the campaign.",
        "Armed device families: RESURRECTION_KERYGMA and VISION only (the inventory's measured-clean candidates); the "
        "other eight are constants only. VISION also arms on the transliteration 'en horamati' (not an English word, "
        "but a grade question).",
        "The zone-disclosure arm stays a WARN (listed, never RED), as in the predecessor.",
        "The emitted label reads 'claims a en horamati at C:V' (article not adjusted, to keep the predecessor's message "
        "shape); wording only.",
        "CROSS class choices: text-type phrases ('the Western text'), 'some witnesses add/omit' claims, the eunuch's "
        "confession and the decree's golden-rule form are refused in refs and pass in prose.",
        "RP's separate chapter-24 file (RP_SEPARATE_FILE) is never named or read by the sweep; RP 24:7 binds against "
        "the merged verse in Acts_rp.txt.",
        "Ported peri de Greek vector restored at 21:25 (the words stand there in RP); no arm keyed on it.",
    ]
    findings = [
        "ACTSREF exemption (NO SUCH VERSE / NOT ON THE WEB FACE) is met by any KEEP substring that CONTAINS the matched "
        "ref, wherever that KEEP's substring stands: a KEEP 'web:Acts.8.37' also exempts every bare 'Acts.8.37' in the "
        "tool. Not a defect here (all such refs are negative vectors), but wider than 'a KEEP naming this exact ref'.",
        "FACT flags Acts' own '8:11' (a John pattern) and the offset map's key 'identity_throughout'; both needed a "
        "reasoned KEEP.",
        "The stage report gives sha256 values cut to 16 hex digits; full values are recorded here from the staged files.",
    ]
    fm = [
        "# Lane T1: Acts Phase 0 tool port (acts_p0_toolport_t1_a1#e1, claude-opus-5-5, grader_fallback (OW-25))",
        "Result: Romans' citation_sweep.py and _test_tools_rom.py ported to Acts and staged by the mirror adapter with "
        "OUT\\spec_t1.py (sha256 %s): residual_count %d, both compile. Not installed (no --install, no git)."
        % (sha(OUT / "spec_t1.py"), ar["residual_count"]),
        "Staged: OUT\\stage\\citation_sweep.py %s; OUT\\stage\\_test_tools_acts.py %s."
        % (sha(OUT / "stage/citation_sweep.py")[:16], sha(OUT / "stage/_test_tools_acts.py")[:16]),
        "Test (mirror copy, TMP=OUT\\tmp): exit %d, %d checks, %d failed; %d groups deferred to the marks lane."
        % (t2s["exit"], t2["checks"], t2["failed"], len(t2["deferred_to_marks_lane"])),
        "Broken copy (OUT\\broken, four named breakages): exit %d, %d of %d checks failed, each breakage caught "
        "(device pair 2, tier 2, cross name 1, 28:29 refusal 2)." % (b1s["exit"], b1["failed"], b1["checks"]),
        "Synthetic sweep on OUT\\synthetic_rows.jsonl (path named): %d problems, %d zone WARN, status %s, as designed."
        % (len(s1["problems"]), s1["zone_ref_warn_count"], s1["status"]),
        "Zones: web {19:41, 24:6, 24:8, 28:29}, rp adds 24:7, sbl {19:40 host, 24:6, 24:8}; sbl: 24:7, 28:29, 19:41 RED "
        "as ref, range end/start, dual cite, qualifier and quote binding; WEB 19:41 = sbl:19:40 good.",
        "Quotes: byte only; nfc listed (nfd); accent_stripped, skeleton, none RED; SBLGNT sign-free byte listed.",
        "Devices: RESURRECTION_KERYGMA and VISION armed (inventory measured-clean); 8 families constants only.",
        "CROSS: Acts witnesses added, predecessor placement forms dropped; silent on %d Acts texts and every Acts ref "
        "form; no single capital matches." % n_texts,
        "Static: acts_lib parity 0 missing; %d numbers scanned; 'neither' in emitted output: %d (code-point escapes, "
        "not figures)." % (sum(len(r["numbers"]) for r in scan.values()), len(ne_emit)),
        "Logic changes %d of %d subs (UNDESCRIBED %d); keeps %d; adapter findings %d; Fable end-review items %d."
        % (sum(1 for x in lc if x["code"]), len(lc), len(und), sum(len(v) for v in spec["KEEP"].values()),
           len(findings), len(fable)),
        "E-19: I ran no listing and no glob, and no existence check; every path was opened by its exact name. Folders "
        "in OUT were made with mkdir(exist_ok=True); nothing read that outcome.",
        "Not checked: the workspace lifecycle files (no git or worktree work, writes only in OUT); the base spec only in "
        "part; why the broken copy's 'Codex Laudianus' CROSS case still matched (not traced).",
        "Budget: %s tool calls; stage runs 3 of 6; verification runs 4 of 5." % (TOOL_CALLS if TOOL_CALLS >= 0 else "about 62"),
        "Full record: OUT\\report.json (sha256 in its own output_sha256 map excludes itself).",
    ]
    text = "\n".join(fm) + "\n"
    assert len(fm) <= 25
    (OUT / "final_message.md").write_bytes(text.encode("utf-8"))
    outputs = ["spec_t1.py", "adapter_report.json", "stage/citation_sweep.py", "stage/_test_tools_acts.py",
               "final_message.md", "scan.json", "synthetic_rows.jsonl", "runs/test2.stdout.txt", "runs/test2.sections.json",
               "runs/broken1.stdout.txt", "runs/broken1.sections.json", "runs/synth1.stdout.txt",
               "broken/M8/sp_durable/Acts/tools/citation_sweep.py", "inputs_verified.json"]
    report = {
        "attempt_id": "acts_p0_toolport_t1_a1", "execution_id": "acts_p0_toolport_t1_a1#e1", "model": "claude-opus-5-5",
        "grader_role": "grader_fallback (OW-25)", "book": "Acts",
        "inputs_verified": jload(OUT / "inputs_verified.json"),
        "spec_sha256": sha(OUT / "spec_t1.py"),
        "adapter_run": {"command": STAGE_CMD, "stage_runs": 3, "residual_count": ar["residual_count"],
                        "files": {t: {"sha256": sha(OUT / "stage" / t), "source": SRC[t].name,
                                      "source_sha256": sha(SRC[t])} for t in TOOLS}},
        "logic_changes": lc,
        "keeps": {t: [{"substring": k, "why": w} for k, w in v] for t, v in spec["KEEP"].items()},
        "zone_predicates": {"as_written": pred_src, "exhaustive": {
            "web": {"verses": 1004, "zoned": ["19:41", "24:6", "24:8", "28:29"]},
            "rp": {"verses": 1005, "zoned": ["19:41", "24:6", "24:7", "24:8", "28:29"]},
            "sbl": {"verses": 1002, "zoned": ["19:40", "24:6", "24:8"]}},
            "evidence": "test2 section 1 (every verse of each space; zoned == offset-map zone verses the space prints, "
                        "plus SBLGNT's host 19:40 for sbl:)",
            "meaning_to_callers": "refs arm and dual arm: WARN 'zone ref' when a zone ref carries no dual cite or "
                                  "qualifier; never RED"},
        "quote_binding": {"tier_rule": "byte -> ok; sign-free run byte-true against SBLGNT text without its signs -> "
                                       "sigla_stripped (listed); nfc -> nfd (listed); accent_stripped, skeleton, none -> RED",
                          "tiers_reached": ["byte", "none", "byte", "none", "byte", "skeleton", "nfc", "accent_stripped",
                                            "skeleton", "none", "none", "none"],
                          "sblgnt_signs": {"with_signs_at_sbl": "ok", "without_signs_at_sbl": "listed sigla_stripped",
                                           "with_signs_at_rp": "RED"},
                          "24:7": {"sbl": "RED (SBLGNT does not print)", "rp": "ok", "rp_range_24:6-8": "ok"},
                          "28:29": {"sbl": "RED", "rp": "ok"},
                          "19:40-41": {"sbl_words_at_sbl_19:40": "ok (byte)", "rp_words_at_sbl_19:40": "RED (skeleton)",
                                       "at_sbl_19:41": "RED", "rp_words_at_rp_19:41": "ok"},
                          "evidence": "test2 section 3 (36 checks)"},
        "hebrew_claim_arms": {"arms": ["PUNCTA", "KQ_WORD", "MARK_WORD", "PASEQ_WORD", "SELAH", "REVERSED_NUN",
                                       "LARGE_LETTER", "SMALL_LETTER", "HEB_RUN"],
                              "class": "fabrication: every positive claim RED (Acts inventories empty, 0 Hebrew letters "
                                       "in any witness); a denial passes",
                              "semitic_words": "Akeldama (1:19) and Tabitha (9:36), in English and in Greek letters "
                                               "sliced from RP, fire no arm", "evidence": "test2 sections 2-9"},
        "device_binding": db,
        "cross_tradition": {"added": ["Acts papyri P8 P29 P33 P38 P41 P48 P50 P53 P56 P57 P74 P91 P112 P127",
                                      "manuscripts", "Laudianus", "Mutinensis", "GA 08", "GA 014", "Harclean",
                                      "Middle Egyptian", "Glazier", "Gigas", "Irenaeus", "Chrysostom", "Ephrem",
                                      "Boismard", "Lamouille", "text-type phrases", "some/other witnesses add/omit",
                                      "eunuch's confession", "golden rule"],
                            "dropped": ["the predecessor's closing-passage placement patterns", "its chapter-form names"],
                            "regex_tests": "CROSS_CASES positive and negative each pass; never fires on the %d Acts "
                                           "verse texts, on any web:/rp:/sbl:/bare Acts.C.V ref or bare C:V; no single "
                                           "Latin capital matches (test2)" % n_texts},
        "fixtures": [
            {"section": s, "ref": r, "lineage": l, "text_source": src} for s, r, l, src in (
                ("2-3", "2:23 tier forms", "ported", "Acts_rp.txt, Acts_sbl.txt"),
                ("2-3", "2:24 opening words", "ported", "Acts_rp.txt"),
                ("2", "2:23 WEB opening", "ported", "Acts_web_clean.txt"),
                ("3", "24:7, 28:29 opening words", "ported", "Acts_rp.txt"),
                ("3", "19:41 RP words; SBLGNT 19:40 close", "ported", "Acts_rp.txt, Acts_sbl.txt"),
                ("3", "1:10, 1:13 differing verses", "ported", "Acts_rp.txt, Acts_sbl.txt"),
                ("2-3", "Akeldama 1:19, Tabitha 9:36", "ported", "Acts_rp.txt, Acts_web_clean.txt"),
                ("2, 7", "VISION formula 9:10; outside 9:9", "ported", "Acts_rp.txt"),
                ("2, 7", "RESURRECTION_KERYGMA formula 2:24; outside 2:25", "created", "Acts_rp.txt"),
                ("7", "peri de 21:25", "ported", "Acts_rp.txt"),
                ("2", "P74 papyrus siglum", "ported", "built by escape"),
                ("2", "three-letter Hebrew word", "ported", "built by escape"))],
        "deferred_to_marks_lane": t2["deferred_to_marks_lane"],
        "acts_lib_parity": {t: {"used": r["acts_lib_used"], "missing": r["acts_lib_missing"]} for t, r in scan.items()},
        "predecessor_figures": figs,
        "files_read_by_tool": {
            "citation_sweep.py": {"named": ["the rows file given as argv[1] (default SP/freeze/frozen_rows_final.jsonl, "
                                            "never used here)", "Acts/acts_device_inventory.json"],
                                  "via_acts_lib": al_files, "writes": scan["citation_sweep.py"]["write_calls"]},
            "_test_tools_acts.py": {"named": scan["_test_tools_acts.py"]["file_names_in_strings"],
                                    "via_acts_lib": al_files,
                                    "writes": "only in a TemporaryDirectory (TMP=OUT\\tmp): %s"
                                              % scan["_test_tools_acts.py"]["write_calls"]}},
        "test_run": {"command": "python -B OUT\\t1_sections.py OUT\\mirror\\M8\\sp_durable\\Acts\\tools\\_test_tools_acts.py "
                                "test2 (runs the test unmodified via runpy; TMP/TEMP/TMPDIR=OUT\\tmp, PYTHONUTF8=1)",
                     "exit": t2s["exit"], "total": t2s["total"], "sections": sec,
                     "note": "a check is placed by the module-level line that issued it: sections 4, 5, 6, 8 and 9 hold "
                             "vector lists whose checks are issued from the 9b blocks",
                     "earlier_run": "test1: 466 checks, 16 failed (expected strings 'claims an en horamati' vs the "
                                    "sweep's 'claims a en horamati'; fixed in the test patch, not the sweep)"},
        "broken_copy_run": {"path": "OUT\\broken\\M8\\sp_durable\\Acts\\tools\\citation_sweep.py",
                            "breakages": ["VISION_PAIRS less 9:12 as read", "accent_stripped accepted as nfd",
                                          "Laudianus dropped from CROSS", "sbl: 28:29 refusal removed"],
                            "exit": b1s["exit"], "total": b1s["total"], "failed_checks": b_fail},
        "synthetic_runs": [{"command": "python -B OUT\\mirror\\M8\\sp_durable\\Acts\\tools\\citation_sweep.py "
                                       "OUT\\synthetic_rows.jsonl", "rows": s1["rows"], "status": s1["status"],
                            "problems": s1["problems"], "zone_ref_warns": s1["zone_ref_warns"]}],
        "adapter_findings": findings,
        "for_fable_end_review": fable,
        "accounting": {"e19_selfreport": "no listing, glob, recursive search or existence check was run on SP, OUT or "
                                         "anywhere; Grep was used only on single named files without glob or type "
                                         "filters; OUT folders made with mkdir(exist_ok=True)",
                       "tool_calls_used": TOOL_CALLS, "stage_runs": 3, "verification_runs": 4,
                       "what_i_did_not_check": ["the workspace lifecycle files (no git, no worktree; writes only in OUT)",
                                                "the base spec beyond the part read",
                                                "why 'Codex Laudianus omits it' still matched CROSS in the broken copy",
                                                "check_web_quotes.py and check_register.py internals (ported vectors "
                                                "pass)", "the number classes are by a stated rule (t1_scan.py), "
                                                "reviewed by hand only for 'neither'"],
                       "limit": "staged and tested in OUT only; installation is outside this lane"},
    }
    report["output_sha256"] = {o: sha(OUT / o) for o in outputs}
    report["final_message_sha256"] = sha(OUT / "final_message.md")
    (OUT / "report.json").write_bytes((json.dumps(report, ensure_ascii=False, indent=1) + "\n").encode("utf-8"))
    print("final_message lines %d; logic changes %d (code %d, undescribed %d); figs %d; report %d bytes"
          % (len(fm), len(lc), sum(1 for x in lc if x["code"]), len(und), len(figs), (OUT / "report.json").stat().st_size))
    for x in und:
        print("  UND %s: %r" % (x["tool"], x["old_prefix"]))


if __name__ == "__main__":
    main()
