#!/usr/bin/env python3
"""Join landed Acts writer parts into one draft row file, byte-exact (M8_fable, OW-48).

  python -B combine_acts_writer.py --parts-dir DIR --expect W01=SHA [--expect W02=SHA ...] [--out-dir DIR]

Ported 2026-12-10 from Rom/writer_lanes/combine_rom_writer.py (lane acts_writer_tooling_w0_a1#e2, claude-opus-5-5,
grader_fallback (OW-25)). Romans pinned its nine landing digests as literals; Acts takes each landed part's digest as
an --expect argument (read from its landing receipt), because no Acts part has landed yet. It refuses unless: each
named part file DIR/W<nn>_rows.jsonl is at its --expect digest, LF only; the parts named are consecutive; every line is
one JSON object whose bytes equal one of the FORMS re-serialisations (so the join never re-writes a row); each row's
writer_part is its part; the spans tile each part's plan range exactly in WEB order (acts_lib WEB_VERSES), and the
parts join with no gap; no span starts or ends on a verse no staged witness prints (8:37, 15:34); 19:40 and 19:41
share one row; decision ids are unique. With all twelve parts it also checks the book's ends, 1:1 and 28:31.

WRITE SITES (E-67): exactly two files, created with mode "xb" (refused if present): --out-dir/draft_rows_combined.jsonl
and --out-dir/draft_rows_combined.report.json (default --out-dir: SP/Acts/writer, created if absent). Nothing else.
"""
import argparse
import hashlib
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
BK = HERE.parent
sys.dont_write_bytecode = True
sys.path.insert(0, str(BK / "tools"))
import acts_lib as A  # noqa: E402

FORMS = [lambda o: json.dumps(o, ensure_ascii=False), lambda o: json.dumps(o, ensure_ascii=True),
         lambda o: json.dumps(o, ensure_ascii=False, separators=(",", ":"))]
ORDER = sorted(A.WEB_VERSES)
IDX = {x: i for i, x in enumerate(ORDER)}


def cv(s):
    c, v = s.split(":")
    return int(c), int(v)


def span_of(r):
    a, b = r["span"].split("-")
    pa, pb = a.split("."), b.split(".")
    if pa[0] != "Acts" or pb[0] != "Acts":
        raise SystemExit("REFUSED: %s: span %r is not Acts.C.V-Acts.C.V" % (r.get("decision_id"), r["span"]))
    return (int(pa[1]), int(pa[2])), (int(pb[1]), int(pb[2]))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--parts-dir", required=True)
    ap.add_argument("--expect", action="append", required=True, help="W<nn>=sha256 of the landed part file")
    ap.add_argument("--out-dir", default=str(BK / "writer"))
    a = ap.parse_args()
    plan = {p["id"]: p for p in json.loads((BK / "strategy_plan_Acts.json").read_text(encoding="utf-8"))["parts"]}
    exp = dict(x.split("=", 1) for x in a.expect)
    names = sorted(exp)
    order = sorted(plan)
    if not set(names) <= set(order) or names != order[order.index(names[0]):order.index(names[0]) + len(names)]:
        raise SystemExit("REFUSED: the parts named are not consecutive plan parts: %s" % names)
    out_lines, ids, report, prev_end = [], set(), {"parts": {}}, None
    for part in names:
        b = (Path(a.parts_dir) / ("%s_rows.jsonl" % part)).read_bytes()
        if hashlib.sha256(b).hexdigest() != exp[part] or b"\r" in b:
            raise SystemExit("REFUSED: %s is not at its --expect digest, or holds CR bytes" % part)
        lines = b.decode("utf-8").split("\n")
        if lines[-1] != "":
            raise SystemExit("REFUSED: %s does not end with a newline" % part)
        cur = cv(plan[part]["start"])
        if prev_end is not None and IDX[cur] != IDX[prev_end] + 1:
            raise SystemExit("REFUSED: %s does not join the part before it" % part)
        for ln in lines[:-1]:
            r = json.loads(ln)
            if not any(f(r) == ln for f in FORMS):
                raise SystemExit("REFUSED: %s: a line is not one of the FORMS serialisations" % part)
            if r.get("writer_part") != part or r.get("book") != "Acts":
                raise SystemExit("REFUSED: %s: row %s names another part or book" % (part, r.get("decision_id")))
            if r["decision_id"] in ids:
                raise SystemExit("REFUSED: duplicate decision_id %s" % r["decision_id"])
            ids.add(r["decision_id"])
            s, e = span_of(r)
            if s != cur or s not in IDX or e not in IDX or IDX[e] < IDX[s]:
                raise SystemExit("REFUSED: %s: %s does not continue the tiling at %d:%d" % (part, r["span"], *cur))
            if {s, e} & set(A.NONE_PRINTS):
                raise SystemExit("REFUSED: %s: %s starts or ends on a verse no witness prints" % (part, r["span"]))
            if e == (19, 40) or s == (19, 41):
                raise SystemExit("REFUSED: %s: 19:40 and 19:41 must share one row" % part)
            cur = ORDER[IDX[e] + 1] if IDX[e] + 1 < len(ORDER) else None
            out_lines.append(ln + "\n")
        end = cv(plan[part]["end"])
        if cur != (ORDER[IDX[end] + 1] if IDX[end] + 1 < len(ORDER) else None):
            raise SystemExit("REFUSED: %s does not end at %s" % (part, plan[part]["end"]))
        prev_end = end
        report["parts"][part] = {"sha256": exp[part], "rows": len(lines) - 1}
    if len(names) == 12 and (cv(plan["W01"]["start"]) != ORDER[0] or prev_end != ORDER[-1]):
        raise SystemExit("REFUSED: the twelve parts do not run 1:1 to 28:31")
    data = "".join(out_lines).encode("utf-8")
    report.update(rows=len(out_lines), sha256=hashlib.sha256(data).hexdigest(), whole_book=len(names) == 12)
    od = Path(a.out_dir)
    od.mkdir(parents=True, exist_ok=True)
    with open(od / "draft_rows_combined.jsonl", "xb") as f:
        f.write(data)
    with open(od / "draft_rows_combined.report.json", "xb") as f:
        f.write((json.dumps(report, indent=1) + "\n").encode("utf-8"))
    print(json.dumps(report))
    return 0


if __name__ == "__main__":
    sys.exit(main())
