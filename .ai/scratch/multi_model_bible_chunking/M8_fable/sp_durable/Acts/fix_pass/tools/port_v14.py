"""port_v14: land_record_v8.py from land_record_v7.py (reader K34 runs on packet_v9) and land_prose_acts.py (new, for the prose readers V1 and V2). usage (from SP): port_v14.py OUTDIR"""
import hashlib, sys
from pathlib import Path
O = Path(sys.argv[1]); s = Path("Acts/fix_pass/tools/land_record_v7.py").read_bytes(); assert b"\r" not in s
a = b'"packet_v8" if K == "K33"'; assert s.count(a) == 1
n = ("# v8: packet_v9 for reader K34 (part 36: M8-Acts-109 and M8-Acts-114). Made by port_v14.py from land_record_v7.py sha256 %s\n" % hashlib.sha256(s).hexdigest()).encode() + s.replace(a, b'"packet_v9" if K == "K34" else ' + a)
(O / "land_record_v8.py").write_bytes(n); print("land_record_v8.py", hashlib.sha256(n).hexdigest()[:12])
