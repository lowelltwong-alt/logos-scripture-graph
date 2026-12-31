#!/usr/bin/env python3
"""Revelation's own grader carrier, v6: grader_models_rev.v5.json with lane B's model told truly for the a5 re-check.
Lane B's full grading (attempt a4) ran on claude-opus-5-5. Its narrow re-check of close-gate item 21 (attempt a5) was
ordered on claude-opus-5-5, but the "opus" setting had moved to claude-opus-5-6: execution #e1 stopped before grading
anything, and the coordinator ruled (R209, 2026-12-22T17:43Z) that execution #e2 may run on claude-opus-5-6 if every
record says which grades ran on which version. Only those sentences and the lane map's lane B entry change; everything
else is v5's, whose three texts are the Fable boss's. No lane graded the changed sentences: they are the orchestrator's.
usage (from anywhere): python -B gen_grader_models_rev_v6.py [--sp DIR] [--out FILE] --write | --check
  --check prints MATCH (exit 0) or MISMATCH (exit 1) as its last line; --write refuses an existing file with other bytes.
"""
import hashlib, json, sys
from pathlib import Path
sys.dont_write_bytecode = True
opt = lambda k, d: Path(sys.argv[sys.argv.index(k) + 1]) if k in sys.argv else d
SP = opt("--sp", Path(__file__).resolve().parents[2])
OUT = opt("--out", SP / "Rev/close/grader_models_rev.v6.json")
V5_REL, V5_SHA = "Rev/close/grader_models_rev.v5.json", "6e947b5923f954b99d5134349f9b39eb51bd1ef7ace1b6ea275c192ab91d82f0"
sha = lambda b: hashlib.sha256(b).hexdigest()
OLD, NEW, FABLE = "claude-opus-5-5", "claude-opus-5-6", "claude-fable-5-2"
FALLBACK = [("By those directives lane A ran on %s and lane B on %s, and neither replaces another model." % (FABLE, OLD),
             "By those directives lane A ran on %s. Lane B's full grading (attempt a4) ran on %s, and its re-check of close-gate item 21 alone (attempt a5, execution #e2) on %s; OW-44 says Opus and names no version. None of the three is a fallback for another." % (FABLE, OLD, NEW))]
SHAPE = [("lane A on %s and lane B on %s as the carrier's per-lane model map gives them" % (FABLE, OLD),
          "lane A on %s and lane B on %s for its full grading (a4) and on %s for its re-check of item 21 alone (a5), as the carrier's per-lane model map gives them" % (FABLE, OLD, NEW))]
WEAK = [("lane A on %s and lane B on %s (OW-42 as amended by OW-44 rule 1)." % (FABLE, OLD),
         "lane A on %s, and lane B on %s for its full grading (a4) and on %s for its re-check of item 21 alone (a5) (OW-42 as amended by OW-44 rule 1)." % (FABLE, OLD, NEW)),
        ("The two models are one provider's family:", "The three models are one provider's family:"),
        ("Neither model is new to the book. As this", "Two of the three models are not new to the book. As this"),
        ("so each lane shares its weights with earlier work that it checks.",
         "so each lane's full grading shares its weights with earlier work that it checks. %s ran no earlier lane of this book." % NEW)]


def swap(text, pairs):
    for a, b in pairs:
        if text.count(a) != 1:
            raise SystemExit("REFUSED: %d of %r in v5's text" % (text.count(a), a[:60]))
        text = text.replace(a, b)
    return text


def build():
    raw = (SP / V5_REL).read_bytes()
    if sha(raw) != V5_SHA:
        raise SystemExit("REFUSED: %s has sha256 %s, pinned %s" % (V5_REL, sha(raw), V5_SHA))
    v5 = json.loads(raw.decode("utf-8"))
    doc = {"schema": "m8_grader_models.rev.v6", "scope": v5["scope"],
           "v6_derived_from": {"path": "sp_durable/" + V5_REL, "sha256": V5_SHA},
           "v6_what_changed": ["lane B's model: %s for its full grading (a4), %s for its re-check of item 21 alone (a5, execution #e2)" % (OLD, NEW),
                               "the sentences of downgrade_statement, book_close_shapes.Rev.shape and book_close_shapes.Rev.weakness_statement that named lane B's model; every other sentence is v5's, word for word"],
           "v6_authority": "the coordinator's ruling R209 of 2026-12-22T17:43Z; the changed sentences are the orchestrator's words, and no lane has graded them",
           "v6_in_force_when": "lane B's execution rev_merged_close_lane_b_a5#e2 has landed on %s; until then v5 stands" % NEW}
    doc.update({k: v for k, v in v5.items() if k not in ("schema", "scope")})
    nf = swap(v5["downgrade_statement"], FALLBACK)
    doc.update({"generator": "sp_durable/Rev/close/gen_grader_models_rev_v6.py", "downgrade_statement": nf,
                "downgrade_statement_sha256": sha(nf.encode("utf-8")), "grader_fallback_block": dict(v5["grader_fallback_block"], statement=nf)})
    shape = dict(v5["book_close_shapes"]["Rev"])
    ws = swap(shape["weakness_statement"], WEAK)
    note = "; in v6 the words naming lane B's model were changed under R209, and nothing else"
    shape.update({"shape": swap(shape["shape"], SHAPE), "weakness_statement": ws, "weakness_statement_sha256": sha(ws.encode("utf-8")),
                  "weakness_statement_derivation": shape["weakness_statement_derivation"] + note, "shape_derivation": shape["shape_derivation"] + note})
    doc["book_close_shapes"] = {"Rev": shape}
    lm = json.loads(json.dumps(v5["book_close_lane_models"]["Rev"]))
    if lm["lanes"]["B"]["model"] != OLD:
        raise SystemExit("REFUSED: v5's lane B is not on %s" % OLD)
    lm["lanes"]["B"].update({"model": NEW, "grades_by_model": {
        OLD: "attempt a4: the full grading (postcheck, final check, items 20 to 23, every named question, every row read), carried into a5 unchanged except for item 21 and what follows from it",
        NEW: "attempt a5, execution #e2: close-gate item 21 and what follows from it"}})
    doc["book_close_lane_models"] = {"Rev": lm}
    return (json.dumps(doc, ensure_ascii=False, indent=1) + "\n").encode("utf-8")


def main():
    if not ({"--write", "--check"} & set(sys.argv)):
        raise SystemExit("usage: --write | --check")
    b = build()
    have = OUT.read_bytes() if OUT.is_file() else None
    print(json.dumps({"out": str(OUT), "sha256": sha(b), "bytes": len(b)}))
    if "--check" in sys.argv:
        print("MATCH" if have == b else "MISMATCH")
        return 0 if have == b else 1
    if have is not None and have != b:
        raise SystemExit("REFUSED: %s exists with other bytes" % OUT.name)
    if have is None:
        OUT.write_bytes(b)
    return 0


if __name__ == "__main__":
    sys.exit(main())
