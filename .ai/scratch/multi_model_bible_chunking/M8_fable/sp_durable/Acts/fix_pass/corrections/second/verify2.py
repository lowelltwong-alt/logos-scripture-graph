"""An independent check of the second round: compares the two versions leaf by leaf with word-level diffs, without using the apply script's edit list to rebuild anything.
Every word taken out must stand in a finding's old text for that passage, every word put in must stand in a finding's new text, except the joins (punctuation and one letter's case),
the fixed line about who wrote the reason, and the listed_because line. Then writes the reading packet: old and new text of each changed field.
usage: verify2.py OLD.json NEW.json FINDINGS.json ANSWERS.json PACKET.txt [WORDING_CHECK.json]   (the last one's faults count as findings)"""
import collections, difflib, json, re, sys
o, n, F, A = (json.load(open(p, encoding="utf-8")) for p in sys.argv[1:5]); O, N = ({e["decision_id"]: e for e in d["entries"]} for d in (o, n))
F = F + [{"decision_id": x["decision_id"], "fixes": [x]} for x in (json.load(open(sys.argv[6], encoding="utf-8"))["faults"] if len(sys.argv) > 6 else [])]
assert list(O) == list(N) and {k: v for k, v in o.items() if k != "entries"} == {k: v for k, v in n.items() if k != "entries"}
def leafs(x, p=()):
    if not isinstance(x, (dict, list)): return {p: x}
    r = {}
    for k, v in (x.items() if isinstance(x, dict) else enumerate(x)): r.update(leafs(v, p + (k,)))
    return r
W = lambda s: re.findall(r"\w+(?:['’]\w+)?|[^\w\s]", s)  # noqa: E731
bad, cnt, pk, same = [], collections.Counter(), [], 0
for u in O:
    if O[u] == N[u]: same += 1; continue
    a, b = leafs(O[u]), leafs(N[u]); fs = [x for x in F if x["decision_id"] == u]
    ot, nt = (collections.Counter(w.lower() for x in fs for f in x["fixes"] for w in W(f[k])) for k in ("old", "new"))
    if set(a) - set(b): bad.append((u, "a field is gone", set(a) - set(b)))
    for p in b:
        if a.get(p) == b[p]: continue
        f = "/".join(map(str, p)); cnt[re.sub(r"\d+", "#", f)] += 1
        if p[0] == "listed_because":
            if p in a or b[p] != "A question about it was sent on to the end review" or not N[u].get("end_review_items"): bad.append((u, f, b[p]))
            pk.append((u, f, "", b[p])); continue
        if p == ("ruling", "reason_written_by"):
            if not b[p].startswith(a[p] + "; then "): bad.append((u, f, b[p]))
            pk.append((u, f, a[p], b[p])); continue
        x, y = W(a[p]), W(b[p]); out, inn = collections.Counter(), collections.Counter()
        for op, i, j, k, l in difflib.SequenceMatcher(None, x, y, autojunk=False).get_opcodes():
            if op != "equal": out.update(w.lower() for w in x[i:j]); inn.update(w.lower() for w in y[k:l])
        net_o, net_i = out - inn, inn - out
        ro = {w: c for w, c in net_o.items() if c > ot[w] and w not in ".;"}; ri = {w: c for w, c in net_i.items() if c > nt[w] and w not in ".;"}
        if ro or ri: bad.append((u, f, "out", ro, "in", ri))
        if re.search(r"  |\s[.,;]|\.\.|;;|[a-z]\.[A-Z]|\. [a-z]|; [.;]", b[p]) and not re.search(r"  |\s[.,;]|\.\.|;;|[a-z]\.[A-Z]|\. [a-z]|; [.;]", a[p]): bad.append((u, f, "spacing or case", re.search(r".{20}(?:  |\s[.,;]|\.\.|;;|[a-z]\.[A-Z]|\. [a-z]|; [.;]).{20}", b[p])))
        if b[p].count("“") != b[p].count("”"): bad.append((u, f, "quotation marks"))
        pk.append((u, f, a[p], b[p]))
print("entries untouched", same, "changed", len(O) - same, "fields changed", sum(cnt.values()), dict(cnt)); print("faults", len(bad)); [print("  ", *b) for b in bad]
t = "\n".join("=== %d. %s | %s\nOLD: %s\nNEW: %s\n" % (i, u[8:], f, x or "(nothing)", y) for i, (u, f, x, y) in enumerate(pk, 1) if f != "ruling/reason_written_by" and p[0] != "x")
open(sys.argv[5], "w", encoding="utf-8", newline="\n").write(t); print("packet", len(t), "characters", t.count("=== "), "fields")
