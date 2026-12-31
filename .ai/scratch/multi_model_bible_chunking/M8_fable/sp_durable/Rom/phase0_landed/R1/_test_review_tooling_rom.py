#!/usr/bin/env python3
"""Must-fail and must-pass harness for the Romans review-round tooling, run in a mirror only.

R1 (2026-12-09, attempt rom_review_tooling_r1_a1, claude-opus-5-5, grader_fallback (OW-25)) changed: the tooling set is
fifteen files (TOOLING: the twelve of R0 plus BRIEF_TB.template.md, BRIEF_PBB.template.md and make_lexical_extract.py);
COPYSET adds the owner's second answer file (Rom/owner_inputs/owner_answers_2026-12-09b.md); the build_launch.py pin is
unchanged at b3a03246..., the digest of the R1 brief's pinned copy. The fixture lexical outputs are JSON lines with the
`ref` and `witness` keys, and each fixture LEXICAL_PINS entry carries a witness; the fixture-pinned builder also fills
TB_QUESTIONS. PB and PB2 are built on the fixture-pinned builder, because R1 makes them pin the LEXICAL_PINS each part's
L2 was launched with. New arms (r1_early_arms, chain_w1, tb_chain, pbb_chain, chain_rest, final_checks):
  - (a) a LEXICAL_PINS entry with no witness, or a witness other than rp, sbl or both, is refused;
  - (b) PB (and PBB) refused when LEXICAL_PINS has changed since the part's L2 was launched;
  - (c) a BB questions file of whitespace only and a TB questions file of 0 bytes are refused;
  - (d) the E-65 check is case-insensitive ("hebrews", "REVELATION", "Mark" refused; the lowercase word "mark" in every
    template passes, which every build proves);
  - (e) install_review_output.py --dry-run with landed/ absent guards the nearest existing folder and passes, creating
    nothing; with a fixture in-flight lane pinning a file under that folder it is refused (fail closed);
  - (f) the E-65 check names Samuel and Ecclesiastes;
  - TB: refused with TB_QUESTIONS empty, with --part, before all nine L1 are installed; dry and real builds;
  - PBB: refused with a part for --part, before its lenses and the TB ruling are installed, on a part ruled by PB, and
    PB refused on a part PBB ruled or covers in flight; PB's install refused on a part PBB ruled; dry and real builds of
    A and B; PBB B launched, landed with four rulings, installed by ONE receipt append, and applied by the unchanged
    apply_part_ruling.py;
  - make_lexical_extract.py run twice on the same inputs gives the same bytes; it refuses a product row without the
    witness key and an --out file that exists with other bytes;
  - forbidden-superset: every name R0's forbidden() forbade for L1, L2, PB, PB2, FIXUP, RC and BB is still forbidden;
  - the launch recorder refuses PBB with a part, and a Fable message that does not cite the second answer file;
  - the E-62 message check and the brief pin check on TB, PBB A and PBB B, as on every other lane.
Every R0 arm is kept with its name and its needle.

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
    the lexical outputs and the BB and TB questions files (fixture pins), and every lane deliverable (fixtures shaped to
    the deliverable contracts);
  - the tooling files are copied from --tooling into <mirror>/sp_durable/Rom/review/;
  - L2, PB, PB2, BB, TB and PBB are built by <mirror>/sp_durable/Rom/review/_fixture_pinned_build_review_launch.py, a
    copy of the builder whose LEXICAL_PINS, BB_QUESTIONS and TB_QUESTIONS lines are replaced (count-asserted, once
    each) by fixture pins. The installed builder keeps all three lists empty and is proved to refuse L2, BB and TB.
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
    ('Rom/owner_inputs/owner_answers_2026-12-09b.md', 'b64827b4ee56fcb8adf7131cc00efab89afbe7ac9c84f57ce2530ca44f1584c2'),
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
    ('Rom/phase0_lanes/build_launch.py', 'b3a03246cb6bba0428b3d3d0e9123c361232e057a6097bb66cd50c86a64e9db9'),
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
TOOLING = ["build_review_launch.py", "append_review_launch_row.py", "append_review_landing_row.py", "apply_part_ruling.py",
           "install_review_output.py", "_test_review_tooling_rom.py", "BRIEF_L1.template.md", "BRIEF_L2.template.md",
           "BRIEF_PB.template.md", "BRIEF_FIXUP.template.md", "BRIEF_RC.template.md", "BRIEF_BB.template.md",
           "BRIEF_TB.template.md", "BRIEF_PBB.template.md", "make_lexical_extract.py"]
TWELVE = TOOLING          # R0's name, kept for any reader of this file
SUITE_SYNTH = ["check_web_quotes", "check_refs_mirror", "check_marks", "check_universals", "cap_sweep", "check_register",
               "check_role_tokens", "check_placeholders"]
PARTS = ["W%d" % i for i in range(1, 10)]
BATCHES = {"A": ["W1", "W2", "W3", "W4", "W5"], "B": ["W6", "W7", "W8", "W9"]}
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


def lex_product(m, name, kind, witness, plan, tag, drop_witness=False, other_book=False):
    """A fixture lexical output (R1): JSON lines with `ref` and `witness`, one row at each part's first verse."""
    rows = []
    for p in plan["parts"]:
        c, v = p["start"].split(":")
        r = {"ref": "Rom.%s.%s" % (c, v), "witness": witness, "kind": kind, "value": "fixture-%s" % tag}
        if drop_witness:
            del r["witness"]
        rows.append(r)
    if other_book:
        rows.append({"ref": "1Co.1.1", "witness": witness, "kind": kind, "value": "fixture-outside-the-book"})
    b = "".join(json.dumps(r, ensure_ascii=False, sort_keys=True) + "\n" for r in rows).encode("utf-8")
    wb(m.root / "lexical_substrate/_fixture" / name, b)
    return b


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
    m.plan = json.loads((m.sp / "Rom/strategy_plan_Rom.json").read_text(encoding="utf-8"))
    lex = []
    for kind, name, wit in (("lemma", "lemma.jsonl", "rp"), ("parsing", "parsing.jsonl", "both"),
                            ("concordance_by_lemma", "concordance.jsonl", "sbl")):
        b = lex_product(m, name, kind, wit, m.plan, "a", other_book=(kind == "concordance_by_lemma"))
        lex.append({"path": "../lexical_substrate/_fixture/" + name, "sha256": sha(b), "kind": kind,
                    "producer": "R1 harness fixture", "tier": "EXTRACTED", "witness": wit})
    b2 = lex_product(m, "lemma_changed.jsonl", "lemma", "rp", m.plan, "changed")
    m.lex_changed = [dict(lex[0], path="../lexical_substrate/_fixture/lemma_changed.jsonl", sha256=sha(b2))] + lex[1:]
    b3 = lex_product(m, "lemma_nowitness.jsonl", "lemma", "rp", m.plan, "bad", drop_witness=True)
    m.lex_bad = [dict(lex[0], path="../lexical_substrate/_fixture/lemma_nowitness.jsonl", sha256=sha(b3))] + lex[1:]
    qb = ("# BB questions (fixture)\n\nQ1. Is the device-onset rule applied alike across all nine parts? (%s)\n"
          % syn.strip()).encode()
    wb(m.sp / "Rom/review/_fixture_bb_questions.md", qb)
    tq = ("# TB questions (fixture)\n\nC1. A class question that recurs across parts (fixture).\n"
          "T1. Tooling item 1: does the Fable boss line placement stand? (%s)\n" % syn.strip()).encode()
    wb(m.sp / "Rom/review/_fixture_tb_questions.md", tq)
    wb(m.sp / "Rom/review/_fixture_blank_questions.md", b" \n\t\n")
    wb(m.sp / "Rom/review/_fixture_empty_questions.md", b"")
    m.lex, m.bbq = lex, [{"path": "Rom/review/_fixture_bb_questions.md", "sha256": sha(qb), "role": "questions"}]
    m.tbq = [{"path": "Rom/review/_fixture_tb_questions.md", "sha256": sha(tq), "role": "questions"}]
    m.hr = m.sp / "Rom/review"
    tool = Path(a.tooling).resolve()
    for n in TOOLING:
        wb(m.hr / n, (tool / n).read_bytes())
    m.bsrc = (m.hr / "build_review_launch.py").read_text(encoding="utf-8")
    fixture_builder(m, "_fixture_pinned_build_review_launch.py", lex, m.bbq, m.tbq)
    m.rec = m.sp / "Rom/rom_review_attempt_receipts.jsonl"
    m.lo = m.root / "lane_out"
    return m


