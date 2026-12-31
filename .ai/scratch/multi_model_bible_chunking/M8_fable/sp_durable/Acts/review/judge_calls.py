"""The Acts judge's tool calls, one line each (name, and the path or the first 160 characters of the command), never their results; and the calls that break the brief.
Refused before the division is frozen (the first sitting): a listing or search (Glob, Grep, ls, dir, find, Get-ChildItem), and any path or name of the second sitting's
papers or of a whole edition, the word lookup, the strategy, the paragraph marks, the rows, the decision trail or the owner's file. In the second sitting the case, the
rows, the lookup and the editions are allowed; listings, the decision trail and the owner's file stay refused.
usage: judge_calls.py RECORD.jsonl first|second [--after-step N]"""
import json, re, sys
sys.stdout.reconfigure(encoding="utf-8"); rec, sit = sys.argv[1], sys.argv[2]; after = int(sys.argv[4]) if len(sys.argv) > 4 else 0
ALWAYS = r"decision_trail|owner_inputs|CYCLE_STATE|attempt_receipts|readers[\\/]+R|fable_end_review|subagents[\\/]|\.output\b|transcript"
FIRST = r"RULING_case|RULING_rows|BRIEF_RULING_part2|todo\.json|book_strategy|pmarks_|Acts_(?:rp|sbl|web)|word_lookup|_words\.jsonl|words\.json|reviewed_rows"
LIST = r"(?:^|[;&|\s])(?:ls|dir|find|tree|Get-ChildItem|gci)(?:\s|$)|\*"
n, used, out, bad = 0, set(), [], []
for l in open(rec, encoding="utf-8"):
    try: d = json.loads(l)
    except ValueError: continue
    c = (d.get("message") or {}).get("content")
    for b in c if isinstance(c, list) else []:
        if not isinstance(b, dict) or b.get("type") != "tool_use" or b.get("id") in used: continue
        used.add(b.get("id")); n += 1
        if n <= after: continue
        i = b.get("input") or {}; s = i.get("file_path") or i.get("command") or i.get("pattern") or json.dumps(i, ensure_ascii=False)
        out.append("%2d %s %s" % (n, b.get("name"), str(s).replace("\n", " ")[:160]))
        if b.get("name") in ("Glob", "Grep") or (b.get("name") in ("Bash", "PowerShell") and re.search(LIST, str(i.get("command", "")))): bad.append("%d: a listing or search" % n)
        if re.search(ALWAYS, json.dumps(i, ensure_ascii=False)): bad.append("%d: names a place never allowed" % n)
        if sit == "first" and re.search(FIRST, json.dumps(i, ensure_ascii=False)): bad.append("%d: names a paper of the second sitting, before the division was frozen" % n)
print("\n".join(out)); print(json.dumps({"calls": n - after, "faults": bad}))
