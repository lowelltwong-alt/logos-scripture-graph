"""Tenth step: the kit's own tests know the text-first rule. usage: port10.py KIT_DIR"""
import sys
from pathlib import Path
p = Path(sys.argv[1]) / "test_fix_tools.py"; t = p.read_text(encoding="utf-8")
for a, b in (('if k not in ("files", "parts")}\n', 'if k not in ("files", "parts", "text_first")}; ok("parts: the packet asks for the text first", M["text_first"] is True and "text_first" not in T)\n'),
             ('    Path(P["confirm.json"]).unlink(missing_ok=True); q = run(HERE / "assemble_confirm.py", "--todo", wd / "pp/todo.json", "--answers", *fs, ', '    own = wd / "own_first.json"; w(own, {"status": "PASS", "parts": [{"part": z["part"], "answers_sha256": hashlib.sha256(Path(f).read_bytes()).hexdigest()} for z, f in zip(PT, fs)]})\n    Path(P["confirm.json"]).unlink(missing_ok=True); q = run(HERE / "assemble_confirm.py", "--todo", wd / "pp/todo.json", "--own-first", own, "--answers", *fs, ')):
    if t.count(a) != 1: raise SystemExit("REFUSED: %d of %r" % (t.count(a), a[:60]))
    t = t.replace(a, b)
p.write_bytes(t.encode("utf-8")); print("ok")
