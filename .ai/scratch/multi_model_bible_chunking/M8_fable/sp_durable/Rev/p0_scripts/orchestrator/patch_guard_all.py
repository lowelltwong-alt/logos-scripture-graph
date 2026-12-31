from pathlib import Path
p = Path(__file__).resolve().parent / "guard_all.py"; t = p.read_text(encoding="utf-8")
old = 'BOOKS = ["Rev", "Rom", "Heb", "Matt", "Acts", "Mark", "Luke"]\n'
new = ('BOOKS = ["Rev", "Rom", "Heb", "Matt", "Acts", "Mark", "Luke"]\n'
       '# E-102: a typed book list goes stale; add every folder that holds an attempt-receipts file (REPAIR included)\n'
       'BOOKS += sorted(d.name for d in SP.iterdir() if d.is_dir() and d.name not in BOOKS\n'
       '                and (list(d.glob("*attempt_receipts.jsonl")) or list(d.glob("*/*attempt_receipts.jsonl"))))\n')
assert t.count(old) == 1; p.write_text(t.replace(old, new), encoding="utf-8", newline="\n")