def fixture_builder(m, name, lex, bbq, tbq):
    """A copy of the builder whose three pin slots are replaced, count-asserted, by the given fixture pins."""
    bsrc = m.bsrc
    for old, new in (("LEXICAL_PINS = []\n", "LEXICAL_PINS = %r\n" % lex),
                     ("BB_QUESTIONS = []\n", "BB_QUESTIONS = %r\n" % bbq),
                     ("TB_QUESTIONS = []\n", "TB_QUESTIONS = %r\n" % tbq)):
        if bsrc.count(old) != 1:
            raise SystemExit("HARNESS STOP: the builder carries %r %d times" % (old, bsrc.count(old)))
        bsrc = bsrc.replace(old, new)
    wb(m.hr / name, bsrc.encode("utf-8"))
    return m.hr / name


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


def build(m, lane, part=None, fixture=False, extra=(), name=None, tool=None):
    tool = tool or m.hr / ("_fixture_pinned_build_review_launch.py" if fixture else "build_review_launch.py")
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


def install(m, att, dry=False):
    return run(m, m.hr / "install_review_output.py", "--execution", att + "#e1", "--expect-before", rec_sha(m),
               *(["--dry-run"] if dry else []))


def must(rc_out, what):
    rc, out = rc_out
    if rc != 0:
        raise SystemExit("HARNESS STOP: %s failed: %s" % (what, out[-600:]))
    return jout(out)


