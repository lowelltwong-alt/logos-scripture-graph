"""Compare the two blind readers of Acts: verdicts, closeness, and the divisions each drew before it saw the rows. Counts only; settles nothing.
usage: compare_readers.py REVIEW_S REVIEW_F ROWS OUT.json
v2: refuses when a lane's S files are not found (v1 counted nothing and printed zeros)."""
import collections, json, re, sys
from pathlib import Path
A, B, rows = (Path(x) for x in sys.argv[1:4]); L = lambda p: json.loads(p.read_text(encoding="utf-8")); a, b = L(A), L(B); R = [json.loads(l) for l in rows.read_text(encoding="utf-8").split("\n") if l.strip()]
if not a["rows_sha256"] == b["rows_sha256"]: sys.exit("REFUSED: the two read different rows")
X, Y = ({r["decision_id"]: r for r in j["rows"]} for j in (a, b)); sp = lambda i: X[i]["span"].replace("Acts.", "").replace(".", ":")
if [r["decision_id"] for r in R] != list(X) or list(X) != list(Y): sys.exit("REFUSED: rows differ")
o = {"schema": "acts_reader_comparison.v1", "rows": len(R), "sonnet": A.name, "fable": B.name, "rows_sha256": a["rows_sha256"]}
o["verdicts_differ"] = [{"id": i, "span": sp(i), "sonnet": X[i]["verdict"], "fable": Y[i]["verdict"], "sonnet_closeness": X[i]["closeness"], "fable_closeness": Y[i]["closeness"]} for i in X if X[i]["verdict"] != Y[i]["verdict"]]
o["closeness_table"] = {"%s / %s" % k: n for k, n in sorted(collections.Counter((X[i]["closeness"], Y[i]["closeness"]) for i in X).items())}
vc = lambda Z: {i for i in Z if Z[i]["closeness"] == "very close"}; p, q = vc(X), vc(Y); o["very_close"] = {"sonnet": len(p), "fable": len(q), "both": [sp(i) for i in X if i in p & q], "sonnet_only": [sp(i) for i in X if i in p - q], "fable_only": [sp(i) for i in X if i in q - p]}
o["very_close_for_one_clear_for_the_other"] = [{"span": sp(i), "sonnet": X[i]["closeness"], "fable": Y[i]["closeness"]} for i in X if {X[i]["closeness"], Y[i]["closeness"]} == {"clear", "very close"}]
D = Path(A).parent.parent
def own(who, lanes):  # a reader's own divisions, from its S files, packets 1-12 and the joins
    cut, uns = set(), set()
    fs = {l: sorted((D / who / l).glob("S[0-9][0-9].json")) for l in lanes}
    if not all(fs.values()): sys.exit("REFUSED: no division files for %s under %s; REVIEW_S and REVIEW_F must stand in decision_trail/readers/RS and RF" % ([l for l in lanes if not fs[l]], D / who))
    for f in (x for l in lanes for x in fs[l]): j = L(f); cut |= {z.split("/")[1] for z in j["seams"]}; uns |= {z.split("/")[1] for z in j["unsure"]}
    return cut, uns
ours = [r["span"].split("-")[0][5:].replace(".", ":") for r in R][1:]; n = lambda v: re.sub(r"[ab]$", "", v)
(sc, su), (fc, fu) = own("RS", ("S1", "S2", "S3")), own("RF", ("F1", "F2", "F3")); sc, su, fc, fu = ({n(v) for v in z} for z in (sc, su, fc, fu)); key = lambda v: tuple(map(int, v.split(":")))
o["own_divisions"] = {"our_boundaries": len(ours), "sonnet_cut": sum(v in sc for v in ours), "fable_cut": sum(v in fc for v in ours), "both_cut": sum(v in sc and v in fc for v in ours), "neither_cut": [v for v in ours if v not in sc and v not in fc], "only_sonnet_did_not_cut": [v for v in ours if v in fc and v not in sc], "only_fable_did_not_cut": [v for v in ours if v in sc and v not in fc],
    "of_those_fable_listed_as_unsure": [v for v in ours if v not in fc and v in fu], "fable_neither_cut_nor_unsure": [v for v in ours if v not in fc and v not in fu], "cuts_we_do_not_have": {"sonnet": sorted(sc - set(ours) - {"1:1"}, key=key), "fable": sorted(fc - set(ours) - {"1:1"}, key=key)}}
W_ = o["own_divisions"]; W_["breaks_neither_drew"] = [{"at": v, "sonnet_unsure": v in su, "fable_unsure": v in fu} for v in W_["neither_cut"]]          # the parent's first list
W_["breaks_both_drew_and_we_lack"] = sorted((sc & fc) - set(ours) - {"1:1"}, key=key)                                                              # the parent's second list
Path(sys.argv[4]).write_bytes((json.dumps(o, ensure_ascii=False, indent=1) + "\n").encode("utf-8")) if not Path(sys.argv[4]).exists() else sys.exit("REFUSED: exists")
print(json.dumps(o, ensure_ascii=False))
