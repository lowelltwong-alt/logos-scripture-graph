"""How much of a story writer's facts file its tool results really showed, line by line; the models of its replies; its last message.
usage: shown.py RECORD.jsonl FACTS.md OUT.json FINAL.txt"""
import collections, hashlib, json, sys
rec, facts, out, fin = sys.argv[1:5]; got = []; models = collections.Counter(); last = ""; tools = collections.Counter()
for l in open(rec, encoding="utf-8"):
    x = json.loads(l); m = (x.get("message") or {}) if x.get("type") in ("user", "assistant") else {}; c = m.get("content")
    if m.get("role") == "assistant":
        models[m.get("model")] += 1
        for b in c if isinstance(c, list) else []:
            if b.get("type") == "text": last = b["text"]
            if b.get("type") == "tool_use": tools[b["name"]] += 1
    for b in c if isinstance(c, list) else []:
        if b.get("type") == "tool_result":
            t = b.get("content"); got.append(t if isinstance(t, str) else "\n".join(q.get("text", "") for q in t or [] if isinstance(q, dict)))
G = "\n".join(got); L = [l for l in open(facts, encoding="utf-8").read().split("\n") if l.strip()]; miss = [i for i, l in enumerate(L, 1) if l not in G]; n = sum(map(len, L)); s = sum(len(l) for l in L if l in G)
r = {"schema": "m8_matt_story_writer_share.v1", "facts": facts.replace("\\", "/").rsplit("/", 1)[1], "facts_sha256": hashlib.sha256(open(facts, "rb").read()).hexdigest(), "lines": len(L), "lines_not_shown": len(miss), "share_of_characters_shown": round(s / n, 4), "models": dict(models), "tools": dict(tools)}
open(out, "wb").write((json.dumps(r, indent=1) + "\n").encode("utf-8")); open(fin, "wb").write((last.replace("\r", "") + "\n").encode("utf-8")); print(r)
