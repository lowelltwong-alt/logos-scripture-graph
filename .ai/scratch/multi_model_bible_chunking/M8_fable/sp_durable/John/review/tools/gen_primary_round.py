#!/usr/bin/env python3
"""Build the John primary-review (lens) round inputs from the bytes: the cluster plan and one scoped extract per cluster.

Ported 2026-12-07 from the 1Cor round (1Cor/review_clusters.json rule, widened from 8 to 12 rows because John has 153
rows; the lens design is John strategy section 11: two blind lanes plus the ORIGINAL_LANGUAGE_OR_VERSIONAL lane).
A scoped extract is a token-economy device (owner direction 2026-12-06): it copies, byte for byte, the cluster's rows,
its two neighbour rows, and for every verse of the cluster window (the cluster's verses plus 2 on each side) the WEB, RP
and SBLGNT lines and the mark-layer facts, plus the device-inventory formula hits in the window. It adds no judgment.
Each copied value is MEASURED from the pinned files; the extract records each source's sha256.

usage: gen_primary_round.py --sp SP --rows REL --out DIR      (writes DIR/review_clusters.json and
                                                               DIR/review/primaries/extracts/*.json, the book layout)
       gen_primary_round.py --sp SP --rows REL --check SP/John (rebuilds in memory and compares bytes; exit 1 on a diff)
"""
import argparse
import hashlib
import json
import math
import re
import sys
from pathlib import Path

sys.dont_write_bytecode = True
CAP = 12
WINDOW = 2
RULE = ("contiguous book-order clusters of at most %d rows that never span a writer part; within a part the sizes are "
        "ceil(n/%d) clusters, each cut placed on the parent seam nearest the even-split point that keeps every cluster "
        "at or under the cap (the even-split point itself only when no parent seam qualifies)" % (CAP, CAP))
LENSES = ["LF", "CR", "OL"]
sha = lambda b: hashlib.sha256(b).hexdigest()  # noqa: E731


def dump(obj):
    return (json.dumps(obj, ensure_ascii=False, indent=1) + "\n").encode("utf-8")


def key(ref):
    _, c, v = ref.split(".")
    return int(c), int(v)


