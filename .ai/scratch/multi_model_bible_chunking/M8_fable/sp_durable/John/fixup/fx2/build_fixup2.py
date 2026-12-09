#!/usr/bin/env python3
"""Build the John FIXUP-2 author brief and launch message for one part (W1-W7 and W9; W8 has no FIXUP-2 order).
Ported 2026-11-17 from fx1/build_fixup1.py. Orders are quoted verbatim from the installed round-2 rulings; the licence
table and its exact spans come from fx2_licence.py, the same module the lander's diff gate reads. Pins are measured here, so every pinned
input (the ledger included) must be final before this runs (E-69). The brief is create-only behind the pin guard; the
message uses phase0_lanes/build_launch.MESSAGE and is checked by _brief_pin_check.py and _launch_message_check.py.
usage: build_fixup2.py --part W6 [--execution N --prior-finding FILE]
"""
import argparse
import hashlib
import json
import os
import subprocess
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.stdout.reconfigure(encoding="utf-8")
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import fx2_licence as L  # noqa: E402
from make_baseline import BASELINE  # noqa: E402

BK = L.BK
SP = BK.parent
sys.path.insert(0, str(BK / "phase0_lanes"))
from build_launch import MESSAGE, LEDGER, M8, worker_block  # noqa: E402

SPW = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
SCR = Path(r"C:\Users\lowel\AppData\Local\Temp\claude\7d39b8f3c29da5d9"
           r"\26cf239a-a933-471d-b666-1c084000cf2e\scratchpad\john_r")
WORK = "revising a few fields of candidate reading-unit rows under ruled orders"
SWEEP = BK / "review/cwo_sweep_john.py"
WPV = BK / "writer_lanes/_validate_writer_part_john.py"
CONTRACT_SHA = "4577a87363a9dc378bf07d0055b85eac70a3139f9cec97f7bfb22cbdb9ab9d66"
RANGE = "John.1.1-John.21.25"
env = dict(os.environ, PYTHONUTF8="1", PYTHONDONTWRITEBYTECODE="1")
sha = lambda b: hashlib.sha256(b).hexdigest()  # noqa: E731
KIND_TEXT = {
    "spans": "rewrite only inside the quoted span(s), each the whole sentence that holds a hit; every byte outside them "
             "stays",
    "spans_tags": "as spans, and tier tags may also be added outside the spans (CTL-05); no other prose outside the "
                  "spans changes",
    "tags": "tier tags only: add a tag to each untagged claim sentence; prose outside the tags stays",
    "refs_elem": "same list and length; only the listed element index(es) may change, and each keeps its citation and "
                 "[ROLE] token prefix (every byte up to and including the first ']') byte-identical",
    "elem_remove": "remove exactly the listed element(s); nothing else is removed, changed, moved or added",
    "flag_true": "becomes true; nothing else",
}
COMMON_NOTES = [
    "Greek bytes: every Greek run in a changed field stays byte-identical, and none is added or removed. The lander "
    "compares the Greek runs of every changed field with the pinned value.",
    "7-gram: the arm-b disclosure recurs in 18 rows across seven parts and the arm-d descriptions recur across W2, W5 "
    "and W6. Write each replacement for its own row and vary the wording, so no run of seven words recurs in 10 or more "
    "rows. ngram7 at --gate 10 (HARD) on the whole book is the judge, and a collision found at apply relaunches the "
    "part.",
    "No confidence, grade, span, unit_type, parent_collection or boundary_evidence_refs change except as licensed "
    "below. Any verse your new prose cites must already be in that row's boundary_evidence_refs (refs_mirror stays 0).",
]
ARM_NOTES = {
    "S2-03/CWO-JOHN-05 arm a": "Arm a (book plan as a source label): delete the plan as a label and state the textual "
                               "reason, with the tier on the text claim. A fact that only the plan holds keeps "
                               "REPORTED or EXTRACTED without naming the plan, and never becomes MEASURED.",
    "S2-03/CWO-JOHN-05 arm b": "Arm b (review pipeline), RELEASED by the coverage report: keep every open question "
                               "verbatim, and say in words a reader can follow that it is open, disclosed and not "
                               "decided here, without naming the review pipeline (no 'Fable', 'end review', 'frontier "
                               "question', 'pending ruling'). frontier_flag_considered stays as it is (W9-005 apart, "
                               "under CTL-04). The question itself stays on the end-review list the orchestrator keeps.",
    "S2-03/CWO-JOHN-05 arm c": "Arm c (generator as agent): drop the tool as the agent and keep the tier on the claim.",
    "S2-03/CWO-JOHN-05 arm d": "Arm d (snake_case keys in prose): replace each key token with a plain English "
                               "description of what it names. Greek already in the row may be referred to, but add no "
                               "Greek bytes; the tier is unchanged.",
    "S2-02/CWO-JOHN-04": "S2-02: replace the hand-off phrase with this unit's own textual reason for setting the rival "
                         "aside, tagged with its tier. Change only that phrase and the sentence it ends.",
    "S2-04/CWO-JOHN-06": "S2-04: split the tier in each listed sentence: MEASURED immediately after the "
                         "pilcrow-presence clause, INFERRED on the informs or does-not-decide clause. Tags only, with "
                         "the minimal punctuation the split needs.",
    "CTL-03": "CTL-03: delete each cor_ token from boundary_rationale. Keep a plain-word citation of John's own word if "
              "the sentence has one; delete the clause if it rests only on the key. Remove exactly the listed "
              "observed_substrate_signals element(s) and add nothing. cor_control keys never go into a John row.",
    "CTL-04": "CTL-04: set W9-005 frontier_flag_considered to true; no other field changes under this order.",
    "CTL-05": "CTL-05: in the boundary_rationale and strongest_rejected_alternative of W2-004, W2-005, W2-006 and "
              "W2-009, add a tier tag to every claim sentence that has none, with the tier its own evidence supports, "
              "never MEASURED for a judgement. Tags only. In changes.json list every sentence you tagged, verbatim as "
              "it stands after tagging, under \"ctl05_tagged_sentences\": [{\"row\", \"field\", \"sentence\"}].",
}
PART_NOTES = {
    "W9": ["W9-006 boundary_evidence_refs[4] and W9-012 boundary_evidence_refs[3] are arm-b hits inside refs elements: "
           "change only the note after the [ROLE] token, keep the citation and the token, and keep the question."],
}