def lens_doc(att, lane, part, ids):
    return (json.dumps({"attempt_id": att, "book": "Rom", "lane": lane, "part": part, "fixture": True,
                        "findings": [{"id": i, "row_id": "%s-001" % part, "kind": "CONCERN", "tier": "wording"}
                                     for i in ids]}, ensure_ascii=False) + "\n").encode("utf-8")


def ruling(lane, part, verdict, base_sha, corr=(), orders=(), expected=None, att=None):
    r = {"book": "Rom", "lane": lane, "part": part, "verdict": verdict, "fixture": True,
         "rows_file": {"path": "fixture", "sha256": base_sha}, "corrections_in_order": list(corr),
         "fixup_orders": list(orders), "expected_rows_sha256_after": expected}
    if att:
        r["attempt_id"] = att
    return r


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


def dir_absent(p):
    """True when the exact path p is not there (os.stat on the one path; no listing)."""
    try:
        os.stat(p)
        return False
    except FileNotFoundError:
        return True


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
    t = tamper_copy(m, "build_review_launch.py", "_fixture_lensfable_build.py", 'LENS_MODEL = {"L1": "opus"', 'LENS_MODEL = {"L1": "fable"')
    rc, out = run(m, t, "--lane", "L1", "--part", "W1", "--dry-run")
    arm("a lens moved to Fable is refused at load", "REFUSED", rc, out, "no model line for L1 on fable as check")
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


def forbidden_superset(m):
    """R1: every name R0's forbidden() forbade for an R0 lane is still forbidden by the R1 builder. R0's function is
    restated below from the R0 builder (sha256 1253e7eb...), over R0's seven lanes, so the oracle does not depend on
    which builder --src carries."""
    w = m.root / "_harness" / "forbidden_superset.py"
    wb(w, ("import sys, json\nsys.path.insert(0, r'%s')\nimport build_review_launch as B\n"
           "R0 = ['L1', 'L2', 'PB', 'PB2', 'FIXUP', 'RC', 'BB']\n"
           "def r0(lane, scope, cyc):\n"
           "    allow = {(lane, scope)}\n"
           "    if lane in ('PB', 'PB2'): allow |= {('L1', scope), ('L2', scope)}\n"
           "    if lane == 'PB2': allow |= {('PB', scope), ('FIXUP', scope), ('FIXUP_CHANGES', scope)}\n"
           "    if lane == 'FIXUP': allow |= {('PB', scope), ('FIXUP_CHANGES', scope)}\n"
           "    if lane == 'BB': allow |= {(ln, p) for ln in ('PB', 'PB2', 'RC') for p in B.PARTS}\n"
           "    names = []\n"
           "    for ln in R0 + ['FIXUP_CHANGES']:\n"
           "        for q in B.PARTS + B.BOOK_SCOPES:\n"
           "            if (ln, q) in allow: continue\n"
           "            names += [B.sub(B.DELIVERABLE[ln], q), B.INSTALL_TO[ln].replace('%%s', q).rsplit('/', 1)[1]]\n"
           "            if ln != 'FIXUP_CHANGES': names += [B.ATTEMPT_FMT %% (ln.lower(), q.lower()), 'lane_%%s_%%s' %% (ln, q)]\n"
           "    names += ['launch_message_', B.REC.name, B.WREC.name]\n"
           "    if not cyc: names += ['CYCLE_STATE']\n"
           "    if lane not in ('RC', 'BB'): names += ['byte_fix', 'review\\\\accepted', 'review/accepted']\n"
           "    return set(names)\n"
           "miss, n = {}, 0\n"
           "for lane in R0:\n"
           "    for scope in (B.BOOK_SCOPES if lane == 'BB' else B.PARTS):\n"
           "        for cyc in (False, True):\n"
           "            n += 1\n"
           "            d = r0(lane, scope, cyc) - set(B.forbidden(lane, scope, cyc))\n"
           "            if d: miss['%%s %%s %%s' %% (lane, scope, cyc)] = sorted(d)\n"
           "extra = {k: len(set(B.forbidden(*k.split())) ) for k in ['TB BOOK', 'PBB A', 'PBB B']}\n"
           "print(json.dumps({'checked': n, 'missing': miss, 'new_lane_forbidden_counts': extra}))\n"
           "sys.exit(1 if miss else 0)\n" % m.hr).encode("utf-8"))
    rc, out = run(m, w)
    CHECKS.append({"forbidden_superset": jout(out)})
    arm("forbidden-superset: every R0 forbidden name of L1, L2, PB, PB2, FIXUP, RC and BB is still forbidden", "PASS",
        rc, out)


