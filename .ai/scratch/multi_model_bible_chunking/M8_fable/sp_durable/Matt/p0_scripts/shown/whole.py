"""Did a reader open a file with a whole edition, or look a word up, before its divisions were saved? A blind reader: before its last first division. A confirm reader: before the division of each part, so any use at all before its last one is listed. usage: whole.py SP SUBAGENTS"""
import json, re, sys
from pathlib import Path
for l in open(sys.argv[1] + "/Matt/matt_review_attempt_receipts.jsonl", encoding="utf-8"):
    r = json.loads(l)
    if r["record_kind"] != "launch" or not re.match(r"READER_[SF]|CONFIRM_C", r["lane"]): continue
    U = []; last = 0
    for x in map(json.loads, open("%s/agent-%s.jsonl" % (sys.argv[2], r["agent_id"]), encoding="utf-8")):
        c = (x.get("message") or {}).get("content")
        if x.get("type") != "assistant" or not isinstance(c, list): continue
        for b in c:
            if b.get("type") == "tool_use":
                s = json.dumps(b["input"], ensure_ascii=False); U.append((b["name"], s))
                if re.search(r"[\\/]%s\d\d\.json" % ("S" if "READER" in r["lane"] else "E"), b["input"].get("file_path", "")) and b["name"] == "Write": last = len(U)
    h = [(n, re.search(r"Matt_(?:rp|sbl|web_clean)\.txt|Matt_web\.usfm|word_lookup\.py[^\"]{0,120}|pmarks\w*", s).group(0)[-60:]) for n, s in U[:last] if re.search(r"Matt_(rp|sbl|web_clean)\.txt|Matt_web\.usfm|word_lookup\.py|pmarks", s) and "ha256" not in s and "FileHash" not in s]
    print(r["lane"], "steps before the last own division:", last, "| whole editions or lookups among them:", len(h), h[:4])