def win(p):
    p = Path(p)
    return "SP\\" + str(p.relative_to(SP)).replace("/", "\\") if p.is_relative_to(SP) else "SP\\..\\" + p.name


def guard(p):
    rel = str(p.resolve().relative_to(SP)).replace("\\", "/")
    g = subprocess.run([sys.executable, "-B", str(SP / "campaign" / "_inflight_pin_guard.py"), "--book", "John",
                        "--target", rel], capture_output=True, text=True, encoding="utf-8", cwd=str(SP), env=env)
    if '"verdict": "CLEAR"' not in g.stdout:
        raise SystemExit("REFUSED by pin guard on %s: %s" % (rel, g.stdout[-300:]))


def put(p, b):
    guard(p.parent if not p.exists() else p)
    if p.exists():
        if p.read_bytes() != b:
            raise SystemExit("REFUSED: %s exists with different bytes" % p.name)
        return
    tmp = p.with_name(p.name + ".tmp")
    tmp.write_bytes(b)
    os.replace(tmp, p)


def brief(part, n_exec, out, prior=None):
    rul = json.loads(L.RULINGS.read_text(encoding="utf-8"))
    rep = json.loads(L.REPORT.read_text(encoding="utf-8"))
    bl = json.loads(BASELINE.read_text(encoding="utf-8"))
    lic = L.part_licence(part)
    att = "john_fixup2_%s_a1" % part
    xid = "%s#e%d" % (att, n_exec)
    rows_f, chg_f = "fixup2_%s_rows.jsonl" % part, "fixup2_%s_changes.json" % part
    pins = [L.PINNED, L.RULINGS, L.REPORT, BASELINE, HERE / "fx2_licence.py", BK / "book_strategy_John.md",
            BK / "tools/TOOLKIT.md", BK / "tools/run_validator_suite.py", BK / "tools/ngram7.py",
            BK / "tools/check_tiling.py", BK / "tools/check_register.py", BK / "tools/check_universals.py",
            BK / "tools/check_refs_mirror.py", BK / "tools/check_role_tokens.py", SWEEP, WPV, BK / "John_rp.txt",
            BK / "John_sbl.txt", BK / "John_web_clean.txt", BK / "pmarks_John.json", BK / "john_device_inventory.json",
            SP / "campaign/grader_models.v1.json", LEDGER]
    prev = BK / "fixup/landed2" / ("%s_e%d" % (part, n_exec - 1))
    if n_exec > 1:
        if not prior or "\r" in prior:
            raise SystemExit("REFUSED: execution > 1 needs a --prior-finding text without CR")
        pins += [prev / rows_f, prev / chg_f]
    if sha(L.PINNED.read_bytes()) != L.PINNED_SHA or not sha(L.RULINGS.read_bytes()).startswith(L.RULINGS_SHA):
        raise SystemExit("REFUSED: the pinned draft or the rulings moved")
    tab = "\n".join("| `%s` | `%s` |" % (win(p), sha(Path(p).read_bytes())) for p in pins)
    t = []
    a = t.append
    a("# FIXUP-2 AUTHOR BRIEF, part %s (execution #e%d): John, ruled row repairs (M8_fable, OW-36 queue)\n" % (part, n_exec))
    a("RESEARCH CONTEXT (E-13 preamble): this is scholarly text-structure research on the Greek New Testament (the "
      "Gospel of John, in Greek with a public-domain English translation) for a study corpus. You revise a few fields "
      "of candidate reading-unit rows under ruled orders. Quotations are short, sliced from public witnesses "
      "(Robinson-Pierpont Byzantine text, Unlicense; SBLGNT, CC BY 4.0; World English Bible, public domain), and "
      "carry their attribution.\n")
    a("`SP` = `%s`\n" % SPW)
    a("## AUTHORITY (OW-36; it also travels in your launch message)\n")
    a("The owner authorized this Opus orchestration and its subagents for six books: 1 Corinthians, John, Romans, "
      "Revelation, Hebrews and Matthew. The owner's answer, verbatim: \"Your six-book queue (Recommended)\". "
      "authorization_ref `lowell_chat_2026-10-14_m8_opus_orchestration_six_book_queue`; verify in "
      "`SP\\..\\ERROR_PATTERN_LEDGER.v1.md` lines 3412-3434 only. You run on claude-opus-5-5 as a recorded "
      "grader_fallback (OW-25). You read files under the worktree and write only under your OUT directory; the "
      "orchestrator lands and applies your deliverable. You never run git, never write a receipt and never touch the "
      "registry.\n")
    if n_exec > 1:
        a("## PRIOR EXECUTION #e%d: the finding this execution must clear\n" % (n_exec - 1))
        a("The orchestrator landed `%s#e%d` with problems, so it may not be applied. Its deliverables are pinned "
          "in the input table: `%s` and `%s`. You MAY start from those bytes: copy them into your work directory "
          "and change only what the finding below requires, then rerun every check step in this brief on the "
          "whole result. Every rule in this brief still binds the whole part: licence, kinds, orders, suite duties "
          "and check steps. Your changes file must log every change against the PINNED draft (rows_file_sha256 "
          "as below), not against the #e%d bytes, and must keep every entry of #e%d's changes file that still "
          "describes your rows, including ctl05_tagged_sentences for W2.\n"
          % (att, n_exec - 1, win(prev / rows_f), win(prev / chg_f), n_exec - 1, n_exec - 1))
        a(prior.rstrip("\n") + "\n")
    a("## E-19: the two binding lines\n")
    a("**AFFIRMATIVE NO-CHECK LINE:** your OUT directory `%s` already exists. Write your deliverables directly to "
      "`%s\\%s` and `%s\\%s`. Do not test for the directory, list it or glob it, and write nothing to any other "
      "directory. A shell wildcard is a glob. Private scratch goes in `%s\\work\\`, created with "
      "os.makedirs(exist_ok=True) and never tested first.\n" % (out, out, rows_f, out, chg_f, out))
    a("**EXACT-PATH LAW:** every path you may read is named in this brief. Open each by that exact path. No listing, "
      "no glob, no recursive search. State in your final message that you ran no listing and no glob.\n")
    a("**FORBIDDEN:** any path under `.ai\\scratch\\multi_model_bible_chunking\\` belonging to `M1_cursor`, "
      "`M2_claude_sonnet5`, `M3_claude_frontier`, `M4_codex_gpt55`, `M5_gemini_thinking`, `M6_fable5`, `M7_sol` or "
      "`comparison\\`; every other book's directory under SP; every other part's fix-up OUT; the writers', the "
      "reviewers' and the controlling agent's OUT directories, receipts, final messages and evidence notes; every "
      "`*_attempt_receipts.jsonl`; transcripts; any file not named in this brief. Nothing from another book passes as "
      "John's (E-65).\n")
    a("**Running Python:** always set `PYTHONDONTWRITEBYTECODE=1`, `PYTHONUTF8=1` and `PYTHONIOENCODING=utf-8` and run "
      "`python -B`. Never run any tool not marked RUN below. Never pass `--write`. Never edit any file under the "
      "worktree. Put any script that holds a regular expression or a backslash in a file written whole, never through "
      "a shell heredoc or `python -c`.\n")
    a("## Your role\n")
    a("You are the FIXUP-2 AUTHOR for part %s. Attempt `%s`, execution `%s`. You authored none of the rows, the reviews "
      "or the rulings. The controlling agent (execution john_controlling_rulings_r2_a1#e1) ruled on the S2 review; "
      "its orders to your part are quoted verbatim below. You carry out exactly those orders and nothing else "
      "changes. You do not adjudicate a divided reading, select a textual reading or tradition, settle a contested "
      "interpretation, move any seam or raise any confidence. Where an order gives an exact span or phrase, use it "
      "exactly. Where it asks you to reword, you author the words, under the order, from the witness bytes. Tier "
      "tags: a Greek wording read from a witness is EXTRACTED (TRANSCRIBED is accepted); a reading of structure is "
      "INFERRED; MEASURED is only for a count, an offset or a mark's presence.\n" % (part, att, xid))
    a("## PINNED INPUTS\n")
    a("These are the sha256 digests as this brief was built. Record the digest of each input as you read it; a "
      "mismatch is a hard stop: report it and stop.\n")
    a("| input | sha256 |\n|---|---|\n%s\n" % tab)
    a("How you may use each input:\n")
    a("- `%s`: READ your part's rows in full; other rows only where you check a fact. You change ONLY what the licence "
      "table below allows." % win(L.PINNED))
    a("- `%s`: READ where you check an order's context (your orders are quoted verbatim below)." % win(L.RULINGS))
    a("- `%s`: READ where you check a CWO hit (your rows' hits are listed below)." % win(L.REPORT))
    a("- `%s`: READ `triage_baseline_per_row` for your rows (restated below)." % win(BASELINE))
    a("- `%s`: READ; it is the orchestrator's diff gate. The licence table and spans below are printed from it."
      % win(HERE / "fx2_licence.py"))
    a("- `%s`: READ sections 5, 7 and 8 in full; the rest where you check a fact. BINDING." % win(BK / "book_strategy_John.md"))
    a("- `%s`: READ where you check a suite member's contract. Where it and a tool's code differ, the code is the "
      "contract." % win(BK / "tools/TOOLKIT.md"))
    a("- `%s`, `%s`, `%s`: READ by line; each RP and SBL line is `John.C.V<TAB>text`. Slice every new Greek run or WEB "
      "quotation from these bytes by script. RP first; SBL only to disclose." % (win(BK / "John_rp.txt"),
                                                                              win(BK / "John_sbl.txt"),
                                                                              win(BK / "John_web_clean.txt")))
    a("- `%s`: READ where an order turns on a pilcrow's verse. A mark is cited at the verse it follows." % win(BK / "pmarks_John.json"))
    a("- `%s`: READ where you check a device class or key." % win(BK / "john_device_inventory.json"))
    a("- `%s`: RUN on a PRIVATE COPY of the rows in your OUT\\work only (it writes its report beside its input). Run no "
      "member directly except ngram7.py below." % win(BK / "tools/run_validator_suite.py"))
    a("- `%s`, `%s`, `%s`, `%s`: READ ONLY - NEVER RUN (the suite runs them)." % (
        win(BK / "tools/check_register.py"), win(BK / "tools/check_universals.py"), win(BK / "tools/check_refs_mirror.py"),
        win(BK / "tools/check_role_tokens.py")))
    a("- `%s`: RUN on your private copy with `--gate 10 --full-ids` (it writes nothing)." % win(BK / "tools/ngram7.py"))
    a("- `%s`: RUN on your private copy with `--range %s` (it writes nothing)." % (win(BK / "tools/check_tiling.py"), RANGE))
    a("- `%s`: RUN on your private copy; it prints JSON to stdout and writes nothing, so capture stdout into a file in "
      "your OUT\\work." % win(SWEEP))
    a("- `%s`: RUN on a slice of your private copy holding only your part's rows, with `--part %s --book-index "
      "<your private copy>` (it writes nothing)." % (win(WPV), part))
    a("- `SP\\campaign\\grader_models.v1.json`: READ where you check your model role (grader_fallback).")
    a("- `SP\\..\\ERROR_PATTERN_LEDGER.v1.md`: READ lines 3412-3434 only (OW-36, the owner's grant).\n")
    a("## The orders to part %s (quoted from the rulings file, sha256 %s)\n" % (part, sha(L.RULINGS.read_bytes())))
    for r in rul["rulings"]:
        for o in r.get("orders") or []:
            if o["to"] != "author_fixup:" + part:
                continue
            a("### %s\n" % r["id"])
            a("Decision (verbatim): %s\n" % r.get("decision", ""))
            a("Your order (verbatim): %s\n" % o["order"])
            a("Exact spans (verbatim): %s\n" % json.dumps(o.get("exact_spans") or [], ensure_ascii=False))
    hits = [(cid, h) for cid, hs in rep["orders"].items() for h in hs if h["row"][-6:].startswith(part + "-")]
    cids = sorted({c[:11] for c, _ in hits})
    for c in rul["corpus_wide_orders"]:
        if c["id"] in cids:
            a("### %s (corpus-wide order)\n" % c["id"])
            a("Predicate (verbatim): `%s`\n" % c.get("predicate", ""))
            a("Fields (verbatim): %s\n" % c.get("fields", ""))
            a("Remedy (verbatim): %s\n" % c.get("remedy", ""))
    if hits:
        a("### CWO hits on your rows (MEASURED by the installed sweep on the pinned rows; dispositions classified by "
          "hand in the coverage report)\n")
        a("Every `row_defect` hit must be gone from your rows after your revision, and no new hit may appear. A "
          "`not_defect` hit may stay; if a licensed rewrite touches its sentence, do not turn it into a defect.\n")
        for cid, h in hits:
            a("- %s `%s.%s` %s, match `%s`: \"%s\"" % (cid, h["row"][-6:], h["field"], h["disposition"], h["match"],
                                                  h.get("context") or h.get("text")))
        a("")
        wbc = json.dumps(rep.get("writer_brief_check"), ensure_ascii=False)
        if any(c == "CWO-JOHN-05b" for c, _ in hits) and "RELEASED" in wbc:
            i = wbc.index("RELEASED")
            a("Arm b release (the coverage report's writer_brief_check, verbatim): %s\n" % wbc[i:wbc.index('"', i)])
    a("## Notes on your orders (orchestrator; they restate the orders, never widen them)\n")
    orders = []
    for v in lic.values():
        orders += [o for o in v["orders"] if o not in orders]
    for o in orders:
        a("- " + ARM_NOTES[o])
    for x in PART_NOTES.get(part, []) + COMMON_NOTES:
        a("- " + x)
    a("")
    a("## What you may change (the lander refuses any other difference)\n")
    a("A row may differ from its pinned value ONLY in these (row, field) pairs, each under its kind. Every other field "
      "of every row stays byte-identical as a JSON value. Rows not listed are not yours to change.\n")
    a("| row | field | kind | orders |\n|---|---|---|---|")
    for (row, f), v in lic.items():
        a("| %s | %s | %s | %s |" % (row, f, v["kind"], ", ".join(v["orders"])))
    a("")
    a("Kinds: " + "; ".join("`%s`: %s" % (k, KIND_TEXT[k]) for k in sorted({v["kind"] for v in lic.values()})) + ".\n")
    a("### The licensed spans and elements, verbatim (JSON strings; a span is the whole sentence that holds a hit)\n")
    for (row, f), v in lic.items():
        if v["kind"] in ("spans", "spans_tags"):
            for x in L.SPANS[(row, f)]:
                a("- %s.%s span: %s" % (row, f, json.dumps(x, ensure_ascii=False)))
        if v["kind"] == "refs_elem":
            a("- %s.%s element index(es): %s" % (row, f, v["indexes"]))
        if v["kind"] == "elem_remove":
            a("- %s.%s remove exactly: %s" % (row, f, json.dumps(v["remove"], ensure_ascii=False)))
    a("")
    a("If an order cannot be followed as written, or a rewrite would leave a seam without ground, leave that field at "
      "its pinned value and report it under `blocked` (with its row and field) and the measured evidence. Do not improvise and do not widen "
      "a licence.\n")
    base = {k: v for k, v in bl["triage_baseline_per_row"].items() if k.startswith(part + "-")}
    a("## Triage baseline on your rows (MEASURED by the suite on the pinned rows)\n")
    a("```\n%s\n```\n" % json.dumps(base, ensure_ascii=False))
    a("After your revision no counter on any of your rows may be higher than here, and no new class may appear.\n")
    a("## Suite duties your new text must keep (the suite is the mechanical judge)\n")
    a("- placeholder: no unfilled template placeholder (" + "%" + "s, " + "%" + "(x)s, {name}, {0}, {}) in any field of "
      "any row.")
    a("- Never hand-type Greek: every Greek run you add is sliced by script from the witness bytes, NFC as the witness "
      "has it.")
    a("- WEB quotations are sliced from `%s`, in double curly quotes, attributed." % win(BK / "John_web_clean.txt"))
    a("- register rule: this is a scholar-facing record; no staged file names, inventories, strategy sections, internal "
      "rule labels, ruling ids, row pointers or process talk in row prose. A pilcrow or sign informs; it never opens, "
      "marks, closes, sets or decides a unit.")
    a("- single-witness: keep the literal single-witness disclosure wherever a row already carries it.")
    a("- A mark is cited at the verse it FOLLOWS.")
    a("- A categorical claim (\"no\", \"only\", \"every\") stands only if the thing is absent from BOTH witnesses.")
    a("- 7-gram: add no run of seven words that repeats across rows. Write each row's new sentences for that row.")
    a("- Refs: no boundary_evidence_refs element is added or removed; the DEF-A4-ARGUED entries, each ROLE token, "
      "face qualifier and seam pair stay (W9's licensed elements keep their citation and token).")
    a("- language_zones and cap_sweep are out of scope (no seam moves).\n")
    a("## What the next check measures (GATE-E2's s2_conditions, verbatim)\n")
    for i, c in enumerate(rul["gate"]["s2_conditions"], 1):
        a("%d. %s" % (i, c))
    a("")
    a("## How you check your work (in `%s\\work\\`)\n" % out)
    a("1. Copy `%s` byte-identically to `work\\rows_applied.jsonl` and replace your part's changed rows with your "
      "revised rows (same order, same line form)." % win(L.PINNED))
    a("2. RUN `run_validator_suite.py work\\rows_applied.jsonl`: summary.hard_status GREEN, dead_members []; on your "
      "rows the triage counters meet the baseline rule above.")
    a("3. RUN `ngram7.py work\\rows_applied.jsonl --gate 10 --full-ids`: GREEN, no offending gram.")
    a("4. RUN `check_tiling.py work\\rows_applied.jsonl --range %s`: GREEN, 879 of 879." % RANGE)
    a("5. RUN `cwo_sweep_john.py work\\rows_applied.jsonl` with stdout captured to `work\\cwo.json`: on your rows no "
      "row_defect hit listed above remains, no CWO-JOHN-05cor hit remains in any field, and no hit appears that is "
      "not listed above.")
    a("6. Write your part's rows to `work\\slice_%s.jsonl` and RUN `_validate_writer_part_john.py work\\slice_%s.jsonl "
      "--part %s --book-index work\\rows_applied.jsonl`: GREEN." % (part, part, part))
    a("7. By a script file, on your rows: each changed (row, field) is in the licence table and holds its kind (you may "
      "import `fx2_licence` from its pinned path and call `check(kind, old, new, SPANS.get((row, field)), "
      "licence()[(row, field)])` to test this); every field not licensed "
      "is equal as a JSON value to the pinned row; each listed row_defect hit is gone; every Greek run in a changed field is unchanged.\n")
    a("## Deliverables\n")
    a("- `%s\\%s`: one JSON object per line, the FULL revised row for every row you changed (and only those), in the "
      "pinned rows' order, every untouched field byte-identical as a JSON value." % (out, rows_f))
    a("- `%s\\%s`:\n" % (out, chg_f))
    a("```\n{\"attempt_id\":\"%s\",\"execution_id\":\"%s\",\"rows_file_sha256\":\"<pinned rows digest>\",\"input_rows_sha256\":\"<the same digest>\",\n"
      " \"changes\":[{\"row\":\"<W?-0??>\",\"field\":\"<field>\",\"order\":\"<ruling id or CWO id>\",\"before\":\"<exact "
      "removed span, or empty>\",\"after\":\"<exact new span, or empty>\",\n             \"tier\":\"MEASURED|INFERRED\","
      "\"evidence\":\"<script + input + output>\"}],\n \"blocked\":[{\"row\":\"<W?-0??>\",\"field\":\"<field>\",\"order\":\"<ruling id>\",\"why\":\"...\","
      "\"evidence\":\"...\"}],\n%s \"checks\":{\"suite\":\"<hard_status, dead_members, your rows' triage counters>\","
      "\"ngram7\":\"...\",\"tiling\":\"...\",\"cwo\":\"...\",\"part_validator\":\"...\",\"licence\":\"...\","
      "\"unlicensed_fields_equal\":true}}\n```\n"
      % (att, xid, " \"ctl05_tagged_sentences\":[{\"row\":\"<W2-0??>\",\"field\":\"<field>\",\"sentence\":\"<the "
                   "tagged sentence, verbatim after tagging>\"}],\n" if part == "W2" else ""))
    a("## Budget\n")
    a("Keep to roughly 30 tool calls (W2, W4 and W6 may need up to 40). Report exactly what you ran and what it "
      "returned.\n")
    a("## Efficiency contract\n")
    a("M8-EFFICIENCY-V1\nEFFICIENCY-CONTRACT: %s\\campaign\\REVIEWER_CONTINUATION_CONTRACT.v1.md sha256 %s\nSave each "
      "complete bounded review unit and exact next cursor in your authorized OUT; partial output is not acceptance. "
      "Preserve the unchanged legacy final deliverable contract.\nEFFICIENCY-OUT: %s\n" % (SPW, CONTRACT_SHA, out))
    a("## YOUR FINAL MESSAGE (OW-8 evidence-and-decision record)\n")
    a("Return JSON only:\n")
    a("```\n{\"attempt_id\":\"%s\",\"execution_id\":\"%s\",\n \"sources\":[\"<exact paths you read, with sha256>\"],\n"
      " \"outcome\":{\"changed\":[{\"what\":\"<row.field>\",\"why\":\"<ruling id>\"}]},\n \"verification\":[{\"claim\":"
      "\"...\",\"how\":\"<tool + argument, or the exact bytes read>\",\"result\":\"confirmed|refuted\"}],\n "
      "\"unresolved_uncertainty\":[{\"what\":\"...\",\"why_it_matters\":\"...\"}],\n \"e19_selfreport\":\"ran no "
      "listing, no glob, no recursive search, read no transcript; read only the exact paths named\",\n "
      "\"rows_sha256\":\"<sha256 of %s>\",\"changes_sha256\":\"<sha256 of %s>\",\n \"limit\":\"accountable work "
      "summary; not chain of thought and not independent proof\"}\n```" % (att, xid, rows_f, chg_f))
    return "\n".join(t) + "\n", xid


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--part", required=True, choices=L.PARTS)
    ap.add_argument("--execution", type=int, default=1)
    ap.add_argument("--prior-finding")
    a = ap.parse_args()
    tag = "" if a.execution == 1 else "_e%d" % a.execution
    out = SCR / "john_fx2" / (a.part + tag)
    prior = Path(a.prior_finding).read_text(encoding="utf-8") if a.prior_finding else None
    if (a.execution > 1) != bool(prior):
        raise SystemExit("REFUSED: --prior-finding is required exactly when --execution > 1")
    text, xid = brief(a.part, a.execution, str(out), prior)
    if xid not in text:
        raise SystemExit("REFUSED: the brief does not name %s" % xid)
    bb = text.encode("utf-8")
    if b"\r" in bb:
        raise SystemExit("REFUSED: CR in the brief")
    brief_p = BK / "fixup" / ("FIXUP2_BRIEF_%s%s.md" % (a.part, tag))
    put(brief_p, bb)
    msg = MESSAGE.format(ledger=str(LEDGER), brief=str(brief_p), sha=sha(bb), work=WORK, efficiency=worker_block(M8),
                         out=str(out))
    msg_p = SCR / "john_review_msgs" / ("launch_message_FX2_%s%s.txt" % (a.part, tag))
    msg_p.parent.mkdir(parents=True, exist_ok=True)
    if msg_p.exists() and msg_p.read_bytes() != msg.encode("utf-8"):
        raise SystemExit("REFUSED: %s exists and differs" % msg_p.name)
    msg_p.write_bytes(msg.encode("utf-8"))
    out.mkdir(parents=True, exist_ok=True)
    run_ = lambda *x: subprocess.run([sys.executable, "-B", *x], cwd=str(SP), capture_output=True, text=True,  # noqa: E731
                                     encoding="utf-8", env=env)
    pc = run_("campaign/_brief_pin_check.py", "--brief", str(brief_p))
    lm = run_("campaign/_launch_message_check.py", "--book", "John", "--message", str(msg_p))
    print(json.dumps({"execution": xid, "brief": str(brief_p.relative_to(SP)), "brief_sha256": sha(bb),
                      "brief_chars": len(text), "message": str(msg_p), "message_sha256": sha(msg_p.read_bytes()),
                      "licensed_pairs": len(L.part_licence(a.part)),
                      "brief_pin_check": json.loads(pc.stdout)["verdict"],
                      "launch_message_check": json.loads(lm.stdout)["verdict"],
                      "launch_message_gaps": json.loads(lm.stdout)["gaps"]}, ensure_ascii=False))


if __name__ == "__main__":
    main()
