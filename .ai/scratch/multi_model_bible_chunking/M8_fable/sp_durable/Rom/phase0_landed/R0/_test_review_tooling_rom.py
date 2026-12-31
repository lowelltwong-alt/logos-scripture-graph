#!/usr/bin/env python3
"""Must-fail and must-pass harness for the Romans review-round tooling, run in a mirror only.

Ported 2026-12-09 by lane rom_review_tooling_r0_a1 (claude-opus-5-5, grader_fallback (OW-25)) from
SP/Rev/review/_test_review_tooling_rev.py (sha256 2e1c3a8d...; read, never run). Revelation's harness proved its builder,
recorders, applier and install script in a mirror with synthetic stand-ins; this one does the same for Romans, with the
Romans lanes (L1, L2, PB, PB2, FIXUP, RC, BB), nine parts, the every-edge seam context, the lexical and BB pin slots and
the Fable model sentence. Changed from Revelation: no L1F/L3 arms; new arms for the L2 lexical refusal, the BB questions
refusal, the model-sentence count assertion, a damaged OW-36 list, a BOSS lane moved to Opus, a neighbour row that misses
its edge, a rows file off its writer landing digest, and a whole chain W1-W9 (L1, L2, PB, applier) that ends in a BB build.

How the mirror is built (no listing and no glob: every file is named in COPYSET):
  - --src is a byte-exact copy set laid out as M8/sp_durable/<rel> (and M8/greek_substrate/tools/greek_lib.py); every
    file of COPYSET is copied from it to --mirror with its sha256 checked against COPYSET before and after the copy;
  - --mirror must be a folder named M8_fable, because the launch message check requires the literal
    "M8_fable\\ERROR_PATTERN_LEDGER.v1.md" and build_launch derives the ledger path from the folder name;
  - SYNTHETIC stand-ins, disclosed in the result: the M8 ledger, grader_models.v1.json and
    REVIEWER_CONTINUATION_CONTRACT.v1.md (READ-only inputs, not authorized to copy), the eight suite members COPYSET
    does not carry (pinned by the builder, never run by these tools), the part writer brief BRIEF_W1.md (FIXUP's pin),
    the three lexical outputs and the BB questions file (fixture pins), and every lane deliverable (fixtures shaped to
    the deliverable contracts);
  - the twelve tooling files are copied from --tooling into <mirror>/sp_durable/Rom/review/;
  - L2 and BB are built by <mirror>/sp_durable/Rom/review/_fixture_pinned_build_review_launch.py, a copy of the builder
    whose LEXICAL_PINS and BB_QUESTIONS lines are replaced (count-asserted, once each) by fixture pins. The installed
    builder keeps both lists empty and is proved to refuse L2 and BB.
WRITE SITES (E-67): everything under --mirror (refused unless it is a folder named M8_fable whose parent is named mirror,
and, when it exists, unless it holds the marker file .r0_harness_mirror this harness writes), and the --result file.
The tools it runs write only inside the mirror (their own write sites).

usage: _test_review_tooling_rom.py --src DIR --mirror DIR --tooling DIR --result FILE
"""
import argparse
import hashlib
import json
import os
import shutil
import string
import subprocess
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

