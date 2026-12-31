"""Check quotations against the WEB text of Acts, byte for byte, and with curly apostrophes and quotes made straight (reported apart).
usage (from sp_durable): web_quotes.py QUOTE_HOME.json WEB.txt   (checks every not_in_view_or_items quote); prints one line per quote"""
import hashlib, json, sys
sys.stdout.reconfigure(encoding="utf-8")
qh, wp = sys.argv[1:3]
b = open(wp, "rb").read(); W = b.decode("utf-8"); st = lambda t: t.replace("’", "'").replace("‘", "'").replace("“", '"').replace("”", '"')  # noqa: E731
print("web", wp, hashlib.sha256(b).hexdigest()[:12], "CR", b.count(b"\r"))
for x in json.load(open(qh, encoding="utf-8"))["not_in_view_or_items"]:
    q = x["quote"]; exact = q in W; loose = st(q) in st(W)
    i = (W if exact else st(W)).find(q if exact else st(q)); ctx = W[max(0, i - 40): i + len(q) + 10].replace("\n", " | ") if i >= 0 else ""
    print(f"{x['entry']} {x['field']} exact={exact} straightened={loose} | {q} | ctx: {ctx}")
