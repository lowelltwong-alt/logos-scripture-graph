import hashlib, re, sys
from pathlib import Path
R = Path(sys.argv[1]); S = Path(sys.argv[2]); N = Path(sys.argv[3])
norm = lambda b: re.sub(r"\s+", " ", b.decode("utf-8-sig").replace("\r\n", "\n")).strip()
rv = {p.name: norm(p.read_bytes()) for p in (N / "launch_messages_rescued" / "Rev").glob("*.txt")}
saved = {}
for p in list((R / "review").glob("launch_message_*.txt")) + [p for p in R.rglob("*launch_message*") if p.is_file() and p.parent != R / "review"]: saved[norm(p.read_bytes())] = str(p.relative_to(R))
send = {norm(p.read_bytes()): p.name for p in S.glob("send_*.txt")}
a = [n for n, t in rv.items() if t in saved]; b = [n for n, t in rv.items() if t not in saved and t in send]; c = [n for n, t in rv.items() if t not in saved and t not in send]
print("rescued", len(rv), "| already saved in Rev:", len(a), "| only in scratch:", len(b), sorted(send[rv[n]] for n in b), "| neither:", len(c))
for n in c[:45]:
    t = rv[n]; m = re.search(r"BRIEF: \S+[\\/](\S+?) sha256 (\w{12})", t); print("  ", n[:12], len(t), (m.group(1) + " " + m.group(2)) if m else t[:110])
