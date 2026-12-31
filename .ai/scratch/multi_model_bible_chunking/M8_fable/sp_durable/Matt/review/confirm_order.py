"""Did the confirm reader judge the text of each part before any tool result showed it our rows, our plan or the packet's index? Read from the run's own record; prints and files times and counts only.
A file counts as saved at the tool result that confirms it. The rows of a part count as shown at the first tool result that holds a 70-character stretch of them which stands in no text file and in no earlier part.
usage: confirm_order.py RECORD.jsonl PACKET_DIR TODO.json STRATEGY.md OUT.json"""
import json, re, sys
from pathlib import Path
rec, pk, todo, strat, out = sys.argv[1:6]; pk = Path(pk); T = json.loads(Path(todo).read_text(encoding="utf-8")); sq = lambda s: re.sub(r"[\s\\\"“”*`|>#-]+", " ", s)  # noqa: E731
rd = lambda f: Path(f).read_text(encoding="utf-8"); TX = " ".join(sq(rd(p)) for p in sorted(pk.glob("P*_text.md"))); early = ""; ROW = {}
for f in sorted(pk.glob("P*_rows.md")):
    n = int(f.name[1:3]); L = [sq(x) for x in rd(f).splitlines()]; ROW[n] = [x[20:90] for x in L if len(x) > 95 and x[20:90] not in TX and x[20:90] not in early]; early += " ".join(L)
sec, PLAN = "", []
for x in rd(strat).splitlines():
    if x.startswith("## "): sec = x
    if len(sq(x)) > 120 and "§3" not in sec and sq(x)[10:90] not in TX: PLAN.append(sq(x)[10:90])
use, saved, shown, text, plan, idx, i = {}, {}, {}, {}, None, None, -1
for ln in rd(rec).splitlines():
    try: m = json.loads(ln)
    except ValueError: continue
    i += 1; c = (m.get("message") or {}).get("content"); t = m.get("timestamp")
    for b in c if isinstance(c, list) else []:
        if b.get("type") == "tool_use": use[b["id"]] = (b["name"], json.dumps(b["input"], ensure_ascii=False))
        elif b.get("type") == "tool_result":
            nm, s = use.get(b.get("tool_use_id"), ("", "")); q = b.get("content"); raw = q if isinstance(q, str) else " ".join(x.get("text", "") for x in q or [] if isinstance(x, dict)); q = sq(raw)
            if not b.get("is_error"):
                for k in re.findall(r"\b([EA]\d\d)\.json", s):
                    if nm in ("Write", "Edit") or nm == "Bash" and re.search(r">|write|dump", s): saved.setdefault(k, (i, t))
                for n in re.findall(r"P(\d\d)_text\.md", s): text.setdefault(int(n), (i, t))
            for n, v in ROW.items():
                if n not in shown and any(x in q for x in v): shown[n] = (i, t)
            if plan is None and any(x in q for x in PLAN): plan = (i, t)
            if idx is None and ('"row_starts"' in raw or '"edge_zone"' in raw): idx = (i, t)
R = {}
for p in T["parts"]:
    n = p["part"]; e, a, r, x = saved.get("E%02d" % n), saved.get("A%02d" % n), shown.get(n), text.get(n); R[n] = {"text_opened": x and x[1], "own_division_saved": e and e[1], "rows_first_shown": r and r[1], "answers_saved": a and a[1], "in_order": bool(x and e and r and a and x[0] < e[0] < r[0] < a[0])}
last = max([saved["E%02d" % n][0] for n in R if "E%02d" % n in saved] or [10 ** 9]); o = {"schema": "m8_confirm_order.v1", "book": "Matt", "how": "MEASURED from the run's own record by confirm_order.py", "parts": R, "plan_beyond_section_3_first_shown": plan and plan[1], "packet_index_first_shown": idx and idx[1]}
o["status"] = "PASS" if all(v["in_order"] for v in R.values()) and (plan is None or plan[0] > last) and idx is None else "FAIL"; Path(out).write_bytes((json.dumps(o, indent=1) + "\n").encode("utf-8")); print(o["status"], {k: v["in_order"] for k, v in R.items()}, "plan", plan and plan[1], "index", idx and idx[1])
