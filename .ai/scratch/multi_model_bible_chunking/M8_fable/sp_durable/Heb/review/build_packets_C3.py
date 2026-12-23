"""Packets for Hebrews' confirm reader C3 (asked for by the coordinating session, 2026-12-21): per group of up to five rows, GNN_text.md holds the verses alone (RP, SBLGNT and WEB, each as running text, with the whole
passage before and the whole passage after), and GNN_rows.md holds the same rows whole, every field, and each change made in them as before and after text. Lines are wrapped so that no tool cuts one.
Rows: every row that differs between the first and the final rows, the row on each side of it, and rows 002 and 004.
Refused unless every string of every packed row and every verse of the three texts can be found again in the packets (the same pieces the coverage check looks for).
usage: build_packets_C3.py HEB_FOLDER FIRST_ROWS FINAL_ROWS CHANGES1 CHANGES2 COVERAGE_TOOL OUT_FOLDER CHANGES_OUT"""
import hashlib, importlib.util, json, sys, textwrap
from pathlib import Path
H, R1, R3, C1, C2, TOOL, OUT, CO = (Path(x) for x in sys.argv[1:9]); sha = lambda b: hashlib.sha256(b).hexdigest(); J = lambda p: json.loads(p.read_text(encoding="utf-8"))
sp = importlib.util.spec_from_file_location("cov", TOOL); M = importlib.util.module_from_spec(sp); sp.loader.exec_module(M)
L = lambda p: [json.loads(l) for l in p.read_text(encoding="utf-8").split("\n") if l]
a, b = L(R1), L(R3); assert [r["decision_id"] for r in a] == [r["decision_id"] for r in b] and [r["span"] for r in a] == [r["span"] for r in b] and len(b) == 63
changed = [i for i in range(63) if a[i] != b[i]]; need = sorted({j for i in changed for j in (i - 1, i, i + 1) if 0 <= j < 63} | {1, 3})
val = lambda r, f: r[f] if isinstance(r[f], str) else json.dumps(r[f], ensure_ascii=False)
D = {r["decision_id"]: r for r in b}; A = {r["decision_id"]: r for r in a}; c1, c2 = J(C1)["changes"], J(C2)["changes"]; net = [dict(x) for x in c1]
for y in c2:  # a later change inside the new text of an earlier one is folded into it, so the reader sees each place once: as it was and as it now stands
    hit = [x for x in net if x["decision_id"] == y["decision_id"] and x["field"] == y["field"] and y["before"] in x["after"]]
    over = [x for x in net if x["decision_id"] == y["decision_id"] and x["field"] == y["field"] and x["after"] in y["before"] and x not in hit]
    if hit: assert len(hit) == 1; hit[0]["after"] = hit[0]["after"].replace(y["before"], y["after"], 1)
    elif over:  # the later change covers earlier ones whole
        t = y["before"]
        for x in over: assert t.count(x["after"]) == 1; t = t.replace(x["after"], x["before"])
        net = [x for x in net if x not in over] + [dict(y, before=t, change=over[0]["change"])]
    else: net.append(dict(y))
lit = lambda t, v: t in v or json.dumps(t, ensure_ascii=False)[1:-1] in v
for x in net: assert lit(x["before"], val(A[x["decision_id"]], x["field"])) and lit(x["after"], val(D[x["decision_id"]], x["field"])), (x["change"], x["decision_id"], x["field"])
for i in changed:  # nothing may have changed outside the list
    d = b[i]["decision_id"]; fs = {f for f in b[i] if b[i][f] != a[i].get(f)}; assert fs == {x["field"] for x in net if x["decision_id"] == d}, (d, fs)
    for f in fs:
        v = val(a[i], f)
        for x in net:
            if (x["decision_id"], x["field"]) == (d, f):
                p, q = (x["before"], x["after"]) if x["before"] in v else (json.dumps(x["before"], ensure_ascii=False)[1:-1], json.dumps(x["after"], ensure_ascii=False)[1:-1]); assert v.count(p) == 1, (d, f, v.count(p)); v = v.replace(p, q)
        assert v == val(b[i], f), ("the listed changes do not make the final text", d, f)
order = {r["decision_id"]: i for i, r in enumerate(b)}; net.sort(key=lambda x: (order[x["decision_id"]], x["change"])); net = [{"change": n, "decision_id": x["decision_id"], "span": D[x["decision_id"]]["span"], "field": x["field"], "before": x["before"], "after": x["after"]} for n, x in enumerate(net, 1)]
runs = []
for i in need:
    if runs and runs[-1][-1] == i - 1: runs[-1].append(i)
    else: runs.append([i])
