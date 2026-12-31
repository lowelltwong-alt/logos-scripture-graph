"""seen.py AGENT.jsonl ASKED_AT ASK.txt : which lines of the ask file each view after the question showed (figures; the ask file's own lines named by number)"""
import json, re, sys
sys.stdout.reconfigure(encoding="utf-8")
A = open(sys.argv[3], encoding="utf-8").read().split("\n"); every = set()
for l in open(sys.argv[1], encoding="utf-8"):
    o = json.loads(l)
    if o.get("timestamp", "") < sys.argv[2]: continue
    c = (o.get("message") or {}).get("content")
    for b in c if isinstance(c, list) else []:
        if b.get("type") != "tool_result": continue
        t = b.get("content"); t = "".join(x.get("text", "") for x in t) if isinstance(t, list) else str(t)
        num = {int(n): v for n, v in re.findall(r"^\s*(\d+)\t(.*)$", t, re.M)}
        got = {n for n, v in enumerate(A, 1) if num.get(n) == v} if num else {n for n, v in enumerate(A, 1) if v and v in t.split("\n")}
        every |= got; print(o["timestamp"], "chars", len(t), "numbered lines", len(num), "whole lines matched", len(got), "of", len(A), "| first", min(got or [0]), "last", max(got or [0]), "| tail of result:", repr(t[-160:]) if "ask" in t[:400].lower() or num else "")
miss = [n for n, v in enumerate(A, 1) if v and n not in every]
print("lines never shown", miss, "| share of characters shown", round(1 - sum(len(A[n - 1]) + 1 for n in miss) / sum(len(v) + 1 for v in A), 4))
