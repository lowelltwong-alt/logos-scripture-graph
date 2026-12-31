import json, sys
from pathlib import Path
T = Path(sys.argv[1]); names = ["pre_guard.py", "build_summary.py", "audit_sent.py", "record_launch.py"]
out = Path(sys.argv[2]); out.mkdir(exist_ok=True); n = 0
with T.open(encoding="utf-8") as f:
    for ln, l in enumerate(f):
        if not any(x in l for x in names): continue
        try: r = json.loads(l)
        except Exception: continue
        c = (r.get("message") or {}).get("content")
        if not isinstance(c, list): continue
        for b in c:
            if b.get("type") != "tool_use": continue
            i = b["input"]
            for x in names:
                if b["name"] in ("Write", "Edit") and i.get("file_path", "").replace("\\", "/").endswith("/" + x):
                    n += 1; p = out / ("%02d_%s_%s.json" % (n, b["name"], x)); p.write_text(json.dumps(i, ensure_ascii=False), encoding="utf-8"); print(n, ln, r.get("timestamp"), b["name"], x, len(json.dumps(i)))
                elif b["name"] in ("Bash", "PowerShell"):
                    k = i.get("command", "")
                    if any(s + x in k for s in ("> $S/", ">$S/", "> ", "rev_p0/")) and ("<<" in k or "write_text" in k or "sed -i" in k or "cp " in k) and x in k:
                        n += 1; p = out / ("%02d_Bash_%s.txt" % (n, x)); p.write_text(k, encoding="utf-8"); print(n, ln, r.get("timestamp"), "Bash", x, len(k))
