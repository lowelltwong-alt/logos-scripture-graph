"""order_wbr.py TD AGENT READER: from the run's own record, the order of its file reads and writes: every Gnn.json written before any P_* or Rn_B* file was read?"""
import json, re, sys
from pathlib import Path
TD, A, R = Path(sys.argv[1]), sys.argv[2], sys.argv[3]; f = next(p for p in TD.iterdir() if A in p.name and p.suffix == ".jsonl"); ev = []
for n, l in enumerate(f.open(encoding="utf-8")):
    try: o = json.loads(l)
    except Exception: continue
    for c in (o.get("message") or {}).get("content") or [] if isinstance((o.get("message") or {}).get("content"), list) else []:
        if c.get("type") != "tool_use": continue
        i = c.get("input") or {}; s = json.dumps(i, ensure_ascii=False)
        cmd = str(i.get("command", "")) if c["name"] == "Bash" else ""
        dig = [(g.start(), g.end()) for g in re.finditer(r"(?:sha256sum|Get-FileHash)\b[^|;&>]*", cmd)]   # a digest check names a file without showing it (reader 5)
        for m in re.finditer(r"(%s_A\d+|%s_B\d+|P_who|P_plan_\d)\.md" % (R, R), s):
            inside = cmd and all(any(a0 <= g.start() < a1 for a0, a1 in dig) for g in re.finditer(re.escape(m[0]), cmd))
            ev.append((n, "digest" if inside else "read" if c["name"] in ("Read", "Bash", "Grep") else c["name"], m[1]))
        if c["name"] in ("Write", "Edit") and re.search(r"G\d\d\.json", str(i.get("file_path", ""))): ev.append((n, "WRITE", re.search(r"G\d\d", i["file_path"])[0]))
first_late = min([n for n, k, x in ev if k == "read" and not re.match(r"%s_A" % R, x)] or [10**9]); last_g = max([n for n, k, x in ev if k == "WRITE"] or [-1])
seq = []; [seq.append("%s:%s" % (k, x)) for n, k, x in ev if not seq or seq[-1] != "%s:%s" % (k, x)]
print(" > ".join(seq)[:1500]); print("last grades write at line", last_g, "| first plan/records read at line", first_late, "|", "IN ORDER" if last_g < first_late else "OUT OF ORDER")
