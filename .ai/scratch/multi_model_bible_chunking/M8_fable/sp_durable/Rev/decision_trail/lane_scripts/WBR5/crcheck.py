import json
import sys

for p in sys.argv[1:]:
    b = open(p, "rb").read()
    cr = b.count(b"\r")
    if cr:
        b = b.replace(b"\r\n", b"\n").replace(b"\r", b"\n")
        open(p, "wb").write(b)
    d = json.loads(b.decode("utf-8"))
    n = len(d.get("grades", d.get("records", [])))
    print(p[-8:], "cr_removed", cr, "entries", n, "findings", len(d.get("findings", [])))
