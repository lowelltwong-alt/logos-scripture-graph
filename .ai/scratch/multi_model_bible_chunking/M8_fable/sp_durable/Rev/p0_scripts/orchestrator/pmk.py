from pathlib import Path
S = Path(__file__).resolve().parent
p = S / "save_measures.py"; t = p.read_text(encoding="utf-8"); a = "require_clear(man, *[t[0] for t in todo])\n"; assert t.count(a) == 1
t = t.replace(a, "for rel, _, _ in todo: (SP / rel).parent.mkdir(parents=True, exist_ok=True)   # empty folders only: the guard needs the destination folder to exist\n" + a); p.write_text(t, encoding="utf-8", newline="\n")
p = S / "accept.py"; t = p.read_text(encoding="utf-8"); a = '    t = "Rev/review/accepted/%s_rows.jsonl" % part\n'; assert t.count(a) == 1
t = t.replace(a, a + "    (SP / t).parent.mkdir(exist_ok=True)   # an empty folder only: the guard needs it to exist\n"); p.write_text(t, encoding="utf-8", newline="\n")
