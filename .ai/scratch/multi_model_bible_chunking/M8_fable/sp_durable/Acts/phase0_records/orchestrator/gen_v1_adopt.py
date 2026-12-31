"""Prepare, in scratch only, Acts' adoption of Romans' V1 ngram7.py (cleared for the adapter books by the main M8
session, 2026-12-09) and the port of Romans' mask test. Installs nothing.
1. Candidate base spec: one SUB (the docstring names the book's own inventory) and lineage KEEPs for the Rom V1 lines.
   Proof: stage all base tools through the INSTALLED adapter with the candidate as --extra-spec: residual 0, and every
   staged tool byte-equal to the installed one except ngram7.py.
2. Extra spec _adapt_tools_acts_spec_ngm.py for _test_ngram7_mask.py: the pre-image name, the real-row arm guarded
   (NOT RUN before W0), the docstring's row line, and a lineage KEEP. Proof: stage residual 0, compiles.
usage: gen_v1_adopt.py OUTDIR"""
import hashlib
import json
import subprocess
import sys
from pathlib import Path

SP = Path(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable")
T, R = SP / "Acts" / "tools", SP / "Rom" / "tools"
OUT = Path(sys.argv[1])
OUT.mkdir(parents=True, exist_ok=True)
sha = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()  # noqa: E731
PIN = {T / "_adapt_tools_acts_spec.py": "a698dff1d499259fcaa6a6c73cbf6e8ca7ba7f3a8d40505e17cac1d38c088881",
       T / "_adapt_tools_acts.py": "6cfb24957d7624bc60c2a93e8a252b216ea82bc30ca70789bf788aa1dca13a48",
       T / "ngram7.py": "685ec7b9345ccdcf465ff11ec8302dffe7605090de58f8219a7bc9fd4b51d622",
       R / "ngram7.py": "20d65fa373ff343f414e4e9b11059edf29811e8ddf2e901bd9dc6ba9bc776738",
       R / "_test_ngram7_mask.py": "81525cf0f58cbb0de728593b4e96eb52d52b38add6116c537950280e1267bdb3"}
for p, h in PIN.items():
    assert sha(p) == h, "moved: %s" % p
PRE = "ngram7.py.pre_" + PIN[T / "ngram7.py"][:12]   # the name campaign/_replace_inplace.py gives the pre copy


def stage(spec, dest):
    r = subprocess.run([sys.executable, "-B", str(T / "_adapt_tools_acts.py"), "--stage", str(dest), "--extra-spec",
                        str(spec)], cwd=str(SP), capture_output=True, text=True, encoding="utf-8")
    assert r.returncode == 0, r.stderr[-500:]
    return json.loads(r.stdout)


# ---- 1. candidate base spec
WHY = ("true lineage: Romans' V1 ruling (class boss TB, class A, validator_change (3)), whose attribution-line mask this "
       "Acts tool carries; adopted for Acts on 2026-12-09, cleared for the adapter books by the main M8 session after "
       "two blind checks (V1C1, V1C2) and Romans' side-by-side test; the code reads Acts' own acts_device_inventory.json")
KEEPS = ["Rom V1 (2026-12-09, attempt rom_review_tooling_v1_a1#e1", "Rom/review/landed/ruling_TB_BOOK.json",
         '"""Rom V1 (TB class A, validator_change (3)): the inventory',
         "Rom V1: the inventory's two exact attribution lines are tried first", "# Rom V1: the exact lines first"]
SUB_OLD = "the two exact attribution lines of rom_device_inventory.json"
SUB_NEW = "the two exact attribution lines of the book's device inventory (here acts_device_inventory.json)"
s = (T / "_adapt_tools_acts_spec.py").read_text(encoding="utf-8")
ki = s.index("\nKEEP = {\n")
head, tail = s[:ki], s[ki:]
A = "    'ngram7.py': [\n"
assert head.count(A) == 1 and tail.count(A) == 1
head = head.replace(A, A + "        # 2026-12-09, Rom V1 adopted for Acts: the docstring names the book's own inventory\n"
                    "        (%r,\n         %r,\n         1),\n" % (SUB_OLD, SUB_NEW))
tail = tail.replace(A, A + "".join("        (%r,\n         %r),\n" % (k, WHY) for k in KEEPS))
cand = head + tail
(OUT / "_adapt_tools_acts_spec.py").write_text(cand, encoding="utf-8", newline="\n")
compile(cand, "spec", "exec")
import importlib.util  # noqa: E402
import io  # noqa: E402
ns = {}
exec(compile(cand, "spec", "exec"), ns)
_spec = importlib.util.spec_from_file_location("adapt_v1", T / "_adapt_tools_acts.py")
mod = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(mod)
assert list(mod.TOOLS) == list(ns["TOOLS"])
mod.SUBS, mod.KEEP = ns["SUBS"], ns["KEEP"]   # the candidate base spec, in memory; the adapter otherwise as installed
_argv, sys.argv = sys.argv, ["_adapt_tools_acts.py", "--stage", str(OUT / "stage_base")]
_raw = io.BytesIO()
_buf = io.TextIOWrapper(_raw, encoding="utf-8")
_real, sys.stdout = sys.stdout, _buf
try:
    mod.main()
finally:
    _buf.flush()
    sys.stdout, sys.argv = _real, _argv
rep = json.loads(_raw.getvalue().decode("utf-8"))
differs = sorted(n for n in rep["tools"] if (OUT / "stage_base" / n).read_bytes() != (T / n).read_bytes())
ng = (OUT / "stage_base" / "ngram7.py").read_text(encoding="utf-8").splitlines()
keep_lines = {k: sum(k in ln for ln in ng) for k in KEEPS}
res = {"base": {"spec_candidate": sha(OUT / "_adapt_tools_acts_spec.py"), "tools": len(rep["tools"]),
                "residual_count": rep["residual_count"], "residual": rep["residual"], "differs_from_installed": differs,
                "staged_ngram7": sha(OUT / "stage_base" / "ngram7.py"), "keep_substring_lines": keep_lines,
                "sub_applied": any(SUB_NEW in ln for ln in ng)}}

# ---- 2. the mask test's extra spec
NAME = "_test_ngram7_mask.py"
(OUT / "spec0.py").write_text("TOOLS = [%r]\nSUBS = {}\nKEEP = {}\n" % NAME, encoding="utf-8", newline="\n")
stage(OUT / "spec0.py", OUT / "stage_ngm0")
t0 = (OUT / "stage_ngm0" / NAME).read_text(encoding="utf-8")
subs = []
o1 = 'TOOLS / "ngram7.py.pre_6d2dd1e9e919"'
subs.append((o1, 'TOOLS / "%s"' % PRE, 1))
o2 = "REAL rows (the nine landed parts):"
subs.append((o2, "REAL rows (Acts' writer rows; NOT RUN before W0, when no row file exists):", 1))
START, END = "# ---- real rows\n", 'print("REAL", json.dumps(real))\n'
FILES = 'files = [SP / "Acts" / "writer" / ("W%d_rows.jsonl" % i) for i in range(1, 10)]\n'
assert t0.count(START) == 1 and t0.count(END) == 1 and t0.count(START + FILES) == 1
i, j = t0.index(START), t0.index(END) + len(END)
block = t0[i:j]
body = block[len(START + FILES):]
new_block = (
    "# ---- real rows (Acts: writer rows exist only from W0 on; before that this arm is NOT RUN and R1-R3 are not "
    "counted)\n"
    '_names = list(dict.fromkeys(["W%d_rows.jsonl" % i for i in range(1, 13)] + ["W%02d_rows.jsonl" % i for i in '
    "range(1, 13)]))\n"
    'files = [SP / "Acts" / "writer" / n for n in _names if (SP / "Acts" / "writer" / n).is_file()]\n'
    "if not files:\n"
    '    real = {"rows": 0, "status": "NOT RUN: no Acts writer rows yet (before W0); R1-R3 not counted"}\n'
    '    print("REAL", json.dumps(real))\n'
    "else:\n" + "".join(("    " + ln if ln.strip() else ln) for ln in body.splitlines(True)))
subs.append((block, new_block, 1))
for old, _new, n in subs:
    assert t0.count(old) == n, (old[:50], t0.count(old))
KEEP_T = [("Does Rom V1's attribution-line masking",
           "true lineage: names the Romans ruling (Rom V1) whose mask Acts adopted on 2026-12-09 (cleared for the "
           "adapter books by the main M8 session); the test runs Acts' own tools, inventory and rows")]
spec_txt = ('"""Extra spec: port Romans\' _test_ngram7_mask.py to Acts (2026-12-09, with Rom V1 adopted for Acts).\n'
            "The pre-image is the pre copy campaign/_replace_inplace.py leaves when Acts' ngram7.py is replaced; the real-row\n"
            'arm runs only once W0 rows exist; the synthetic arm (S1-S5) runs now."""\n'
            "TOOLS = [%r]\nSUBS = {%r: %r}\nKEEP = {%r: %r}\n" % (NAME, NAME, subs, NAME, KEEP_T))
(OUT / "_adapt_tools_acts_spec_ngm.py").write_text(spec_txt, encoding="utf-8", newline="\n")
compile(spec_txt, "spec_ngm", "exec")
rep2 = stage(OUT / "_adapt_tools_acts_spec_ngm.py", OUT / "stage_ngm")
staged = (OUT / "stage_ngm" / NAME).read_text(encoding="utf-8")
compile(staged, NAME, "exec")
res["ngm"] = {"spec": sha(OUT / "_adapt_tools_acts_spec_ngm.py"), "residual_count": rep2["residual_count"],
              "residual": rep2["residual"], "staged_test": sha(OUT / "stage_ngm" / NAME), "pre_image_name": PRE,
              "cr_free": b"\r" not in (OUT / "stage_ngm" / NAME).read_bytes()}
print(json.dumps(res, ensure_ascii=False, indent=1))
