"""grepf.py REGEX FILE [FILE...]: print 'name:line: text[:W]' for matching lines of exact files. Read-only."""
import re, sys, os
sys.stdout.reconfigure(encoding="utf-8")
W = int(os.environ.get("GW", "230"))
rx = re.compile(sys.argv[1])
for p in sys.argv[2:]:
    n = 0
    for i, s in enumerate(open(p, "rb").read().decode("utf-8").split("\n"), 1):
        if rx.search(s):
            n += 1
            if n <= int(os.environ.get("GN", "40")):
                print("%s:%d: %s" % (os.path.basename(p), i, s.strip()[:W]))
    print("== %s: %d hits" % (os.path.basename(p), n))
