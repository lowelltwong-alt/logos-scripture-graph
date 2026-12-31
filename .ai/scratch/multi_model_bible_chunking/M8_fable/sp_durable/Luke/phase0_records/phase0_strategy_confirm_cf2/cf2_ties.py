"""CF2 unit 3: ties by enumeration against the a3 plan, tie citations across md/plan/report, RP slices."""
import json, re
from pathlib import Path
SP = Path(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable")
C = SP / "Luke" / "strategy_candidate"
OUT = Path(r"C:\Users\lowel\AppData\Local\Temp\claude\s\194988909763\scratchpad\luke_p0\lane_CF2")
md = (C / "book_strategy_Luke.a3.md").read_text("utf-8")
plan = json.loads((C / "strategy_plan_Luke.a3.json").read_text("utf-8"))
reptxt = (C / "strategy_report_Luke.a3.json").read_text("utf-8")
plantxt = (C / "strategy_plan_Luke.a3.json").read_text("utf-8")
rp = {}
for l in (SP / "Luke" / "Luke_rp.txt").read_text("utf-8").split("\n"):
    if "\t" in l:
        r, t = l.split("\t", 1); c, v = r.split(".")[1:3]; rp["%s:%s" % (c, v)] = t
def key(r):
    c, v = r.split(":"); return (int(c), int(v))
P = plan["parents"]
starts = {p["start"]: p["id"] for p in P}
def parent_of(r):
    for p in P:
        if key(p["start"]) <= key(r) <= key(p["end"]):
            return p["id"]
res = {}
listed = {"a": ["6:17"], "c": ["6:6"], "d": ["4:38", "4:40", "4:42", "9:57", "22:14", "22:66"], "f": ["19:11", "22:47"],
          "g": ["2:21", "2:22", "11:29"]}
res["listed_onset_opens_parent"] = {t: {r: starts.get(r) for r in rs} for t, rs in listed.items()}
must_open = ["21:5", "23:1", "23:26", "24:13", "20:20", "22:54", "24:36", "24:1"]
res["must_open"] = {r: starts.get(r) for r in must_open}
frames = {"9:1-10": ("9:1", "9:10"), "10:1-17": ("10:1", "10:17"), "8:22-37": ("8:22", "8:37"), "23:7-11": ("23:7", "23:11"),
          "19:28-45": ("19:28", "19:45"), "4:14-15": ("4:14", "4:15"), "8:1-3": ("8:1", "8:3"), "4:38-44": ("4:38", "4:44"),
          "2:1-40": ("2:1", "2:40"), "11:14-36": ("11:14", "11:36")}
fr = {}
for k, (a, b) in frames.items():
    inside_starts = [s for s in starts if key(a) < key(s) <= key(b)]
    fr[k] = {"parent_at_start": parent_of(a), "parent_at_end": parent_of(b), "parent_starts_strictly_inside": inside_starts,
             "start_is_parent_start": a in starts}
res["frames"] = fr
for k, v in res.items():
    print(k, json.dumps(v, ensure_ascii=False))
# parents around the cited verses
for r in ["4:14", "4:16", "4:31", "8:1", "8:4", "6:1", "6:6", "6:12", "6:17", "2:1", "11:14", "11:29", "19:11", "22:7", "22:14", "22:47", "22:54", "22:66", "9:51", "9:57"]:
    print("verse", r, "in", parent_of(r), "opens" if r in starts else "")
json.dump(res, open(OUT / "unit3_ties_plan.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
# tie citations
pat = re.compile(r"tie \(?([a-g])\)?|ties? \(([a-g])\)|\(tie ([a-g])\)|under tie \(([a-g])\)")
for name, txt in (("md", md), ("plan", plantxt), ("rep", reptxt)):
    n = 0
    for i, l in enumerate(txt.split("\n"), 1):
        for m in re.finditer(r"\btie \(([a-g])\)|\(tie ([a-g])\)|tie ([a-g])\b", l):
            n += 1
            s = max(0, m.start() - 110)
            print("CITE", name, i, repr(l[s:m.end() + 40]))
    print("CITES", name, n)
for s in ["within one occasion", "same town or custody", "same company", "same-day sequel", "(a)-(e)", "(a)-(g)", "rejoins",
          "same road (tie b)", "across the stages", "binds exactly", "Binds "]:
    print("COUNT", repr(s), "md", md.count(s), "plan", plantxt.count(s), "rep", reptxt.count(s))
for r in ["2:6", "2:21", "2:22", "2:40", "1:80", "4:38", "4:40", "4:42", "4:44", "6:6", "6:17", "9:57", "11:16", "11:29", "19:11",
          "21:5", "22:14", "22:47", "22:54", "22:66", "23:1", "23:26", "24:13", "24:36"]:
    print("RP", r, rp[r][:110])
