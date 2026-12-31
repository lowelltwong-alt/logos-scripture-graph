"""Probe (read-only, mirror): per tool, its docstring head and the lines that carry its contract.
usage: _probe_tools.py DOCLINES NAME [NAME ...]   (or: _probe_tools.py e65)"""
import ast, re, sys
from pathlib import Path

OUT = Path(r"C:\Users\lowel\AppData\Local\Temp\claude\s\390119292798\scratchpad\acts_p0\lane_T4F")
T = OUT / "mirror" / "M8" / "sp_durable" / "Acts" / "tools"
NUM = re.compile(r"(?<![\w.:])\d{1,3}(?:,\d{3})+(?!\w)|(?<![\w.:,])\d+(?![\w:,]|\.\d)")
PAT = re.compile(r"add_argument|sys\.argv|\.write_text\(|\.write_bytes\(|\bopen\(|json\.dump\(|\.mkdir\(|REFUSED|SystemExit"
                 r"|sys\.exit|\"status\"|read_text\(|tempfile|^def |^[A-Z_]+ = .*(Path|/ \")|return [0-9]")

if sys.argv[1] == "e65":
    for name, nums in (("citation_sweep.py", ("107", "112", "113", "118", "121", "122", "209", "220", "233")),
                       ("_adapt_tools_acts_spec_t1.py", ("107", "112", "113", "118", "121", "122", "209", "220", "233")),
                       ("_test_marks_tools_acts.py", ("318",)), ("_adapt_tools_acts.py", ("437",)),
                       ("_adapt_tools_acts_spec_t3.py", ("879",))):
        tree = ast.parse((T / name).read_text(encoding="utf-8"))
        for n in ast.walk(tree):
            if isinstance(n, ast.Constant) and isinstance(n.value, str):
                for m in NUM.finditer(n.value):
                    if m.group(0) in nums:
                        print(name, "L%d" % n.lineno, m.group(0), repr(n.value[max(0, m.start() - 30):m.end() + 22]))
    src = (T / "_test_marks_tools_acts.py").read_text(encoding="utf-8").split("\n")
    for i, l in enumerate(src, 1):
        if re.match(r"\s*(def (JL|PD|PC)\b|(JL|PD|PC) = )", l):
            print("_test_marks_tools_acts.py:%d: %s" % (i, l[:200]))
            print("   ", src[i][:200])
    sys.exit()

doc_n = int(sys.argv[1])
for name in sys.argv[2:]:
    s = (T / name).read_text(encoding="utf-8")
    doc = (ast.get_docstring(ast.parse(s), clean=False) or "").split("\n")
    print("=== %s (%d lines; doc %d lines)" % (name, s.count("\n"), len(doc)))
    for l in doc[:doc_n]:
        print("  | " + l[:170])
    k = 0
    for i, l in enumerate(s.split("\n"), 1):
        if PAT.search(l) and k < 30:
            print("  %d: %s" % (i, l.strip()[:170]))
            k += 1
