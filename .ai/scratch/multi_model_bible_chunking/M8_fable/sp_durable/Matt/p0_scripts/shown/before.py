import json, re, sys
rec, stop = sys.argv[1], sys.argv[2]; n = 0; uses = {}
PAT = re.compile(r"13:5[0-9]|13\.5[0-9]|18:35|\b19:[12]\b|19\.[12]\b|formula|finished|discourse end|discourse_clos|closure|\(context\)|\d+ rows", re.I)
def texts(o):
    if isinstance(o, str): yield o
    elif isinstance(o, dict):
        for k, v in o.items():
            if k not in ("signature", "uuid", "parentUuid", "sessionId", "requestId"): yield from texts(v)
    elif isinstance(o, list):
        for v in o: yield from texts(v)
for i, l in enumerate(open(rec, encoding="utf-8")):
    x = json.loads(l); m = x.get("message") or {}; c = m.get("content")
    if x.get("type") == "attachment": 
        t = "\n".join(texts(x.get("attachment"))); print(i, "ATTACHMENT", (x.get("attachment") or {}).get("type"), len(t), sorted(set(PAT.findall(t)))[:8]); continue
    if x.get("type") not in ("user", "assistant"): continue
    for b in c if isinstance(c, list) else [{"type": "text", "text": c}]:
        if b.get("type") == "tool_use":
            uses[b["id"]] = b; s = json.dumps(b["input"], ensure_ascii=False)
            if b["name"] in ("Write", "Bash") and stop in s and '"seams"' in s.replace('\\"', '"'): print(i, "SAVES", stop, x.get("timestamp")); sys.exit()
            print(i, "USE", b["name"], (b["input"].get("file_path") or b["input"].get("command") or "")[-230:].replace("\n", " ; "), {k: v for k, v in b["input"].items() if k in ("offset", "limit")})
        elif b.get("type") == "tool_result":
            t = b.get("content"); t = t if isinstance(t, str) else "\n".join(q.get("text", "") for q in t or [] if isinstance(q, dict)); hits = {}
            for h in PAT.finditer(t): hits.setdefault(h.group(0), t[max(0, h.start() - 50):h.end() + 50].replace("\n", " "))
            print(i, "  RESULT", len(t), {k: v for k, v in list(hits.items())[:9]} if len(hits) else "")
        elif b.get("type") == "text": print(i, x["type"].upper(), len(b["text"]), sorted(set(PAT.findall(b["text"])))[:10], "|", b["text"][:140].replace("\n", " "))
