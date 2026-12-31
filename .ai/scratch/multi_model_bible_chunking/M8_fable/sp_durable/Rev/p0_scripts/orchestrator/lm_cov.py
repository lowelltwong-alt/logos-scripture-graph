import json, re, sys
from pathlib import Path
R = Path(sys.argv[1]); S = Path(sys.argv[2]); N = Path(sys.argv[3])
in_rev = sorted(p.name for p in (R / "review").glob("launch_message_*.txt")); others = sorted(str(p.relative_to(R)) for p in R.rglob("*launch_message*") if p.parent != R / "review")
send = sorted(p.name[5:-4] for p in S.glob("send_*.txt"))
have = {n[len("launch_message_"):-4] for n in in_rev}
print("Rev/review/launch_message_*.txt", len(in_rev), "| elsewhere under Rev", len(others), others[:4])
print("scratch send_*.txt", len(send), "| not in Rev/review:", [x for x in send if x not in have][:40])
diff = [x for x in send if x in have and (S / ("send_%s.txt" % x)).read_bytes() != (R / "review" / ("launch_message_%s.txt" % x)).read_bytes()]
print("same name, different bytes:", diff)
d = [p for p in N.rglob("*") if p.is_dir() and "launch_messages_rescued" in p.name]
for q in d:
    f = [p for p in q.rglob("*") if p.is_file()]; rv = [p for p in f if re.search(r"rev", str(p.relative_to(q)), re.I)]
    print("rescued folder:", len(f), "files,", len(rv), "Revelation;", [str(p.relative_to(q)) for p in rv][:6])
    H = {}; import hashlib
    for p in (R / "review").glob("launch_message_*.txt"): H[hashlib.sha256(p.read_bytes().replace(b"\r\n", b"\n").strip()).hexdigest()] = p.name
    miss = [p.name for p in rv if hashlib.sha256(p.read_bytes().replace(b"\r\n", b"\n").strip()).hexdigest() not in H]
    print("  Revelation files whose text is not already in Rev/review:", len(miss), miss[:12])
