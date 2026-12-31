"""Papers of the one blind confirm lane TF7 (OW-40 rule 3): the changes (old and new, no reasons), the changed rows after and their neighbours, and the witness lines. usage: build_tf7.py OUTDIR"""
import json, hashlib, re, sys
from pathlib import Path
SP = Path(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"); O = Path(sys.argv[1]); O.mkdir(parents=True, exist_ok=True)
fix = json.loads((SP / "Rom/review/byte_fix/CORR_BATCH_2026-12-22_fix.json").read_text(encoding="utf-8"))
comp = json.loads((SP / "Rom/review/reviewed_book_composition.v1.json").read_text(encoding="utf-8"))
rows = []
for w in comp["parts"]:
    p = fix["parts"][w]["after"]["path"] if w in fix["parts"] else comp["parts"][w]["path"]
    rows += [json.loads(l) for l in (SP / p).read_text(encoding="utf-8").splitlines() if l.strip()]
ids = [r["decision_id"] for r in rows]; ch = [c for p in fix["parts"].values() for c in p["changes"]]
changed = sorted({c["row_id"] for c in ch}, key=ids.index); show = sorted({ids[j] for c in changed for j in (ids.index(c) - 1, ids.index(c), ids.index(c) + 1) if 0 <= j < len(ids)}, key=ids.index)
def vv(span):
    a, b = span.split("-"); f = lambda s: tuple(map(int, s.split(".")[1:])); return f(a), f(b)
W = {}
for name, fn in (("RP", "Rom_rp.txt"), ("SBLGNT", "Rom_sbl.txt"), ("WEB", "Rom_web_clean.txt")):
    for l in (SP / "Rom" / fn).read_text(encoding="utf-8").splitlines():
        m = re.match(r"Rom\.(\d+)\.(\d+)\t(.*)$", l)
        if m: W.setdefault((int(m[1]), int(m[2])), {})[name] = m[3]
need = set()
for r in rows:
    if r["decision_id"] in show:
        (a, b) = vv(r["span"]); need |= {k for k in W if a <= k <= b}
for c in ch:
    for t in (c["old"], c["new"]): need |= {(int(x), int(y)) for x, y in re.findall(r"\b(\d{1,2}):(\d{1,2})\b", t) if (int(x), int(y)) in W}
need = sorted(need)
def fmt_row(r):
    out = ["## Passage %s, %s" % (r["decision_id"], r["span"].replace("Rom.", "").replace("-", " to ")), "changed in this batch: %s" % ("yes" if r["decision_id"] in changed else "no (a neighbour)")]
    for k, v in r.items(): out.append("%s: %s" % (k, v if isinstance(v, str) else json.dumps(v, ensure_ascii=False)))
    return "\n".join(out) + "\n"
chg = ["# The changes to confirm (%d), in book order" % len(ch), "", "Each gives the passage, the field, the words before and the words after. Nothing else in any passage changed (checked byte for byte by the coordinator). No reasons are given: judge each from the passages and the witness lines.", ""]
for n, c in enumerate(sorted(ch, key=lambda c: ids.index(c["row_id"])), 1):
    chg += ["## C%02d: %s, field %s" % (n, c["row_id"], c["field"]), "BEFORE: " + (c["old"] if isinstance(c["old"], str) else json.dumps(c["old"], ensure_ascii=False)), "AFTER: " + (c["new"] if isinstance(c["new"], str) else json.dumps(c["new"], ensure_ascii=False)), ""]
docs = [("TF7_A1_changes", "\n".join(chg))]
def chunks(prefix, title, blocks, cap=27000):
    cur, k, out = [], 1, []
    for b in blocks:
        if cur and sum(len(x.encode("utf-8")) for x in cur) + len(b.encode("utf-8")) > cap: out.append(cur); cur = []
        cur.append(b)
    if cur: out.append(cur)
    return [("%s_%02d" % (prefix, i + 1), "# %s (%d of %d)\n\n" % (title, i + 1, len(out)) + "\n".join(x)) for i, x in enumerate(out)]
docs += chunks("TF7_A2_passages", "The changed passages as they now stand, with the passage before and after each", [fmt_row(r) for r in rows if r["decision_id"] in show])
wl = ["- Rom %d:%d\n  RP: %s\n  SBLGNT: %s\n" % (c, v, W[(c, v)].get("RP", ""), W[(c, v)].get("SBLGNT", "")) for c, v in need]
docs += chunks("TF7_A3_witness", "Witness lines: Robinson-Pierpont (Unlicense) and SBLGNT (CC BY 4.0), every verse of the passages shown and every verse a change names", wl)
man = []
for name, t in docs:
    b = (t.rstrip("\n") + "\n").encode("utf-8"); (O / (name + ".md")).write_bytes(b); man.append({"packet": "TF7", "stage": "A", "file": name + ".md", "sha256": hashlib.sha256(b).hexdigest(), "bytes": len(b)})
(O / "MANIFEST.v1.jsonl").write_bytes("".join(json.dumps(m) + "\n" for m in man).encode())
tot = sum(m["bytes"] for m in man); print("changes", len(ch), "changed rows", len(changed), "rows shown", len(show), "verses", len(need), "files", len(man), "bytes", tot, "est tokens %.0f (0.535/byte measured on BB2)" % (tot * 0.535), "largest", max(m["bytes"] for m in man))
