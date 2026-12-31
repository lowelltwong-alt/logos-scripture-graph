"""own_copy.py LANE: a reading copy of the judge's own step-one ruling (S2_<LANE>_Q0_your_ruling*.md), for a judge whose context may have been compacted."""
import hashlib, json, re, sys
from pathlib import Path
H = Path(__file__).resolve().parent; SP = Path(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"); src = (SP / "Rev/review/makeup_W4/mk_packets.py").read_text(encoding="utf-8"); ns = {"re": re, "json": json}; exec(src[src.index("def show("):src.index("rowsof = ")], ns); show, wrap, leaves = ns["show"], ns["wrap"], ns["leaves"]
L = sys.argv[1]; b = (H.parent / ("lane_%s/ruling_%s.json" % (L, L))).read_bytes(); d = json.loads(b); W = [w for x in show(d) for w in wrap(x)]; F, cur = [], []
for w in W:
    if cur and sum(len(z) + 1 for z in cur) + len(w) > 37800: F.append(cur); cur = []
    cur.append(w)
F.append(cur); sq = lambda s: re.sub(r"\s+", " ", s).strip(); t = "\n".join("\n".join(f) for f in F); assert not [x for x in leaves(d) if sq(x) and sq(x) not in sq(t)]
for k, f in enumerate(F):
    n = "S2_%s_Q0_your_ruling_%d.md" % (L, k + 1); t = "# Your own step-one ruling %s, reading copy, file %d of %d\n" % (hashlib.sha256(b).hexdigest()[:12], k + 1, len(F)) + "\n".join(f) + "\n"; (H / n).write_text(t, encoding="utf-8", newline="\n"); print(hashlib.sha256(t.encode("utf-8")).hexdigest(), n, len(t))
