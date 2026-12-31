"""Packets for the joins between reading sittings (the M8 parent's order, 2026-12-14): the two rows on each side of 12:21/12:22 and of 22:14/22:15.
Same form as mk_reader_packets.py: Pnn_text.md shows no row and does not say why these verses were chosen; Pnn_rows.md shows the rows.
Packets 91 and 92. Writes create-only: OUTDIR/reviewed_rows.jsonl, OUTDIR/packets/P9*.md, OUTDIR/packets/packets.json.
usage: mk_join_packets.py SP ROWS.jsonl OUTDIR"""
import hashlib, json, re, sys
from pathlib import Path
sys.dont_write_bytecode = True
sp, rowsf, out = (Path(x) for x in sys.argv[1:4]); H = Path(__file__).resolve().parent
sys.path.insert(0, str(sp / "Matt/tools")); import matt_lib  # noqa: E402
JOINS = {91: ((12, 21), (12, 22)), 92: ((22, 14), (22, 15))}
raw = rowsf.read_bytes(); rows = [json.loads(x) for x in raw.decode("utf-8").split("\n") if x.strip()]; line = raw.decode("utf-8").split("\n")
W = matt_lib.load_witnesses(); web = sorted(W["web"]); ix = {v: i for i, v in enumerate(web)}
src = (H / "mk_reader_packets.py").read_text(encoding="utf-8"); ns = {}
exec(compile("\n".join(x for x in src.split("\n") if re.match(r"PROSE = |SMALL = |         \(\"observed", x)), "fields", "exec"), ns)   # the same fields, in the same order, as the sittings' packets
span = lambda r: [tuple(int(q) for q in x.split(".")[1:]) for x in r["span"].split("-")]  # noqa: E731
(out / "packets").mkdir(parents=True, exist_ok=True); man, keep = {"rows": 0, "open_ends": [], "packets": []}, []


def put(p, text):
    b = text.encode("utf-8"); assert b"\r" not in b
    with open(p, "xb") as fh: fh.write(b)
    return {"file": p.name, "bytes": len(b), "sha256": hashlib.sha256(b).hexdigest()}


for n, (x, y) in JOINS.items():
    k = next(i for i, r in enumerate(rows) if span(r)[0] == y); assert span(rows[k - 1])[1] == x
    mine = rows[k - 2:k + 2]; keep += line[k - 2:k + 2]; a, b = span(mine[0])[0], span(mine[-1])[1]; i, j = ix[a], ix[b]; name = "%d:%d-%d:%d" % (*a, *b)
    t = ["# Packet %02d, text: Matt %s" % (n, name), "", "RP = Robinson-Pierpont; SBL = SBLGNT; WEB = World English Bible. Verses marked (context) lie outside this packet.", ""]
    for v in web[max(0, i - 2):j + 4]:
        t.append("## %d:%d%s" % (*v, "" if a <= v <= b else " (context)"))
        for q, e in (("rp", "RP"), ("sbl", "SBL"), ("web", "WEB")): t.append("%s: %s" % (e, " ".join(W[q][v].split()) if v in W[q] else "(this edition does not print the verse)"))
        t.append("")
    r_ = ["# Packet %02d, rows: Matt %s (%d rows)" % (n, name, len(mine)), ""]
    for r in mine:
        r_.append("## %s  Matt %d:%d-%d:%d" % (r["decision_id"], *span(r)[0], *span(r)[1]))
        for q in ns["SMALL"]: v = r.get(q); r_.append("- %s: %s" % (q, ", ".join(map(str, v)) if isinstance(v, list) else v))
        for q, e in ns["PROSE"]: v = r.get(q); r_ += ["", "**%s** (%s)" % (e, q)] + (["- %s" % z for z in v] if isinstance(v, list) else [str(v)])
        r_.append("")
    man["packets"].append({"n": n, "part": "join", "range": name, "rows": len(mine), "text": put(out / "packets" / ("P%02d_text.md" % n), "\n".join(t) + "\n"), "rows_md": put(out / "packets" / ("P%02d_rows.md" % n), "\n".join(r_) + "\n")})
rb = put(out / "reviewed_rows.jsonl", "\n".join(keep) + "\n"); man.update(rows=len(keep), rows_file_sha256=rb["sha256"], taken_from_sha256=hashlib.sha256(raw).hexdigest())
put(out / "packets/packets.json", json.dumps(man, ensure_ascii=False, indent=1) + "\n")
print(json.dumps([{k: p[k] for k in ("n", "range", "rows")} | {"kb": [round(p[q]["bytes"] / 1024) for q in ("text", "rows_md")]} for p in man["packets"]]))