groups = []
for r in runs:
    k = -(-len(r) // 5); q, m = divmod(len(r), k); p = 0
    for j in range(k): n = q + (j < m); groups.append(r[p:p + n]); p += n
V = {}; 
for u, ed, t in M.verses(H): V.setdefault((u, ed), []).append(t)
allv = [u for u, ed in V if ed == "RP Greek"]; rank = {u: n for n, u in enumerate(allv)}; assert len(allv) == 303
raw = {ed: {l.split("\t")[0]: l.split("\t", 1)[1].strip() for l in (H / f).read_text(encoding="utf-8").split("\n") if l.startswith("Heb.")} for ed, f in (("RP Greek", "Heb_rp.txt"), ("SBLGNT Greek", "Heb_sbl.txt"))}
wrap = lambda t, first="", rest="": textwrap.fill(t, 180, initial_indent=first, subsequent_indent=rest, break_long_words=False, break_on_hyphens=False)
def span(s): e = s.split("-"); return allv[rank[e[0]]:rank[e[-1]] + 1]
def passage(i, head):
    vs = span(b[i]["span"]); o = ["", "=" * 100, "%s %s" % (head, b[i]["span"]), "=" * 100]
    for ed, nm in (("RP Greek", "RP (Byzantine), the primary witness"), ("SBLGNT Greek", "SBLGNT, the secondary witness"), ("WEB English", "WEB, English")):
        o += ["", "-- " + nm]
        for u in vs:
            t = raw[ed].get(u) if ed in raw else " ".join(V.get((u, ed), [])); o.append(wrap(t if t else "(no text under this verse number in this edition)", u[4:].replace(".", ":") + "  ", "      "))
    return o
OUT.mkdir(parents=True, exist_ok=True); files = {}
for g, G in enumerate(groups, 1):
    o = ["# Group %02d, the text: %s" % (g, ", ".join("%s (%s)" % (b[i]["decision_id"], b[i]["span"]) for i in G)), "", "The verses only. Judge where each passage opens and closes from this file, and save that, before you open the rows of this group."]
    if G[0]: o += passage(G[0] - 1, "BEFORE THE GROUP, for the first edge only:")
    for i in G: o += passage(i, "PASSAGE %s:" % b[i]["decision_id"])
    if G[-1] < 62: o += passage(G[-1] + 1, "AFTER THE GROUP, for the last edge only:")
    files["G%02d_text.md" % g] = "\n".join(o) + "\n"; o = ["# Group %02d, the rows whole: every field as it now stands, and the changes made in it" % g]
    for i in G:
        r = b[i]; o += ["", "=" * 100, "ROW %s  %s" % (r["decision_id"], r["span"]), "=" * 100]
        for k, v in r.items():
            if isinstance(v, list): o += ["", "[%s] a list of %d" % (k, len(v))] + [wrap(x if isinstance(x, str) else json.dumps(x, ensure_ascii=False), "  - ", "    ") for x in v]
            else: o += ["", "[%s]" % k, wrap(v if isinstance(v, str) else json.dumps(v, ensure_ascii=False), "  ", "  ")]
        for x in net:
            if x["decision_id"] == r["decision_id"]: o += ["", "CHANGE %d in [%s]" % (x["change"], x["field"]), wrap(x["before"], "  before: ", "          "), wrap(x["after"], "  after:  ", "          ")]
    files["G%02d_rows.md" % g] = "\n".join(o) + "\n"
seen = M.norm("\n".join(files.values())); rows = [b[i] for i in need]; inrows = {u for i in need for u in span(b[i]["span"])}
for nm, it in (("rows", M.rowitems(rows)), ("verses", [x for x in M.verses(H) if x[0] in inrows]), ("changes", [("c%d" % x["change"], k, x[k]) for x in net for k in ("before", "after")])):
    T, un = M.measure(it, seen); print(nm, "pieces not found in the packets:", len(un), "of", T[("all",)][0], "chars"); assert not un, un[:3]
for n, t in files.items(): (OUT / n).write_bytes(t.encode("utf-8"))
row_need = [{"decision_id": b[i]["decision_id"], "span": b[i]["span"]} for i in need]
ch = {"schema": "m8_heb_changes_final.v1", "before_rows_sha256": sha(R1.read_bytes()), "after_rows_sha256": sha(R3.read_bytes()), "changed_rows": [b[i]["decision_id"] for i in changed], "rows_to_check": row_need, "groups": [[b[i]["decision_id"] for i in G] for G in groups], "changes": net}
CO.write_bytes((json.dumps(ch, ensure_ascii=False, indent=1) + "\n").encode("utf-8"))
man = {"schema": "m8_heb_confirm_packets.v1", "after_rows_sha256": ch["after_rows_sha256"], "files": [{"path": n, "sha256": sha(t.encode("utf-8")), "bytes": len(t.encode("utf-8")), "chars": len(t), "longest_line": max(map(len, t.split("\n")))} for n, t in files.items()]}
(OUT / "MANIFEST.v1.json").write_bytes((json.dumps(man, indent=1) + "\n").encode("utf-8")); print(len(need), "rows,", len(groups), "groups,", len(net), "changes;", "largest", max((f["chars"], f["path"]) for f in man["files"]), "| total chars", sum(f["chars"] for f in man["files"]), "| longest line", max(f["longest_line"] for f in man["files"]))
