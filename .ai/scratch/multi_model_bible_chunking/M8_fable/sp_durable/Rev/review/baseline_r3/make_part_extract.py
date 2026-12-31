#!/usr/bin/env python3
"""Write one Revelation writer part's word-study extract from the installed original-language layer (OW-47 rule 4).

Built 2026-12-09 by lane rev_review_tooling_r1_a1 (claude-opus-5-5) under OW-46; reviewed and revised the same day by
lane rev_review_tooling_r2_a1 (claude-opus-5-5, bounded build work checked by Fable under OW-42 as amended by OW-44)
under OW-47, which keeps the full input set of Revelation's Fable review lanes and adds this extract to it: L2, PB and
PB2 always, L1F once the layer is installed. build_review_launch.py re-makes the extract in memory and refuses the
lane unless the file holds exactly these bytes. The extract is, LF only, in this order:
  line 1   a header row (schema m8_part_word_study_extract.v1): the part, its verse range on the WEB face (copied from
           SP/Rev/strategy_plan_Rev.json; the crosswalk is offset zero throughout), every source file with its sha256
           (the two products, the manifest, the plan, this tool and the witness files the manifest names), the counts
           and line ranges, the word rows' keys that no lemma row carries (MEASURED; a layer fact, not repaired
           here), the manifest's own witness digests (REPORTED from the manifest) and the witness check (MEASURED: each
           witness file the manifest names with a digest, read from the plan's folder, at that digest);
  then     every row of rev_words.v1.jsonl whose ref lies in the range, both witnesses, byte-copied in file order;
  then     every row of rev_lemmas.v1.jsonl whose key a copied word row names, byte-copied in file order. A word row's
           keys are every key the layer's manifest gives it (WORD_KEY_FIELDS): its lexeme_keys and its contested_keys
           (manifest normalisation G1: an SBLGNT token under the cross-witness guard has lexeme_keys empty and
           contested_keys holding both candidate numbers). Fix-up round 1, lane rev_review_tooling_r2r_a1 (check R2A2
           F1): R2's tool followed lexeme_keys only and so dropped lemma rows reached only through contested_keys.
A copied row is the product's own line, never re-serialised, so lexicon entries stay whole and every tier and source
travels unchanged. No clock and no randomness: the same layer, plan and tool give the same bytes.
It REFUSES: a layer file or the manifest absent (an absent manifest raises LayerAbsent: the layer is not installed); a
manifest that is not Rev's m8_lexical_layer_manifest.v1 or does not name both products; a product whose sha256 differs
from the manifest's; CR bytes in a product; a witness file the manifest names with a digest (under `witnesses`, or for
Rev under `book_table`) that is absent, is not a bare file name, or whose sha256 differs from that digest (lane R2); a
word row whose key fields are not lists of key strings, or that carries a *_keys field this tool does not follow
(lane R2R); a part the plan lacks; a range that selects no word row; an OUTFILE that exists with other bytes (with the same bytes it
is a no-op).
WRITE SITES (E-67): OUTFILE (create-only) and OUTFILE.tmp beside it, renamed into place. Nothing else.

usage: make_part_extract.py --part W1..W10 [--layer DIR] OUTFILE      (default layer: SP/Rev/lexical beside this tool;
       the plan and the witness files are read from SP/Rev)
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
WORD_KEY_FIELDS = ("lexeme_keys", "contested_keys")   # every key field the manifest defines for a word (lane R2R)
REF = re.compile(r"Rev\.(\d+)\.(\d+)")
sha = lambda b: hashlib.sha256(b).hexdigest()  # noqa: E731


class Refused(Exception):
    pass


class LayerAbsent(Refused):
    """The layer manifest is absent: the layer is not installed (build_review_launch.py's L1F then works without it)."""


def _read(p, what):
    try:   # opened by its exact path; no existence check (E-19)
        return Path(p).read_bytes()
    except FileNotFoundError:
        raise Refused("%s is absent: %s" % (what, p))


def load_layer(layer_dir):
    """The three layer files' bytes, refused unless the manifest names both products at their on-disk digests."""
    d = Path(layer_dir)
    try:   # opened by its exact path; no existence check (E-19)
        mb = (d / MANIFEST).read_bytes()
    except FileNotFoundError:
        raise LayerAbsent("the layer manifest is absent: %s" % (d / MANIFEST))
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


def check_witnesses(man, witness_dir):
    """Lane R2: every digest the manifest gives a Rev witness file, compared with the file's raw bytes on disk."""
    wit = man.get("witnesses") if isinstance(man.get("witnesses"), dict) else {}
    files = {k: v.get("file") for k, v in wit.items() if isinstance(v, dict) and v.get("file")}
    named = []
    for k in sorted(wit):
        for fld in ("sha256_raw", "sha256"):
            if isinstance(wit[k], dict) and wit[k].get(fld):
                if not files.get(k):
                    raise Refused("the manifest gives witness %s a digest but names no file for it" % k)
                named.append((k, "witnesses.%s.%s" % (k, fld), wit[k][fld]))
    bt = (man.get("book_table") or {}).get("books") or {}
    for k, dg in sorted(((bt.get("Rev") or {}).get("witness_sha256") or {}).items()):
        if dg:
            if not files.get(k):
                raise Refused("the manifest's book_table gives witness %s a digest but names no file for it" % k)
            named.append((k, "book_table.books.Rev.witness_sha256.%s" % k, dg))
    disk = {}
    for k, fld, dg in named:
        f = files[k]
        if not isinstance(f, str) or Path(f).name != f or f in (".", ".."):
            raise Refused("the manifest names witness %s by %r, not a bare file name" % (k, f))
        if f not in disk:
            disk[f] = sha(_read(Path(witness_dir) / f, "the witness file %s that the manifest names" % f))
        if disk[f] != dg:
            raise Refused("the digest of witness %s differs from the manifest's %s (%s on disk, %s listed)"
                          % (f, fld, disk[f][:12], str(dg)[:12]))
    return [{"witness": k, "file": files[k], "sha256": disk[files[k]],
             "equal_to": [fld for kk, fld, _ in named if kk == k]} for k in sorted({k for k, _, _ in named})]


def word_keys(w):
    """Lane R2R (check R2A2 F1): every key the layer's manifest gives a word row, its lexeme_keys and its
    contested_keys (manifest normalisation G1), in that order. A *_keys field this tool does not follow is refused."""
    extra = sorted(k for k in w if k.endswith("_keys") and k not in WORD_KEY_FIELDS)
    if extra:
        raise Refused("word row %s carries key field(s) %s that this tool does not follow" % (str(w.get("id"))[:40], extra))
    out = []
    for f in WORD_KEY_FIELDS:
        v = w.get(f)
        if v is None:
            continue
        if not isinstance(v, list) or not all(isinstance(k, str) and k for k in v):
            raise Refused("word row %s: %s is not a list of key strings" % (str(w.get("id"))[:40], f))
        out += v
    return out


def _lines(b):
    return [x for x in b.split(b"\n") if x.strip()]


def extract_bytes(part, layer_dir, plan_path, witness_dir=None):
    """The part's extract bytes; the witness files are read from witness_dir (default: the plan's folder, SP/Rev)."""
    if part not in PARTS:
        raise Refused("no such part %r" % part)
    lay = load_layer(layer_dir)
    wchk = check_witnesses(lay["manifest"][1], Path(plan_path).parent if witness_dir is None else witness_dir)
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
            keys.update(word_keys(w))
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
                        {"file": "make_part_extract.py", "sha256": sha(Path(__file__).read_bytes())}]
                       + [{"file": w["file"], "sha256": w["sha256"]} for w in wchk],
            "counts": {"word_rows": len(wl), "lemma_rows": len(ll),
                       "verses_by_witness": {k: len(v) for k, v in sorted(refs.items())}},
            "lines": {"header": 1, "words": [2, 1 + len(wl)], "lemmas": [2 + len(wl), 1 + len(wl) + len(ll)]},
            "keys_without_lemma_row": {"tier": "MEASURED", "value": sorted(keys - found)},
            "layer_witnesses": {"tier": "REPORTED", "src": MANIFEST, "value": man.get("witnesses")},
            "witness_check": {"tier": "MEASURED", "how": "sha256 of each witness file the manifest names with a "
                              "digest, read from the plan's folder, equal to every digest the manifest gives it",
                              "value": wchk},
            "how": "word rows whose ref lies in the range (both witnesses) and the lemma rows whose key those rows "
                   "name in lexeme_keys or contested_keys (every key the layer's manifest gives a word, its "
                   "normalisation G1), each the product's own line, byte-copied in file order; header MEASURED by "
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
