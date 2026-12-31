"""Exact field text for the coordinating session's question file (scripted, no retyping).
usage: q_extract.py MERGED.json ROWS.jsonl OUT.md
Writes: would_change_it of the asked ids; 043's would_change_it; the judge's position sentences naming 21:39/21:40 in 120 and 121 and
those stories' sentences naming the judge; every row-142 field sentence containing 'four verses'."""
import json, re, sys
sys.stdout.reconfigure(encoding="utf-8")
mp, rp, op = sys.argv[1:4]
E = {e["decision_id"]: e for e in json.load(open(mp, encoding="utf-8"))["entries"]}
R = {}
for l in open(rp, encoding="utf-8"):
    if l.strip():
        o = json.loads(l); R[o["decision_id"]] = o
sent = lambda t: [s for s in re.split(r"(?<=[.;])\s+", t)]
W = lambda i: E["M8-Acts-" + i].get("would_change_it")
out = []
out.append("### A. SW5 would_change_it that state the writer's rival with no condition (16)\n")
for i in "127 128 129 130 142 143 144 145 146 147 148 149 151 152 153 154".split():
    out.append(f"- {i}: {W(i)}")
out.append("\n### B. SW4 would_change_it that firm the edge or strengthen the rival (4)\n")
for i in "116 118 119 123".split():
    out.append(f"- {i}: {W(i)}")
out.append("\n### C. 043 would_change_it\n")
out.append(f"- 043: {W('043')}")
out.append("\n### D. 120 and 121: the judge's position (script-copied) and the stories\n")
for i in ("120", "121"):
    e = E["M8-Acts-" + i]
    for p in e.get("positions") or []:
        t = json.dumps(p, ensure_ascii=False)
        if "judge" in t.lower():
            txt = " ".join(str(v) for v in (p.values() if isinstance(p, dict) else [p]) if isinstance(v, str))
            for s in sent(txt):
                if "21:39/21:40" in s or "unsure" in s or "own division" in s:
                    out.append(f"- {i} judge position: {s}")
    for s in sent(e.get("story") or ""):
        if "judge" in s:
            out.append(f"- {i} story: {s}")
out.append("\n### E. Row 142 sentences containing 'four verses'\n")
r = R.get("M8-Acts-142") or {}
def walk(v, path):
    if isinstance(v, str):
        for s in sent(v):
            if "four verses" in s:
                out.append(f"- row field {path}: {s}")
    elif isinstance(v, dict):
        for k, x in v.items(): walk(x, f"{path}.{k}" if path else k)
    elif isinstance(v, list):
        for n, x in enumerate(v): walk(x, f"{path}[{n}]")
walk(r, "")
open(op, "w", encoding="utf-8", newline="\n").write("\n".join(out) + "\n")
print("lines", len(out), "row142 found", bool(r), "keys", len(E))
