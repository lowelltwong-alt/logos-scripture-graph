"""K6's papers (or any record packet): for every verse printed with its text, how many WEB lines it has, and whether any is empty. Exit 1 if a printed verse has an RP or SBL line but no WEB line, or a WEB line that is empty or says there is no such verse.
usage: scan_web_lines.py PACKET_DIR OUT.json"""
import collections, json, re, sys
from pathlib import Path
C = collections.defaultdict(lambda: collections.Counter()); bad = []
for p in sorted(Path(sys.argv[1]).glob("*.md")):
    for i, l in enumerate(p.read_text(encoding="utf-8").split("\n"), 1):
        m = re.match(r"^(\d+:\d+)(?: \(outside\))? (RP|SBL|WEB): ?(.*)$", l)
        if m:
            C[p.name, m[1]][m[2]] += 1
            if m[2] == "WEB" and (not m[3].strip() or "no such verse" in m[3]): bad.append("%s:%d %s" % (p.name, i, m[1]))
miss = ["%s %s" % k for k, c in C.items() if not c["WEB"]]; per = collections.Counter(c["WEB"] for c in C.values())
res = {"schema": "m8_luke_web_line_scan.v1", "files": len({f for f, _ in C}), "verses_printed": len(C), "web_lines": sum(c["WEB"] for c in C.values()), "web_lines_per_verse": dict(sorted(per.items())), "verses_without_web": miss, "empty_web_lines": bad, "ok": not miss and not bad}
Path(sys.argv[2]).write_text(json.dumps(res, ensure_ascii=False, indent=1) + "\n", encoding="utf-8", newline="\n"); print({k: v if not isinstance(v, list) else len(v) for k, v in res.items()}); sys.exit(0 if res["ok"] else 1)
