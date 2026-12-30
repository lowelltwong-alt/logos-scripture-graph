"""CF2 slices: RP verse heads, WEB lines, pmarks context, extra tie/greps."""
import json, re
from pathlib import Path
SP = Path(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable")
C = SP / "Luke" / "strategy_candidate"
rp = {}
for l in (SP / "Luke" / "Luke_rp.txt").read_text("utf-8").split("\n"):
    if "\t" in l:
        r, t = l.split("\t", 1); c, v = r.split(".")[1:3]; rp["%s:%s" % (c, v)] = t
print("RP14", " | ".join("%s %s" % (v, rp["14:%d" % v][:38]) for v in range(1, 25)))
for r in ["6:1", "8:37", "8:40", "9:10", "10:17", "23:7", "23:11", "19:28", "19:45", "4:16", "8:4", "22:52", "22:63", "22:65", "18:15", "24:9"]:
    print("RP", r, rp[r][:90])
web = (SP / "Luke" / "Luke_web_clean.txt").read_text("utf-8").split("\n")
ch = None
for i, l in enumerate(web):
    m = re.match(r"\D*?(\d+)\s*$", l) if not l.startswith("[v]") and not l.startswith("¶") else None
    if l.startswith("[v] 8 ") or l.startswith("[v] 9 "):
        pass
# find WEB 16:8/16:9 by scanning chapter banners
cur = 0
for l in web:
    if not l.startswith("[v]") and re.search(r"(?i)chapter\s+(\d+)|^=+\s*(\d+)|^#\s*(\d+)", l):
        mm = re.search(r"(\d+)", l); cur = int(mm.group(1))
    if cur == 16 and (l.startswith("[v] 8 ") or l.startswith("[v] 9 ")):
        print("WEB16", l[:160])
print("WEB banner sample", [l[:40] for l in web[:3]])
pm = (SP / "Luke" / "pmarks_Luke.json").read_text("utf-8")
for m in re.finditer(r"19[.:]38\b", pm):
    print("PM", pm[max(0, m.start() - 80):m.end() + 160].replace("\n", " "))
for k, f in (("md", "book_strategy_Luke.a3.md"), ("plan", "strategy_plan_Luke.a3.json"), ("rep", "strategy_report_Luke.a3.json")):
    t = (C / f).read_text("utf-8")
    for pat in [r"ties \(", r"\(([a-g])\) (?:binds|keeps)", r"under \(([a-g])\)", r"Adopted as written", r"closed definition", r"six weakest", r"inside a quoted acclamation", r"before the acclamation", r"no seam depends on the label", r"unexpressed women", r"Mark 10:13"]:
        n = len(re.findall(pat, t))
        if n:
            ms = [m.start() for m in re.finditer(pat, t)]
            print("G", k, repr(pat), n, [t[max(0, s - 60):s + 90].replace("\n", " ") for s in ms[:3]])
