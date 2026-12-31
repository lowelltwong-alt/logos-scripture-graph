"""Step-4 proofs in one mirror. usage: run_proof.py mirror_base|mirror. Runs tools only on mirror copies; writes work/proof_<name>.json."""
import hashlib, json, os, shutil, subprocess, sys
sys.stdout.reconfigure(encoding="utf-8")
OUT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
name = sys.argv[1]
tag = name.replace("/", "_"); ROOT = os.path.join(OUT, name.replace("/", os.sep), "M8_fable"); MSP = os.path.join(ROOT, "sp_durable")
SCR = os.path.join(OUT, tag + "_scr"); DRY = os.path.join(OUT, tag + "_dry_close")
env = dict(os.environ, PYTHONUTF8="1", PYTHONDONTWRITEBYTECODE="1", PYTHONIOENCODING="utf-8")
sha = lambda b: hashlib.sha256(b).hexdigest()
mp = lambda rel: os.path.join(MSP, rel.replace("/", os.sep))
rb = lambda rel: open(mp(rel), "rb").read()
R = {"mirror": name, "steps": {}, "twice": {}}


def run(key, *args, keep=600):
    p = subprocess.run([sys.executable, "-B", *args], cwd=MSP, capture_output=True, text=True, encoding="utf-8", env=env)
    R["steps"][key] = {"rc": p.returncode, "out": p.stdout[-keep:], "err": p.stderr[-400:]}
    return p


def put(rel, b):
    os.makedirs(os.path.dirname(mp(rel)), exist_ok=True)
    open(mp(rel), "wb").write(b)


pairs = os.path.join(OUT, "corrected", "close_spec_pairs.json") if name != "mirror_base" else os.path.join(SP, "Rev", "close", "landed", "CK1_e1", "close_spec_pairs.json")
if sha(rb("Rev/close/close_spec.v1.json")).startswith("bbc4dff8"):
    for k, extra in (("set_spec_text_dry", ["--dry-run"]), ("set_spec_text", [])):
        run(k, "campaign/close_kit/set_spec_text.py", "--spec", "Rev/close/close_spec.v1.json", "--expect-before",
            "bbc4dff87b8a4901bd29376a831496bb19efbd9dd26836618ba7f032f576020f", "--pairs", pairs, *extra)
R["spec_sha256"] = sha(rb("Rev/close/close_spec.v1.json"))
a = []
for i in (1, 2):
    run("make_close_params_%d" % i, "campaign/_make_close_params.py", "--book", "Rev", "--allow-pending")
    a.append(sha(rb("Rev/close/close_params.v1.json")))
R["twice"]["_make_close_params.py"] = a[0] == a[1]
a = []
for i in (1, 2):
    run("landed_manifest_%d" % i, "campaign/_build_landed_manifest.py", "--book", "Rev", "--write")
    a.append(sha(rb("Rev/close/rev_landed_outputs_manifest.v1.json")))
R["twice"]["_build_landed_manifest.py"] = a[0] == a[1]
put("Rev/close/rev_landed_outputs_manifest.frozen_for_close_lanes.v1.json", rb("Rev/close/rev_landed_outputs_manifest.v1.json"))
run("make_close_params_after_manifest", "campaign/_make_close_params.py", "--book", "Rev", "--allow-pending")
for f in ("method_change_proposals.Rev.candidate.jsonl", "proposer_notes.json"):
    put("Rev/close/landed/D3_e1/" + f, b'{"fixture": "D3 has not run; a stand-in for the mirror"}\n')
if not os.path.isfile(mp("Rev/review/lane_spec_D1.json")):
    tsha = sha(rb("Rev/close/close_lanes.v1.json"))
    run("make_close_lanes_dry", "campaign/close_kit/make_close_lanes.py", "--params", "Rev/close/lane_params.v1.json", "--expect-before", tsha, "--dry-run")
    run("make_close_lanes", "campaign/close_kit/make_close_lanes.py", "--params", "Rev/close/lane_params.v1.json", "--expect-before", tsha)
