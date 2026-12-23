"""For each packet: were a reader's own marks saved before any text of our rows for that packet was shown to it? Judged on tool results, not on
file names. usage: marks_first.py RECORD.jsonl PACKETS_DIR OUT.json LABEL"""
import json, re, sys
from pathlib import Path
rec, P, out, lab = sys.argv[1], Path(sys.argv[2]), sys.argv[3], sys.argv[4]; steps = []; seen = set(); res = {}
for l in open(rec, encoding="utf-8"):
    d = json.loads(l); c = (d.get("message") or {}).get("content")
    for b in c if isinstance(c, list) else []:
        if b.get("type") == "tool_use" and b["id"] not in seen: seen.add(b["id"]); steps.append([b["id"], d.get("timestamp"), json.dumps(b["input"], ensure_ascii=False), None, None])
        elif b.get("type") == "tool_result" and b["tool_use_id"] not in res:
            t = b.get("content"); res[b["tool_use_id"]] = (d.get("timestamp"), t if isinstance(t, str) else "".join(x.get("text", "") for x in t or [] if isinstance(x, dict)))
for s in steps: s[3:] = res.get(s[0], (None, ""))
R = []
for n in range(1, 12):
    body = (P / ("P%02d_rows.md" % n)).read_text(encoding="utf-8"); L = [x.strip() for x in body.split("\n") if len(x.strip()) > 120]; probe = {x[20:100] for x in L}
    show = [(i, s[4 - 1], sum(q in s[4] for q in probe)) for i, s in enumerate(steps) if any(q in s[4] for q in probe)]
    w = [(i, s[1], s[3]) for i, s in enumerate(steps) if re.search(r"S%02d\.json" % n, s[2]) and re.search(r"seams", s[2])]
    tx = [i for i, s in enumerate(steps) if any(q in s[4] for q in [x.strip()[5:75] for x in (P / ("P%02d_text.md" % n)).read_text(encoding="utf-8").split("\n") if x.startswith("SBL: ") and len(x) > 110][:3])]
    R.append({"packet": n, "marks_saved_step": w[0][0] if w else None, "marks_saved_at": w[0][2] if w else None, "rows_first_shown_step": show[0][0] if show else None, "rows_first_shown_at": show[0][1] if show else None, "text_first_shown_step": tx[0] if tx else None, "marks_first": bool(w and show and w[0][0] < show[0][0])})
json.dump({"reader": lab, "packets": R, "all_marks_first": all(r["marks_first"] for r in R)}, open(out, "w", encoding="utf-8", newline="\n"), ensure_ascii=False, indent=1); print(lab, "all:", all(r["marks_first"] for r in R)); [print(r["packet"], r["text_first_shown_step"], r["marks_saved_step"], r["marks_saved_at"], "|", r["rows_first_shown_step"], r["rows_first_shown_at"], r["marks_first"]) for r in R]
