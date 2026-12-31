#!/usr/bin/env python3
"""Lane R0 harness: run the Revelation review-round tooling against a mirror tree in OUT/mirror and prove that every
arm can fail. Writes only under OUT (the mirror, OUT/work/fixtures and OUT/review/harness_result.json).

The mirror root is OUT/mirror/M8_fable/sp_durable: the shared _launch_message_check.py requires the COMMON string
"M8_fable\\ERROR_PATTERN_LEDGER.v1.md" in every message, and the builder's ledger path is <mirror M8>/ERROR_PATTERN_LEDGER
.v1.md, so a mirror M8 folder of another name can never MATCH. Byte-exact copies are made only of the files whose use
line allows a copy (plus m8_execution_efficiency.py, which build_launch.py and _launch_message_check.py import; see the
report). Every other input is a SYNTHETIC stand-in written here; the strategy stand-in carries §8, §10 and §11 copied
by script from the pinned strategy, and the plan stand-in carries the pinned plan's parts and parents.
usage: python -B _test_review_tooling_rev.py"""
import hashlib
import json
import os
import shutil
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

sys.dont_write_bytecode = True
sys.stdout.reconfigure(encoding="utf-8")
REVIEW = Path(__file__).resolve().parent
OUTD = REVIEW.parent
MIRROOT = OUTD / "mirror"
MIR = MIRROOT / "M8_fable"
SPM = MIR / "sp_durable"
RV = SPM / "Rev" / "review"
FX = OUTD / "work" / "fixtures"
REAL = Path(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable")
sha = lambda b: hashlib.sha256(b).hexdigest()  # noqa: E731
COPIES = {"Rev/writer_lanes/_validate_writer_part_rev.py": "dc3b3004ccb0f15a44ae2c3acf1ca6a574c83ea461f2e4e21ac70349a4b37395",
          "Rev/phase0_lanes/build_launch.py": None,
          "Rev/tools/rev_lib.py": "b1694c0ec9e54a239f1299cdaf09121ecbd5c5f08d604c638ab2baeafc0c2cc7",
          "Rev/tools/run_validator_suite.py": "d3c6a7db5e46a0917cd28805b01e1173530781146c1d9bfa98ba4acfdd2ceb62",
          "campaign/_launch_message_check.py": "e0cfb4402b614c1e88fb34a5b1f3d8438dd7124dbccc17bc245d981b30d0746b",
          "campaign/_brief_pin_check.py": "364ba8154fe77db02a244ef7799eb72a516a2db2181beea7ed4665ebd798f740",
          "campaign/_inflight_pin_guard.py": "b22b8b71caad1099a5bf1d359ec4acf153b2b330dbf592b192187cb794f88866",
          "campaign/m8_execution_efficiency.py": "c9262474f94bdb0eefa274e4e606856e94feeb45e5caaab71a549f737ede27a2"}
MINE = ["build_review_launch.py", "append_review_launch_row.py", "append_review_landing_row.py", "apply_part_ruling.py",
        "install_review_output.py", "BRIEF_L1.template.md", "BRIEF_L2.template.md", "BRIEF_L3.template.md",
        "BRIEF_PB.template.md", "BRIEF_FIXUP.template.md", "BRIEF_RC.template.md",
        "BRIEF_L1F.template.md", "BRIEF_PBH.template.md", "make_part_extract.py", "split_half_ruling.py"]   # lane R1
# Lane R1 (OW-46): the revised layer's products (lane X1R) stand in for the installed layer, byte copies in OUT/fixtures,
# each at its pinned digest; the R0 builder (OUT/orig, the installed bytes) renders beside the new one for comparison.
LAYER_FX = OUTD / "fixtures" / "layer_X1R"
LAYER_PIN = {"rev_words.v1.jsonl": "18be8aac1fe8bb69cb71a9267acbd9c70b7de76cc86e81c7fe7843e2abc0301d",
             "rev_lemmas.v1.jsonl": "ce328e0a0c46651690cf841365fd7b2b68d1fbc7589fd6ce0661c85f330fc86e",
             "MANIFEST.v1.json": "39ea6a4295c17a9a5fed83e0caa833a18a12bea9f9d036caaceb057fbbb18458"}
ORIG_BUILDER = OUTD / "orig" / "build_review_launch.py"
ORIG_BUILDER_SHA = "97b5bfdd29e551c25f4f3906689d7f861f7f0066e3d7723cc02d3b32fd942bd0"
PARTS = ["W%d" % i for i in range(1, 11)]
STUB = "SYNTHETIC FIXTURE stand-in written by the lane R0 harness; not the installed file\n"
ENV = dict(os.environ, PYTHONUTF8="1", PYTHONDONTWRITEBYTECODE="1", PYTHONIOENCODING="utf-8")
ARMS, RUNS, SEEN = [], [], {}


def put(p, data):
    p = Path(p)
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_bytes(data if isinstance(data, bytes) else data.encode("utf-8"))
    return p


def jl(rows):
    return "".join(json.dumps(r, ensure_ascii=False) + "\n" for r in rows).encode("utf-8")


def run(script, *args):
    # lane R1: -I -X utf8, because L2/L1F builds and the extract tool read a staged lexical file (brief R1)
    p = subprocess.run([sys.executable, "-B", "-I", "-X", "utf8", str(script), *[str(x) for x in args]], cwd=str(SPM),
                       capture_output=True,
                       text=True, encoding="utf-8", env=ENV)
    try:
        j = json.loads(p.stdout)
    except ValueError:
        j = None
    RUNS.append({"cmd": "%s %s" % (Path(script).name, " ".join(str(x) for x in args))[:160], "rc": p.returncode})
    return p.returncode, (p.stdout or "") + (p.stderr or ""), j


def arm(aid, what, fixture_fail, fixture_pass, fail_ok, pass_ok, detail=""):
    ARMS.append({"id": aid, "what": what, "fixture_fail": fixture_fail, "fixture_pass": fixture_pass,
                 "fail_fixture_refused": bool(fail_ok), "pass_fixture_passed": bool(pass_ok),
                 "ok": bool(fail_ok and pass_ok), "detail": detail[:400]})


def rec_sha():
    return sha((RV / "rev_review_attempt_receipts.jsonl").read_bytes())


def add_rec(rows):
    p = RV / "rev_review_attempt_receipts.jsonl"
    try:
        b = p.read_bytes()
    except FileNotFoundError:
        b = b""
    p.write_bytes(b + jl(rows))


def inst(att, rel, b):
    return {"schema": "m8_attempt_receipt.v1", "record_kind": "install", "book": "Rev", "attempt_id": att,
            "installs_execution_id": att + "#e1", "source": "SYNTHETIC", "installed_path": "sp_durable/" + rel,
            "output_sha256": sha(b), "method": "SYNTHETIC fixture install (lane R0 harness)"}


def now():
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def build_mirror():
    assert OUTD in MIRROOT.resolve().parents
    try:        # no existence check (E-19); rmtree walks only the tree this harness itself built (disclosed)
        shutil.rmtree(MIRROOT)
    except FileNotFoundError:
        pass
    for rel, want in COPIES.items():
        b = (REAL / rel).read_bytes()
        if want is None:        # ruling R0B: build_launch.py changes at every Phase 0 lane retrofit, so its
            SEEN[rel] = sha(b)  # digest is recorded in harness_result.json and never pinned here
        elif sha(b) != want:
            raise SystemExit("HARD STOP: %s is not at its pinned digest" % rel)
        put(SPM / rel, b)
    for n in MINE:
        put(RV / n, (REVIEW / n).read_bytes())
    ob = ORIG_BUILDER.read_bytes()
    if sha(ob) != ORIG_BUILDER_SHA:
        raise SystemExit("HARD STOP: the R0 builder copy is not at its pinned digest")
    put(RV / "build_review_launch_r0.py", ob)
    for n, want in LAYER_PIN.items():       # lane R1: the stand-in layer, installed in the mirror at SP/Rev/lexical
        b = (LAYER_FX / n).read_bytes()
        if sha(b) != want:
            raise SystemExit("HARD STOP: the stand-in layer file %s is not at its pinned digest" % n)
        put(SPM / "Rev" / "lexical" / n, b)
    put(MIR / "ERROR_PATTERN_LEDGER.v1.md", STUB)
    put(MIR / "greek_substrate" / "tools" / "greek_lib.py", "# " + STUB + "raise ImportError('synthetic stand-in')\n")
    put(SPM / "campaign" / "REVIEWER_CONTINUATION_CONTRACT.v1.md", STUB)
    real = (REAL / "Rev" / "book_strategy_Rev.md").read_text(encoding="utf-8")
    a8 = real.index("\n## §8 Register and hygiene\n") + 1
    s8 = real[a8:real.index("\n## §9 ", a8) + 1]
    a10 = real.index("\n## §10 ") + 1
    s10 = real[a10:real.index("\n## §11 ", a10) + 1]
    a11 = real.index("\n## §11 ") + 1
    s11 = real[a11:real.index("\n## Provenance", a11) + 1]
    g, e = "SYNTHETIC Greek attribution line", "SYNTHETIC English attribution line"
    strat = ("# SYNTHETIC FIXTURE strategy (lane R0 harness; §8, §10 and §11 copied by script from the pinned strategy)\n\n"
             "## §1 Objective and shape\n\nSYNTHETIC.\n\n## §3 Numbering, witness and language discipline\n\n- %s\n- %s\n\n"
             "## §5 Parent architecture\n\nSeries register (SYNTHETIC).\n- SYNTHETIC seal entry\n- SYNTHETIC trumpet entry\n\n"
             "## §6 unit_type vocabulary and granularity\n\n| unit_type | meaning |\n|---|---|\n%s\n\n"
             "## §7 Expected low-confidence regions\n\n- SYNTHETIC item.\n\n%s## §9 Writer part plan\n\nSYNTHETIC.\n\n%s%s"
             "## Provenance and limits\n\nSYNTHETIC.\n"
             % (g, e, "\n".join("| synthetic_type_%02d | SYNTHETIC |" % i for i in range(1, 15)), s8, s10, s11))
    put(SPM / "Rev" / "book_strategy_Rev.md", strat)
    rp = json.loads((REAL / "Rev" / "strategy_plan_Rev.json").read_text(encoding="utf-8"))
    plan = {"book": "Rev", "SYNTHETIC": "parts and parents copied by script from the pinned plan; targets synthetic",
            "parts": rp["parts"], "parents": rp["parents"],
            "scrutiny_targets": [
                {"target": "8:1-8:5 transition parent and the 8:5/8:6 seam (SYNTHETIC)", "section": "§7",
                 "disposition": "SYNTHETIC: P15 closes part W4; its edge is weighed from both sides."},
                {"target": "allusion statements (SYNTHETIC)", "section": "§7",
                 "disposition": "SYNTHETIC: in W4 a metadata sentence may name Ezekiel with REPORTED and 'extent not "
                                "measured'."}]}
    put(SPM / "Rev" / "strategy_plan_Rev.json", json.dumps(plan, ensure_ascii=False, indent=1) + "\n")
    for rel in ("Rev/tools/TOOLKIT.md", "Rev/tools/check_tiling.py", "Rev/tools/citation_sweep.py",
                "Rev/tools/check_marks.py", "Rev/tools/sweep.py", "Rev/Rev_web_clean.txt", "Rev/rev_web_departures.v1.json",
                "Rev/verse_inventory.json", "Rev/phase0_landed/T1B/t1_ruling_t1b.json",
                "Rev/phase0_landed/T3B/t3_ruling_t3b.json", "Rev/phase0_landed/FXB/fx_ruling_fxb.json"):
        put(SPM / rel, ("# " if rel.endswith(".py") else "") + STUB)
    put(SPM / "Rev" / "Rev_rp.txt", "Rev.1.1\tSYNTHETIC\n")
    put(SPM / "Rev" / "Rev_sbl.txt", "Rev.1.1\tSYNTHETIC\n")
    put(SPM / "Rev" / "pmarks_Rev.json", json.dumps({"SYNTHETIC": True, "sbl_only_verses": ["Rev.12.18"],
        "sbl_split_remainder": ["Rev.13.1"], "tally": {k: 0 for k in (
            "rp_paragraph_starts", "rp_paragraph_midverse_sites", "rp_paragraph_midverse", "web_paragraph_starts",
            "web_paragraph_midverse", "sbl_variant_site_verses", "rp_sbl_difference_verses", "web_footnote_verses")}}))
    put(SPM / "Rev" / "web_greek_offset_map.json", json.dumps({"SYNTHETIC": True, "identity_throughout": False,
        "ref_offset_zero_throughout": True, "zones": [{"ref": "Rev.12.18", "kind": "sbl_only_verse", "offset": 0},
                                                      {"ref": "Rev.13.1", "kind": "sbl_split_remainder", "offset": 0}]}))
    put(SPM / "Rev" / "rev_device_inventory.json", json.dumps({"SYNTHETIC": True, "attribution": {"greek": g, "english": e}}))
    put(SPM / "Rev" / "toolkit_candidate" / "_toolkit_selfcheck.py",
        "# " + STUB + "PREDECESSOR_JSON = []\nPREDECESSOR_TOOLKITS = []\nTOP_JSON = []\nOWN_PY = []\n")
    pars = {x["id"]: x for x in rp["parents"]}
    rows = {}
    for p in rp["parts"]:
        put(SPM / "Rev" / "writer_lanes" / ("BRIEF_%s.md" % p["id"]), STUB)
        rr = []
        for k, pid in enumerate(p["parents"], 1):
            q = pars[pid]
            (c1, v1), (c2, v2) = [x.split(":") for x in (q["start"], q["end"])]
            rr.append({"decision_id": "%s-%03d" % (p["id"], k), "book": "Rev", "model_id": "M8_fable",
                       "chunk_index_in_book": k, "span": "Rev.%s.%s-Rev.%s.%s" % (c1, v1, c2, v2),
                       "boundary_rationale": "SYNTHETIC FIXTURE rationale for %s: ONCE-TOKEN; TWICE-TOKEN and TWICE-TOKEN." % pid,
                       "boundary_evidence_refs": ["rp:Rev.%s.%s [WARRANT-onset:near] SYNTHETIC (EXTRACTED)" % (c1, v1)],
                       "strongest_rejected_alternative": "SYNTHETIC", "literature_type_guess": "synthetic",
                       "confidence": "medium", "strong_or_hebrew_tags_used": [], "wj_or_red_letter_considered": False,
                       "frontier_flag_considered": False, "non_authorizing": True, "review_status": "pending",
                       "parent_collection": "%s (%s)" % (pid, q["title"]), "unit_type": "synthetic_type_01",
                       "writer_part": p["id"], "writer_decision_id": "%s-%d" % (p["id"], k),
                       "writer_attempt_id": "rev_writer_%s_a1" % p["id"], "observed_substrate_signals": [],
                       "device_notes": "SYNTHETIC notes", "language": "G"})
        rows[p["id"]] = rr
        put(SPM / "Rev" / "writer_landed" / p["id"] / ("%s_rows.jsonl" % p["id"]), jl(rr))
    for p in PARTS:     # lane R1: each part's word-study extract, made by the tool under test from the stand-in layer
        rc, txt, _ = run(RV / "make_part_extract.py", "--part", p, RV / "extracts" / ("%s_word_study.v1.jsonl" % p))
        if rc:
            raise SystemExit("HARD STOP: make_part_extract.py failed on %s: %s" % (p, txt[-200:]))
    recs = []
    for p in PARTS:
        rb = (SPM / "Rev" / "writer_landed" / p / ("%s_rows.jsonl" % p)).read_bytes()
        for ln in ("L1", "L2"):
            rel = "Rev/review/landed/lens_%s_%s.json" % (ln, p)
            b = put(SPM / rel, json.dumps({"SYNTHETIC": True, "lane": ln, "part": p, "findings": [
                {"id": "%s-%s-001" % (ln, p), "row_id": "%s-001" % p, "field": "device_notes", "kind": "CONCERN",
                 "tier": "wording", "evidence": ["SYNTHETIC"], "exact_correction": None,
                 "no_correction_reason": "SYNTHETIC"}]})).read_bytes()
            recs.append(inst("rev_review_%s_%s_a1" % (ln.lower(), p.lower()), rel, b))
        rel = "Rev/review/landed/ruling_PB_%s.json" % p
        b = put(SPM / rel, json.dumps({"SYNTHETIC": True, "book": "Rev", "lane": "PB", "part": p, "verdict": "FIXUP",
            "rows_file": {"path": "Rev/writer_landed/%s/%s_rows.jsonl" % (p, p), "sha256": sha(rb)},
            "corrections_in_order": [], "expected_rows_sha256_after": None, "dismissed": [], "for_fable_end_review": [],
            "fixup_orders": [{"id": "FX-%s-01" % p, "row_id": "%s-001" % p, "fields": ["device_notes"],
                              "order": "SYNTHETIC order", "exact_spans": ["SYNTHETIC notes"], "fact": "SYNTHETIC",
                              "verse": "1:1", "from_findings": ["L1-%s-001" % p]}]})).read_bytes()
        recs.append(inst("rev_review_pb_%s_a1" % p.lower(), rel, b))
        put(SPM / "Rev" / "review" / "accepted" / ("%s_rows.jsonl" % p), rb)
        put(SPM / "Rev" / "review" / "byte_fix" / ("%s_rows_fixed.jsonl" % p), rb.replace(b"SYNTHETIC notes", b"SYNTHETIC fixed notes", 1))
        put(SPM / "Rev" / "review" / "byte_fix" / ("%s_fix.json" % p), json.dumps({"SYNTHETIC": True}))
    rel = "Rev/review/landed/lens_L1F_W7.json"
    b = put(SPM / rel, json.dumps({"SYNTHETIC": True, "lane": "L1F", "part": "W7", "findings": []})).read_bytes()
    recs += [{"schema": "m8_attempt_receipt.v1", "record_kind": "launch", "book": "Rev", "attempt_id": "rev_review_l1f_w7_a1",
              "execution_id": "rev_review_l1f_w7_a1#e1", "brief": "sp_durable/Rev/review/BRIEF_L1F_W7.md", "outcome": "RUNNING"},
             {"schema": "m8_attempt_receipt.v1", "record_kind": "completion", "book": "Rev", "attempt_id": "rev_review_l1f_w7_a1",
              "amends_execution_id": "rev_review_l1f_w7_a1#e1", "outcome": "COMPLETED synthetic fixture"},
             inst("rev_review_l1f_w7_a1", rel, b)]
    add_rec(recs)
    return rows


def install_fixups(skip):
    recs = []
    for p in PARTS:
        if p in skip:
            continue
        rb = (SPM / "Rev" / "writer_landed" / p / ("%s_rows.jsonl" % p)).read_bytes()
        rel = "Rev/writer_landed/%s/%s_rows_fx1.jsonl" % (p, p)
        b = put(SPM / rel, rb.replace(b"SYNTHETIC notes", b"SYNTHETIC FIXUP-revised notes", 1)).read_bytes()
        recs.append(inst("rev_review_fixup_%s_a1" % p.lower(), rel, b))
        rel = "Rev/review/landed/fixup_%s_changes.json" % p
        b = put(SPM / rel, json.dumps({"SYNTHETIC": True})).read_bytes()
        recs.append(inst("rev_review_fixup_%s_a1" % p.lower(), rel, b))
    add_rec(recs)


def main():
    B = RV / "build_review_launch.py"
    rows = build_mirror()
    FX.mkdir(parents=True, exist_ok=True)
    # ---- A1: every lane renders for every part (dry-run), 0 placeholders, 0 missing pins ----
    # ---- lane R1, A23 first (before any receipt changes): the lanes R1 does not change render byte-identically ----
    R0B = RV / "build_review_launch_r0.py"
    same, diff_l2 = [], None
    for lane, scopes in (("L1", PARTS), ("FIXUP", PARTS), ("RC", PARTS), ("L3", [None, "A", "B"])):
        for q in scopes:
            fl = (["--part", q] if lane != "L3" else (["--half", q] if q else []))
            _, _, jn = run(B, "--lane", lane, *fl, "--dry-run")
            _, _, jo = run(R0B, "--lane", lane, *fl, "--dry-run")
            same.append((lane, q, bool(jn and jo and jn["rendered_sha256"] == jo["rendered_sha256"])))
    _, _, jn = run(B, "--lane", "L1F", "--part", "W3", "--dry-run")     # L1F: both builders can render it
    _, _, jo = run(R0B, "--lane", "L1F", "--part", "W3", "--dry-run")
    diff_l2 = bool(jn and jo and jn["rendered_sha256"] != jo["rendered_sha256"])
    bad, n = [], 0
    # lane R1 adaptation of A1: PB renders per half (OW-46); every other lane as before
    for lane in ("L1", "L1F", "L2", "FIXUP", "RC"):
        for p in PARTS:
            rc, txt, j = run(B, "--lane", lane, "--part", p, "--dry-run")
            n += 1
            if rc or not j or j["unfilled_placeholders"] or j["missing_pins"]:
                bad.append("%s %s: %s" % (lane, p, txt[-200:]))
    for lane, h in (("L3", []), ("L3", ["--half", "A"]), ("L3", ["--half", "B"]), ("PB", ["--half", "A"]),
                    ("PB", ["--half", "B"])):
        rc, txt, j = run(B, "--lane", lane, *h, "--dry-run")
        n += 1
        if rc or not j or j["unfilled_placeholders"] or j["missing_pins"]:
            bad.append("%s %s: %s" % (lane, h, txt[-200:]))
    rc, txt, j = run(B, "--lane", "PB", "--half", "B", "--dry-run")
    pb7 = (j.get("lens_inputs") or {}).get("W7") if j else None
    put(FX / "placeholder_template.md", (RV / "BRIEF_L1.template.md").read_text(encoding="utf-8") + "\n{{NOPE}}\n")
    rcf, txtf, _ = run(B, "--lane", "L1", "--part", "W1", "--dry-run", "--template", FX / "placeholder_template.md")
    arm("A1_render_all", "every lane renders for every part with 0 unfilled placeholders and 0 missing pins (L1, L1F, L2, "
        "FIXUP, RC on W1-W10; L3 on ALL, A, B; PB on halves A and B, OW-46, lane R1; PB2 on W1-W10 in A11)",
        "BRIEF_L1 template plus a {{NOPE}} placeholder (OUT/work/fixtures/placeholder_template.md)",
        "the shipped templates, %d renders" % n, rcf != 0 and "unfilled placeholder" in txtf,
        not bad and pb7 == ["L1", "L1F", "L2"], "failures=%s; PB half B, W7 lens_inputs=%s" % (bad[:3], pb7))
    # ---- A2: the W4 and W5 briefs carry the 8:5/8:6 neighbour row ----
    w5 = (SPM / "Rev/writer_landed/W5/W5_rows.jsonl").read_bytes()
    w4 = (SPM / "Rev/writer_landed/W4/W4_rows.jsonl").read_bytes()
    w5first, w4last = w5.decode().split("\n")[0], [x for x in w4.decode().split("\n") if x][-1]
    _, _, j4 = run(B, "--lane", "L1", "--part", "W4", "--dry-run")
    _, _, j5 = run(B, "--lane", "L2", "--part", "W5", "--dry-run")
    _, _, j3 = run(B, "--lane", "L1", "--part", "W3", "--dry-run")
    rc, txt, jb = run(B, "--lane", "L2", "--part", "W4")
    body = (RV / "BRIEF_L2_W4.md").read_text(encoding="utf-8") if rc == 0 else ""
    ok_pass = (j4["seam_rows_carried"][0]["line_sha256"] == sha(w5first.encode()) and
               j5["seam_rows_carried"][0]["line_sha256"] == sha(w4last.encode()) and j3["seam_rows_carried"] == []
               and w5first in body)
    bad5 = jl([dict(json.loads(w5first), span=json.loads(w5first)["span"].replace("Rev.8.6-", "Rev.8.7-"))]) + \
        "\n".join(w5.decode().split("\n")[1:]).encode()
    put(SPM / "Rev/writer_landed/W5/W5_rows.jsonl", bad5)
    rcf, txtf, _ = run(B, "--lane", "L1", "--part", "W4", "--dry-run")
    put(SPM / "Rev/writer_landed/W5/W5_rows.jsonl", w5)
    arm("A2_seam_rows", "the W4 and W5 briefs carry the other part's row on the 8:5/8:6 seam (and W3 carries none)",
        "W5 rows whose first row opens at 8:7 instead of 8:6", "synthetic W4/W5 rows tiling 6:1-8:5 and 8:6-11:14 by "
        "parent; the written BRIEF_L2_W4.md holds W5's first line verbatim", rcf != 0 and "opens at 8:6" in txtf,
        ok_pass, txtf[-160:])
    # ---- A3: the mirror launch-message check refuses a damaged OW-36 list ----
    rc, txt, j1 = run(B, "--lane", "L1", "--part", "W1")
    msg = RV / "launch_message_L1_W1.txt"
    good = msg.read_text(encoding="utf-8")
    dmg = put(FX / "damaged_launch_message_L1_W1.txt", good.replace(
        "1 Corinthians, John, Romans, Revelation, Hebrews and Matthew",
        "1 Corinthians, Rom, Revelation, Revelation, Hebrews and Matthew"))
    rcp, _, jp = run(SPM / "campaign/_launch_message_check.py", "--book", "Rev", "--message", msg)
    rcd, _, jd = run(SPM / "campaign/_launch_message_check.py", "--book", "Rev", "--message", dmg)
    arm("A3_ow36_list", "a damaged OW-36 six-name list in a rendered message is refused by the mirror launch check",
        "launch_message_L1_W1.txt with the 2026-12-09 near-miss list (OUT/work/fixtures/damaged_launch_message_L1_W1.txt)",
        "launch_message_L1_W1.txt as the builder rendered it",
        (jd or {}).get("verdict") not in (None, "MATCH") and bool((jd or {}).get("gaps")),
        (jp or {}).get("verdict") == "MATCH" and (j1 or {}).get("brief_pin_check") == "MATCH",
        "builder: pin=%s msg=%s; damaged gaps=%s" % ((j1 or {}).get("brief_pin_check"),
                                                   (j1 or {}).get("launch_message_check"), (jd or {}).get("gaps")))
    # ---- A4: E-65 ----
    put(FX / "e65_template.md", (RV / "BRIEF_L1.template.md").read_text(encoding="utf-8")
        + "\nThis line names Daniel outside every verbatim block.\n")
    rcf, txtf, _ = run(B, "--lane", "L1", "--part", "W4", "--dry-run", "--template", FX / "e65_template.md")
    arm("A4_e65", "a brief naming another book outside a verbatim block is refused; names inside verbatim blocks pass",
        "BRIEF_L1 template plus one prose line naming Daniel", "BRIEF_L1 on W4, whose §11 and target blocks name "
        "other books", rcf != 0 and "E-65" in txtf,
        bool(j4["other_book_names_inside_verbatim_blocks"]), "inside=%s" % j4["other_book_names_inside_verbatim_blocks"])
    # ---- A5: blindness ----
    put(FX / "blind_template.md", (RV / "BRIEF_L1.template.md").read_text(encoding="utf-8")
        + "\nSee lens_L2_W4.json.\n")
    rcf, txtf, _ = run(B, "--lane", "L1", "--part", "W4", "--dry-run", "--template", FX / "blind_template.md")
    arm("A5_blindness", "a lens brief that names another lane's deliverable is refused",
        "BRIEF_L1 template naming lens_L2_W4.json, rendered for L1 W4", "BRIEF_L1 on W4 as shipped",
        rcf != 0 and "blindness" in txtf, j4 is not None, txtf[-120:])
    # ---- A6: LENS_MODEL guard ----
    t = B.read_text(encoding="utf-8").replace('"PB": "fable", "PB2"', '"PB": "opus", "PB2"', 1)
    tb = put(RV / "build_review_launch_tampered.py", t)
    rcf, txtf, _ = run(tb, "--lane", "PB", "--part", "W1", "--dry-run")
    tb.unlink()
    arm("A6_lens_model", "LENS_MODEL never puts Opus in a Fable role (PB, PB2, L1F, RC) and keeps one Fable and one "
        "Opus lens", "a builder copy with LENS_MODEL PB set to opus", "the shipped builder",
        rcf != 0 and "Opus never stands in" in txtf, True, txtf[-120:])
    # ---- A7: second FIXUP refused; launch recorder pass ----
    rc, txt, jf = run(B, "--lane", "FIXUP", "--part", "W3")
    LR, LD = RV / "append_review_launch_row.py", RV / "append_review_landing_row.py"
    s0 = rec_sha()
    bs = sha((RV / "BRIEF_FIXUP_W3.md").read_bytes())
    ms = sha((RV / "launch_message_FIXUP_W3.txt").read_bytes())
    rcl, txtl, _ = run(LR, "--lane", "FIXUP", "--part", "W3", "--agent-id", "synthetic-agent", "--brief-sha", bs,
                       "--message-sha", ms, "--expect-before", s0, "--launched-at", now())
    rc2, txt2, _ = run(B, "--lane", "FIXUP", "--part", "W3", "--dry-run")
    rc3, txt3, _ = run(B, "--lane", "FIXUP", "--part", "W4", "--execution", "2", "--dry-run")
    arm("A7_second_fixup", "a second FIXUP execution on a part is refused (a receipt row exists, or --execution > 1)",
        "FIXUP W3 after its launch row; FIXUP W4 --execution 2", "FIXUP W3 before any FIXUP receipt row (built, "
        "message MATCH, launch row appended)", rc2 != 0 and "OW-40" in txt2 and rc3 != 0 and "OW-40" in txt3,
        rc == 0 and (jf or {}).get("launch_message_check") == "MATCH" and rcl == 0, txtl[-150:])
    # ---- A8: launch recorder: stale --expect-before and a builder/recorder attempt-id mismatch ----
    s1 = rec_sha()
    b1 = sha((RV / "BRIEF_L1_W1.md").read_bytes())
    m1 = sha(msg.read_bytes())
    rcs, txts, _ = run(LR, "--lane", "L1", "--part", "W1", "--agent-id", "synthetic-agent", "--brief-sha", b1,
                       "--message-sha", m1, "--expect-before", s0, "--launched-at", now())
    tl = put(RV / "append_review_launch_row_tampered.py", LR.read_text(encoding="utf-8").replace(
        'ATTEMPT_FMT = "rev_review_%s_%s_a1"', 'ATTEMPT_FMT = "rev_review_%s_%s_a2"', 1))
    rct, txtt, _ = run(tl, "--lane", "L1", "--part", "W1", "--agent-id", "synthetic-agent", "--brief-sha", b1,
                       "--message-sha", m1, "--expect-before", s1, "--launched-at", now())
    tl.unlink()
    rcp, txtp, _ = run(LR, "--lane", "L1", "--part", "W1", "--agent-id", "synthetic-agent", "--brief-sha", b1,
                       "--message-sha", m1, "--expect-before", s1, "--launched-at", now())
    arm("A8_launch_recorder", "the launch recorder refuses a stale --expect-before and a recorder whose attempt ids "
        "differ from the builder's (E-92)", "L1 W1 with the pre-FIXUP receipts digest; a recorder copy with ATTEMPT_FMT "
        "..._a2", "L1 W1 with the current digest and the shipped recorder",
        rcs != 0 and "expect-before" in txts and rct != 0 and "E-92" in txtt, rcp == 0, txtt[-120:])
    # ---- A9: landing recorder ----
    fxd = FX / "lane_FIXUP_W3"
    o1 = put(fxd / "fixup_W3_rows.jsonl", (SPM / "Rev/writer_landed/W3/W3_rows.jsonl").read_bytes().replace(
        b"SYNTHETIC notes", b"SYNTHETIC notes after FIXUP", 1))
    o2 = put(fxd / "fixup_W3_changes.json", json.dumps({"SYNTHETIC": True}))
    comp = {"schema": "m8_attempt_receipt.v1", "record_kind": "completion", "book": "Rev",
            "attempt_id": "rev_review_fixup_w3_a1", "amends_execution_id": "rev_review_fixup_w3_a1#e1",
            "outcome": "COMPLETED synthetic fixture", "outputs": [{"path": str(o1), "sha256": sha(o1.read_bytes())},
                                                                 {"path": str(o2), "sha256": sha(o2.read_bytes())}]}
    put(FX / "landing_ok.json", json.dumps(comp))
    put(FX / "landing_bad_attempt.json", json.dumps(dict(comp, attempt_id="rev_review_l9_w3_a1",
                                                         amends_execution_id="rev_review_l9_w3_a1#e1")))
    s2 = rec_sha()
    rcb, txtb, _ = run(LD, "--row-file", FX / "landing_bad_attempt.json", "--expect-before", s2)
    rcs, txts, _ = run(LD, "--row-file", FX / "landing_ok.json", "--expect-before", s1)
    td = put(RV / "append_review_landing_row_tampered.py", LD.read_text(encoding="utf-8").replace(
        '"W9", "W10"]\nL3_SCOPES', '"W9"]\nL3_SCOPES', 1))
    rct, txtt, _ = run(td, "--row-file", FX / "landing_ok.json", "--expect-before", s2)
    td.unlink()
    rcp, txtp, _ = run(LD, "--row-file", FX / "landing_ok.json", "--expect-before", s2)
    put(FX / "landing_l1w1.json", json.dumps({"schema": "m8_attempt_receipt.v1", "record_kind": "completion",
        "book": "Rev", "attempt_id": "rev_review_l1_w1_a1", "amends_execution_id": "rev_review_l1_w1_a1#e1",
        "outcome": "COMPLETED synthetic fixture"}))
    rcq, _, _ = run(LD, "--row-file", FX / "landing_l1w1.json", "--expect-before", rec_sha())
    arm("A9_landing_recorder", "the landing recorder refuses an attempt id the builder does not build, a stale "
        "--expect-before and a recorder whose tables differ from the builder's (E-92)",
        "attempt rev_review_l9_w3_a1; the pre-launch receipts digest; a recorder copy whose PARTS lacks W10",
        "the FIXUP W3 and L1 W1 completion rows at the current digest",
        rcb != 0 and "E-92" in txtb and rcs != 0 and "expect-before" in txts and rct != 0 and "E-92" in txtt,
        rcp == 0 and rcq == 0, "%s | %s" % (txtb[-90:], txtt[-90:]))
    # ---- A10: install by receipt; relaunch rule ----
    rcr0, txtr0, _ = run(B, "--lane", "L2", "--part", "W9", "--execution", "2", "--dry-run")
    put(FX / "lens_L2_W9.json", "{}")
    add_rec([{"schema": "m8_attempt_receipt.v1", "record_kind": "launch", "book": "Rev", "attempt_id": "rev_review_l2_w9_a1",
              "execution_id": "rev_review_l2_w9_a1#e1", "brief": "sp_durable/Rev/review/BRIEF_L2_W9.md", "outcome": "RUNNING"},
             {"schema": "m8_attempt_receipt.v1", "record_kind": "completion", "book": "Rev", "attempt_id": "rev_review_l2_w9_a1",
              "amends_execution_id": "rev_review_l2_w9_a1#e1", "outcome": "FAILED_BY_API_SESSION_LIMIT synthetic stop",
              "outputs": [{"path": str(FX / "lens_L2_W9.json"), "sha256": "0" * 64}]}])
    rcr1, txtr1, _ = run(B, "--lane", "L2", "--part", "W9", "--execution", "2", "--dry-run")
    IN = RV / "install_review_output.py"
    rcif, txtif, _ = run(IN, "--execution", "rev_review_l2_w9_a1#e1", "--expect-before", rec_sha())
    rcip, txtip, _ = run(IN, "--execution", "rev_review_fixup_w3_a1#e1", "--expect-before", rec_sha())
    fx1 = (SPM / "Rev/writer_landed/W3/W3_rows_fx1.jsonl").read_bytes() if rcip == 0 else b""
    arm("A10_install_and_relaunch", "install by receipt refuses an output not at its completion row's digest; a relaunch "
        "needs exactly one landing row for #e(N-1) opening with a stop reason",
        "install of rev_review_l2_w9_a1#e1 whose output digest is wrong; L2 W9 --execution 2 before any e1 receipt",
        "install of the FIXUP W3 outputs (to writer_landed/W3/W3_rows_fx1.jsonl and landed/); L2 W9 --execution 2 after "
        "a FAILED_BY_API_SESSION_LIMIT landing row",
        rcif != 0 and "digest" in txtif and rcr0 != 0 and "landing row" in txtr0,
        rcip == 0 and fx1 == o1.read_bytes() and rcr1 == 0, "%s | %s" % (txtif[-90:], txtip[-90:]))
    # ---- A11: PB2 renders on every part once FIXUP outputs are installed; FIXUP refused after ----
    install_fixups(skip={"W3"})
    bad = []
    for p in PARTS:
        rc, txt, j = run(B, "--lane", "PB2", "--part", p, "--dry-run")
        if rc or not j or j["unfilled_placeholders"] or j["missing_pins"]:
            bad.append("%s: %s" % (p, txt[-160:]))
        _, _, jo = run(R0B, "--lane", "PB2", "--part", p, "--dry-run")      # lane R1: PB2 is unchanged (A23)
        same.append(("PB2", p, bool(j and jo and j["rendered_sha256"] == jo["rendered_sha256"])))
    rcf, txtf, _ = run(B, "--lane", "FIXUP", "--part", "W5", "--dry-run")
    rcg, txtg, _ = run(B, "--lane", "PB2", "--part", "W3", "--dry-run")
    arm("A11_pb2_after_fixup", "PB2 renders on every part with FIXUP outputs installed; FIXUP on a part whose FIXUP "
        "outputs are installed is refused", "FIXUP W5 after its outputs' install rows",
        "PB2 on W1-W10 (W3 installed by install_review_output.py, the rest by fixture rows)",
        rcf != 0 and "OW-40" in txtf, not bad and rcg == 0, str(bad[:2]))
    # ---- A12: the applier ----
    AP = RV / "apply_part_ruling.py"
    base2 = (SPM / "Rev/writer_landed/W2/W2_rows_fx1.jsonl").read_bytes()
    lines = base2.decode().split("\n")
    r0 = json.loads(lines[0])
    r0["boundary_rationale"] = r0["boundary_rationale"].replace("ONCE-TOKEN", "ONCE-TOKEN-CORRECTED", 1)
    mine = ("\n".join([json.dumps(r0, ensure_ascii=False)] + lines[1:])).encode()
    exp = sha(mine)
    def ruling(old, new, expd, verdict="ACCEPT_WITH_CORRECTIONS", part="W2", base=base2):
        return {"book": "Rev", "lane": "PB2", "part": part, "verdict": verdict,
                "rows_file": {"path": "Rev/writer_landed/%s/%s_rows_fx1.jsonl" % (part, part), "sha256": sha(base)},
                "corrections_in_order": ([] if verdict == "ACCEPT" else
                                         [{"n": 1, "row_id": "%s-001" % part, "field": "boundary_rationale",
                                           "old": old, "new": new}]),
                "fixup_orders": [], "expected_rows_sha256_after": expd}
    f0 = put(FX / "ruling_zero.json", json.dumps(ruling("NO-SUCH-TEXT", "X", exp)))
    f2 = put(FX / "ruling_two.json", json.dumps(ruling("TWICE-TOKEN", "X", exp)))
    fd = put(FX / "ruling_digest.json", json.dumps(ruling("ONCE-TOKEN", "ONCE-TOKEN-CORRECTED", "0" * 64)))
    fo = put(FX / "ruling_ok_draft.json", json.dumps(ruling("ONCE-TOKEN", "ONCE-TOKEN-CORRECTED", exp)))
    _, _, jz = run(AP, "--part", "W2", "--ruling", f0)
    _, _, jt = run(AP, "--part", "W2", "--ruling", f2)
    _, _, jg = run(AP, "--part", "W2", "--ruling", fd)
    _, _, jdo = run(AP, "--part", "W2", "--ruling", fo, "--digest-only")
    for p in ("W2", "W6"):
        (SPM / ("Rev/review/accepted/%s_rows.jsonl" % p)).unlink()
    inst_rel = "Rev/review/landed/ruling_PB2_W2.json"
    ib = put(SPM / inst_rel, fo.read_bytes()).read_bytes()
    add_rec([inst("rev_review_pb2_w2_a1", inst_rel, ib)])
    _, _, jok = run(AP, "--part", "W2", "--ruling", SPM / inst_rel)
    try:        # opened by its exact path, as the recorders do; no existence check (E-19)
        (SPM / "Rev/review/accepted/W2_rows.pending.jsonl").read_bytes()
        pend_gone = False
    except FileNotFoundError:
        pend_gone = True
    rcv, txtv, _ = run(SPM / "Rev/writer_lanes/_validate_writer_part_rev.py", SPM / "Rev/writer_landed/W2/W2_rows.jsonl",
                       "--part", "W2")
    arm("A12_applier_match", "the applier refuses a correction whose old matches 0 or 2 times",
        "old 'NO-SUCH-TEXT' (0 matches); old 'TWICE-TOKEN' (2 matches)", "old 'ONCE-TOKEN' (1 match), installed ruling",
        (jz or {}).get("stage") == "match" and jz.get("count") == 0 and (jt or {}).get("stage") == "match"
        and jt.get("count") == 2, (jok or {}).get("stage") in ("validator", None) and (jok or {}).get("result_sha256") == exp,
        "ok-run=%s" % json.dumps(jok)[:200])
    arm("A13_applier_digest", "the applier refuses a wrong expected digest; --digest-only reproduces the harness's own "
        "computation", "expected_rows_sha256_after = 64 zeros", "expected = the harness's independent digest",
        (jg or {}).get("stage") == "digest", (jdo or {}).get("result_sha256") == exp and jdo.get("equals_expected")
        and (jok or {}).get("stage") == "validator" and pend_gone,
        "the pass fixture stops at the validator stage in the mirror (rc of a direct validator run %d: %s); pending "
        "file removed=%s" % (rcv, txtv.strip().splitlines()[-1][:120] if txtv.strip() else "", pend_gone))
    base6 = (SPM / "Rev/writer_landed/W6/W6_rows_fx1.jsonl").read_bytes()
    r6 = SPM / "Rev/review/landed/ruling_PB2_W6.json"
    b6 = put(r6, json.dumps(ruling(None, None, sha(base6), verdict="ACCEPT", part="W6", base=base6))).read_bytes()
    add_rec([inst("rev_review_pb2_w6_a1", "Rev/review/landed/ruling_PB2_W6.json", b6)])
    _, _, ja = run(AP, "--part", "W6", "--ruling", r6)
    put(SPM / "Rev/review/accepted/W6_rows.jsonl", b"other bytes\n")
    _, _, jc = run(AP, "--part", "W6", "--ruling", r6)
    _, _, jx = run(AP, "--part", "W3", "--ruling", SPM / "Rev/review/landed/ruling_PB_W3.json")
    arm("A14_applier_verdicts", "FIXUP is refused; ACCEPT is a byte-exact copy; the accepted target is create-only",
        "the PB W3 ruling (verdict FIXUP); an accepted/W6_rows.jsonl holding other bytes",
        "the PB2 W6 ACCEPT ruling with no accepted file present",
        (jx or {}).get("stage") == "verdict" and (jc or {}).get("stage") == "create_only",
        (ja or {}).get("stage") == "validator" and (ja or {}).get("pending_sha256") == sha(base6),
        "accept-run=%s" % json.dumps(ja)[:160])
    # ======================= lane R1 arms (OW-46: narrow Fable inputs; batched boss rulings) =======================
    import importlib.util
    LR, LD, IN = RV / "append_review_launch_row.py", RV / "append_review_landing_row.py", RV / "install_review_output.py"
    MPE, SPL = RV / "make_part_extract.py", RV / "split_half_ruling.py"
    HA, HB = PARTS[:5], PARTS[5:]
    STATIC = {"L2": ["Rev/Rev_rp.txt", "Rev/Rev_sbl.txt", "Rev/Rev_web_clean.txt", "Rev/pmarks_Rev.json",
                     "Rev/web_greek_offset_map.json", "Rev/rev_web_departures.v1.json", "Rev/tools/rev_lib.py",
                     "../greek_substrate/tools/greek_lib.py", "campaign/REVIEWER_CONTINUATION_CONTRACT.v1.md",
                     "../ERROR_PATTERN_LEDGER.v1.md"],
              "L1F": ["Rev/Rev_rp.txt", "Rev/Rev_web_clean.txt", "Rev/rev_device_inventory.json", "Rev/tools/rev_lib.py",
                      "../greek_substrate/tools/greek_lib.py", "campaign/REVIEWER_CONTINUATION_CONTRACT.v1.md",
                      "../ERROR_PATTERN_LEDGER.v1.md"]}
    SEAMF = {"W4": "Rev/writer_landed/W5/W5_rows.jsonl", "W5": "Rev/writer_landed/W4/W4_rows.jsonl"}
    TPL = {"L2": "BRIEF_L2.template.md", "L1F": "BRIEF_L1F.template.md"}
    TAMPER = {"L2": '_LIB + ("step 2 (', "L1F": '_LIB + ("steps 1, 2 and 7'}
    DROPPED = {}

    def expect(lane, p):
        return (["Rev/writer_landed/%s/%s_rows.jsonl" % (p, p), "Rev/review/extracts/%s_word_study.v1.jsonl" % p]
                + ([SEAMF[p]] if p in SEAMF else []) + STATIC[lane])

    def narrow_arm(aid, lane, parts, build_part):
        ok = []
        for p in parts:
            _, _, jn = run(B, "--lane", lane, "--part", p, "--dry-run")
            _, _, j1 = run(B, "--lane", "L1", "--part", p, "--dry-run")   # today's L2/L1F set is L1's (unchanged, A23)
            got, today, exp = (jn or {}).get("pin_paths"), (j1 or {}).get("pin_paths") or [], expect(lane, p)
            DROPPED["%s %s" % (lane, p)] = [x for x in today if x not in exp]
            ok.append(got == exp and not set(DROPPED["%s %s" % (lane, p)]) & set(got or [])
                      and all(x in today for x in exp if "/extracts/" not in x))
        rc, txt, jb = run(B, "--lane", lane, "--part", build_part)
        body = (RV / ("BRIEF_%s_%s.md" % (lane, build_part))).read_text(encoding="utf-8") if rc == 0 else ""
        ps = body[body.index("## PINNED INPUTS"):body.index("\n## ", body.index("## PINNED INPUTS") + 5)] if body else ""
        absent = bool(ps) and not any("SP\\" + x.replace("/", "\\") in ps for x in DROPPED["%s %s" % (lane, build_part)])
        built = (jb or {}).get("brief_pin_check") == "MATCH" and (jb or {}).get("launch_message_check") == "MATCH"
        put(FX / ("narrow_%s_template.md" % lane), (RV / TPL[lane]).read_text(encoding="utf-8")
            + "\nSee `SP\\Rev\\tools\\TOOLKIT.md`.\n")
        rcf, txtf, _ = run(B, "--lane", lane, "--part", parts[0], "--dry-run", "--template",
                           FX / ("narrow_%s_template.md" % lane))
        tb = put(RV / "build_review_launch_tampered.py", B.read_text(encoding="utf-8").replace(
            TAMPER[lane], '_C["Rev/tools/TOOLKIT.md"] + ("tampered",), ' + TAMPER[lane], 1))
        _, _, jt = run(tb, "--lane", lane, "--part", parts[0], "--dry-run")
        tb.unlink()
        arm(aid, "the exact narrow pin set of %s (OW-46 a): rows, extract, seam row on W4/W5 and the step-opened files "
            "only; every dropped pin absent from the pins and the brief; the built brief and message MATCH" % lane,
            "the %s template naming SP\\Rev\\tools\\TOOLKIT.md; a builder copy whose table re-adds TOOLKIT.md" % lane,
            "%s on %s (dry-run) and %s built" % (lane, ", ".join(parts), build_part),
            rcf != 0 and "outside its PINNED INPUTS" in txtf and (jt or {}).get("pin_paths") != expect(lane, parts[0]),
            all(ok) and absent and built, "ok=%s absent=%s built=%s; %s" % (ok, absent, built, txtf[-120:]))

    narrow_arm("A15_narrow_pins_L2", "L2", ["W3", "W4"], "W3")
    narrow_arm("A16_narrow_pins_L1F", "L1F", ["W7", "W5"], "W5")
    # ---- A17: the extract is deterministic, byte-copied and in range; a tampered extract is refused ----
    xr = MIRROOT / "extract_runs"
    r1, t1, _ = run(MPE, "--part", "W6", xr / "W6_run1.jsonl")
    r2, t2, _ = run(MPE, "--part", "W6", xr / "W6_run2.jsonl")
    b1, b2 = (xr / "W6_run1.jsonl").read_bytes(), (xr / "W6_run2.jsonl").read_bytes()
    prod = set()
    for nm in ("rev_words.v1.jsonl", "rev_lemmas.v1.jsonl"):
        prod |= {x for x in (SPM / "Rev" / "lexical" / nm).read_bytes().split(b"\n") if x}
    ls = [x for x in b1.split(b"\n") if x]
    head, body6 = json.loads(ls[0].decode("utf-8")), ls[1:]
    pw6 = [x for x in json.loads((SPM / "Rev" / "strategy_plan_Rev.json").read_text(encoding="utf-8"))["parts"]
           if x["id"] == "W6"][0]
    s6, e6 = [tuple(int(k) for k in pw6[f].split(":")) for f in ("start", "end")]
    nw = head["counts"]["word_rows"]
    refs = [tuple(int(k) for k in json.loads(x.decode("utf-8"))["ref"].split(".")[1:]) for x in body6[:nw]]
    hdr_ok = ([s["file"] for s in head["sources"]] == ["rev_words.v1.jsonl", "rev_lemmas.v1.jsonl", "MANIFEST.v1.json",
                                                       "strategy_plan_Rev.json", "make_part_extract.py"]
              and head["sources"][0]["sha256"] == LAYER_PIN["rev_words.v1.jsonl"]
              and sorted(head["counts"]["verses_by_witness"]) == ["rp", "sbl"] and head["counts"]["lemma_rows"] > 0)
    det_ok = (r1 == 0 and r2 == 0 and b1 == b2 == (RV / "extracts" / "W6_word_study.v1.jsonl").read_bytes()
              and b"\r" not in b1 and all(x in prod for x in body6) and all(s6 <= r <= e6 for r in refs) and hdr_ok)
    xp = RV / "extracts" / "W3_word_study.v1.jsonl"
    xg = xp.read_bytes()
    put(xp, xg.replace(b'"witness":"rp"', b'"witness":"rq"', 1))
    rcx, txtx, _ = run(B, "--lane", "L2", "--part", "W3", "--dry-run")
    put(xp, xg)
    arm("A17_extract_determinism", "make_part_extract.py is deterministic (two runs byte-equal, equal to the mirror's "
        "extract), LF only, every body line a byte copy of a product line, every word row in the part's range, header "
        "naming its five sources; the builder refuses an extract the layer does not re-make",
        "extracts/W3 with one byte changed, then L2 W3", "W6 extracted twice from the stand-in layer",
        rcx != 0 and "not the extract the installed layer gives now" in txtx, det_ok,
        "rows=%s lemmas=%s bytes=%d; %s" % (nw, head["counts"]["lemma_rows"], len(b1), txtx[-100:]))
    # ---- A18: the extract's refusals; the builder refuses L2/L1F while the layer is not installed ----
    emp = MIRROOT / "empty_layer"
    emp.mkdir(parents=True, exist_ok=True)
    rce, txte, _ = run(MPE, "--part", "W3", "--layer", emp, xr / "W3_empty.jsonl")
    badl = MIRROOT / "bad_layer"
    for nm in LAYER_PIN:
        put(badl / nm, (SPM / "Rev" / "lexical" / nm).read_bytes())
    put(badl / "rev_words.v1.jsonl", (badl / "rev_words.v1.jsonl").read_bytes().replace(b'"witness":"sbl"',
                                                                                         b'"witness":"sbL"', 1))
    rcd, txtd, _ = run(MPE, "--part", "W3", "--layer", badl, xr / "W3_bad.jsonl")
    mp = SPM / "Rev" / "lexical" / "MANIFEST.v1.json"
    mb = mp.read_bytes()
    mp.unlink()
    rcb, txtb, _ = run(B, "--lane", "L2", "--part", "W3", "--dry-run")
    rcb2, txtb2, _ = run(B, "--lane", "L1F", "--part", "W3", "--dry-run")
    put(mp, mb)
    rcp, txtp, jp = run(MPE, "--part", "W3", "--layer", SPM / "Rev" / "lexical", xr / "W3_ok.jsonl")
    arm("A18_extract_refusals", "the extract refuses an absent layer and a product whose digest differs from the "
        "manifest's; the builder refuses L2 and L1F while the layer is not installed",
        "an empty layer folder; a layer copy with one byte of rev_words changed; the mirror layer without MANIFEST",
        "the stand-in layer as installed in the mirror",
        rce == 1 and "absent" in txte and rcd == 1 and "digest" in txtd and rcb != 0 and rcb2 != 0
        and "installed original-language layer" in txtb and "installed original-language layer" in txtb2,
        rcp == 0 and (jp or {}).get("verdict") == "WRITTEN" and (xr / "W3_ok.jsonl").read_bytes() == xg,
        "%s | %s | %s" % (txte[-80:], txtd[-80:], txtb[-80:]))
    # ---- A19: PB half membership and blindness ----
    _, _, ja = run(B, "--lane", "PB", "--half", "A", "--dry-run")
    _, _, jbh = run(B, "--lane", "PB", "--half", "B", "--dry-run")

    def mem(j, H, other):
        pp = (j or {}).get("pin_paths") or []
        return bool(j) and j.get("half_parts") == H and list(j.get("lens_inputs") or {}) == H and all(
            "Rev/writer_landed/%s/%s_rows.jsonl" % (p, p) in pp for p in H) and all(
            "Rev/review/landed/lens_%s_%s.json" % (ln, p) in pp for p in H for ln in j["lens_inputs"][p]) and not any(
            ("/%s/" % p) in x or ("_%s.json" % p) in x for x in pp for p in other)
    rcpa, txtpa, jpa = run(B, "--lane", "PB", "--half", "A")
    bpa = (RV / "BRIEF_PB_A.md").read_text(encoding="utf-8") if rcpa == 0 else ""
    blind_ok = bool(bpa) and all("lens_L2_%s.json" % p in bpa for p in HA) and not any(
        "lens_L1_%s.json" % p in bpa or "lens_L2_%s.json" % p in bpa for p in HB)
    put(FX / "pbh_blind_template.md", (RV / "BRIEF_PBH.template.md").read_text(encoding="utf-8")
        + "\nSee lens_L2_W6.json.\n")
    rcf, txtf, _ = run(B, "--lane", "PB", "--half", "A", "--dry-run", "--template", FX / "pbh_blind_template.md")
    seams_a = [s["part"] for s in (ja or {}).get("seam_rows_carried") or []]
    arm("A19_pb_half_membership", "PB half A rules W1-W5 and half B W6-W10: each part's rows and its landed lens "
        "outputs pinned, nothing of the other half; W4/W5's seam rows carried; a half brief naming the other half's "
        "lens output is refused (blindness)", "the PBH template naming lens_L2_W6.json, rendered for half A",
        "PB --half A and --half B (dry-run), half A built", rcf != 0 and "blindness" in txtf,
        mem(ja, HA, HB) and mem(jbh, HB, HA) and blind_ok and (jbh or {}).get("lens_inputs", {}).get("W7") ==
        ["L1", "L1F", "L2"] and seams_a == ["W5", "W4"], "seams_a=%s blind=%s; %s" % (seams_a, blind_ok, txtf[-100:]))
    # ---- A20: PB refuses --part and a missing --half; the launch recorder agrees ----
    rcx1, txtx1, _ = run(B, "--lane", "PB", "--part", "W3", "--dry-run")
    rcx2, txtx2, _ = run(B, "--lane", "PB", "--dry-run")
    bsa, msa = sha((RV / "BRIEF_PB_A.md").read_bytes()), sha((RV / "launch_message_PB_A.txt").read_bytes())
    rcx3, txtx3, _ = run(LR, "--lane", "PB", "--part", "W3", "--agent-id", "synthetic-agent", "--brief-sha", bsa,
                         "--message-sha", msa, "--expect-before", rec_sha(), "--launched-at", now())
    rcla, txtla, _ = run(LR, "--lane", "PB", "--half", "A", "--agent-id", "synthetic-agent", "--brief-sha", bsa,
                         "--message-sha", msa, "--expect-before", rec_sha(), "--launched-at", now())
    arm("A20_pb_flags", "PB refuses --part and a missing --half (builder and launch recorder); PB --half A builds with "
        "brief pin check and launch message MATCH and records its launch row", "PB --part W3; PB with no scope flag; "
        "the recorder with PB --part W3", "PB --half A built and its launch row appended",
        rcx1 != 0 and "never --part" in txtx1 and rcx2 != 0 and "--half" in txtx2 and rcx3 != 0 and "never --part" in txtx3,
        rcpa == 0 and (jpa or {}).get("brief_pin_check") == "MATCH" and (jpa or {}).get("launch_message_check") == "MATCH"
        and rcla == 0, "%s | %s" % (txtx1[-90:], txtla[-90:]))
    # ---- A21: a half is refused while any of its parts lacks a required landed lens ----
    lp, fp = SPM / "Rev/review/landed/lens_L2_W8.json", SPM / "Rev/review/landed/lens_L1F_W7.json"
    lb8, fb7 = lp.read_bytes(), fp.read_bytes()
    lp.unlink()
    rcm, txtm, _ = run(B, "--lane", "PB", "--half", "B", "--dry-run")
    put(lp, lb8)
    fp.unlink()
    rcm2, txtm2, _ = run(B, "--lane", "PB", "--half", "B", "--dry-run")
    put(fp, fb7)
    rcok, _, _ = run(B, "--lane", "PB", "--half", "B", "--dry-run")
    arm("A21_half_lens_missing", "a PB half is refused while any of its parts lacks a required landed lens (L1, L2, and "
        "L1F where it was launched)", "half B without lens_L2_W8.json; half B without lens_L1F_W7.json",
        "half B with every lens installed", rcm != 0 and "part W8 lacks its landed lens L2" in txtm and rcm2 != 0
        and "part W7 lacks its landed lens L1F" in txtm2, rcok == 0, "%s | %s" % (txtm[-90:], txtm2[-90:]))
    # ---- A22: the splitter writes per-part rulings byte-equal to per-part rulings built from the same sections ----
    rcpb, txtpb, jpb = run(B, "--lane", "PB", "--half", "B")
    bsb, msb = sha((RV / "BRIEF_PB_B.md").read_bytes()), sha((RV / "launch_message_PB_B.txt").read_bytes())
    rcl2, txtl2, _ = run(LR, "--lane", "PB", "--half", "B", "--agent-id", "synthetic-agent", "--brief-sha", bsb,
                         "--message-sha", msb, "--expect-before", rec_sha(), "--launched-at", now())
    att, eid = "rev_review_pb_b_a1", "rev_review_pb_b_a1#e1"
    base = {p: (SPM / "Rev/writer_landed" / p / ("%s_rows.jsonl" % p)).read_bytes() for p in HB}
    w7 = base["W7"].decode("utf-8").split("\n")
    r7 = json.loads(w7[0])
    r7["boundary_rationale"] = r7["boundary_rationale"].replace("ONCE-TOKEN", "ONCE-TOKEN-CORRECTED", 1)
    exp7 = sha(("\n".join([json.dumps(r7, ensure_ascii=False)] + w7[1:])).encode("utf-8"))

    def section(p, verdict, corr=(), orders=(), expd=None):
        return {"attempt_id": att, "execution_id": eid, "book": "Rev", "lane": "PB", "part": p,
                "rows_file": {"path": "Rev/writer_landed/%s/%s_rows.jsonl" % (p, p), "sha256": sha(base[p])},
                "lens_inputs": [], "verdict": verdict, "rulings": [], "corrections_in_order": list(corr),
                "expected_rows_sha256_after": expd, "fixup_orders": list(orders), "dismissed": [],
                "for_fable_end_review": [], "verification": [], "unresolved_uncertainty": [],
                "e19_selfreport": "SYNTHETIC fixture (lane R1 harness)", "limit": "SYNTHETIC"}
    secs = [section("W6", "ACCEPT", expd=sha(base["W6"])),
            section("W7", "ACCEPT_WITH_CORRECTIONS", corr=[{"n": 1, "row_id": "W7-001", "field": "boundary_rationale",
                                                            "old": "ONCE-TOKEN", "new": "ONCE-TOKEN-CORRECTED"}],
                    expd=exp7),
            section("W8", "FIXUP", orders=[{"id": "FX-W8-01", "row_id": "W8-001", "fields": ["device_notes"],
                                            "order": "SYNTHETIC order", "exact_spans": ["SYNTHETIC notes"],
                                            "fact": "SYNTHETIC", "verse": "17:1", "from_findings": ["L1-W8-001"]}]),
            section("W9", "ACCEPT", expd=sha(base["W9"])), section("W10", "ACCEPT", expd=sha(base["W10"]))]
    half = {"attempt_id": att, "execution_id": eid, "book": "Rev", "lane": "PB", "half": "B", "parts": HB,
            "sections": secs, "e19_selfreport": "SYNTHETIC", "limit": "SYNTHETIC"}
    ho = put(FX / "lane_PB_B" / "ruling_PB_B.json", json.dumps(half, ensure_ascii=False, indent=1) + "\n")
    put(FX / "landing_pb_b.json", json.dumps({"schema": "m8_attempt_receipt.v1", "record_kind": "completion",
        "book": "Rev", "attempt_id": att, "amends_execution_id": eid, "outcome": "COMPLETED synthetic fixture",
        "outputs": [{"path": str(ho), "sha256": sha(ho.read_bytes())}]}))
    rcd2, txtd2, _ = run(LD, "--row-file", FX / "landing_pb_b.json", "--expect-before", rec_sha())
    rci, txti, _ = run(IN, "--execution", eid, "--expect-before", rec_sha())
    for p in HB:      # the R0 harness's synthetic per-part PB fixtures of half B give way to the split outputs
        (SPM / ("Rev/review/landed/ruling_PB_%s.json" % p)).unlink()
    hrel = "Rev/review/landed/ruling_PB_B.json"
    good = (SPM / hrel).read_bytes()
    tb4 = put(SPM / hrel, json.dumps(dict(half, sections=secs[:4]), ensure_ascii=False, indent=1) + "\n").read_bytes()
    add_rec([inst(att, hrel, tb4)])
    rcs4, txts4, js4 = run(SPL, "--half", "B", "--expect-before", rec_sha())
    put(SPM / hrel, good)
    rcs, txts, jsp = run(SPL, "--half", "B", "--expect-before", rec_sha())
    rcn, txtn, jn2 = run(SPL, "--half", "B", "--expect-before", rec_sha())
    w10 = SPM / "Rev/review/landed/ruling_PB_W10.json"
    g10 = w10.read_bytes()
    put(w10, g10 + b" ")
    rcc, txtc, jc2 = run(SPL, "--half", "B", "--expect-before", rec_sha())
    put(w10, g10)
    eq = all((SPM / ("Rev/review/landed/ruling_PB_%s.json" % p)).read_bytes()
             == (json.dumps(s, ensure_ascii=False, indent=1) + "\n").encode("utf-8") for p, s in zip(HB, secs))
    ind7 = put(FX / "perpart_W7.json", json.dumps(secs[1], ensure_ascii=False, indent=1) + "\n")
    _, _, jd1 = run(AP, "--part", "W7", "--ruling", SPM / "Rev/review/landed/ruling_PB_W7.json", "--digest-only")
    _, _, jd2 = run(AP, "--part", "W7", "--ruling", ind7, "--digest-only")
    _, _, j9 = run(AP, "--part", "W9", "--ruling", SPM / "Rev/review/landed/ruling_PB_W9.json")
    rp2, tp2, _ = run(B, "--lane", "PB2", "--part", "W8", "--dry-run")
    arm("A22_splitter", "split_half_ruling.py writes each section, create-only, byte-equal to a per-part ruling built "
        "from the same section; the applier gives the same digest on both and accepts the split file's install; PB2 "
        "reads the split FIXUP ruling", "a half ruling with 4 sections (installed); a second split over a per-part file "
        "of other bytes", "the half B ruling installed by receipt and split (W6 ACCEPT, W7 corrected, W8 FIXUP, W9, "
        "W10 ACCEPT)", rcs4 != 0 and (js4 or {}).get("stage") == "sections" and rcc != 0
        and (jc2 or {}).get("stage") == "create_only",
        rcpb == 0 and rcl2 == 0 and rcd2 == 0 and rci == 0 and rcs == 0 and eq and bool((jn2 or {}).get("noop"))
        and (jd1 or {}).get("result_sha256") == (jd2 or {}).get("result_sha256") == exp7
        and (j9 or {}).get("verdict") == "NOOP" and rp2 == 0,
        "split=%s | %s | %s | pb2=%s" % (txts[-80:], txti[-60:], json.dumps(j9)[:80], tp2[-80:]))
    # ---- A23: the lanes R1 does not change render byte-identically under the R0 builder and this one ----
    arm("A23_unchanged_lanes", "L1, FIXUP, RC (W1-W10), L3 (ALL, A, B) and PB2 (W1-W10) render byte-identically under "
        "the installed R0 builder and the R1 builder", "L1F W3, a lane R1 narrows, under both builders",
        "%d renders compared" % len(same), diff_l2, all(x[2] for x in same),
        "differ=%s" % [x[:2] for x in same if not x[2]][:5])
    # ---- A24: the tables R1 must not touch are equal; a tampered copy is caught ----

    def load(path, name):
        spec = importlib.util.spec_from_file_location(name, str(path))
        m = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(m)
        return m

    def tables(m):
        t = {k: getattr(m, k) for k in ("LENS_MODEL", "ROLE", "LINE_NAME", "SEAM", "SEAM_LANES", "CORE", "RUN_TOOLS",
                                        "BINDINGS", "PARTS", "L3_SCOPES", "LANE_TOKENS", "ATTEMPT_FMT", "DELIVERABLE",
                                        "INSTALL_TO", "ROWS_LANDED", "SCR")}
        t["MODEL_LINE"] = sorted([list(k), v] for k, v in m.MODEL_LINE.items())
        t["OTHER_BOOK"] = m.OTHER_BOOK.pattern
        t["VERBATIM"] = {k: v for k, v in m.VERBATIM.items() if k != "PB"}
        t["forbidden"] = {"%s %s" % (ln, q): m.forbidden(ln, q) for ln in m.LANE_TOKENS if ln != "PB"
                          for q in (list(m.L3_SCOPES) if ln == "L3" else m.PARTS)}
        t["ow36_list"] = "six books: 1 Corinthians, John, Romans, Revelation, Hebrews and Matthew." in m.MESSAGE
        return t
    to, tn = tables(load(RV / "build_review_launch_r0.py", "brl_r0")), tables(load(B, "brl_r1"))
    tt = put(RV / "build_review_launch_tampered_tables.py", B.read_text(encoding="utf-8").replace("Dan|Daniel|", "Dan|", 1))
    tx = tables(load(tt, "brl_tampered"))
    tt.unlink()
    dn, dx = sorted(k for k in to if to[k] != tn[k]), sorted(k for k in to if to[k] != tx[k])
    arm("A24_unchanged_tables", "the model mapping (LENS_MODEL, ROLE, MODEL_LINE), the E-65 pattern, the seam tables, "
        "the blindness lists of every lane but PB, the OW-36 list check, the per-part verbatim sets and the shared pin "
        "tables are equal under the R0 and R1 builders", "a builder copy whose E-65 pattern lacks Daniel",
        "the R1 builder", dx == ["OTHER_BOOK"], dn == [], "r1 differs in %s; tampered differs in %s" % (dn, dx))
    ext = {}
    for p in PARTS:
        hl = json.loads((RV / "extracts" / ("%s_word_study.v1.jsonl" % p)).read_bytes().split(b"\n", 1)[0])
        ext[p] = {"bytes": len((RV / "extracts" / ("%s_word_study.v1.jsonl" % p)).read_bytes()), "counts": hl["counts"],
                  "keys_without_lemma_row": len(hl["keys_without_lemma_row"]["value"]),
                  "sha256": sha((RV / "extracts" / ("%s_word_study.v1.jsonl" % p)).read_bytes())}
    res = {"harness": "lane R0 review tooling, amended by lane R1 (OW-46)", "mirror": str(SPM), "arms": ARMS,
           "dropped_pins": DROPPED, "extract_stats_stand_in_layer": ext,
           "all_ok": all(a["ok"] for a in ARMS), "subprocess_runs": len(RUNS),
           "refusing_runs": sum(1 for r in RUNS if r["rc"]), "copied_unpinned_sha256": SEEN}
    put(REVIEW / "harness_result.json", json.dumps(res, ensure_ascii=False, indent=1) + "\n")
    print(json.dumps({"all_ok": res["all_ok"], "arms": [(a["id"], a["ok"]) for a in ARMS],
                      "not_ok": [a for a in ARMS if not a["ok"]]}, ensure_ascii=False)[:3000])


if __name__ == "__main__":
    main()
