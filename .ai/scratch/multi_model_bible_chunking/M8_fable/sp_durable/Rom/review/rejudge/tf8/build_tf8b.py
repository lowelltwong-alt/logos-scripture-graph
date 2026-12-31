"""Papers of the one confirm lane of the 2026-12-26 corrections (OW-40 rule 3): two row changes and the record edits.
usage: build_tf8.py SP COPY_SP FIX87 OUT"""
import json, hashlib, re, sys
from pathlib import Path
SP, S2, F, O = (Path(a) for a in sys.argv[1:5]); O.mkdir(parents=True, exist_ok=True)
J = lambda p: json.loads(Path(p).read_text(encoding="utf-8"))
fix = J(S2 / "Rom/review/byte_fix/KR_ROWS_2026-12-26_fix.json")
rows = [json.loads(l) for l in (S2 / "Rom/rows_v1_final.jsonl").read_text(encoding="utf-8").splitlines() if l.strip()]
old_e, new_e = J(SP / "Rom/disputes.json")["entries"], J(S2 / "Rom/disputes.json")["entries"]
items = J(F / "new_items.json")
kr = {n: J(SP / ("Rom/decision_trail/readers/KR%d/record_check_KR%d.json" % (n, n))) for n in range(1, 9)}
find = {f["id"]: f for n in kr for f in kr[n]["findings"]}
def leaf(e, path):
    for p in path.split("/"): e = e[int(p)] if isinstance(e, list) else e.get(p) if isinstance(e, dict) else None
    return e
W = {}
for name, fn in (("RP", "Rom_rp.txt"), ("SBLGNT", "Rom_sbl.txt")):
    for l in (SP / "Rom" / fn).read_text(encoding="utf-8").splitlines():
        m = re.match(r"Rom\.(\d+)\.(\d+)\t(.*)$", l)
        if m: W.setdefault((int(m[1]), int(m[2])), {})[name] = m[3]
need = set()
def names(t):
    """every verse a text names, ranges of up to 12 verses filled in"""
    for a, b, c, d in re.findall(r"\b(\d{1,2}):(\d{1,2})(?:\s*(?:-|–|to)\s*(?:(\d{1,2}):)?(\d{1,2}))?", t):
        s = (int(a), int(b)); e = (int(c) if c else int(a), int(d)) if d else s
        got = [k for k in sorted(W) if s <= k <= e]
        need.update(got if len(got) <= 12 else [k for k in (s, e) if k in W])
ids = [r["decision_id"] for r in rows]
# --- A1 the row changes
rch = [dict(c) for p in fix["parts"].values() for c in p["changes"]]
assert len(rch) == 2
a1 = ["# A. The two row changes", "", "Each gives the passage, the field, the words before and the words after. Nothing else in any row changed (measured byte for byte by the coordinator). No reason is given: judge each from the passage and the witness lines.", ""]
for n, c in enumerate(rch, 1):
    a1 += ["## R%d: passage %s, field %s" % (n, c["row_id"], c["field"]), "BEFORE: " + c["old"], "AFTER: " + c["new"], ""]; names(c["old"]); names(c["new"])
i = ids.index(rch[0]["row_id"])
a1 += ["# The changed passage as it now stands, with the passage before and after it", ""]
for r in rows[i - 1:i + 2]:
    a1 += ["## Passage %s, %s%s" % (r["decision_id"], r["span"], " (changed)" if r["decision_id"] == rch[0]["row_id"] else "")]
    a1 += ["%s: %s" % (k, v if isinstance(v, str) else json.dumps(v, ensure_ascii=False)) for k, v in r.items()] + [""]
    s = r["span"].replace("Rom.", "").replace(".", ":"); names(s)
    x, y = [tuple(map(int, q.split("."))) for q in r["span"].replace("Rom.", "").split("-")]; need.update(k for k in W if x <= k <= y)
needA = set(need); per = []      # the verses each part names, so that every part carries its own witness lines
# --- B the record edits, record by record
def where(it):
    k = [n for n, e in enumerate(new_e) if (e["title"] == it["title"] or e["title"].startswith(it["title"])) ] if it.get("title") else [n for n, e in enumerate(new_e) if e.get("decision_id") == it["entry"]]
    if len(k) > 1 and not it.get("title"): k = [n for n in k if new_e[n]["spans"] == ["Rom.9.19-Rom.9.24"]]  # the older of the two W5-009 records
    assert len(k) == 1, (it["finding"], it.get("entry"), it.get("title"), k); return k[0]
