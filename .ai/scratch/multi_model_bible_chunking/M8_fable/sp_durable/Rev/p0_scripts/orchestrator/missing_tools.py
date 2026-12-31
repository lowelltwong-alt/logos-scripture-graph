import re
from pathlib import Path
S = Path(__file__).resolve().parent; have = {p.name for p in S.iterdir()}; need = {}
for p in list(S.glob("*.py")) + list(S.glob("*.sh")):
    t = p.read_text(encoding="utf-8", errors="replace")
    for m in re.findall(r"\$S/([A-Za-z0-9_]+\.(?:py|sh))|(?<![/\w])([a-z0-9_]+\.py)\b", t):
        n = m[0] or m[1]
        if n not in have: need.setdefault(n, set()).add(p.name)
    for m in re.findall(r"^\s*(?:from|import) ([a-z_0-9]+)", t, re.M):
        if m + ".py" not in have and (m.startswith(("pre_", "gen_", "rev_", "guard")) ): need.setdefault(m + ".py", set()).add(p.name)
for k, v in sorted(need.items(), key=lambda x: -len(x[1])): print(k, len(v), sorted(v)[:5])
