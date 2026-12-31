#!/usr/bin/env python3
"""Lane R0 harness: run the Revelation review-round tooling against a mirror tree in OUT/mirror and prove that every
arm can fail. Writes only under OUT (the mirror, OUT/work/fixtures and OUT/review/harness_result.json).

The mirror root is OUT/mirror/M8_fable/sp_durable: the shared _launch_message_check.py requires the COMMON string
"M8_fable\\ERROR_PATTERN_LEDGER.v1.md" in every message, and the builder's ledger path is <mirror M8>/ERROR_PATTERN_LEDGER
.v1.md, so a mirror M8 folder of another name can never MATCH. Byte-exact copies are made only of the files whose use
line allows a copy (plus m8_execution_efficiency.py, which build_launch.py and _launch_message_check.py import; see the
report). Every other input is a SYNTHETIC stand-in written here; the strategy stand-in carries §8, §10 and §11 copied
by script from the pinned strategy, and the plan stand-in carries the pinned plan's parts and parents.
Lane R2 (rev_review_tooling_r2_a1, OW-47 rule 4) adds arms A15-A22 for the word-study extract. The changed files
(build_review_launch.py, make_part_extract.py and the L1, L2 and PB templates) are copied from this harness's own
folder; the unchanged review tools and templates, and lane R0's builder and templates for the byte-identity arms, come
from --baseline, each checked against lane R0's installed digest (after install the orchestrator keeps one byte copy
of lane R0's tooling and names that folder here). The mirror also gets lane X1R's revised layer products (pinned) as a
stand-in layer at SP/Rev/lexical, the staged witnesses Rev_rp.txt and Rev_sbl.txt (pinned; the extract tool checks the
manifest's witness digests against them) in place of the one-line synthetic stand-ins, the ten extracts the mirror's
make_part_extract.py makes from that layer and, for arm A22 only, the ten landed rows files (pinned). Arms that change
the layer, an extract, a witness or the rows in the mirror put each back and check it.
usage: python -B _test_review_tooling_rev.py --baseline DIR"""
import argparse
import ast
import collections
import difflib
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
CHANGED = ["build_review_launch.py", "make_part_extract.py", "BRIEF_L1.template.md", "BRIEF_L2.template.md",
           "BRIEF_PB.template.md"]                       # lane R2's files, from this harness's own folder
UNCHANGED = ["append_review_launch_row.py", "append_review_landing_row.py", "apply_part_ruling.py",
             "install_review_output.py", "BRIEF_L3.template.md", "BRIEF_FIXUP.template.md", "BRIEF_RC.template.md"]
MINE = CHANGED + UNCHANGED
BASELINE_SHA = {   # lane R0's installed review tooling (BRIEF_R2 pins): the unchanged files and the byte-identity reference
    "build_review_launch.py": "97b5bfdd29e551c25f4f3906689d7f861f7f0066e3d7723cc02d3b32fd942bd0",
    "apply_part_ruling.py": "57105b4f03ced1e69e75042683416d29d075ab4ef249a2cd9533e75f0b8b40d6",
    "install_review_output.py": "1e282d713730947e4aff156915512189e26e18b3b0d93b5bd5c057ab889fe55a",
    "append_review_launch_row.py": "da89c118934ec4e81ac23e8b7f51b749bcfdce0b4412ef6a87d3e95b530a2610",
    "append_review_landing_row.py": "768dccb609b60f1f51094a0fc615e43b976755a25e4adc421c1d0a099771ff2b",
    "BRIEF_L1.template.md": "d451c04343c0ee899c8db32d72f93210ca62a893898d59dac208e85d6bda2770",
    "BRIEF_L2.template.md": "182f91a28258f6538d980d21267db17743d1914615e3a2c5f3cd2426d3715a4c",
    "BRIEF_PB.template.md": "43b1c7724c6fbb743d9fe2c2cbcefa1578e40462ca389ca20f8e385510c25aa4",
    "BRIEF_FIXUP.template.md": "582d0af4d67bab68f887dd58a0d81ab2af8200235e2652d7510f7e1d5d063bad",
    "BRIEF_RC.template.md": "ca095c099ececa6252e065743b6ab14d268b1fffe0c27445d754997a827a1878",
    "BRIEF_L3.template.md": "2c3bcc8b0d4192a14c4f04ea38111f95964fed1f3652ab2d7e6dcf0d99a0cc79"}
R0_TPL = {"L1": "BRIEF_L1.template.md", "L1F": "BRIEF_L1.template.md", "L2": "BRIEF_L2.template.md",
          "L3": "BRIEF_L3.template.md", "PB": "BRIEF_PB.template.md", "PB2": "BRIEF_PB.template.md",
          "FIXUP": "BRIEF_FIXUP.template.md", "RC": "BRIEF_RC.template.md"}
LAYER_SRC = REAL.parent / "lexical_substrate" / "derived" / "Rev_X1R"     # a stand-in layer; not the installed one
LAYER_SHA = {"rev_words.v1.jsonl": "18be8aac1fe8bb69cb71a9267acbd9c70b7de76cc86e81c7fe7843e2abc0301d",
             "rev_lemmas.v1.jsonl": "ce328e0a0c46651690cf841365fd7b2b68d1fbc7589fd6ce0661c85f330fc86e",
             "MANIFEST.v1.json": "39ea6a4295c17a9a5fed83e0caa833a18a12bea9f9d036caaceb057fbbb18458"}
