#!/usr/bin/env python3
"""make_review_products.py - re-key the Romans original-language layer by verse, for the Romans review round.

Written by the Romans orchestrator (claude-fable-5-2, 2026-12-09), to be checked by two blind lanes before any use.

WHY. The installed layer tool (SP/Rev/lexical/lexical_layer.py, run with --book Rom) writes two products: rom_words
(one row per word, with `ref` and `witness`) and rom_lemmas (one row per lexeme key, with no verse). The Romans review
tooling pins one product per kind in LEXICAL_PINS (lemma, parsing, concordance_by_lemma), and its extract tool
(SP/Rom/review/make_lexical_extract.py) keeps a row only by its `ref` and refuses a row without `ref` or `witness`.
This tool makes the three verse-keyed products from the two built ones. It adds no fact and drops none:

  rom_parsing.v1.jsonl   one row per word of rom_words: id, ref, witness, index, token and the PARSING fields.
  rom_lemma.v1.jsonl     one row per word of rom_words: id, ref, witness, index, token and the LEMMA fields.
                         Every field of a rom_words row is in one of the two (the shared five are in both);
                         the split is asserted field by field against FIELDS and OPTIONAL below (OPTIONAL fields
                         sit on some rows only), and an undeclared or missing field is refused.
  rom_concordance_by_lemma.v1.jsonl
                         one row per (part, lexeme key): the WHOLE rom_lemmas row for that key, placed at the first
                         verse of the part where a word carries that key, with every (ref, witness, id) of the part
                         that carries it. A key met in three parts has three rows, so a part's extract is complete
                         on its own. `witness` is rp or sbl when the part's words carrying the key are all of one
                         witness, else both. A word key with no rom_lemmas row is refused.

Every value is copied whole, tier fields included. Nothing is typed here: no Greek, no gloss, no count.
Parts and their verse bounds are read through make_lexical_extract's own functions (tables, bounds), never re-derived.

usage: make_review_products.py --products DIR --review DIR --out DIR [--check]
  --products  folder holding rom_words.v1.jsonl, rom_lemmas.v1.jsonl and MANIFEST.v1.json (each product's sha256 must
              equal its MANIFEST entry)
  --review    folder holding make_lexical_extract.py and build_review_launch.py (SP/Rom/review)
  --out       folder for the three products and REVIEW_PRODUCTS_MANIFEST.v1.json (create-only: an existing file with
              other bytes is refused; with --check nothing is written and MATCH or DIFFERS is printed per file)
"""
import argparse
import hashlib
import importlib.util
import json
import sys
from pathlib import Path

sys.dont_write_bytecode = True
SHARED = ["id", "ref", "witness", "index", "token"]
FIELDS = {"parsing": ["aligned", "parse_code", "parse_decoded", "twin"],
          "lemma": ["edition_word", "strongs", "lemma", "lexeme_keys"]}
OPTIONAL = {"parsing": ["alternative_parses"], "lemma": ["contested_keys"]}   # present on some rows only (measured)
OUT_NAMES = {"parsing": "rom_parsing.v1.jsonl", "lemma": "rom_lemma.v1.jsonl",
             "concordance_by_lemma": "rom_concordance_by_lemma.v1.jsonl"}
sha = lambda b: hashlib.sha256(b).hexdigest()  # noqa: E731
dump = lambda o: json.dumps(o, ensure_ascii=False, sort_keys=True) + "\n"  # noqa: E731


def stop(msg):
    raise SystemExit("REFUSED: " + msg)


def load_mle(review):
    spec = importlib.util.spec_from_file_location("make_lexical_extract", str(Path(review) / "make_lexical_extract.py"))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def read_product(pdir, name, man):
    b = (pdir / name).read_bytes()
    hits = [x["sha256"] for x in man.get("products", []) if isinstance(x, dict) and x.get("file") == name]
    if len(hits) != 1:
        stop("MANIFEST.v1.json names %d sha256 entries for %s, not one" % (len(hits), name))
    want = hits[0]
    if sha(b) != want:
        stop("%s is at %s, not its MANIFEST digest" % (name, sha(b)[:12]))
    if b"\r" in b:
        stop("CR bytes in %s" % name)
    return b, [json.loads(ln) for ln in b.decode("utf-8").split("\n") if ln.strip()]


