#!/usr/bin/env python3
"""Apply the T690 batch-audit rulings on the 41 unflagged open ends (one-shot, idempotent check).

Reads open_end_rulings.json next to this file and edits M8 book_chunks/<Book>/chunks.jsonl:
  flag  -> continuation: true + continuation_note
  move  -> both rows' spans shift; audit_revision appended to each
  merge -> kept row takes the joined span, retired row removed (as the OW-2 repair did for Job)
Then renumbers chunk_index_in_book 1..N by order and recomputes final_sha256 (content address:
sha256 of the row minus final_sha256, ensure_ascii=False, sort_keys=True) for every row whose
content changed, in books whose rows carry that key. data/raw is only read.
"""
from __future__ import annotations
import hashlib, json, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
M8 = HERE.parents[2]
R = json.loads((HERE / "open_end_rulings.json").read_text(encoding="utf-8"))
STAMP = {"task": "T690", "date": R["ruled_at"], "judge_model": "claude-opus-5-5"}


def addr(r):
    return hashlib.sha256(json.dumps({k: v for k, v in r.items() if k != "final_sha256"},
                                     ensure_ascii=False, sort_keys=True).encode("utf-8")).hexdigest()


def book_of(did):
    return did.split("-")[1]


books, before = {}, {}
def rows(b):
    if b not in books:
        p = M8 / "book_chunks" / b / "chunks.jsonl"
        books[b] = [json.loads(l) for l in p.read_text(encoding="utf-8").splitlines() if l.strip()]
        before[b] = {r["decision_id"]: addr(r) for r in books[b]}
    return books[b]


def get(did):
    for r in rows(book_of(did)):
        if r["decision_id"] == did:
            return r
    raise SystemExit(f"missing {did}")


def note(r, text):
    r["boundary_rationale"] = r["boundary_rationale"].rstrip() + " " + text
    r.setdefault("audit_revisions", []).append(dict(STAMP, change=text))


for f in R["flag"] + R.get("flag_extra", []):
    r = get(f["id"])
    assert r["span"] == f["span"], (f["id"], r["span"])
    r["continuation"] = True
    r["continuation_note"] = f"{f['kind']}: {f['why']} (batch audit T690, {R['ruled_at']})"
    r.setdefault("audit_revisions", []).append(dict(STAMP, change=f"flagged continuation ({f['kind']})"))

for m in R["move"]:
    a, b = get(m["ids"][0]), get(m["ids"][1])
    assert [a["span"], b["span"]] == m["from"], (m["ids"], a["span"], b["span"])
    a["span"], b["span"] = m["to"]
    msg = (f"[Batch audit T690, {R['ruled_at']}: boundary moved from {m['from'][0]} | {m['from'][1]} "
           f"to {m['to'][0]} | {m['to'][1]}. {m['why']} Statements above about the old seam are superseded.]")
    note(a, msg); note(b, msg)

for g in R["merge"]:
    k, x = get(g["keep"]), get(g["retire"])
    assert [k["span"], x["span"]] == g["from"], (g["keep"], k["span"], x["span"])
    k["span"] = g["to"]
    if g.get("unit_type"):
        k["unit_type"] = g["unit_type"]
    note(k, f"[Batch audit T690, {R['ruled_at']}: merged with {g['retire']} ({g['from'][1]}), which is retired. "
            f"{g['why']} Statements above about the old end seam are superseded.]")
    k.setdefault("retired_into_this_row", []).append(
        {"decision_id": g["retire"], "span": x["span"], "boundary_rationale": x["boundary_rationale"]})
    rows(book_of(g["retire"])).remove(x)

for b, rs in books.items():
    for i, r in enumerate(rs, 1):
        r["chunk_index_in_book"] = i
        if "final_sha256" in r and addr(r) != before[b][r["decision_id"]]:
            r["final_sha256"] = addr(r)  # changed row: recompute its content address
    p = M8 / "book_chunks" / b / "chunks.jsonl"
    p.write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in rs), encoding="utf-8")
    print(f"{b}: {len(rs)} rows written")
