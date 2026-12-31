"""Check and file one landed reading of Luke (S1, S2, S3, J; F1.. later). Reads the lane's OUT by the names its brief gave; writes create-only
under Luke/decision_trail/readers/R<S|F>/<lane>/ and a MANIFEST. Refused unless: the assembler, run again here, gives the same file;
every S file is older than the first R file; the S files were not written after the rows could be read.
usage: land_reader.py --lane S1 --out DIR --packets 1-4 [--joins 91-92] --model M --final FILE"""
import argparse, hashlib, json, subprocess, sys, tempfile, shutil
from pathlib import Path
H = Path(__file__).resolve().parent; BK = H.parent; sha = lambda b: hashlib.sha256(b).hexdigest()
ap = argparse.ArgumentParser()
for n in ("--lane", "--out", "--packets", "--joins", "--model", "--final"): ap.add_argument(n)
a = ap.parse_args(); out = Path(a.out); die = lambda m: sys.exit("land_reader: REFUSED: " + m)
runs = ([(a.packets, "part_review.json", None)] if a.packets else []) + ([(a.joins, "join_review.json", H / "r1/joins/packets")] if a.joins else []); files, seen = {}, []
for rng, name, pk in runs:
    lo, hi = map(int, rng.split("-")); names = [k + "%02d.json" % n for n in range(lo, hi + 1) for k in "SR"]; seen += names
    tool = "assemble_review.py" if a.lane[0] == "S" else "assemble_review.v2.py"
    with tempfile.TemporaryDirectory() as t:
        for n in names: shutil.copy2(out / n, t)
        p = subprocess.run([sys.executable, "-B", str(H / tool), "--out", t, "--reviewer-model", a.model, "--packets-range", rng] + (["--packets", str(pk)] if pk else []), capture_output=True, text=True, encoding="utf-8")
        if p.returncode: die("the assembler refuses: " + (p.stderr or p.stdout)[-400:])
        if (Path(t) / name).read_bytes() != (out / name).read_bytes(): die("%s is not what the assembler gives on these files" % name)
    for n in names + [name]: files[n] = (out / n).read_bytes()
when = {n: (out / n).stat().st_mtime for n in seen}; lastS, firstR = max(when[n] for n in seen if n[0] == "S"), min(when[n] for n in seen if n[0] == "R")
if lastS >= firstR: die("an S file is newer than the first R file")
files["final_message.json"] = Path(a.final).read_bytes(); json.loads(files["final_message.json"])
for p in sorted((out / "work").iterdir()) if (out / "work").is_dir() else []:
    if p.is_file() and p.suffix in (".py", ".json", ".md", ".txt") and p.stat().st_size < 60000: files["work/" + p.name] = p.read_bytes()
D = BK / "decision_trail/readers" / ("RF" if a.lane[0] == "F" else "RS") / a.lane; man = []
for n, b in files.items():
    c = b.replace(b"\r\n", b"\n"); (D / n).parent.mkdir(parents=True, exist_ok=True)
    with open(D / n, "xb") as fh: fh.write(c)
    man.append({"file": n, "sha256": sha(c), "source_sha256": sha(b), "bytes": len(c)})
with open(D / "MANIFEST.v1.json", "xb") as fh: fh.write((json.dumps({"lane": a.lane, "model_ordered": a.model, "minutes_between_last_S_and_first_R": round((firstR - lastS) / 60, 1), "files": man}, indent=1) + "\n").encode())
rep = {"lane": a.lane, "filed": len(man), "minutes_last_S_to_first_R": round((firstR - lastS) / 60, 1)}
for _, name, _ in runs:
    j = json.loads(files[name]); s = j["own_seams"]; rep[name] = {**j["counts"], "own": {k: s[k] for k in ("row_seams", "marked", "agree", "row_seams_not_marked", "marked_not_row_seams")}, "unsure": len(s["unsure"]), "checked_entries": sum(r["claims_checked"] for r in j["rows"]), "very_close_rows": [r["decision_id"][-3:] + " " + r["span"].replace("Luke.", "") for r in j["rows"] if r["closeness"] == "very close"]}
print(json.dumps(rep, ensure_ascii=False))
