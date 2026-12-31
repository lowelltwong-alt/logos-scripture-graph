"""Packet_v7 for readers K30 and K32: passage M8-Acts-152 moves from part 35 to part 33 as well, so that no share comes near the size where a reader is compacted (2026-12-29). Makes the
move check for any parts and the landing tool that reads packet_v7. Every replacement must match the stated number of times. Create-only.   usage (from SP): port_v8.py OUT"""
import hashlib, sys
from pathlib import Path
out = Path(sys.argv[1]); out.mkdir(parents=True, exist_ok=True); TL = Path("Acts/fix_pass/tools"); h = lambda s: hashlib.sha256((TL / s).read_bytes()).hexdigest()  # noqa: E731
def port(src, dst, reps):
    b = (TL / src).read_bytes(); t = b.decode("utf-8"); assert b"\r" not in b
    for old, new, n in reps:
        assert t.count(old) == n, (src, t.count(old), old[:90]); t = t.replace(old, new)
    p = out / dst; assert not p.exists(), dst; p.write_bytes(t.encode("utf-8")); print(dst, hashlib.sha256(t.encode("utf-8")).hexdigest()[:12])
S1, S2 = "move_check.py", "land_record_v5.py"
port(S1, "move_check_v2.py", [
    ('"""Is packet_v6 only a move? Every passage\'s block in parts 27 and 35 must be', '# v2 (any parts, each with the packet it was in before), made by port_v8.py from move_check.py sha256 %s\n"""Is a new packet only a move? Every passage\'s block in the named parts must be' % h(S1), 1),
    ("usage: OLD NEW", "usage: NEW PART=OLD_PACKET [PART=OLD_PACKET ...]", 1),
    ("def blocks(d):", 'NEW = sys.argv[1]; OLD = dict(a.split("=", 1) for a in sys.argv[2:]); PARTS = list(OLD)\ndef blocks(of):', 1),
    ('for n in ("27", "35"):', "for n in PARTS:", 1), ('Path(d, "Q%s_%s.md"', 'Path(of(n), "Q%s_%s.md"', 1),
    ("blocks(sys.argv[1]), blocks(sys.argv[2])", "blocks(OLD.get), blocks(lambda n: NEW)", 1),
    ('for k in (("27", "reasons"), ("35", "reasons"))', 'for k in [(p, "reasons") for p in PARTS]', 1)])
port(S2, "land_record_v6.py", [
    ("# v5: packet_v6 for readers", "# v6: packet_v7 for readers K30 and K32 (passage M8-Acts-152 moved from part 35 to part 33); K24 and K33 stay on packet_v6. Made by port_v8.py from land_record_v5.py sha256 %s\n# v5: packet_v6 for readers" % h(S2), 1),
    ('else "packet_v6" if K in ("K24", "K32", "K33")', 'else "packet_v7" if K in ("K30", "K32") else "packet_v6" if K in ("K24", "K33")', 1)])
