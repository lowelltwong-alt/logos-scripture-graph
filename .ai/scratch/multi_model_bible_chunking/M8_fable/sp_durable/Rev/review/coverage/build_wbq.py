"""build_wbq.py: draft rows (accepted rows with the late corrections), the packets of WBQ1 and WBQ2 and their packets.json. Run after late_corr.py."""
import json, shutil, subprocess, sys
from pathlib import Path
H = Path(__file__).resolve().parent; S = H.parent; ACC = Path(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Rev\review\accepted")
b = b""; ch = []
for k in range(1, 11):
    late = S / ("close/late/W%d_after.jsonl" % k); src = late if late.is_file() else ACC / ("W%d_rows.jsonl" % k); b += src.read_bytes(); ch += [k] if late.is_file() else []
(H / "draft_book.jsonl").write_bytes(b); Qall = json.loads((H / "questions.json").read_text(encoding="utf-8"))
for name, ids in (("WBQ1", ("Q1", "Q2", "Q3", "Q4")), ("WBQ2", ("Q5", "Q6", "Q7", "Q8", "Q9", "Q10"))):
    O = H / name; shutil.rmtree(O, ignore_errors=True); O.mkdir(); q = [x for x in Qall if x["id"] in ids]; (H / "questions_run.json").write_text(json.dumps(q, ensure_ascii=False), encoding="utf-8")
    r = subprocess.run([sys.executable, "-B", "-X", "utf8", str(H / "mk_wbq.py"), str(H / "draft_book.jsonl"), str(O), str(H / "questions_run.json")], capture_output=True, text=True, encoding="utf-8"); print(name, r.stdout.split("\n")[0], r.stderr[-400:])
    pk = [{"file": f.name, "question": f.name.split("_")[0], "covers": "question %s, %s" % (f.name.split("_")[0], "the question and the rows" if "_1_rows" in f.name else "the statements"), "characters": len(f.read_text(encoding="utf-8"))} for f in sorted(O.glob("Q*.md"), key=lambda f: (int(f.name.split("_")[0][1:]), f.name))]
    for k in ch: shutil.copyfile(S / ("close/late/W%d_after.jsonl" % k), O / ("draft_W%d_rows.jsonl" % k))
    (O / "packets.json").write_text(json.dumps({"schema": "m8.packets.v1", "lane": name, "changed_parts": ch, "packets": pk}, ensure_ascii=False, indent=1) + "\n", encoding="utf-8", newline="\n"); print("  ", [(p["file"], p["characters"]) for p in pk])
