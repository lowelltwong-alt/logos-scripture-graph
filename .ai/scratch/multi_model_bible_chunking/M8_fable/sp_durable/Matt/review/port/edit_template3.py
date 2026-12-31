from pathlib import Path
p = Path(__file__).resolve().parent / "BRIEF_READER.template.md"; t = p.read_text(encoding="utf-8"); old = "Read it in two or three parts by line number, and skip none of it."
if t.count(old) != 1: raise SystemExit("REFUSED")
p.write_bytes(t.replace(old, "Read it in as many parts as you need, by line number, and skip none of it.").encode("utf-8")); print("ok")
