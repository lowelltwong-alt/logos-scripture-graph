"""Print the --pair arguments (one per line) that install packet v2: the five todo files and every file they name, from PACKET into
review/record_check/packet_v2; each file's digest is checked against its todo. usage (from SP): pk2_args.py PACKET K4 K5 ..."""
import hashlib, json, sys
from pathlib import Path
pk, ks = Path(sys.argv[1]), sys.argv[2:]; want = {}
for k in ks:
    t = json.loads((pk / ("todo_%s.json" % k)).read_text(encoding="utf-8")); want["todo_%s.json" % k] = None
    for f, h in t["files"].items():
        assert hashlib.sha256((pk / f).read_bytes()).hexdigest() == h, f; want[f] = h
for f in sorted(want): print("--pair\n%s=review/record_check/packet_v2/%s" % ((pk / f).as_posix(), f))
