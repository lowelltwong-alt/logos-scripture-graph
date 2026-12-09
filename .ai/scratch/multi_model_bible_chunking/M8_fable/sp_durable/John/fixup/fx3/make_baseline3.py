#!/usr/bin/env python3
"""Freeze the FIXUP-3 triage baseline measured on the pinned FIXUP-2 applied rows (9a4dcd72): the per-row suite
counters the FIXUP-3 lander compares against, and the CWO sweep hit keys on the pinned rows through the installed
TF-7 sweep, each resolved to its hand-classified disposition: CWO-JOHN-01..06 and cor from the post-FIXUP-2 report
(cwo_john_post_fixup2_report.v1.json, receipts line 62), CWO-JOHN-07 and -08 from the TF-7 coverage report v2
(receipts line 67; class defect -> row_defect, not_defect -> not_defect), keyed there by (order, row, field, start).
Runs the suite and the sweep on a scratch COPY (the suite writes its report beside its input, E-67).
Written 2026-11-17 (TF-8) after fx2/make_baseline.py; triage() and hit_key() are carried verbatim.
Writes SCRATCH_DIR/triage_baseline_fixup2_applied.v1.json; installing it beside the lander is a separate create-only
step. usage: make_baseline3.py SCRATCH_DIR
"""
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
from collections import Counter
from pathlib import Path

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import fx3_licence as L  # noqa: E402

BK = L.BK
SP = BK.parent
BASELINE = HERE / "triage_baseline_fixup2_applied.v1.json"
POST2 = BK / "review/cwo_john_post_fixup2_report.v1.json"
POST2_SHA = "72fa65d8aa2177b70831cb209ca6a0e6f71e77eb3bce6baa7d55e7502b90baf0"
SWEEP_SHA = "9dc65f189010b508a3986e11ccc7015dc21e93d62a83ab50f7642151c823780e"
env = dict(os.environ, PYTHONUTF8="1", PYTHONDONTWRITEBYTECODE="1", PYTHONIOENCODING="utf-8")
sha = lambda b: hashlib.sha256(b).hexdigest()  # noqa: E731


def row6(did):
    m = re.search(r"(W\d)-0*(\d+)$", did or "")
    return "%s-%03d" % (m.group(1), int(m.group(2))) if m else did


def triage(rows_file):
    """Run the suite on rows_file (a scratch copy); return (rc, report, per-row triage counters)."""
    rows_file = Path(rows_file).resolve()
    p = subprocess.run([sys.executable, "-B", str(BK / "tools/run_validator_suite.py"), str(rows_file)],
                       capture_output=True, text=True, encoding="utf-8", env=env, cwd=str(Path(rows_file).parent))
    rep = json.loads(Path(str(rows_file) + ".validator_report.json").read_text(encoding="utf-8"))
    ids = [json.loads(x)["decision_id"] for x in Path(rows_file).read_text(encoding="utf-8").splitlines() if x.strip()]
    per = {}
    for f in rep["register"].get("flags") or []:
        per.setdefault(row6(f.get("decision_id")), Counter())["register:" + f.get("class", "?")] += 1
    for f in rep["universals"].get("flags") or []:
        m = re.match(r"\[(\d+)\]", f.get("path", ""))
        per.setdefault(row6(ids[int(m.group(1))]) if m else "?", Counter())["universals"] += 1
    for f in rep["refs_mirror"].get("worklist_citations") or []:
        per.setdefault(row6(f.get("decision_id")), Counter())["refs_mirror"] += 1
    return p.returncode, rep, {k: dict(v) for k, v in sorted(per.items())}


def hit_key(cid, h):
    return [cid, str(h["row"])[-6:], h["field"], h.get("match"), h.get("context") or h.get("text")]


def start_of(R, h):
    """Offset of the hit's match in its field: the one occurrence whose sweep window (ctx(): 100 characters each side)
    equals the recorded context."""
    t = R[str(h["row"])[-6:]][h["field"]]
    m, c = h["match"], h.get("context")
    s = [i.start() for i in re.finditer(re.escape(m), t) if t[max(0, i.start() - 100):i.start() + len(m) + 100] == c]
    if len(s) != 1:
        raise SystemExit("REFUSED: cannot place %s %s.%s (%d candidates)" % (m, h["row"], h["field"], len(s)))
    return s[0]


