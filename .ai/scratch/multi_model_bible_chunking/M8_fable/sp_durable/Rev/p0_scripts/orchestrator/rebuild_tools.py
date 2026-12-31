import json, re, hashlib
from pathlib import Path
R = Path("recovered")
def heredoc(f, name):
    t = f.read_text(encoding="utf-8"); m = re.search(r"cat > \$S/%s <<'EOF'\n(.*?)\nEOF\n" % re.escape(name), t + "\n", re.S); assert m, name
    return m.group(1) + "\n"
o = {}
t = json.loads((R / "01_Write_record_launch.py.json").read_text(encoding="utf-8"))["content"]
old = "    if any(HEXISH.fullmatch(a) for a in argv):"; assert t.count(old) == 1
o["record_launch.py"] = t.replace(old, "    if any(HEXISH.fullmatch(a) and not (i and argv[i - 1] == \"--agent-id\") for i, a in enumerate(argv)):")
a = heredoc(next(R.glob("02_*")), "audit_sent.py"); s = 'p = td / (aid + ".output")'; assert a.count(s) == 1
o["audit_sent.py"] = a.replace(s, 'p = td / ("agent-" + aid + ".jsonl")')
o["build_summary.py"] = heredoc(next(R.glob("03_*")), "build_summary.py")
o["pre_guard.py"] = heredoc(next(R.glob("04_*")), "pre_guard.py")
for n, x in o.items():
    p = Path(n); assert not p.exists(), n; compile(x, n, "exec"); p.write_text(x, encoding="utf-8", newline="\n"); print(n, len(x), hashlib.sha256(p.read_bytes()).hexdigest()[:12])
