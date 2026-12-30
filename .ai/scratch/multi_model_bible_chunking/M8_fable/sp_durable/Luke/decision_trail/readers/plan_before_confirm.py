"""how much of the plan's sections 3 and 5 to 7 had been displayed to each confirm reader before its first own answers"""
import json, re, sys
sys.stdout.reconfigure(encoding="utf-8"); sq = lambda s: re.sub(r"\s+", " ", s); L, cur = [], None  # noqa: E731
for l in open("Luke/book_strategy_Luke.md", encoding="utf-8").read().split("\n"):
    m = re.match(r"## §?(\d+)?", l); cur = m[1] if m else cur
    if cur in ("3", "5", "6", "7") and len(l) > 60: L.append(sq(l)[:110])
for r in (json.loads(l) for l in open("Luke/luke_review_attempt_receipts.jsonl", encoding="utf-8") if l.strip()):
    if r["record_kind"] != "launch" or not re.match(r"luke_confirm_C", r["attempt_id"]): continue
    txt, first = "", {}
    for l in open("%s/agent-%s.jsonl" % (sys.argv[1], r["agent_id"]), encoding="utf-8"):
        c = (json.loads(l).get("message") or {}).get("content")
        for b in c if isinstance(c, list) else []:
            if isinstance(b, dict) and b.get("type") == "tool_result": z = b.get("content"); txt += " " + sq(z if isinstance(z, str) else "".join(x.get("text", "") for x in z or [] if isinstance(x, dict)))
            if isinstance(b, dict) and b.get("type") == "tool_use":
                e = json.dumps(b["input"], ensure_ascii=False)
                for s in re.findall(r"\bD(\d\d)\.json", e):
                    if "places" in e and s not in first: first[s] = sum(p in txt for p in L)
    print(r["attempt_id"], "plan lines shown before each first answer sheet, of", len(L), first)
