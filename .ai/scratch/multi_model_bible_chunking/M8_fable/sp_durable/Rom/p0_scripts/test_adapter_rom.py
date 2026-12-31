"""Sandboxed selftest + mutation run of rom_p0/_adapt_tools_rom.py (the staged adapter, before install).
ROM_TOOLS and JOHN_TOOLS are rebound to a scratch sandbox in every run; a fake spec module is injected; the real
SP/Rom/tools and SP/John/tools trees are fingerprinted before and after and must not change (John near-miss lesson:
a refusal test whose failure mode is a write must never point at a real path)."""
import contextlib, hashlib, io, json, shutil, sys, types
from pathlib import Path

HERE = Path(__file__).resolve().parent
ADAPTER = HERE / "_adapt_tools_rom.py"
REAL_SP = Path(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable")
REAL_TREES = [REAL_SP / "Rom" / "tools", REAL_SP / "John" / "tools"]
BOX = HERE / "adapter_sandbox"
sys.path.insert(0, str(REAL_SP / "Rom" / "tools"))
import rom_lib  # noqa: E402  real, read-only

FAKE_TOOL = '''"""Docstring: John 3:16 and 879 verses stay here, unswapped."""
import john_lib  # comment John stays
X = john_lib.ref(3, 16)
JOHN_RP = "John_rp.txt"
A = "John.3.16"
B = "sbl:John.14.24"
C = "rp:John.14.24"
D = "John.16.25"
E = "John.21.25"
F = f"John.{X}.1"
G = "1John.1.1"
H = "identity holds"
I = "PA.csv"
J = "\u05d0"
K = "kept identity line"
'''


def fp():
    h = hashlib.sha256()
    for t in REAL_TREES:
        for p in sorted(t.rglob("*")):
            if p.is_file():
                h.update(str(p.relative_to(REAL_SP)).encode() + hashlib.sha256(p.read_bytes()).digest())
    return h.hexdigest()


def load(src, tools, keep=None, subs=None):
    """Exec the adapter source with ROM_TOOLS/JOHN_TOOLS rebound to the sandbox and a fake spec injected."""
    spec = types.ModuleType("_adapt_tools_rom_spec")
    spec.TOOLS, spec.SUBS, spec.KEEP = list(tools), dict(subs or {}), dict(keep or {})
    sys.modules["_adapt_tools_rom_spec"] = spec
    src = src.replace('ROM_TOOLS = Path(__file__).resolve().parent\n',
                      'ROM_TOOLS = Path(r"%s")\n' % (BOX / "Rom" / "tools"), 1)
    src = src.replace('JOHN_TOOLS = SP / "John" / "tools"\n', 'JOHN_TOOLS = Path(r"%s")\n' % (BOX / "John" / "tools"), 1)
    assert str(BOX) in src
    mod = types.ModuleType("adapter_under_test")
    mod.__file__ = str(BOX / "Rom" / "tools" / "_adapt_tools_rom.py")
    exec(compile(src, "adapter_under_test", "exec"), mod.__dict__)
    assert str(mod.ROM_TOOLS).startswith(str(BOX)) and str(mod.JOHN_TOOLS).startswith(str(BOX))
    return mod


def call(mod, argv):
    old = sys.argv
    sys.argv = ["_adapt_tools_rom.py"] + argv
    buf = io.StringIO()
    try:
        with contextlib.redirect_stdout(buf):
            mod.sys.stdout = buf
            buf.reconfigure = lambda **k: None
            rc = mod.main()
        return ("ok", rc, buf.getvalue())
    except SystemExit as e:
        return ("exit", str(e), buf.getvalue())
    except Exception as e:  # the guarded path ran without its refusal: not a refusal
        return ("crash", repr(e)[:120], buf.getvalue())
    finally:
        sys.argv = old
        sys.stdout = sys.__stdout__


def fresh_box():
    if BOX.exists():
        shutil.rmtree(BOX)
    (BOX / "Rom" / "tools").mkdir(parents=True)
    (BOX / "John" / "tools").mkdir(parents=True)
    (BOX / "John" / "tools" / "fake_tool.py").write_text(FAKE_TOOL, encoding="utf-8", newline="\n")
    (BOX / "John" / "tools" / "clean_tool.py").write_text('import john_lib\nA = "John.3.16"\n', encoding="utf-8", newline="\n")


def suite(src):
    checks = []
    fresh_box()
    m = load(src, ["fake_tool.py"], keep={"fake_tool.py": [("kept identity line", "fixture")]})
    out, res = m.adapt("fake_tool.py")
    r = "\n".join(res)
    checks.append(("name swap", "import rom_lib" in out and "X = rom_lib.ref(3, 16)" in out))
    checks.append(("string swap incl. f-string", 'ROM_RP = "Rom_rp.txt"' in out and 'A = "Rom.3.16"' in out
                   and 'F = f"Rom.{X}.1"' in out))
    checks.append(("docstring and comment untouched", '"""Docstring: John 3:16' in out and "# comment John stays" in out))
    checks.append(("1John untouched and not a Rom ref", 'G = "1John.1.1"' in out and "1John" not in r.replace("Docstring", "")))
    checks.append(("sbl:Rom.14.24 flagged, rp:Rom.14.24 not", "NOT ON THE SBLGNT FACE sbl:Rom.14.24" in r
                   and "rp:Rom.14.24" not in r))
    checks.append(("Rom.16.25 and Rom.21.25 are no verse", "NO SUCH VERSE Rom.16.25" in r and "NO SUCH VERSE Rom.21.25" in r))
    checks.append(("facts flagged: docstring John/879, identity, PA.csv, Hebrew",
                   "fake_tool.py:1:" in r and 'H = "identity holds"' in r and 'I = "PA.csv"' in r and "J = " in r))
    checks.append(("KEEP suppresses its line", "kept identity line" not in r))
    checks.append(("a clean line is clear", 'A = "Rom.3.16"' not in r))
    # refusals, all inside the sandbox
    st = BOX / "stage"
    checks.append(("REFUSED stage into the toolkit", "REFUSED" in str(call(load(src, ["clean_tool.py"]), ["--stage", str(BOX / "Rom" / "tools")])[1])))
    checks.append(("REFUSED install with residuals", (call(load(src, ["fake_tool.py"]), ["--stage", str(st)])[0] == "ok")
                   and "REFUSED" in str(call(load(src, ["fake_tool.py"]), ["--install", str(st)])[1])))
    checks.append(("REFUSED unknown mode", "REFUSED" in str(call(load(src, ["clean_tool.py"]), ["--bogus", str(st)])[1])))
    checks.append(("REFUSED protected", "REFUSED" in str(call(load(src, ["rom_lib.py"]), ["--stage", str(st)])[1])))
    st2 = BOX / "stage2"
    call(load(src, ["clean_tool.py"]), ["--stage", str(st2)])
    (st2 / "clean_tool.py").write_text("tampered\n", encoding="utf-8")
    checks.append(("REFUSED staged drift", "REFUSED" in str(call(load(src, ["clean_tool.py"]), ["--install", str(st2)])[1])))
    st3 = BOX / "stage3"
    call(load(src, ["clean_tool.py"]), ["--stage", str(st3)])
    (BOX / "Rom" / "tools" / "clean_tool.py").write_text("other\n", encoding="utf-8")
    checks.append(("REFUSED existing target differs", "REFUSED" in str(call(load(src, ["clean_tool.py"]), ["--install", str(st3)])[1])))
    (BOX / "Rom" / "tools" / "clean_tool.py").unlink()
    ok = call(load(src, ["clean_tool.py"]), ["--install", str(st3)])
    checks.append(("clean install writes into the sandbox toolkit only", ok[0] == "ok"
                   and (BOX / "Rom" / "tools" / "clean_tool.py").read_text(encoding="utf-8") == 'import rom_lib\nA = "Rom.3.16"\n'))
    return checks


MUTANTS = [
    ("stage-into-toolkit refusal removed", '    if mode == "--stage" and target.resolve() in (ROM_TOOLS, JOHN_TOOLS):\n        raise SystemExit("REFUSED: --stage writes to a scratch directory, never a toolkit directory")\n', ""),
    ("residual refusal removed", '        if report["residual"]:\n            raise SystemExit("REFUSED: %d unresolved residual lines" % len(report["residual"]))\n', ""),
    ("protected refusal removed", '        if name in PROTECTED:\n            raise SystemExit("REFUSED: %s is protected" % name)\n', ""),
    ("drift refusal removed", '            if staged != fresh:\n                raise SystemExit("REFUSED: staged %s no longer matches a fresh adaptation" % name)\n', ""),
    ("SBL face check removed", '            elif face == "sbl" and not sbl_prints(c, v) and not kept:\n                residual.append("%s:%d: NOT ON THE SBLGNT FACE %s" % (name, i, m.group(0)))\n', ""),
    ("John fact pattern removed", '    r"|\\b87[89]\\b|\\b21 chapters|\\b5:4\\b|\\b7:53\\b|\\b8:11\\b|[Pp]ericope|\\bPA\\b|PA\\.csv|[\\u27e6\\u27e7]"  # John facts\n', ""),
    ("string map drops John", '            (re.compile(r"(?<![A-Za-z0-9])John(?![a-z])"), "Rom"),\n', ""),
    ("KEEP ignored", "        kept = any(k in line for k, _why in keeps)\n", "        kept = False\n"),
]

sys.stdout.reconfigure(encoding="utf-8")
SRC = ADAPTER.read_text(encoding="utf-8")
before = fp()
ctl = suite(SRC)
res = {"control": [n for n, ok in ctl if not ok]}
for name, old, new in MUTANTS:
    assert SRC.count(old) == 1, (name, SRC.count(old))
    try:
        failed = [n for n, ok in suite(SRC.replace(old, new)) if not ok]
        res[name] = failed or "SURVIVED"
    except Exception as e:
        res[name] = "CRASH " + repr(e)[:100]
after = fp()
shutil.rmtree(BOX)
killed = [n for n, _, _ in MUTANTS if isinstance(res[n], list) and res[n]]
print(json.dumps({"control_checks": len(ctl), "control_failed": res["control"], "mutants_killed": len(killed),
                  "of": len(MUTANTS), "detail": {n: res[n] for n, _, _ in MUTANTS},
                  "real_trees_unchanged": before == after}, ensure_ascii=False, indent=1))