def build(pdir, review):
    mle = load_mle(review)
    man_b = (pdir / "MANIFEST.v1.json").read_bytes()
    man = json.loads(man_b)
    wb, words = read_product(pdir, "rom_words.v1.jsonl", man)
    lb, lemmas = read_product(pdir, "rom_lemmas.v1.jsonl", man)
    need = set(SHARED) | set(FIELDS["parsing"]) | set(FIELDS["lemma"])
    known = need | set(OPTIONAL["parsing"]) | set(OPTIONAL["lemma"])
    by_key = {}
    for r in lemmas:
        if r["key"] in by_key:
            stop("rom_lemmas carries the key %s twice" % r["key"])
        by_key[r["key"]] = r
    t = mle.tables(str(Path(review) / "build_review_launch.py"))
    plan = json.loads((Path(review).parent / "strategy_plan_Rom.json").read_text(encoding="utf-8"))
    parts = list(t["PARTS"])
    bnds = {p: mle.bounds(plan, [p]) for p in parts}
    out = {"parsing": [], "lemma": []}
    conc = {}                                     # (part, key) -> {"first": (cv, order), "uses": [...], "wits": set}
    for n, w in enumerate(words):
        if not need <= set(w) <= known:
            stop("rom_words row %d: fields missing %s, undeclared %s" % (n + 1, sorted(need - set(w)), sorted(set(w) - known)))
        for kind in ("parsing", "lemma"):
            out[kind].append(dump({k: w[k] for k in SHARED + FIELDS[kind] + OPTIONAL[kind] if k in w}))
        cv = mle.parse_ref(w["ref"], "rom_words row %d" % (n + 1))
        if cv is None:
            stop("rom_words row %d is not a Romans verse: %r" % (n + 1, w["ref"]))
        home = [p for p in parts if bnds[p][0] <= cv <= bnds[p][1]]
        if len(home) != 1:
            stop("verse %s lies in %d parts" % (w["ref"], len(home)))
        if not isinstance(w["lexeme_keys"], list):
            stop("rom_words row %d: lexeme_keys is not a list" % (n + 1))
        for key in w["lexeme_keys"]:
            if key not in by_key:
                stop("rom_words row %d carries the key %s, which rom_lemmas lacks" % (n + 1, key))
            c = conc.setdefault((home[0], key), {"first": (cv, n), "ref": w["ref"], "uses": [], "wits": set()})
            if (cv, n) < c["first"]:
                c["first"], c["ref"] = (cv, n), w["ref"]
            c["uses"].append({"ref": w["ref"], "witness": w["witness"], "id": w["id"]})
            c["wits"].add(w["witness"])
    rows = []
    for (part, key), c in conc.items():
        wit = "both" if len(c["wits"]) > 1 else sorted(c["wits"])[0]
        rows.append((parts.index(part), c["first"][0], key,
                     dump({"ref": c["ref"], "witness": wit, "key": key, "part": part, "lemma_row": by_key[key],
                           "uses_in_part": c["uses"]})))
    rows.sort(key=lambda r: r[:3])
    data = {"parsing": "".join(out["parsing"]).encode("utf-8"), "lemma": "".join(out["lemma"]).encode("utf-8"),
            "concordance_by_lemma": "".join(r[3] for r in rows).encode("utf-8")}
    keys_used = {k for (_, k) in conc}
    rec = {"schema": "m8_rom_review_products.v1", "tool_sha256": sha(Path(__file__).read_bytes()),
           "source": {"MANIFEST.v1.json": sha(man_b), "rom_words.v1.jsonl": sha(wb), "rom_lemmas.v1.jsonl": sha(lb),
                      "built_by": man.get("built_by")},
           "counts": {"tier": "MEASURED", "words": len(words), "lemma_rows": len(lemmas), "keys_used": len(keys_used),
                      "lemma_rows_never_used_by_a_word": len(set(by_key) - keys_used),
                      "concordance_rows": len(rows), "parts": {p: sum(1 for (q, _) in conc if q == p) for p in parts}},
           "products": {OUT_NAMES[k]: {"kind": k, "sha256": sha(v), "bytes": len(v), "rows": v.count(b"\n")}
                        for k, v in data.items()},
           "tiers": "every field keeps the tier its producer (the layer tool) gave it; this tool adds no claim"}
    files = {OUT_NAMES[k]: v for k, v in data.items()}
    files["REVIEW_PRODUCTS_MANIFEST.v1.json"] = (json.dumps(rec, indent=1, ensure_ascii=False, sort_keys=True) + "\n").encode("utf-8")
    return files


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser()
    ap.add_argument("--products", required=True)
    ap.add_argument("--review", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--check", action="store_true")
    a = ap.parse_args()
    files = build(Path(a.products), Path(a.review))
    out = Path(a.out)
    res = {}
    for name, b in files.items():
        try:
            have = (out / name).read_bytes()
        except FileNotFoundError:
            have = None
        if a.check:
            res[name] = "MATCH" if have == b else "DIFFERS"
            continue
        if have is not None and have != b:
            stop("%s exists with other bytes (create-only)" % (out / name))
        if have is None:
            out.mkdir(parents=True, exist_ok=True)
            with open(out / name, "xb") as fh:
                fh.write(b)
        res[name] = sha(b)
    print(json.dumps(res, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main())
