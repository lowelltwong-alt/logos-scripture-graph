"""Did a reader of the disputes record save its grades for each part before it opened what the readers and judges had written? Read from the calls in its own transcript.
usage: record_order.py TRANSCRIPT.jsonl FIRST LAST [OUT.json]     | --selftest
Order: Qnn_reasons.md opened, Gnn.json saved, Qnn_records.md opened, and Gnn.json never saved again after that. It goes by the files named in the calls, and by nothing in their text,
because a line that stands in both files of a part (confirm_order.py looks for lines) says nothing about which file was opened."""
import json, re, sys
sys.dont_write_bytecode = True; sys.stdout.reconfigure(encoding="utf-8")


def calls(text):
    out, seen = [], set()
    for l in text.split("\n"):
        try: d = json.loads(l)
        except ValueError: continue
        c = (d.get("message") or {}).get("content") if d.get("type") == "assistant" else None
        for b in c if isinstance(c, list) else []:
            if isinstance(b, dict) and b.get("type") == "tool_use" and b["id"] not in seen: seen.add(b["id"]); out.append((d.get("timestamp"), b["name"], json.dumps(b["input"], ensure_ascii=False)))
    return out


def judge(C, a, b):
    R = []
    for n in range(a, b + 1):
        op = lambda s: [i for i, c in enumerate(C) if re.search(r"Q%02d_%s\.md" % (n, s), c[2]) and '"content"' not in c[2]]  # noqa: E731
        sv = [i for i, c in enumerate(C) if "G%02d.json" % n in c[2] and (c[1] in ("Write", "Edit") or re.search(r"json\.dump|>\s*\S*G%02d\.json|Set-Content|WriteAllText" % n, c[2]))]
        t, r = op("reasons"), op("records"); ok = bool(t and sv and r and t[0] < sv[0] < r[0] and sv[-1] < r[0]); at = lambda L: C[L[0]][0] if L else None  # noqa: E731
        R.append({"part": n, "reasons_opened": at(t), "grades_saved": at(sv), "records_opened": at(r), "grades_first": ok, "grades_saved_again_later": [C[i][0] for i in sv if r and i > r[0]]})
    return R


def selftest():
    c = lambda n, i, k: json.dumps({"type": "assistant", "timestamp": "t%d" % k, "message": {"content": [{"type": "tool_use", "id": "i%d" % k, "name": n, "input": i}]}}); t, g, r = (lambda k: c("Read", {"file_path": "x/Q01_reasons.md"}, k)), (lambda k: c("Write", {"file_path": "o/G01.json", "content": "{}"}, k)), (lambda k: c("Read", {"file_path": "x/Q01_records.md"}, k)); j = lambda *L: judge(calls("\n".join(L)), 1, 1)[0]["grades_first"]  # noqa: E731
    L = [("right order", j(t(1), g(2), r(3)) is True), ("records first", j(t(1), r(2), g(3)) is False), ("grades changed after the records", j(t(1), g(2), r(3), g(4)) is False), ("no grades", j(t(1), r(3)) is False), ("records never opened", j(t(1), g(2)) is False), ("the grades name the records file in their text", j(t(1), c("Write", {"file_path": "o/G01.json", "content": "I have not opened Q01_records.md"}, 2), r(3)) is True)]
    [print("ok   " if ok else "WRONG", n) for n, ok in L]; return 0 if all(ok for _, ok in L) else 1


if __name__ == "__main__":
    if sys.argv[1:] == ["--selftest"]: sys.exit(selftest())
    R = judge(calls(open(sys.argv[1], encoding="utf-8").read()), int(sys.argv[2]), int(sys.argv[3])); good = all(x["grades_first"] for x in R); [print(json.dumps(x)) for x in R]; print("IN ORDER" if good else "NOT IN ORDER")
    if len(sys.argv) > 4: open(sys.argv[4], "w", encoding="utf-8", newline="\n").write(json.dumps({"parts": R, "all_grades_first": good, "limit": "before the first part each reader had opened Q_marks.md and Q_sources.md, which lists what every reader first marked at every boundary, without their words, and the readers' first lists"}, ensure_ascii=False, indent=1) + "\n")
    sys.exit(0 if good else 1)