sys.dont_write_bytecode = True
sys.stdout.reconfigure(encoding="utf-8")
COPYSET = [
    ('Rom/Rom_rp.txt', '4013bb8f1b08fe296c60d8d7ef19bc2d7404231bb78e72c505f321dd5f48e203'),
    ('Rom/Rom_sbl.txt', '9c179cfd84670f12f1067da89a22404816e9651997039f9bfa4f34425bc316e6'),
    ('Rom/Rom_web_clean.txt', 'addf345a043ff73612494f85924ab8f74c572295f76f62aa84c923f9e20b2b50'),
    ('Rom/pmarks_Rom.json', '434cac73952f3cb572fb694626173652c7bed397080357478b5d92695345e29f'),
    ('Rom/web_greek_offset_map.json', '8fd4273cc4607d919d1257b885f705dbc39296a289d0b9292e373f8cbcab89ff'),
    ('Rom/verse_inventory.json', 'd26ebe0c78bf98cccc20da0b7569e5e9d7ddb0a180e4ea7dde4ff66918bf1881'),
    ('Rom/web_greek_verse_check.json', '7d125dc25a035ab967d7781f5d755840f8ad89682e3faf8766eaf4d68653cf77'),
    ('Rom/rom_device_inventory.json', 'ef8e4df71166858fa7c27a32c0f9df62a99557932bc6adeaf6706a9cc5c4efea'),
    ('Rom/tools/TOOLKIT.md', '644367e721c1d0392f359df803d17e091101d747a0673ef28408b989ec181deb'),
    ('Rom/book_strategy_Rom.md', 'abd1e8f4d10ae0c2a83b20f390ced7e290a97316e869dc959cd91d5b423baba4'),
    ('Rom/strategy_plan_Rom.json', '0b0a9b6c25a4b0d8f0e4861e9af90e564c29167ce30dba7737a14a1bd39f372f'),
    ('Rom/owner_inputs/owner_answers_2026-12-09.md', '14379174593cb7798395d00dcc4bc03d6219c733adda27b881df852f2db7be1d'),
    ('Rom/owner_inputs/owner_words_2026-12-09.md', '7fbbe54b0dcebbc9fe90f5393730160ae9120964641c10209861312abe018360'),
    ('Rom/rom_writer_attempt_receipts.jsonl', 'ba27645c3253b7257f3e6621fab649e0a0ffaee138ece168c01b1756ae92dd5b'),
    ('Rom/writer/W1_rows.jsonl', '35dd84fd1238c6f9c71e7cd9d0c5c414a3d204be8e0215e144b4dab25f023f5f'),
    ('Rom/writer/W2_rows.jsonl', '4ef3c55caf79a707981ec7540e4917773c7cdbfa69dfc4da9e83fbbe7b200d5c'),
    ('Rom/writer/W3_rows.jsonl', '9d05290fcd6032eeb0add8978e37e1172965ea83549c2103f66d7e23d988d92f'),
    ('Rom/writer/W4_rows.jsonl', '3f8a602b2238d64a9726d0c7d1aa4ecad827644a343e97d97c73b567b009a2fb'),
    ('Rom/writer/W5_rows.jsonl', 'feb7693ba8f293c40557ec23d5ccf800b8d2a9fdbc14229541ed09ba208bbb0a'),
    ('Rom/writer/W6_rows.jsonl', '401912f5f78ecd9e4710dfa5e3fe7885a41a7acb200f13cdad488f26e74536d9'),
    ('Rom/writer/W7_rows.jsonl', 'cce5ce5150bb7699e98664b3a299e11e7f797dd1bba0107324b34f77c6c5ef22'),
    ('Rom/writer/W8_rows.jsonl', 'adaf6773babdccc1c4b82bb4fd5df4c470adb4ce73549317e97642b5a539dfb3'),
    ('Rom/writer/W9_rows.jsonl', 'cdd2d496c32e1530bfeafb5a8d02b7be31ca83685020060c7022cd8686c9b4ef'),
    ('Rom/writer/draft_rows_combined.jsonl', '0e741d1752e226e25ff2b08cb692711dca4aeb3db6903d1bb5df4380cf327b08'),
    ('Rom/writer/draft_rows_combined.report.json', '8762fcf5930e8b344384712f6966596041d3864f561f605962d4f7fbe7a3a106'),
    ('Rom/writer/combined_checks.v1.json', '962000e5420c06094a258ee7c647aa638dce2bd5c98e5da026bae95aeb2fa4c0'),
    ('Rom/writer_lanes/_validate_writer_part_rom.py', '94745fe0fe870bfa9c06317c73b5b247ddb44561ae164981a2dcaaf6b5374583'),
    ('Rom/writer_lanes/build_writer_launch.py', '2a6c1f1fbe17e9c858f69685eca4506ea31685bb3c94eb3672ea8507911a90ee'),
    ('Rom/writer_lanes/BRIEF_W.template.md', '2a88cecd4b608c521bc72d44f034013e75067c8c58ea50fb77a3e0c4da70a2fc'),
    ('Rom/writer_lanes/append_launch_row.py', '3f380fdfa86a70c29e25e069c6db70d4a7ea4f6069d394aafe5c8a7f625bd6e4'),
    ('Rom/writer_lanes/append_landing_row.py', '731ea029e7d7f462d9f7ab61fa691df82be005ab51030df294676889ec350578'),
    ('Rom/phase0_lanes/build_launch.py', 'bae3d709159d17372440fbf99e1847da5dd2bc432d8b8cd7a7e2e835e5fb4dff'),
    ('campaign/_inflight_pin_guard.py', 'b22b8b71caad1099a5bf1d359ec4acf153b2b330dbf592b192187cb794f88866'),
    ('campaign/m8_execution_efficiency.py', 'c9262474f94bdb0eefa274e4e606856e94feeb45e5caaab71a549f737ede27a2'),
    ('campaign/_brief_pin_check.py', '364ba8154fe77db02a244ef7799eb72a516a2db2181beea7ed4665ebd798f740'),
    ('campaign/_launch_message_check.py', 'e0cfb4402b614c1e88fb34a5b1f3d8438dd7124dbccc17bc245d981b30d0746b'),
    ('Rom/tools/run_validator_suite.py', '57a32b1933ee1285a752886ef765e97a245c1f077bef206962bf8867e6027164'),
    ('Rom/tools/check_tiling.py', '074e56dedc12711410124f1e07ba71826ff97ceebbc8c3aa361d19048ff52acd'),
    ('Rom/tools/citation_sweep.py', '4d8efe39850b9c6579c5a7b6526de64965f006bcb7f16391c6cc26a9a1c550e9'),
    ('Rom/tools/normalize_greek_in_json.py', '01ca0bbd3e07a799539e0402301a0fddb6565830b5d7b8fbe3eb55ee9dcbfb44'),
    ('Rom/tools/ngram7.py', '6d2dd1e9e91912f730cc06752a1ed1c3c552122130d5f45dff1efe4f10ac0a1a'),
    ('Rom/tools/rom_lib.py', 'f7c1db160697efb370878af11c849277b7387d8fb03ac9016c1b11451f0d55d1'),
    ('../greek_substrate/tools/greek_lib.py', 'a0bab9868a824784af2c521ff584bb5079738ed16e5cb72b4f300614b0911dfd'),
]
TWELVE = ["build_review_launch.py", "append_review_launch_row.py", "append_review_landing_row.py", "apply_part_ruling.py",
          "install_review_output.py", "_test_review_tooling_rom.py", "BRIEF_L1.template.md", "BRIEF_L2.template.md",
          "BRIEF_PB.template.md", "BRIEF_FIXUP.template.md", "BRIEF_RC.template.md", "BRIEF_BB.template.md"]
