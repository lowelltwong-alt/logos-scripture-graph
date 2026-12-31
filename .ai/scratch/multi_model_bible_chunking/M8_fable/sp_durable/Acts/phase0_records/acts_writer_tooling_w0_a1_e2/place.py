"""Copy the named OUT files, byte-exact, into OUT/mirror/M8/sp_durable/Acts/writer_lanes/ and print each digest.
Refuses CR bytes. Writes only under OUT (this file's directory)."""
import hashlib, os, sys
OUT = os.path.dirname(os.path.abspath(__file__))
DST = os.path.join(OUT, "mirror", "M8", "sp_durable", "Acts", "writer_lanes")
os.makedirs(DST, exist_ok=True)
os.makedirs(os.path.join(OUT, "tmp"), exist_ok=True)
for n in sys.argv[1:]:
    b = open(os.path.join(OUT, n), "rb").read()
    if b"\r" in b:
        raise SystemExit("REFUSED: CR bytes in %s" % n)
    open(os.path.join(DST, n), "wb").write(b)
    print(n, hashlib.sha256(b).hexdigest()[:16], len(b))
