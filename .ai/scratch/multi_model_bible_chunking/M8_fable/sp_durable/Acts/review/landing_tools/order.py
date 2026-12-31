"""When each D file was written, how much of its text file had the lane been shown? And: clock times, tokens written, before the division closed. usage: order.py RECORD REVIEW_DIR"""
import json, re, sys
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8"); R = Path(sys.argv[2]); sys.path.insert(0, str(R)); import read_coverage as rc
seen, n, first, out, ids = [], 0, None, 0, {}
for l in open(sys.argv[1], encoding="utf-8"):
    try: d = json.loads(l)
    except ValueError: continue
    ts = d.get("timestamp") or globals().get("ts") or ""; first = first or ts; m = d.get("message") or {}
    if m.get("id") and m.get("usage"): ids[m["id"]] = m["usage"].get("output_tokens", 0)
    for b in m.get("content") if isinstance(m.get("content"), list) else []:
        if not isinstance(b, dict): continue
        if b.get("type") == "tool_result": seen.append(rc.shown(l))
        if b.get("type") == "tool_use":
            n += 1; s = json.dumps(b["input"], ensure_ascii=False); f = str(b["input"].get("file_path", ""))
            for k in ([re.search(r"D(\d\d)\.json", f)[1]] if re.search(r"D\d\d\.json", f) and b["name"] in ("Write", "Edit") else sorted(set(re.findall(r"D(\d\d)\.json", s))) if b["name"] == "Bash" else []):
                t = (R / "r1/texts" / ("T%s.md" % k)).read_text(encoding="utf-8"); c = rc.cover(t, "\n".join(seen))[0]; print("call %d %s %s D%s: %.1f%% of T%s shown before | output tokens so far %d" % (n, ts[11:19], b["name"], k, 100 * c, k, sum(ids.values())))
            if "close_division.py" in s: print("call %d %s close_division | output tokens so far %d" % (n, ts[11:19], sum(ids.values())))
            if re.search(r"_rows\.md", s) and not globals().get("done"): done = 1; print("call %d %s first rows file" % (n, ts[11:19]))
print("record opens", first, "ends", ts, "| calls", n, "| output tokens", sum(ids.values()))
