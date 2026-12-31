import json, re, sys
names = ["pre_guard", "build_summary", "audit_sent", "record_launch"]
with open(sys.argv[1], encoding="utf-8") as f:
    for ln, l in enumerate(f):
        if ln < 12000 or not any(x in l for x in names): continue
        r = json.loads(l); c = (r.get("message") or {}).get("content")
        if not isinstance(c, list): continue
        for b in c:
            if b.get("type") != "tool_use": continue
            s = json.dumps(b["input"], ensure_ascii=False)
            for x in names:
                for m in re.finditer(re.escape(x) + r"\.py", s):
                    w = s[max(0, m.start() - 160): m.end() + 60]
                    if re.search(r"write_text|write_bytes|\.replace\(|sed -i|\bcp \S*%s|\bmv |cat > \S*%s|Path\([^)]*%s|open\([^)]*%s" % ((x,) * 4), w): print(ln, r["timestamp"][:19], b["name"], x, "|", w.replace("\\n", " ")[:230])
