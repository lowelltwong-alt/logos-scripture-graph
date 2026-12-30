"""Was any text of the book plan, or of our rows, displayed to a blind reader before each of its own divisions was written? From the harness records."""
import json, re, sys
sys.stdout.reconfigure(encoding="utf-8"); PS = sys.argv[1]; sq = lambda s: re.sub(r"\s+", " ", s)  # noqa: E731
plan = [sq(l)[:120] for l in open("Luke/book_strategy_Luke.md", encoding="utf-8").read().split("\n") if len(l) > 130]
rows = [sq(json.loads(l)["boundary_rationale"])[:110] for l in open("Luke/review/r1/reviewed_rows.jsonl", encoding="utf-8") if l.strip()]
out = {}
for r in (json.loads(l) for l in open("Luke/luke_review_attempt_receipts.jsonl", encoding="utf-8") if l.strip()):
    if r["record_kind"] != "launch" or not r["attempt_id"].startswith("luke_reader_"): continue
    txt, res = "", {}; first = {}
    for l in open("%s/agent-%s.jsonl" % (PS, r["agent_id"]), encoding="utf-8"):
        c = (json.loads(l).get("message") or {}).get("content")
        for b in c if isinstance(c, list) else []:
            if not isinstance(b, dict): continue
            if b.get("type") == "tool_result": z = b.get("content"); txt += " " + sq(z if isinstance(z, str) else "".join(x.get("text", "") for x in z or [] if isinstance(x, dict)))
            if b.get("type") == "tool_use":
                e = json.dumps(b["input"], ensure_ascii=False)
                for s in re.findall(r"\bS(\d\d)\.json", e):
                    if '\\"seams\\"' in e or '"seams"' in e:
                        if s not in first: first[s] = (sum(p in txt for p in plan), sum(p in txt for p in rows))
    out[r["attempt_id"]] = first; print(r["attempt_id"], "division: (plan lines shown before, row reasons shown before)", first, "| whole run:", sum(p in txt for p in plan), "of", len(plan), "plan lines;", sum(p in txt for p in rows), "reasons")
