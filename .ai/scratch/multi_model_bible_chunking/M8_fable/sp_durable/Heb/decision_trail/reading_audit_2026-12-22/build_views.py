"""Rebuild what the viewer would have printed for each decision a record checker was given, in a scratch copy holding exactly the input versions its brief names (each digest checked).
usage: build_views.py LANE BRIEF VIEWER OUTDIR [REL=COPY ...]   (REL=COPY puts an older saved copy in place of the current file; its digest must match the brief)"""
import hashlib, json, re, shutil, subprocess, sys
from pathlib import Path
SP = Path("C:/wt/logos-t423-m8-fable/.ai/scratch/multi_model_bible_chunking/M8_fable/sp_durable"); lane, brief, viewer, out = sys.argv[1], Path(sys.argv[2]), sys.argv[3], Path(sys.argv[4])
over = dict(a.split("=", 1) for a in sys.argv[5:]); t = brief.read_text(encoding="utf-8"); seg = t[t.find("## INPUTS"):]; seg = seg[:seg.find("\n## ", 5)]
tree = out / "tree"; tree.exists() and shutil.rmtree(tree); sha = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()
for line in seg.split("\n"):
    ds, ps = re.findall(r"\b[0-9a-f]{64}\b", line), re.findall(r"`([^`]+)`", line)
    if not ds or not ps or not ps[0].startswith("SP\\"): continue
    rel = ps[0][3:].replace("\\", "/"); src = Path(over.get(rel, SP / rel)); assert sha(src) == ds[0], ("digest", rel); d = tree / rel; d.parent.mkdir(parents=True, exist_ok=True); shutil.copyfile(src, d)
ids, partA = [], set()
for m in re.finditer(r"^\d+\. `(M8-Heb-\d{3})`[^\n]*", t, re.M):
    ids.append(m.group(1)); "random tenth" in m.group(0) and partA.add(m.group(1))
V = tree / "Heb/p0_scripts" / viewer; views = {}
for i in ids:
    for v in (["text", "reasons"] if i in partA else ["text", "reasons", "reviewers", "entry", "story"]):
        r = subprocess.run([sys.executable, "-B", str(V), v, i], capture_output=True, text=True, encoding="utf-8"); assert r.returncode == 0, (i, v, r.stderr[-300:]); views["%s %s" % (v, i)] = r.stdout
(out / "views.json").write_bytes(json.dumps({"lane": lane, "brief_sha256": sha(brief), "viewer_sha256": sha(V), "ids": ids, "part_A_only": sorted(partA), "views": views}, ensure_ascii=False).encode())
print(lane, "ids", len(ids), "part A only", sorted(partA), "views", len(views), "chars", sum(map(len, views.values())))
