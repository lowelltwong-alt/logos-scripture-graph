"""Which doubts written down by the 18 part reviewers were shown to any judge? Reads the stored records. usage: unseen_doubts.py OUT.json"""
import json, re, sys
from pathlib import Path
R = Path(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Rom"); sys.path.insert(0, str(R / "review/coverage"))
import read_coverage_rom as C
from check_packet_read import events
J = {}
for r in C.runs():
    m = re.fullmatch(r"rom_review_(pbb_a|pbb_b|pb2_w1|pb2_w3|pb2_w9|bb_book)_a1#e1", r["execution_id"])
    if m: J[m[1]] = {r["agent_id"]}
print({k: len(v) for k, v in J.items()})
seen = {k: "\n".join(t for a in v for _, kind, t in events((C.TD / ("agent-%s.jsonl" % a)).read_text(encoding="utf-8", errors="replace")) if kind == "shown") for k, v in J.items()}
out = []
for w in range(1, 10):
    who = (["pbb_a"] if w < 6 else ["pbb_b"]) + (["pb2_w%d" % w] if w in (1, 3, 9) else []) + ["bb_book"]
    for L in ("L1", "L2"):
        for i, u in enumerate(json.loads((R / ("review/landed/lens_%s_W%d.json" % (L, w))).read_text(encoding="utf-8"))["unresolved_uncertainty"], 1):
            t = " ".join(map(str, u.values())) if isinstance(u, dict) else str(u); leaf = [x for x in C.leaves(u)]; P = [p for x in leaf for p in C.pieces(x)]; n = sum(map(len, P))
            out.append({"id": "%s-W%d-U%d" % (L, w, i), "shown": {k: round(100 * sum(len(p) for p in P if p in seen[k]) / n, 1) for k in who}, "text": t})
Path(sys.argv[1]).write_bytes((json.dumps(out, ensure_ascii=False, indent=1) + "\n").encode())
for w in range(1, 10):
    for L in ("L1", "L2"): x = [o for o in out if o["id"].startswith("%s-W%d-" % (L, w))]; print(L, w, len(x), {k: "%d whole" % sum(o["shown"][k] >= 95 for o in x) for k in x[0]["shown"]})
