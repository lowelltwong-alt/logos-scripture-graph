"""Make land_ask.v2.py from the filed land_ask.py: the message as sent is the short pointer message, and the asked file (ask_<READER>.txt) must be shown whole by the reader's own Read. usage: mk_land_ask_v2.py OLD OUT (create-only)"""
import sys
from pathlib import Path
s = Path(sys.argv[1]).read_text(encoding="utf-8")
def sub(a, b):
    global s; assert s.count(a) == 1, (s.count(a), a[:80]); s = s.replace(a, b)
sub('''"""Land one reader's later answer (one or several decisions) from its own transcript: the message as sent after asked_at must be ask_<READER>.txt; the reply is the last assistant text;''',
    '''"""v2 (mk_land_ask_v2.py): the message as sent after asked_at must be the short pointer message ptr_<READER>.txt, which names the filed ask_<READER>.txt by path and sha256; the reader must have opened that file
and nothing else, and every line of it must stand in what its Read showed. The reply is the report it handed back (or, without one, the last assistant text).
Land one reader's later answer (one or several decisions) from its own transcript;''')
sub("usage: land_ask.py TRANSCRIPT ASK.txt FACTS.json", "usage: land_ask.v2.py TRANSCRIPT PTR.txt ASK.txt ASK_REL FACTS.json")
sub("tr, ask, facts, asked_at, ub, ua, out = sys.argv[1:8]", "tr, ptr, ask, rel, facts, asked_at, ub, ua, out = sys.argv[1:10]")
sub("import json, re, sys\n", "import hashlib, json, re, sys\n")
sub('F = Path(ask).read_text(encoding="utf-8"); assert sent and pt(F) in pt(sent[0]), "the message as sent is not the file"; assert reply, "no reply"',
    '''F = Path(ptr).read_text(encoding="utf-8"); assert sent and pt(F) in pt(sent[0]), "the message as sent is not the pointer file"
AB = Path(ask).read_bytes(); sha = hashlib.sha256(AB).hexdigest(); assert sha in F and Path(rel).as_posix().replace("/", "\\\\") in F and Path(ask).resolve().as_posix().endswith(rel), "the pointer message names another file"
uses = [b for m in after if m.get("type") == "assistant" for b in ((m.get("message") or {}).get("content") or []) if isinstance(b, dict) and b.get("type") == "tool_use"]; back = [b for b in uses if b.get("name") == "SubagentHandback"]
reads = [b for b in uses if b not in back]; norm = lambda p: str(p).replace("\\\\", "/").lower()  # noqa: E731
assert reads and all(b.get("name") == "Read" and norm(b["input"].get("file_path")).endswith(rel.lower()) for b in reads), ("it opened or ran something else", [(b.get("name"), str(b.get("input"))[:160]) for b in reads])
rid = {b["id"] for b in reads}; shown = {}
for m in after:
    for b in ((m.get("message") or {}).get("content") or []) if isinstance((m.get("message") or {}).get("content"), list) else []:
        if isinstance(b, dict) and b.get("type") == "tool_result" and b.get("tool_use_id") in rid:
            t = b.get("content"); t = t if isinstance(t, str) else "".join(x.get("text", "") for x in t or [] if isinstance(x, dict)); shown.update({int(n): v for n, v in re.findall(r"^\\s*(\\d+)\\t(.*)$", t, re.M)})
AL = AB.decode("utf-8").split("\\n"); good = sum(len(v) + 1 for n, v in enumerate(AL, 1) if shown.get(n, "" if n == len(AL) and not v else None) == v); share = round(good / sum(len(v) + 1 for v in AL), 4); assert share >= 0.99, ("shown", share)
assert len(back) <= 1, "more than one report"; reply += [(m.get("timestamp"), b["input"]["message"]) for m in after if m.get("type") == "assistant" for b in ((m.get("message") or {}).get("content") or []) if isinstance(b, dict) and b in back]; assert reply, "no reply"''')
sub('"sent": sent[0],', '"sent": sent[0], "file_it_read": {"path": rel, "sha256": sha, "share_shown": share, "by": "every line of the file against the numbered lines the reader\'s own Read returned after asked_at"},')
sub('by a pointer', 'by a pointer') if 'by a pointer' in s else None
Path(sys.argv[2]).open("x", encoding="utf-8", newline="\n").write(s); print("ok")