by = {}
for it in items: by.setdefault(where(it), []).append(it)
changed = [n for n in range(len(new_e)) if old_e[n] != new_e[n]]
assert sorted(by) == changed, (sorted(by), changed)
b, no, table = [], 0, []
for n in changed:
    need.clear()
    e = new_e[n]; o = ["# Record %d: %s" % (n, e["title"]), "passages: %s" % ", ".join(e["spans"]), ""]
    for it in by[n]:
        no += 1; ids_ = [it["finding"]] + [x for x in it.get("also_answers", []) if x in find]; now = leaf(e, it["field"])
        assert it["new"] in str(now), (it["finding"], it["field"])
        o += ["## C%03d, field %s" % (no, it["field"])]
        for k in ids_:
            f = find[k]; o += ["THE READER'S FINDING %s (%s): the record said: %s" % (k, f["kind"], f["text"] or "(nothing)"), "  what the source has: %s" % f["record"], "  why it is a fault: %s" % f["why"]]
            for t in (f["text"], f["record"], f["why"]): names(t or "")
        o += ["BEFORE: %s" % (it["old"] if it["old"] is not None else "(no words; the AFTER words are added at the end of the field, or as a new field)"), "AFTER: %s" % it["new"], ""]
        names(it["old"] or ""); names(it["new"]); table.append({"c": "C%03d" % no, "record": n, "field": it["field"], "finding": it["finding"], "old": it["old"], "new": it["new"]})
    o += ["## Record %d as it will stand, whole" % n]
    for k, v in e.items():
        if k in ("title", "spans"): continue
        if isinstance(v, list): o += ["%s:" % k] + ["  - %s" % (x if isinstance(x, str) else json.dumps(x, ensure_ascii=False)) for x in v]
        else: o += ["%s: %s" % (k, v if isinstance(v, str) else json.dumps(v, ensure_ascii=False))]
    b.append("\n".join(o) + "\n"); per.append(set(need))
assert no == len(items) == 99
def chunks(prefix, title, blocks, cap):
    cur, out = [], []
    for x in blocks:
        if cur and sum(len(y.encode()) for y in cur) + len(x.encode()) > cap: out.append(cur); cur = []
        cur.append(x)
    if cur: out.append(cur)
    return [("%s_%02d" % (prefix, k + 1), "# %s (%d of %d)\n\n" % (title, k + 1, len(out)) + "\n".join(x)) for k, x in enumerate(out)]
def wit(verses, k):
    wl = ["- Rom %d:%d\n  RP: %s\n  SBLGNT: %s\n" % (c, v, W[(c, v)].get("RP", ""), W[(c, v)].get("SBLGNT", "")) for c, v in sorted(verses) if (c, v) in W]
    return "# Witness lines for part %s: Robinson-Pierpont (Unlicense) and SBLGNT (CC BY 4.0), every verse this part names\n\n" % k + "\n".join(wl), len(wl)
B = chunks("TF8_B_records", "The record edits, record by record", b, 48000)
parts = [("A", "TF8_A_rows", "\n".join(a1), needA)]; at = 0
for (name, t), L in zip(B, "BCDEFGH"):
    n = t.count("\n# Record "); parts.append((L, name.replace("_B_", "_%s_" % L), t, set().union(*per[at:at + n]))); at += n
assert at == len(per) == len(b), (at, len(per), len(b))
man, seen = [], set()
for L, name, t, vs in parts:
    w, k = wit(vs, L); seen |= vs
    for nm, x in (("TF8_%s_witness" % L, w), (name, t)):
        x = (x.rstrip("\n") + "\n").encode("utf-8"); (O / (nm + ".md")).write_bytes(x)
        man.append({"packet": "TF8", "stage": L, "file": nm + ".md", "sha256": hashlib.sha256(x).hexdigest(), "bytes": len(x), "lines": x.count(b"\n")})
wl = [x for x in seen if x in W]
(O / "MANIFEST.v1.jsonl").write_bytes("".join(json.dumps(m) + "\n" for m in man).encode())
(O.parent / "changes_index.v1.json").write_text(json.dumps({"rows": rch, "records": table}, ensure_ascii=False, indent=1) + "\n", encoding="utf-8", newline="\n")
print("records", len(changed), "edits", no, "verses", len(wl), "files", len(man), "bytes", sum(m["bytes"] for m in man), [m["bytes"] for m in man])
