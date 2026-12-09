#!/usr/bin/env python3
"""Build the John FIXUP-1 author brief and launch message for one part (S1-ROUTING order W8, W4, W5, W6, W7, W3, W2).
Ported 2026-11-16 from 1Cor/fixup/fx3/build_fixup3.py. Orders are quoted verbatim from the installed rulings; the licence
table comes from fx1_licence.py, the same module the lander's diff gate reads. Pins are measured here, so every pinned
input (the ledger included) must be final before this runs (E-69). The brief is create-only behind the pin guard; the
message uses phase0_lanes/build_launch.MESSAGE and is checked by _brief_pin_check.py and _launch_message_check.py.
usage: build_fixup1.py --part W8 [--execution N]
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
import fx1_licence as L  # noqa: E402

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
    "free": "reword as the order says",
    "spans": "rewrite only the quoted span(s); every other byte of the field stays",
    "tags_insert": "tier tags only, plus the ONE insertion the order names; prose outside the tags stays",
    "tags": "tier tags only (add, retag or qualify a tag); prose outside the tags stays",
    "refs_add": "additions only: every pinned element stays, in order, byte-identical",
    "conf_medium": "stays, or becomes \"medium\"; nothing else",
}
NOTES = {
    "W8": ["S1-01: vary the pilcrow note per row (a pilcrow informs; the text signal is the agent) so that no run of seven "
           "words recurs in 10 or more rows; ngram7 at --gate 10 is the judge.",
           "S1-09: for each of W8-005, W8-013, W8-014 and W8-015 either lower confidence to \"medium\" or name the onset "
           "signal with its tier tag; record which in that row's boundary_rationale. Never raise.",
           "After your rewrite, the register member's mark_as_agent class reads 0 on every W8 row (the installed TF-1 "
           "predicate, the same as CWO-JOHN-01's).",
           "boundary_evidence_refs, span, parent_collection, unit_type and every unlicensed field stay as they are, so "
           "any verse your new prose cites must already be in that row's boundary_evidence_refs (the refs_mirror member "
           "must report no worklist entry on your rows)."],
    "W4": ["S1-07: retag by content. A wording read from the witness becomes EXTRACTED (TRANSCRIBED is accepted); a "
           "reading of structure becomes INFERRED; a checkable count, offset or mark presence keeps MEASURED.",
           "The sentences that list checkable verse positions ('Verses carrying SBLGNT critical signs here:' and 'SBLGNT "
           "variant sites inside this span:') keep MEASURED; the coverage report records them as kept.",
           "The parenthetical '(close seam, opening the following unit)' is a position, ruled not a defect: leave it.",
           "In your changes JSON add \"measured_counts\": {\"W4-001\": [before, after], ...} for all 19 rows, counted by "
           "script as whole-word MEASURED occurrences across the three prose fields.",
           "S1-15: in W4-017 boundary_rationale insert the RP attribution before the rp:John.8.42 run; no other change "
           "in that sentence."],
    "W5": ["S1-05: one new boundary_evidence_refs element for each worklist entry below (row, citation, class), each "
           "carrying exactly one ROLE_VOCABULARY token (DEF-A4-ARGUED; see check_refs_mirror.py ROLE_VOCABULARY) in the "
           "row's local form. No prose changes for this order.",
           "S1-08: rewrite only the named sentences; drop the staged-file or strategy referent and state the text reason; "
           "keep every tier tag; change no span, grade or ref (S1-05 additions apart)."],
    "W6": ["S1-06: one new boundary_evidence_refs element for each worklist entry below, each carrying exactly one "
           "ROLE_VOCABULARY token in the row's local form. No prose changes for this order.",
           "CTL-02 and the added CWO-JOHN-03 order: rewrite only the quoted parentheticals and clauses; drop the "
           "inventory or rule-id referent and state the text reason.",
           "W6-010 boundary_rationale: the MEASURED tag on 'neither decides' becomes INFERRED (a reading, not a "
           "measurement); tags only."],
    "W7": ["S1-10: in W7-014 either lower confidence to \"medium\" or name the signal with its tier tag; change only "
           "confidence and the sentence that names it.",
           "CWO-JOHN-02 (tags only): in the device_notes hits listed below, an SBLGNT wording read from the witness "
           "becomes EXTRACTED."],
    "W3": ["CTL-01: rewrite the one quoted clause in W3-006 so that the text signal is the agent and the pilcrow "
           "informs only; nothing else."],
    "W2": ["CTL-01: rewrite the two quoted sentences so that the text signal is the agent and the pilcrow informs only; "
           "nothing else."],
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
    wl = json.loads(L.WORKLIST.read_text(encoding="utf-8"))
    lic = L.part_licence(part)
    att = "john_fixup1_%s_a1" % part
    xid = "%s#e%d" % (att, n_exec)
    rows_f, chg_f = "fixup1_%s_rows.jsonl" % part, "fixup1_%s_changes.json" % part
    pins = [L.PINNED, L.RULINGS, L.REPORT, L.WORKLIST, HERE / "fx1_licence.py", BK / "book_strategy_John.md",
            BK / "tools/TOOLKIT.md", BK / "tools/run_validator_suite.py", BK / "tools/ngram7.py",
            BK / "tools/check_tiling.py", BK / "tools/check_register.py", BK / "tools/check_universals.py",
            BK / "tools/check_refs_mirror.py", BK / "tools/check_role_tokens.py", SWEEP, WPV, BK / "John_rp.txt",
            BK / "John_sbl.txt", BK / "John_web_clean.txt", BK / "pmarks_John.json", BK / "john_device_inventory.json",
            SP / "campaign/grader_models.v1.json", LEDGER]
    prev = BK / "fixup/landed1" / ("%s_e%d" % (part, n_exec - 1))
    if n_exec > 1:
        if not prior or "\r" in prior:
            raise SystemExit("REFUSED: execution > 1 needs a --prior-finding text without CR")
        pins += [prev / rows_f, prev / chg_f]
    if sha(L.PINNED.read_bytes()) != L.PINNED_SHA or not sha(L.RULINGS.read_bytes()).startswith(L.RULINGS_SHA):
        raise SystemExit("REFUSED: the pinned draft or the rulings moved")
    tab = "\n".join("| `%s` | `%s` |" % (win(p), sha(Path(p).read_bytes())) for p in pins)
    t = []
    a = t.append
    a("# FIXUP-1 AUTHOR BRIEF, part %s (execution #e%d): John, ruled row repairs (M8_fable, OW-36 queue)\n" % (part, n_exec))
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
          "describes your rows, including measured_counts where the part requires them.\n"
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
    a("You are the FIXUP-1 AUTHOR for part %s. Attempt `%s`, execution `%s`. You authored none of the rows, the reviews "
      "or the rulings. The controlling agent (execution john_controlling_rulings_r1_a1#e1) ruled on the S1 review; "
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
    a("- `%s`: READ `entries` for your part and `triage_baseline_per_row` for your rows (both are restated below)."
      % win(L.WORKLIST))
    a("- `%s`: READ; it is the orchestrator's diff gate. The licence table below is printed from it." % win(HERE / "fx1_licence.py"))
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
    hits = [(cid, h) for cid, o in rep["orders"].items() for h in o["hits"] if h["row"][-6:].startswith(part + "-")]
    cids = sorted({c for c, _ in hits})
    for c in rul["corpus_wide_orders"]:
        if c["id"] in cids:
            a("### %s (corpus-wide order)\n" % c["id"])
            a("Predicate (verbatim): `%s`\n" % c.get("predicate", ""))
            a("Fields (verbatim): %s\n" % c.get("fields", ""))
            a("Remedy (verbatim): %s\n" % c.get("remedy", ""))
    if hits:
        a("### CWO hits on your rows (MEASURED by the installed sweep on the pinned draft; dispositions from the "
          "coverage report)\n")
        a("Every `row_defect` hit must be gone from your rows after your revision. A `not_defect_recorded` or `kept` "
          "hit may stay; if a licensed rewrite touches its sentence, do not turn it into a defect.\n")
        for cid, h in hits:
            a("- %s `%s.%s` %s%s: \"%s\"" % (cid, h["row"][-6:], h["field"], h["disposition"],
                                            (" (remedy: %s)" % h["remedy"]) if h.get("remedy") else "", h["text"]))
        a("")
    a("## Notes on your orders (orchestrator; they restate the orders, never widen them)\n")
    for x in NOTES[part]:
        a("- " + x)
    a("")
    ent = [e for e in wl["entries"] if e["row"].startswith(part + "-")]
    if ent:
        a("## The refs_mirror worklist for your part (%d entries, MEASURED on the pinned draft)\n" % len(ent))
        a("Each entry is a citation in your rows' prose that boundary_evidence_refs does not mirror. Add one refs "
          "element per entry (the same citation may need one element, not one per mention; the member reads the "
          "citation, the field and the class).\n")
        a("| row | field | raw | citation | class |\n|---|---|---|---|---|")
        for e in ent:
            a("| %s | %s | %s | %s | %s |" % (e["row"], e["field"], e["raw"], e["citation"], e["class"]))
        a("")
    a("## What you may change (the lander refuses any other difference)\n")
    a("A row may differ from its pinned value ONLY in these (row, field) pairs, each under its kind. Every other field "
      "of every row stays byte-identical as a JSON value. Rows not listed are not yours to change.\n")
    a("| row | field | kind | orders |\n|---|---|---|---|")
    for (row, f), v in lic.items():
        a("| %s | %s | %s | %s |" % (row, f, v["kind"], ", ".join(v["orders"])))
    a("")
    a("Kinds: " + "; ".join("`%s`: %s" % (k, KIND_TEXT[k]) for k in sorted({v["kind"] for v in lic.values()})) + ".\n")
    a("If an order cannot be followed as written, or a rewrite would leave a seam without ground, leave that field at "
      "its pinned value and report it under `blocked` with the measured evidence. Do not improvise and do not widen "
      "a licence.\n")
    base = {k: v for k, v in wl["triage_baseline_per_row"].items() if k.startswith(part + "-")}
    a("## Triage baseline on your rows (MEASURED by the suite on the pinned draft)\n")
    a("```\n%s\n```\n" % json.dumps(base, ensure_ascii=False))
    a("After your revision no counter on any of your rows may be higher than here, and no new class may appear. The "
      "counters your orders target should fall (W8: register mark_as_agent 0; W5 and W6: refs_mirror 0).\n")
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
    a("- Refs: the DEF-A4-ARGUED entries, each ROLE token, face qualifier and seam pair in boundary_evidence_refs "
      "stay; no element is removed; new elements follow the row's local form.")
    a("- language_zones and cap_sweep are out of scope (no seam moves).\n")
    a("## What the next check measures (GATE-E1's s2_conditions, verbatim)\n")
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
      "row_defect hit listed above remains, and no hit appears that is not listed above.")
    a("6. Write your part's rows to `work\\slice_%s.jsonl` and RUN `_validate_writer_part_john.py work\\slice_%s.jsonl "
      "--part %s --book-index work\\rows_applied.jsonl`: GREEN." % (part, part, part))
    a("7. By a script file, on your rows: each changed (row, field) is in the licence table and holds its kind (you may "
      "import `fx1_licence.check(kind, old, new, spans)` from its pinned path to test this); every field not licensed "
      "is equal as a JSON value to the pinned row; each exact span named in an order is gone or changed as ordered.\n")
    a("## Deliverables\n")
    a("- `%s\\%s`: one JSON object per line, the FULL revised row for every row you changed (and only those), in the "
      "pinned rows' order, every untouched field byte-identical as a JSON value." % (out, rows_f))
    a("- `%s\\%s`:\n" % (out, chg_f))
    a("```\n{\"attempt_id\":\"%s\",\"execution_id\":\"%s\",\"rows_file_sha256\":\"<pinned rows digest>\",\n"
      " \"changes\":[{\"row\":\"<W?-0??>\",\"field\":\"<field>\",\"order\":\"<ruling id or CWO id>\",\"before\":\"<exact "
      "removed span, or empty>\",\"after\":\"<exact new span, or empty>\",\n             \"tier\":\"MEASURED|INFERRED\","
      "\"evidence\":\"<script + input + output>\"}],\n \"blocked\":[{\"order\":\"<ruling id>\",\"why\":\"...\","
      "\"evidence\":\"...\"}],\n \"checks\":{\"suite\":\"<hard_status, dead_members, your rows' triage counters>\","
      "\"ngram7\":\"...\",\"tiling\":\"...\",\"cwo\":\"...\",\"part_validator\":\"...\",\"licence\":\"...\","
      "\"unlicensed_fields_equal\":true}}\n```\n" % (att, xid))
    a("## Budget\n")
    a("Keep to roughly 30 tool calls (W4, W5 and W6 may need up to 40). Report exactly what you ran and what it "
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
    out = SCR / "john_fx1" / (a.part + tag)
    prior = Path(a.prior_finding).read_text(encoding="utf-8") if a.prior_finding else None
    if (a.execution > 1) != bool(prior):
        raise SystemExit("REFUSED: --prior-finding is required exactly when --execution > 1")
    text, xid = brief(a.part, a.execution, str(out), prior)
    if xid not in text:
        raise SystemExit("REFUSED: the brief does not name %s" % xid)
    bb = text.encode("utf-8")
    if b"\r" in bb:
        raise SystemExit("REFUSED: CR in the brief")
    brief_p = BK / "fixup" / ("FIXUP1_BRIEF_%s%s.md" % (a.part, tag))
    put(brief_p, bb)
    msg = MESSAGE.format(ledger=str(LEDGER), brief=str(brief_p), sha=sha(bb), work=WORK, efficiency=worker_block(M8),
                         out=str(out))
    msg_p = SCR / "john_review_msgs" / ("launch_message_FX1_%s%s.txt" % (a.part, tag))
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
