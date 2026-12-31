import json, subprocess, sys
from pathlib import Path
W = Path(sys.argv[1]); W.mkdir(); P = W / "pk"; P.mkdir(); wr = lambda p, s: Path(p).write_bytes(s.encode())
pad = lambda k: "opening words of the line, then " + " ".join("%s-%d" % (k, i) for i in range(30))
for n in (1, 2): wr(P / ("P%02d_text.md" % n), "## 1:%d\nRP: words of verse %d\n" % (n, n)); wr(P / ("P%02d_rows.md" % n), pad("P%d" % n) + "\n")
wr(W / "todo.json", json.dumps({"parts": [{"part": 1}, {"part": 2}]})); wr(W / "s.md", "## §3 Witness\n" + pad("three") * 2 + "\n## §5 Parents\n" + pad("five") * 2 + "\n")
def rec(steps):
    o, k = [], 0
    for nm, inp, res in steps:
        k += 1; t = "2026-01-01T00:00:%02dZ" % k
        o.append(json.dumps({"timestamp": t, "message": {"role": "assistant", "content": [{"type": "tool_use", "id": "u%d" % k, "name": nm, "input": inp}]}})); o.append(json.dumps({"timestamp": t, "message": {"role": "user", "content": [{"type": "tool_result", "tool_use_id": "u%d" % k, "content": res}]}}))
    return "\n".join(o)
rt = lambda n: ("Read", {"file_path": "x/P%02d_text.md" % n}, "RP: words of verse %d" % n); e = lambda n: ("Write", {"file_path": "x/E%02d.json" % n}, "ok"); r = lambda n: ("Read", {"file_path": "x/P%02d_rows.md" % n}, pad("P%d" % n)); a = lambda n: ("Write", {"file_path": "x/A%02d.json" % n}, "ok"); g = [rt(1), e(1), r(1), a(1), rt(2), e(2), r(2), a(2)]
C = [("good order", g, "PASS"), ("rows before the own division", [rt(1), r(1), e(1), a(1)] + g[4:], "FAIL"), ("rows of part 2 seen early", g[:4] + [r(2)] + g[4:], "FAIL"), ("no answer file", g[:-1], "FAIL"), ("plan section 5 early", [("Read", {"file_path": "s.md"}, pad("five") * 2)] + g, "FAIL"), ("plan section 3 early", [("Read", {"file_path": "s.md"}, pad("three") * 2)] + g, "PASS"), ("packet index opened", [("Read", {"file_path": "todo.json"}, '{"row_starts": []}')] + g, "FAIL"), ("plan section 5 after the last division", g + [("Read", {"file_path": "s.md"}, pad("five") * 2)], "PASS")]
bad = 0
for k, (nm, st, want) in enumerate(C):
    wr(W / ("r%d.jsonl" % k), rec(st)); q = subprocess.run([sys.executable, "-B", "confirm_order.py", str(W / ("r%d.jsonl" % k)), str(P), str(W / "todo.json"), str(W / "s.md"), str(W / ("o%d.json" % k))], capture_output=True, text=True, encoding="utf-8"); ok = q.stdout.startswith(want); bad += not ok; print("ok  " if ok else "FAIL", nm, "" if ok else q.stdout + q.stderr[-300:])
print(len(C) - bad, "of", len(C))
