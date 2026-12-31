#!/usr/bin/env python3
"""Write one Revelation writer part's word-study extract from the installed original-language layer (OW-46 rule 1).

Built 2026-12-09 by lane rev_review_tooling_r1_a1 (claude-opus-5-5, bounded build work checked by Fable under OW-42 as
amended by OW-44 and OW-46). A Fable check lane (L2, L1F) gets its part's rows and this extract, not the wider file
set; build_review_launch.py re-makes the extract in memory and refuses the lane unless the file holds exactly these
bytes. The extract is, LF only, in this order:
  line 1   a header row (schema m8_part_word_study_extract.v1): the part, its verse range on the WEB face (copied from
           SP/Rev/strategy_plan_Rev.json; the crosswalk is offset zero throughout), every source file with its sha256
           (the two products, the manifest, the plan and this tool), the counts and line ranges, the word rows' lexeme
           keys that no lemma row carries (MEASURED; a layer fact, not repaired here) and the manifest's own witness
           digests (REPORTED from the manifest, so a lane can compare them with the witness files pinned to it);
  then     every row of rev_words.v1.jsonl whose ref lies in the range, both witnesses, byte-copied in file order;
  then     every row of rev_lemmas.v1.jsonl whose key a copied word row names in lexeme_keys, byte-copied in file order.
A copied row is the product's own line, never re-serialised, so lexicon entries stay whole and every tier and source
travels unchanged. No clock and no randomness: the same layer, plan and tool give the same bytes.
It REFUSES: a layer file or the manifest absent; a manifest that is not Rev's m8_lexical_layer_manifest.v1 or does not
name both products; a product whose sha256 differs from the manifest's; CR bytes in a product; a part the plan lacks;
a range that selects no word row; an OUTFILE that exists with other bytes (with the same bytes it is a no-op).
WRITE SITES (E-67): OUTFILE (create-only) and OUTFILE.tmp beside it, renamed into place. Nothing else.

usage: make_part_extract.py --part W1..W10 [--layer DIR] OUTFILE      (default layer: SP/Rev/lexical beside this tool)
"""
import argparse
import hashlib
import json
import os
import re
import sys
from pathlib import Path

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent          # SP/Rev/review once installed
BK = HERE.parent
WORDS, LEMMAS, MANIFEST = "rev_words.v1.jsonl", "rev_lemmas.v1.jsonl", "MANIFEST.v1.json"
PARTS = ["W1", "W2", "W3", "W4", "W5", "W6", "W7", "W8", "W9", "W10"]
REF = re.compile(r"Rev\.(\d+)\.(\d+)")
sha = lambda b: hashlib.sha256(b).hexdigest()  # noqa: E731


class Refused(Exception):
    pass


def _read(p, what):
    try:   # opened by its exact path; no existence check (E-19)
        return Path(p).read_bytes()
    except FileNotFoundError:
        raise Refused("%s is absent: %s" % (what, p))


def load_layer(layer_dir):
    """The three layer files' bytes, refused unless the manifest names both products at their on-disk digests."""
    d = Path(layer_dir)
    mb = _read(d / MANIFEST, "the layer manifest")
    try:
        man = json.loads(mb.decode("utf-8"))
    except ValueError:
        raise Refused("the layer manifest is not JSON")
    if man.get("schema") != "m8_lexical_layer_manifest.v1" or man.get("book") != "Rev":
        raise Refused("the layer manifest is not Rev's m8_lexical_layer_manifest.v1")
    want = {x.get("file"): x.get("sha256") for x in man.get("products") or [] if isinstance(x, dict)}
    out = {"manifest": (mb, man)}
    for f in (WORDS, LEMMAS):
        if not want.get(f):
            raise Refused("the layer manifest does not name %s" % f)
        b = _read(d / f, "the layer product %s" % f)
        if sha(b) != want[f]:
            raise Refused("the digest of %s differs from the manifest's (%s on disk, %s listed)"
                          % (f, sha(b)[:12], want[f][:12]))
        if b"\r" in b:
            raise Refused("CR bytes in %s" % f)
        out[f] = b
    return out


def _lines(b):
    return [x for x in b.split(b"\n") if x.strip()]


