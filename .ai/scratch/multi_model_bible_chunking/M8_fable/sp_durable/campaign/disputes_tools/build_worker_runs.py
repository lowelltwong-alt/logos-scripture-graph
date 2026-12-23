"""Build sp_durable/<Book>/decision_trail/worker_runs.v1.jsonl for lane B books Hab..Mal (owner step 5, 2026-12-14).

Each record: one worker launched (or one step done inline) on that book, with role, model, agent type,
instructions, verbatim launch message, brief files it was told to follow, output and date.
Launch messages come verbatim from worker_prompts_part1..5.py.
"""
import json, pathlib, hashlib

HERE = pathlib.Path(__file__).resolve().parent
SP = HERE.parent.parent
P = {}
for i in range(1, 6):
    ns = {}
    exec((HERE / f"worker_prompts_part{i}.py").read_text(), ns)
    P.update(ns["P"])

ORCH = "claude-opus-5-5 (lane B orchestrator, thread session)"
BUILTIN = ("UNAVAILABLE (the built-in general-purpose agent instructions are not visible to the orchestrator; "
           "the task-specific instructions are the launch_message and the brief files it names)")
MODELS = {
    "Hab": {"writer": "claude-fable-5-2", "review": "claude-opus-5-5", "fix": "claude-fable-5-2", "confirm": "claude-opus-5-5"},
    "Zeph": {"writer": "claude-fable-5-2", "review": "claude-sonnet-5-5", "fix": "claude-opus-5-5", "confirm": "claude-sonnet-5-5"},
    "Hag": {"writer": "claude-opus-5-5", "review": "claude-sonnet-5-5", "fix": None, "confirm": "claude-sonnet-5-5"},
    "Zech": {"writer": "claude-opus-5-5", "review": "claude-sonnet-5-5", "fix": "claude-opus-5-5", "confirm": "claude-sonnet-5-5"},
    "Mal": {"writer": "claude-opus-5-5", "review": "claude-sonnet-5-5", "fix": "claude-opus-5-5", "confirm": "claude-sonnet-5-5"},
}
OUT = {"writer": "rows.jsonl (draft, later rows.reviewed.jsonl)", "review": "review.json", "fix": "rows.jsonl (final)",
       "confirm": "confirm.json", "disputes_writer": "disputes.json", "disputes_checker": "decision_trail/disputes_check.v1.json",
       "disputes_fixer": "disputes.json", "audit_judge": "../campaign/batch_audit_2_2026-12-14/verdicts_judge_sonnet.json"}
BRIEFS = {"writer": ["LEAN_BOOK_PROCESS.v1.md", "BIBLE_CHUNKING_METHOD.v8.md", "book_strategy/<Book>.md"],
          "review": ["LEAN_BOOK_PROCESS.v1.md", "BIBLE_CHUNKING_METHOD.v8.md", "book_strategy/<Book>.md"],
          "fix": ["LEAN_BOOK_PROCESS.v1.md", "review.json"], "confirm": ["LEAN_BOOK_PROCESS.v1.md", "review.json"],
          "disputes_writer": ["sp_durable/campaign/disputes_tools/DISPUTES_WRITER_BRIEF.md"],
          "disputes_checker": ["sp_durable/campaign/disputes_tools/DISPUTES_WRITER_BRIEF.md"],
          "disputes_fixer": ["sp_durable/campaign/disputes_tools/DISPUTES_FIX_BRIEF.md", "sp_durable/campaign/disputes_tools/DISPUTES_WRITER_BRIEF.md"],
          "audit_judge": ["LEAN_BOOK_PROCESS.v1.md", "BIBLE_CHUNKING_METHOD.v8.md", "sp_durable/campaign/batch_audit_2026-12-09/AUDIT_REPORT.md"]}


def rec(book, n, role, model, key, note=None):
    msg = P.get(key) if key else None
    r = {"schema": "worker_run.v1", "book": book, "seq": n, "role": role, "model": model,
         "agent_type": "general-purpose" if msg else None,
         "launched_by": ORCH,
         "instructions": BUILTIN if msg else "none: no worker launched",
         "brief_files": [b.replace("<Book>", book) for b in BRIEFS.get(role, [])],
         "launch_message": msg if msg else None,
         "launch_message_sha256": hashlib.sha256(msg.encode()).hexdigest() if msg else None,
         "launch_message_source": f"sp_durable/campaign/disputes_tools/worker_prompts_part*.py P['{key}']" if msg else None,
         "output": OUT.get(role), "date": "2026-12-14"}
    if note:
        r["note"] = note
    return r


for book, m in MODELS.items():
    rows, n = [], 0
    for role in ("writer", "review", "fix", "confirm"):
        n += 1
        if role == "fix" and m["fix"] is None:
            rows.append(rec(book, n, "fix", "claude-opus-5-5", None,
                            "Fix pass applied inline by the orchestrator (claude-opus-5-5), no worker launched: the review asked for "
                            "one text correction, applied exactly as written in review.json text_corrections. The confirm reader "
                            "(a separate Sonnet launch) checked it."))
            continue
        rows.append(rec(book, n, role, m[role], f"{book}.{role}",
                        "Separate agent launch from the reviewer." if role == "confirm" else None))
    if book == "Hab":
        n += 1
        rows.append(rec(book, n, "audit_judge", "claude-sonnet-5-5", "audit.judge_sonnet",
                        "Batch audit 2 judge; its sample included Habakkuk rows (shared launch across Amos, Micah, Nahum, Habakkuk)."))
    n += 1
    rows.append(rec(book, n, "disputes_writer", "claude-opus-5-5", f"{book}.disputes_writer",
                    "Started from the draft written by checks/lean_close_book.py --draft-disputes."))
    n += 1
    rows.append(rec(book, n, "disputes_checker", "claude-sonnet-5-5", "disputes_checker",
                    "One fresh Sonnet reader checked all five books in a single launch; it wrote nothing on these books."))
    n += 1
    rows.append(rec(book, n, "disputes_fixer", "claude-opus-5-5", f"{book}.disputes_fixer"))
    out = SP / book / "decision_trail" / "worker_runs.v1.jsonl"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in rows))
    print(book, len(rows), out.relative_to(SP))
