from pathlib import Path
p = Path("kit10/BRIEF_CONFIRM.template.md"); t = p.read_text(encoding="utf-8"); a = "Matthew's rows were read by two independent readers, and the changes they asked for were then made in one batch by\nclaude-opus-5-5."
assert t.count(a) == 1; p.write_bytes(t.replace(a, "Matthew's rows were read by two independent readers. The changes they asked for, and corrections of wording and fact that a later check\nasked for, were then made in several batches by claude-opus-5-5.").encode("utf-8"))
