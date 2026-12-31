"""CK1C1 mirror harness. Stages: copy spec manifest params lanes briefs gens close refuse. Writes only under OUT."""
import hashlib, json, os, subprocess, sys
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
M8 = os.path.dirname(SP)
OUT = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_p0\lane_CK1C1"
CK = os.path.join(SP, "Rev", "close", "landed", "CK1_e1")
ROOT = os.path.join(OUT, "mirror", "M8_fable")
MSP = os.path.join(ROOT, "sp_durable")
RESF = os.path.join(OUT, "work", "mirror_results.json")
SCRD = os.path.join(OUT, "work", "scr")
ENV = dict(os.environ, PYTHONUTF8="1", PYTHONDONTWRITEBYTECODE="1", PYTHONIOENCODING="utf-8")
INSTALL = ["Rev/close/close_lanes.v1.json", "Rev/close/lane_params.v1.json", "Rev/review/BRIEF_CLOSE.template.md",
           "Rev/review/build_close_launch_rev.py", "Rev/review/append_close_row_rev.py", "Rev/review/task_MERGED_rev_addendum.md",
           "Rev/close/gen_support_sample_rev.py", "Rev/close/gen_close_evidence_rev.py", "Rev/close/gen_merged_params_rev.py"]
T = "2026-12-22T00:00:00Z"
try:
    RES = json.load(open(RESF, encoding="utf-8"))
except FileNotFoundError:
    RES = {"have": {}}


def sha(b):
    return hashlib.sha256(b).hexdigest()


def rb(p):
    return open(p, "rb").read()


def wb(p, b):
    os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, "wb").write(b)


def mp(rel):
    return os.path.normpath(os.path.join(MSP, rel.replace("/", os.sep)))


def run(*args, cwd=MSP, tail=1200):
    p = subprocess.run([sys.executable, "-B", *args], cwd=cwd, capture_output=True, text=True, encoding="utf-8", errors="replace", env=ENV)
    return {"rc": p.returncode, "out": (p.stdout or "")[-tail:], "err": (p.stderr or "")[-500:], "out_sha": sha((p.stdout or "").encode("utf-8"))}


def save():
    json.dump(RES, open(RESF, "w", encoding="utf-8"), ensure_ascii=False, indent=1)


def st_copy():
    proof = json.load(open(os.path.join(CK, "work", "proof_results.json"), encoding="utf-8"))
    have, failed, differ = RES["have"], [], []
    for e in proof["copied"]:
        rel = e["path"]
        if rel.startswith("Rom/") or rel in have:
            continue
        if rel in INSTALL:
            src, dst = os.path.join(CK, "install", rel.replace("/", os.sep)), mp(rel)
        elif rel == "ERROR_PATTERN_LEDGER.v1.md":
            src, dst = os.path.join(M8, rel), os.path.join(ROOT, rel)
        else:
            src, dst = os.path.join(SP, rel.replace("/", os.sep)), mp(rel)
        try:
            b = rb(src)
        except Exception as ex:
            failed.append({"path": rel, "error": repr(ex)[:120]})
            continue
        wb(dst, b)
        have[rel if rel != "ERROR_PATTERN_LEDGER.v1.md" else "../" + rel] = sha(b)
        if sha(b) != e["sha256"]:
            differ.append({"path": rel, "ck1": e["sha256"][:12], "now": sha(b)[:12]})
    RES["copy"] = {"files": len(have), "failed": failed, "differs_from_ck1_copy": differ, "stubs_ck1": proof["stubs"], "fixtures_ck1": [f["path"] for f in proof["fixtures"]]}
    print("copy", len(have), "failed", failed, "differ", differ)
    print("ck1 stubs", [s["path"] for s in proof["stubs"]])
    print("ck1 fixtures", RES["copy"]["fixtures_ck1"])
    print("ck1 steps keys", list(proof["steps"]))
    for k in ("landed_manifest_write", "make_close_params", "make_close_lanes", "close_dry"):
        for kk, v in proof["steps"].items():
            if kk.startswith(k):
                print(" ck1 step", kk, json.dumps(v, ensure_ascii=False)[:500])


