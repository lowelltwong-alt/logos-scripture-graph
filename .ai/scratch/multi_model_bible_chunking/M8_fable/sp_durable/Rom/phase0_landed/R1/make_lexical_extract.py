#!/usr/bin/env python3
"""Make the word-study extract of one Romans review scope from the pinned lexical products (LEXICAL_PINS).

Source and form: new in R1 (attempt rom_review_tooling_r1_a1, claude-opus-5-5, grader_fallback (OW-25)), written for the
owner's answer of 2026-12-09 (second question, SP/Rom/owner_inputs/owner_answers_2026-12-09b.md): each batched part
BOSS gets "only its parts' rows plus a word-study extract", not the wider set of files. The builder
build_review_launch.py imports extract() and writes its result for L2 (one part) and PBB (one batch) to
SP/Rom/review/extracts/lex_<scope>.jsonl, write_once; run by hand it writes one --out file, also create-only.

What it reads, and nothing else: the LEXICAL_PINS products (each digest re-measured; a drift is refused), and the plan
SP/Rom/strategy_plan_Rom.json for the scope's verses. LEXICAL_PINS, PARTS and BATCHES are read by ast (never run) from
build_review_launch.py beside this file, or from --builder (the harness's fixture-pinned copy).

The products' row format is not fixed yet. Each product is JSON lines, one object per non-blank line, LF only. Every row
must carry LEX_VERSE_KEY and LEX_WITNESS_KEY (default "ref" and "witness"); a row that lacks either is REFUSED. The verse
value is a string: `Rom.C.V`, `Rom.C.V.N` (a word position), `C:V` or `C.V`, optionally with another book's prefix;
a row of another book (a concordance entry outside Romans) falls outside every scope and is skipped, counted; any other
form is REFUSED. A row whose verse lies inside the scope (from the first part's start to the last part's end, both in
the plan, on the WEB face) is kept WHOLE, witness field included, inside one wrapper line:
  {"kind": <pin kind>, "line": <1-based line in the product>, "product": <pin path>, "row": <the row, whole>,
   "verse": "C:V", "witness_pin": <the pin's witness>}
written with json.dumps(sort_keys=True, ensure_ascii=False), sorted by (chapter, verse, product, line), LF, one trailing
LF. The same inputs give the same bytes. An extract with no row is REFUSED (a lexical layer with nothing for a scope).

WRITE SITES (E-67): run by hand, exactly the --out file, create-only (an existing file with the same bytes is a no-op,
with other bytes REFUSED). As a module, nothing: extract() returns bytes.

usage: make_lexical_extract.py --part A|B|W1..W9 --out FILE [--builder FILE]
"""
import argparse
import ast
import hashlib
import json
import re
import sys
from pathlib import Path

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent          # SP/Rom/review once installed
SP = HERE.parents[1]
LEX_VERSE_KEY = "ref"
LEX_WITNESS_KEY = "witness"
LEX_WITNESSES = ["rp", "sbl", "both"]
PIN_KEYS = {"path", "sha256", "kind", "producer", "tier", "witness"}
REF = re.compile(r"^(?:([1-3]?[A-Za-z]+)[ .])?(\d{1,3})[.:](\d{1,3})(?:[.:]\d{1,4})?$")
ROM = {"rom", "romans", "ro"}


def sha(b):
    return hashlib.sha256(b).hexdigest()


def tables(builder):
    """LEXICAL_PINS, PARTS and BATCHES, read by ast from the builder (never run)."""
    want, got = ("LEXICAL_PINS", "PARTS", "BATCHES"), {}
    for n in ast.parse(Path(builder).read_text(encoding="utf-8")).body:
        if isinstance(n, ast.Assign) and isinstance(n.targets[0], ast.Name) and n.targets[0].id in want:
            got[n.targets[0].id] = ast.literal_eval(n.value)
    if sorted(got) != sorted(want):
        raise SystemExit("REFUSED: %s does not define %s as literals" % (Path(builder).name, ", ".join(want)))
    return got


def check_pins(pins):
    """Every pin carries path, sha256, kind, producer, tier and a witness of rp, sbl or both."""
    if not pins:
        raise SystemExit("REFUSED: lexical layer not pinned: LEXICAL_PINS is empty")
    for x in pins:
        if not isinstance(x, dict) or not PIN_KEYS <= set(x):
            raise SystemExit("REFUSED: lexical layer not pinned: an entry lacks one of %s" % sorted(PIN_KEYS))
        if x["witness"] not in LEX_WITNESSES:
            raise SystemExit("REFUSED: lexical layer not pinned: %s has witness %r, not one of %s"
                             % (x["path"], x["witness"], LEX_WITNESSES))


