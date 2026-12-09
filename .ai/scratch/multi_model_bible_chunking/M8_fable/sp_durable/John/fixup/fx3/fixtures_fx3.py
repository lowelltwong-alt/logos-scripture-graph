#!/usr/bin/env python3
"""Fixtures for the John FIXUP-3 licence and lander (TF-8, 2026-11-17). Read-only on SP; writes only under SCRATCH_DIR.
  1. licence map shape: 64 pairs, kinds and per-part counts as measured when the map was drafted;
  2. check(): a positive and a negative vector for every kind (spans, spans_tags, retag, tags), from real pinned rows;
  3. diff_part(): the TF-8 field digests (right digests pass; a wrong after-digest, a missing entry, a doubled entry
     and a stale entry each refused), Greek runs swapped in order refused, MEASURED added in a tags field refused;
  4. s307(): a valid record passes; a tagged sentence with no tag, a sentence not in its field and an uncovered
     S3-07 pair each refused;
  5. the lander's gate battery on the UNCHANGED pinned rows: suite, role_tokens, ngram7, tiling and all nine part
     validators GREEN, no triage rise, the sweep opens exactly the 68 baseline row_defect hits (no cor), keeps 48;
  6. TF-6 scope: with scope [W4] or [W6] the sweep opens exactly that part's baseline row_defect hits.
usage: fixtures_fx3.py SCRATCH_DIR
"""
import copy
import json
import sys
from collections import Counter
from pathlib import Path

sys.dont_write_bytecode = True
sys.stdout.reconfigure(encoding="utf-8")
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import fx3_licence as L  # noqa: E402
import land_fixup3 as LD  # noqa: E402

res = []


def t(name, cond):
    res.append((name, bool(cond)))


lic = L.licence()
R = L.rows()
t("pairs 64", len(lic) == 64)
t("kinds", dict(Counter(v["kind"] for v in lic.values())) == {"spans": 52, "spans_tags": 2, "retag": 3, "tags": 7})
t("per part", dict(Counter(k[0][:2] for k in lic)) == {"W2": 13, "W4": 14, "W5": 1, "W6": 17, "W7": 11, "W8": 8})
t("parts licensed = PARTS", sorted({k[0][:2] for k in lic}) == sorted(L.PARTS))

# 2. check() vectors
k = next(k for k, v in sorted(lic.items()) if v["kind"] == "spans")
old, sp = R[k[0]][k[1]], L.SPANS[k]
t("spans +", L.check("spans", old, old.replace(sp[0], "Rewritten own reason (INFERRED)."), sp) is None)
t("spans -", L.check("spans", old, old + " extra", sp) is not None)
t("non-str refused", L.check("spans", old, [old], sp) is not None)
k = next(k for k, v in sorted(lic.items()) if v["kind"] == "spans_tags")
old, sp = R[k[0]][k[1]], L.SPANS[k]
new = old.replace(sp[0], "Plain description (INFERRED).")
t("spans_tags + (span only)", L.check("spans_tags", old, new, sp) is None)
t("spans_tags + (tag outside)", L.check("spans_tags", old, new.rstrip(".") + " (INFERRED).", sp) is None
  if new.endswith(".") else True)
pre = old.split(sp[0])[0]
w0 = pre.split()[0]
t("spans_tags - (word outside)", bool(w0) and L.check("spans_tags", old, new.replace(w0, w0 + "x", 1), sp)
  is not None)
k = next(k for k, v in sorted(lic.items()) if v["kind"] == "retag")
old, sp = R[k[0]][k[1]], L.SPANS[k]
q = sp[0]
t("retag +", L.check("retag", old, old.replace(q, q.replace("EXTRACTED", "INFERRED")), sp) is None)
t("retag - (wrong tier)", L.check("retag", old, old.replace(q, q.replace("EXTRACTED", "REPORTED")), sp) is not None)
t("retag - (byte outside)", L.check("retag", old, old.replace(q, q.replace("EXTRACTED", "INFERRED")) + " x", sp)
  is not None)