def st_spec():
    pairs = os.path.join(CK, "close_spec_pairs.json")
    before = sha(rb(mp("Rev/close/close_spec.v1.json")))
    a = run("campaign/close_kit/set_spec_text.py", "--spec", "Rev/close/close_spec.v1.json", "--expect-before", before, "--pairs", pairs, "--dry-run")
    b = run("campaign/close_kit/set_spec_text.py", "--spec", "Rev/close/close_spec.v1.json", "--expect-before", before, "--pairs", pairs)
    after = sha(rb(mp("Rev/close/close_spec.v1.json")))
    RES["spec"] = {"before": before, "dry": a, "real": b, "after": after,
                   "equals_ck1_install": after == sha(rb(os.path.join(CK, "install", "Rev", "close", "close_spec.v1.json")))}
    RES["have"]["Rev/close/close_spec.v1.json"] = after
    print("spec", before[:12], "->", after[:12], RES["spec"]["equals_ck1_install"], a["rc"], b["rc"], b["out"][-200:], b["err"][-200:])


def st_manifest():
    a = run("campaign/_build_landed_manifest.py", "--book", "Rev", "--write")
    rel = "Rev/close/rev_landed_outputs_manifest.v1.json"
    try:
        b1 = rb(mp(rel))
    except Exception as ex:
        RES["manifest"] = {"write": a, "error": repr(ex)}
        print("manifest FAILED", a)
        return
    c = run("campaign/_build_landed_manifest.py", "--book", "Rev", "--check")
    a2 = run("campaign/_build_landed_manifest.py", "--book", "Rev", "--write")
    b2 = rb(mp(rel))
    wb(mp("Rev/close/rev_landed_outputs_manifest.frozen_for_close_lanes.v1.json"), b2)
    RES["have"][rel] = sha(b2)
    RES["have"]["Rev/close/rev_landed_outputs_manifest.frozen_for_close_lanes.v1.json"] = sha(b2)
    RES["manifest"] = {"write": a, "check": c, "write2": a2, "sha1": sha(b1), "sha2": sha(b2), "twice_identical": b1 == b2}
    print("manifest", a["rc"], a["out"][-300:], a["err"][-200:], "| check", c["rc"], c["out"][-100:], "| twice", b1 == b2)


def st_params():
    rel = "Rev/close/close_params.v1.json"
    before = sha(rb(mp(rel)))
    a = run("campaign/_make_close_params.py", "--book", "Rev", "--allow-pending")
    s1 = sha(rb(mp(rel)))
    b = run("campaign/_make_close_params.py", "--book", "Rev", "--allow-pending")
    s2 = sha(rb(mp(rel)))
    RES["have"][rel] = s2
    c = json.loads(rb(mp(rel)).decode("utf-8"))["constants"]
    pick = {k: c.get(k) for k in ("CARRIER_REL", "CARRIER_GEN_REL", "LANES", "MERGED_RECEIPTS_REL", "LANDING_REL", "LANE_FILES", "DUE_AT_CLOSE",
                                  "CLOSE_EVIDENCE_REL", "CLOSE_EVIDENCE_PIN", "SCHOLAR_FILES", "SIDECAR", "FEED_REL", "GEN_SIDECARS_REL", "PACKET_REL",
                                  "PACKET_GEN", "PACKET_GEN_ARGS", "ROWS", "VERSES", "LOW_ROWS", "ROUTED_ITEMS", "BOSS_CONDITIONS_LABEL", "PREV_BOOK",
                                  "BOOKS_BEFORE", "NEXT_BOOK_EXPECTED", "LANDED_PIN", "LANDED_OUTPUTS", "READ_RECORD", "FAMILIES", "PARITY_TOOL", "PARITY_ARGS")}
    pick["BOSS_CONDITIONS_n"] = len(c.get("BOSS_CONDITIONS") or [])
    pick["TEXT.item10_authority"] = (c.get("TEXT") or {}).get("item10_authority")
    RES["params"] = {"before": before, "run1": a, "sha1": s1, "run2": b, "sha2": s2, "twice_identical": s1 == s2, "constants": pick}
    print("params", before[:12], s1[:12], s2[:12], a["rc"], a["err"][-300:])
    print(json.dumps(pick, ensure_ascii=False)[:3500])


