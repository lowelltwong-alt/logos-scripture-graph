"""After a rebuild: for every entry/story/front-fault item of the batch inventory, is a quoted false text still in the new entry (or story), and which record verses or quoted words now appear.
usage: worklist.py INV DISPUTES STORIES_DIR OUT.json   -> prints counts by kind/mark/state"""
import json, re, sys, collections
from pathlib import Path
inv = json.load(open(sys.argv[1], encoding="utf-8")); D = {e["decision_id"][-3:]: e for e in json.load(open(sys.argv[2], encoding="utf-8"))["entries"]}
ST = {}
for p in sorted(Path(sys.argv[3]).glob("b[0-9][0-9].json")): ST.update({k[-3:]: v for k, v in json.load(open(p, encoding="utf-8")).items()})
norm = lambda s: re.sub(r"\s+", " ", s.replace("...", " ")).strip()
out = []; c = collections.Counter()
for i in inv["items"]:
    if i["kind"] not in ("entry", "story", "front_faults"): continue
    d = (i["decision_id"] or "")[-3:]; e = D.get(d); s = ST.get(d)
    hay = norm(json.dumps(e, ensure_ascii=False) if i["kind"] == "entry" and e else " ".join(str(s.get(f, "")) for f in ("reason", "story", "would_change_it", "still_open")) if s else "")
    for w in (i["words"] if isinstance(i["words"], list) else [i["words"]]):
        t = norm(str(w.get("text") or "")); parts = [p_ for p_ in re.split(r"\s*\.\.\.\s*|\s*…\s*", str(w.get("text") or "")) if len(p_.strip()) > 12]
        present = bool(parts) and all(norm(p_) in hay for p_ in parts)
        rv = sorted(set(re.findall(r"\b\d+:\d+\b", str(w.get("record")) + " " + str(w.get("why")))))
        st = ("false_text_still_there" if present else "false_text_gone") if w.get("kind") == "false" else ("quoted_text_still_there" if present else "quoted_text_gone" if parts else "no_quote")
        c[(i["kind"], i["mark"], st)] += 1; out.append({"decision": d, "kind": i["kind"], "mark": i["mark"], "lane": i.get("lane"), "finding_kind": w.get("kind"), "state": st, "verses_named": rv, "verses_now_in": [v for v in rv if v in hay], "text": w.get("text"), "record": w.get("record"), "why": w.get("why")})
json.dump(out, open(sys.argv[4], "x", encoding="utf-8"), ensure_ascii=False, indent=1)
for k, v in sorted(c.items()): print(k, v)
