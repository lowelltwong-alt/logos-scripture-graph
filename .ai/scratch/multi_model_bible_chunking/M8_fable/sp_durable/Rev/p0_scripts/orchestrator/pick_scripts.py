import json, shutil
from pathlib import Path
c = json.load(open("scripts_cited.json"))["cited_by"]; rows = [json.loads(l) for l in open("lane_scripts/MANIFEST.v1.jsonl", encoding="utf-8")]
out = Path("lane_scripts_cited"); shutil.rmtree(out, ignore_errors=True); keep = []
for r in rows:
    lane, n = r["file"].split("/")
    if n not in c: continue
    own = [f for f in c[n] if lane.replace("W_", "", 1) in f or lane in f]; last = [f for f in c[n] if f.endswith("rows.jsonl") or f.startswith(("ruling", "fixup"))]
    if own or last or sum(x["file"].endswith("/" + n) for x in rows) == 1:
        d = out / r["file"]; d.parent.mkdir(parents=True, exist_ok=True); shutil.copyfile("lane_scripts/" + r["file"], d); keep.append(dict(r, cited_by=own or c[n]))
(out / "MANIFEST.v1.jsonl").write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in keep), encoding="utf-8", newline="\n")
names = {r["file"].split("/")[1] for r in keep}; print("kept", len(keep), "files,", sum(r["bytes"] for r in keep) // 1024, "KB; from lane folder", sum(r["source"] == "lane folder" for r in keep), "; replayed", sum(r["source"].startswith("replayed") for r in keep), "; of those doubtful", sum("may differ" in r["source"] for r in keep), "| names not covered", sorted(set(c) - names))
