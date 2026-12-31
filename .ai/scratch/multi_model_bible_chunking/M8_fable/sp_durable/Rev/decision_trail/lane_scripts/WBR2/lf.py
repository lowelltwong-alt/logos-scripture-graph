import json
import sys

for p in sys.argv[1:]:
    with open(p, "rb") as f:
        b = f.read()
    n = b.count(b"\r")
    b = b.replace(b"\r\n", b"\n").replace(b"\r", b"\n")
    if b.startswith(b"\xef\xbb\xbf"):
        b = b[3:]
    d = json.loads(b.decode("utf-8"))
    with open(p, "wb") as f:
        f.write(b)
    k = [x for x in ("grades", "records", "findings") if x in d]
    print(p[-8:], "ok", "cr_removed", n, {x: len(d[x]) for x in k})