def scope_parts(scope, parts, batches):
    if scope in batches:
        return list(batches[scope])
    if scope in parts:
        return [scope]
    raise SystemExit("REFUSED: scope %r is not a part or a batch" % scope)


def bounds(plan, members):
    by = {x["id"]: x for x in plan["parts"]}
    cv = lambda s: tuple(int(n) for n in s.split(":"))  # noqa: E731
    return cv(by[members[0]]["start"]), cv(by[members[-1]]["end"])


def parse_ref(v, where):
    """(chapter, verse) of a Romans row, None for another book's row; anything else is refused."""
    if not isinstance(v, str):
        raise SystemExit("REFUSED: %s: %s is %r, not a string" % (where, LEX_VERSE_KEY, v))
    m = REF.match(v.strip())
    if not m:
        raise SystemExit("REFUSED: %s: %s %r is not a verse this tool reads" % (where, LEX_VERSE_KEY, v))
    if m.group(1) and m.group(1).lower() not in ROM:
        return None
    return int(m.group(2)), int(m.group(3))


def extract(sp, pins, plan, scope, parts, batches):
    """Return (bytes, counts). Reads only the pinned products; refuses a drift, a CR, a row lacking either key."""
    check_pins(pins)
    members = scope_parts(scope, parts, batches)
    lo, hi = bounds(plan, members)
    keep, counts = [], {"rows_read": 0, "rows_kept": 0, "rows_other_book": 0, "products": len(pins)}
    for x in pins:
        try:
            b = (Path(sp) / x["path"]).resolve().read_bytes()   # opened by its exact path; no existence check (E-19)
        except FileNotFoundError:
            raise SystemExit("REFUSED: lexical layer not pinned: %s is missing" % x["path"])
        if sha(b) != x["sha256"]:
            raise SystemExit("REFUSED: lexical layer not pinned: %s is at %s, not its pin" % (x["path"], sha(b)[:12]))
        if b"\r" in b:
            raise SystemExit("REFUSED: CR bytes in the lexical product %s" % x["path"])
        for n, line in enumerate(b.decode("utf-8").split("\n"), 1):
            if not line.strip():
                continue
            where = "%s line %d" % (x["path"], n)
            try:
                row = json.loads(line)
            except ValueError:
                raise SystemExit("REFUSED: %s is not a JSON object" % where)
            if not isinstance(row, dict):
                raise SystemExit("REFUSED: %s is not a JSON object" % where)
            if LEX_VERSE_KEY not in row or LEX_WITNESS_KEY not in row:
                raise SystemExit("REFUSED: %s lacks the key %r or %r (LEX_VERSE_KEY, LEX_WITNESS_KEY)"
                                 % (where, LEX_VERSE_KEY, LEX_WITNESS_KEY))
            counts["rows_read"] += 1
            cv = parse_ref(row[LEX_VERSE_KEY], where)
            if cv is None:
                counts["rows_other_book"] += 1
                continue
            if lo <= cv <= hi:
                keep.append((cv, x["path"], n, {"kind": x["kind"], "line": n, "product": x["path"], "row": row,
                                                "verse": "%d:%d" % cv, "witness_pin": x["witness"]}))
    if not keep:
        raise SystemExit("REFUSED: no lexical product row falls in scope %s (%d:%d-%d:%d)" % ((scope,) + lo + hi))
    keep.sort(key=lambda k: (k[0], k[1], k[2]))
    counts["rows_kept"] = len(keep)
    counts["scope"] = scope
    counts["verses"] = "%d:%d-%d:%d" % (lo + hi)
    out = "".join(json.dumps(k[3], ensure_ascii=False, sort_keys=True) + "\n" for k in keep)
    return out.encode("utf-8"), counts


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser()
    ap.add_argument("--part", required=True, help="A, B or W1..W9")
    ap.add_argument("--out", required=True)
    ap.add_argument("--builder", default=str(HERE / "build_review_launch.py"))
    a = ap.parse_args()
    t = tables(a.builder)
    plan = json.loads((SP / "Rom" / "strategy_plan_Rom.json").read_text(encoding="utf-8"))
    data, counts = extract(SP, t["LEXICAL_PINS"], plan, a.part, t["PARTS"], t["BATCHES"])
    out = Path(a.out)
    try:
        have = out.read_bytes()     # opened by its exact path; no existence check (E-19)
    except FileNotFoundError:
        have = None
    if have is not None and have != data:
        raise SystemExit("REFUSED: %s exists with other bytes (create-only)" % out)
    if have is None:
        out.write_bytes(data)
    counts.update({"out": str(out), "sha256": sha(data), "bytes": len(data), "written": have is None})
    print(json.dumps(counts, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