SUITE_SYNTH = ["check_web_quotes", "check_refs_mirror", "check_marks", "check_universals", "cap_sweep", "check_register",
               "check_role_tokens", "check_placeholders"]
PARTS = ["W%d" % i for i in range(1, 10)]
OPUS_SENTENCE = "Every role runs on claude-opus-5-5, as a recorded grader_fallback (OW-25)."
sha = lambda b: hashlib.sha256(b).hexdigest()  # noqa: E731
ENV = dict(os.environ, PYTHONUTF8="1", PYTHONDONTWRITEBYTECODE="1", PYTHONIOENCODING="utf-8")
ARMS, BUILDS, CHECKS = [], [], []
ROOTS = []


def safe(p):
    p = Path(p).resolve()
    if not any(p == r or r in p.parents for r in ROOTS):
        raise SystemExit("HARNESS STOP: write outside the mirror and result: %s" % p)
    return p


def wb(p, b):
    p = safe(p)
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_bytes(b)


def wj(p, obj):
    wb(p, (json.dumps(obj, ensure_ascii=False, indent=1) + "\n").encode("utf-8"))


class M:
    pass


def setup(a):
    m = M()
    m.root = Path(a.mirror).resolve()
    if m.root.name != "M8_fable" or m.root.parent.name != "mirror":
        raise SystemExit("HARNESS STOP: --mirror must be <...>/mirror/M8_fable")
    ROOTS.extend([m.root, Path(a.result).resolve()])
    try:
        (m.root / ".r0_harness_mirror").read_bytes()
        shutil.rmtree(safe(m.root))
    except FileNotFoundError:
        try:
            m.root.rmdir()      # only an EMPTY folder; anything else stops the run
        except FileNotFoundError:
            pass
    m.root.mkdir(parents=True)
    wb(m.root / ".r0_harness_mirror", b"made by _test_review_tooling_rom.py\n")
    src = Path(a.src).resolve()
    m.sp = m.root / "sp_durable"
    for rel, d in COPYSET:
        s = src / "sp_durable" / rel if not rel.startswith("../") else src / rel[3:]
        b = s.read_bytes()
        if sha(b) != d:
            raise SystemExit("HARNESS STOP: copy-set file %s is not at its pin" % rel)
        dst = (m.sp / rel).resolve()
        wb(dst, b)
        if sha(dst.read_bytes()) != d:
            raise SystemExit("HARNESS STOP: copy of %s drifted" % rel)
    syn = "SYNTHETIC stand-in written by the R0 harness; not the real file.\n"
    wb(m.root / "ERROR_PATTERN_LEDGER.v1.md", ("# " + syn).encode())
    wb(m.sp / "campaign/grader_models.v1.json", json.dumps({"synthetic": syn.strip()}).encode() + b"\n")
    wb(m.sp / "campaign/REVIEWER_CONTINUATION_CONTRACT.v1.md", ("# " + syn).encode())
    for s in SUITE_SYNTH:
        wb(m.sp / ("Rom/tools/%s.py" % s), ("# " + syn).encode())
    wb(m.sp / "Rom/writer_lanes/BRIEF_W1.md", ("# " + syn).encode())
    lex = []
    for kind, name in (("lemma", "lemma.tsv"), ("parsing", "parsing.tsv"), ("concordance_by_lemma", "concordance.tsv")):
        b = ("# %s fixture output (%s)\nRom.1.1\tfixture\n" % (kind, syn.strip())).encode()
        wb(m.root / "lexical_substrate/_fixture" / name, b)
        lex.append({"path": "../lexical_substrate/_fixture/" + name, "sha256": sha(b), "kind": kind,
                    "producer": "R0 harness fixture", "tier": "EXTRACTED"})
    qb = ("# BB questions (fixture)\n\nQ1. Is the device-onset rule applied alike across all nine parts? (%s)\n"
          % syn.strip()).encode()
    wb(m.sp / "Rom/review/_fixture_bb_questions.md", qb)
    m.lex, m.bbq = lex, [{"path": "Rom/review/_fixture_bb_questions.md", "sha256": sha(qb), "role": "questions"}]
    m.hr = m.sp / "Rom/review"
    tool = Path(a.tooling).resolve()
    for n in TWELVE:
        wb(m.hr / n, (tool / n).read_bytes())
    bsrc = (m.hr / "build_review_launch.py").read_text(encoding="utf-8")
    for old, new in (("LEXICAL_PINS = []\n", "LEXICAL_PINS = %r\n" % lex),
                     ("BB_QUESTIONS = []\n", "BB_QUESTIONS = %r\n" % m.bbq)):
        if bsrc.count(old) != 1:
            raise SystemExit("HARNESS STOP: the builder carries %r %d times" % (old, bsrc.count(old)))
        bsrc = bsrc.replace(old, new)
    wb(m.hr / "_fixture_pinned_build_review_launch.py", bsrc.encode("utf-8"))
    m.rec = m.sp / "Rom/rom_review_attempt_receipts.jsonl"
    m.lo = m.root / "lane_out"
    return m


def run(m, script, *args):
    p = subprocess.run([sys.executable, "-B", str(script), *[str(x) for x in args]], cwd=str(m.sp), capture_output=True,
                       text=True, encoding="utf-8", env=ENV)
    return p.returncode, (p.stdout or "") + (p.stderr or "")


