"""unsure_drawn.py SP : every place a full reader both drew and held unsure, how each of its parts marked it, what its own report's list says, and which passages on either side have an entry (with the 'either way' reason or not)."""
import glob, json, sys
from pathlib import Path
SP = Path(sys.argv[1]); J = lambda p: json.loads(Path(p).read_text(encoding="utf-8")); sys.path.insert(0, str(SP / "Acts/tools"))
D = {e["decision_id"]: e for e in J(SP / "Acts/disputes.json")["entries" if "entries" in J(SP / "Acts/disputes.json") else "disputes"]}
R = [json.loads(l) for l in (SP / "Acts/fix_pass/applied/rows_after_fix_lanes.v3.jsonl").read_text(encoding="utf-8").splitlines()]
ends = {}
for r in R:
    s = json.dumps(r.get("spans") or r.get("span") or r.get("passage")); import re; v = re.findall(r"Acts\.(\d+)\.(\d+)", s); ends[r["decision_id"]] = ("%s:%s" % v[0], "%s:%s" % v[-1])
for k, f, n in (("RF", "review_fable.json", "Fable"), ("RS", "review_sonnet.json", "Sonnet")):
    parts = {Path(p).parent.name + "/" + Path(p).stem: J(p) for p in sorted(glob.glob(str(SP / f"Acts/decision_trail/readers/{k}/*/D*.json"))) if "unsure" in J(p) and "seams" in J(p)}; own = J(SP / f"Acts/decision_trail/readers/{k}/{f}").get("own_seams") or {}
    dr = {s for d in parts.values() for s in d["seams"]}; un = {s for d in parts.values() for s in d["unsure"]}
    print("==", n, "own_seams keys", {a: len(b) if hasattr(b, "__len__") else b for a, b in own.items()} if isinstance(own, dict) else type(own), "| parts", len(parts), "| places unsure in some part", len(un), "| drawn and unsure", len(dr & un))
    for s in sorted(dr & un, key=lambda s: [int(x) for x in re.split("[:/]", s)]):
        a, b = s.split("/"); near = [u for u, (x, y) in ends.items() if y == a or x == b]
        say = {u: ("either way" if any("could go either way" in t and n in t for t in D[u]["listed_because"]) else "entry, no such reason") if u in D else "NO ENTRY" for u in near}
        print(s, {q: "drew" if s in d["seams"] else "unsure" for q, d in parts.items() if s in d["seams"] + d["unsure"]}, "| report's unsure list has it:", any(str(x).split("/")[-1] == b for x in (own.get("unsure") or [])), "| its seams:", any(str(x).split("/")[-1] == b for x in (own.get("seams") or [])), "|", say)
