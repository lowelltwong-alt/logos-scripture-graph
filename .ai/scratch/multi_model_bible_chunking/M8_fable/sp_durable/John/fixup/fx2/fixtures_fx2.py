#!/usr/bin/env python3
"""Fixtures for the John FIXUP-2 licence and lander (2026-11-17). Read-only on SP; writes only under SCRATCH_DIR.
  1. licence map shape: 73 pairs, kinds and per-part counts as measured when the map was drafted;
  2. check(): a positive and a negative vector for every kind, built from real pinned rows;
  3. the lander's gate battery on the UNCHANGED pinned rows: suite, role_tokens, ngram7, tiling and all nine part
     validators GREEN, and the sweep opens exactly the 99 baseline row_defect hits (cor 6 among them), 0 others;
  4. TF-6 scope: on the unchanged pinned rows with scope [W4], the sweep opens exactly W4's baseline row_defect
     hits and no cor hit (the 6 cor hits sit on W6 rows); with scope [W6], the 6 cor hits are open.
usage: fixtures_fx2.py SCRATCH_DIR
"""
import json
import sys
from collections import Counter
from pathlib import Path

sys.dont_write_bytecode = True
sys.stdout.reconfigure(encoding="utf-8")
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import fx2_licence as L  # noqa: E402
import land_fixup2 as LD  # noqa: E402

res = []


def t(name, cond):
    res.append((name, bool(cond)))


lic = L.licence()
R = L.rows()
t("pairs 73", len(lic) == 73)
t("kinds", dict(Counter(v["kind"] for v in lic.values())) ==
  {"spans": 59, "spans_tags": 4, "tags": 4, "elem_remove": 3, "refs_elem": 2, "flag_true": 1})
t("per part", dict(Counter(k[0][:2] for k in lic)) == {"W1": 7, "W2": 15, "W3": 4, "W4": 11, "W5": 7, "W6": 18,
                                                       "W7": 5, "W9": 6})

# spans: change inside the span passes; a change outside fails
k = next(k for k, v in sorted(lic.items()) if v["kind"] == "spans")
old, sp = R[k[0]][k[1]], L.SPANS[k]
t("spans +", L.check("spans", old, old.replace(sp[0], "Rewritten own reason (INFERRED)."), sp) is None)
t("spans -", L.check("spans", old, old.replace(sp[0], sp[0]) + " extra", sp) is not None)
# spans_tags: a tag added outside the span passes; a word changed outside fails
k = next(k for k, v in sorted(lic.items()) if v["kind"] == "spans_tags")
old, sp = R[k[0]][k[1]], L.SPANS[k]
new = old.replace(sp[0], "Plain description (INFERRED).")
outside = [x for x in L.SENT_END.split(new) if x.strip() and sp[0] not in x and "Plain description" not in x]
t("spans_tags + (span only)", L.check("spans_tags", old, new, sp) is None)
t("spans_tags + (tag outside)", L.check("spans_tags", old, new.rstrip(".") + " (INFERRED).", sp) is None
  if new.endswith(".") else True)
t("spans_tags - (word outside)", L.check("spans_tags", old, new + " Another claim.", sp) is not None)
# tags
k = next(k for k, v in sorted(lic.items()) if v["kind"] == "tags")
old = R[k[0]][k[1]]
t("tags +", L.check("tags", old, old.rstrip(".") + " (INFERRED)." if old.endswith(".") else old + " (INFERRED)")
  is None)
t("tags -", L.check("tags", old, old + " New words.") is not None)
# elem_remove
k = ("W6-008", L.OSS)
old, e = R[k[0]][k[1]], lic[k]
t("elem_remove +", L.check("elem_remove", old, [x for x in old if x not in e["remove"]], None, e) is None)
t("elem_remove - (other removed)", L.check("elem_remove", old, [x for x in old if x not in e["remove"]][1:], None, e)
  is not None)
t("elem_remove - (added)", L.check("elem_remove", old, [x for x in old if x not in e["remove"]] + ["x@1:1"], None, e)
  is not None)