def arm(name, want, rc, out, needle=""):
    ok = (rc == 0) if want == "PASS" else (rc != 0 and needle in out)
    ARMS.append({"arm": name, "want": want, "rc": rc, "result": "OK" if ok else "FAIL",
                 "evidence": out.strip().splitlines()[-1][:300] if out.strip() else ""})
    return ok


def jout(out):
    try:
        return json.loads(out[out.index("{"):])
    except ValueError:
        return {}


def build(m, lane, part=None, fixture=False, extra=(), name=None):
    tool = m.hr / ("_fixture_pinned_build_review_launch.py" if fixture else "build_review_launch.py")
    args = ["--lane", lane] + (["--part", part] if part else []) + list(extra)
    rc, out = run(m, tool, *args)
    if name:
        return rc, out
    if rc != 0:
        raise SystemExit("HARNESS STOP: build %s %s failed: %s" % (lane, part, out[-600:]))
    r = jout(out)
    r["fixture_builder"] = fixture
    BUILDS.append(r)
    return r


def now():
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def rec_sha(m):
    try:
        return sha(m.rec.read_bytes())
    except FileNotFoundError:
        return "ABSENT"


def launch(m, lane, part, r, expect=None, tool=None, launched=None):
    args = ["--lane", lane] + (["--part", part] if part else []) + [
        "--agent-id", "fixture-agent-%s-%s" % (lane, part or "BOOK"), "--brief-sha", r["brief_sha256"],
        "--message-sha", r["message_sha256"], "--expect-before", expect or rec_sha(m), "--launched-at", launched or now()]
    return run(m, tool or m.hr / "append_review_launch_row.py", *args)


def land(m, att, outputs, outcome="COMPLETED: fixture deliverable", extra=None):
    d = m.lo / att
    outs = []
    for n, b in outputs.items():
        wb(d / n, b)
        outs.append({"path": str(d / n), "sha256": sha(b)})
    row = {"schema": "m8_attempt_receipt.v1", "record_kind": "completion", "book": "Rom", "attempt_id": att,
           "amends_execution_id": att + "#e1", "outcome": outcome, "outputs": outs}
    row.update(extra or {})
    wj(d / "_landing_row.json", row)
    return run(m, m.hr / "append_review_landing_row.py", "--row-file", d / "_landing_row.json",
               "--expect-before", rec_sha(m))


def install(m, att):
    return run(m, m.hr / "install_review_output.py", "--execution", att + "#e1", "--expect-before", rec_sha(m))


def must(rc_out, what):
    rc, out = rc_out
    if rc != 0:
        raise SystemExit("HARNESS STOP: %s failed: %s" % (what, out[-600:]))
    return jout(out)


def lens_doc(att, lane, part, ids):
    return (json.dumps({"attempt_id": att, "book": "Rom", "lane": lane, "part": part, "fixture": True,
                        "findings": [{"id": i, "row_id": "%s-001" % part, "kind": "CONCERN", "tier": "wording"}
                                     for i in ids]}, ensure_ascii=False) + "\n").encode("utf-8")


def ruling(lane, part, verdict, base_sha, corr=(), orders=(), expected=None):
    return {"book": "Rom", "lane": lane, "part": part, "verdict": verdict, "fixture": True,
            "rows_file": {"path": "fixture", "sha256": base_sha}, "corrections_in_order": list(corr),
            "fixup_orders": list(orders), "expected_rows_sha256_after": expected}


def jb(obj):
    return (json.dumps(obj, ensure_ascii=False) + "\n").encode("utf-8")


def tamper_copy(m, src_name, dst_name, old, new):
    s = (m.hr / src_name).read_text(encoding="utf-8")
    if s.count(old) != 1:
        raise SystemExit("HARNESS STOP: %s carries %r %d times" % (src_name, old, s.count(old)))
    wb(m.hr / dst_name, s.replace(old, new).encode("utf-8"))
    return m.hr / dst_name


def message_wrapper(m, mode):
    w = m.root / "_harness" / ("msg_%s.py" % mode)
    patch = {"zero": "MSG.replace(S, '')", "two": "MSG.replace(S, S + ' ' + S)",
             "ow36": "MSG.replace('Hebrews and Matthew', 'Hebrews, Hebrews and Matthew')"}[mode]
    wb(w, ("import runpy, sys\nsys.path.insert(0, r'%s')\nimport build_launch\nS = %r\nMSG = build_launch.MESSAGE\n"
           "build_launch.MESSAGE = %s\nsys.argv = [r'%s', '--lane', 'L1', '--part', 'W1', '--dry-run']\n"
           "runpy.run_path(r'%s', run_name='__main__')\n"
           % (m.sp / "Rom/phase0_lanes", OPUS_SENTENCE, patch, m.hr / "build_review_launch.py",
              m.hr / "build_review_launch.py")).encode("utf-8"))
    return w


