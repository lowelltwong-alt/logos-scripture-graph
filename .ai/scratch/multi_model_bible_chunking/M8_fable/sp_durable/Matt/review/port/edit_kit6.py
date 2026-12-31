"""Step 8 (after sitting S1 part-read its rows and did not say so): landing refuses a lane whose record shows a packet not read whole; the Fable briefs state the rule."""
from pathlib import Path
H = Path(__file__).resolve().parent
def edit(name, pairs):
    p = H / name; t = p.read_text(encoding="utf-8")
    for old, new in pairs:
        if t.count(old) != 1: raise SystemExit("REFUSED: %s: %d of: %s" % (name, t.count(old), old[:90]))
        t = t.replace(old, new)
    p.write_bytes(t.encode("utf-8")); print("edited", name)
edit("land_reader.py", [
    ("every S file is older than the first R file; the S files were not written after the rows could be read.\nusage: land_reader.py --lane S1 --out DIR --packets 1-4 [--joins 91-91] --model M --final FILE\"\"\"",
     "every S file is older than the first R file; and read_coverage.py, run on the harness record of the lane, finds every packet shown to it whole (99%).\n--also DIR=NAME files another folder of the lane's record (a first pass, a follow-up message) under NAME/.\nusage: land_reader.py --lane S1 --out DIR --packets 1-4 [--joins 91-91] --model M --final FILE --record RECORD.jsonl [--also DIR=NAME]\"\"\""),
    ('"--model", "--final"): ap.add_argument(n)\n', '"--model", "--final", "--record"): ap.add_argument(n)\nap.add_argument("--also", action="append", default=[])\n'),
    ('files["final_message.json"] = Path(a.final).read_bytes()',
     'if not a.record: die("no --record: how much of each packet the lane was shown must be measured")\n'
     'with tempfile.TemporaryDirectory() as t:\n'
     '    c = subprocess.run([sys.executable, "-B", str(H / "read_coverage.py"), a.record, "--sp", str(H), "--json", str(Path(t) / "c.json")] + (["--packets", a.packets] if a.packets else []) + (["--joins", a.joins] if a.joins else []), capture_output=True, text=True, encoding="utf-8")\n'
     '    if c.returncode: die("the record shows packets not read whole:\\n" + (c.stdout + c.stderr)[-1500:])\n'
     '    files["read_coverage.json"] = (Path(t) / "c.json").read_bytes()\n'
     'for x in a.also:\n'
     '    d, name = x.rsplit("=", 1)\n'
     '    for p in sorted(Path(d).iterdir()):\n'
     '        if p.is_file(): files[name + "/" + p.name] = p.read_bytes()\n'
     'files["final_message.json"] = Path(a.final).read_bytes()')])
edit("BRIEF_READER.template.md", [
    ("Read it in as many parts as you need, by line number, and skip none of it.",
     "Read it in as many parts as you need, by line number, and skip none of it: open the packet file\nitself with the Read tool, and never judge a row from a filtered or shortened copy. How much of each packet your tools showed you is measured\nfrom the record afterwards, and a sitting that did not see every line of its packets is sent back."),
    ("Test the statement the boundary leans on most.", "Test the statement the boundary leans on most, and write in `claim` what the row says and what you found, in your own words, never a stock phrase\n  added by script."),
    ('"seams_marked_before_rows": "yes | no, with the packets where you did not",', '"seams_marked_before_rows": "yes | no, with the packets where you did not",\n "rows_files_read_whole": "yes | no, with the packets where you did not",')])
