import sys, time
from pathlib import Path
td = Path(sys.argv[1])
for a in sys.argv[2:]:
    f = [p for p in td.iterdir() if a in p.name and p.suffix == ".jsonl"]
    for p in f:
        st = p.stat(); print(a[:8], "size_kb", st.st_size // 1024, "last write", int(time.time() - st.st_mtime), "s ago")
    if not f: print(a[:8], "no transcript file")
print(time.strftime("%H:%M:%SZ", time.gmtime()))
