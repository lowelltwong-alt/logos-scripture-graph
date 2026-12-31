import shutil, sys
from pathlib import Path
M8, S = Path(sys.argv[1]), Path(sys.argv[2]); T = S / "mirror/M8_fable"
# copy only what changed (size or modified time) and drop what the project no longer has, so the result equals a fresh copy
want = set(); same = lambda p, q: q.exists() and (q.stat().st_size, q.stat().st_mtime_ns) == (p.stat().st_size, p.stat().st_mtime_ns)
skip = {"extracts", "lexical", "lexical_substrate", "transcripts", "shell_outputs", "__pycache__", "orchestrator_scratch"}
src = M8 / "sp_durable/Rev"; n = b = 0
for p in src.rglob("*"):
    r = p.relative_to(src)
    if p.is_file() and not (set(r.parts) & skip) and ".pre_" not in p.name and p.stat().st_size < 3_000_000:
        q = T / "sp_durable/Rev" / r; want.add(q); b += p.stat().st_size
        if not same(p, q): q.parent.mkdir(parents=True, exist_ok=True); shutil.copy2(p, q); n += 1
d = T / "sp_durable/campaign/decision_index"; d.mkdir(parents=True, exist_ok=True)
for f in ("gen_decision_index.py", "check_minimum_trail.py", "show_decision.py"): shutil.copyfile(M8 / "sp_durable/campaign/decision_index" / f, d / f)
shutil.copyfile(S / "rev_now_rows.jsonl", T / "sp_durable/Rev/rows_now.jsonl"); [q.unlink() for q in (T / "sp_durable/Rev").rglob("*") if q.is_file() and q not in want and q.name != "rows_now.jsonl"]
print("files", len(want), "copied", n, "MB", round(b / 1e6, 1))
