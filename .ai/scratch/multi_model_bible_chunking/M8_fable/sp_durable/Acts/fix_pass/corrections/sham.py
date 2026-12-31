"""a made-up transcript of one reader's later answer, only to test land_ask_acts.py and its damage test. usage: sham.py ASKDIR HOME K OUT.jsonl [START, e.g. 2026-12-30T03:04 [GRADE for every passage]]"""
import json, sys
from pathlib import Path
d, home, k, out = Path(sys.argv[1]), sys.argv[2], sys.argv[3], Path(sys.argv[4])
f = json.loads((d / f"ask_{k}.facts.json").read_text(encoding="utf-8")); ask = (d / f"ask_{k}.txt").read_text(encoding="utf-8"); ptr = (d / f"ptr_{k}.txt").read_text(encoding="utf-8")
L = ask.split("\n"); full = str(Path(f["ask_file"]["path"]).absolute()); at = sys.argv[5] if len(sys.argv) > 5 else "2026-01-02T03:04"; G = sys.argv[6:7] * 3 or ["real", "thin", "real"]; t = lambda s: at + ":%02d.000Z" % s  # noqa: E731
num = lambda a, b: "\n".join("%6d\t%s" % (n, L[n - 1]) for n in range(a, b + 1))  # noqa: E731
ans = "\n\n".join("DECISION: %s\nGRADE: %s\nREASON: A made-up reason for the test, number %d." % (a["decision_id"], G[i % 3], i) for i, a in enumerate(f["asked_about"]))
u = lambda s, c: {"type": "user", "timestamp": t(s), "message": {"role": "user", "content": c}}  # noqa: E731
a = lambda s, c: {"type": "assistant", "timestamp": t(s), "message": {"role": "assistant", "model": "claude-sonnet-5-6", "content": c, "usage": {}}}  # noqa: E731
h = len(L) // 2; M = [u(1, "first task"), a(2, [{"type": "text", "text": "first report"}]), u(20, "The coordinator sent a message while you were working:\n" + ptr),
     a(21, [{"type": "tool_use", "id": "r1", "name": "Read", "input": {"file_path": full, "limit": h}}]), u(22, [{"type": "tool_result", "tool_use_id": "r1", "content": num(1, h)}]),
     a(23, [{"type": "tool_use", "id": "r2", "name": "Read", "input": {"file_path": full, "offset": h + 1}}]), u(24, [{"type": "tool_result", "tool_use_id": "r2", "content": num(h + 1, len(L))}]),
     a(25, [{"type": "tool_use", "id": "h1", "name": "SubagentHandback", "input": {"message": ans}}])]
out.write_text("\n".join(json.dumps(m, ensure_ascii=False) for m in M) + "\n", encoding="utf-8", newline="\n"); print("sham", k, len(M), "lines")
