"""Reading copies of the accepted rows for lens L3 (halves A: W1-W5, B: W6-W10): every field of every row, in lines the Read tool does not cut, files under 38,000 characters, a row never split over two files."""
import hashlib, json, re, sys
from pathlib import Path
SP = Path(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"); R = SP / "Rev"; H = Path(__file__).resolve().parent; sha = lambda b: hashlib.sha256(b).hexdigest(); sq = lambda s: re.sub(r"\s+", " ", s).strip()
src = (R / "review/makeup_W4/mk_packets.py").read_text(encoding="utf-8"); ns = {"re": re, "json": json}; exec(src[src.index("def show("):src.index("rowsof = ")], ns); show, wrap, leaves = ns["show"], ns["wrap"], ns["leaves"]; out = []
for half, parts in (("A", range(1, 6)), ("B", range(6, 11))):
    for k in parts:
        b = (R / ("review/accepted/W%d_rows.jsonl" % k)).read_bytes(); rows = [json.loads(x) for x in b.decode("utf-8").splitlines()]; files, cur = [], ""
        for r in rows:
            t = "\n## %s %s\n" % (r["decision_id"], r["span"]) + "\n".join(w for x in show(r) for w in wrap(x)) + "\n"; miss = [x for x in leaves(r) if sq(x) and sq(x) not in sq(t)]; assert not miss, (r["decision_id"], miss[:1])
            if cur and len(cur) + len(t) > 38000: files.append(cur); cur = ""
            cur += t
        files.append(cur)
        for i, t in enumerate(files):
            n = "L3_%s_W%02d_%d.md" % (half, k, i + 1); t = "# Accepted rows of part W%d (%s), file %d of %d; made from W%d_rows.jsonl %s\n" % (k, "every field", i + 1, len(files), k, sha(b)[:12]) + t; assert max(map(len, t.split("\n"))) <= 1200
            (H / n).write_text(t, encoding="utf-8", newline="\n"); out.append({"half": half, "file": n, "chars": len(t), "rows": re.findall(r"^## (W\d+-\d+)", t, re.M), "sha256": sha(t.encode("utf-8"))})
assert sum(len(x["rows"]) for x in out) == 95; (H / "packets.json").write_text(json.dumps(out, indent=1) + "\n", encoding="utf-8", newline="\n")
for h in "AB": o = [x for x in out if x["half"] == h]; print(h, len(o), "files", sum(x["chars"] for x in o), "characters, largest", max(x["chars"] for x in o), "rows", sum(len(x["rows"]) for x in o))
