"""An LF copy of a file a reader wrote with CRLF: CRLF -> LF only, nothing else changed; prints both digests (the reader's CRLF one and the LF one). usage: lf_copy.py SRC DST (create-only)"""
import hashlib, sys
b = open(sys.argv[1], "rb").read(); n = b.replace(b"\r\n", b"\n"); assert b"\r" not in n, "a lone CR is left"
open(sys.argv[2], "xb").write(n); print("crlf", hashlib.sha256(b).hexdigest()[:12], "lf", hashlib.sha256(n).hexdigest()[:12], "lines", n.count(b"\n"))
