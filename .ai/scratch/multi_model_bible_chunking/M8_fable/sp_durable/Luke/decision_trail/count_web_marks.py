"""Which verses of Luke open, in the World English Bible as the readers saw it, with an opening quotation mark although the speech before it has not been closed (the mark repeated at a new paragraph inside a speech)? usage, from SP: count_web_marks.py OUT.json"""
import json, re, sys
from pathlib import Path
sys.dont_write_bytecode = True; sys.stdout.reconfigure(encoding="utf-8"); W = {}
for p in sorted(Path("Luke/review/r1/packets").glob("P[0-9][0-9]_text.md")):     # the text as the blind readers were shown it
    for m in re.finditer(r"(?ms)^## (\d+:\d+)[^\n]*\n(.*?)(?=^## |\Z)", p.read_text(encoding="utf-8")):
        t = re.search(r"(?ms)^WEB: (.*)", m[2]); W.setdefault(m[1], t[1].strip() if t else "")
k = lambda v: tuple(map(int, v.split(":"))); V = sorted(W, key=k); rows = [json.loads(l) for l in Path("Luke/close/rows_final.v5.jsonl").read_text(encoding="utf-8").splitlines() if l.strip()]; OP = {":".join(re.search(r"\.(\d+)\.(\d+)", r["span"]).groups()) for r in rows}  # noqa: E731
depth = 0; rep, new, end, odd = [], [], None, []
for v in V:
    t = re.sub(r"\[fn\]", "", W[v]); lead = re.match(r"[“‘\s]*", t)[0]; first = True
    if "“" in lead: (rep if depth else new).append(v)
    for i, c in enumerate(t):
        if c == "“":
            if depth and i < len(lead): continue      # a repeated mark opens no new level
            if depth: odd.append((v, "opened inside an open speech")); depth = 1; continue
            depth = 1
        elif c == "”":
            if not depth: odd.append((v, "closed without an opening"))
            depth = 1 if depth and t[i + 1:i + 2] == "’" else 0     # ”’ closes a quotation inside the speech, not the speech
inside = [v for v in V if re.match(r"‘", re.sub(r"\[fn\]", "", W[v]).lstrip())]
O = {"schema": "m8_luke_web_marks.v1", "verses": len(V), "verses_that_open_with_a_double_mark": len(rep) + len(new), "repeated_mark_at_the_opening": rep, "of_them_our_passages": [v for v in rep if v in OP], "open_with_a_single_mark": inside, "odd_places": odd}
Path(sys.argv[1]).write_bytes((json.dumps(O, ensure_ascii=False, indent=1) + "\n").encode("utf-8")); print(len(V), "verses | open with a mark", len(rep) + len(new), "| repeated", len(rep), "| ours", O["of_them_our_passages"], "| single mark first", inside, "\nodd", odd[:12], len(odd)); print(rep)