def r1_early_arms(m):
    """R1 arms that need no landed review output."""
    hr = m.hr
    # (a) the witness of every LEXICAL_PINS entry
    for nm, old, new in (("missing", ", 'witness': 'rp'", ""), ("other", "'witness': 'rp'", "'witness': 'xx'")):
        t = tamper_copy(m, "_fixture_pinned_build_review_launch.py", "_fixture_witness_build.py", old, new)
        rc, out = run(m, t, "--lane", "L2", "--part", "W1", "--dry-run")
        arm("(a) a LEXICAL_PINS entry with a %s witness refused" % nm, "REFUSED", rc, out, "has witness")
        t.unlink()
    # (c) blank questions files
    t = fixture_builder(m, "_fixture_blank_build.py", m.lex,
                        [{"path": "Rom/review/_fixture_blank_questions.md", "sha256": sha(b" \n\t\n"), "role": "questions"}],
                        [{"path": "Rom/review/_fixture_empty_questions.md", "sha256": sha(b""), "role": "questions"}])
    rc, out = run(m, t, "--lane", "BB", "--dry-run")
    arm("(c) a BB questions file of whitespace only refused", "REFUSED", rc, out, "empty or whitespace only")
    rc, out = run(m, t, "--lane", "TB", "--dry-run")
    arm("(c) a TB questions file of 0 bytes refused", "REFUSED", rc, out, "empty or whitespace only")
    t.unlink()
    # (d) case-insensitive E-65, and (f) the books Romans quotes
    tpl = (hr / "BRIEF_L1.template.md").read_text(encoding="utf-8")
    for nm, txt in (("(d) lower-case other book", "\nsee hebrews.\n"), ("(d) upper-case other book", "\nSEE REVELATION.\n"),
                    ("(d) capitalised Mark", "\nMark 1:1\n"), ("(f) Samuel", "\nas 2 Samuel 22:50 has it\n"),
                    ("(f) Ecclesiastes", "\nEcclesiastes 7:20\n"), ("(f) an abbreviation", "\nDeut 32:43\n")):
        p = m.root / "_harness" / ("tpl_r1_%d.md" % len(ARMS))
        wb(p, (tpl + txt).encode("utf-8"))
        rc, out = build(m, "L1", "W1", extra=["--dry-run", "--template", p], name=1)
        arm("builder refuses: %s outside verbatim (E-65)" % nm, "REFUSED", rc, out, "(E-65)")
    # TB
    rc, out = build(m, "TB", extra=["--dry-run"], name=1)
    arm("TB refused while TB_QUESTIONS is empty", "REFUSED", rc, out, "TB questions not pinned")
    rc, out = build(m, "TB", "W1", fixture=True, extra=["--dry-run"], name=1)
    arm("TB refused with --part", "REFUSED", rc, out, "takes no --part")
    rc, out = build(m, "TB", fixture=True, extra=["--dry-run"], name=1)
    arm("TB refused before all nine L1 are installed", "REFUSED", rc, out, "lens_L1_W1.json is not installed")
    # PBB
    rc, out = build(m, "PBB", "W1", fixture=True, extra=["--dry-run"], name=1)
    arm("PBB refused with a part for --part", "REFUSED", rc, out, "PBB takes --part")
    rc, out = build(m, "PBB", "A", fixture=True, extra=["--dry-run"], name=1)
    arm("PBB refused before its lenses are installed", "REFUSED", rc, out, "lens_L1_W1.json is not installed")
    # make_lexical_extract.py: two runs, the same bytes; and its refusals
    mk = hr / "make_lexical_extract.py"
    fx = hr / "_fixture_pinned_build_review_launch.py"
    outs = {}
    for scope in ("A", "W1"):
        for k in (1, 2):
            o = m.root / "_harness" / ("lex_%s_run%d.jsonl" % (scope, k))
            rc, out = run(m, mk, "--part", scope, "--out", o, "--builder", fx)
            outs[(scope, k)] = (rc, o.read_bytes() if rc == 0 else b"", out)
        same = outs[(scope, 1)][0] == 0 and outs[(scope, 2)][0] == 0 and outs[(scope, 1)][1] == outs[(scope, 2)][1]
        CHECKS.append({"extract_twice": scope, "sha256": [sha(outs[(scope, k)][1]) for k in (1, 2)],
                       "rows": jout(outs[(scope, 1)][2]).get("rows_kept"),
                       "other_book_rows_skipped": jout(outs[(scope, 1)][2]).get("rows_other_book")})
        arm("make_lexical_extract.py on %s twice gives the same bytes" % scope, "PASS", 0 if same else 1,
            json.dumps(CHECKS[-1]))
    wb(m.root / "_harness" / "lex_A_run1.jsonl", outs[("A", 1)][1] + b"x")
    rc, out = run(m, mk, "--part", "A", "--out", m.root / "_harness" / "lex_A_run1.jsonl", "--builder", fx)
    arm("make_lexical_extract.py refuses an --out that exists with other bytes", "REFUSED", rc, out, "create-only")
    bad = fixture_builder(m, "_fixture_badlex_build.py", m.lex_bad, m.bbq, m.tbq)
    rc, out = run(m, mk, "--part", "A", "--out", m.root / "_harness" / "lex_bad.jsonl", "--builder", bad)
    arm("make_lexical_extract.py refuses a product row without the witness key", "REFUSED", rc, out, "lacks the key")
    rc, out = run(m, bad, "--lane", "L2", "--part", "W1", "--dry-run")
    arm("the builder refuses L2 when a product row lacks the witness key", "REFUSED", rc, out, "lacks the key")
    bad.unlink()
    forbidden_superset(m)