k = next(k for k, v in sorted(lic.items()) if v["kind"] == "tags")
old = R[k[0]][k[1]]
t("tags +", L.check("tags", old, old.rstrip(".") + " (INFERRED)." if old.endswith(".") else old + " (INFERRED)")
  is None)
t("tags -", L.check("tags", old, old + " New words.") is not None)

# 3. diff_part: TF-8 field digests, Greek order, MEASURED
base = LD.pinned()
byid = {LD.r6(r): r for r in base}
k = next(k for k, v in sorted(lic.items()) if v["kind"] == "spans" and k[0].startswith("W4-")
         and not any(LD.GREEK.search(s) for s in L.SPANS[k]))
sp = L.SPANS[k]
rows4 = [copy.deepcopy(r) for r in base if LD.r6(r).startswith("W4-")]
tgt = next(r for r in rows4 if LD.r6(r) == k[0])
o = tgt[k[1]]
tgt[k[1]] = o.replace(sp[0], "Rewritten own reason (INFERRED).")
good = {"row": k[0], "field": k[1], "field_sha256_before": L.field_digest(o),
        "field_sha256_after": L.field_digest(tgt[k[1]])}


def dp(part, new, changes):
    pr, tab = [], {}
    d, _ = LD.diff_part(part, base, new, {"changes": changes}, pr, tab)
    return d, pr, tab


d, pr, tab = dp("W4", rows4, [good])
t("digest: right digests pass", pr == [] and d == [k])
t("digest: table covers every delivered row", len(tab) == len(rows4)
  and tab[k[0]][k[1]] == [good["field_sha256_before"], good["field_sha256_after"]])
t("digest: unchanged fields equal in table", all(b0 == b1 for rw, fs in tab.items() for f, (b0, b1) in fs.items()
                                                  if (rw, f) != k))
_, pr, _ = dp("W4", rows4, [dict(good, field_sha256_after=good["field_sha256_before"])])
t("digest: wrong after refused", any("TF-8" in p for p in pr))
_, pr, _ = dp("W4", rows4, [])
t("digest: missing entry refused", any("TF-8" in p for p in pr) and any("not in the change log" in p for p in pr))
_, pr, _ = dp("W4", rows4, [good, dict(good)])
t("digest: doubled entry refused", any("TF-8" in p for p in pr))
k2 = next(kk for kk in sorted(lic) if kk[0].startswith("W4-") and kk != k)
stale = {"row": k2[0], "field": k2[1], "field_sha256_before": L.field_digest(byid[k2[0]][k2[1]]),
         "field_sha256_after": L.field_digest(byid[k2[0]][k2[1]])}
_, pr, _ = dp("W4", rows4, [good, stale])
t("digest: stale entry refused", any("did not change" in p for p in pr))
# Greek runs swapped in order
gk = None
for rw in sorted(byid):
    for f, v in byid[rw].items():
        if isinstance(v, str):
            g = list(dict.fromkeys(LD.GREEK.findall(v)))
            if len(g) >= 2 and v.count(g[0]) == 1 and v.count(g[1]) == 1:
                gk = (rw, f, g[0], g[1])
                break
    if gk:
        break
t("greek: a two-run field exists", gk is not None)
if gk:
    gr = copy.deepcopy(byid[gk[0]])
    gr[gk[1]] = gr[gk[1]].replace(gk[2], "\x00").replace(gk[3], gk[2]).replace("\x00", gk[3])
    t("greek: swap keeps the multiset", sorted(LD.greek(gr[gk[1]])) == sorted(LD.greek(byid[gk[0]][gk[1]])))
    _, pr, _ = dp(gk[0][:2], [gr], [])
    t("greek: order swap refused", any("Greek runs changed" in p for p in pr))
# MEASURED added in a tags field
mk = next(kk for kk in sorted(lic) if lic[kk]["kind"] == "tags")
mr = copy.deepcopy(byid[mk[0]])
mo = mr[mk[1]]
mr[mk[1]] = mo.rstrip(".") + " (MEASURED)." if mo.endswith(".") else mo + " (MEASURED)"
mg = {"row": mk[0], "field": mk[1], "field_sha256_before": L.field_digest(mo),
      "field_sha256_after": L.field_digest(mr[mk[1]])}