def dispositions(R):
    """({json(key): disposition} for 01-06/cor, {(cid, row, field, start): disposition} for 07/08)."""
    if sha(POST2.read_bytes()) != POST2_SHA:
        raise SystemExit("REFUSED: the post-FIXUP-2 report moved")
    old = {}
    for cid, o in json.loads(POST2.read_text(encoding="utf-8"))["orders"].items():
        for h in o["hits"]:
            old[json.dumps(hit_key(cid, h), ensure_ascii=False)] = h["disposition"]
    rep = L.report()
    new = {}
    cls = {"defect": "row_defect", "not_defect": "not_defect"}
    for h in rep["CWO-JOHN-07"]["per_hit"]:
        new[("CWO-JOHN-07", str(h["row"])[-6:], h["field"], h["start"])] = cls[h["class"]]
    for h in rep["CWO-JOHN-08"]["per_hit"]:
        new[("CWO-JOHN-08" + h["arm"], str(h["row"])[-6:], h["field"], h["start"])] = cls[h["class"]]
    return old, new


def main():
    scr = Path(sys.argv[1]).resolve()
    R = L.rows()
    if sha((BK / "review/cwo_sweep_john.py").read_bytes()) != SWEEP_SHA:
        raise SystemExit("REFUSED: the installed sweep is not the TF-7 tool")
    scr.mkdir(parents=True, exist_ok=True)
    f = scr / "pinned_copy.jsonl"
    shutil.copyfile(L.PINNED, f)
    rc, rep, per = triage(f)
    summ = rep["summary"]
    if summ.get("hard_status") != "GREEN":
        raise SystemExit("REFUSED: suite on the pinned copy: %s" % summ)
    w = subprocess.run([sys.executable, "-B", str(BK / "review/cwo_sweep_john.py"), str(f)], capture_output=True,
                       text=True, encoding="utf-8", env=env, cwd=str(scr))
    c = json.loads(w.stdout[w.stdout.index("{"):])
    old, new = dispositions(R)
    hits, missing, used = [], [], set()
    for cid, hs in c.items():
        if not (cid.startswith("CWO-JOHN-") and isinstance(hs, list)):
            continue
        for h in hs:
            k = hit_key(cid, h)
            if cid in ("CWO-JOHN-07",) or cid.startswith("CWO-JOHN-08"):
                nk = (cid, k[1], k[2], start_of(R, h))
                d = new.get(nk)
                used.add(nk)
            else:
                d = old.get(json.dumps(k, ensure_ascii=False))
            (missing if d is None else hits).append(k + [d])
    if missing:
        raise SystemExit("REFUSED: %d sweep hits on the pinned rows have no recorded disposition: %s"
                         % (len(missing), missing[:3]))
    if used != set(new):
        raise SystemExit("REFUSED: v2 report hits not met by the sweep: %s" % sorted(set(new) - used)[:3])
    out = {"schema": "m8_john_fixup3_baseline.v1", "book": "John",
           "rows_file": {"path": "sp_durable/" + L.PINNED.relative_to(SP).as_posix(), "sha256": L.PINNED_SHA},
           "suite": {"path": "sp_durable/John/tools/run_validator_suite.py",
                     "sha256": sha((BK / "tools/run_validator_suite.py").read_bytes()), "rc": rc, "summary": summ},
           "sweep": {"path": "sp_durable/John/review/cwo_sweep_john.py", "sha256": SWEEP_SHA, "rc": w.returncode,
                     "dispositions_from": {"post_fixup2": POST2_SHA, "tf7_v2": L.REPORT_SHA},
                     "by_disposition": dict(Counter(h[-1] for h in hits)),
                     "by_order": dict(Counter(h[0] for h in hits)), "hits": hits},
           "triage_baseline_per_row": per,
           "note": "MEASURED by the installed suite and the TF-7 sweep on a scratch copy of the pinned rows; read-only "
                   "on them"}
    data = (json.dumps(out, ensure_ascii=False, indent=1) + "\n").encode("utf-8")
    assert b"\r" not in data
    dst = scr / BASELINE.name
    dst.write_bytes(data)
    print(json.dumps({"baseline": str(dst), "sha256": sha(data), "by_disposition": out["sweep"]["by_disposition"],
                      "by_order": out["sweep"]["by_order"], "summary_hard": summ.get("hard_status")},
                     ensure_ascii=False))


if __name__ == "__main__":
    main()
