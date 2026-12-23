"""Save the one follow-up question to a record reader and its reply, word for word and with both times, from the reader's own record (form: m8_later_answer.v1). Only the message text and the reply text are read.
usage: later_answer.py TRANSCRIPT.jsonl QUESTION.txt FIRST_REPORT.json DISPUTES.json RUN DECISION GRADE OUT.json"""
import hashlib, json, sys
from pathlib import Path
sys.dont_write_bytecode = True; tr, qf, rep, disp, run, dec, grade, out = sys.argv[1:]; ASK = "With the entry as it now stands, how do you grade the reason: real, thin or false? Give your reason."; q = Path(qf).read_text(encoding="utf-8").strip()
def text(m):
    c = m.get("content"); return c if isinstance(c, str) else "\n".join(b["text"] for b in c or [] if b.get("type") == "text")
L = [json.loads(x) for x in Path(tr).read_text(encoding="utf-8").split("\n") if x.strip()]; at = [i for i, x in enumerate(L) if x.get("type") == "user" and q in text(x["message"])]; assert len(at) == 1, "the question stands %d times in the record" % len(at)
after = [x for x in L[at[0] + 1:] if x.get("type") in ("user", "assistant")]; assert not any(x["type"] == "user" for x in after) or print("NOTE: more than one step after the question"), "tools"
R = [x for x in after if x["type"] == "assistant" and text(x["message"]).strip()]; assert R, "no reply yet"; reply = "\n".join(text(x["message"]) for x in R).strip(); e = [x for x in json.loads(Path(disp).read_text(encoding="utf-8"))["entries"] if x["decision_id"] == dec]; assert len(e) == 1 and ASK in q
o = {"schema": "m8_later_answer.v1", "run": run, "first_report_sha256": hashlib.sha256(Path(rep).read_bytes()).hexdigest(), "question": ASK, "sent": text(L[at[0]]["message"]), "asked_at": L[at[0]]["timestamp"],
     "asked_about": [{"decision_id": dec, "entry_sha256": hashlib.sha256(json.dumps(e[0], ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode("utf-8")).hexdigest()}], "reply": reply, "answered_at": R[-1]["timestamp"], "answers": [{"decision_id": dec, "grade": grade, "why": reply}]}
Path(out).write_bytes((json.dumps(o, ensure_ascii=False, indent=1) + "\n").encode("utf-8")); print(json.dumps({k: o[k] for k in ("asked_at", "answered_at", "reply")}, ensure_ascii=False)); print(hashlib.sha256(Path(out).read_bytes()).hexdigest())
