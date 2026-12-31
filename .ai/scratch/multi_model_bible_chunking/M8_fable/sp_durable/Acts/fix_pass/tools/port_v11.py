"""Makes land_record_v7.py from v6: reader K33 is measured against packet_v8 (parts 36: M8-Acts-003 and M8-Acts-048). usage (from sp_durable): port_v11.py OUT.py   (create-only)"""
import hashlib, sys
from pathlib import Path
b = Path("Acts/fix_pass/tools/land_record_v6.py").read_bytes(); t = b.decode("utf-8")
old = '"packet_v7" if K in ("K30", "K32") else "packet_v6" if K in ("K24", "K33") else'; assert t.count(old) == 1
t = t.replace(old, '"packet_v8" if K == "K33" else "packet_v7" if K in ("K30", "K32") else "packet_v6" if K == "K24" else')
t = "# v7: packet_v8 for reader K33 (part 36 also holds M8-Acts-003, one more ordinary passage); K24 stays on packet_v6. Made by port_v11.py from land_record_v6.py sha256 %s\n" % hashlib.sha256(b).hexdigest() + t
compile(t, "v7", "exec"); Path(sys.argv[1]).open("x", encoding="utf-8", newline="\n").write(t); print("ok", hashlib.sha256(t.encode()).hexdigest()[:12])
