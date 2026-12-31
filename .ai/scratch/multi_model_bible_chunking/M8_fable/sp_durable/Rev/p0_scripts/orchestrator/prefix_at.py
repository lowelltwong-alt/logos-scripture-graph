import hashlib, sys
b = open(sys.argv[1], "rb").read(); i = b.find(("\n## %s " % sys.argv[2]).encode())
print("before %s:" % sys.argv[2], hashlib.sha256(b[:i]).hexdigest()[:12], "CR", b.count(b"\r"))
