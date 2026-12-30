"""When was a worker first shown a disputed place, and had it already saved its own division? Usage: seen.py TRANSCRIPT SAVED_FILE_NAME REGEX [REGEX2 = skip lines holding this]"""
import json, re, sys
sys.stdout.reconfigure(encoding="utf-8"); T, SAVE, PAT = sys.argv[1:4]; skip = sys.argv[4] if len(sys.argv) > 4 else None
seen = set(); step = 0; saved = None; hits = []; name = {}
def body(c):
    if isinstance(c, str): return c
    if isinstance(c, list): return "\n".join(x.get("text", "") if isinstance(x, dict) else str(x) for x in c)
    return ""
for l in open(T, encoding="utf-8"):
    d = json.loads(l); m = d.get("message") or {}; c = m.get("content")
    if isinstance(c, str) and m.get("role") == "user" and step == 0:
        for q in c.split("\n"):
            if re.search(PAT, q): hits.append((0, "launch message", q.strip()[:200]))
    if not isinstance(c, list): continue
    for b in c:
        if b.get("type") == "tool_use" and b["id"] not in seen:
            seen.add(b["id"]); step += 1; name[b["id"]] = (step, json.dumps(b["input"], ensure_ascii=False)[:150])
            if saved is None and re.search(SAVE, json.dumps(b["input"])) and (b["name"] in ("Write",) or re.search(r"open\(|>\s*\S*%s|write" % SAVE, json.dumps(b["input"]))): saved = step
        elif b.get("type") == "tool_result" and ("r", b["tool_use_id"]) not in seen:
            seen.add(("r", b["tool_use_id"])); k = name.get(b["tool_use_id"], (None, ""))
            for q in body(b.get("content")).split("\n"):
                if re.search(PAT, q) and not (skip and re.search(skip, q)):
                    for mm in list(re.finditer(PAT, q))[:2]: hits.append((k[0], k[1][:110], q[max(0, mm.start() - 110): mm.end() + 90].strip()))
print("steps", step, "own division first written at step", saved); n = 0
for h in hits:
    if saved is None or h[0] is None or h[0] < saved: n += 1; print(" BEFORE step", h[0], "|", h[1], "|", h[2])
print("hits before:", n, "all:", len(hits))
