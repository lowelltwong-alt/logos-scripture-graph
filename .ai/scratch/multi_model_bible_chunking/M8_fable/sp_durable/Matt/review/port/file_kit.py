"""File the reader kit, its packets and its port scripts under SP/Matt/review through put.py, create-only. usage: file_kit.py [--go]"""
import subprocess, sys
from pathlib import Path
K = Path(__file__).resolve().parent; P0 = K.parents[1] / "matt_p0"
kit = ["mk_reader_packets.py", "mk_join_packets.py", "mk_reader_words.py", "word_lookup.py", "check_extract.py", "assemble_review.py", "build_reader_launch.py",
       "BRIEF_READER.template.md", "fake_reader.py", "fake_join_reader.py", "append_review_row.py", "land_reader.py"]
port = ["port_names.py", "port_names.report.json", "edit_kit.py", "edit_kit2.py", "edit_kit3.py", "edit_kit4.py", "edit_kit5.py", "edit_template.py", "edit_template2.py", "edit_template3.py", "rehearse.sh", "chkrev.py", "file_kit.py"]
jobs = [(K / n, "review/" + n) for n in kit] + [(K / n, "review/port/" + n) for n in port] + [(f, "review/r1/" + f.relative_to(K / "stage/r1").as_posix()) for f in sorted((K / "stage/r1").rglob("*")) if f.is_file()]
for f, d in jobs:
    b = f.read_bytes()
    if b"\r" in b: sys.exit("REFUSED: CR bytes in %s" % f)
print(len(jobs), "files", sum(f.stat().st_size for f, _ in jobs), "bytes")
if "--go" in sys.argv:
    r = subprocess.run([sys.executable, "-X", "utf8", "-B", "put.py"] + ["%s=%s=NEW" % (f.as_posix(), d) for f, d in jobs], cwd=P0, capture_output=True, text=True, encoding="utf-8")
    print("rc", r.returncode, r.stdout[-400:], r.stderr[-600:])
