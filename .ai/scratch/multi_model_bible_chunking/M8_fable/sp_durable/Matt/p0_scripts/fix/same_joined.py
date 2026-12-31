"""The joined b1-b7 list's first items equal the joined b1-b6 list's items (and logs), byte for byte as JSON. usage: same137.py B16_LIST B16_LOG B17_LIST B17_LOG"""
import json, sys
a, al, b, bl = (json.load(open(p, encoding="utf-8")) for p in sys.argv[1:5]); n = len(a["items"])
print("b1-b6", n, "| b1-b7", len(b["items"]), "| first items equal", a["items"] == b["items"][:n], "| logs equal", al["items"] == bl["items"][:n], "| rows_sha", a["rows_sha256"] == b["rows_sha256"], "| new from", sorted({x["from"] for x in b["items"][n:]})[:3])
