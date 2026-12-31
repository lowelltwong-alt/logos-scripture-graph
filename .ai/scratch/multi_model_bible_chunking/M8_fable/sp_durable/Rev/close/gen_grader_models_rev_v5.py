#!/usr/bin/env python3
"""Revelation's own grader carrier, v5: grader_models.v4.json for this one book, with the three receipt texts the Fable boss
ruled untrue of Revelation replaced by the texts that ruling gives (rev_merged_close_boss_mb2_a1, carrier_texts).

Every other book keeps campaign/grader_models.v4.json, unchanged: a book reads this carrier only if its own close
parameters name it (CARRIER_REL, CARRIER_GEN_REL). Inputs are pinned by sha256; each boss text is checked against the
digest the ruling states for it. The book's lane map is kept byte for byte from v4.

usage (from anywhere): python -B gen_grader_models_rev_v5.py [--sp DIR] [--out FILE] --write | --check
  default --sp: the sp_durable folder three levels above this file (Rev/close/<this file>)
  default --out: <sp>/Rev/close/grader_models_rev.v5.json
  --check prints MATCH (exit 0) or MISMATCH (exit 1) as its last line; --write refuses an existing file with other bytes.
"""
import hashlib, json, sys
from pathlib import Path
sys.dont_write_bytecode = True
opt = lambda k, d: Path(sys.argv[sys.argv.index(k) + 1]) if k in sys.argv else d
SP = opt("--sp", Path(__file__).resolve().parents[2])
OUT = opt("--out", SP / "Rev/close/grader_models_rev.v5.json")
V4_REL, V4_SHA = "campaign/grader_models.v4.json", "0213047adbfd30215817d0fba4e106944d6cf91ded147edcb900079d2ab69435"
RULING_REL, RULING_SHA = "Rev/merged_close/boss_mb2_e1/ruling.json", "3547bcd23915e337cf6e0b62b0e30ac75eeb90ce1b8ef7e298701fe64574b736"
sha = lambda b: hashlib.sha256(b).hexdigest()


def pinned(rel, want):
    b = (SP / rel).read_bytes()
    if sha(b) != want:
        raise SystemExit("REFUSED: %s has sha256 %s, pinned %s" % (rel, sha(b), want))
    return json.loads(b.decode("utf-8"))


def build():
    v4, ct = pinned(V4_REL, V4_SHA), pinned(RULING_REL, RULING_SHA)["carrier_texts"]
    ws, sh, nf = ct["weakness_statement"], ct["shape"], ct["grader_fallback"]["no_fallback_statement"]
    for text, key in ((ws, ct["weakness_statement_sha256"]), (sh, ct["shape_sha256"]), (nf, ct["grader_fallback"]["no_fallback_statement_sha256"])):
        if sha(text.encode("utf-8")) != key:
            raise SystemExit("REFUSED: a boss text does not match the digest the ruling states for it")
    blk = ct["grader_fallback"]["block_form_if_the_tool_writes_the_block"]
    if blk.get("statement") != nf or blk.get("in_force") is not False:
        raise SystemExit("REFUSED: the ruling's block form does not carry its own no-fallback statement")
    shape = dict(v4["book_close_shapes"]["Rev"])
    old = {k: shape.get(k) for k in ("shape", "weakness_statement")}
    shape.update({"shape": sh, "weakness_statement": ws, "weakness_statement_sha256": sha(ws.encode("utf-8")),
                  "weakness_statement_derivation": "the Fable boss ruling rev_merged_close_boss_mb2_a1, carrier_texts.weakness_statement, word for word; it replaces OW-33's statement with its one book name replaced, which said both lanes run on the one fallback model family (OW-25), untrue of Revelation under OW-42 and OW-44",
                  "shape_derivation": "the same ruling, carrier_texts.shape, word for word; it replaces a shape that said the pair runs on the carrier's grader model",
                  "texts_source": {"path": "sp_durable/" + RULING_REL, "sha256": RULING_SHA}})
    doc = {"schema": "m8_grader_models.rev.v5", "scope": "Revelation only; every other book keeps grader_models.v4.json, unchanged",
           "v5_derived_from": {"path": "sp_durable/" + V4_REL, "sha256": V4_SHA},
           "v5_what_changed": ["fallback_in_force false for this book: OW-42 superseded OW-25 for Revelation, and OW-44 rule 1 makes each check one Fable and one Opus blind lane",
                               "downgrade_statement: the boss's no-fallback statement in place of the OW-25 downgrade statement, which is not true of this book",
                               "grader_fallback_block: the block the completion receipt carries for this book (in_force false, model null, replaces null, the statement)",
                               "book_close_shapes.Rev: shape and weakness_statement replaced by the boss's texts",
                               "book_close_lane_models.Rev: kept byte for byte from v4"],
           "replaced_texts_were": {"downgrade_statement_sha256": v4["downgrade_statement_sha256"], "book_close_shapes.Rev.shape": old["shape"],
                                   "book_close_shapes.Rev.weakness_statement": old["weakness_statement"]},
           "generator": "sp_durable/Rev/close/gen_grader_models_rev_v5.py",
           "authority": v4.get("authority"), "effective_from": v4.get("effective_from"), "limit": v4.get("limit"),
           "ow13_grader_model": v4["ow13_grader_model"], "declared_fallback_model": v4["declared_fallback_model"],
           "fallback_in_force": False, "downgrade_statement": nf, "downgrade_statement_sha256": sha(nf.encode("utf-8")),
           "grader_fallback_block": {"in_force": False, "model": None, "replaces": None, "statement": nf},
           "receipt_rule": "A completion receipt of Revelation carries grader_fallback = grader_fallback_block with this carrier's path and digest; the statement byte-equal to this carrier's downgrade_statement.",
           "book_close_shapes": {"Rev": shape}, "book_close_lane_models": {"Rev": v4["book_close_lane_models"]["Rev"]}}
    if json.dumps(doc["book_close_lane_models"]["Rev"], sort_keys=True) != json.dumps(v4["book_close_lane_models"]["Rev"], sort_keys=True):
        raise SystemExit("REFUSED: the lane map changed")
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
