"""The later-answer record of record reader K4 (check_minimum_trail later_answers): the message as sent and the reply, verbatim from K4's transcript, with their times; the asked_about digests; the answers parsed from the reply.
usage: mk_later.py AGENT.jsonl ASKED_ABOUT.json MSG.txt RUN FIRST_REPORT_SHA256 OUT.json (create-only)"""
import json, re, sys
rec, ab, msgf, run, first, out = sys.argv[1:7]; msg = open(msgf, encoding="utf-8").read(); A = json.load(open(ab, encoding="utf-8")); rows = [json.loads(l) for l in open(rec, encoding="utf-8")]
txt = lambda c: c if isinstance(c, str) else "".join(x.get("text", "") for x in c if isinstance(x, dict) and x.get("type") == "text")  # noqa: E731
ui = [i for i, r in enumerate(rows) if r.get("type") == "user" and msg.strip() in txt((r.get("message") or {}).get("content", ""))]; assert len(ui) == 1, ui
sent_row = rows[ui[0]]; sent = txt(sent_row["message"]["content"])
fin = [r for r in rows[ui[0]:] if r.get("type") == "assistant" and txt((r.get("message") or {}).get("content", "")).strip()]; reply_row = fin[-1]; reply = txt(reply_row["message"]["content"])
ans = json.loads(re.search(r"\{.*\}", reply, re.S).group(0))["answers"]; assert sorted(a["decision_id"] for a in ans) == sorted(a["decision_id"] for a in A["asked_about"])
for a in ans: assert a["why"] in reply and re.search(r"\b%s\b" % a["grade"], reply)
d = {"schema": "m8_later_answer.v1", "book": "Matt", "run": run, "reader": "K4", "first_report_sha256": first, "question": A["question"], "asked_about": A["asked_about"], "disputes_sha256": A["disputes_sha256"],
     "asked_at": sent_row["timestamp"], "answered_at": reply_row["timestamp"], "sent": sent, "reply": reply, "answers": ans,
     "how": "Sent by the orchestrating session to the same K4 run (resumed by message); the message and the reply are copied from that run's transcript."}
open(out, "x", encoding="utf-8", newline="\n").write(json.dumps(d, ensure_ascii=False, indent=1) + "\n"); print("ok", d["asked_at"], d["answered_at"], [(a["decision_id"][-3:], a["grade"]) for a in ans], "sent==msg", sent.strip() == msg.strip())
