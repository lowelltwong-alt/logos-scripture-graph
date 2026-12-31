"""Self-check for SW1's follow-up (execution 2). The deliverable maps decision id -> only the rewritten fields plus by and date.
Checks: ids equal the follow-up list; entry 008 may hold still_open and story; every other entry may hold still_open only; in those, the text
before and after the one sentence named in the view is unchanged byte for byte; no rewritten field says the facts or packet do not quote
something; by is claude-opus-5-5 and date 2026-12-22. Then it overlays the deliverable on the landed s1.json and runs check_stories_acts.py
on the whole share (written to OUT/work/s1_merged.json). Prints one FAULT line per fault and a last line {"entries", "faults"}.
usage: check_sw1_e2.py DELIVERABLE.json SP"""
import json, subprocess, sys
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8")
d, sp = Path(sys.argv[1]), Path(sys.argv[2]); P = sp / "Acts/decision_trail/story_packets"
new, old = json.loads(d.read_text(encoding="utf-8")), json.loads((sp / "Acts/decision_trail/stories/SW1/s1.json").read_text(encoding="utf-8"))
spec = json.loads((P / "SW1_e2_ids.json").read_text(encoding="utf-8")); F = []
if set(new) != set(spec["ids"]): F.append("ids differ: missing %s extra %s" % (sorted(set(spec["ids"]) - set(new)), sorted(set(new) - set(spec["ids"]))))
for k, v in new.items():
    if k not in spec["ids"]: continue
    allowed = {"still_open", "story", "by", "date"} if k == spec["story_too"] else {"still_open", "by", "date"}
    if set(v) - allowed or "still_open" not in v: F.append("%s: fields %s (allowed %s, still_open required)" % (k, sorted(v), sorted(allowed)))
    if v.get("by") != "claude-opus-5-5" or v.get("date") != "2026-12-22": F.append("%s: by/date" % k)
    for f in ("still_open", "story"):
        t = v.get(f)
        if isinstance(t, str) and ("do not quote" in t or "does not quote" in t or "not quoted" in t): F.append("%s %s: still says something is not quoted" % (k, f))
    s = spec["sentences"].get(k)
    if s and isinstance(v.get("still_open"), str):
        o = old[k]["still_open"]; i = o.index(s); pre, suf = o[:i], o[i + len(s):]
        t = v["still_open"]
        if not (t.startswith(pre) and t.endswith(suf) and len(t) >= len(pre) + len(suf)): F.append("%s: text outside the named sentence changed" % k)
merged = {k: dict(old[k], **{f: x for f, x in new.get(k, {}).items()}) for k in old}
w = d.parent / "work"; w.mkdir(exist_ok=True); m = w / "s1_merged.json"
m.write_text(json.dumps(merged, ensure_ascii=False, indent=1) + "\n", encoding="utf-8", newline="\n")
r = subprocess.run([sys.executable, "-B", str(P / "check_stories_acts.py"), str(m), str(P / "SHARE_1_ids.json")], capture_output=True, text=True, encoding="utf-8")
last = (r.stdout.strip().splitlines() or ["(no output)"])[-1]
try:
    nf = json.loads(last)["faults"]
except Exception:
    nf = None
if nf != 0: F.append("check_stories_acts on the merged share: " + last + " | " + " / ".join(x for x in r.stdout.splitlines() if x.startswith("FAULT"))[:600])
for x in F: print("FAULT", x)
print(json.dumps({"entries": len(new), "merged_check": last, "faults": len(F)}))
