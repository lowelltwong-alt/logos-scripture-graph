"""check_a2_acts.py - lane A2 post-checks on OUT/book_strategy_Acts.a2.md (writes only OUT/a2_reconciliation.json).
1. quote check: every «...» slice and every WEB "..." phrase, and the 41 WEB opening words of the parent table, is a
   byte slice of its witness file (Acts_rp.txt, Acts_sbl.txt where SBLGNT is named, Acts_web_clean.txt); a slice
   naming a verse is also checked inside that verse (WEB folded by acts_lib.load_web_clean).
2. diff summary: a1 against a2, line by line (difflib); every hunk mapped to the exact correction or edit that made it.
usage: python -B check_a2_acts.py VALIDATOR_VERDICT VALIDATOR_RUNS TOOL_CALLS
"""
import difflib, hashlib, json, re, sys
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8")
SP = Path(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable")
OUT = Path(r"C:\Users\lowel\AppData\Local\Temp\claude\s\390119292798\scratchpad\acts_p0\lane_A2_e2")
sys.path.insert(0, str(OUT))
import measure_a2_acts as M  # noqa: E402
A = M.A
RAW = {"RP": (SP / "Acts" / "Acts_rp.txt").read_text(encoding="utf-8"),
       "SBLGNT": (SP / "Acts" / "Acts_sbl.txt").read_text(encoding="utf-8"),
       "WEB": (SP / "Acts" / "Acts_web_clean.txt").read_text(encoding="utf-8")}
VERSE = {"RP": M.RP, "SBLGNT": M.SBL, "WEB": A.load_web_clean()}
a1 = (SP / "Acts" / "strategy_candidate" / "book_strategy_Acts.a1.md").read_text(encoding="utf-8")
a2b = (OUT / "book_strategy_Acts.a2.md").read_bytes()
a2 = a2b.decode("utf-8")
GREEK = re.compile(r"[\u0370-\u03ff\u1f00-\u1fff]")
rec = json.loads((OUT / "a2_reconciliation.json").read_text(encoding="utf-8"))
assert rec["sha256"]["book_strategy_Acts.a2.md"] == hashlib.sha256(a2b).hexdigest(), "a2 md differs from its record"

checked, fails, nonquote = 0, [], []
for m in re.finditer(r"«([^»]*)»", a2):
    q = m.group(1)
    if q == "quotation":
        nonquote.append(q)
        continue
    pre = a2[max(0, m.start() - 40):m.start()]
    att = re.search(r"(RP|SBLGNT|WEB)\s+(\d+):(\d+)\s*$", pre)
    wit = att.group(1) if att else ("SBLGNT" if "SBLGNT" in pre[-12:] else ("RP" if GREEK.search(q) else "WEB"))
    ls = a2.rfind("\n", 0, m.start()) + 1
    if not att and a2.startswith("| ", ls) and re.match(r"\| \d+:\d+/\d+:\d+ \|", a2[ls:]) \
            and a2[ls:m.start()].count("|") == 3:
        wit = "SBLGNT"      # the shift table's third column is SBLGNT's end / next head
    raw_ok = q in RAW[wit]
    verse_ok = True
    if att:
        cv = (int(att.group(2)), int(att.group(3)))
        verse_ok = q in VERSE[wit].get(cv, "")
    checked += 1
    if not (raw_ok and verse_ok):
        fails.append({"witness": wit, "ref": att.group(0).strip() if att else None, "quote": q[:60],
                      "raw_file_slice": raw_ok, "in_named_verse": verse_ok})
web_phr = 0
for m in re.finditer(r'WEB \\?"([^"]+)\\?"', a2):
    web_phr += 1
    if m.group(1) not in RAW["WEB"]:
        fails.append({"witness": "WEB", "ref": None, "quote": m.group(1)[:60]})
open_words = 0
for ln in a2.split("\n"):
    m = re.match(r"\| (P\d\d) \| (\d+:\d+)-\d+:\d+ \| \d+ \| ([^|]+?) \|", ln)
    if m:
        open_words += 1
        cv = M.k(m.group(2))
        if m.group(3) not in VERSE["WEB"].get(cv, ""):
            fails.append({"witness": "WEB", "ref": m.group(2), "quote": m.group(3)})
outside = re.sub(r"«[^»]*»", "", a2)
labels = sorted({w for w in re.findall(r"[\u0370-\u03ff\u1f00-\u1fff]+-?", outside)
                 if w.rstrip("-") not in RAW["RP"] and w.rstrip("-") not in RAW["SBLGNT"]})
quote_check = {"script": "check_a2_acts.py", "guillemet_slices_checked": checked, "web_phrases_checked": web_phr,
               "web_opening_words_checked": open_words, "failures": fails,
               "non_quotation_guillemets": nonquote,
               "greek_words_outside_quotation_not_in_a_witness": labels,
               "note": "Greek words outside «» are lexical labels or stems (e.g. a stem with a hyphen), not quotations"}

ex = [(e["check"] + " " + e["id"], e["find_prefix"]) for e in rec["exact_applied"]]
ed = [(e["source"], e["find_prefix"]) for e in rec["edits"] if e["file"] == "md"]
MARK = [("Frame changes inside parents", "C2 silent seams"), ("Regions added in a2 from check C2", "C2 regions"),
        ("**Part loads**", "C2 H"), ("for_fable_end_review, added in a2", "for_fable_end_review (brief)"),
        ("Version a2 (lane A2", "version note"), ("Not exhaustive (a2, C1 D11", "C1 D11"),
        ("Rival recorded (a2, C2)", "C2 rival"), ("| W0", "C2 H (load table)"), ("| W1", "C2 H (load table)")]
L1, L2 = a1.split("\n"), a2.split("\n")
hunks = []
for tag, i1, i2, j1, j2 in difflib.SequenceMatcher(None, L1, L2, autojunk=False).get_opcodes():
    if tag == "equal":
        continue
    old = "\n".join(L1[max(0, i1 - 1):i2 + 1])
    new = "\n".join(L2[j1:j2])
    src = sorted({s for s, p in ex + ed if p and p in old})
    src += sorted({s for mk, s in MARK if mk in new and s not in src})
    hunks.append({"a1_lines": [i1 + 1, i2], "a2_lines": [j1 + 1, j2], "op": tag, "sources": src})
unsourced = [h for h in hunks if not h["sources"]]

rec.update({
    "validator": {"command": "python -B SP\\Acts\\_validate_strategy_acts.py --md OUT\\book_strategy_Acts.a2.md --plan "
                  "OUT\\strategy_plan_Acts.a2.json", "verdict": sys.argv[1], "runs": int(sys.argv[2]),
                  "problems": [], "parents": 41, "parts": 12, "tiling": "unchanged (make_a2 asserts parents and parts "
                  "equal a1's)"},
    "quote_check": quote_check, "hunks": hunks, "hunks_without_source": unsourced,
    "tool_calls_used": int(sys.argv[3]), "status": "ready_for_final_check",
    "next_cursor": "none: all parts done; the orchestrator reviews the diff, re-runs make_a2_acts.py and the validator",
    "e19_selfreport": "No listing, glob, recursive search or existence check was run; every file was opened by the exact "
                      "path the brief gives or written by lane A2 in OUT. The Grep tool was used once, on the exact "
                      "path of acts_lib.py with no glob or type filter. Two long script outputs were read back from "
                      "the harness's own tool-results file, not from OUT.",
})
(OUT / "a2_reconciliation.json").write_bytes((json.dumps(rec, ensure_ascii=False, indent=1) + "\n").encode("utf-8"))
print("QUOTES checked", checked, "web_phrases", web_phr, "opening_words", open_words, "fails", fails)
print("LABELS", labels, "NONQUOTE", nonquote)
print("PLAN_EDITS", sorted({e["source"] for e in rec["edits"] if e["file"] == "plan"}))
print("HUNKS", len(hunks), "UNSOURCED", [(h["a1_lines"], h["a2_lines"]) for h in unsourced])
for h in hunks:
    print(h["a1_lines"], h["a2_lines"], h["op"], "; ".join(h["sources"])[:110])