def install_dry_run_arms(m, att):
    """(e) R1: a dry run on a destination whose folder does not exist guards the nearest existing ancestor."""
    landed = m.hr / "landed"
    rc, out = install(m, att, dry=True)
    ok = rc == 0 and jout(out).get("guarded") == ["Rom/review"] and dir_absent(landed)
    CHECKS.append({"install_dry_run_absent_folder": jout(out), "landed_absent_after": dir_absent(landed)})
    arm("(e) install --dry-run with landed/ absent guards Rom/review, passes and creates nothing", "PASS",
        0 if ok else 1, out)
    fb = m.sp / "Rom/_fixture_inflight_brief.md"
    fr = m.sp / "Rom/_fixture_inflight_attempt_receipts.jsonl"
    wb(fb, b"| input | sha256 |\n|---|---|\n| `SP\\Rom\\review\\landed\\lens_L1_W1.json` | `" + b"0" * 64 + b"` |\n")
    wb(fr, jb({"schema": "m8_attempt_receipt.v1", "record_kind": "launch", "attempt_id": "fixture_inflight_a1",
               "execution_id": "fixture_inflight_a1#e1", "brief": "sp_durable/Rom/_fixture_inflight_brief.md",
               "outcome": "RUNNING"}))
    rc, out = install(m, att, dry=True)
    arm("(e) install --dry-run fails closed when an in-flight lane pins a file under the guarded ancestor", "REFUSED",
        rc, out, "REFUSED by pin guard on Rom/review")
    fr.unlink()
    fb.unlink()