def refusal_arms_early(m):
    """Arms that need no landed review output."""
    hr = m.hr
    rc, out = build(m, "L2", "W1", extra=["--dry-run"], name=1)
    arm("L2 refused while LEXICAL_PINS is empty", "REFUSED", rc, out, "lexical layer not pinned")
    rc, out = build(m, "BB", extra=["--dry-run"], name=1)
    arm("BB refused while BB_QUESTIONS is empty", "REFUSED", rc, out, "BB questions not pinned")
    drift = tamper_copy(m, "_fixture_pinned_build_review_launch.py", "_fixture_drift_build.py", m.lex[0]["sha256"],
                        "0" * 64)
    rc, out = run(m, drift, "--lane", "L2", "--part", "W1", "--dry-run")
    arm("L2 refused when a lexical pin drifts", "REFUSED", rc, out, "lexical layer not pinned")
    drift.unlink()
    for mode, needle in (("zero", "0 times, not once"), ("two", "2 times, not once"), ("ow36", "OW-36 six-name list")):
        rc, out = run(m, message_wrapper(m, mode))
        arm("MESSAGE model-sentence/OW-36 guard: %s" % mode, "REFUSED", rc, out, needle)
    t = tamper_copy(m, "build_review_launch.py", "_fixture_lensmodel_build.py", '"PB": "fable", "PB2"', '"PB": "opus", "PB2"')
    rc, out = run(m, t, "--lane", "L1", "--part", "W1", "--dry-run")
    arm("a BOSS lane moved to Opus is refused at load", "REFUSED", rc, out, "Opus never stands in")
    t.unlink()
    tpl = (hr / "BRIEF_L1.template.md").read_text(encoding="utf-8")
    for nm, txt, needle in (("unfilled placeholder", tpl + "\n{{NOPE}}\n", "unfilled placeholder"),
                            ("E-65 other book outside verbatim", tpl + "\nSee Hebrews.\n", "(E-65)"),
                            ("blindness: another lane's deliverable", tpl + "\nlens_L2_W1.json\n", "(blindness)"),
                            ("#e1 twice", tpl + "\nx#e1\n", "exactly once")):
        p = m.root / "_harness" / ("tpl_%s.md" % nm.split()[0].replace(":", ""))
        wb(p, txt.encode("utf-8"))
        rc, out = build(m, "L1", "W1", extra=["--dry-run", "--template", p], name=1)
        arm("builder refuses: " + nm, "REFUSED", rc, out, needle)
    rc, out = build(m, "L1", "W1", extra=["--template", m.root / "_harness/tpl_unfilled.md"], name=1)
    arm("--template without --dry-run refused", "REFUSED", rc, out, "--template is for --dry-run only")
    # a rows file off its writer landing digest
    w7 = m.sp / "Rom/writer/W7_rows.jsonl"
    keep = w7.read_bytes()
    wb(w7, keep + b"\n")
    rc, out = build(m, "L1", "W7", extra=["--dry-run"], name=1)
    arm("rows not at the writer landing digest refused", "REFUSED", rc, out, "landing rows of rom_writer_W7_a1")
    rc, out = build(m, "L1", "W6", extra=["--dry-run"], name=1)
    arm("a neighbour (W7) off its landing digest refused for W6", "REFUSED", rc, out, "landing rows of rom_writer_W7_a1")
    wb(w7, keep)
    # a neighbour row that misses the part's edge: the plan moves W3's end off its last row
    pl = m.sp / "Rom/strategy_plan_Rom.json"
    keep = pl.read_bytes()
    plan = json.loads(keep.decode("utf-8"))
    w3 = [x for x in plan["parts"] if x["id"] == "W3"][0]
    w3["end"] = "6:13"
    wb(pl, json.dumps(plan, ensure_ascii=False).encode("utf-8"))
    rc, out = build(m, "L1", "W4", extra=["--dry-run"], name=1)
    arm("a neighbour row that does not touch the edge refused", "REFUSED", rc, out, "does not touch W4's edge")
    wb(pl, keep)
    # a missing pin (real build)
    cr = m.sp / "Rom/tools/check_register.py"
    keep = cr.read_bytes()
    cr.unlink()
    rc, out = build(m, "L1", "W5", name=1)
    arm("a missing pin refused on a real build", "REFUSED", rc, out, "pinned inputs missing")
    wb(cr, keep)
    # the pin guard: a fixture in-flight execution whose brief pins the brief this build would write
    fb = m.sp / "Rom/_fixture_inflight_brief.md"
    fr = m.sp / "Rom/_fixture_inflight_attempt_receipts.jsonl"
    wb(fb, b"| input | sha256 |\n|---|---|\n| `SP\\Rom\\review\\BRIEF_L1_W6.md` | `" + b"0" * 64 + b"` |\n")
    wb(fr, jb({"schema": "m8_attempt_receipt.v1", "record_kind": "launch", "attempt_id": "fixture_inflight_a1",
               "execution_id": "fixture_inflight_a1#e1", "brief": "sp_durable/Rom/_fixture_inflight_brief.md",
               "outcome": "RUNNING"}))
    rc, out = build(m, "L1", "W6", name=1)
    arm("pin guard PINNED refuses the build", "REFUSED", rc, out, "pin guard is not CLEAR")
    fr.unlink()
    fb.unlink()
    # lane preconditions before anything is installed
    for lane, needle in (("PB", "is not installed"), ("FIXUP", "is not installed"), ("PB2", "is not installed"),
                         ("RC", "pinned input missing")):
        rc, out = build(m, lane, "W2", extra=["--dry-run"], name=1)
        arm("%s precondition refused on W2 with nothing installed" % lane, "REFUSED", rc, out, needle)
    rc, out = build(m, "FIXUP", "W1", extra=["--dry-run", "--execution", "2"], name=1)
    arm("second FIXUP refused (--execution 2)", "REFUSED", rc, out, "OW-40 allows one FIXUP")
    rc, out = build(m, "BB", fixture=True, extra=["--dry-run"], name=1)
    arm("BB refused before every part is ruled", "REFUSED", rc, out, "is not installed")


