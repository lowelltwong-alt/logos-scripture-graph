"""For each part of the confirm packet: did the reader have the part's text in front of it, and save its own list of edges (Dnn.json), before any text
of our rows for that part was shown to it, and was the list left alone afterwards? Judged on the harness record's tool results, not on what the lane says.
The book plan was read before all of them, so these lists are never called independent of the plan (ruling R67).
usage: confirm_order.py RECORD.jsonl PACKETS_DIR FIRST LAST [OUT.json]   exit 1 if any part fails"""
import collections, json, re, sys
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8")


def steps_of(text):
    S, seen, res = [], set(), {}
    for l in text.split("\n"):
        try: d = json.loads(l)
        except ValueError: continue
        c = (d.get("message") or {}).get("content")
        for b in c if isinstance(c, list) else []:
            if not isinstance(b, dict): continue
            if b.get("type") == "tool_use" and b["id"] not in seen: seen.add(b["id"]); S.append([b["id"], d.get("timestamp"), json.dumps(b["input"], ensure_ascii=False), None, "", False])
            elif b.get("type") == "tool_result" and b["tool_use_id"] not in res:
                t = b.get("content"); res[b["tool_use_id"]] = (d.get("timestamp"), t if isinstance(t, str) else "".join(x.get("text", "") for x in t or [] if isinstance(x, dict)), bool(b.get("is_error")))
    for s in S: s[3:] = res.get(s[0], (None, "", True))
    return S


def judge(S, files):
    R, cut = [], lambda s: {x.strip()[20:100] for x in s.split("\n") if len(x.strip()) > 120}  # noqa: E731
    many = collections.Counter(q for t, r in files.values() for q in cut(t) | cut(r))   # a line that stands in two parts proves nothing about either
    for n, (text, rows) in sorted(files.items()):
        pr = {q for q in cut(rows) - cut(text) if many[q] == 1}
        pt = [x.strip()[5:75] for x in text.split("\n") if x.startswith("SBL: ") and len(x) > 110 and many[x.strip()[20:100]] == 1]
        show = [i for i, s in enumerate(S) if any(q in s[4] for q in pr)]; tx = [i for i, s in enumerate(S) if any(q in s[4] for q in pt)]
        w = [i for i, s in enumerate(S) if re.search(r"D%02d\.json" % n, s[2]) and '"edges' in s[2].replace("\\", "") and not s[5]]
        ok = bool(pr and pt and w and show and tx and tx[0] < w[0] < show[0]); late = [i for i in w if show and i > show[0]]
        R.append({"part": n, "text_first_shown_step": tx[0] if tx else None, "own_edges_saved_step": w[0] if w else None, "own_edges_saved_at": S[w[0]][3] if w else None, "rows_first_shown_step": show[0] if show else None, "rows_first_shown_at": S[show[0]][3] if show else None, "own_edges_first": ok, "changed_after_the_rows": late})
    return R


def selftest():
    T = "SBL: " + "s" * 40 + "t" * 80; W = "**Why** " + "w" * 60 + "v" * 90; F = {1: (T, T + "\n" + W)}; k = [0]
    def ev(inp, out):
        k[0] += 1; i = "x%d" % k[0]; return json.dumps({"timestamp": "t%d" % k[0], "message": {"content": [{"type": "tool_use", "id": i, "input": inp}]}}) + "\n" + json.dumps({"timestamp": "t%d" % k[0], "message": {"content": [{"type": "tool_result", "tool_use_id": i, "content": out}]}})
    d = lambda: ev({"file_path": "o\\D01.json", "content": '{"edges": []}'}, "ok"); t, r = (lambda: ev({"f": "P01_text.md"}, T)), (lambda: ev({"f": "P01_rows.md"}, W)); g = lambda *L: judge(steps_of("\n".join(L)), F)[0]  # noqa: E731
    ok = [("right order", g(t(), d(), r())["own_edges_first"] is True), ("rows before the list", g(t(), r(), d())["own_edges_first"] is False), ("no list", g(t(), r())["own_edges_first"] is False), ("list before the text", g(d(), t(), r())["own_edges_first"] is False), ("changed afterwards", g(t(), d(), r(), d())["changed_after_the_rows"] == [3])]
    same = "**Notes** " + "n" * 150; F2 = {1: (T, T + "\n" + W + "\n" + same), 2: (T.replace("t", "u"), W.replace("v", "z") + "\n" + same)}
    q = judge(steps_of("\n".join([t(), d(), ev({"f": "P01_rows.md"}, W + "\n" + same), ev({"f": "P02_text.md"}, F2[2][0]), ev({"file_path": "o\\D02.json", "content": '{"edges": []}'}, "ok"), ev({"f": "P02_rows.md"}, F2[2][1])])), F2); ok.append(("a line that two parts share", all(x["own_edges_first"] for x in q)))
    for n, v in ok: print("PASS" if v else "FAIL", n)
    return 0 if all(v for _, v in ok) else 1


if __name__ == "__main__":
    if sys.argv[1:] == ["--selftest"]: sys.exit(selftest())
    P, a, b = Path(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]); F = {n: tuple((P / ("P%02d_%s.md" % (n, x))).read_text(encoding="utf-8") for x in ("text", "rows")) for n in range(a, b + 1)}
    R = judge(steps_of(Path(sys.argv[1]).read_text(encoding="utf-8")), F); good = all(r["own_edges_first"] and not r["changed_after_the_rows"] for r in R)
    if len(sys.argv) > 5: open(sys.argv[5], "x", encoding="utf-8", newline="\n").write(json.dumps({"parts": R, "all_own_edges_first": good, "limit": "the book plan was read before every list"}, ensure_ascii=False, indent=1) + "\n")
    for r in R: print(json.dumps(r))
    print("ALL PARTS IN ORDER" if good else "NOT IN ORDER"); sys.exit(0 if good else 1)