def chain_w1_lenses(m):
    hr = m.hr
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
    t = tamper_copy(m, "append_review_launch_row.py", "_fixture_tamper_batches_row.py",
                    'BATCHES = {"A": ["W1", "W2", "W3", "W4", "W5"]', 'BATCHES = {"A": ["W1", "W2", "W3", "W4"]')
    rc, out = launch(m, "L1", "W1", r, tool=t)
    arm("launch recorder: E-92 BATCHES drift refused at load (R1)", "REFUSED", rc, out, "BATCHES")
    t.unlink()
    rc, out = launch(m, "PBB", "W1", r)
    arm("launch recorder: PBB with a part refused (R1)", "REFUSED", rc, out, "PBB takes --part")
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
    install_dry_run_arms(m, att)
    arm("install: pass", "PASS", *install(m, att))
    rc, out = build(m, "PB", "W1", extra=["--dry-run"], name=1)
    arm("PB refused with L1 installed and L2 not", "REFUSED", rc, out, "lens_L2_W1.json is not installed")
    # L2 W1 on the fixture-pinned builder (it writes and pins extracts/lex_W1.jsonl)
    r2 = lane_chain(m, "L2", "W1", lens_doc("rom_review_l2_w1_a1", "L2", "W1", []), fixture=True)
    CHECKS.append({"l2_w1_extract": r2.get("extract")})
    # (b) PB pins the LEXICAL_PINS its part's L2 was launched with
    t = fixture_builder(m, "_fixture_lexchanged_build.py", m.lex_changed, m.bbq, m.tbq)
    rc, out = run(m, t, "--lane", "PB", "--part", "W1", "--dry-run")
    arm("(b) PB refused when LEXICAL_PINS changed since the part's L2 launched", "REFUSED", rc, out,
        "LEXICAL_PINS has changed since the L2 of W1")
    rc, out = build(m, "PB", "W1", extra=["--dry-run"], name=1)
    arm("(b) PB refused on a builder whose LEXICAL_PINS were emptied after the L2 launched", "REFUSED", rc, out,
        "LEXICAL_PINS has changed since the L2 of W1")


def lenses_rest(m):
    for p in PARTS[1:]:
        lane_chain(m, "L1", p, lens_doc("rom_review_l1_%s_a1" % p.lower(), "L1", p, []))
        lane_chain(m, "L2", p, lens_doc("rom_review_l2_%s_a1" % p.lower(), "L2", p, []), fixture=True)


def tb_chain(m):
    rc, out = build(m, "PBB", "A", fixture=True, extra=["--dry-run"], name=1)
    arm("PBB refused before the TB ruling is installed", "REFUSED", rc, out, "ruling_TB_BOOK.json is not installed")
    d = build(m, "TB", fixture=True, extra=["--dry-run"])
    arm("TB dry build (fixture questions) passes", "PASS", 0 if d.get("dry_run") and not d.get("missing_pins") else 1,
        json.dumps({k: d.get(k) for k in ("lane", "pins", "missing_pins", "rendered_sha256")}))
    r = build(m, "TB", fixture=True)
    must(launch(m, "TB", None, r), "launch TB")
    doc = jb({"attempt_id": "rom_review_tb_book_a1", "book": "Rom", "lane": "TB", "scope": "BOOK", "fixture": True,
              "class_rulings": [], "tooling_rulings": [], "notes_for_part_bosses": []})
    must(land(m, "rom_review_tb_book_a1", {"ruling_TB_BOOK.json": doc}), "land TB")
    must(install(m, "rom_review_tb_book_a1"), "install TB")