WITNESS_SHA = {"Rev_rp.txt": "fd99547277308430ac12d16823daae05aca70b98c7ae0bc6c26e9ee6f6894319",
               "Rev_sbl.txt": "f7dbfab52dd14181e7bc7ecc6344fef4f0cada35e8248510362048dd9626b473"}
REAL_ROWS_SHA = {"W1": "5ca16193a90a074873b56a58138c2aa6fc0f05de8740024ac8716e9fc8bd54d0",
                 "W2": "e0df9368edd03594eeaffa26d6cc305d6b027774ecf28995341ff390e8b53526",
                 "W3": "026d5f8865e28e02c89b8eddc38308326c2cc8df827d373447a05a98fd77ad32",
                 "W4": "00a16dc98635cc5c64ccc4b17c69717d4625e936f08f47db5d4b9041a6237a09",
                 "W5": "f560e0294099c67ca861ccc10261d06b06870ee8fd87fba24cb07a005d73e115",
                 "W6": "f2944f2b2be126482381681f97274ef23845adbd7b189ac6e1b22cc899707936",
                 "W7": "bd314dc22277ad7b6bb473d59c0770ccec19f0fe8fc70174e36b97c5dbc5a629",
                 "W8": "451afa3a3307c50ddd4b36d911d7de9b1012a7a00a8b38c134453c2c8b152481",
                 "W9": "f4613567689e657cc1a5ee9c3217d92477e739366dc2c5fb57d14672ab6534c3",
                 "W10": "a0fb94f416379eb48cf863f73552ec54e6cb1d94fa4bd65ab0bedef72f95e573"}
SEAM_PREFIX = {"W4": "826c6763", "W5": "dd3c15b5"}   # ruling R0B P11: W4's brief carries W5-001, W5's carries W4-011
EXT = "Rev/review/extracts/%s_word_study.v1.jsonl"
WS_NOT_INSTALLED = ("The part's word-study extract is not yet installed (the original-language layer is not installed), "
                    "so no extract is pinned to this lane and it works without one.")   # the builder's line, restated
