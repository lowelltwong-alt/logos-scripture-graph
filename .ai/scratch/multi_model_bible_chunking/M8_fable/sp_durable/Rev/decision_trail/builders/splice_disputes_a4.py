"""Add new disputes entries to the installed record in row order; every installed entry stays byte-equal as JSON; the header must agree.
usage: splice.py INSTALLED PART ROWS OUT"""
import hashlib, json, sys
I = json.load(open(sys.argv[1], encoding="utf-8")); P = json.load(open(sys.argv[2], encoding="utf-8"))
order = [json.loads(l)["decision_id"] for l in open(sys.argv[3], encoding="utf-8") if l.strip()]
for k in I:
    if k != "entries": assert I[k] == P[k], ("header differs", k)
have = {e["decision_id"] for e in I["entries"]}; ids = {x for e in I["entries"] for x in e["decision_id"].split()}; new = P["entries"]; assert not ids & {e["decision_id"] for e in new}, "already present"
E = sorted(I["entries"] + new, key=lambda e: order.index(e["decision_id"].split()[0]))
assert [e for e in E if e["decision_id"] in have] == I["entries"], "installed order would change"
out = dict(I); out["entries"] = E
b = (json.dumps(out, ensure_ascii=False, indent=1)).encode("utf-8")
src = open(sys.argv[1], "rb").read(); assert (json.dumps(I, ensure_ascii=False, indent=1)).encode("utf-8") == src, "installed record is not in this serialisation"
open(sys.argv[4], "wb").write(b); print("entries", len(I["entries"]), "->", len(E), "| new at", [order.index(e["decision_id"].split()[0]) for e in new], "|", hashlib.sha256(src).hexdigest()[:12], "->", hashlib.sha256(b).hexdigest()[:12])
