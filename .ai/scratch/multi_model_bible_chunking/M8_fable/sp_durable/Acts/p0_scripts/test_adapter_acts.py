"""Sandboxed selftest + mutation run of Acts/tools/_adapt_tools_acts.py (2026-12-09; modelled on
Rom/p0_scripts/test_adapter_rom.py 79a50d71c460). ACTS_TOOLS and ROM_TOOLS are rebound to a sandbox in this session's
scratchpad in every run; a fake spec module is injected; the real SP/Acts/tools and SP/Rom/tools trees are
fingerprinted before and after and must not change (a refusal test whose failure mode is a write must never point at
a real path). usage: python -B test_adapter_acts.py <sandbox_dir_outside_SP>"""
import contextlib
import hashlib
import io
import json
import shutil
import sys
import types
from pathlib import Path

REAL_SP = Path(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable")
ADAPTER = REAL_SP / "Acts" / "tools" / "_adapt_tools_acts.py"
REAL_TREES = [REAL_SP / "Acts" / "tools", REAL_SP / "Rom" / "tools"]
BOX = Path(sys.argv[1]).resolve() / "adapter_sandbox"
assert REAL_SP not in BOX.parents, "the sandbox must be outside SP"
sys.path.insert(0, str(REAL_SP / "Acts" / "tools"))
import acts_lib  # noqa: E402,F401  real, read-only; the adapter's `from acts_lib import` binds to this module

FAKE_TOOL = '''"""Docstring: Romans 3:28 and 433 verses stay here, unswapped."""
import rom_lib  # comment Rom stays
X = rom_lib.ref(3, 16)
ROM_RP = "Rom_rp.txt"
A = "Rom.2.38"
B = "sbl:Rom.28.29"
C = "rp:Rom.24.7"
D = "Rom.8.37"
E = "Rom.29.1"
W = "web:Rom.24.7"
S = "sbl:Rom.19.41"
F = f"Rom.{X}.1"
G = "Romans 1:1"
H = "identity holds"
I = "LAST_VERSE"
L = "MT_LAST_VERSE"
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
    """Exec the adapter source with ACTS_TOOLS/ROM_TOOLS rebound to the sandbox and a fake spec injected."""
    spec = types.ModuleType("_adapt_tools_acts_spec")
    spec.TOOLS, spec.SUBS, spec.KEEP = list(tools), dict(subs or {}), dict(keep or {})
    sys.modules["_adapt_tools_acts_spec"] = spec
    src = src.replace('ACTS_TOOLS = Path(__file__).resolve().parent\n',
                      'ACTS_TOOLS = Path(r"%s")\n' % (BOX / "Acts" / "tools"), 1)
    src = src.replace('ROM_TOOLS = SP / "Rom" / "tools"\n', 'ROM_TOOLS = Path(r"%s")\n' % (BOX / "Rom" / "tools"), 1)
    assert src.count(str(BOX)) == 2
    mod = types.ModuleType("adapter_under_test")
    mod.__file__ = str(BOX / "Acts" / "tools" / "_adapt_tools_acts.py")
    exec(compile(src, "adapter_under_test", "exec"), mod.__dict__)
    assert str(mod.ACTS_TOOLS).startswith(str(BOX)) and str(mod.ROM_TOOLS).startswith(str(BOX))
    return mod


def call(mod, argv):
    old = sys.argv
    sys.argv = ["_adapt_tools_acts.py"] + argv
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
    (BOX / "Acts" / "tools").mkdir(parents=True)
    (BOX / "Rom" / "tools").mkdir(parents=True)
    (BOX / "Rom" / "tools" / "fake_tool.py").write_text(FAKE_TOOL, encoding="utf-8", newline="\n")
    (BOX / "Rom" / "tools" / "clean_tool.py").write_text('import rom_lib\nA = "Rom.2.38"\n', encoding="utf-8",
                                                         newline="\n")


def suite(src):
    checks = []
    fresh_box()
    m = load(src, ["fake_tool.py"], keep={"fake_tool.py": [("kept identity line", "fixture")]})
    out, res = m.adapt("fake_tool.py")
    r = "\n".join(res)
    checks.append(("name swap", "import acts_lib" in out and "X = acts_lib.ref(3, 16)" in out))
    checks.append(("string swap incl. f-string", 'ACTS_RP = "Acts_rp.txt"' in out and 'A = "Acts.2.38"' in out
                   and 'F = f"Acts.{X}.1"' in out))
    checks.append(("docstring and comment untouched", '"""Docstring: Romans 3:28' in out and "# comment Rom stays" in out))
    checks.append(("the word Romans untouched and flagged", 'G = "Romans 1:1"' in out and 'G = "Romans 1:1"' in r))
    checks.append(("sbl 28:29 and 19:41 flagged, rp 24:7 not", "NOT ON THE SBLGNT FACE sbl:Acts.28.29" in r
                   and "NOT ON THE SBLGNT FACE sbl:Acts.19.41" in r and "rp:Acts.24.7" not in r))
    checks.append(("web 24:7 flagged", "NOT ON THE WEB FACE web:Acts.24.7" in r))
    checks.append(("8:37 and 29:1 are no verse", "NO SUCH VERSE Acts.8.37" in r and "NO SUCH VERSE Acts.29.1" in r))
    checks.append(("facts flagged: docstring Romans/433, identity, LAST_VERSE, Hebrew",
                   "fake_tool.py:1:" in r and 'H = "identity holds"' in r and 'I = "LAST_VERSE"' in r and "J = " in r))
    checks.append(("an underscore-prefixed numbering name is flagged (MT_LAST_VERSE)", 'L = "MT_LAST_VERSE"' in r))
    checks.append(("KEEP suppresses its line", "kept identity line" not in r))
    checks.append(("a clean line is clear", 'A = "Acts.2.38"' not in r))
    st = BOX / "stage"
    checks.append(("REFUSED stage into the toolkit",
                   "REFUSED" in str(call(load(src, ["clean_tool.py"]), ["--stage", str(BOX / "Acts" / "tools")])[1])))
    checks.append(("REFUSED install with residuals", (call(load(src, ["fake_tool.py"]), ["--stage", str(st)])[0] == "ok")
                   and "REFUSED" in str(call(load(src, ["fake_tool.py"]), ["--install", str(st)])[1])))
    checks.append(("REFUSED unknown mode", "REFUSED" in str(call(load(src, ["clean_tool.py"]), ["--bogus", str(st)])[1])))
    checks.append(("REFUSED protected", "REFUSED" in str(call(load(src, ["acts_lib.py"]), ["--stage", str(st)])[1])))
    st2 = BOX / "stage2"
    call(load(src, ["clean_tool.py"]), ["--stage", str(st2)])
    (st2 / "clean_tool.py").write_text("tampered\n", encoding="utf-8")
    checks.append(("REFUSED staged drift", "REFUSED" in str(call(load(src, ["clean_tool.py"]), ["--install", str(st2)])[1])))
    st3 = BOX / "stage3"
    call(load(src, ["clean_tool.py"]), ["--stage", str(st3)])
    (BOX / "Acts" / "tools" / "clean_tool.py").write_text("other\n", encoding="utf-8")
    checks.append(("REFUSED existing target differs",
                   "REFUSED" in str(call(load(src, ["clean_tool.py"]), ["--install", str(st3)])[1])))
    (BOX / "Acts" / "tools" / "clean_tool.py").unlink()
    ok = call(load(src, ["clean_tool.py"]), ["--install", str(st3)])
    checks.append(("clean install writes into the sandbox toolkit only", ok[0] == "ok"
                   and (BOX / "Acts" / "tools" / "clean_tool.py").read_text(encoding="utf-8")
                   == 'import acts_lib\nA = "Acts.2.38"\n'))
    return checks


MUTANTS = [
    ("stage-into-toolkit refusal removed", '    if mode == "--stage" and target.resolve() in (ACTS_TOOLS, ROM_TOOLS):\n'
     '        raise SystemExit("REFUSED: --stage writes to a scratch directory, never a toolkit directory")\n', ""),
    ("residual refusal removed", '        if report["residual"]:\n'
     '            raise SystemExit("REFUSED: %d unresolved residual lines" % len(report["residual"]))\n', ""),
    ("protected refusal removed", '        if name in PROTECTED:\n'
     '            raise SystemExit("REFUSED: %s is protected" % name)\n', ""),
    ("drift refusal removed", '            if staged != fresh:\n'
     '                raise SystemExit("REFUSED: staged %s no longer matches a fresh adaptation" % name)\n', ""),
    ("SBL face check removed", '            elif face == "sbl" and not sbl_prints(c, v) and not kept:\n'
     '                residual.append("%s:%d: NOT ON THE SBLGNT FACE %s" % (name, i, m.group(0)))\n', ""),
    ("WEB face check removed", '            elif face == "web" and (c, v) not in WEB_VERSES and not exact:\n'
     '                residual.append("%s:%d: NOT ON THE WEB FACE %s" % (name, i, m.group(0)))\n', ""),
    ("count-vs-number flag removed", r'|(?:\b|(?<=_))(?:LAST_VERSE|VERSE_COUNT|TOTAL_VERSES)\b', ""),
    ("underscore prefix dropped", r'(?:\b|(?<=_))(?:LAST_VERSE', r'\b(?:LAST_VERSE'),
    ("string map drops Rom", '            (re.compile(r"(?<![A-Za-z0-9])Rom(?![a-z])"), "Acts"),\n', ""),
    ("KEEP ignored", "        kept = any(k in line for k, _why in keeps)\n", "        kept = False\n"),
]


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    src = ADAPTER.read_text(encoding="utf-8")
    before = fp()
    ctl = suite(src)
    res = {"control": [n for n, ok in ctl if not ok]}
    for name, old, new in MUTANTS:
        assert src.count(old) == 1, (name, src.count(old))
        try:
            failed = [n for n, ok in suite(src.replace(old, new)) if not ok]
            res[name] = failed or "SURVIVED"
        except Exception as e:  # noqa: BLE001
            res[name] = "CRASH " + repr(e)[:100]
    after = fp()
    shutil.rmtree(BOX)
    killed = [n for n, _, _ in MUTANTS if isinstance(res[n], list) and res[n]]
    print(json.dumps({"adapter_sha256": hashlib.sha256(src.encode("utf-8")).hexdigest(), "control_checks": len(ctl),
                      "control_failed": res["control"], "mutants_killed": len(killed), "of": len(MUTANTS),
                      "detail": {n: res[n] for n, _, _ in MUTANTS}, "real_trees_unchanged": before == after},
                     ensure_ascii=False, indent=1))
    return 0 if not res["control"] and len(killed) == len(MUTANTS) and before == after else 1


if __name__ == "__main__":
    raise SystemExit(main())
