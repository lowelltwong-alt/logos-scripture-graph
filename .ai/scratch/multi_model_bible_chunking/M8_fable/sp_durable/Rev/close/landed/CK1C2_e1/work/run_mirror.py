"""Run CK1's tools and the shared close tools on this lane's mirror only. Every path is under OUT."""
import hashlib, json, os, shutil, subprocess, sys
OUT = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_p0\lane_CK1C2"
MIR = os.path.join(OUT, "mirror", "M8_fable")
MSP = os.path.join(MIR, "sp_durable")
RUNS = os.path.join(OUT, "work", "runs")
os.makedirs(RUNS, exist_ok=True)
ENV = dict(os.environ, PYTHONDONTWRITEBYTECODE="1", PYTHONUTF8="1", PYTHONIOENCODING="utf-8")
LOG = []
def sha(b): return hashlib.sha256(b).hexdigest()
def fsha(rel):
    p = os.path.join(MSP, rel)
    return sha(open(p, "rb").read()) if os.path.isfile(p) else None
def run(step, *args):
    p = subprocess.run([sys.executable, "-B"] + list(args), cwd=MSP, capture_output=True, text=True, encoding="utf-8", errors="replace", env=ENV)
    open(os.path.join(RUNS, step + ".out"), "w", encoding="utf-8").write(p.stdout)
    open(os.path.join(RUNS, step + ".err"), "w", encoding="utf-8").write(p.stderr)
    e = {"step": step, "rc": p.returncode, "stdout_sha": sha(p.stdout.encode()), "tail": (p.stdout.strip()[-260:] if p.returncode == 0 else (p.stderr.strip() or p.stdout.strip())[-300:])}
    LOG.append(e)
    return p
stage = sys.argv[1] if len(sys.argv) > 1 else "all"
if stage in ("all", "a"):
    pairs = os.path.join(OUT, "work", "close_spec_pairs.json")
    base = "bbc4dff87b8a4901bd29376a831496bb19efbd9dd26836618ba7f032f576020f"
    run("spec_dry", "campaign/close_kit/set_spec_text.py", "--spec", "Rev/close/close_spec.v1.json", "--expect-before", base, "--pairs", pairs, "--dry-run")
    run("spec_apply", "campaign/close_kit/set_spec_text.py", "--spec", "Rev/close/close_spec.v1.json", "--expect-before", base, "--pairs", pairs)
    LOG.append({"step": "spec_after_sha", "sha": fsha("Rev/close/close_spec.v1.json"),
                "equals_ck1_install": fsha("Rev/close/close_spec.v1.json") == "a42964288a738fe5180cd73a726bef62e5cca74ce3442cdeabb4a70bdf472cba"})
    for i in (1, 2):
        run("landed_write_%d" % i, "campaign/_build_landed_manifest.py", "--book", "Rev", "--write")
        LOG.append({"step": "landed_sha_%d" % i, "sha": fsha("Rev/close/rev_landed_outputs_manifest.v1.json")})
    src = os.path.join(MSP, "Rev/close/rev_landed_outputs_manifest.v1.json")
    if os.path.isfile(src):
        shutil.copyfile(src, os.path.join(MSP, "Rev/close/rev_landed_outputs_manifest.frozen_for_close_lanes.v1.json"))
    for i in (1, 2):
        run("params_%d" % i, "campaign/_make_close_params.py", "--book", "Rev", "--allow-pending")
        LOG.append({"step": "params_sha_%d" % i, "sha": fsha("Rev/close/close_params.v1.json")})
    for i in (1, 2):
        run("support_%d" % i, "Rev/close/gen_support_sample_rev.py", "--write")
        LOG.append({"step": "support_sha_%d" % i, "sha": fsha("Rev/close/support_sample.v1.json")})
    run("support_check", "Rev/close/gen_support_sample_rev.py", "--check")
    for i in (1, 2):
        run("evidence_draft_%d" % i, "Rev/close/gen_close_evidence_rev.py", "--draft")
        run("merged_draft_%d" % i, "Rev/close/gen_merged_params_rev.py", "--method-version", "10", "--draft")
    t = fsha("Rev/close/close_lanes.v1.json")
    run("close_lanes_dry", "campaign/close_kit/make_close_lanes.py", "--params", "Rev/close/lane_params.v1.json", "--expect-before", t, "--dry-run")
    run("close_lanes", "campaign/close_kit/make_close_lanes.py", "--params", "Rev/close/lane_params.v1.json", "--expect-before", t)
    LOG.append({"step": "close_lanes_after", "sha": fsha("Rev/close/close_lanes.v1.json")})
    for L in ("D1", "D2", "D3", "D5"):
        for i in (1, 2):
            run("brief_%s_%d" % (L, i), "Rev/review/build_close_launch_rev.py", "--spec", "lane_spec_%s.json" % L, "--dry-run", "--scr", os.path.join(OUT, "dry"))
    dry = os.path.join(OUT, "dry_close")
    run("close_dry", "campaign/_close_book.py", "--book", "Rev", "--m8-root", MIR, "--dry-report", dry)
json.dump(LOG, open(os.path.join(OUT, "work", "run_log_%s.json" % stage), "w", encoding="utf-8"), indent=1, ensure_ascii=False)
for e in LOG:
    print(json.dumps(e, ensure_ascii=False)[:420])