def extract_bytes(part, layer_dir, plan_path):
    if part not in PARTS:
        raise Refused("no such part %r" % part)
    lay = load_layer(layer_dir)
    pb = _read(plan_path, "the strategy plan")
    hits = [x for x in json.loads(pb.decode("utf-8"))["parts"] if x.get("id") == part]
    if len(hits) != 1:
        raise Refused("the plan names part %s %d times, not once" % (part, len(hits)))
    p = hits[0]
    s, e = [tuple(int(n) for n in p[k].split(":")) for k in ("start", "end")]
    wl, keys, refs = [], set(), {"rp": set(), "sbl": set()}
    for ln in _lines(lay[WORDS]):
        w = json.loads(ln.decode("utf-8"))
        m = REF.fullmatch(str(w.get("ref")))
        if not m:
            raise Refused("a word row has no Rev.C.V ref: %s" % str(w.get("id"))[:40])
        if s <= (int(m.group(1)), int(m.group(2))) <= e:
            wl.append(ln)
            keys.update(w.get("lexeme_keys") or [])
            refs.setdefault(str(w.get("witness")), set()).add(w["ref"])
    if not wl:
        raise Refused("no word row lies in %s-%s" % (p["start"], p["end"]))
    ll, found = [], set()
    for ln in _lines(lay[LEMMAS]):
        k = json.loads(ln.decode("utf-8")).get("key")
        if k in keys:
            ll.append(ln)
            found.add(k)
    man = lay["manifest"][1]
    head = {"schema": "m8_part_word_study_extract.v1", "book": "Rev", "part": part,
            "verse_range": {"start": "Rev.%d.%d" % s, "end": "Rev.%d.%d" % e, "plan_verses": p.get("verses"),
                            "face": "WEB face; the WEB/Greek crosswalk is offset zero throughout"},
            "sources": [{"file": WORDS, "sha256": sha(lay[WORDS])}, {"file": LEMMAS, "sha256": sha(lay[LEMMAS])},
                        {"file": MANIFEST, "sha256": sha(lay["manifest"][0])},
                        {"file": "strategy_plan_Rev.json", "sha256": sha(pb)},
                        {"file": "make_part_extract.py", "sha256": sha(Path(__file__).read_bytes())}],
            "counts": {"word_rows": len(wl), "lemma_rows": len(ll),
                       "verses_by_witness": {k: len(v) for k, v in sorted(refs.items())}},
            "lines": {"header": 1, "words": [2, 1 + len(wl)], "lemmas": [2 + len(wl), 1 + len(wl) + len(ll)]},
            "keys_without_lemma_row": {"tier": "MEASURED", "value": sorted(keys - found)},
            "layer_witnesses": {"tier": "REPORTED", "src": MANIFEST, "value": man.get("witnesses")},
            "how": "word rows whose ref lies in the range (both witnesses) and the lemma rows whose key those rows "
                   "name in lexeme_keys, each the product's own line, byte-copied in file order; header MEASURED by "
                   "make_part_extract.py"}
        # the header is the only line this tool composes; every other line is a product's own bytes
    hb = json.dumps(head, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode("utf-8")
    return b"\n".join([hb] + wl + ll) + b"\n"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--part", required=True, choices=PARTS)
    ap.add_argument("--layer", default=str(BK / "lexical"))
    ap.add_argument("outfile")
    a = ap.parse_args()
    try:
        b = extract_bytes(a.part, a.layer, BK / "strategy_plan_Rev.json")
    except Refused as x:
        print(json.dumps({"verdict": "REFUSED", "reason": str(x)}))
        return 1
    out = Path(a.outfile)
    try:
        have = out.read_bytes()
    except FileNotFoundError:
        have = None
    if have is not None:
        if have != b:
            print(json.dumps({"verdict": "REFUSED", "reason": "%s exists with other bytes" % out.name}))
            return 1
        print(json.dumps({"verdict": "NOOP", "file": str(out), "sha256": sha(b)}))
        return 0
    out.parent.mkdir(parents=True, exist_ok=True)
    tmp = out.with_name(out.name + ".tmp")
    tmp.write_bytes(b)
    os.replace(tmp, out)
    if out.read_bytes() != b:
        raise SystemExit("REFUSED: post-write check failed on %s" % out)
    head = json.loads(b.split(b"\n", 1)[0].decode("utf-8"))
    print(json.dumps({"verdict": "WRITTEN", "file": str(out), "sha256": sha(b), "bytes": len(b),
                      "counts": head["counts"], "keys_without_lemma_row": len(head["keys_without_lemma_row"]["value"])}))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