def st_lanes():
    table = mp("Rev/close/close_lanes.v1.json")
    t0 = sha(rb(table))
    d = run("campaign/close_kit/make_close_lanes.py", "--params", "Rev/close/lane_params.v1.json", "--expect-before", t0, "--dry-run")
    r = run("campaign/close_kit/make_close_lanes.py", "--params", "Rev/close/lane_params.v1.json", "--expect-before", t0)
    again = run("campaign/close_kit/make_close_lanes.py", "--params", "Rev/close/lane_params.v1.json", "--expect-before", sha(rb(table)))
    stubs, info = [], {}
    tab = json.loads(rb(table).decode("utf-8"))["lanes"]
    for L in ("D1", "D2", "D3", "D5"):
        s = json.loads(rb(mp("Rev/review/lane_spec_%s.json" % L)).decode("utf-8"))
        info[L] = {"attempt": s["attempt"], "pins": len(s["pins"]), "task": s["task"], "other_book_ok": s.get("other_book_ok"),
                   "role": tab[L]["role"], "work": s["work"], "title": s["title"], "ground_in_fill": s["task_fill"]["GROUND"][:60]}
        for pin in s["pins"]:
            rel = pin[0]
            if rel not in RES["have"]:
                wb(mp(rel), ("MIRROR STUB (CK1C1): %s\n" % rel).encode("utf-8"))
                RES["have"][rel] = "STUB"
                stubs.append(rel)
    RES["lanes"] = {"table_before": t0, "dry": d, "real": r, "second_run_refused": again, "table_after": sha(rb(table)), "specs": info, "stubs_written": stubs}
    print("lanes dry", d["rc"], d["out"][-300:], "| real", r["rc"], r["out"][-200:], r["err"][-200:], "| again", again["rc"], again["err"][-120:])
    print(json.dumps(info, ensure_ascii=False, indent=0)[:2500])
    print("stubs", stubs)


def st_briefs():
    res = {}
    for L in ("D1", "D2", "D3", "D5"):
        runs = []
        for _ in (1, 2):
            a = run("Rev/review/build_close_launch_rev.py", "--spec", "lane_spec_%s.json" % L, "--dry-run", "--scr", SCRD, tail=2500)
            try:
                j = json.loads(a["out"])
                bs, ms = sha(rb(os.path.join(SCRD, "dry_review", "BRIEF_%s.md" % L))), sha(rb(os.path.join(SCRD, "dry_review", "launch_message_%s.txt" % L)))
                runs.append({"rc": a["rc"], "model": j["model"], "agent_model": j["agent_model"], "pins": j["pins"], "brief_pin_check": j["brief_pin_check"],
                             "launch_message_check": j["launch_message_check"], "gaps": j["launch_message_gaps"], "brief_sha": bs, "msg_sha": ms})
            except Exception as ex:
                runs.append({"rc": a["rc"], "error": repr(ex)[:200], "out": a["out"][-400:], "err": a["err"][-400:]})
        res[L] = {"runs": runs, "twice_identical": len(runs) == 2 and runs[0].get("brief_sha") is not None and runs[0] == runs[1]}
        try:
            body = rb(os.path.join(SCRD, "dry_review", "BRIEF_%s.md" % L)).decode("utf-8")
            msg = rb(os.path.join(SCRD, "dry_review", "launch_message_%s.txt" % L)).decode("utf-8")
            res[L]["brief_model_lines"] = [x for x in body.split("\n") if "LANE-MODEL" in x or "You run on" in x or "claude-" in x][:8]
            res[L]["msg_model_lines"] = [x[:400] for x in msg.split("\n") if "lane runs on" in x or "OW-36" in x[:40]]
        except Exception as ex:
            res[L]["read_error"] = repr(ex)[:200]
    RES["briefs"] = res
    print(json.dumps(res, ensure_ascii=False, indent=0)[:6000])


