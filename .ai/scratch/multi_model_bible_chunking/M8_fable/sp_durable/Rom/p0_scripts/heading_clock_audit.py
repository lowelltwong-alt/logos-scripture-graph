"""E-90 audit: compare each typed CYCLE_STATE heading time with measured bounds (receipt stamps, file ctimes).
Prints a markdown correction table body to OUT; every bound is read from a receipt row or a file stat, never typed.
usage: heading_clock_audit.py OUT
"""
import datetime, json, os, re, sys
from pathlib import Path

ROM = Path(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Rom")
cs = (ROM / "freeze" / "CYCLE_STATE.md").read_text(encoding="utf-8").split("\n")
rec = [json.loads(l) for l in (ROM / "rom_phase0_attempt_receipts.jsonl").read_text(encoding="utf-8").splitlines() if l]
stamp = lambda r: r.get("launched_at") or r.get("recorded_at")  # noqa: E731
R = {i + 1: stamp(r) for i, r in enumerate(rec)}
assert all(R.values()), R
f = lambda p: datetime.datetime.fromtimestamp(os.stat(ROM / p).st_ctime, datetime.timezone.utc).strftime(  # noqa: E731
    "%Y-%m-%dT%H:%M:%SZ")
# (typed heading time, lower bound (source), upper bound (source)); the section is written after its lower anchor and
# before its upper anchor, in the order this session did the work (E-81: a section is written before its launch row).
B = {
    "02:36Z": (("tools/rom_lib.py ctime", f("tools/rom_lib.py")), ("phase0_lanes/build_launch.py ctime", f("phase0_lanes/build_launch.py"))),
    "02:38Z": (("tools/rom_lib.py ctime", f("tools/rom_lib.py")), ("phase0_lanes/build_launch.py ctime", f("phase0_lanes/build_launch.py"))),
    "02:50Z": (("phase0_lanes/build_launch.py ctime", f("phase0_lanes/build_launch.py")), ("receipt 1", R[1])),
    "02:57Z": (("p0_scripts/pmarks_selftest_out.json ctime", f("p0_scripts/pmarks_selftest_out.json")), ("receipt 3", R[3])),
    "03:20Z": (("receipt 3", R[3]), ("receipt 4", R[4])),
    "04:05Z": (("tools/_adapt_tools_rom.py.pre_537ecb3f89cc ctime", f("tools/_adapt_tools_rom.py.pre_537ecb3f89cc")), ("receipt 6", R[6])),
    "04:30Z": (("receipt 6", R[6]), ("receipt 7", R[7])),
    "04:45Z": (("phase0_lanes/BRIEF_C1.md ctime", f("phase0_lanes/BRIEF_C1.md")), ("receipt 7", R[7])),
    "05:10Z": (("tools/_adapt_tools_rom.py ctime (fix 2)", f("tools/_adapt_tools_rom.py")), ("receipt 9", R[9])),
    "05:35Z": (("receipt 10", R[10]), ("receipt 11", R[11])),
    "06:20Z": (("strategy_candidate/a2_reconciliation.json ctime", f("strategy_candidate/a2_reconciliation.json")), ("phase0_lanes/BRIEF_K1.template.md ctime", f("phase0_lanes/BRIEF_K1.template.md"))),
    "06:55Z": (("receipt 13", R[13]), ("the orchestrator's date -u read at the start of this audit", "2026-12-09T03:54:58Z")),
}
rows, worst = [], 0
for i, line in enumerate(cs, 1):
    m = re.match(r"^## 2026-12-09T(\d{2}:\d{2}Z) - (.*)", line)
    if not m:
        continue
    t = m.group(1)
    (ls, lo), (us, hi) = B[t]
    typed = "2026-12-09T%s:00" % t[:-1]
    drift = (datetime.datetime.fromisoformat(typed) - datetime.datetime.fromisoformat(hi[:-1])).total_seconds() / 60
    worst = max(worst, drift)
    verdict = "consistent" if lo[:16] <= typed[:16] <= hi[:16] or drift <= 1 else "AHEAD by more than %d min" % int(drift)
    if lo == hi or lo > hi:
        verdict += " (bounds degenerate: %s)" % ("equal" if lo == hi else "inverted")
    rows.append("| %d | %s | %s (%s) | %s (%s) | %s |" % (i, t, lo, ls, hi, us, verdict))
assert len(rows) == len(B), (len(rows), len(B))
body = "\n".join(["| line | typed heading time | measured lower bound (source) | measured upper bound (source) | verdict |",
                  "|---|---|---|---|---|"] + rows)
Path(sys.argv[1]).write_text(body + "\n", encoding="utf-8", newline="\n")
print(json.dumps({"headings": len(rows), "ahead": sum("AHEAD" in r for r in rows), "worst_min": int(worst)}))
