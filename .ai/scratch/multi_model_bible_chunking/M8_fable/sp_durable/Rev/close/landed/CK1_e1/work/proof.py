"""CK1 proof harness. Builds OUT/mirror from exact-path byte copies (no listing, no glob), overlays OUT/install by an explicit
list, runs every generator twice, the shared close tools on the mirror, dry brief builds, refusal cases, the make_merged_lanes
patch proof (Revelation and Romans), and the closer's dry run. Writes OUT/work/proof_results.json. Never writes under SP."""
import hashlib, json, os, shutil, subprocess, sys
from pathlib import Path

SP = Path(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable")
OUT = Path(r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_p0\lane_CK1")
INST, WORK = OUT / "install", OUT / "work"
M = OUT / (sys.argv[1] if len(sys.argv) > 1 else "mirror") / "M8_fable"
MSP = M / "sp_durable"
PY = sys.executable
TMP = WORK / "tmp"
TMP.mkdir(parents=True, exist_ok=True)
ENV = dict(os.environ, PYTHONDONTWRITEBYTECODE="1", PYTHONUTF8="1", PYTHONIOENCODING="utf-8", TEMP=str(TMP), TMP=str(TMP), TMPDIR=str(TMP))
R = {"copied": [], "copy_failed": [], "stubs": [], "fixtures": [], "steps": {}, "refusals": [], "twice": {}}


def sha(b):
    return hashlib.sha256(b).hexdigest()


def run(args, cwd=MSP):
    p = subprocess.run([PY, "-B"] + [str(a) for a in args], cwd=str(cwd), capture_output=True, text=True, encoding="utf-8", errors="replace", env=ENV)
    return p.returncode, (p.stdout or ""), (p.stderr or "")


def tail(s, n=600):
    s = s.strip()
    return s[-n:]


def copy(rel, root_src=SP, root_dst=MSP):
    src, dst = root_src / rel, root_dst / rel
    try:
        b = src.read_bytes()
    except OSError as e:
        R["copy_failed"].append({"path": rel, "error": type(e).__name__})
        return None
    dst.parent.mkdir(parents=True, exist_ok=True)
    dst.write_bytes(b)
    R["copied"].append({"path": rel, "sha256": sha(b), "bytes": len(b), "to": str(root_dst)[-40:]})
    return b


def stub(path, what):
    path.parent.mkdir(parents=True, exist_ok=True)
    data = ("MIRROR STUB written by CK1; not the real file (%s). Its digest in any dry brief is the stub's.\n" % what).encode("utf-8")
    path.write_bytes(data)
    R["stubs"].append({"path": str(path.relative_to(M)), "why": what})


def fixture(path, data, what):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(data)
    R["fixtures"].append({"path": str(path.relative_to(M)), "why": what, "sha256": sha(data)})


# ---------------------------------------------------------------- mirror ----------------------------------------------------
CAMPAIGN = ["_close_book.py", "_make_close_params.py", "_build_landed_manifest.py", "gen_fable_end_packet.py", "_test_close_book_gates.py",
            "_book_close_status_ow12.py", "grader_models.v3.json", "gen_grader_models_v3.py", "_cwo_parity.py", "REVIEWER_CONTINUATION_CONTRACT.v1.md",
            "m8_execution_efficiency.py", "_brief_pin_check.py", "_launch_message_check.py", "_inflight_pin_guard.py", "eol_digest_corrections.v1.jsonl"]
KIT = ["README.md", "close_kit_lanes.v1.json", "make_close_lanes.py", "make_merged_lanes.py", "add_close_lane.py", "install_close_outputs.py",
       "land_merged_lanes.py", "ruling_duties.py", "retain_scratch_outputs.py", "build_lf_support_sample.py", "set_spec_text.py", "task_D1.md",
       "task_D2.md", "task_D3.md", "task_D5.md", "task_MERGED.md"]
for n in CAMPAIGN:
    copy("campaign/" + n)
for n in KIT:
    copy("campaign/close_kit/" + n)
REV = ["rows_v1_final.jsonl", "rows_v1_final.manifest.json", "rows_v1_final.jsonl.validator_report.json", "verse_inventory.json", "book_strategy_Rev.md",
       "rev_phase0_attempt_receipts.jsonl", "rev_writer_attempt_receipts.jsonl", "review/rev_review_attempt_receipts.jsonl", "review/rev_boss_audit.v1.json",
       "fable_end_review/routed_items.v1.jsonl", "close/close_spec.v1.json", "close/close_params.v1.json", "close/reviewed_book_joined.v1.jsonl",
       "close/reviewed_book_joined.v1.manifest.json", "close/reviewed_book_changes.v1.json", "close/gen_reviewed_book_joined_rev.py",
       "close/gen_row_id_crosswalk_rev.py", "close/row_id_crosswalk.v1.json", "cwo/cwo_parity.rows_v1_final.json", "review/cwo_sweep_rev.py",
       "review/landed/fixup_W3_changes.json", "review/landed/fixup_W5_changes.json", "review/coverage/confirm_WBF.json",
       "review/coverage/confirm_WBF_followup.json", "Rev_rp.txt", "Rev_sbl.txt", "Rev_web_clean.txt", "pmarks_Rev.json", "rev_device_inventory.json",
       "phase0_lanes/build_launch.py"]
for n in REV:
    copy("Rev/" + n)
params = json.loads((SP / "Rev/close/close_params.v1.json").read_bytes().decode("utf-8"))["constants"]
for n in params["CWO"]["rulings"]:
    copy("Rev/" + n)
R["steps"]["gen_static_first"] = {"rc": run([WORK / "gen_static.py", INST], cwd=WORK)[0]}
static = json.loads((INST / "Rev/close/lane_params.v1.json").read_bytes().decode("utf-8"))
for n in static["rulings"]:
    copy(n)
SEEN = set()
for L in ("L1", "L1F"):
    for i in range(1, 11):
        b = copy("Rev/review/landed/lens_%s_W%d.json" % (L, i))
        if b:
            rf = json.loads(b.decode("utf-8"))["rows_file"]["path"].replace("\\", "/")
            rel = rf[rf.index("sp_durable/") + 11:] if "sp_durable/" in rf else rf
            if rel not in SEEN:
                SEEN.add(rel)
                copy(rel)
copy("ERROR_PATTERN_LEDGER.v1.md", SP.parent, M)
for n, what in (("CAMPAIGN_CLOSE_GATE.v1.md", "M8-root file outside CK1's read scope"), ("METHOD_PROPOSER_BRIEF.md", "M8-root file outside CK1's read scope"),
                ("BIBLE_CHUNKING_METHOD.v10.md", "M8-root file outside CK1's read scope; v10 is INFERRED"),
                ("method_change_proposals.v1.jsonl", "M8-root file outside CK1's read scope")):
    stub(M / n, what)
for n in ("Dan/scholar_record/gen_scholar_record.py", "Dan/scholar_record/check_scholar_record.py", "Dan/scholar_record/DANIEL_SCHOLAR_RECORD.v1.md",
          "Dan/deliverables/gen_atlas_rows.py", "Dan/deliverables/check_atlas_rows.py", "Dan/deliverables/gen_sidecars.py", "Dan/deliverables/README.md"):
    stub(MSP / n, "a Daniel template of form; SP/Dan is outside CK1's read scope")
# Romans inputs of the make_merged_lanes equivalence proof (named by exact path in the pinned Rom/close/merged_params.v1.json)
romp = json.loads((SP / "Rom/close/merged_params.v1.json").read_bytes().decode("utf-8"))
for n in ["Rom/close/merged_params.v1.json", "Rom/close/close_lanes.v1.json", "Rom/rows_v1_final.jsonl", romp["scholar_record"], romp["feed"],
          romp["task_addendum"]] + romp["ruling_files"]:
    copy(n)

# ---------------------------------------------------------------- static install files, twice ---------------------------------
rc1, o1, e1 = run([WORK / "gen_static.py", INST], cwd=WORK)
rc2, o2, e2 = run([WORK / "gen_static.py", WORK / "static_rerun" / "install"], cwd=WORK)
STATIC = ["Rev/close/close_lanes.v1.json", "Rev/close/lane_params.v1.json"]
R["twice"]["gen_static.py"] = all((INST / f).read_bytes() == (WORK / "static_rerun" / "install" / f).read_bytes() for f in STATIC) and \
    (OUT / "close_spec_pairs.json").read_bytes() == (WORK / "static_rerun" / "close_spec_pairs.json").read_bytes()
INSTALL = STATIC + ["Rev/review/BRIEF_CLOSE.template.md", "Rev/review/build_close_launch_rev.py", "Rev/review/append_close_row_rev.py",
                    "Rev/review/task_MERGED_rev_addendum.md", "Rev/close/gen_support_sample_rev.py", "Rev/close/gen_close_evidence_rev.py",
                    "Rev/close/gen_merged_params_rev.py"]
for f in INSTALL:
    copy(f, INST, MSP)

# ---------------------------------------------------------------- close spec revision (set_spec_text on the mirror) -----------
spec_before = sha((MSP / "Rev/close/close_spec.v1.json").read_bytes())
rc, o, e = run(["campaign/close_kit/set_spec_text.py", "--spec", "Rev/close/close_spec.v1.json", "--expect-before", spec_before, "--pairs", OUT / "close_spec_pairs.json", "--dry-run"])
R["steps"]["set_spec_text_dry"] = {"rc": rc, "out": tail(o), "err": tail(e)}
rc, o, e = run(["campaign/close_kit/set_spec_text.py", "--spec", "Rev/close/close_spec.v1.json", "--expect-before", spec_before, "--pairs", OUT / "close_spec_pairs.json"])
R["steps"]["set_spec_text"] = {"rc": rc, "out": tail(o), "err": tail(e)}
(INST / "Rev/close").mkdir(parents=True, exist_ok=True)
(INST / "Rev/close/close_spec.v1.json").write_bytes((MSP / "Rev/close/close_spec.v1.json").read_bytes())

# ---------------------------------------------------------------- landed manifest, frozen copy, params ----------------------
rc, o, e = run(["campaign/_build_landed_manifest.py", "--book", "Rev", "--m8-root", M, "--write"])
R["steps"]["landed_manifest_write"] = {"rc": rc, "out": tail(o), "err": tail(e)}
rc, o, e = run(["campaign/_build_landed_manifest.py", "--book", "Rev", "--m8-root", M, "--check"])
R["twice"]["_build_landed_manifest.py"] = rc == 0 and o.strip().endswith("MATCH")
lm = MSP / "Rev/close/rev_landed_outputs_manifest.v1.json"
try:
    (MSP / "Rev/close/rev_landed_outputs_manifest.frozen_for_close_lanes.v1.json").write_bytes(lm.read_bytes())
except OSError as ex:
    R["steps"]["frozen_copy"] = "no landed manifest: %s" % ex
rc, o, e = run(["campaign/_make_close_params.py", "--book", "Rev", "--allow-pending", "--m8-root", M])
R["steps"]["make_close_params"] = {"rc": rc, "out": tail(o, 900), "err": tail(e)}
rc, o2_, e = run(["campaign/_make_close_params.py", "--book", "Rev", "--allow-pending", "--m8-root", M, "--out", WORK / "close_params.rerun.json"])
R["twice"]["_make_close_params.py"] = rc == 0 and (WORK / "close_params.rerun.json").read_bytes() == (MSP / "Rev/close/close_params.v1.json").read_bytes()

# ---------------------------------------------------------------- Revelation generators, twice ------------------------------
rc, o, e = run(["Rev/close/gen_support_sample_rev.py", "--write"])
R["steps"]["support_sample_write"] = {"rc": rc, "out": tail(o, 900), "err": tail(e)}
rc, o, e = run(["Rev/close/gen_support_sample_rev.py", "--check"])
R["twice"]["gen_support_sample_rev.py"] = rc == 0 and o.strip().endswith("MATCH")
for g, args in (("gen_close_evidence_rev.py", ["--draft"]), ("gen_merged_params_rev.py", ["--method-version", "10", "--draft"])):
    a = run(["Rev/close/" + g] + args)
    b = run(["Rev/close/" + g] + args)
    R["steps"][g + "_draft"] = {"rc": a[0], "out": tail(a[1], 1500), "err": tail(a[2])}
    R["twice"][g] = a[0] == 0 and a[1] == b[1]

# ---------------------------------------------------------------- close lanes D1, D2, D3, D5 ---------------------------------
seed = sha((MSP / "Rev/close/close_lanes.v1.json").read_bytes())
rc, o, e = run(["campaign/close_kit/make_close_lanes.py", "--params", "Rev/close/lane_params.v1.json", "--expect-before", seed, "--dry-run"])
R["steps"]["make_close_lanes_dry"] = {"rc": rc, "out": tail(o), "err": tail(e)}
rc, o, e = run(["campaign/close_kit/make_close_lanes.py", "--params", "Rev/close/lane_params.v1.json", "--expect-before", seed])
R["steps"]["make_close_lanes"] = {"rc": rc, "out": tail(o), "err": tail(e)}
fixture(MSP / "Rev/close/landed/D3_e1/method_change_proposals.Rev.candidate.jsonl", b'{"mirror_fixture": "not D3\'s output"}\n', "D5 pins D3's landed output; D3 has not run")
fixture(MSP / "Rev/close/landed/D3_e1/proposer_notes.json", b'{"mirror_fixture": "not D3\'s output"}\n', "D5 pins D3's landed output; D3 has not run")
DRY = OUT / "dry"
for L in ("D1", "D2", "D3", "D5"):
    a = run(["Rev/review/build_close_launch_rev.py", "--spec", "lane_spec_%s.json" % L, "--dry-run", "--scr", DRY])
    first = {}
    try:
        first = json.loads(a[1])
    except ValueError:
        pass
    b = run(["Rev/review/build_close_launch_rev.py", "--spec", "lane_spec_%s.json" % L, "--dry-run", "--scr", DRY])
    second = {}
    try:
        second = json.loads(b[1])
    except ValueError:
        pass
    R["steps"]["brief_" + L] = {"rc": a[0], "out": first or tail(a[1]), "err": tail(a[2])}
    R["twice"]["build_close_launch_rev.py " + L] = bool(first) and first.get("brief_sha256") == second.get("brief_sha256") and first.get("message_sha256") == second.get("message_sha256")


def refusal(name, args, want, cwd=MSP, expect_rc_nonzero=True):
    rc, o, e = run(args, cwd)
    text = o + e
    ok = (rc != 0 if expect_rc_nonzero else True) and want in text
    R["refusals"].append({"case": name, "rc": rc, "expected": want, "refused_as_expected": ok, "said": tail(text, 300)})


# R1 a lane brief with the wrong model: D3's model set to Opus while its sentence names Fable
lpp = MSP / "Rev/close/lane_params.v1.json"
good_lp = lpp.read_bytes()
bad = json.loads(good_lp.decode("utf-8"))
bad["lane_models"]["D3"]["model"] = "claude-opus-5-5"
lpp.write_bytes((json.dumps(bad, ensure_ascii=False, indent=1) + "\n").encode("utf-8"))
refusal("D3 brief built with the wrong model (lane_params says Opus, the sentence names Fable)",
        ["Rev/review/build_close_launch_rev.py", "--spec", "lane_spec_D3.json", "--dry-run", "--scr", WORK / "r1"], "REFUSED: the model sentence names")
lpp.write_bytes(good_lp)
# R2 the launch call's model differs from the brief's LANE-MODEL line
refusal("D3 message checked against a launch call on claude-opus-5-5",
        ["campaign/_launch_message_check.py", "--book", "Rev", "--message", DRY / "dry_review/launch_message_D3.txt", "--lane-model", "claude-opus-5-5"], "two ways")
# R3 a stale pin: one pinned input changes after the D1 brief was built
sp_ = MSP / "Rev/book_strategy_Rev.md"
keep = sp_.read_bytes()
sp_.write_bytes(keep + b"\n")
refusal("stale pin in the D1 brief (book strategy changed after the build)", ["campaign/_brief_pin_check.py", "--brief", DRY / "dry_review/BRIEF_D1.md"], "DRIFT")
sp_.write_bytes(keep)
# R4 a recorder row for an unknown lane
refusal("recorder launch row for an unknown lane D9",
        ["Rev/review/append_close_row_rev.py", "launch", "--lane", "D9", "--recorded-at", "2026-12-22T00:00:00Z", "--dry-run"], "is not in the close table")
# R5 a recorder launch stating another model than the lane's
refusal("recorder launch of D3 stated on claude-opus-5-5",
        ["Rev/review/append_close_row_rev.py", "launch", "--lane", "D3", "--agent-id", "x", "--model-ordered", "claude-opus-5-5", "--agent-model", "opus",
         "--launched-at", "2026-12-22T00:00:00Z", "--sent-file", DRY / "dry_review/launch_message_D3.txt", "--recorded-at", "2026-12-22T00:00:00Z", "--dry-run"],
        "runs on claude-fable-5-2")
# R6 a sent message that is not the built message (E-69), with a positive control on the right bytes
for n in ("BRIEF_D1.md", "launch_message_D1.txt"):
    shutil.copyfile(DRY / "dry_review" / n, MSP / "Rev/review" / n)
other = WORK / "not_the_message.txt"
other.write_bytes(b"another message\n")
refusal("recorder launch of D1 whose sent file is not the built message (E-69)",
        ["Rev/review/append_close_row_rev.py", "launch", "--lane", "D1", "--agent-id", "x", "--model-ordered", "claude-opus-5-5", "--agent-model", "opus",
         "--launched-at", "2026-12-22T00:00:00Z", "--sent-file", other, "--recorded-at", "2026-12-22T00:00:00Z", "--dry-run"], "(E-69)")
rc, o, e = run(["Rev/review/append_close_row_rev.py", "launch", "--lane", "D1", "--agent-id", "x", "--model-ordered", "claude-opus-5-5", "--agent-model", "opus",
                "--launched-at", "2026-12-22T00:00:00Z", "--sent-file", MSP / "Rev/review/launch_message_D1.txt", "--recorded-at", "2026-12-22T00:00:00Z", "--dry-run"])
R["steps"]["recorder_positive_control_D1"] = {"rc": rc, "out": tail(o), "err": tail(e)}
# R7 a lane spec for a lane with no model in lane_params
spec = json.loads((MSP / "Rev/review/lane_spec_D1.json").read_bytes().decode("utf-8"))
spec["lane"] = "DX"
(MSP / "Rev/review/lane_spec_DX.json").write_bytes((json.dumps(spec, ensure_ascii=False, indent=1) + "\n").encode("utf-8"))
refusal("brief for a lane with no lane_models entry", ["Rev/review/build_close_launch_rev.py", "--spec", "lane_spec_DX.json", "--dry-run", "--scr", WORK / "r7"],
        "has no model")
R["fixtures"].append({"path": "sp_durable/Rev/review/lane_spec_DX.json", "why": "refusal case R7; left in the mirror"})

# ---------------------------------------------------------------- the closer's dry run ----------------------------------------
dr = OUT / "dry_close"
rc, o, e = run(["campaign/_close_book.py", "--book", "Rev", "--m8-root", M, "--dry-report", dr])
try:
    rep = json.loads(o)
    R["steps"]["close_dry"] = {"rc": rc, "gates_total": rep["gates_total"], "gates_unmet": rep["gates_unmet"], "unmet": rep["unmet"],
                               "grader_model_from_carrier": rep.get("grader_model_from_carrier"), "params_sha256": rep.get("params_sha256")}
except ValueError:
    R["steps"]["close_dry"] = {"rc": rc, "out": tail(o, 1500), "err": tail(e, 1500)}
# ---------------------------------------------------------------- merged lanes: params fixture, patch proof -----------------
sys.path.insert(0, str(MSP / "Rev/close"))
sys.path.insert(0, str(MSP / "campaign/close_kit"))
os.chdir(str(MSP))
fixture(MSP / "Rev/scholar_record/REV_SCHOLAR_RECORD.v1.md",
        ("# MIRROR FIXTURE\n\n## Units\n\n" + "".join("### Revelation %d — fixture unit\n\ntext\n\n" % i for i in range(1, 15)) + "## End\n").encode("utf-8"),
        "make_merged_lanes deals scholar-record units; D1 has not run")
rows = [json.loads(x) for x in (MSP / "Rev/rows_v1_final.jsonl").read_bytes().decode("utf-8").split("\n") if x.strip()]
fixture(MSP / "Rev/deliverables/atlas_candidate_feed_rows.jsonl",
        "".join(json.dumps({"chunk_decision_id": r["decision_id"], "mirror_fixture": True}) + "\n" for r in rows if r["confidence"] in ("low", "medium_low")).encode("utf-8"),
        "make_merged_lanes deals feed ids; D2 has not run")
import gen_merged_params_rev as gm  # noqa: E402
doc, waiting, duties, meas = gm.build(10)
import ruling_duties as rdm  # noqa: E402
said, _ = rdm.found(MSP / "Rev/review", "rev", static["rulings"])
R["steps"]["ruling_duty_sentences"] = [{k: (str(v)[:700] if k == "text" else v) for k, v in x.items()} for x in said]
doc["ruling_duties"] = [{**x, "carried_by": "MIRROR FIXTURE: entered only to exercise the patched make_merged_lanes.py; the orchestrator rules on it (report.json decisions)"} for x in said]
R["steps"]["merged_params_measured"] = {"named_rows": doc["named_rows"], "item25_rows": doc["task_fill_extra"]["ITEM25_ROWS"], "pending": waiting,
                                        "open_ruling_duties": duties, "late_ids_not_final": meas["late_ids_not_final"][:8], "basis": doc["named_rows_basis"]}
mp = MSP / "Rev/close/merged_params.v1.json"
fixture(mp, (json.dumps(doc, ensure_ascii=False, indent=1) + "\n").encode("utf-8"), "merged_params with PENDING texts, for the patch proof only")
rc, o, e = run(["Rev/close/gen_merged_params_rev.py", "--verify"])
R["steps"]["merged_params_verify_good"] = {"rc": rc, "out": tail(o), "err": tail(e)}
swap = json.loads(mp.read_bytes().decode("utf-8"))
swap["lane_models"]["A"], swap["lane_models"]["B"] = swap["lane_models"]["B"], swap["lane_models"]["A"]
good_mp = mp.read_bytes()
mp.write_bytes((json.dumps(swap, ensure_ascii=False, indent=1) + "\n").encode("utf-8"))
refusal("merged parameter file with the two lanes' models swapped", ["Rev/close/gen_merged_params_rev.py", "--verify"], "carry a model other than")
mp.write_bytes(good_mp)
orig = (SP / "campaign/close_kit/make_merged_lanes.py").read_bytes().decode("utf-8")
OLD = ('"role": "blind merged-verdict close grader, lane %s (postcheck, final check, items 20-23, named questions), on Opus as a recorded '
       'grader_fallback (OW-25). Changes no file of the book. Writes in OUT only" % L,')
NEW = ('"role": (p.get("lane_roles") or {}).get(L) or "blind merged-verdict close grader, lane %s (postcheck, final check, items 20-23, named '
       'questions), on Opus as a recorded grader_fallback (OW-25). Changes no file of the book. Writes in OUT only" % L,')
R["steps"]["patch_old_text_count"] = orig.count(OLD)
patched = orig.replace(OLD, NEW).replace('"""Build the two blind merged-close lanes', '"""Build the two blind merged-close lanes', 1)
pdir = OUT / "shared_tool_patches" / "campaign" / "close_kit"
pdir.mkdir(parents=True, exist_ok=True)
(pdir / "make_merged_lanes.py").write_bytes(patched.encode("utf-8"))
(MSP / "campaign/close_kit/make_merged_lanes_patched.py").write_bytes(patched.encode("utf-8"))
tab = MSP / "Rev/close/close_lanes.v1.json"
rc, o, e = run(["campaign/close_kit/make_merged_lanes_patched.py", "--params", "Rev/close/merged_params.v1.json", "--expect-before", sha(tab.read_bytes())])
R["steps"]["rev_make_merged_lanes_patched"] = {"rc": rc, "out": tail(o, 900), "err": tail(e)}
try:
    t = json.loads(tab.read_bytes().decode("utf-8"))["lanes"]
    R["steps"]["rev_merged_roles"] = {L: t[L]["role"] for L in ("MERGED_A", "MERGED_B")}
except Exception as ex:  # noqa: BLE001
    R["steps"]["rev_merged_roles"] = "unavailable: %s" % ex
for L in ("MERGED_A", "MERGED_B"):
    a = run(["Rev/review/build_close_launch_rev.py", "--spec", "lane_spec_%s.json" % L, "--dry-run", "--scr", DRY])
    try:
        R["steps"]["brief_" + L] = {"rc": a[0], "out": json.loads(a[1]), "note": "dry build from fixture specs (scholar record, feed, merged texts are fixtures/PENDING)"}
    except ValueError:
        R["steps"]["brief_" + L] = {"rc": a[0], "out": tail(a[1]), "err": tail(a[2])}
# Romans equivalence: the original and the patched tool on one fixture table without the merged rows give the same bytes
rtab = MSP / "Rom/close/close_lanes.v1.json"
rt = json.loads(rtab.read_bytes().decode("utf-8"))
for k in ("MERGED_A", "MERGED_B"):
    rt["lanes"].pop(k, None)
fixture_bytes = (json.dumps(rt, ensure_ascii=False, indent=1) + "\n").encode("utf-8")
results = {}


def sha_of(p):
    try:
        return sha(p.read_bytes())
    except OSError:
        return None


ROM_IN = ["Rom/close/merged_params.v1.json", "Rom/rows_v1_final.jsonl", romp["scholar_record"], romp["feed"], romp["task_addendum"]] + romp["ruling_files"]
for tool, body in (("make_merged_lanes.py", orig), ("make_merged_lanes_patched.py", patched)):
    sub = M.parent / ("romeq_" + tool.replace(".py", "")) / "sp_durable"        # one sub-mirror per tool: nothing is deleted
    for rel in ROM_IN:
        copy(rel, MSP, sub)
    copy("campaign/close_kit/ruling_duties.py", MSP, sub)
    copy("campaign/close_kit/task_MERGED.md", MSP, sub)
    (sub / "campaign/close_kit/make_merged_lanes.py").write_bytes(body.encode("utf-8"))
    (sub / "Rom/close/close_lanes.v1.json").write_bytes(fixture_bytes)
    rc, o, e = run(["campaign/close_kit/make_merged_lanes.py", "--params", "Rom/close/merged_params.v1.json", "--expect-before", sha(fixture_bytes)], cwd=sub)
    results[tool] = {"rc": rc, "err": tail(e, 300), "table": sha_of(sub / "Rom/close/close_lanes.v1.json"),
                     "specs": {L: sha_of(sub / "Rom/review" / ("lane_spec_%s.json" % L)) for L in ("MERGED_A", "MERGED_B")},
                     "task_merged": sha_of(sub / "Rom/review/task_MERGED.md"), "stdout_sha": sha(o.encode("utf-8"))}
R["steps"]["rom_patch_equivalence"] = {"results": results,
                                       "identical": results["make_merged_lanes.py"]["table"] == results["make_merged_lanes_patched.py"]["table"]
                                       and results["make_merged_lanes.py"]["specs"] == results["make_merged_lanes_patched.py"]["specs"]
                                       and results["make_merged_lanes.py"]["rc"] == 0}

(WORK / "proof_results.json").write_bytes((json.dumps(R, ensure_ascii=False, indent=1) + "\n").encode("utf-8"))
print(json.dumps({"copied": len(R["copied"]), "copy_failed": R["copy_failed"], "twice": R["twice"],
                  "refusals": [(x["case"][:50], x["refused_as_expected"]) for x in R["refusals"]],
                  "steps_rc": {k: v.get("rc") for k, v in R["steps"].items() if isinstance(v, dict) and "rc" in v}}, ensure_ascii=False, indent=1))