def st_gens():
    res = {}
    a = run("Rev/close/gen_support_sample_rev.py", "--write")
    s1 = sha(rb(mp("Rev/close/support_sample.v1.json")))
    b = run("Rev/close/gen_support_sample_rev.py", "--write")
    s2 = sha(rb(mp("Rev/close/support_sample.v1.json")))
    c = run("Rev/close/gen_support_sample_rev.py", "--check")
    res["support_sample"] = {"run1": a, "run2_rc": b["rc"], "check": c["out"][-10:], "twice_identical": s1 == s2 and a["out_sha"] == b["out_sha"], "sha": s1}
    RES["have"]["Rev/close/support_sample.v1.json"] = s1
    e1, e2 = run("Rev/close/gen_close_evidence_rev.py", "--draft"), run("Rev/close/gen_close_evidence_rev.py", "--draft")
    ew = run("Rev/close/gen_close_evidence_rev.py", "--write")
    res["close_evidence"] = {"draft": e1, "twice_identical": e1["out_sha"] == e2["out_sha"] and e1["rc"] == 0, "write_while_pending": {"rc": ew["rc"], "err": ew["err"][-200:]}}
    m1 = run("Rev/close/gen_merged_params_rev.py", "--method-version", "10", "--draft", tail=5000)
    m2 = run("Rev/close/gen_merged_params_rev.py", "--method-version", "10", "--draft", tail=5000)
    mw = run("Rev/close/gen_merged_params_rev.py", "--method-version", "10", "--write")
    res["merged_params"] = {"draft": m1, "twice_identical": m1["out_sha"] == m2["out_sha"] and m1["rc"] == 0, "write_while_pending": {"rc": mw["rc"], "err": mw["err"][-200:]}}
    RES["gens"] = res
    print("support", a["rc"], a["out"][-700:], a["err"][-300:], res["support_sample"]["twice_identical"], c["out"][-10:])
    print("evidence", e1["rc"], e1["out"][-900:], e1["err"][-300:], res["close_evidence"]["twice_identical"], ew["rc"], ew["err"][-120:])
    try:
        j = json.loads(m1["out"])
        print("merged", m1["rc"], {k: j[k] for k in ("sha256", "pins", "named_rows", "item25_rows", "late_ids_not_final", "open_ruling_duties")},
              "pending", [(x.get("pin") or x.get("text") or x.get("named_rows"), x["filled_at_step"]) for x in j["pending"]], res["merged_params"]["twice_identical"], mw["rc"], mw["err"][-120:])
    except Exception as ex:
        print("merged ERR", repr(ex), m1["rc"], m1["out"][-600:], m1["err"][-400:])


def st_close():
    dry = os.path.join(OUT, "dry_close")
    a = run("campaign/_close_book.py", "--book", "Rev", "--m8-root", ROOT, "--dry-report", dry, tail=300)
    try:
        rep = json.load(open(os.path.join(dry, "dry_report.json"), encoding="utf-8"))
    except Exception as ex:
        RES["close"] = {"run": a, "error": repr(ex)}
        print("close FAILED", a)
        return
    ck = json.load(open(os.path.join(CK, "report.json"), encoding="utf-8"))["dry_run"]
    ck_unmet = [u["gate"] for u in ck["unmet"]]
    mine = rep["unmet"]
    only_ck = [g for g in ck_unmet if g not in mine]
    only_me = [g for g in mine if g not in ck_unmet]
    det = {g["gate"]: g["detail"] for g in rep["gates"] if not g["met"]}
    RES["close"] = {"rc": a["rc"], "gates_total": rep["gates_total"], "gates_unmet": rep["gates_unmet"], "unmet": mine, "ck1_gates": ck["gates"], "ck1_unmet_n": len(ck_unmet),
                    "unmet_only_ck1": only_ck, "unmet_only_mine": only_me, "detail_of_unmet": det, "grader_model_from_carrier": rep.get("grader_model_from_carrier"),
                    "merged_lane_models_from_carrier": rep.get("merged_lane_models_from_carrier"), "tool_sha256": rep.get("tool_sha256"),
                    "dry_report_sha256": sha(rb(os.path.join(dry, "dry_report.json")))}
    print("close rc", a["rc"], "gates", rep["gates_total"], "unmet", rep["gates_unmet"], "| ck1", ck["gates"], len(ck_unmet))
    print("only ck1:", only_ck)
    print("only mine:", only_me)
    for g in mine:
        print(" -", g, "::", det.get(g, "")[:160])
    print("carrier model", rep.get("grader_model_from_carrier"), rep.get("merged_lane_models_from_carrier"))