def chain_w1(m):
    hr = m.hr
    lb = (m.sp / "Rom/writer/W1_rows.jsonl").read_bytes()
    # L1 W1: real build, then write_once, relaunch and recorder arms
    r = build(m, "L1", "W1")
    br = hr / r["brief"]
    keep = br.read_bytes()
    wb(br, keep + b"x")
    rc, out = build(m, "L1", "W1", name=1)
    arm("write_once: an existing brief that differs refused", "REFUSED", rc, out, "exists and differs")
    wb(br, keep)
    rc, out = launch(m, "L1", "W1", r, expect="0" * 64)
    arm("launch recorder: stale --expect-before refused", "REFUSED", rc, out, "not --expect-before")
    rc, out = launch(m, "L1", "W1", r, launched="2020-01-01T00:00:00Z")
    arm("launch recorder: unmeasured --launched-at refused", "REFUSED", rc, out, "is not a measured time")
    t = tamper_copy(m, "append_review_launch_row.py", "_fixture_tamper_launch_row.py",
                    'ATTEMPT_FMT = "rom_review_%s_%s_a1"', 'ATTEMPT_FMT = "rom_review_%s_%s_a2"')
    rc, out = launch(m, "L1", "W1", r, tool=t)
    arm("launch recorder: E-92 table drift refused at load", "REFUSED", rc, out, "(E-92)")
    t.unlink()
    arm("launch recorder: first row creates the receipts (ABSENT)", "PASS", *launch(m, "L1", "W1", r, expect="ABSENT"))
    rc, out = launch(m, "L1", "W1", r)
    arm("launch recorder: a second launch row for one execution refused", "REFUSED", rc, out, "already has a launch row")
    rc, out = build(m, "L1", "W1", extra=["--dry-run", "--execution", "2"], name=1)
    arm("relaunch without a landing row refused", "REFUSED", rc, out, "needs exactly one landing row")
    att = "rom_review_l1_w1_a1"
    rc, out = land(m, "rom_review_l3_w1_a1", {"lens_L1_W1.json": b"{}\n"})
    arm("landing recorder: an attempt id the builder never builds refused", "REFUSED", rc, out, "not one build_review")
    rc, out = land(m, att, {"lens_L1_W1.json": b"{}\n"}, extra={"outputs": {"lens_L1_W1.json": "0" * 64}})
    arm("landing recorder: dict outputs refused", "REFUSED", rc, out, "outputs must be a list")
    doc = lens_doc(att, "L1", "W1", ["L1-W1-001"])
    arm("landing recorder: pass", "PASS", *land(m, att, {"lens_L1_W1.json": doc}))
    rc, out = land(m, att, {"lens_L1_W1.json": doc})
    arm("landing recorder: a second landing row refused", "REFUSED", rc, out, "already has a landing row")
    rc, out = build(m, "L1", "W1", extra=["--dry-run", "--execution", "2"], name=1)
    arm("relaunch after a non-stop landing refused", "REFUSED", rc, out, "needs exactly one landing row")
    lo = m.lo / att / "lens_L1_W1.json"
    wb(lo, doc + b" ")
    rc, out = install(m, att)
    arm("install: a scratch output off its digest refused", "REFUSED", rc, out, "not at the completion row's digest")
    wb(lo, doc)
    arm("install: pass", "PASS", *install(m, att))
    rc, out = build(m, "PB", "W1", extra=["--dry-run"], name=1)
    arm("PB refused with L1 installed and L2 not", "REFUSED", rc, out, "lens_L2_W1.json is not installed")
    # L2 W1 on the fixture-pinned builder
    lane_chain(m, "L2", "W1", lens_doc("rom_review_l2_w1_a1", "L2", "W1", []), fixture=True)
    # PB W1: FIXUP
    rpb = build(m, "PB", "W1")
    must(launch(m, "PB", "W1", rpb), "launch PB W1")
    order = {"id": "FX-W1-01", "row_id": "W1-001", "fields": ["boundary_rationale"], "order": "fixture order",
             "exact_spans": [], "fact": "fixture", "verse": "1:1", "from_findings": ["L1-W1-001"]}
    pbr = ruling("PB", "W1", "FIXUP", sha(lb), orders=[order])
    must(land(m, "rom_review_pb_w1_a1", {"ruling_PB_W1.json": jb(pbr)}), "land PB W1")
    must(install(m, "rom_review_pb_w1_a1"), "install PB W1")
    rc, out = run(m, hr / "apply_part_ruling.py", "--part", "W1", "--ruling", hr / "landed/ruling_PB_W1.json")
    arm("applier: a FIXUP verdict refused", "REFUSED", rc, out, "never here (OW-40)")
    # FIXUP W1
    rfx = build(m, "FIXUP", "W1")
    must(launch(m, "FIXUP", "W1", rfx), "launch FIXUP W1")
    rc, out = build(m, "FIXUP", "W1", extra=["--dry-run"], name=1)
    arm("second FIXUP refused (a receipt row exists)", "REFUSED", rc, out, "already has a receipt row")
    rc, out = build(m, "PB2", "W1", extra=["--dry-run"], name=1)
    arm("PB2 refused before the FIXUP rows are installed", "REFUSED", rc, out, "is not installed")
    ch = {"attempt_id": "rom_review_fixup_w1_a1", "book": "Rom", "part": "W1", "fixture": True, "changes": [],
          "blocked": [{"order": "FX-W1-01", "why": "fixture: rows returned unchanged"}]}
    must(land(m, "rom_review_fixup_w1_a1", {"fixup_W1_rows.jsonl": lb, "fixup_W1_changes.json": jb(ch)}), "land FIXUP")
    must(install(m, "rom_review_fixup_w1_a1"), "install FIXUP W1")
    # PB2 W1: ACCEPT_WITH_CORRECTIONS, digest from the applier's --digest-only, then applied for real
    rpb2 = build(m, "PB2", "W1")
    must(launch(m, "PB2", "W1", rpb2), "launch PB2 W1")
    fx = (m.sp / "Rom/review/landed/W1_rows_fx1.jsonl").read_bytes()
    draft = m.lo / "pb2_draft.json"
    for nm, corr, needle in (("0 matches", {"row_id": "W1-001", "field": "confidence", "old": "nope", "new": "medium"},
                              "matches 0 times"),
                             ("2+ matches", {"row_id": "W1-001", "field": "boundary_rationale", "old": " ", "new": "  "},
                              "not 1"),
                             ("a span correction", {"row_id": "W1-001", "field": "span", "old": "x", "new": "y"},
                              "never moves a seam"),
                             ("an unknown row", {"row_id": "W1-999", "field": "confidence", "old": "high",
                                                 "new": "medium"}, "matches 0 rows")):
        wj(draft, ruling("PB2", "W1", "ACCEPT_WITH_CORRECTIONS", sha(fx), corr=[corr]))
        rc, out = run(m, hr / "apply_part_ruling.py", "--part", "W1", "--ruling", draft, "--digest-only")
        arm("applier: %s refused" % nm, "REFUSED", rc, out, needle)
    good = {"row_id": "W1-001", "field": "confidence", "old": "high", "new": "medium"}
    wj(draft, ruling("PB2", "W1", "ACCEPT_WITH_CORRECTIONS", "0" * 64, corr=[good]))
    rc, out = run(m, hr / "apply_part_ruling.py", "--part", "W1", "--ruling", draft, "--digest-only")
    arm("applier: a ruling on other rows refused", "REFUSED", rc, out, "rows_file.sha256 is not the digest")
    wj(draft, ruling("PB2", "W1", "ACCEPT_WITH_CORRECTIONS", sha(fx), corr=[good]))
    d = must(run(m, hr / "apply_part_ruling.py", "--part", "W1", "--ruling", draft, "--digest-only"), "digest-only")
    wj(draft, ruling("PB2", "W1", "ACCEPT_WITH_CORRECTIONS", sha(fx), corr=[good], expected="0" * 64))
    rc, out = run(m, hr / "apply_part_ruling.py", "--part", "W1", "--ruling", draft)
    arm("applier: a result off expected_rows_sha256_after refused", "REFUSED", rc, out, "not expected_rows_sha256_after")
    final = ruling("PB2", "W1", "ACCEPT_WITH_CORRECTIONS", sha(fx), corr=[good], expected=d["result_sha256"])
    wj(draft, final)
    rc, out = run(m, hr / "apply_part_ruling.py", "--part", "W1", "--ruling", draft)
    arm("applier: a ruling that is not the installed copy refused", "REFUSED", rc, out, "must be the installed")
    must(land(m, "rom_review_pb2_w1_a1", {"ruling_PB2_W1.json": jb(final)}), "land PB2 W1")
    must(install(m, "rom_review_pb2_w1_a1"), "install PB2 W1")
    rc, out = run(m, hr / "apply_part_ruling.py", "--part", "W1", "--ruling", hr / "landed/ruling_PB2_W1.json")
    arm("applier: ACCEPT_WITH_CORRECTIONS on the real W1 rows, validator GREEN, accepted written", "PASS", rc, out)
    CHECKS.append({"applier_W1": jout(out)})
    rc, out = run(m, hr / "apply_part_ruling.py", "--part", "W1", "--ruling", hr / "landed/ruling_PB2_W1.json")
    arm("applier: a re-run with the same bytes is a no-op", "PASS", rc, out)
    # RC W1: an orchestrator byte fix on the accepted rows (fixture), built and checked; not launched
    acc = (m.sp / "Rom/review/accepted/W1_rows.jsonl").read_bytes()
    fixed = acc.replace(b'"confidence": "medium"', b'"confidence": "low"', 1)
    wb(m.sp / "Rom/review/byte_fix/W1_rows_fixed.jsonl", fixed)
    wj(m.sp / "Rom/review/byte_fix/W1_fix.json", {"part": "W1", "fixture": True, "changes": [
        {"row_id": "W1-001", "field": "confidence", "old": "medium", "new": "low", "fact": "fixture"}]})
    build(m, "RC", "W1")


