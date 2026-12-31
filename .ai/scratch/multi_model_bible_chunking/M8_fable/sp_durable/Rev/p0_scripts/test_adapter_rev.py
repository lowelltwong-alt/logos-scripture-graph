"""Sandboxed selftest + mutation run of rev_p0/_adapt_tools_rev.py (the staged adapter, before install).
REV_TOOLS and ROM_TOOLS are rebound to a scratch sandbox in every run; a fake spec module is injected; the real
SP/Rev/tools and SP/Rom/tools trees are fingerprinted before and after and must not change (John near-miss lesson:
a refusal test whose failure mode is a write must never point at a real path).
Ported 2026-12-09 from Rom/p0_scripts/test_adapter_rom.py: the fixtures are Revelation's (sbl:Rev.12.18 is a real
verse; a bare or rp: Rev.12.18 is not), a no-partial-install check covers the K2-D3 fix, and each mutant's anchor is
located by a marker substring in the adapter source (no hand-escaped regex text)."""
import contextlib
import hashlib
import io
import json
import shutil
import sys
import types
from pathlib import Path

HERE = Path(__file__).resolve().parent
ADAPTER = HERE / "_adapt_tools_rev.py"
REAL_SP = Path(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable")
REAL_TREES = [REAL_SP / "Rev" / "tools", REAL_SP / "Rom" / "tools"]
BOX = HERE / "adapter_sandbox"
sys.path.insert(0, str(REAL_SP / "Rev" / "tools"))
import rev_lib  # noqa: E402,F401  real, read-only

FAKE_TOOL = '''"""Docstring: Romans 3:28 and 433 verses stay here, unswapped."""
import rom_lib  # comment Rom stays
X = rom_lib.ref(3, 28)
ROM_RP = "Rom_rp.txt"
A = "Rom.3.16"
B = "sbl:Rom.12.18"
C = "rp:Rom.12.18"
D = "Rom.12.18"
E = "Rom.22.25"
F = f"Rom.{X}.1"
G = "Romans 1:1"
H = "identity holds"
I = "doxology at 14:24"
J = "\u05d0"
K = "kept identity line"
L = "from prompt"
'''


def fp():
    h = hashlib.sha256()
    for t in REAL_TREES:
        for p in sorted(t.rglob("*")):
            if p.is_file():
                h.update(str(p.relative_to(REAL_SP)).encode() + hashlib.sha256(p.read_bytes()).digest())
    return h.hexdigest()


def load(src, tools, keep=None, subs=None):
    """Exec the adapter source with REV_TOOLS/ROM_TOOLS rebound to the sandbox and a fake spec injected."""
    spec = types.ModuleType("_adapt_tools_rev_spec")
    spec.TOOLS, spec.SUBS, spec.KEEP = list(tools), dict(subs or {}), dict(keep or {})
    sys.modules["_adapt_tools_rev_spec"] = spec
    src = src.replace('REV_TOOLS = Path(__file__).resolve().parent\n',
                      'REV_TOOLS = Path(r"%s")\n' % (BOX / "Rev" / "tools"), 1)
    src = src.replace('ROM_TOOLS = SP / "Rom" / "tools"\n', 'ROM_TOOLS = Path(r"%s")\n' % (BOX / "Rom" / "tools"), 1)
    assert str(BOX) in src
    mod = types.ModuleType("adapter_under_test")
    mod.__file__ = str(BOX / "Rev" / "tools" / "_adapt_tools_rev.py")
    exec(compile(src, "adapter_under_test", "exec"), mod.__dict__)
    assert str(mod.REV_TOOLS).startswith(str(BOX)) and str(mod.ROM_TOOLS).startswith(str(BOX))
    return mod


def call(mod, argv):
    old = sys.argv
    sys.argv = ["_adapt_tools_rev.py"] + argv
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
    (BOX / "Rev" / "tools").mkdir(parents=True)
    (BOX / "Rom" / "tools").mkdir(parents=True)
    (BOX / "Rom" / "tools" / "fake_tool.py").write_text(FAKE_TOOL, encoding="utf-8", newline="\n")
    (BOX / "Rom" / "tools" / "clean_tool.py").write_text('import rom_lib\nA = "Rom.3.16"\n', encoding="utf-8", newline="\n")
    (BOX / "Rom" / "tools" / "clean_tool2.py").write_text('import rom_lib\nB = "Rom.4.1"\n', encoding="utf-8", newline="\n")


def suite(src):
    checks = []
    fresh_box()
    m = load(src, ["fake_tool.py"], keep={"fake_tool.py": [("kept identity line", "fixture")]})
    out, res = m.adapt("fake_tool.py")
    r = "\n".join(res)
    checks.append(("name swap", "import rev_lib" in out and "X = rev_lib.ref(3, 28)" in out))
    checks.append(("string swap incl. f-string", 'REV_RP = "Rev_rp.txt"' in out and 'A = "Rev.3.16"' in out
                   and 'F = f"Rev.{X}.1"' in out))
    checks.append(("docstring and comment untouched", '"""Docstring: Romans 3:28' in out and "# comment Rom stays" in out))
    checks.append(("Romans, from and prompt are not swapped; from/prompt is not flagged",
                   'G = "Romans 1:1"' in out and 'L = "from prompt"' in out and 'L = "from prompt"' not in r))
    checks.append(("sbl:Rev.12.18 is a real verse; a bare or rp: Rev.12.18 is no verse",
                   "sbl:Rev.12.18" not in r and "NO SUCH VERSE rp:Rev.12.18" in r and "NO SUCH VERSE Rev.12.18" in r))
    checks.append(("Rev.22.25 is no verse", "NO SUCH VERSE Rev.22.25" in r))
    checks.append(("facts flagged: docstring Romans/433, Romans, identity, doxology 14:24, Hebrew",
                   "fake_tool.py:1:" in r and 'G = "Romans 1:1"' in r and 'H = "identity holds"' in r
                   and 'I = "doxology at 14:24"' in r and "J = " in r))
    checks.append(("KEEP suppresses its line", "kept identity line" not in r))
    checks.append(("a clean line is clear", 'A = "Rev.3.16"' not in r))
    # refusals, all inside the sandbox
    st = BOX / "stage"
    checks.append(("REFUSED stage into the toolkit",
                   "REFUSED" in str(call(load(src, ["clean_tool.py"]), ["--stage", str(BOX / "Rev" / "tools")])[1])))
    checks.append(("REFUSED install with residuals", (call(load(src, ["fake_tool.py"]), ["--stage", str(st)])[0] == "ok")
                   and "REFUSED" in str(call(load(src, ["fake_tool.py"]), ["--install", str(st)])[1])))
    checks.append(("REFUSED unknown mode", "REFUSED" in str(call(load(src, ["clean_tool.py"]), ["--bogus", str(st)])[1])))
    checks.append(("REFUSED protected", "REFUSED" in str(call(load(src, ["rev_lib.py"]), ["--stage", str(st)])[1])))
    st2 = BOX / "stage2"
    call(load(src, ["clean_tool.py"]), ["--stage", str(st2)])
    (st2 / "clean_tool.py").write_text("tampered\n", encoding="utf-8")
    checks.append(("REFUSED staged drift", "REFUSED" in str(call(load(src, ["clean_tool.py"]), ["--install", str(st2)])[1])))
    st4 = BOX / "stage4"
    call(load(src, ["clean_tool.py", "clean_tool2.py"]), ["--stage", str(st4)])
    (st4 / "clean_tool2.py").write_text("tampered\n", encoding="utf-8")
    part = call(load(src, ["clean_tool.py", "clean_tool2.py"]), ["--install", str(st4)])
    checks.append(("a refused install writes nothing (no partial install, K2-D3)",
                   "REFUSED" in str(part[1]) and not (BOX / "Rev" / "tools" / "clean_tool.py").exists()))
    st3 = BOX / "stage3"
    call(load(src, ["clean_tool.py"]), ["--stage", str(st3)])
    (BOX / "Rev" / "tools" / "clean_tool.py").write_text("other\n", encoding="utf-8")
    checks.append(("REFUSED existing target differs",
                   "REFUSED" in str(call(load(src, ["clean_tool.py"]), ["--install", str(st3)])[1])))
    (BOX / "Rev" / "tools" / "clean_tool.py").unlink()
    ok = call(load(src, ["clean_tool.py"]), ["--install", str(st3)])
    checks.append(("clean install writes into the sandbox toolkit only", ok[0] == "ok"
                   and (BOX / "Rev" / "tools" / "clean_tool.py").read_text(encoding="utf-8")
                   == 'import rev_lib\nA = "Rev.3.16"\n'))
    return checks


def line_with(src, marker):
    """The one full source line (with its newline) that contains marker; asserted unique."""
    hits = [ln for ln in src.splitlines(keepends=True) if marker in ln]
    assert len(hits) == 1, (marker, len(hits))
    return hits[0]


sys.stdout.reconfigure(encoding="utf-8")
SRC = ADAPTER.read_text(encoding="utf-8")
MUTANTS = [
    ("stage-into-toolkit refusal removed",
     line_with(SRC, 'if mode == "--stage" and target.resolve() in') + line_with(SRC, "never a toolkit directory"), ""),
    ("residual refusal removed",
     line_with(SRC, 'if report["residual"]:') + line_with(SRC, "unresolved residual lines"), ""),
    ("protected refusal removed", line_with(SRC, "if name in PROTECTED:") + line_with(SRC, "is protected"), ""),
    ("drift refusal removed",
     line_with(SRC, "if staged != fresh_by_name[name]:") + line_with(SRC, "REFUSED: staged %s no longer matches"), ""),
    ("sbl face clamp removed", line_with(SRC, 'lv = SBL_LAST_VERSE if face == "sbl" else LAST_VERSE'),
     "            lv = LAST_VERSE\n"),
    ("Romans fact pattern removed", line_with(SRC, "# Romans facts"), ""),
    ("string map drops Rom", line_with(SRC, 'Rom(?![a-z])"), "Rev"),\n'), ""),
    ("KEEP ignored", line_with(SRC, "kept = any(k in line for k, _why in keeps)"), "        kept = False\n"),
    ("install writes inside the verify loop", line_with(SRC, "            dst = REV_TOOLS / name\n"),
     "            dst = REV_TOOLS / name\n            None if dst.exists() else dst.write_text(fresh_by_name[name], "
     "encoding=\"utf-8\", newline=\"\\n\")\n"),
]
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