_, pr, _ = dp(mk[0][:2], [mr], [mg])
t("MEASURED rise in tags refused", any("MEASURED added" in p for p in pr))

# 4. s307
w2 = [copy.deepcopy(r) for r in base if LD.r6(r).startswith("W2-")]
w2by = {LD.r6(r): r for r in w2}


def first_sentence(s):
    m = L.SENT_END.search(s)
    return s[:m.end()] if m else s


tk = L.TAG_ONLY[1]
ts0 = first_sentence(w2by[tk[0]][tk[1]])
tagged = ts0[:-1] + " (INFERRED)." if ts0.endswith(".") else ts0 + " (INFERRED)"
w2by[tk[0]][tk[1]] = w2by[tk[0]][tk[1]].replace(ts0, tagged, 1)
noops = [{"row": a, "field": b, "sentence": first_sentence(w2by[a][b])} for a, b in L.TAG_ONLY if (a, b) != tk]
rec = {"s3_07_tagged_sentences": [{"row": tk[0], "field": tk[1], "sentence": tagged}], "s3_07_noops": noops}
t("s307: valid record passes", LD.s307(rec, base, w2) == [])
bad = dict(rec, s3_07_tagged_sentences=[{"row": tk[0], "field": tk[1], "sentence": noops[0]["sentence"]}])
t("s307: sentence outside its field refused", any("not found verbatim" in p for p in LD.s307(bad, base, w2)))
nt = dict(rec, s3_07_tagged_sentences=rec["s3_07_tagged_sentences"] + [dict(noops[0])])
t("s307: tagged sentence with no tag refused", any("carries no tier tag" in p for p in LD.s307(nt, base, w2))
  or L.TAG_GROUP.search(noops[0]["sentence"]) is not None)
unc = dict(rec, s3_07_noops=noops[1:])
t("s307: uncovered pair refused", any("no tagged or no-op record" in p for p in LD.s307(unc, base, w2)))
t("s307: missing lists refused", any("must list" in p for p in LD.s307({}, base, w2)))

# 5. the gate battery on the unchanged pinned rows
work = Path(sys.argv[1]).resolve() / "battery_pinned"
out, probs = LD.checks(LD.pinned(), work, list(L.ALL_PARTS), list(L.ALL_PARTS))
t("suite GREEN", out["suite"]["hard_status"] == "GREEN")
t("role_tokens GREEN", out["suite"]["role_tokens_status"] == "GREEN")
t("ngram7 GREEN", out["ngram7"]["status"] == "GREEN")
t("tiling rc0", out["tiling"]["rc"] == 0)
t("validators 9 rc0", len(out["part_validator"]) == 9 and all(v["rc"] == 0 for v in out["part_validator"].values()))
t("no triage rise", out["triage_rise"] == [])
ob = out["sweep"]["open_on_parts"]
t("open = 68 row_defect, no cor", len(ob) == 68 and all(x[4] == "row_defect" for x in ob)
  and not any(x[0] == "CWO-JOHN-05cor" for x in ob))
t("kept 48", out["sweep"]["recorded_not_defect_kept"] == 48 and out["sweep"]["kept_context_moved"] == [])
t("only the sweep problem", len(probs) == 1 and probs[0].startswith("CWO hits open"))
# 6. TF-6 scope
for p in ("W4", "W6"):
    o, _ = LD.checks(LD.pinned(), work.parent / ("battery_scope_" + p), [p], [p])
    b = o["sweep"]["open_on_parts"]
    t("TF-6 scope %s: only its rows, all its hits" % p, all(x[1].startswith(p + "-") for x in b)
      and len(b) == sum(1 for x in ob if x[1].startswith(p + "-")) and len(b) > 0)
fails = [n for n, ok in res if not ok]
print(json.dumps({"vectors": len(res), "fail": fails, "status": "ALL_PASS" if not fails else "FAIL",
                  "open_by_order": dict(Counter(x[0] for x in ob)),
                  "validator_digests": {p: v["stdout_sha256"][:12] for p, v in out["part_validator"].items()}},
                 ensure_ascii=False))
sys.exit(1 if fails else 0)
