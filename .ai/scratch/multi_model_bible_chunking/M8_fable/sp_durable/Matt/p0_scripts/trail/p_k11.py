"""P15: in the escalation, a blind reader's question filed at a verse outside the passage says where it was filed ("Sonnet asked (filed at 1:17, just before this passage): ..."). The asks list itself is unchanged (line 97 matches it).
usage: p_k11.py GEN_IN GEN_OUT (create-only)"""
import sys
t = open(sys.argv[1], encoding="utf-8").read()
def rep(old, new):
    global t; assert t.count(old) == 1, (t.count(old), old[:60]); t = t.replace(old, new)
a = '    i0 = seq.index(d); NB = '
rep(a, '''    def _wh(v):
        z = re.findall(r"\\d+:\\d+", v)
        if not z or any(k(a0) <= k(y) <= k(b0) for y in z): return None
        return "just before this passage" if z[-1] == prev(a0) else "just after this passage" if z[0] == nxt[d] else "before this passage" if k(z[-1]) < k(a0) else "after this passage"
    where = {"%s asked: %s" % (NAME[w].split(",")[0], t): "%s asked (filed at %s, %s): %s" % (NAME[w].split(",")[0], v, _wh(v), t) for w, v, t in RQ if _wh(v)}
''' + a)
rep('if asks or own: ES.append("Sent on to the end review. " + " ".join(asks + own))', 'if asks or own: ES.append("Sent on to the end review. " + " ".join([where.get(q, q) for q in asks] + own))')
open(sys.argv[2], "x", encoding="utf-8", newline="\n").write(t); print("ok")
