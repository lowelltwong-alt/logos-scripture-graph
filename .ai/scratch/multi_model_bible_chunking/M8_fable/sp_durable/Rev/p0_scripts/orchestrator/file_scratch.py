"""File what stood only in scratch (parent's order, 2026-12-21): my tools, gate and landing records, unfiled notes, today's hand-written stories, and the lanes' uncited scripts.
Create-only: nothing that exists is overwritten; the guard runs in this process on the parent folders; every copy is read back."""
import hashlib, json, re, shutil, sys
from pathlib import Path
from pre_guard import require_clear
SP = Path(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"); S = Path(".").resolve(); inv = set(json.load(open("inventory.json"))); jobs = []
sha = lambda b: hashlib.sha256(b).hexdigest()
for p in sorted(S.iterdir()):
    if not p.is_file(): continue
    if p.suffix in (".py", ".sh") and not p.name.startswith("tmp_"): jobs.append((p, "Rev/p0_scripts/orchestrator/" + p.name, "tool of the coordinating session"))
    elif re.match(r"(gate|landing|outcome|rec|audit|build|land|accept|retire)_\w+\.(txt|json)$", p.name): jobs.append((p, "Rev/p0_scripts/orchestrator/gate_records/" + p.name, "gate, audit, launch or landing record"))
    elif p.suffix == ".md" and "rev_p0/" + p.name in inv: jobs.append((p, "Rev/p0_scripts/orchestrator/notes/" + p.name, "note or log text of the coordinating session"))
for n in ("stories.v0.json", "parse_pairs_rev.json"): jobs.append((S / n, "Rev/decision_trail/drafts/" + n, "draft for the decision record"))
man = [json.loads(l) for l in open("lane_scripts/MANIFEST.v1.jsonl", encoding="utf-8")]
for r in man:
    q = SP / "Rev/decision_trail/lane_scripts" / r["file"]; r["cited"] = q.exists()
    if not q.exists(): jobs.append((S / "lane_scripts" / r["file"], "Rev/decision_trail/lane_scripts/" + r["file"], "script of a review or writer lane, not cited"))
tot = sum(p.stat().st_size for p, _, _ in jobs); bad = [t for _, t, _ in jobs if (SP / t).exists()]; mail = [p.name for p, _, _ in jobs if re.search(r"[\w.]+@(gmail|outlook|hotmail)\.", p.read_text(encoding="utf-8", errors="replace"))]
print("files", len(jobs), "KB", tot // 1024, "exist already", bad[:5], "with an address", mail)
if "--write" not in sys.argv or bad or mail: sys.exit(0 if not (bad or mail) else 2)
print(require_clear("Rev/p0_scripts", "Rev/decision_trail", "Rev/decision_trail/lane_scripts")); rows = []
for p, t, w in jobs:
    q = SP / t; q.parent.mkdir(parents=True, exist_ok=True); b = p.read_bytes().replace(b"\r\n", b"\n")
    with open(q, "xb") as f: f.write(b)
    assert sha(q.read_bytes()) == sha(b), t; rows.append({"file": t, "what": w, "sha256": sha(b), "scratch_sha256": sha(p.read_bytes()), "bytes": len(b)})
m = SP / "Rev/p0_scripts/orchestrator/FILED_FROM_SCRATCH.v1.jsonl"
with open(m, "x", encoding="utf-8", newline="\n") as f: f.writelines(json.dumps(r, ensure_ascii=False) + "\n" for r in rows)
with open(SP / "Rev/decision_trail/lane_scripts/MANIFEST.v2.jsonl", "x", encoding="utf-8", newline="\n") as f: f.writelines(json.dumps(r, ensure_ascii=False) + "\n" for r in man)
print("filed", len(rows), "read back equal", len(rows), "| list", sha(m.read_bytes())[:12])
