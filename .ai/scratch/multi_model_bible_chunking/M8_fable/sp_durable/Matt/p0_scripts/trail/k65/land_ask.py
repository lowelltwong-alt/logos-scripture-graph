"""Land one reader's later answer (one or several decisions) from its own transcript: the message as sent after asked_at must be ask_<READER>.txt; the reply is the last assistant text;
grade and reason are cut from 'DECISION: ' (when several) / 'GRADE: ' / 'REASON: ' and must stand in the reply word for word; the model is read from the assistant lines after asked_at and,
apart, before it; cost = usage.py's 'all' after minus before. Generalized from land_k65.py. Stops if a decision is unanswered, answered twice, or not asked about.
usage: land_ask.py TRANSCRIPT ASK.txt FACTS.json ASKED_AT USAGE_BEFORE USAGE_AFTER OUT.json (create-only)"""
import json, re, sys
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8"); tr, ask, facts, asked_at, ub, ua, out = sys.argv[1:8]
pt = lambda s: " ".join(str(s or "").split())  # noqa: E731
L = [json.loads(l) for l in Path(tr).read_text(encoding="utf-8").split("\n") if l.strip()]; cut = asked_at.replace("Z", "")
def text(m):
    c = (m.get("message") or {}).get("content"); return c if isinstance(c, str) else "\n".join(b.get("text", "") for b in c or [] if isinstance(b, dict) and b.get("type") == "text")
after = [m for m in L if str(m.get("timestamp", "")) > cut]; mod = lambda late: sorted({(m.get("message") or {}).get("model") for m in L if m.get("type") == "assistant" and (str(m.get("timestamp", "")) > cut) == late} - {None, "<synthetic>"})  # noqa: E731
sent = [text(m) for m in after if m.get("type") == "user" and text(m).strip()]; reply = [(m.get("timestamp"), text(m)) for m in after if m.get("type") == "assistant" and text(m).strip()]
F = Path(ask).read_text(encoding="utf-8"); assert sent and pt(F) in pt(sent[0]), "the message as sent is not the file"; assert reply, "no reply"
tools = sum(1 for m in after if m.get("type") == "assistant" for b in ((m.get("message") or {}).get("content") or []) if isinstance(b, dict) and b.get("type") == "tool_use" and b.get("name") != "SubagentHandback")
ts, rep = reply[-1]; fx = json.loads(Path(facts).read_text(encoding="utf-8")); ids = [x["decision_id"] for x in fx["asked_about"]]
parts = [(ids[0], rep)] if len(ids) == 1 else [(m.group(1), rep[m.end():n]) for ms in [list(re.finditer(r"DECISION:\W*(M8-Matt-\d{3})", rep))] for m, n in zip(ms, [x.start() for x in ms[1:]] + [len(rep)])]
assert [p[0] for p in parts] == ids or sorted(p[0] for p in parts) == sorted(ids), ("asked", ids, "answered", [p[0] for p in parts]); ans = []
for u, t in parts:
    g, w = re.findall(r"GRADE:\W*(real|thin|false)\b", t, re.I), re.search(r"REASON:\s*(.+)", t, re.S); assert len(g) == 1 and w, (u, g, bool(w)); why = w.group(1).strip().rstrip("=-*# \n"); assert why and why in rep, u
    ans.append({"decision_id": u, "grade": g[0].lower(), "why": why})
a = lambda f: int(re.search(r"all (\d+)", Path(f).read_text(encoding="utf-8")).group(1))  # noqa: E731
rec = {"schema": "m8_record_reader_later_answer.v1", "book": "Matt", "run": fx["run"], "first_report": fx["first_report"], "first_report_sha256": fx["first_report_sha256"], "question": fx["question"], "asked_at": asked_at,
       "answered_at": ts if ts.endswith("Z") else ts + "Z", "sent": sent[0], "reply": rep, "asked_about": fx["asked_about"], "answers": ans, "first": fx["first"],
       "models": {"first_reading": mod(False), "later_answer": mod(True), "by": "the model named on each assistant line of the run's own transcript"}, "tool_calls_in_answer": tools,
       "why_asked": "the coordinating session's rulings R210 and R214: each of the other readers that graded a reason thin is asked once more, in one message, before its thin grades are sent on",
       "cost": {"usage_all_before": a(ub), "usage_all_after": a(ua), "real_tokens": a(ua) - a(ub), "by": "usage.py on the run's own transcript"}}
Path(out).open("x", encoding="utf-8", newline="\n").write(json.dumps(rec, ensure_ascii=False, indent=1) + "\n")
print("answered_at", rec["answered_at"], "| grades", [(x["decision_id"][-3:], x["grade"]) for x in ans], "| models", rec["models"]["first_reading"], rec["models"]["later_answer"], "| tools", tools, "| cost", rec["cost"]["real_tokens"])
