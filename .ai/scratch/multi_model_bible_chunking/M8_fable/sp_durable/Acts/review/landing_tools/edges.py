"""Where each reader text file begins and ends, the nearest break of ours, and whether a reader cut at a file's first verse. usage: edges.py SP"""
import json, re, sys
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8"); SP = Path(sys.argv[1]); D = SP / "Acts/review/r1/texts"
v2 = lambda r: r.replace("Acts.", "").replace(".", ":"); key = lambda v: tuple(map(int, v.split(":")))
rows = [json.loads(l) for l in (SP / "Acts/review/r1/reviewed_rows.jsonl").read_text(encoding="utf-8").splitlines() if l.strip()]; our = sorted({v2(r["span"].split("-")[0]) for r in rows[1:]}, key=key)
verses = [v2(r) for r in json.loads((SP / "Acts/pmarks_Acts.json").read_text(encoding="utf-8")).get("web_paragraph_starts", [])]
cuts = {}
for rv in ("RS", "RF"):
    for f in (SP / "Acts/decision_trail/readers" / rv).glob("*/S[0-9][0-9].json"): cuts.setdefault(rv, set()).update(re.sub(r"[ab]$", "", z.split("/")[1]) for z in json.loads(f.read_text(encoding="utf-8"))["seams"])
for t in sorted(D.glob("T[0-9][0-9].md")):
    h = re.search(r"Acts (\d+:\d+)-(\d+:\d+)", t.read_text(encoding="utf-8").split("\n")[0]); a, b = h[1], h[2]
    near = lambda v: min(our, key=lambda o: abs((key(o)[0] - key(v)[0]) * 100 + key(o)[1] - key(v)[1]))
    print(t.name, a, "-", b, "| first verse: nearest break of ours", near(a), "| Sonnet cut at it:", a in cuts["RS"], "Fable:", a in cuts["RF"], "| last verse: nearest", near(b))
