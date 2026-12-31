"""Verify and install a Romans tool-port lane (T1 or T3), step by step, each gated by exit code.
usage: lane_install.py LANE gate|stage|test|install
gate    : pin guard on every install target (spec + staged files); exits 1 unless ALL are CLEAR
stage   : the INSTALLED adapter --stage with the lane's spec into verify_LANE/stage2; every file byte-equal to the lane's
test    : a mirror (SP/Rom top-level files, Rom/tools, greek_substrate/tools) + stage2 files; runs the lane's test there
install : spec create-only at Rom/tools/_adapt_tools_rom_spec_<lane>.py, then adapter --install verify_LANE/stage2
          with --extra-spec pointing at the installed spec
"""
import hashlib, json, os, shutil, subprocess, sys
from pathlib import Path

SP = Path(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable")
S = Path(r"C:\Users\lowel\AppData\Local\Temp\claude\s\765481833964\scratchpad\rom_p0")
AD = SP / "Rom" / "tools" / "_adapt_tools_rom.py"
LANE = sys.argv[1]
low = LANE.lower()
SPEC_SRC = S / ("lane_" + LANE) / ("spec_%s.py" % low)
LANE_STAGE = S / ("lane_" + LANE) / "stage"
V = S / ("verify_" + LANE)
STAGE2 = V / "stage2"
SPEC_DST = SP / "Rom" / "tools" / ("_adapt_tools_rom_spec_%s.py" % low)
TEST = {"T1": "_test_tools_rom.py", "T3": "_test_marks_tools_rom.py"}[LANE]
sha = lambda b: hashlib.sha256(b).hexdigest()  # noqa: E731
env = dict(os.environ, PYTHONUTF8="1")


def staged_names():
    names = sorted(p.name for p in LANE_STAGE.iterdir() if p.is_file() and p.suffix == ".py")
    assert TEST in names, names
    return names


def gate():
    bad = {}
    for t in ["Rom/tools"] + ["Rom/tools/" + n for n in staged_names() if (SP / "Rom/tools" / n).exists()]:
        r = subprocess.run([sys.executable, "-B", "campaign/_inflight_pin_guard.py", "--book", "Rom", "--target", t],
                           cwd=str(SP), capture_output=True, text=True, encoding="utf-8", env=env)
        try:
            v = json.loads(r.stdout)["verdict"]
        except Exception:
            v = "UNREADABLE " + r.stdout[-120:]
        if v != "CLEAR":
            bad[t] = v
    print(json.dumps({"not_clear": bad, "existing_targets": [n for n in staged_names() if (SP / "Rom/tools" / n).exists()]}))
    return 1 if bad else 0


def stage():
    assert not STAGE2.exists()
    r = subprocess.run([sys.executable, "-B", str(AD), "--stage", str(STAGE2), "--extra-spec", str(SPEC_SRC)],
                       cwd=str(SP), capture_output=True, text=True, encoding="utf-8", env=env)
    rep = json.loads(r.stdout)
    diff = [n for n in staged_names() if sha((STAGE2 / n).read_bytes()) != sha((LANE_STAGE / n).read_bytes())]
    out = {"rc": r.returncode, "residual_count": rep.get("residual_count"), "files": staged_names(), "differ": diff,
           "spec_sha256": sha(SPEC_SRC.read_bytes())}
    print(json.dumps(out))
    return 0 if r.returncode == 0 and rep.get("residual_count") == 0 and not diff else 1


def test():
    m = V / "mirror"
    assert not m.exists()
    rom = m / "M8" / "sp_durable" / "Rom"
    (rom / "tools").mkdir(parents=True)
    for p in (SP / "Rom").iterdir():
        if p.is_file():
            shutil.copy2(p, rom / p.name)
    for p in (SP / "Rom" / "tools").iterdir():
        if p.is_file() and p.suffix in (".py", ".json", ".md", ".txt"):
            shutil.copy2(p, rom / "tools" / p.name)
    shutil.copytree(SP.parent / "greek_substrate" / "tools", m / "M8" / "greek_substrate" / "tools",
                    ignore=shutil.ignore_patterns("__pycache__"))
    for n in staged_names():
        shutil.copy2(STAGE2 / n, rom / "tools" / n)
    tmp = V / "tmp"
    tmp.mkdir()
    e = dict(env, TMP=str(tmp), TEMP=str(tmp), TMPDIR=str(tmp))
    r = subprocess.run([sys.executable, "-B", str(rom / "tools" / TEST)], cwd=str(rom / "tools"), capture_output=True,
                       text=True, encoding="utf-8", env=e)
    (V / "test_stdout.txt").write_text(r.stdout, encoding="utf-8", newline="\n")
    (V / "test_stderr.txt").write_text(r.stderr, encoding="utf-8", newline="\n")
    print(json.dumps({"rc": r.returncode, "tail": r.stdout[-400:], "stderr_tail": r.stderr[-300:]}, ensure_ascii=False))
    return r.returncode


def install():
    assert not SPEC_DST.exists()
    b = SPEC_SRC.read_bytes()
    assert b.count(b"\r") == 0
    with open(SPEC_DST, "xb") as fh:
        fh.write(b)
    r = subprocess.run([sys.executable, "-B", str(AD), "--install", str(STAGE2), "--extra-spec", str(SPEC_DST)],
                       cwd=str(SP), capture_output=True, text=True, encoding="utf-8", env=env)
    print(json.dumps({"spec": str(SPEC_DST), "spec_sha256": sha(b), "rc": r.returncode, "out": r.stdout[-900:],
                      "err": r.stderr[-300:]}))
    return r.returncode


if __name__ == "__main__":
    sys.exit({"gate": gate, "stage": stage, "test": test, "install": install}[sys.argv[2]]())
