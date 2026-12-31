"""One word extract of the whole of Matthew for both readers, checked against Matthew's layer before use. After Luke's mk_reader_words.py,
which makes one per packet: here one file holds each lexicon entry once and is kept as xz, because the disk is nearly full.
Runs the shared tool SP/Luke/reader_extract/make_reader_extract.v2.py (digest below) and then Matthew's own check_extract.py, which shares
no code with it, on the unpacked bytes in a temporary folder inside OUT. Writes OUT/ALL_words.jsonl.xz and OUT/words.json, create-only.
OUT is a scratch folder: third-party lexicon text, never committed; the tool rebuilds the same bytes from the layer.
usage: mk_reader_words.py --out DIR [--sp SP]"""
import argparse, hashlib, json, lzma, os, subprocess, sys, tempfile
from pathlib import Path
sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent; SP = HERE.parents[1]; TOOL = SP / "Luke/reader_extract/make_reader_extract.v2.py"
TOOL_SHA = "a1325c25116c3aefdcca39606046b3537c09465d6a17a717b4390c803a9a1efa"
sha = lambda b: hashlib.sha256(b).hexdigest()  # noqa: E731
ap = argparse.ArgumentParser(); ap.add_argument("--out", required=True); ap.add_argument("--sp"); a = ap.parse_args(); out = Path(a.out)
if a.sp: SP = Path(a.sp); TOOL = SP / "Luke/reader_extract/make_reader_extract.v2.py"
env = dict(os.environ, PYTHONUTF8="1", PYTHONDONTWRITEBYTECODE="1")
if sha(TOOL.read_bytes()) != TOOL_SHA: sys.exit("REFUSED: the extract tool is not at the digest Luke checked")
if (out / "words.json").exists() or (out / "ALL_words.jsonl.xz").exists(): sys.exit("REFUSED: %s already holds an extract" % out)
out.mkdir(parents=True, exist_ok=True)
with tempfile.TemporaryDirectory(dir=out) as t:
    f = Path(t) / "ALL_words.jsonl"
    p = subprocess.run([sys.executable, "-B", str(TOOL), "extract", "--book", "Matt", "--range", "ALL", "--out", str(f)], capture_output=True, text=True, encoding="utf-8", env=env)
    if p.returncode: sys.exit("REFUSED: extract rc %d %s" % (p.returncode, (p.stdout + p.stderr)[-300:]))
    c = subprocess.run([sys.executable, "-B", str(HERE / "check_extract.py"), str(SP), str(f)], capture_output=True, text=True, encoding="utf-8", env=env)
    if c.returncode or "UNEXPLAINED {}" not in c.stdout: sys.exit("REFUSED: the extract differs from the layer: %s" % (c.stdout + c.stderr)[:600])
    raw = f.read_bytes()
b = lzma.compress(raw, preset=6)
if lzma.decompress(b) != raw: sys.exit("REFUSED: the packed bytes do not unpack to the extract")
with open(out / "ALL_words.jsonl.xz", "xb") as fh: fh.write(b)
j = {"schema": "matt_reader_words.v1", "tool": "Luke/reader_extract/make_reader_extract.v2.py", "tool_sha256": TOOL_SHA,
     "extracts": [{"file": "ALL_words.jsonl.xz", "range": "1:1-28:20", "sha256": sha(b), "bytes": len(b), "unpacked_sha256": sha(raw), "unpacked_bytes": len(raw)}]}
with open(out / "words.json", "xb") as fh: fh.write((json.dumps(j, indent=1) + "\n").encode("utf-8"))
print(json.dumps({"checked": True, "bytes": len(b), "unpacked_bytes": len(raw), "words_json": sha((out / "words.json").read_bytes())}))