BASE = None
EXTRACTS, COVERAGE = {}, {}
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
    p = subprocess.run([sys.executable, "-B", str(script), *[str(x) for x in args]], cwd=str(SPM), capture_output=True,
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
    for n in CHANGED:
        put(RV / n, (REVIEW / n).read_bytes())
    for n in UNCHANGED + ["build_review_launch.py"] + sorted(set(R0_TPL.values())):
        b = (BASE / n).read_bytes()
        if sha(b) != BASELINE_SHA[n]:
            raise SystemExit("HARD STOP: baseline %s is not at lane R0's installed digest" % n)
        if n in UNCHANGED:
            put(RV / n, b)
        put(FX / "r0" / n, b)
    for n, want in LAYER_SHA.items():          # lane R2: the stand-in layer, installed in the mirror
        b = (LAYER_SRC / n).read_bytes()
        if sha(b) != want:
            raise SystemExit("HARD STOP: stand-in layer file %s is not at its pinned digest" % n)
        put(SPM / "Rev" / "lexical" / n, b)
    for p, want in REAL_ROWS_SHA.items():      # lane R2: the landed rows, for arm A22 only
        b = (REAL / "Rev" / "writer_landed" / p / ("%s_rows.jsonl" % p)).read_bytes()
        if sha(b) != want:
            raise SystemExit("HARD STOP: the landed rows of %s are not at their pinned digest" % p)
        put(FX / "real_rows" / ("%s_rows.jsonl" % p), b)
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
    for n, want in WITNESS_SHA.items():        # lane R2: the staged witnesses, which the extract tool checks
        b = (REAL / "Rev" / n).read_bytes()
        if sha(b) != want:
            raise SystemExit("HARD STOP: witness %s is not at its pinned digest" % n)
        put(SPM / "Rev" / n, b)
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
    for p in PARTS:                            # lane R2: each part's extract, made from the stand-in layer
        rc, txt, j = run(RV / "make_part_extract.py", "--part", p, SPM / (EXT % p))
        if rc or not j or j.get("verdict") != "WRITTEN":
            raise SystemExit("HARD STOP: the stand-in layer made no extract for %s: %s" % (p, txt[-300:]))
        b = (SPM / (EXT % p)).read_bytes()
        ls = b.split(b"\n")
        hd = json.loads(ls[0].decode("utf-8"))
        nw, nl = hd["counts"]["word_rows"], hd["counts"]["lemma_rows"]
        EXTRACTS[p] = {"bytes": len(b), "sha256": sha(b), "header_bytes": len(ls[0]) + 1, "word_rows": nw,
                       "word_bytes": sum(len(x) + 1 for x in ls[1:1 + nw]), "lemma_rows": nl,
                       "lemma_bytes": sum(len(x) + 1 for x in ls[1 + nw:1 + nw + nl]),
                       "keys_without_lemma_row": len(hd["keys_without_lemma_row"]["value"])}
    add_rec(recs)
    return rows


def win(rel):
    return "SP\\" + rel.replace("/", "\\")


def r0_builder(on):
    """Lane R0's installed builder beside the new one in the mirror, for the byte-identity arms only."""
    p = RV / "build_review_launch_r0.py"
    if on:
        put(p, (FX / "r0" / "build_review_launch.py").read_bytes())
    else:
        p.unlink()


def layer(on):
    a, b = SPM / "Rev" / "lexical", SPM / "Rev" / "lexical_off"
    (b if on else a).rename(a if on else b)


def tamper(p, extra=b"\n"):
    b = p.read_bytes()
    p.write_bytes(b + extra)
    return b


def restore(p, b):
    p.write_bytes(b)
    if p.read_bytes() != b:
        raise SystemExit("HARD STOP: %s was not restored" % p)


def scope_args(lane, q):
    return ["--part", q] if lane != "L3" else ([] if q == "ALL" else ["--half", q])


def pair(lane, q, r0_template=None):
    """The new builder's dry run, and lane R0's builder's dry run on R0's own template unless another is given."""
    _, tn, jn = run(RV / "build_review_launch.py", "--lane", lane, *scope_args(lane, q), "--dry-run")
    _, to, jo = run(RV / "build_review_launch_r0.py", "--lane", lane, *scope_args(lane, q), "--dry-run",
                    "--template", r0_template or (FX / "r0" / R0_TPL[lane]))
    return jn, jo, ("" if jn and jo else (tn + " | " + to)[-200:])


SKIP = {"rendered_sha256", "rendered_bytes", "pins", "word_study_extract"}


def same_report(jn, jo, extra_pins):
    if not jn or not jo:
        return False
    return ({k: v for k, v in jn.items() if k not in SKIP} == {k: v for k, v in jo.items() if k not in SKIP}
            and jn["pins"] == jo["pins"] + extra_pins)


def same_render(jn, jo):
    return bool(jn and jo and jn["rendered_sha256"] == jo["rendered_sha256"])


def ws(j):
    return (j or {}).get("word_study_extract") or {}


def strip_ws(body, part):
    """A brief with the extract's pin row, use line and paragraph taken out, and what was taken, in body order."""
    p = win(EXT % part)
    out, took, blank = [], [], False
    for ln in body.split("\n"):
        if blank and ln == "":
            blank = False
            continue
        blank = False
        if ln.startswith("**The part's word-study extract**"):
            took.append("fill")
            blank = True
        elif ln.startswith("| `%s` |" % p):
            took.append("pin")
        elif ln.startswith("- `%s`:" % p):
            took.append("use")
        else:
            out.append(ln)
    return "\n".join(out), took


ADDED = {"def word_study", "def _extract_tool", "assign LAYER", "assign EXTRACT", "assign EXTRACT_LANES",
         "assign WORD_STUDY_LANES", "assign WS_NOT_INSTALLED", "assign WS_TEXT", "assign WS_USE", "assign WS_WHAT",
         "stmt import importlib.util"}


def top_level(src):
    out = {}
    for i, n in enumerate(ast.parse(src).body):
        if i == 0 and isinstance(n, ast.Expr):
            continue                                    # the module docstring
        if isinstance(n, ast.FunctionDef):
            k = "def " + n.name
        elif isinstance(n, ast.Assign):
            k = "assign " + ", ".join(ast.unparse(x) for x in n.targets)
        else:
            k = "stmt " + ast.unparse(n)
        out[k] = ast.dump(n)
    return out


def builder_delta(new_src, old_src):
    a, b = top_level(new_src), top_level(old_src)

    def main_lines(src):
        return ast.unparse(next(n for n in ast.parse(src).body
                                if isinstance(n, ast.FunctionDef) and n.name == "main")).split("\n")
    d = list(difflib.ndiff(main_lines(old_src), main_lines(new_src)))
    return {"added": sorted(set(a) - set(b)), "removed": sorted(set(b) - set(a)),
            "changed": sorted(k for k in set(a) & set(b) if a[k] != b[k]),
            "main_plus": [x[2:] for x in d if x.startswith("+ ")], "main_minus": [x[2:] for x in d if x.startswith("- ")]}


def delta_ok(dl):
    return (set(dl["added"]) == ADDED and not dl["removed"] and dl["changed"] == ["def main"] and not dl["main_minus"]
            and bool(dl["main_plus"]) and all("ws_" in x or "WORD_STUDY" in x for x in dl["main_plus"]))


def early():
    """Lane R2's comparisons that need the mirror as built (no FIXUP receipt yet): L1, L3, FIXUP and RC against lane
    R0's builder, and L1F, L2 and PB with the layer installed and without it."""
    E = {"identical": [], "pinned": [], "l1f_off": [], "refused_off": []}
    r0_builder(True)
    for lane, scopes in (("L1", PARTS), ("L3", ["ALL", "A", "B"]), ("FIXUP", PARTS), ("RC", PARTS)):
        for q in scopes:
            jn, jo, err = pair(lane, q)
            E["identical"].append({"lane": lane, "scope": q, "layer": "installed", "render": same_render(jn, jo),
                                   "report": same_report(jn, jo, 0), "err": err})
    for lane in ("L1F", "L2", "PB"):
        for q in PARTS:
            jn, jo, err = pair(lane, q)
            E["pinned"].append({"lane": lane, "scope": q, "state": ws(jn).get("state"),
                                "sha_ok": ws(jn).get("sha256") == EXTRACTS[q]["sha256"],
                                "report": same_report(jn, jo, 1), "err": err})
    fx = put(FX / "l1f_not_installed_template.md", (RV / "BRIEF_L1.template.md").read_text(encoding="utf-8").replace(
        "{{WORD_STUDY}}", WS_NOT_INSTALLED + "\n\n"))
    layer(False)
    try:
        for q in PARTS:
            jn, jo, err = pair("L1", q)
            E["identical"].append({"lane": "L1", "scope": q, "layer": "absent", "render": same_render(jn, jo),
                                   "report": same_report(jn, jo, 0), "err": err})
            jn, jo, err = pair("L1F", q, r0_template=fx)
            E["l1f_off"].append({"scope": q, "state": ws(jn).get("state"), "render": same_render(jn, jo),
                                 "report": same_report(jn, jo, 0), "err": err})
            for lane in ("L2", "PB"):
                rc, txt, _ = run(RV / "build_review_launch.py", "--lane", lane, "--part", q, "--dry-run")
                E["refused_off"].append({"lane": lane, "scope": q,
                                         "refused": rc != 0 and "not installed" in txt and "OW-47" in txt})
    finally:
        layer(True)
        r0_builder(False)
    return E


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
    global BASE
    ap = argparse.ArgumentParser()
    ap.add_argument("--baseline", required=True, help="the folder holding lane R0's installed review tooling (byte "
                    "copies), each checked against its pinned digest")
    BASE = Path(ap.parse_args().baseline).resolve()
    for n, want in BASELINE_SHA.items():
        if sha((BASE / n).read_bytes()) != want:
            raise SystemExit("HARD STOP: baseline %s is not at lane R0's installed digest" % n)
    B = RV / "build_review_launch.py"
    rows = build_mirror()
    FX.mkdir(parents=True, exist_ok=True)
    E = early()     # lane R2: while no FIXUP receipt exists; arms A17-A21 read it
    # ---- A1: every lane renders for every part (dry-run), 0 placeholders, 0 missing pins ----
    bad, n = [], 0
    for lane in ("L1", "L1F", "L2", "PB", "FIXUP", "RC"):
        for p in PARTS:
            rc, txt, j = run(B, "--lane", lane, "--part", p, "--dry-run")
            n += 1
            if rc or not j or j["unfilled_placeholders"] or j["missing_pins"]:
                bad.append("%s %s: %s" % (lane, p, txt[-200:]))
    for h in ([], ["--half", "A"], ["--half", "B"]):
        rc, txt, j = run(B, "--lane", "L3", *h, "--dry-run")
        n += 1
        if rc or not j or j["unfilled_placeholders"] or j["missing_pins"]:
            bad.append("L3 %s: %s" % (h, txt[-200:]))
    rc, txt, j = run(B, "--lane", "PB", "--part", "W7", "--dry-run")
    pb7 = j.get("lens_inputs") if j else None
    put(FX / "placeholder_template.md", (RV / "BRIEF_L1.template.md").read_text(encoding="utf-8") + "\n{{NOPE}}\n")
    rcf, txtf, _ = run(B, "--lane", "L1", "--part", "W1", "--dry-run", "--template", FX / "placeholder_template.md")
    arm("A1_render_all", "every lane renders for every part with 0 unfilled placeholders and 0 missing pins (L1, L1F, L2, "
        "PB, FIXUP, RC on W1-W10; L3 on ALL, A, B; PB2 on W1-W10 in A11)",
        "BRIEF_L1 template plus a {{NOPE}} placeholder (OUT/work/fixtures/placeholder_template.md)",
        "the six shipped templates, %d renders" % n, rcf != 0 and "unfilled placeholder" in txtf,
        not bad and pb7 == ["L1", "L1F", "L2"], "failures=%s; PB W7 lens_inputs=%s" % (bad[:3], pb7))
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
    # ======== lane R2 (OW-47 rule 4): the word-study extract ========
    T = RV / "make_part_extract.py"
    inst1 = (SPM / (EXT % "W1")).read_bytes()
    # ---- A15: the extract is deterministic ----
    d15 = MIRROOT / "a15"
    _, _, j1 = run(T, "--part", "W1", d15 / "W1_run1.jsonl")
    _, _, j2 = run(T, "--part", "W1", d15 / "W1_run2.jsonl")
    _, _, jno = run(T, "--part", "W1", SPM / (EXT % "W1"))
    b1, b2 = (d15 / "W1_run1.jsonl").read_bytes(), (d15 / "W1_run2.jsonl").read_bytes()
    hd = json.loads(b1.split(b"\n", 1)[0].decode("utf-8"))
    plan = json.loads((SPM / "Rev/strategy_plan_Rev.json").read_text(encoding="utf-8"))
    p1 = next(x for x in plan["parts"] if x["id"] == "W1")
    want_src = {n: sha((SPM / "Rev" / "lexical" / n).read_bytes()) for n in LAYER_SHA}
    want_src.update({"strategy_plan_Rev.json": sha((SPM / "Rev/strategy_plan_Rev.json").read_bytes()),
                     "make_part_extract.py": sha(T.read_bytes())}, **WITNESS_SHA)
    src_ok = ({s["file"]: s["sha256"] for s in hd["sources"]} == want_src and len(hd["sources"]) == len(want_src))
    rng_ok = (hd["verse_range"]["start"] == "Rev." + p1["start"].replace(":", ".")
              and hd["verse_range"]["end"] == "Rev." + p1["end"].replace(":", "."))
    wc_ok = (hd["witness_check"]["tier"] == "MEASURED"
             and sorted(x["file"] for x in hd["witness_check"]["value"]) == sorted(WITNESS_SHA))
    clk = put(RV / "make_part_extract_clock.py", T.read_text(encoding="utf-8").replace(
        '"book": "Rev", "part": part,', '"book": "Rev", "part": part, "clock": __import__("time").time_ns(),', 1))
    run(clk, "--part", "W1", d15 / "clock_run1.jsonl")
    run(clk, "--part", "W1", d15 / "clock_run2.jsonl")
    clk.unlink()
    c1, c2 = (d15 / "clock_run1.jsonl").read_bytes(), (d15 / "clock_run2.jsonl").read_bytes()
    rng = [(x["id"], tuple(int(n) for n in x["start"].split(":")), tuple(int(n) for n in x["end"].split(":")))
           for x in plan["parts"]]
    nowhere, many, total = collections.Counter(), 0, 0
    for ln in (SPM / "Rev/lexical/rev_words.v1.jsonl").read_bytes().split(b"\n"):
        if not ln.strip():
            continue
        w = json.loads(ln.decode("utf-8"))
        total += 1
        cv = tuple(int(n) for n in w["ref"].split(".")[1:])
        hits = [i for i, s, e in rng if s <= cv <= e]
        if not hits:
            nowhere[w["witness"] + ":" + w["ref"]] += 1
        many += len(hits) > 1
    COVERAGE.update({"tier": "MEASURED", "how": "the harness's own reading of the stand-in layer's word rows against "
                     "the plan's ten part ranges", "layer_word_rows": total,
                     "sum_extract_word_rows": sum(v["word_rows"] for v in EXTRACTS.values()),
                     "rows_in_no_part": dict(sorted(nowhere.items())), "rows_in_two_parts": many})
    arm("A15_extract_determinism", "make_part_extract.py gives byte-equal output on two runs, equal to the installed "
        "extract (NOOP on a re-run onto it); LF only; the header names every source file at its digest (words, lemmas, "
        "manifest, plan, tool, both witnesses), the part's verse range and a MEASURED witness check",
        "a tool copy that writes a clock into its header, run twice (mirror a15/clock_run*.jsonl)",
        "the shipped tool on part W1, run twice", c1 != c2,
        b1 == b2 == inst1 and (jno or {}).get("verdict") == "NOOP" and b"\r" not in b1 and src_ok and rng_ok and wc_ok,
        "src_ok=%s rng_ok=%s wc_ok=%s rerun=%s coverage=%s" % (src_ok, rng_ok, wc_ok, (jno or {}).get("verdict"),
                                                               json.dumps(COVERAGE)[:220]))
    # ---- A16: the extract tool's refusals ----
    d16 = MIRROOT / "a16"
    _, _, jnl = run(T, "--part", "W1", "--layer", MIRROOT / "no_layer_here", d16 / "no_layer.jsonl")
    pw = SPM / "Rev/lexical/rev_words.v1.jsonl"
    keep = tamper(pw)
    _, _, jld = run(T, "--part", "W1", d16 / "layer_digest.jsonl")
    restore(pw, keep)
    pr = SPM / "Rev/Rev_rp.txt"
    keep = tamper(pr)
    _, _, jwd = run(T, "--part", "W1", d16 / "witness_digest.jsonl")
    restore(pr, keep)
    _, _, jok = run(T, "--part", "W1", d16 / "ok.jsonl")
    rs = lambda j: str((j or {}).get("reason"))  # noqa: E731
    arm("A16_extract_refusals", "the extract tool refuses an absent layer, a layer file whose digest differs from the "
        "manifest's, and a witness file whose digest differs from the manifest's",
        "--layer at a folder never made; rev_words.v1.jsonl with one byte appended; Rev_rp.txt with one byte appended",
        "the stand-in layer and the staged witnesses as pinned (part W1 into a new file)",
        (jnl or {}).get("verdict") == "REFUSED" and "absent" in rs(jnl) and (jld or {}).get("verdict") == "REFUSED"
        and "differs from the manifest" in rs(jld) and (jwd or {}).get("verdict") == "REFUSED"
        and "witness Rev_rp.txt" in rs(jwd),
        (jok or {}).get("verdict") == "WRITTEN" and (d16 / "ok.jsonl").read_bytes() == inst1,
        "%s | %s | %s" % (rs(jnl)[:80], rs(jld)[:90], rs(jwd)[:120]))
    # ---- A17: L2, PB and PB2 pin the extract; refused without the layer and with a mismatched extract ----
    r0_builder(True)
    pb2 = []
    for q in PARTS:
        jn, jo, err = pair("PB2", q)
        pb2.append({"lane": "PB2", "scope": q, "state": ws(jn).get("state"),
                    "sha_ok": ws(jn).get("sha256") == EXTRACTS[q]["sha256"], "report": same_report(jn, jo, 1),
                    "err": err})
    r0_builder(False)
    layer(False)
    try:
        off2 = [(q, run(B, "--lane", "PB2", "--part", q, "--dry-run")) for q in PARTS]
    finally:
        layer(True)
    off2 = [{"lane": "PB2", "scope": q, "refused": r[0] != 0 and "not installed" in r[1] and "OW-47" in r[1]}
            for q, r in off2]
    p6 = SPM / (EXT % "W6")
    keep = tamper(p6, b'{"SYNTHETIC": "one row appended"}\n')
    mism = {ln: run(B, "--lane", ln, "--part", "W6", "--dry-run") for ln in ("L2", "PB", "PB2", "L1F")}
    restore(p6, keep)
    away = p6.with_name(p6.name + ".away")
    p6.rename(away)
    gone = {ln: run(B, "--lane", ln, "--part", "W6", "--dry-run") for ln in ("L2", "PB", "PB2", "L1F")}
    away.rename(p6)
    keep = tamper(pw)
    lyr = run(B, "--lane", "PB2", "--part", "W1", "--dry-run")
    restore(pw, keep)
    psb = SPM / "Rev/Rev_sbl.txt"
    keep = tamper(psb)
    wit = run(B, "--lane", "L2", "--part", "W1", "--dry-run")
    restore(psb, keep)
    on3 = [x for x in E["pinned"] if x["lane"] in ("L2", "PB")] + pb2
    f17 = (all(x["refused"] for x in E["refused_off"] + off2) and len(E["refused_off"] + off2) == 30
           and all(r[0] != 0 and "differs from the extract" in r[1] for r in mism.values())
           and all(r[0] != 0 and "not installed (no file)" in r[1] for r in gone.values())
           and lyr[0] != 0 and "differs from the manifest" in lyr[1] and wit[0] != 0 and "witness Rev_sbl.txt" in wit[1])
    p17 = len(on3) == 30 and all(x["state"] == "pinned" and x["sha_ok"] and x["report"] for x in on3)
    arm("A17_extract_lanes", "L2, PB and PB2 pin the part's extract by digest on every part, every other report field "
        "as lane R0's builder gives it; refused without the layer, with a mismatched or absent extract, and when a layer "
        "file or a witness differs from the manifest",
        "layer folder renamed away (L2, PB, PB2 on W1-W10); W6's extract with a row appended, then absent (L2, PB, PB2, "
        "L1F); rev_words.v1.jsonl with a byte appended (PB2 W1); Rev_sbl.txt with a byte appended (L2 W1)",
        "the stand-in layer and the ten extracts made from it (L2, PB, PB2 on W1-W10)", f17, p17,
        "not ok=%s | mism=%s | lyr=%s | wit=%s" % (
            [x for x in on3 if not (x["state"] == "pinned" and x["sha_ok"] and x["report"])][:2],
            mism["L2"][1][-80:], lyr[1][-80:], wit[1][-80:]))
    # ---- A18: L1F with and without the layer ----
    nows = put(FX / "l1_without_word_study.md", (RV / "BRIEF_L1.template.md").read_text(encoding="utf-8").replace(
        "{{WORD_STUDY}}", ""))
    rcn, txtn, _ = run(B, "--lane", "L1F", "--part", "W6", "--dry-run", "--template", nows)
    l1f_on = [x for x in E["pinned"] if x["lane"] == "L1F"]
    arm("A18_l1f_layer", "L1F pins the extract as L2 does when the layer is installed; without the layer its brief is "
        "lane R0's L1F brief plus exactly the one not-installed line; with the layer installed a mismatched or absent "
        "extract is refused, and an L1 template without {{WORD_STUDY}} is refused",
        "W6's extract with a row appended, then absent (layer installed); the L1 template less {{WORD_STUDY}} "
        "(OUT/work/fixtures/l1_without_word_study.md)",
        "L1F on W1-W10 with the layer (pinned) and without it (digest equal to lane R0's builder on the L1 template with "
        "the one line in place of the placeholder)",
        mism["L1F"][0] != 0 and gone["L1F"][0] != 0 and rcn != 0 and "exactly once" in txtn,
        len(l1f_on) == 10 and len(E["l1f_off"]) == 10
        and all(x["state"] == "pinned" and x["sha_ok"] and x["report"] for x in l1f_on)
        and all(x["state"] == "not_installed" and x["render"] and x["report"] for x in E["l1f_off"])
        and "\n" not in WS_NOT_INSTALLED,
        "off not ok=%s | on not ok=%s | %s" % ([x for x in E["l1f_off"] if not (x["render"] and x["report"])][:2],
                                              [x for x in l1f_on if not x["report"]][:2], txtn[-80:]))
    # ---- A19: L1, L3, FIXUP and RC render byte-identical to lane R0's builder ----
    r0_builder(True)
    bad_r0 = put(FX / "r0_L1_one_byte_added.md", (FX / "r0" / "BRIEF_L1.template.md").read_text(
        encoding="utf-8").replace("## PINNED INPUTS", "## PINNED  INPUTS", 1))
    jn, jo, _ = pair("L1", "W1", r0_template=bad_r0)
    r0_builder(False)
    ide = E["identical"]
    arm("A19_unchanged_briefs", "L1 (W1-W10, with the layer installed and without it), L3 (ALL, A, B), FIXUP (W1-W10) "
        "and RC (W1-W10) render byte-identical to lane R0's installed builder on its own templates, with equal reports",
        "lane R0's builder on its L1 template with one byte added (OUT/work/fixtures/r0_L1_one_byte_added.md), L1 W1",
        "%d dry-run renders, each against lane R0's builder in the same mirror state" % len(ide),
        jn is not None and jo is not None and not same_render(jn, jo),
        len(ide) == 43 and all(x["render"] and x["report"] for x in ide),
        str([x for x in ide if not (x["render"] and x["report"])][:2]))
    # ---- A20: written briefs carry the pin; the shared checks MATCH; nothing else changed ----
    r0_builder(True)
    w20 = []
    for lane in ("L2", "L1F", "PB", "PB2"):
        fxt = put(FX / ("ws_removed_" + R0_TPL[lane]), (RV / R0_TPL[lane]).read_text(encoding="utf-8").replace(
            "{{WORD_STUDY}}", ""))
        for q in PARTS:
            _, _, jo = run(RV / "build_review_launch_r0.py", "--lane", lane, "--part", q, "--dry-run", "--template", fxt)
            rc, txt, jw = run(B, "--lane", lane, "--part", q)
            body = (RV / ("BRIEF_%s_%s.md" % (lane, q))).read_bytes().decode("utf-8") if rc == 0 else ""
            st, took = strip_ws(body, q)
            w20.append({"lane": lane, "scope": q, "rc": rc, "pin_check": (jw or {}).get("brief_pin_check"),
                        "msg_check": (jw or {}).get("launch_message_check"),
                        "pin_row": ("| `%s` | `%s` |" % (win(EXT % q), EXTRACTS[q]["sha256"])) in body, "took": took,
                        "rest_equal": bool(jo) and sha(st.encode("utf-8")) == jo["rendered_sha256"],
                        "err": "" if rc == 0 else txt[-160:]})
    r0_builder(False)
    ok20 = [x for x in w20 if x["rc"] == 0 and x["pin_check"] == "MATCH" and x["msg_check"] == "MATCH"
            and x["pin_row"] and x["took"] == ["pin", "use", "fill"] and x["rest_equal"]]
    b6 = (RV / "BRIEF_L2_W6.md").read_bytes()
    badb = put(RV / "BRIEF_L2_W6_bad_extract_digest.md", b6.replace(EXTRACTS["W6"]["sha256"].encode(), b"0" * 64))
    rcb, txtb, jb = run(SPM / "campaign/_brief_pin_check.py", "--brief", badb)
    badb.unlink()
    ctl = put(RV / "BRIEF_L2_W6_control_same_bytes.md", b6)      # control: the same bytes under a fixture name
    rcc, txtc, jc = run(SPM / "campaign/_brief_pin_check.py", "--brief", ctl)
    ctl.unlink()
    tt = {n: ((RV / n).read_text(encoding="utf-8").replace("{{WORD_STUDY}}", ""),
              (FX / "r0" / n).read_text(encoding="utf-8"))
          for n in ("BRIEF_L1.template.md", "BRIEF_L2.template.md", "BRIEF_PB.template.md")}
    l2d = [x for x in difflib.ndiff(tt["BRIEF_L2.template.md"][1].split("\n"), tt["BRIEF_L2.template.md"][0].split("\n"))
           if x[:2] in ("+ ", "- ")]
    tpl_ok = (tt["BRIEF_L1.template.md"][0] == tt["BRIEF_L1.template.md"][1]
              and tt["BRIEF_PB.template.md"][0] == tt["BRIEF_PB.template.md"][1] and len(l2d) == 2
              and l2d[0].startswith("- 7. ") and "no morphology layer is staged" in l2d[0]
              and l2d[1].startswith("+ 7. ") and "(OW-18)" in l2d[1] and "morphology layer" not in l2d[1])
    arm("A20_extract_briefs", "written L2, L1F, PB and PB2 briefs on W1-W10 carry the extract's pin row at its digest, "
        "its use line and its paragraph; the shared brief pin check and launch-message check (exact OW-36 list) say "
        "MATCH; with those three lines taken out each brief equals lane R0's builder's render of the same template less "
        "{{WORD_STUDY}}; the L1 and PB templates differ from lane R0's only by the placeholder, L2 also by the step-7 line",
        "BRIEF_L2_W6.md with the extract's digest replaced by 64 zeros, given to the shared brief pin check (its "
        "verdict must not be MATCH and its output must name the extract; a same-bytes copy is the control)",
        "%d briefs written in the mirror; the same-bytes control copy MATCHes" % len(w20),
        (jb or {}).get("verdict") not in (None, "MATCH") and "W6_word_study.v1.jsonl" in txtb,
        len(ok20) == 40 and tpl_ok and (jc or {}).get("verdict") == "MATCH",
        "tpl_ok=%s bad-brief=%s | not ok=%s" % (tpl_ok, json.dumps(jb)[:160] if jb else txtb[-160:],
                                                [x for x in w20 if x not in ok20][:2]))
    # ---- A21: the rest of the builder, the model mapping, the blindness lists and the OW-36 guard ----
    new_src = B.read_text(encoding="utf-8")
    old_src = (FX / "r0" / "build_review_launch.py").read_text(encoding="utf-8")
    dl = builder_delta(new_src, old_src)
    bad_src = new_src.replace('names += ["CYCLE_STATE", "launch_message_", REC.name]',
                              'names += ["launch_message_", REC.name]', 1)
    dlb = builder_delta(bad_src, old_src)
    reps = E["identical"] + E["pinned"] + pb2
    guard = [k for k in top_level(new_src) if "six books: 1 Corinthians, John, Romans, Revelation, Hebrews and Matthew."
             in k and k in top_level(old_src)]
    arm("A21_unchanged_core", "against lane R0's builder (AST): every top-level constant, statement and function is "
        "unchanged except main, which only gains the extract lines, and the added names are the extract's alone, so "
        "LENS_MODEL, ROLE, MODEL_LINE, forbidden() (the blindness lists), seam_context(), OTHER_BOOK (E-65) and the OW-36 "
        "guard stand as installed; dry-run reports of L1, L1F, L2, L3, PB, PB2, FIXUP and RC on every scope equal lane "
        "R0's apart from the extract (per-part PB lens inputs, model and model line, seam rows, targets)",
        "a builder copy whose forbidden() drops CYCLE_STATE", "the shipped builder",
        bad_src != new_src and not delta_ok(dlb) and "def forbidden" in dlb["changed"],
        delta_ok(dl) and len(guard) == 1 and len(reps) == 83 and all(x["report"] for x in reps),
        "added=%s changed=%s main+=%d main-=%d bad.changed=%s" % (dl["added"], dl["changed"], len(dl["main_plus"]),
                                                                  len(dl["main_minus"]), dlb["changed"]))
    # ---- A22: the landed rows of W1-W10 ----
    rowp = "Rev/writer_landed/%s/%s_rows.jsonl"
    syn = {p: (SPM / (rowp % (p, p))).read_bytes() for p in PARTS}
    for p in PARTS:
        put(SPM / (rowp % (p, p)), (FX / "real_rows" / ("%s_rows.jsonl" % p)).read_bytes())
    r0_builder(True)
    rr = []
    try:
        for lane, scopes, xp in (("L1", PARTS, 0), ("L3", ["ALL", "A", "B"], 0), ("L2", PARTS, 1), ("L1F", PARTS, 1)):
            for q in scopes:
                jn, jo, err = pair(lane, q)
                rr.append({"lane": lane, "scope": q, "render": same_render(jn, jo) if xp == 0 else
                           ws(jn).get("state") == "pinned", "report": same_report(jn, jo, xp),
                           "seam": [s["line_sha256"][:8] for s in (jn or {}).get("seam_rows_carried", [])], "err": err})
        w5 = (FX / "real_rows" / "W5_rows.jsonl").read_bytes().decode("utf-8").split("\n")
        r1 = json.loads(w5[0])
        r1["span"] = r1["span"].replace("Rev.8.6-", "Rev.8.7-", 1)
        put(SPM / (rowp % ("W5", "W5")), "\n".join([json.dumps(r1, ensure_ascii=False)] + w5[1:]))
        rcs, txts, _ = run(B, "--lane", "L2", "--part", "W4", "--dry-run")
    finally:
        r0_builder(False)
        for p in PARTS:
            put(SPM / (rowp % (p, p)), syn[p])
    seam_ok = all(x["seam"] == [SEAM_PREFIX[x["scope"]]] for x in rr
                  if x["lane"] != "L3" and x["scope"] in SEAM_PREFIX)
    arm("A22_landed_rows", "with the landed rows of W1-W10 in the mirror: L1 and L3 render byte-identical to lane R0's "
        "builder; L2 and L1F pin the extract with every other report field equal; the W4 and W5 briefs carry the seam "
        "rows whose line digests ruling R0B P11 names (W5-001 826c6763..., W4-011 dd3c15b5...)",
        "the landed W5 rows with the first row's span opened at 8:7 (L2 W4)",
        "the ten landed rows files at their pinned digests", rcs != 0 and "opens at 8:6" in txts,
        len(rr) == 33 and all(x["render"] and x["report"] for x in rr) and seam_ok,
        "seam=%s | not ok=%s | %s" % ([(x["lane"], x["scope"], x["seam"]) for x in rr if x["scope"] in SEAM_PREFIX
                                       and x["lane"] != "L3"], [x for x in rr if not (x["render"] and x["report"])][:2],
                                      txts[-80:]))
    res = {"harness": "lane R0 review tooling, with lane R2's word-study extract arms (OW-47 rule 4)",
           "mirror": str(SPM), "arms": ARMS, "baseline": str(BASE), "baseline_sha256": BASELINE_SHA,
           "stand_in_layer_sha256": LAYER_SHA, "witness_sha256": WITNESS_SHA, "landed_rows_sha256": REAL_ROWS_SHA,
           "extracts": EXTRACTS, "coverage": COVERAGE,
           "all_ok": all(a["ok"] for a in ARMS), "subprocess_runs": len(RUNS),
           "refusing_runs": sum(1 for r in RUNS if r["rc"]), "copied_unpinned_sha256": SEEN}
    put(REVIEW / "harness_result.json", json.dumps(res, ensure_ascii=False, indent=1) + "\n")
    print(json.dumps({"all_ok": res["all_ok"], "arms": [(a["id"], a["ok"]) for a in ARMS],
                      "not_ok": [a for a in ARMS if not a["ok"]]}, ensure_ascii=False)[:3000])


if __name__ == "__main__":
    main()
