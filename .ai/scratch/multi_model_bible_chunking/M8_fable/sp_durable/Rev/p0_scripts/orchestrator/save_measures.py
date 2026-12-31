"""save_measures.py [PART:LANEDIR:FILE ...]: copy the scripts the rows cite as evidence from the lanes' work folders (a temp
folder) into Rev/writer_measures/<PART>/, create-only, with a manifest. Guarded in-process. LF files only (E-73)."""
import hashlib, json, re, sys
from pathlib import Path
from pre_guard import require_clear
SP = Path(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"); SCR = Path(__file__).resolve().parent.parent
sha = lambda b: hashlib.sha256(b).hexdigest()
plan = []
def cites(p): return sorted(set(re.findall(r"[A-Za-z0-9_]+\.py", p.read_text(encoding="utf-8").replace("\\n", " "))))
for i in range(1, 11):
    P = "W%d" % i; rows = SP / ("Rev/writer_landed/%s/%s_rows.jsonl" % (P, P))
    for n in cites(rows):
        if (SP / "Rev/tools" / n).exists(): continue
        plan.append((P, n, SCR / ("rev_w/lane_%s/work/%s" % (P, n)), rows))
for a in sys.argv[1:]:
    P, lane, n = a.split(":"); plan.append((P, n, SCR / ("rev_r/%s/work/%s" % (lane, n)), None))
man = "Rev/writer_measures/MANIFEST.v1.jsonl"; M = SP / man
have = [json.loads(l) for l in M.read_text(encoding="utf-8").splitlines()] if M.exists() else []
todo = []
for P, n, src, rows in plan:
    if not src.exists(): print("MISSING", P, n, src); continue
    b = src.read_bytes(); crlf = b.count(b"\r\n"); b = b.replace(b"\r\n", b"\n"); rel = "Rev/writer_measures/%s/%s" % (P, n)
    assert b"\r" not in b, n
    if (SP / rel).exists(): assert (SP / rel).read_bytes() == b, "exists with other bytes: " + rel; continue
    todo.append((rel, b, {"part": P, "script": n, "path": rel, "sha256": sha(b), "bytes": len(b), "crlf_normalised": crlf, "source_lane_path": str(src), "source_sha256": sha(src.read_bytes()), "cited_by": "Rev/writer_landed/%s rows" % P if rows else "the part's fix-up rows", "note": "copied after the lane ended; the script names lane scratch paths and is kept as the evidence of what was run, not as a tool"}))
if not todo: print("nothing to do"); raise SystemExit(0)
for rel, _, _ in todo: (SP / rel).parent.mkdir(parents=True, exist_ok=True)   # empty folders only: the guard needs the destination folder to exist
require_clear(man, *[t[0] for t in todo])
for rel, b, _ in todo: (SP / rel).parent.mkdir(parents=True, exist_ok=True); (SP / rel).write_bytes(b)
M.write_bytes("".join(json.dumps(x, ensure_ascii=False) + "\n" for x in have + [t[2] for t in todo]).encode("utf-8"))
for rel, b, d in todo: assert sha((SP / rel).read_bytes()) == d["sha256"]; print(rel, d["sha256"][:12], d["bytes"], "crlf", d["crlf_normalised"])