R["close_table_sha256"] = sha(rb("Rev/close/close_lanes.v1.json"))
R["briefs"] = {}
for L in ("D1", "D2", "D3", "D5"):
    got = []
    for i in (1, 2):
        p = run("brief_%s_%d" % (L, i), "Rev/review/build_close_launch_rev.py", "--spec", "lane_spec_%s.json" % L, "--dry-run", "--scr", SCR, keep=4000)
        try:
            j = json.loads(p.stdout)
            bb = open(os.path.join(SCR, "dry_review", "BRIEF_%s.md" % L), "rb").read(); mb = open(j["message"], "rb").read()
            got.append((sha(bb), sha(mb)))
            R["briefs"][L] = {k: j[k] for k in ("model", "agent_model", "pins", "brief_pin_check", "launch_message_check", "launch_message_gaps", "brief_sha256", "message_sha256")}
            t = bb.decode("utf-8")
            R["briefs"][L]["lane_model_lines"] = [s for s in t.split("\n") if s.startswith("LANE-MODEL:")]
            R["briefs"][L]["fallback_lines"] = [s.strip()[:160] for s in t.split("\n") if "fallback" in s]
            R["briefs"][L]["other_models_dirs"] = "other models' directories" in t
        except Exception as e:
            R["briefs"][L] = {"error": repr(e)[:200], "out": p.stdout[-300:], "err": p.stderr[-300:]}
    R["twice"]["build_close_launch_rev.py " + L] = len(got) == 2 and got[0] == got[1]
if not os.path.isfile(mp("Rev/close/support_sample.v1.json")):
    run("support_sample_write", "Rev/close/gen_support_sample_rev.py", "--write")
p = run("support_sample_check", "Rev/close/gen_support_sample_rev.py", "--check")
R["twice"]["gen_support_sample_rev.py"] = p.returncode == 0 and p.stdout.strip().endswith("MATCH")
sd = json.loads(rb("Rev/close/support_sample.v1.json").decode("utf-8"))
R["support_sample"] = {k: sd.get(k) for k in ("frame_size", "frame_size_l1_alone", "sample_size", "sample", "rows_outside_span_changed_after_the_lenses",
                                               "rows_l1_alone_would_keep_outside_the_frame")}
R["support_sample"]["sha256"] = sha(rb("Rev/close/support_sample.v1.json"))
for tool, args in (("gen_merged_params_rev.py", ["--method-version", "11", "--draft"]), ("gen_close_evidence_rev.py", ["--draft"])):
    o = [run("%s_%d" % (tool, i), "Rev/close/" + tool, *args, keep=6000).stdout for i in (1, 2)]
    R["twice"][tool + " --draft"] = o[0] == o[1] and bool(o[0])
    try:
        R[tool] = json.loads(o[0])
    except Exception:
        R[tool] = o[0][-500:]
p = run("close_dry", "campaign/_close_book.py", "--book", "Rev", "--m8-root", ROOT, "--dry-report", DRY, keep=1500)
try:
    g = json.load(open(os.path.join(DRY, "gates.json"), encoding="utf-8"))
    gl = g if isinstance(g, list) else g.get("gates") or g
    R["gates_shape"] = (type(g).__name__, list(gl[0]) if isinstance(gl, list) else list(g)[:8])
    nm = lambda x: x.get("gate") or x.get("name") or x.get("what")
    ok = lambda x: bool(x.get("met") if "met" in x else x.get("ok"))
    R["gates"] = [[nm(x), ok(x)] for x in gl]
    R["gates_n"] = len(gl); R["unmet_n"] = sum(1 for x in gl if not ok(x))
    R["gate_evidence"] = {nm(x): str(x.get("evidence") if "evidence" in x else x.get("detail"))[:260] for x in gl if "carrier" in str(nm(x)) or "WEB" in str(nm(x))}
    dr = json.load(open(os.path.join(DRY, "dry_report.json"), encoding="utf-8"))
    R["dry_report_models"] = {k: dr.get(k) for k in ("grader_model_from_carrier", "merged_lane_models_from_carrier")}
    R["dry_report_keys"] = list(dr)[:40]
except Exception as e:
    R["gates_error"] = repr(e)[:300]
json.dump(R, open(os.path.join(OUT, "work", "proof_%s.json" % tag), "w", encoding="utf-8", newline="\n"), ensure_ascii=False, indent=1)
print(name, "spec", R["spec_sha256"][:12], "table", R["close_table_sha256"][:12], "twice", R["twice"])
print("briefs", {L: (v.get("model"), v.get("brief_pin_check"), v.get("launch_message_check"), v.get("launch_message_gaps"), v.get("error")) for L, v in R["briefs"].items()})
print("support", R["support_sample"])
print("merged", {k: (v if k != "pending" else [x.get("pin") or x.get("text") or x.get("named_rows") for x in v]) for k, v in R["gen_merged_params_rev.py"].items()} if isinstance(R["gen_merged_params_rev.py"], dict) else R["gen_merged_params_rev.py"])
print("gates", R.get("gates_n"), "unmet", R.get("unmet_n"), R.get("gates_shape"), R.get("gates_error"), R.get("dry_report_models"))
for k, v in R["steps"].items():
    if v["rc"] != 0 and not k.startswith(("gen_", "support_sample_check")):
        print("RC", k, v["rc"], (v["err"] or v["out"])[-300:].replace("\n", " | "))