def lane_chain(m, lane, part, doc, fixture=False):
    r = build(m, lane, part, fixture=fixture)
    must(launch(m, lane, part, r), "launch %s %s" % (lane, part))
    att = "rom_review_%s_%s_a1" % (lane.lower(), part.lower())
    must(land(m, att, {"%s_%s_%s.json" % ("lens" if lane in ("L1", "L2") else "ruling", lane, part): doc}),
         "land %s %s" % (lane, part))
    must(install(m, att), "install %s %s" % (lane, part))
    return r


def chain_rest(m):
    for p in PARTS[1:]:
        lb = (m.sp / ("Rom/writer/%s_rows.jsonl" % p)).read_bytes()
        lane_chain(m, "L1", p, lens_doc("rom_review_l1_%s_a1" % p.lower(), "L1", p, []))
        lane_chain(m, "L2", p, lens_doc("rom_review_l2_%s_a1" % p.lower(), "L2", p, []), fixture=True)
        lane_chain(m, "PB", p, jb(ruling("PB", p, "ACCEPT", sha(lb), expected=sha(lb))))
        must(run(m, m.hr / "apply_part_ruling.py", "--part", p, "--ruling", m.hr / ("landed/ruling_PB_%s.json" % p)),
             "apply PB %s" % p)
    rb = build(m, "BB", fixture=True)
    must(launch(m, "BB", None, rb), "launch BB")