def build(sp, rows_rel):
    bk = sp / "John"
    sys.path.insert(0, str(bk / "tools"))
    import john_lib  # noqa: E402
    srcs = {}

    def rd(rel):
        b = (sp / rel).read_bytes()
        srcs[rel] = sha(b)
        return b

    lines = rd(rows_rel).decode("utf-8").splitlines()
    rows = [json.loads(x) for x in lines]
    plan = json.loads(rd("John/strategy_plan_John.json"))
    marks = json.loads(rd("John/pmarks_John.json"))
    inv = json.loads(rd("John/john_device_inventory.json"))
    for rel in ("John/John_rp.txt", "John/John_sbl.txt", "John/John_web_clean.txt"):
        rd(rel)
    wit = john_lib.load_witnesses()
    order = sorted(wit["web"])
    pos = {k: i for i, k in enumerate(order)}
    last = {}
    for c, v in order:
        last[c] = max(last.get(c, 0), v)

    # clusters
    parts, cur = [], None
    for i, r in enumerate(rows):
        if cur is None or r["writer_part"] != cur[0]:
            cur = (r["writer_part"], [])
            parts.append(cur)
        cur[1].append(i)
    clusters = []
    for part, idx in parts:
        n_all = len(idx)
        k = math.ceil(n_all / CAP)
        # parent seams inside the part (local offsets where the row opens a new parent)
        seams = [j for j in range(1, n_all) if rows[idx[j]]["parent_collection"] != rows[idx[j - 1]]["parent_collection"]]
        cuts, prev = [], 0
        for j in range(1, k):
            ideal = round(j * n_all / k)
            rest = k - j
            ok = [s for s in seams if s > prev and s - prev <= CAP and n_all - s <= rest * CAP]
            cut = min(ok, key=lambda s: (abs(s - ideal), s)) if ok else ideal
            cuts.append(cut)
            prev = cut
        bounds = [0] + cuts + [n_all]
        for j in range(k):
            sel = idx[bounds[j]:bounds[j + 1]]
            clusters.append({"id": "c%02d" % (len(clusters) + 1), "part": part, "rows": len(sel),
                             "row_ids": [rows[i]["decision_id"] for i in sel], "line_indices": sel,
                             "span": rows[sel[0]]["span"].split("-")[0] + "-" + rows[sel[-1]]["span"].split("-")[1]})

    # scrutiny targets -> clusters (overlap on the WEB face)
    def trange(t):
        m = re.match(r"(\d+)(?::(\d+))?-(\d+)(?::(\d+))?", t)
        c1, v1, x, v2 = m.groups()
        c1 = int(c1)
        if v1 is None:
            return (c1, 1), (int(x), last[int(x)])
        if v2 is None:
            return (c1, int(v1)), (c1, int(x))
        return (c1, int(v1)), (int(x), int(v2))

    for c in clusters:
        a, b = (key(x) for x in c["span"].split("-"))
        c["scrutiny_targets"] = []
        for t in plan["scrutiny_targets"]:
            ta, tb = trange(t["target"])
            if pos[ta] <= pos[b] and pos[a] <= pos[tb]:
                c["scrutiny_targets"].append(t["target"])

    mid_rp = marks["rp_paragraph_midverse"]
    web_mid = {}
    for x in marks["web_paragraph_midverse"]:
        web_mid[x] = web_mid.get(x, 0) + 1
    sets = {k: set(marks[k]) for k in ("rp_paragraph_starts", "web_paragraph_starts", "rp_sbl_differences",
                                       "sbl_absent_verses", "rp_pa_alternate_verses")}
    extracts = {}
    for c in clusters:
        a, b = (key(x) for x in c["span"].split("-"))
        lo, hi = max(0, pos[a] - WINDOW), min(len(order) - 1, pos[b] + WINDOW)
        win = order[lo:hi + 1]
        wset = {"John.%d.%d" % k for k in win}
        verses = []
        for k in win:
            ref = "John.%d.%d" % k
            verses.append({
                "ref": ref, "in_cluster": pos[a] <= pos[k] <= pos[b],
                "web": wit["web"].get(k), "rp": wit["rp"].get(k), "sbl": wit["sbl"].get(k),
                "marks": {"rp_pilcrow_start": ref in sets["rp_paragraph_starts"],
                          "rp_pilcrow_midverse_offset": mid_rp.get(ref),
                          "web_paragraph_start": ref in sets["web_paragraph_starts"],
                          "web_paragraph_midverse_count": web_mid.get(ref, 0),
                          "sbl_variant_signs": marks["sbl_variant_sites"].get(ref),
                          "rp_sbl_differ": ref in sets["rp_sbl_differences"],
                          "sbl_absent": ref in sets["sbl_absent_verses"],
                          "rp_pa_alternate_zone": ref in sets["rp_pa_alternate_verses"],
                          "web_footnotes": marks["web_footnote_verses"].get(ref, 0)}})
        dev = []
        for name, f in inv["formulae"].items():
            vr = [v for v in f.get("verses_rp") or [] if v in wset]
            vs = [v for v in f.get("verses_sbl") or [] if v in wset]
            if vr or vs:
                dev.append({"formula": name, "family": f.get("family"), "gloss": f.get("gloss"),
                            "verses_rp": vr, "verses_sbl": vs,
                            "positions_rp": {v: (f.get("positions_rp") or {}).get(v) for v in vr}})
        i0, i1 = c["line_indices"][0], c["line_indices"][-1]

        def nb(i):
            if i < 0 or i >= len(rows):
                return None
            r = rows[i]
            return {"line_index": i, "decision_id": r["decision_id"], "span": r["span"],
                    "parent_collection": r["parent_collection"], "unit_type": r["unit_type"],
                    "boundary_rationale": r["boundary_rationale"]}

        extracts[c["id"]] = {
            "schema": "m8_john_primary_extract.v1", "book": "John", "cluster": c["id"], "part": c["part"],
            "span": c["span"], "window": "John.%d.%d-John.%d.%d" % (win[0] + win[-1]),
            "what": "a byte copy of the inputs this cluster's lanes need; every value is copied, none is judged",
            "sources": [{"path": k, "sha256": v} for k, v in sorted(srcs.items())],
            "rows": [{"line_index": i, "line_sha256": sha(lines[i].encode("utf-8")), "row": rows[i]}
                     for i in c["line_indices"]],
            "neighbours": {"before": nb(i0 - 1), "after": nb(i1 + 1)},
            "verses": verses, "device_formula_hits": dev,
            "marks_tally": marks["tally"]}
    plan_out = {"schema": "m8_john_review_clusters.v1", "built": "pre-primaries cluster plan (John strategy section 11: "
                "two blind lanes LF and CR plus the ORIGINAL_LANGUAGE_OR_VERSIONAL lane OL on every cluster; every role "
                "on claude-opus-5-5 per OW-25)", "rule": RULE, "lenses": LENSES,
                "rows_file": {"path": rows_rel, "sha256": srcs[rows_rel]}, "rows_total": len(rows),
                "clusters_total": len(clusters), "window_verses_each_side": WINDOW, "clusters": clusters}
    return plan_out, extracts


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--sp", required=True)
    ap.add_argument("--rows", required=True)
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--out")
    g.add_argument("--check")
    a = ap.parse_args()
    plan, ex = build(Path(a.sp), a.rows)
    files = {"review_clusters.json": dump(plan)}
    for cid, e in ex.items():
        files["review/primaries/extracts/extract_%s.json" % cid] = dump(e)
    if a.out:
        out = Path(a.out)
        (out / "review" / "primaries" / "extracts").mkdir(parents=True, exist_ok=True)
        for name, b in files.items():
            p = out / name
            if p.exists() and p.read_bytes() != b:
                raise SystemExit("REFUSED: %s exists with other bytes" % p)
            p.write_bytes(b)
    else:
        bad = [n for n, b in files.items() if not (Path(a.check) / n).exists() or (Path(a.check) / n).read_bytes() != b]
        if bad:
            print(json.dumps({"check": "DIFF", "files": bad}))
            return 1
    print(json.dumps({"clusters": plan["clusters_total"], "rows": plan["rows_total"],
                      "sizes": [c["rows"] for c in plan["clusters"]],
                      "files": {n: [len(b), sha(b)[:12]] for n, b in files.items()}}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
