"""Paragraph statements in all rows: mark R (RP pilcrow), W (WEB paragraph), Rm/Wm (inside the verse), F (WEB footnote) or 0 after each verse named."""
import json, re, sys
sys.stdout.reconfigure(encoding="utf-8")
rows = [json.loads(l) for l in open(sys.argv[1], encoding="utf-8") if l.strip()]; d = json.load(open(sys.argv[2], encoding="utf-8"))
R, W, Rm, Wm, F = (set(x) for x in (d["rp_paragraph_starts"], d["web_paragraph_starts"], d["rp_paragraph_midverse"], d["web_paragraph_midverse"], d["web_footnote_verses"]))
def f(v): k = "Mark." + v.replace(":", "."); return "".join(t for t, s in (("R", R), ("W", W), ("r", Rm), ("w", Wm), ("F", F)) if k in s) or "0"
def txt(x):
    if isinstance(x, str): yield x
    elif isinstance(x, dict):
        for v in x.values(): yield from txt(v)
    elif isinstance(x, list):
        for v in x: yield from txt(v)
n = 0
for r in rows:
    seen = set()
    for t in txt(r):
        for s in re.split(r"(?<=[.;])\s+(?=[A-Z(])", t):
            if not re.search(r"(?i)pilcrow|paragraph|footnote", s) or s in seen: continue
            seen.add(s); q = re.sub(r"\s*\((INFERRED|EXTRACTED|MEASURED|REPORTED)[^)]*\)", "", s)
            q = re.sub(r"(rp|web|sbl):Mark\.(\d+)\.(\d+)", r"\1 \2:\3", q)
            if not re.search(r"\d+:\d+", q): continue
            n += 1; print(r["row_id"] if "row_id" in r else r.get("id", "?"), "|", re.sub(r"\d+:\d+", lambda m: m.group(0) + "[" + f(m.group(0)) + "]", q)[:330])
print(n)