def message_static_chunks(m):
    code = ("import sys, json; sys.path.insert(0, r'%s'); import build_launch; print(json.dumps(build_launch.MESSAGE))"
            % (m.sp / "Rom/phase0_lanes"))
    p = subprocess.run([sys.executable, "-B", "-c", code], cwd=str(m.sp), capture_output=True, text=True,
                       encoding="utf-8", env=ENV)
    msg = json.loads(p.stdout.strip().splitlines()[-1])
    return [lit for lit, _, _, _ in string.Formatter().parse(msg) if lit]


def final_checks(m):
    chunks = message_static_chunks(m)
    seen = set()
    for b in BUILDS:
        if not b.get("brief") or b["scope"] not in ("W1", "BOOK") or b["lane"] in seen:
            continue
        seen.add(b["lane"])
        br, ms = m.hr / b["brief"], m.hr / b["message"]
        rc1, o1 = run(m, m.sp / "campaign/_launch_message_check.py", "--book", "Rom", "--message", ms)
        rc2, o2 = run(m, m.sp / "campaign/_brief_pin_check.py", "--brief", br)
        text = ms.read_text(encoding="utf-8")
        fable = b["model"] == "claude-fable-5-2"
        n_opus = text.count(OPUS_SENTENCE)
        back = text
        if fable:
            i = text.index("This lane runs on claude-fable-5-2 as the BOSS")
            j = text.index("(OW-25).", i) + len("(OW-25).")
            back = text[:i] + OPUS_SENTENCE + text[j:]
        pos, order_ok = 0, True
        for c in chunks:
            k = back.find(c, pos)
            if k < 0:
                order_ok = False
                break
            pos = k + len(c)
        row = {"lane": b["lane"], "scope": b["scope"], "brief": b["brief"], "message": b["message"],
               "model": b["model"], "launch_message_check": jout(o1).get("verdict"), "gaps": jout(o1).get("gaps"),
               "brief_pin_check": jout(o2).get("verdict"), "pins": jout(o2).get("pins"),
               "opus_sentence_count": n_opus, "message_equals_MESSAGE_but_the_model_sentence": order_ok,
               "seam_rows_carried": [x["edge"] for x in b.get("seam_rows_carried") or []]}
        CHECKS.append(row)
        ok = (row["launch_message_check"] == "MATCH" and row["brief_pin_check"] == "MATCH" and order_ok
              and n_opus == (0 if fable else 1))
        arm("lane %s on %s: message MATCH, pin check MATCH, MESSAGE intact but the model sentence" % (b["lane"],
            b["scope"]), "PASS", 0 if ok else 1, json.dumps(row)[:280])


def main():
    ap = argparse.ArgumentParser()
    for k in ("--src", "--mirror", "--tooling", "--result"):
        ap.add_argument(k, required=True)
    a = ap.parse_args()
    t0 = time.time()
    m = setup(a)
    refusal_arms_early(m)
    chain_w1(m)
    chain_rest(m)
    final_checks(m)
    res = {"harness": "_test_review_tooling_rom.py", "mirror": str(m.root), "seconds": round(time.time() - t0, 1),
           "arms": ARMS, "arms_ok": sum(x["result"] == "OK" for x in ARMS), "arms_total": len(ARMS),
           "builds": [{k: b.get(k) for k in ("lane", "scope", "model", "model_line", "brief", "brief_sha256",
                                             "message", "message_sha256", "brief_pin_check", "launch_message_check",
                                             "pins", "fixture_builder")} for b in BUILDS],
           "checks": CHECKS, "receipts_sha256": rec_sha(m),
           "receipt_rows": len(m.rec.read_bytes().decode("utf-8").splitlines()),
           "synthetic": ["M8 ledger", "grader_models.v1.json", "REVIEWER_CONTINUATION_CONTRACT.v1.md",
                         "suite members " + ", ".join(SUITE_SYNTH), "Rom/writer_lanes/BRIEF_W1.md",
                         "three lexical outputs", "BB questions file", "every lane deliverable and ruling",
                         "the W1 byte fix and its record"]}
    wj(Path(a.result), res)
    print(json.dumps({"arms_ok": res["arms_ok"], "arms_total": res["arms_total"], "seconds": res["seconds"],
                      "fails": [x["arm"] for x in ARMS if x["result"] != "OK"]}))
    return 0 if res["arms_ok"] == res["arms_total"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
