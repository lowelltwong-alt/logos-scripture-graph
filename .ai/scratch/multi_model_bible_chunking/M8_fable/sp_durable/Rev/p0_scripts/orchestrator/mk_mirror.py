import shutil, sys
from pathlib import Path
M8, S = Path(sys.argv[1]), Path(sys.argv[2]); T = S / "mirror/M8_fable"
if T.parent.exists(): shutil.rmtree(T.parent)
skip = {"extracts", "lexical", "lexical_substrate", "transcripts", "shell_outputs", "__pycache__", "orchestrator_scratch"}
src = M8 / "sp_durable/Rev"; n = b = 0
for p in src.rglob("*"):
    r = p.relative_to(src)
    if p.is_file() and not (set(r.parts) & skip) and ".pre_" not in p.name and p.stat().st_size < 3_000_000:
        q = T / "sp_durable/Rev" / r; q.parent.mkdir(parents=True, exist_ok=True); shutil.copyfile(p, q); n += 1; b += p.stat().st_size
d = T / "sp_durable/campaign/decision_index"; d.mkdir(parents=True)
for f in ("gen_decision_index.py", "check_minimum_trail.py", "show_decision.py"): shutil.copyfile(M8 / "sp_durable/campaign/decision_index" / f, d / f)
shutil.copyfile(S / "rev_now_rows.jsonl", T / "sp_durable/Rev/rows_now.jsonl"); print("files", n, "MB", round(b / 1e6, 1))
