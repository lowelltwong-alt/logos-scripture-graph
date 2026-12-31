"""Add --move to the packet builder: a passage goes to another part, so that part 27 (its records are nearly three times the usual size) fits one reader (2026-12-29). The landing tool
reads packet_v6 for the three readers it serves. Nothing else changes. Every replacement must match the stated number of times. Create-only.   usage (from SP): port_v7.py OUT"""
import hashlib, sys
from pathlib import Path
out = Path(sys.argv[1]); out.mkdir(parents=True, exist_ok=True); TL = Path("Acts/fix_pass/tools"); h = lambda s: hashlib.sha256((TL / s).read_bytes()).hexdigest()  # noqa: E731
def port(src, dst, reps):
    b = (TL / src).read_bytes(); t = b.decode("utf-8"); assert b"\r" not in b
    for old, new, n in reps:
        assert t.count(old) == n, (src, t.count(old), old[:90]); t = t.replace(old, new)
    p = out / dst; assert not p.exists(), dst; p.write_bytes(t.encode("utf-8")); print(dst, hashlib.sha256(t.encode("utf-8")).hexdigest()[:12])
S1, S2 = "mk_record_packet_acts_v4.py", "land_record_v4.py"
C = '+ [[k] for k in a.own_part]; idx = {r["decision_id"]: i for i, r in enumerate(R)}'
port(S1, "mk_record_packet_acts_v5.py", [
    ("# v4 (shares given by hand", "# v5 (--move ID=PART puts a passage in another part, in row order; no part is renumbered), made by port_v7.py from mk_record_packet_acts_v4.py sha256 %s\n# v4 (shares given by hand" % h(S1), 1),
    ('ap.add_argument("--shares", default="");', 'ap.add_argument("--shares", default=""); ap.add_argument("--move", action="append", default=[]);', 1),
    (C, C + '\nfor mv in a.move:     # the passage leaves its part and joins the other one, in row order\n    k, n = mv.split("="); n = int(n); was = [c for c in CH if k in c]; assert len(was) == 1 and len(was[0]) > 1 and 1 <= n <= len(CH) and k not in CH[n - 1], mv\n    was[0].remove(k); CH[n - 1].append(k); CH[n - 1].sort(key=idx.get)', 1)])
port(S2, "land_record_v5.py", [
    ("# v4: packet_v5", "# v5: packet_v6 for readers K24, K32 and K33 (passage M8-Acts-121 moved from part 27 to part 35). Made by port_v7.py from land_record_v4.py sha256 %s\n# v4: packet_v5" % h(S2), 1),
    ('else "packet_v5" if int(K[1:]) >= 17', 'else "packet_v6" if K in ("K24", "K32", "K33") else "packet_v5" if int(K[1:]) >= 17', 1)])