# refs_elem
k = next(k for k, v in sorted(lic.items()) if v["kind"] == "refs_elem")
old, e = R[k[0]][k[1]], lic[k]
i = e["indexes"][0]
pre = LD.L._prefix(old[i])
good = list(old)
good[i] = pre + " rewritten note"
bad_prefix = list(old)
bad_prefix[i] = "rp:John.1.1 [WARRANT-rival:merge] x"
bad_other = list(good)
j = next(x for x in range(len(old)) if x not in e["indexes"])
bad_other[j] = old[j] + " x"
t("refs_elem +", L.check("refs_elem", old, good, None, e) is None)
t("refs_elem - (prefix)", L.check("refs_elem", old, bad_prefix, None, e) is not None or bad_prefix[i].startswith(pre))
t("refs_elem - (other index)", L.check("refs_elem", old, bad_other, None, e) is not None)
t("refs_elem - (length)", L.check("refs_elem", old, good[:-1], None, e) is not None)
# flag_true
t("flag_true +", L.check("flag_true", False, True) is None)
t("flag_true -", L.check("flag_true", True, False) is not None)
# Greek guard
g = next(r for r in R.values() if LD.GREEK.search(json.dumps(r, ensure_ascii=False)))
gf = next(f for f in g if LD.GREEK.search(json.dumps(g[f], ensure_ascii=False)))
t("greek equal on same", LD.greek(g[gf]) == LD.greek(g[gf]))
t("greek differs when a run is dropped", LD.greek(g[gf]) != LD.greek(LD.GREEK.sub("", json.dumps(g[gf],
                                                                                             ensure_ascii=False))))

# 3. the gate battery on the unchanged pinned rows
work = Path(sys.argv[1]).resolve() / "battery_pinned"
out, probs = LD.checks(LD.pinned(), work, list(L.ALL_PARTS), list(L.ALL_PARTS))
t("suite GREEN", out["suite"]["hard_status"] == "GREEN")
t("role_tokens GREEN", out["suite"]["role_tokens_status"] == "GREEN")
t("ngram7 GREEN", out["ngram7"]["status"] == "GREEN")
t("tiling rc0", out["tiling"]["rc"] == 0)
t("validators 9 rc0", len(out["part_validator"]) == 9 and all(v["rc"] == 0 for v in out["part_validator"].values()))
t("no triage rise", out["triage_rise"] == [])
ob = out["sweep"]["open_on_parts"]
t("open = 99 row_defect", len(ob) == 99 and Counter(x[0] for x in ob)["CWO-JOHN-05cor"] == 6
  and all(x[4] in ("row_defect", "cor (CTL-03: 0 in any field)") for x in ob))
t("kept 46", out["sweep"]["recorded_not_defect_kept"] == 46 and out["sweep"]["kept_context_moved"] == [])
t("only the sweep problem", len(probs) == 1 and probs[0].startswith("CWO hits open"))
# 4. TF-6: a part's landing counts only cor hits on its own rows
o4, p4 = LD.checks(LD.pinned(), work.parent / "battery_scope_W4", ["W4"], ["W4"])
b4 = o4["sweep"]["open_on_parts"]
t("TF-6 scope W4: no cor", not any(x[0] == "CWO-JOHN-05cor" for x in b4))
t("TF-6 scope W4: only W4 rows", all(x[1].startswith("W4-") for x in b4) and len(b4) == sum(1 for x in ob if x[1].startswith("W4-")))
o6, p6 = LD.checks(LD.pinned(), work.parent / "battery_scope_W6", ["W6"], ["W6"])
b6 = o6["sweep"]["open_on_parts"]
t("TF-6 scope W6: cor 6", Counter(x[0] for x in b6)["CWO-JOHN-05cor"] == 6)
t("TF-6 scope W6: only W6 rows", all(x[1].startswith("W6-") for x in b6))
fails = [n for n, ok in res if not ok]
print(json.dumps({"vectors": len(res), "fail": fails, "status": "ALL_PASS" if not fails else "FAIL",
                  "validator_digests": {p: v["stdout_sha256"][:12] for p, v in out["part_validator"].items()}},
                 ensure_ascii=False))
sys.exit(1 if fails else 0)
