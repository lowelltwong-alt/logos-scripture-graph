"""Packets for the joins between reading sittings : the two rows on each side of 9:43/10:1 and of 19:41/20:1.
Same form as mk_reader_packets.py. The text of these verses stands in the reader's own text files (mk_blind_texts.py).
Packets 91 and 92. Writes create-only: OUTDIR/reviewed_rows.jsonl, OUTDIR/packets/P9*.md, OUTDIR/packets/packets.json.
usage: mk_join_packets.py SP ROWS.jsonl OUTDIR"""
import hashlib, json, re, sys
from pathlib import Path
sys.dont_write_bytecode = True
sp, rowsf, out = (Path(x) for x in sys.argv[1:4]); H = Path(__file__).resolve().parent
sys.path.insert(0, str(sp / "Acts/tools")); import acts_lib  # noqa: E402
JOINS = {91: ((9, 43), (10, 1)), 92: ((19, 41), (20, 1))}
raw = rowsf.read_bytes(); rows = [json.loads(x) for x in raw.decode("utf-8").split("\n") if x.strip()]; line = raw.decode("utf-8").split("\n")
W = acts_lib.load_witnesses(); web = sorted(set(W["web"]) | set(W["rp"]) | set(W["sbl"])); ix = {v: i for i, v in enumerate(web)}
src = (H / "mk_reader_packets.py").read_text(encoding="utf-8"); ns = {}
exec(compile("\n".join(x for x in src.split("\n") if re.match(r"PROSE = |SMALL = |         \(\"observed", x)), "fields", "exec"), ns)   # the same fields, in the same order, as the sittings' packets
span = lambda r: [tuple(int(q) for q in x.split(".")[1:]) for x in r["span"].split("-")]  # noqa: E731
(out / "packets").mkdir(parents=True, exist_ok=True); man, keep = {"rows": 0, "open_ends": [], "packets": []}, []


def fold(s, top=1500):
    """A long paragraph is broken at sentence ends, because the readers' file tool cuts a line at 2,000 characters. No character is lost: only spaces become line breaks."""
    if len(s) <= top: return s
    out, line = [], ""
    for p in re.split(r"(?<=[.;\]]) ", s):
        if line and len(line) + 1 + len(p) > top: out.append(line); line = p
        else: line = line + " " + p if line else p
    return "\n".join(out + [line])


def put(p, text):
    b = text.encode("utf-8"); assert b"\r" not in b
    with open(p, "xb") as fh: fh.write(b)
    return {"file": p.name, "bytes": len(b), "sha256": hashlib.sha256(b).hexdigest()}


for n, (x, y) in JOINS.items():
    k = next(i for i, r in enumerate(rows) if span(r)[0] == y); assert span(rows[k - 1])[1] == x
    mine = rows[k - 2:k + 2]; keep += line[k - 2:k + 2]; a, b = span(mine[0])[0], span(mine[-1])[1]; name = "%d:%d-%d:%d" % (*a, *b)
    r_ = ["# Packet %02d, rows: Acts %s (%d rows)" % (n, name, len(mine)), "", "Greek quoted in the rows keeps each edition's own capital letters. Your text files print small letters, so a difference of case is no fault.", "", "This packet overlaps packet %02d and runs on into the next sitting's verses. Its first two rows are also in packet %02d: judge them again here, with the wider view, and let the two verdicts differ if they do." % (n % 90 * 4, n % 90 * 4), ""]
    for r in mine:
        r_.append("## %s  Acts %d:%d-%d:%d" % (r["decision_id"], *span(r)[0], *span(r)[1]))
        for q in ns["SMALL"]: v = r.get(q); r_.append("- %s: %s" % (q, ", ".join(map(str, v)) if isinstance(v, list) else v))
        for q, e in ns["PROSE"]: v = r.get(q); r_ += ["", "**%s** (%s)" % (e, q)] + (["- %s" % fold(z) for z in v] if isinstance(v, list) else [fold(str(v))])
        r_.append("")
    man["packets"].append({"n": n, "part": "join", "range": name, "rows": len(mine), "rows_md": put(out / "packets" / ("P%02d_rows.md" % n), "\n".join(r_) + "\n")})
rb = put(out / "reviewed_rows.jsonl", "\n".join(keep) + "\n"); man.update(rows=len(keep), rows_file_sha256=rb["sha256"], taken_from_sha256=hashlib.sha256(raw).hexdigest())
put(out / "packets/packets.json", json.dumps(man, ensure_ascii=False, indent=1) + "\n")
print(json.dumps([{k: p[k] for k in ("n", "range", "rows")} | {"kb": [round(p[q]["bytes"] / 1024) for q in ("rows_md",)]} for p in man["packets"]]))
