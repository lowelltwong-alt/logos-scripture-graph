"""Acts' copy of Matt/p0_scripts/trail/k65/land_ask.v3.py; only the book, the run name, the reason for asking and one check differ (a single answer that names another decision is refused).
v2 (mk_land_ask_v2.py): the message as sent after asked_at must be the short pointer message ptr_<READER>.txt, which names the filed ask_<READER>.txt by path and sha256; the reader must have opened that file
and nothing else, and every line of it must stand in what its Read showed. The reply is the report it handed back (or, without one, the last assistant text).
Land one reader's later answer (one or several decisions) from its own transcript;
grade and reason are cut from 'DECISION: ' (when several) / 'GRADE: ' / 'REASON: ' and must stand in the reply word for word; the model is read from the assistant lines after asked_at and,
apart, before it; cost = usage.py's 'all' after minus before. Generalized from land_k65.py. Stops if a decision is unanswered, answered twice, or not asked about.
usage: land_ask.v2.py TRANSCRIPT PTR.txt ASK.txt ASK_REL FACTS.json ASKED_AT USAGE_BEFORE USAGE_AFTER OUT.json (create-only)"""
import hashlib, json, re, sys
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8"); tr, ptr, ask, rel, facts, asked_at, ub, ua, out = sys.argv[1:10]
pt = lambda s: " ".join(str(s or "").split())  # noqa: E731
L = [json.loads(l) for l in Path(tr).read_text(encoding="utf-8").split("\n") if l.strip()]; cut = asked_at.replace("Z", "")
def text(m):
    c = (m.get("message") or {}).get("content"); return c if isinstance(c, str) else "\n".join(b.get("text", "") for b in c or [] if isinstance(b, dict) and b.get("type") == "text")
after = [m for m in L if str(m.get("timestamp", "")) > cut]; mod = lambda late: sorted({(m.get("message") or {}).get("model") for m in L if m.get("type") == "assistant" and (str(m.get("timestamp", "")) > cut) == late} - {None, "<synthetic>"})  # noqa: E731
sent = [text(m) for m in after if m.get("type") == "user" and text(m).strip()]; reply = [(m.get("timestamp"), text(m)) for m in after if m.get("type") == "assistant" and text(m).strip()]
F = Path(ptr).read_text(encoding="utf-8"); assert sent and pt(F) in pt(sent[0]), "the message as sent is not the pointer file"
AB = Path(ask).read_bytes(); sha = hashlib.sha256(AB).hexdigest(); assert sha in F and Path(rel).as_posix().replace("/", "\\") in F and Path(ask).resolve().as_posix().endswith(rel), "the pointer message names another file"
uses = [b for m in after if m.get("type") == "assistant" for b in ((m.get("message") or {}).get("content") or []) if isinstance(b, dict) and b.get("type") == "tool_use"]; back = [b for b in uses if b.get("name") == "SubagentHandback"]
reads = [b for b in uses if b not in back]; norm = lambda p: str(p).replace("\\", "/").lower()  # noqa: E731
BP = "/" + Path(ask).resolve().as_posix().replace(":", "", 1); BP = BP[:2].lower() + BP[2:]; cats = [b for b in reads if b.get("name") == "Bash" and b["input"].get("command", "").strip() in (f"cat '{BP}'", f'cat "{BP}"', f"cat {BP}")]; reads = [b for b in reads if b not in cats]
assert reads and all(b.get("name") == "Read" and norm(b["input"].get("file_path")).endswith(rel.lower()) for b in reads), ("it opened or ran something else", [(b.get("name"), str(b.get("input"))[:160]) for b in reads])
rid = {b["id"] for b in reads}; shown = {}
for m in after:
    for b in ((m.get("message") or {}).get("content") or []) if isinstance((m.get("message") or {}).get("content"), list) else []:
        if isinstance(b, dict) and b.get("type") == "tool_result" and b.get("tool_use_id") in rid:
            t = b.get("content"); t = t if isinstance(t, str) else "".join(x.get("text", "") for x in t or [] if isinstance(x, dict)); shown.update({int(n): v for n, v in re.findall(r"^\s*(\d+)\t(.*)$", t, re.M)})
