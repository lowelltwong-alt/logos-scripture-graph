"""One word extract per text file of the readers (texts.json), so its ranges show no edge of ours; the same bytes for both readers, each checked against Acts' layer before use.
Runs the shared tool SP/Luke/reader_extract/make_reader_extract.v2.py (digest below) and then check_extract.py,
which shares no code with it. Writes OUT/Tnn_words.jsonl and OUT/words.json, create-only. OUT is a scratch folder: about
8 MB a packet, never committed, and the tool rebuilds the same bytes from the layer.
usage: mk_reader_words.py --packets DIR --out DIR"""
import argparse, hashlib, json, os, re, subprocess, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent; SP = HERE.parents[1] if (HERE.parents[1] / "Acts/lexical").is_dir() else Path("C:/wt/logos-t423-m8-fable/.ai/scratch/multi_model_bible_chunking/M8_fable/sp_durable"); TOOL = SP / "Luke/reader_extract/make_reader_extract.v2.py"
TOOL_SHA = "a1325c25116c3aefdcca39606046b3537c09465d6a17a717b4390c803a9a1efa"
sha = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()
ap = argparse.ArgumentParser(); ap.add_argument("--packets", required=True); ap.add_argument("--out", required=True); a = ap.parse_args()
env = dict(os.environ, PYTHONUTF8="1", PYTHONDONTWRITEBYTECODE="1"); out = Path(a.out); man = json.loads((Path(a.packets) / "texts.json").read_text(encoding="utf-8"))
if sha(TOOL) != TOOL_SHA: sys.exit("REFUSED: the extract tool is not at the digest Luke checked")
if (out / "words.json").exists(): sys.exit("REFUSED: %s exists" % (out / "words.json"))
out.mkdir(parents=True, exist_ok=True); L = []
for n, k in enumerate(man["texts"], 1):
    x, y = re.findall(r"(\d+)[.:](\d+)", k["range"]); r = "%s:%s-%s:%s" % (*x, *y); f = out / ("T%02d_words.jsonl" % n)
    p = subprocess.run([sys.executable, "-B", str(TOOL), "extract", "--book", "Acts", "--range", r, "--out", str(f)], capture_output=True, text=True, encoding="utf-8", env=env)
    if p.returncode: sys.exit("REFUSED: extract %s rc %d %s" % (r, p.returncode, (p.stdout + p.stderr)[-300:]))
    c = subprocess.run([sys.executable, "-B", str(HERE / "check_extract.py"), str(SP), str(f)], capture_output=True, text=True, encoding="utf-8", env=env)
    if c.returncode or "UNEXPLAINED {}" not in c.stdout: sys.exit("REFUSED: %s differs from the layer: %s" % (f.name, (c.stdout + c.stderr)[:600]))
    L.append({"file": f.name, "range": r, "sha256": sha(f), "bytes": f.stat().st_size}); print(f.name, r, "checked")
b = json.dumps({"schema": "acts_reader_words.v1", "tool": "Luke/reader_extract/make_reader_extract.v2.py", "tool_sha256": TOOL_SHA, "extracts": L}, indent=1) + "\n"
(out / "words.json").write_text(b, encoding="utf-8", newline="\n"); print(json.dumps({"extracts": len(L), "bytes": sum(x["bytes"] for x in L), "words_json": sha(out / "words.json")}))
