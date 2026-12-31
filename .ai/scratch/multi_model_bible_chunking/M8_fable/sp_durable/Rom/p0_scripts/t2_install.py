"""T2 install, step by step, each gated. usage: t2_install.py gate|fix|spec|stage|install
gate    : pin guard on every target; exits 1 unless ALL are CLEAR (the near-miss control: a verdict is asserted, never printed)
fix     : adapter FACT John arm gets the (?<=\\b) lookbehind (T2 finding 1); pre-image kept; count-asserted on line 68
spec    : install the lane spec create-only at Rom/tools/_adapt_tools_rom_spec.py
stage   : run the installed adapter --stage into scratch verify_T2/stage2 and compare with the lane's stage
install : run the installed adapter --install verify_T2/stage2
"""
import hashlib, json, os, subprocess, sys
from pathlib import Path

SP = Path(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable")
S = Path(r"C:\Users\lowel\AppData\Local\Temp\claude\s\765481833964\scratchpad\rom_p0")
AD = SP / "Rom" / "tools" / "_adapt_tools_rom.py"
SPEC_SRC = S / "lane_T2" / "mirror" / "M8" / "sp_durable" / "Rom" / "tools" / "_adapt_tools_rom_spec.py"
LANE_STAGE = S / "lane_T2" / "stage"
STAGE2 = S / "verify_T2" / "stage2"
sha = lambda b: hashlib.sha256(b).hexdigest()  # noqa: E731
env = dict(os.environ, PYTHONUTF8="1")


def targets():
    names = sorted(p.name for p in LANE_STAGE.iterdir() if p.is_file())
    assert len(names) == 14, names
    return ["Rom/tools/_adapt_tools_rom.py", "Rom/tools/_adapt_tools_rom_spec.py"] + ["Rom/tools/" + n for n in names]


def gate():
    bad = {}
    for t in targets():
        r = subprocess.run([sys.executable, "-B", "campaign/_inflight_pin_guard.py", "--book", "Rom", "--target", t],
                           cwd=str(SP), capture_output=True, text=True, encoding="utf-8", env=env)
        v = json.loads(r.stdout)["verdict"]
        if v != "CLEAR":
            bad[t] = v
    print(json.dumps({"targets": len(targets()), "not_clear": bad}))
    return 1 if bad else 0


def fix():
    b = AD.read_bytes()
    h = sha(b)
    assert h.startswith("537ecb3f89cc"), h
    lines = b.decode("utf-8").split("\n")
    old = '    r"(?<![A-Za-z0-9])(?:John|JOHN|john)(?![a-z])|'
    new = '    r"(?:(?<![A-Za-z0-9])|(?<=\\\\b))(?:John|JOHN|john)(?![a-z])|'
    assert lines[67].startswith(old) and sum(ln.startswith(old) for ln in lines) == 1, lines[67][:80]
    lines[67] = new + lines[67][len(old):]
    pre = AD.with_name(AD.name + ".pre_" + h[:12])
    assert not pre.exists()
    pre.write_bytes(b)
    nb = "\n".join(lines).encode("utf-8")
    tmp = AD.with_name(AD.name + ".tmp")
    tmp.write_bytes(nb)
    os.replace(tmp, AD)
    assert AD.read_bytes() == nb and nb.count(b"\r") == 0
    print(json.dumps({"pre": pre.name, "before": h, "after": sha(nb), "line68": lines[67][:90]}))
    return 0


def spec():
    t = SP / "Rom" / "tools" / "_adapt_tools_rom_spec.py"
    assert not t.exists()
    b = SPEC_SRC.read_bytes()
    assert sha(b) == "1a1514ad2f80a2a63a7a5c6d166183092b9d676d86c88c7149c53481ea8c0a21" and b.count(b"\r") == 0
    tmp = t.with_name(t.name + ".tmp")
    tmp.write_bytes(b)
    os.replace(tmp, t)
    print(json.dumps({"installed": str(t), "sha256": sha(t.read_bytes())}))
    return 0


def stage():
    assert not STAGE2.exists()
    r = subprocess.run([sys.executable, "-B", str(AD), "--stage", str(STAGE2)], cwd=str(SP), capture_output=True,
                       text=True, encoding="utf-8", env=env)
    rep = json.loads(r.stdout)
    a = sorted(p.name for p in STAGE2.iterdir() if p.is_file())
    b = sorted(p.name for p in LANE_STAGE.iterdir() if p.is_file())
    diff = [n for n in a if (STAGE2 / n).read_bytes() != (LANE_STAGE / n).read_bytes()]
    print(json.dumps({"rc": r.returncode, "residual_count": rep.get("residual_count"), "files": len(a),
                      "same_names": a == b, "differ": diff}))
    return 0 if r.returncode == 0 and rep.get("residual_count") == 0 and a == b and not diff else 1


def install():
    r = subprocess.run([sys.executable, "-B", str(AD), "--install", str(STAGE2)], cwd=str(SP), capture_output=True,
                       text=True, encoding="utf-8", env=env)
    print(r.stdout[-1500:], r.stderr[-500:])
    return r.returncode


if __name__ == "__main__":
    sys.exit({"gate": gate, "fix": fix, "spec": spec, "stage": stage, "install": install}[sys.argv[1]]())
