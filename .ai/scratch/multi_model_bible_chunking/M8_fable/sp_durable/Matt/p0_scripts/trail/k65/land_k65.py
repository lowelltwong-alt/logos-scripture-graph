"""Land K65's later answer from its own transcript: the message as sent after asked_at (must equal ask_K65.txt, as plain text), the reply (the last assistant text), answered_at
(the reply's timestamp), the grade and reason parsed from 'GRADE: ' / 'REASON: '; and the cost as the difference of usage.py's 'all' before and after.
usage: land_k65.py TRANSCRIPT ASK.txt FACTS.json ASKED_AT USAGE_BEFORE USAGE_AFTER OUT.json (create-only)"""
import json, re, sys
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8"); tr, ask, facts, asked_at, ub, ua, out = sys.argv[1:8]
pt = lambda s: " ".join(str(s or "").split())  # noqa: E731
L = [json.loads(l) for l in Path(tr).read_text(encoding="utf-8").splitlines() if l.strip()]
def text(m):
    c = (m.get("message") or {}).get("content"); return c if isinstance(c, str) else "\n".join(b.get("text", "") for b in c or [] if isinstance(b, dict) and b.get("type") == "text")
after = [m for m in L if str(m.get("timestamp", "")) > asked_at.replace("Z", "")]
sent = [text(m) for m in after if m.get("type") == "user" and text(m).strip()]; reply = [(m.get("timestamp"), text(m)) for m in after if m.get("type") == "assistant" and text(m).strip()]
F = Path(ask).read_text(encoding="utf-8"); ok = bool(sent) and pt(F) in pt(sent[0])
ts, rep = reply[-1]; g = re.search(r"GRADE:\s*(real|thin|false)", rep, re.I); w = re.search(r"REASON:\s*(.+)", rep, re.S)
a = lambda f: int(re.search(r"all (\d+)", Path(f).read_text(encoding="utf-8")).group(1))  # noqa: E731
fx = json.loads(Path(facts).read_text(encoding="utf-8"))
rec = {"schema": "m8_record_reader_later_answer.v1", "book": "Matt", "run": fx["run"], "first_report": fx["first_report"], "first_report_sha256": fx["first_report_sha256"],
       "question": fx["question"], "asked_at": asked_at, "answered_at": ts if ts.endswith("Z") else ts + "Z", "sent": sent[0] if sent else None, "reply": rep, "asked_about": fx["asked_about"],
       "answers": [{"decision_id": fx["asked_about"][0]["decision_id"], "grade": g.group(1).lower(), "why": w.group(1).strip()}], "first_grade": fx["first_grade"],
       "why_asked": "the coordinating session's answer R206 (2026-12-22T17:18:15Z and 17:19:07Z): one earlier reader asked again, the one with the smallest context (K65, largest context 220,526)",
       "cost": {"usage_all_before": a(ub), "usage_all_after": a(ua), "real_tokens": a(ua) - a(ub), "by": "usage.py on the run's own transcript"}}
assert ok, "the message as sent is not the file"
Path(out).open("x", encoding="utf-8", newline="\n").write(json.dumps(rec, ensure_ascii=False, indent=1) + "\n")
print("sent==file", ok, "| answered_at", rec["answered_at"], "| grade", rec["answers"][0]["grade"], "| why in reply", pt(rec["answers"][0]["why"]) in pt(rep), "| cost", rec["cost"]["real_tokens"])
