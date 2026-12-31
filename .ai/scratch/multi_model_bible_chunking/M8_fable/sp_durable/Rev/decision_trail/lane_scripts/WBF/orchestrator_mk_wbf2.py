"""mk_wbf.py: packets for the one blind confirmation of the late changes to the reviewed book (OW-40). Every new or changed statement with its row's Greek, marks and neighbours; no reason, no letter, no ruling. Label-only changes go as one list for the reader's own script."""
import collections, contextlib, hashlib, io, json, re, sys
from pathlib import Path
S = Path(__file__).resolve().parent.parent; sys.path.insert(0, str(S / "close")); O = S / "wb/WBF"; SP = Path(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable")
from split_table_v2 import A, B
from prove_part2 import sent
J = S / "inst/t3/Rev/close"; N = [json.loads(l) for l in (J / "reviewed_book_joined.v1.jsonl").read_text(encoding="utf-8").splitlines()]; R = {r["decision_id"]: r for r in N}
G = collections.OrderedDict(l.split("\t", 1) for l in (SP / "Rev/Rev_rp.txt").read_text(encoding="utf-8").splitlines() if l.startswith("Rev.")); V = list(G); M = json.loads((SP / "Rev/pmarks_Rev.json").read_text(encoding="utf-8")); st, mid = set(M["rp_paragraph_starts"]), M["rp_paragraph_midverse"]; web = set(M["web_paragraph_starts"])
by = collections.OrderedDict((r["decision_id"], []) for r in N); n = 0; ids = {}
for x in B: by[x["row_id"]].append(x)
blk = []
for rid, L in by.items():
    if not L: continue
    r = R[rid]; a, b = r["span"].split("-"); i, j = V.index(a), V.index(b); sp = lambda v: v[4:].replace(".", ":")
    t = ["## %s to %s (%s), unit type %s, confidence %s" % (sp(a), sp(b), rid, r["unit_type"], r["confidence"]), "", "Greek (Rev_rp.txt), with the verse before and after:"]
    for k in range(max(0, i - 1), min(len(V), j + 2)): v = V[k]; t.append("- %s%s%s %s" % (sp(v), " [RP pilcrow at its start]" if v in st else "", " [RP pilcrow inside]" if v in mid else "", G[v]))
    t.append("")
    for x in L:
        n += 1; c = "C%02d" % n; ids[c] = {"row_id": rid, "verses": x["verses"], "field": x["field"]}; F = r[x["field"]]; P = sent(F); new = [s for z in x["new"] for s in sent(z)]; at = [k for k, s in enumerate(P) if s in new]
        t += ["### %s, field %s" % (c, x["field"]), "- OLD: " + (" ".join(x["old"]) or "(no such sentence)"), "- NEW: " + (" ".join(x["new"]) or "(the sentence is taken out)")]
        if at and isinstance(F, str): t += ["- Sentence before: " + (P[at[0] - 1] if at[0] else "(none)"), "- Sentence after: " + (P[at[-1] + 1] if at[-1] + 1 < len(P) else "(none)")]
        t.append("")
    blk.append("\n".join(t))
for f in O.glob("*"): f.unlink()
pk, buf, size, k = [], [], 0, 0
def flush():
    global buf, size, k
    if not buf: return
    k += 1; p = O / ("F_%d.md" % k); t = "# The changed statements of Revelation's reviewed book, file %d\n\n" % k + "\n".join(buf) + "\n"; p.write_text(t, encoding="utf-8", newline="\n"); c = re.findall(r"^### (C\d\d)", t, re.M); pk.append({"file": p.name, "covers": "changes %s to %s" % (c[0], c[-1]), "ids": c, "characters": len(t)}); buf, size = [], 0
for z in blk:
    if size + len(z) > 34500: flush()
    buf.append(z); size += len(z)
flush(); lab = [{"row_id": x["row_id"], "verses": x["verses"], "field": x["field"], "old": x["old"], "new": x["new"]} for x in A]; (O / "label_only.v1.json").write_text(json.dumps(lab, ensure_ascii=False, indent=1) + "\n", encoding="utf-8", newline="\n")
(O / "packets.json").write_text(json.dumps({"schema": "m8.packets.v1", "lane": "WBF", "changes": ids, "label_only": len(lab), "packets": pk}, ensure_ascii=False, indent=1) + "\n", encoding="utf-8", newline="\n")
for nme, src in (("before.jsonl", None), ("after.jsonl", J / "reviewed_book_joined.v1.jsonl")):
    b = src.read_bytes() if src else b"".join((SP / ("Rev/review/accepted/W%d_rows.jsonl" % q)).read_bytes() for q in range(1, 11)); (O / nme).write_bytes(b)
assert n == 90 and len(lab) == 180; print(n, "statements in", len(blk), "rows;", [(p["file"], len(p["ids"]), p["characters"]) for p in pk], sum(p["characters"] for p in pk), "longest line", max(len(l) for p in pk for l in (O / p["file"]).read_text(encoding="utf-8").splitlines()))