def st_refuse():
    out = []

    def case(name, expect, r):
        said = (r["err"] + " " + r["out"]).strip()
        ok = r["rc"] != 0 and expect in said if expect != "ACCEPT" else r["rc"] == 0
        i = said.find(expect) if expect in said else max(0, len(said) - 260)
        out.append({"case": name, "expected": expect, "rc": r["rc"], "as_expected": ok, "said": said[max(0, i - 40):i + 260]})
        print(("OK  " if ok else "BAD ") + name, "| rc", r["rc"], "|", said[max(0, i - 40):i + 220].replace("\n", " "))
    rec = "Rev/review/append_close_row_rev.py"
    lpp = mp("Rev/close/lane_params.v1.json")
    orig = rb(lpp)
    # R3 wrong model in lane_params for D3
    d = json.loads(orig.decode("utf-8"))
    d["lane_models"]["D3"]["model"], d["lane_models"]["D3"]["agent_model"] = "claude-opus-5-5", "opus"
    wb(lpp, (json.dumps(d, ensure_ascii=False, indent=1) + "\n").encode("utf-8"))
    case("builder: D3 with lane_params model swapped to Opus", "REFUSED: the model sentence names",
         run("Rev/review/build_close_launch_rev.py", "--spec", "lane_spec_D3.json", "--dry-run", "--scr", os.path.join(OUT, "work", "scr_refuse")))
    # extra: lane_models entry removed
    d2 = json.loads(orig.decode("utf-8"))
    del d2["lane_models"]["D2"]
    wb(lpp, (json.dumps(d2, ensure_ascii=False, indent=1) + "\n").encode("utf-8"))
    case("builder: D2 with no lane_models entry", "has no model",
         run("Rev/review/build_close_launch_rev.py", "--spec", "lane_spec_D2.json", "--dry-run", "--scr", os.path.join(OUT, "work", "scr_refuse")))
    wb(lpp, orig)
    assert rb(lpp) == orig
    # R5 stale pin
    sp_ = mp("Rev/book_strategy_Rev.md")
    so = rb(sp_)
    wb(sp_, so + b"x")
    case("brief pin check: D1 brief after a pinned file changed", "DRIFT",
         run("campaign/_brief_pin_check.py", "--brief", os.path.join(SCRD, "dry_review", "BRIEF_D1.md"), tail=3000))
    wb(sp_, so)
    assert rb(sp_) == so
    # launch-message check with the wrong lane model
    case("launch check: D3 message against --lane-model claude-opus-5-5", "two ways",
         run("campaign/_launch_message_check.py", "--book", "Rev", "--message", os.path.join(SCRD, "dry_review", "launch_message_D3.txt"), "--lane-model", "claude-opus-5-5", tail=3000))
    # recorder
    for L in ("D1", "D3"):
        wb(mp("Rev/review/BRIEF_%s.md" % L), rb(os.path.join(SCRD, "dry_review", "BRIEF_%s.md" % L)))
        wb(mp("Rev/review/launch_message_%s.txt" % L), rb(os.path.join(SCRD, "dry_review", "launch_message_%s.txt" % L)))
    msg1, msg3 = mp("Rev/review/launch_message_D1.txt"), mp("Rev/review/launch_message_D3.txt")
    base = ["--recorded-at", T, "--launched-at", T, "--agent-id", "mirror-agent"]
    case("recorder: launch of unknown lane D9", "is not in the close table",
         run(rec, "launch", "--lane", "D9", *base, "--sent-file", msg1, "--model-ordered", "claude-opus-5-5", "--agent-model", "opus", "--dry-run"))
    case("recorder: BOSS_RECORD is not launchable", "is not a lane that can be launched",
         run(rec, "launch", "--lane", "BOSS_RECORD", *base, "--sent-file", msg1, "--model-ordered", "claude-opus-5-5", "--agent-model", "opus", "--dry-run"))
    case("recorder: D3 launch stated on claude-opus-5-5", "runs on claude-fable-5-2",
         run(rec, "launch", "--lane", "D3", *base, "--sent-file", msg3, "--model-ordered", "claude-opus-5-5", "--agent-model", "opus", "--dry-run"))
    case("recorder: D3 launch, right model id but Agent word opus", "runs on claude-fable-5-2",
         run(rec, "launch", "--lane", "D3", *base, "--sent-file", msg3, "--model-ordered", "claude-fable-5-2", "--agent-model", "opus", "--dry-run"))
    case("recorder: D1 launch whose sent file is not the built message", "(E-69)",
         run(rec, "launch", "--lane", "D1", *base, "--sent-file", mp("Rev/review/BRIEF_D1.md"), "--model-ordered", "claude-opus-5-5", "--agent-model", "opus", "--dry-run"))
    case("recorder: D1 launch with a moved receipts digest", "the receipts file moved",
         run(rec, "launch", "--lane", "D1", *base, "--sent-file", msg1, "--model-ordered", "claude-opus-5-5", "--agent-model", "opus", "--expect-before", "0" * 64, "--dry-run"))
    case("recorder: D1 completion with no launch row", "has 0 launch and 0 completion rows",
         run(rec, "complete", "--lane", "D1", "--recorded-at", T, "--out", SCRD, "--outcome-file", msg1, "--tokens", "1", "--tool-uses", "1", "--duration-ms", "1", "--dry-run"))
    # positive control, then a real launch and completion in the mirror to MEASURE the rows the recorder writes
    rc_ = mp("Rev/review/rev_review_attempt_receipts.jsonl")
    case("positive control: recorder D1 launch (dry)", "ACCEPT",
         run(rec, "launch", "--lane", "D1", *base, "--sent-file", msg1, "--model-ordered", "claude-opus-5-5", "--agent-model", "opus", "--expect-before", sha(rb(rc_)), "--dry-run"))
    case("mirror write: recorder D3 launch (real, mirror only)", "ACCEPT",
         run(rec, "launch", "--lane", "D3", *base, "--sent-file", msg3, "--model-ordered", "claude-fable-5-2", "--agent-model", "fable"))
    case("recorder: second launch of D3", "already has a launch row",
         run(rec, "launch", "--lane", "D3", *base, "--sent-file", msg3, "--model-ordered", "claude-fable-5-2", "--agent-model", "fable"))
    fx = os.path.join(OUT, "work", "fx_D3")
    att = json.loads(rb(mp("Rev/close/close_lanes.v1.json")).decode("utf-8"))["lanes"]["D3"]["attempt"]
    wb(os.path.join(fx, "D3_result.json"), (json.dumps({"attempt_id": att, "execution_id": att + "#e1", "verdict": "delivered", "deliverables": [],
                                                         "verification": [], "unresolved_uncertainty": []}) + "\n").encode("utf-8"))
    wb(os.path.join(fx, "outcome.txt"), b"COMPLETED\n")
    case("mirror write: recorder D3 completion (real, mirror only)", "ACCEPT",
         run(rec, "complete", "--lane", "D3", "--recorded-at", T, "--out", fx, "--outcome-file", os.path.join(fx, "outcome.txt"), "--tokens", "11", "--tool-uses", "7", "--duration-ms", "5"))
    rows = [json.loads(x) for x in rb(rc_).decode("utf-8").split("\n") if x.strip()]
    mine = [r for r in rows if r.get("attempt_id") == att]
    rowinfo = {r["record_kind"]: {"keys": sorted(r), "model": r.get("model"), "agent_model": r.get("agent_model"), "model_ordered": r.get("model_ordered"),
                                  "model_actual": r.get("model_actual"), "role": r.get("role"), "producer": r.get("producer")} for r in mine}
    done = [r for r in mine if r["record_kind"] == "completion"]
    probe = {}
    for k in ("tokens_notification_unit", "tool_uses", "model_actual", "outcome", "outputs"):
        probe[k] = (k in done[0]) if done else None
    # what earlier Revelation rows look like
    prior = [r for r in rows if r.get("attempt_id") != att]
    prior_launch_keys = sorted({k for r in prior if r.get("record_kind") == "launch" for k in r})
    prior_comp_keys = sorted({k for r in prior if r.get("record_kind") == "completion" for k in r})
    n_tok = sum(1 for r in prior if r.get("record_kind") == "completion" and "tokens_notification_unit" in r)
    n_comp = sum(1 for r in prior if r.get("record_kind") == "completion")
    models = sorted({str(r.get("model")) for r in prior if r.get("record_kind") == "launch"})
    RES["recorder_rows"] = {"written": rowinfo, "land_merged_lanes_reads": probe, "prior_launch_keys": prior_launch_keys, "prior_completion_keys": prior_comp_keys,
                            "prior_completions_with_tokens_notification_unit": [n_tok, n_comp], "prior_launch_models": models}
    print("recorder rows:", json.dumps(rowinfo, ensure_ascii=False)[:1800])
    print("keys land_merged_lanes.py line 68-93 reads from the completion row -> present?", probe)
    print("prior completion keys:", prior_comp_keys)
    print("prior launch keys:", prior_launch_keys)
    print("prior completions with tokens_notification_unit:", n_tok, "of", n_comp, "| prior launch models:", models)
    # merged params verify
    lp = json.loads(orig.decode("utf-8"))["lane_models"]
    good = {"schema": "m8_merged_lane_params.v1", "book": "Rev",
            "lane_models": {L: {"model": lp["MERGED_" + L]["model"], "agent_model": lp["MERGED_" + L]["agent_model"]} for L in "AB"},
            "lane_roles": {L: "lane %s on %s" % (L, lp["MERGED_" + L]["model"]) for L in "AB"}}
    bad = json.loads(json.dumps(good))
    bad["lane_models"]["A"], bad["lane_models"]["B"] = good["lane_models"]["B"], good["lane_models"]["A"]
    mpf = mp("Rev/close/merged_params.v1.json")
    wb(mpf, (json.dumps(bad, indent=1) + "\n").encode("utf-8"))
    case("merged params --verify: lane models swapped", "carry a model other than", run("Rev/close/gen_merged_params_rev.py", "--verify"))
    bad2 = json.loads(json.dumps(good))
    bad2["lane_roles"]["A"] = "lane A on Opus as a recorded grader_fallback (OW-25)"
    wb(mpf, (json.dumps(bad2, indent=1) + "\n").encode("utf-8"))
    case("merged params --verify: lane A role text without its model", "carry a model other than", run("Rev/close/gen_merged_params_rev.py", "--verify"))
    wb(mpf, (json.dumps(good, indent=1) + "\n").encode("utf-8"))
    case("positive control: merged params --verify on the right models", "ACCEPT", run("Rev/close/gen_merged_params_rev.py", "--verify"))
    RES["refusals"] = out


for stage in sys.argv[1:]:
    print("=====", stage)
    globals()["st_" + stage]()
    save()
