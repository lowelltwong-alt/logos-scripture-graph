"""Which mentions of the disputed verses did the judge have in front of it before it saved its own division? Searches the launch message and every tool result up to the step that wrote FIRST.json.
A line of the Bible text itself (## C:V, RP:, SBL:, WEB:) is counted apart. usage: seen_before_first.py RECORD.jsonl OUT.json"""
import json, re, sys
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8"); PAT = re.compile(r"\b21[:.](?:19|20|28|29|33|34|36)\b"); H, src, names, step, done = [], [], {}, 0, False
def scan(where, t):
    n = 0
    for ln in t.split("\n"):
        x = re.sub(r"^\s*\d+[\t→]", "", ln)
        if not PAT.search(x): continue
        n += 1
        if not re.match(r"\s*(## \d+:\d+\s*$|RP: |SBL: |WEB: |Luke\.\d+\.\d+\t)", x): H.append({"where": where, "line": x.strip()[:400]})
    src.append({"where": where, "characters": len(t), "lines_naming_them": n})
for l in open(sys.argv[1], encoding="utf-8"):
    try: d = json.loads(l)
    except ValueError: continue
    c = (d.get("message") or {}).get("content")
    if d.get("type") == "user" and isinstance(c, str): scan("launch message", c); continue
    for b in c if isinstance(c, list) else []:
        if not isinstance(b, dict): continue
        if b.get("type") == "text" and d.get("type") == "user": scan("launch message", b["text"])
        if b.get("type") == "tool_use":
            i = b.get("input") or {}; names[b["id"]] = b["name"] + " " + str(i.get("file_path") or i.get("command") or "")[-170:]
            if "FIRST.json" in json.dumps(i) and (b["name"] == "Write" or ">" in str(i.get("command", ""))): done = True
        if b.get("type") == "tool_result":
            t = b.get("content"); scan(names.get(b.get("tool_use_id"), "?"), t if isinstance(t, str) else "\n".join(y.get("text", "") for y in t or [] if isinstance(y, dict)))
    if done: break
o = {"schema": "m8_luke_seen_before_first.v1", "verses": "21:19 21:20 21:28 21:29 21:33 21:34 21:36", "searched": src, "mentions_outside_the_bible_text": H, "stopped_at_first_json": done}
Path(sys.argv[2]).write_text(json.dumps(o, ensure_ascii=False, indent=1) + "\n", encoding="utf-8", newline="\n"); print("searched:"); [print("  ", x["characters"], x["lines_naming_them"], x["where"][-150:]) for x in src]; print("outside the Bible text:", len(H)); [print("  ", h["where"][-60:], "|", h["line"][:260]) for h in H]