AL = AB.decode("utf-8").split("\n"); good = sum(len(v) + 1 for n, v in enumerate(AL, 1) if shown.get(n, "" if n == len(AL) and not v else None) == v); share = round(good / sum(len(v) + 1 for v in AL), 4); assert share >= 0.99, ("shown", share)
assert len(back) <= 1, "more than one report"; reply += [(m.get("timestamp"), b["input"]["message"]) for m in after if m.get("type") == "assistant" for b in ((m.get("message") or {}).get("content") or []) if isinstance(b, dict) and b in back]; assert reply, "no reply"
tools = sum(1 for m in after if m.get("type") == "assistant" for b in ((m.get("message") or {}).get("content") or []) if isinstance(b, dict) and b.get("type") == "tool_use" and b.get("name") != "SubagentHandback")
ts, rep = reply[-1]; fx = json.loads(Path(facts).read_text(encoding="utf-8")); ids = [x["decision_id"] for x in fx["asked_about"]]
named = re.findall(r"DECISION:\W*(M8-Acts-\d{3})", rep); assert set(named) <= set(ids), ("asked", ids, "answered", named)
parts = [(ids[0], rep)] if len(ids) == 1 else [(m.group(1), rep[m.end():n]) for ms in [list(re.finditer(r"DECISION:\W*(M8-Acts-\d{3})", rep))] for m, n in zip(ms, [x.start() for x in ms[1:]] + [len(rep)])]
assert [p[0] for p in parts] == ids or sorted(p[0] for p in parts) == sorted(ids), ("asked", ids, "answered", [p[0] for p in parts]); ans = []
for u, t in parts:
    g, w = re.findall(r"GRADE:\W*(real|thin|false)\b", t, re.I), re.search(r"REASON:\s*(.+)", t, re.S); assert len(g) == 1 and w, (u, g, bool(w)); why = re.split(r"\n[ \t]*---+[ \t]*\n", w.group(1))[0].strip().rstrip("=-*# \n"); assert why and why in rep, u
    ans.append({"decision_id": u, "grade": g[0].lower(), "why": why})
a = lambda f: int(re.search(r"all (\d+)", Path(f).read_text(encoding="utf-8")).group(1))  # noqa: E731
rec = {"schema": "m8_record_reader_later_answer.v1", "book": "Acts", "run": fx["run"], "first_report": fx["first_report"], "first_report_sha256": fx["first_report_sha256"], "question": fx["question"], "asked_at": asked_at,
       "answered_at": ts if ts.endswith("Z") else ts + "Z", "sent": sent[0], "file_it_read": {"path": rel, "sha256": sha, "share_shown": share, "by": "every line of the file against the numbered lines the reader's own Read returned after asked_at"}, "reply": rep, "asked_about": fx["asked_about"], "answers": ans, "first": fx["first"],
       "models": {"first_reading": mod(False), "later_answer": mod(True), "by": "the model named on each assistant line of the run's own transcript"}, "tool_calls_in_answer": tools, "also_opened": [{"tool": "Bash", "command": b["input"]["command"], "note": "a plain cat of the same question file; it returned a cut view, and the share shown is measured on the Read alone"} for b in cats],
       "why_asked": "the coordinating session's rulings R210, R214 and R243 point 4: each reader that graded a reason thin or false is asked once more, in one message, after the entry was corrected",
       "cost": {"usage_all_before": a(ub), "usage_all_after": a(ua), "real_tokens": a(ua) - a(ub), "by": "usage.py on the run's own transcript"}}
Path(out).open("x", encoding="utf-8", newline="\n").write(json.dumps(rec, ensure_ascii=False, indent=1) + "\n")
print("answered_at", rec["answered_at"], "| grades", [(x["decision_id"][-3:], x["grade"]) for x in ans], "| models", rec["models"]["first_reading"], rec["models"]["later_answer"], "| tools", tools, "| cost", rec["cost"]["real_tokens"])
