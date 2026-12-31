"""Adapter fix 2 (T2 finding 2): a NO SUCH VERSE residual is exempt only when a KEEP's substring contains that exact ref.
usage: adapter_fix2.py gate|fix|probe|restage
gate    : pin guard on the adapter; exit 1 unless CLEAR
fix     : count-asserted edit of residual_of; pre-image kept
probe   : in-memory residual_of on a synthetic tool line: no KEEP -> flagged; KEEP naming another ref -> flagged;
          KEEP naming the exact ref -> exempt; the pre-image flags all three
restage : the fixed adapter re-stages the installed base spec into scratch; 14 files byte-identical to Rom/tools, residual 0
"""
import hashlib, json, os, subprocess, sys, types
from pathlib import Path

SP = Path(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable")
S = Path(r"C:\Users\lowel\AppData\Local\Temp\claude\s\765481833964\scratchpad\rom_p0")
AD = SP / "Rom" / "tools" / "_adapt_tools_rom.py"
sha = lambda b: hashlib.sha256(b).hexdigest()  # noqa: E731
env = dict(os.environ, PYTHONUTF8="1")
OLD = "            if v < 1 or v > LAST_VERSE.get(c, 0):\n                residual.append(\"%s:%d: NO SUCH VERSE %s\" % (name, i, m.group(0)))\n"
NEW = ("            if (v < 1 or v > LAST_VERSE.get(c, 0)) and not any(m.group(0) in k for k, _why in keeps):\n"
       "                residual.append(\"%s:%d: NO SUCH VERSE %s\" % (name, i, m.group(0)))  # exempt only by a KEEP naming this exact ref\n")


def gate():
    r = subprocess.run([sys.executable, "-B", "campaign/_inflight_pin_guard.py", "--book", "Rom", "--target",
                        "Rom/tools/_adapt_tools_rom.py"], cwd=str(SP), capture_output=True, text=True, encoding="utf-8", env=env)
    v = json.loads(r.stdout)["verdict"]
    print(v)
    return 0 if v == "CLEAR" else 1


def fix():
    b = AD.read_bytes()
    h = sha(b)
    assert h.startswith("d28745ed5429"), h
    s = b.decode("utf-8")
    assert s.count(OLD) == 1, s.count(OLD)
    pre = AD.with_name(AD.name + ".pre_" + h[:12])
    assert not pre.exists()
    pre.write_bytes(b)
    nb = s.replace(OLD, NEW).encode("utf-8")
    tmp = AD.with_name(AD.name + ".tmp")
    tmp.write_bytes(nb)
    os.replace(tmp, AD)
    assert AD.read_bytes() == nb and nb.count(b"\r") == 0
    print(json.dumps({"pre": pre.name, "before": h, "after": sha(nb)}))
    return 0


def load(path):
    spec = types.ModuleType("_adapt_tools_rom_spec")
    spec.TOOLS, spec.SUBS, spec.KEEP = ["x.py"], {}, {}
    sys.modules["_adapt_tools_rom_spec"] = spec
    mod = types.ModuleType("ad%d" % abs(hash(str(path))))
    mod.__file__ = str(AD)                       # resolve rom_lib and the John tools beside the installed adapter
    exec(compile(path.read_text(encoding="utf-8"), str(path), "exec"), mod.__dict__)
    return mod


def probe():
    line = 'BAD = "web:Rom.16.25"  # a negative vector\n'
    res = {}
    for label, path in (("fixed", AD), ("pre_image", AD.with_name(AD.name + ".pre_d28745ed5429"))):
        m = load(path)
        out = {}
        for case, keep in (("no_keep", []), ("other_ref_keep", [("Rom.16.24", "x")]),
                           ("exact_ref_keep", [("web:Rom.16.25", "negative vector: 16:25 is not a verse")])):
            m.KEEP = {"x.py": keep}
            r = [x for x in m.residual_of("x.py", line) if "NO SUCH VERSE" in x]
            out[case] = bool(r)
        res[label] = out
    ok = (res["fixed"] == {"no_keep": True, "other_ref_keep": True, "exact_ref_keep": False}
          and all(res["pre_image"].values()))
    print(json.dumps({"flagged": res, "pass": ok}))
    return 0 if ok else 1


def restage():
    st = S / "verify_fix2" / "stage"
    assert not st.exists()
    r = subprocess.run([sys.executable, "-B", str(AD), "--stage", str(st)], cwd=str(SP), capture_output=True, text=True,
                       encoding="utf-8", env=env)
    rep = json.loads(r.stdout)
    names = sorted(p.name for p in st.iterdir() if p.is_file())
    diff = [n for n in names if (st / n).read_bytes() != (SP / "Rom" / "tools" / n).read_bytes()]
    print(json.dumps({"rc": r.returncode, "residual_count": rep.get("residual_count"), "files": len(names), "differ": diff}))
    return 0 if r.returncode == 0 and rep.get("residual_count") == 0 and len(names) == 14 and not diff else 1


if __name__ == "__main__":
    sys.exit({"gate": gate, "fix": fix, "probe": probe, "restage": restage}[sys.argv[1]]())