def pbb_chain(m):
    hr = m.hr
    for q in ("A", "B"):
        d = build(m, "PBB", q, fixture=True, extra=["--dry-run"])
        arm("PBB %s dry build (fixture L2, TB and lexical products) passes" % q, "PASS",
            0 if d.get("dry_run") and not d.get("missing_pins") else 1,
            json.dumps({k: d.get(k) for k in ("lane", "scope", "pins", "missing_pins", "seam_rows_carried")})[:280])
    t = hr / "_fixture_lexchanged_build.py"
    rc, out = run(m, t, "--lane", "PBB", "--part", "A", "--dry-run")
    arm("(b) PBB refused when LEXICAL_PINS changed since a part's L2 launched", "REFUSED", rc, out,
        "LEXICAL_PINS has changed since the L2 of W1")
    t.unlink()
    build(m, "PBB", "A", fixture=True)          # built for the message and pin checks; never launched
    rb = build(m, "PBB", "B", fixture=True)
    must(launch(m, "PBB", "B", rb), "launch PBB B")
    rc, out = build(m, "PB", "W6", fixture=True, extra=["--dry-run"], name=1)
    arm("PB refused on a part a PBB execution in flight covers", "REFUSED", rc, out, "PBB execution in flight")
    att = "rom_review_pbb_b_a1"
    outs = {}
    for p in BATCHES["B"]:
        lb = (m.sp / ("Rom/writer/%s_rows.jsonl" % p)).read_bytes()
        outs["ruling_PB_%s.json" % p] = jb(ruling("PB", p, "ACCEPT", sha(lb), expected=sha(lb), att=att))
    must(land(m, att, outs), "land PBB B")
    n0 = len(m.rec.read_bytes().splitlines())
    r = must(install(m, att), "install PBB B")
    n1 = len(m.rec.read_bytes().splitlines())
    ok = n1 - n0 == 4 and r.get("installed") == ["sp_durable/Rom/review/landed/ruling_PB_%s.json" % p
                                                 for p in BATCHES["B"]]
    arm("PBB B: four rulings installed by one receipt append, each at PB's path", "PASS", 0 if ok else 1, json.dumps(r))
    for p in BATCHES["B"]:
        rc, out = run(m, hr / "apply_part_ruling.py", "--part", p, "--ruling", hr / ("landed/ruling_PB_%s.json" % p))
        arm("apply_part_ruling.py (unchanged) accepts PBB's ruling on %s" % p, "PASS", rc, out)
    rc, out = build(m, "PB", "W6", fixture=True, extra=["--dry-run"], name=1)
    arm("PB refused on a part PBB ruled", "REFUSED", rc, out, "(PBB); PB re-rules only a part no PBB ruled")
    # the installer's twin of the order rule: a PB completion on W6, written into the mirror's receipts by hand
    pa = "rom_review_pb_w6_a1"
    lb = (m.sp / "Rom/writer/W6_rows.jsonl").read_bytes()
    body = jb(ruling("PB", "W6", "ACCEPT", sha(lb), expected=sha(lb), att=pa))
    wb(m.lo / pa / "ruling_PB_W6.json", body)
    forged = [{"schema": "m8_attempt_receipt.v1", "record_kind": "launch", "attempt_id": pa, "execution_id": pa + "#e1",
               "book": "Rom", "outcome": "RUNNING", "fixture": "written by the harness, not by a recorder"},
              {"schema": "m8_attempt_receipt.v1", "record_kind": "completion", "book": "Rom", "attempt_id": pa,
               "amends_execution_id": pa + "#e1", "outcome": "COMPLETED: fixture",
               "outputs": [{"path": str(m.lo / pa / "ruling_PB_W6.json"), "sha256": sha(body)}]}]
    wb(m.rec, m.rec.read_bytes() + b"".join(jb(x) for x in forged))
    rc, out = install(m, pa)
    arm("install: a PB ruling on a part PBB ruled refused", "REFUSED", rc, out, "PB may not rule that part")


def lane_chain(m, lane, part, doc, fixture=False):
    r = build(m, lane, part, fixture=fixture)
    must(launch(m, lane, part, r), "launch %s %s" % (lane, part))
    att = "rom_review_%s_%s_a1" % (lane.lower(), part.lower())
    must(land(m, att, {"%s_%s_%s.json" % ("lens" if lane in ("L1", "L2") else "ruling", lane, part): doc}),
         "land %s %s" % (lane, part))
    must(install(m, att), "install %s %s" % (lane, part))
    return r


