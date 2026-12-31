"""Combine the nine landed Romans writer parts into one book file (m8_combined_writer_rows.v1, the John/1Cor shape).

Spec (John CYCLE_STATE 2026-11-16): only chunk_index_in_book changes (renumbered 1..N across the book, in part order).
Before writing, prove that re-serialising each parsed part line reproduces it byte for byte (so the combine changes
nothing else). Then check whole-book order and coverage, the eight part joins (no join inside a parent collection),
and that no span names 16:25 or later.

Reads  BOOKDIR/writer/W1_rows.jsonl .. W9_rows.jsonl (each pinned by sha256 in PARTS, taken from its landing row).
Writes OUTDIR/draft_rows_combined.jsonl and OUTDIR/draft_rows_combined.report.json, create-only, LF only.
It writes nothing else. Tiling and the suite are run afterwards by the orchestrator on a scratch copy.
usage: combine_rom_writer.py BOOKDIR OUTDIR
"""
import hashlib, json, sys
from pathlib import Path

PARTS = [  # (part, sha256 of the landed deliverable, from rom_writer_attempt_receipts.jsonl)
    ("W1", "35dd84fd1238c6f9c71e7cd9d0c5c414a3d204be8e0215e144b4dab25f023f5f"),
    ("W2", "4ef3c55caf79a707981ec7540e4917773c7cdbfa69dfc4da9e83fbbe7b200d5c"),
    ("W3", "9d05290fcd6032eeb0add8978e37e1172965ea83549c2103f66d7e23d988d92f"),
    ("W4", "3f8a602b2238d64a9726d0c7d1aa4ecad827644a343e97d97c73b567b009a2fb"),
    ("W5", "feb7693ba8f293c40557ec23d5ccf800b8d2a9fdbc14229541ed09ba208bbb0a"),
    ("W6", "401912f5f78ecd9e4710dfa5e3fe7885a41a7acb200f13cdad488f26e74536d9"),
    ("W7", "cce5ce5150bb7699e98664b3a299e11e7f797dd1bba0107324b34f77c6c5ef22"),
    ("W8", "adaf6773babdccc1c4b82bb4fd5df4c470adb4ce73549317e97642b5a539dfb3"),
    ("W9", "cdd2d496c32e1530bfeafb5a8d02b7be31ca83685020060c7022cd8686c9b4ef"),
]
sha = lambda b: hashlib.sha256(b).hexdigest()  # noqa: E731
FORMS = [dict(ensure_ascii=False), dict(ensure_ascii=False, separators=(",", ":")), dict(ensure_ascii=True)]


def cv(ref):  # "Rom.C.V" -> (C, V)
    b, c, v = ref.split(".")
    assert b == "Rom", ref
    return int(c), int(v)


def span_of(row):
    s = row["span"]
    if isinstance(s, dict):
        a, b = s.get("start") or s.get("from"), s.get("end") or s.get("to")
    elif isinstance(s, str) and "-" in s:
        a, b = s.split("-", 1)
    elif isinstance(s, str) and s.count(".") == 2:  # one-verse row, e.g. Rom.16.16
        a = b = s
    else:
        raise SystemExit("REFUSED: unreadable span %r" % (s,))
    return cv(a), cv(b)


def main():
    book, out = Path(sys.argv[1]), Path(sys.argv[2])
    rows, inputs, problems, form = [], [], [], None
    for part, want in PARTS:
        p = book / "writer" / ("%s_rows.jsonl" % part)
        b = p.read_bytes()
        if sha(b) != want:
            raise SystemExit("REFUSED: %s is not at its landing digest" % p.name)
        if b.count(b"\r") or not b.endswith(b"\n"):
            raise SystemExit("REFUSED: %s has CR bytes or no final newline" % p.name)
        lines = b.decode("utf-8").split("\n")[:-1]
        for ln in lines:
            d = json.loads(ln)
            if form is None:
                form = next((f for f in FORMS if json.dumps(d, **f) == ln), None)
                if form is None:
                    raise SystemExit("REFUSED: no serialisation reproduces %s line 1 byte for byte" % part)
            if json.dumps(d, **form) != ln:
                raise SystemExit("REFUSED: re-serialising a %s line does not reproduce it" % part)
            if d.get("writer_part") not in (None, part):
                problems.append("%s: row %s says writer_part %r" % (part, d.get("decision_id"), d.get("writer_part")))
            rows.append((part, d))
        inputs.append({"part": part, "path": "Rom/writer/%s_rows.jsonl" % part, "sha256": want, "rows": len(lines)})
    # order, coverage, zones
    prev_end, joins = None, []
    for i, (part, d) in enumerate(rows):
        a, b = span_of(d)
        if b >= (16, 25):
            problems.append("%s names 16:25 or later (C7)" % d.get("decision_id"))
        if prev_end is not None:
            pe_c, pe_v = prev_end
            if a <= prev_end:
                problems.append("%s overlaps or runs backward at %d:%d" % (d.get("decision_id"), *a))
        if i and rows[i - 1][0] != part:
            pp = rows[i - 1][1]
            joins.append({"before": pp.get("decision_id"), "after": d.get("decision_id"),
                          "seam": "%d:%d/%d:%d" % (*span_of(pp)[1], *a),
                          "same_parent": pp.get("parent_collection", "")[:3] == d.get("parent_collection", "")[:3]})
        prev_end = b
    if rows[0][1] and span_of(rows[0][1])[0] != (1, 1):
        problems.append("the book does not open at 1:1")
    if span_of(rows[-1][1])[1] != (16, 24):
        problems.append("the book does not end at 16:24")
    problems += ["join %s inside parent %s" % (j["seam"], j["after"]) for j in joins if j["same_parent"]]
    if problems:
        raise SystemExit("REFUSED: " + "; ".join(problems))
    body = []
    for n, (part, d) in enumerate(rows, 1):
        d["chunk_index_in_book"] = n
        body.append(json.dumps(d, **form))
    data = ("\n".join(body) + "\n").encode("utf-8")
    spread = {}
    for _p, d in rows:
        spread[d.get("confidence")] = spread.get(d.get("confidence"), 0) + 1
    out.mkdir(parents=True, exist_ok=True)
    o = out / "draft_rows_combined.jsonl"
    with open(o, "xb") as fh:
        fh.write(data)
    rep = {"schema": "m8_combined_writer_rows.v1", "book": "Rom", "rows": len(rows), "confidence_spread": spread,
           "inputs": inputs, "output": "draft_rows_combined.jsonl", "output_sha256": sha(data),
           "cr_bytes": data.count(b"\r"), "serialisation": form, "changed_field": "chunk_index_in_book only",
           "joins": joins, "problems": [], "whole_book_tiling": "run separately by the orchestrator",
           "book_wide_suite": "run separately by the orchestrator",
           "limit": "a deterministic combine proves coverage, order and form, not the quality of any seam"}
    with open(out / "draft_rows_combined.report.json", "xb") as fh:
        fh.write((json.dumps(rep, ensure_ascii=False, indent=1) + "\n").encode("utf-8"))
    print(json.dumps({k: rep[k] for k in ("rows", "confidence_spread", "output_sha256", "cr_bytes", "joins")},
                     ensure_ascii=False))


if __name__ == "__main__":
    main()
