"""crosswalk.py [--install]: first number -> current number for every Revelation passage, matched by verses. Regenerate after any later
renumbering and at the close (then with the final book numbers). Reads the writer's rows and the accepted rows only."""
import hashlib, json, sys
from pathlib import Path
SP = Path(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"); sha = lambda b: hashlib.sha256(b).hexdigest()
def key(v):
    c, n = v.split(".")[-2:]; return int(c), int(n)
def load(p):
    b = p.read_bytes(); R = [json.loads(l) for l in b.decode("utf-8").splitlines() if l.strip()]
    return sha(b), [(r["decision_id"], r["span"], *map(key, r["span"].split("-"))) for r in R]
out = []; clash = []; n_first = n_now = 0
for i in range(1, 11):
    P = "W%d" % i; f = SP / ("Rev/writer_landed/%s/%s_rows.jsonl" % (P, P)); a = SP / ("Rev/review/accepted/%s_rows.jsonl" % P)
    fs, F = load(f); cur, C = load(a) if a.exists() else (fs, F); n_first += len(F); n_now += len(C)
    fm, cm = {x[0]: x for x in F}, {x[0]: x for x in C}; clash += [k for k in fm if k in cm and fm[k][1] != cm[k][1]]
    for x in F:
        to = [y for y in C if y[2] <= x[3] and x[2] <= y[3]]; frm = [z for y in to for z in F if z[2] <= y[3] and y[2] <= z[3]]
        ch = "same" if len(to) == 1 and to[0][1] == x[1] and to[0][0] == x[0] else "renumbered" if len(to) == 1 and to[0][1] == x[1] else "split" if len(to) > 1 and len(set(z[0] for z in frm)) == 1 else "merged" if len(to) == 1 and len(set(z[0] for z in frm)) > 1 else "boundary_moved"
        out.append({"part": P, "first_number": x[0], "first_verses": x[1], "current": [{"number": y[0], "verses": y[1]} for y in to], "change": ch, "state": "accepted" if a.exists() else "awaiting ruling", "first_rows_sha256": fs, "current_rows_sha256": cur})
from collections import Counter
print("first", n_first, "now", n_now, Counter(o["change"] for o in out)); print("numbers that mean two passages:", len(clash), clash)
for o in out:
    if o["change"] in ("split", "merged", "boundary_moved"): print(o["first_number"], o["first_verses"], o["change"], "->", [(c["number"], c["verses"]) for c in o["current"]])
if "--install" in sys.argv:
    from pre_guard import require_clear
    rel = "Rev/decision_trail/number_crosswalk.v1.jsonl"; require_clear(rel); b = "".join(json.dumps(o, ensure_ascii=False) + "\n" for o in out).encode("utf-8"); (SP / rel).write_bytes(b); assert (SP / rel).read_bytes() == b; print("installed", rel, sha(b)[:12])