def chain_w1_rulings(m):
    hr = m.hr
    lb = (m.sp / "Rom/writer/W1_rows.jsonl").read_bytes()
    # PB W1: FIXUP (built on the fixture-pinned builder: R1 (b))
    rpb = build(m, "PB", "W1", fixture=True)
    t = tamper_copy(m, "append_review_launch_row.py", "_fixture_tamper_fable_mark.py",
                    'FABLE_MARK_B = "owner_answers_2026-12-09b.md sha256 "', 'FABLE_MARK_B = "not in the message"')
    rc, out = launch(m, "PB", "W1", rpb, tool=t)
    arm("launch recorder: a Fable message that does not cite the second answer file refused (R1)", "REFUSED", rc, out,
        "does not cite owner_answers_2026-12-09b.md")
    t.unlink()
    must(launch(m, "PB", "W1", rpb), "launch PB W1")
    order = {"id": "FX-W1-01", "row_id": "W1-001", "fields": ["boundary_rationale"], "order": "fixture order",
             "exact_spans": [], "fact": "fixture", "verse": "1:1", "from_findings": ["L1-W1-001"]}
    pbr = ruling("PB", "W1", "FIXUP", sha(lb), orders=[order])
    must(land(m, "rom_review_pb_w1_a1", {"ruling_PB_W1.json": jb(pbr)}), "land PB W1")
    must(install(m, "rom_review_pb_w1_a1"), "install PB W1")
    rc, out = build(m, "PBB", "A", fixture=True, extra=["--dry-run"], name=1)
    arm("PBB refused on a batch with a part PB ruled", "REFUSED", rc, out, "was already ruled by")
    rc, out = run(m, hr / "apply_part_ruling.py", "--part", "W1", "--ruling", hr / "landed/ruling_PB_W1.json")
    arm("applier: a FIXUP verdict refused", "REFUSED", rc, out, "never here (OW-40)")
    # FIXUP W1
    rfx = build(m, "FIXUP", "W1")
    must(launch(m, "FIXUP", "W1", rfx), "launch FIXUP W1")
    rc, out = build(m, "FIXUP", "W1", extra=["--dry-run"], name=1)
    arm("second FIXUP refused (a receipt row exists)", "REFUSED", rc, out, "already has a receipt row")
    rc, out = build(m, "PB2", "W1", fixture=True, extra=["--dry-run"], name=1)
    arm("PB2 refused before the FIXUP rows are installed", "REFUSED", rc, out, "is not installed")
    ch = {"attempt_id": "rom_review_fixup_w1_a1", "book": "Rom", "part": "W1", "fixture": True, "changes": [],
          "blocked": [{"order": "FX-W1-01", "why": "fixture: rows returned unchanged"}]}
    must(land(m, "rom_review_fixup_w1_a1", {"fixup_W1_rows.jsonl": lb, "fixup_W1_changes.json": jb(ch)}), "land FIXUP")
    must(install(m, "rom_review_fixup_w1_a1"), "install FIXUP W1")
    # PB2 W1: ACCEPT_WITH_CORRECTIONS, digest from the applier's --digest-only, then applied for real
    rpb2 = build(m, "PB2", "W1", fixture=True)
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


def chain_rest(m):
    for p in BATCHES["A"][1:]:   # W6-W9 were ruled by PBB B
        lb = (m.sp / ("Rom/writer/%s_rows.jsonl" % p)).read_bytes()
        lane_chain(m, "PB", p, jb(ruling("PB", p, "ACCEPT", sha(lb), expected=sha(lb))), fixture=True)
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
        key = (b.get("lane"), b.get("scope")) if b.get("lane") == "PBB" else b.get("lane")
        if not b.get("brief") or b["scope"] not in ("W1", "BOOK", "A", "B") or key in seen:
            continue
        seen.add(key)
        br, ms = m.hr / b["brief"], m.hr / b["message"]
        rc1, o1 = run(m, m.sp / "campaign/_launch_message_check.py", "--book", "Rom", "--message", ms)
        rc2, o2 = run(m, m.sp / "campaign/_brief_pin_check.py", "--brief", br)
        text = ms.read_text(encoding="utf-8")
        fable = b["model"] == "claude-fable-5-2"
        n_opus = text.count(OPUS_SENTENCE)
        back = text
        both = True
        if fable:
            i = text.index("This lane runs on claude-fable-5-2 as the BOSS")
            j = text.index("(OW-25).", i) + len("(OW-25).")
            line = text[i:j]
            both = ("owner_answers_2026-12-09.md sha256 " in line and "owner_answers_2026-12-09b.md sha256 " in line)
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
               "fable_line_cites_both_answer_files": both if fable else None,
               "seam_rows_carried": [x["edge"] for x in b.get("seam_rows_carried") or []]}
        CHECKS.append(row)
        ok = (row["launch_message_check"] == "MATCH" and row["brief_pin_check"] == "MATCH" and order_ok
              and n_opus == (0 if fable else 1) and both)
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
    r1_early_arms(m)
    chain_w1_lenses(m)
    lenses_rest(m)
    tb_chain(m)
    pbb_chain(m)
    chain_w1_rulings(m)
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
                         "the lexical outputs (JSON lines, ref and witness keys)", "BB and TB questions files",
                         "every lane deliverable and ruling", "the W1 byte fix and its record",
                         "the PB W6 launch and completion rows written into the mirror's receipts by hand"]}
    wj(Path(a.result), res)
    print(json.dumps({"arms_ok": res["arms_ok"], "arms_total": res["arms_total"], "seconds": res["seconds"],
                      "fails": [x["arm"] for x in ARMS if x["result"] != "OK"]}))
    return 0 if res["arms_ok"] == res["arms_total"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
