"""Did a blind reader open anything it was told not to open? Lists the paths in its tool calls (never the results) that fall in a forbidden place, and any listing or search command.
Also the order of the read: no rows, strategy, paragraph-mark or whole-edition file may be named, and no word looked up, before the first call of close_division.py.
usage: check_opened.py RECORD.jsonl LANE"""
import json, re, sys
lane = sys.argv[2]; BAD = r"readers[\\/]+R|decision_trail|CYCLE_STATE|attempt_receipts|[\\/]close[\\/]|fable_end_review|Acts[\\/]+writer(?!_lanes[\\/]+run_py)|scratch_rescue|superseded|_text\.md|(?:packets|texts|words)\.json|reviewed_rows|book_chunks|[\\/]M[1-7][\\/]|comparison[\\/]|\.output|subagents|reader_(?!%s\b)[SFJ]\d?" % lane; LIST = r"(?:^|[\s;&|(])(?:ls|dir|find|rg|tree|Get-ChildItem)\s|glob|os\.walk|listdir|iterdir|--files"
LATE = r"_rows\.md|book_strategy|pmarks_|Acts_(?:rp|sbl|web)|word_lookup|_words\.jsonl"; n, bad, lst, early, closed = 0, [], [], [], None
for l in open(sys.argv[1], encoding="utf-8"):
    try: d = json.loads(l)
    except ValueError: continue
    c = (d.get("message") or {}).get("content")
    for b in c if isinstance(c, list) else []:
        if not isinstance(b, dict) or b.get("type") != "tool_use": continue
        n += 1; s = json.dumps(b.get("input"), ensure_ascii=False); s = re.sub(r"\\\\", r"\\", s)
        if closed is None and "close_division.py" in s: closed = n
        if closed is None and re.search(LATE, s): early.append((n, b["name"], s[:200]))
        for m in re.finditer(BAD, s): bad.append((n, b["name"], s[max(0, m.start() - 60):m.end() + 60]))
        if b["name"] in ("Glob", "Grep") or (b["name"] in ("Bash", "PowerShell") and re.search(LIST, str(b["input"].get("command", "")))): lst.append((n, b["name"], str(b["input"].get("command") or b["input"])[:160]))
print(json.dumps({"tool_calls": n, "forbidden_places_named": bad[:12], "count": len(bad), "listing_or_search": lst[:12], "division_closed_at_call": closed, "opened_before_the_division_was_closed": early[:12]}, ensure_ascii=False, indent=1))
