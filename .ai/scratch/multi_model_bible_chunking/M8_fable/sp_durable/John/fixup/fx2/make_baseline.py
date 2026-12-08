#!/usr/bin/env python3
"""Freeze the FIXUP-2 triage baseline measured on the pinned FIXUP-1 applied rows: the per-row suite counters
(register class, universals, refs_mirror) the FIXUP-2 lander compares against, and the CWO sweep hit keys on the
pinned rows (each must resolve to a hand-classified disposition in the TF-5 or the post-FIXUP-1 report).
Runs the installed suite and the sweep on a scratch COPY (the suite writes its report beside its input, E-67).
Ported 2026-11-17 from fx1/make_worklist.py; triage() is carried here so fx2 imports nothing from fx1.
Writes fixup/fx2/triage_baseline_fixup1_applied.v1.json create-only; refuses different bytes.
usage: make_baseline.py SCRATCH_DIR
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
import fx2_licence as L  # noqa: E402

BK = L.BK
SP = BK.parent
BASELINE = HERE / "triage_baseline_fixup1_applied.v1.json"
POST1 = BK / "review/cwo_john_post_fixup1_report.v1.json"
env = dict(os.environ, PYTHONUTF8="1", PYTHONDONTWRITEBYTECODE="1", PYTHONIOENCODING="utf-8")
sha = lambda b: hashlib.sha256(b).hexdigest()  # noqa: E731


def row6(did):
    m = re.search(r"(W\d)-0*(\d+)$", did or "")
    return "%s-%03d" % (m.group(1), int(m.group(2))) if m else did


def triage(rows_file):
    """Run the suite on rows_file (a scratch copy); return (rc, report, per-row triage counters).
    The path is resolved first: the suite runs with cwd = the file's directory, so a relative path broke (OWED
    'make_worklist path fragility', fixed in this port)."""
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


def dispositions():
    """{json(key): disposition} from the TF-5 report (04/05/06) and the post-FIXUP-1 report (01-03)."""
    out = {}
    for cid, hs in L.report()["orders"].items():
        for h in hs:
            out[json.dumps(hit_key(cid, h), ensure_ascii=False)] = h["disposition"]
    for cid, o in json.loads(POST1.read_text(encoding="utf-8"))["orders"].items():
        for h in o["hits"]:
            out[json.dumps(hit_key(cid, h), ensure_ascii=False)] = h["disposition"]
    return out


def main():
    scr = Path(sys.argv[1]).resolve()
    if sha(L.PINNED.read_bytes()) != L.PINNED_SHA:
        raise SystemExit("REFUSED: the pinned rows moved")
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
    disp = dispositions()
    hits, missing = [], []
    for cid, hs in c.items():
        if not (cid.startswith("CWO-JOHN-") and isinstance(hs, list)):
            continue
        for h in hs:
            k = hit_key(cid, h)
            d = disp.get(json.dumps(k, ensure_ascii=False))
            (missing if d is None else hits).append(k + [d])
    if missing:
        raise SystemExit("REFUSED: %d sweep hits on the pinned rows have no recorded disposition: %s"
                         % (len(missing), missing[:3]))
    out = {"schema": "m8_john_fixup2_baseline.v1", "book": "John",
           "rows_file": {"path": "sp_durable/" + L.PINNED.relative_to(SP).as_posix(), "sha256": L.PINNED_SHA},
           "suite": {"path": "sp_durable/John/tools/run_validator_suite.py",
                     "sha256": sha((BK / "tools/run_validator_suite.py").read_bytes()), "rc": rc, "summary": summ},
           "sweep": {"path": "sp_durable/John/review/cwo_sweep_john.py",
                     "sha256": sha((BK / "review/cwo_sweep_john.py").read_bytes()), "rc": w.returncode,
                     "dispositions_from": {"tf5": L.REPORT_SHA, "post_fixup1": sha(POST1.read_bytes())},
                     "by_disposition": dict(Counter(h[-1] for h in hits)), "hits": hits},
           "triage_baseline_per_row": per,
           "note": "MEASURED by the installed suite and sweep on a scratch copy of the pinned rows; read-only on them"}
    data = (json.dumps(out, ensure_ascii=False, indent=1) + "\n").encode("utf-8")
    if BASELINE.exists():
        if BASELINE.read_bytes() != data:
            raise SystemExit("REFUSED: %s exists with different bytes" % BASELINE.name)
    else:
        tmp = BASELINE.with_name(BASELINE.name + ".tmp")
        tmp.write_bytes(data)
        os.replace(tmp, BASELINE)
    print(json.dumps({"baseline": BASELINE.name, "sha256": sha(BASELINE.read_bytes()),
                      "by_disposition": out["sweep"]["by_disposition"], "summary": summ}, ensure_ascii=False))


if __name__ == "__main__":
    main()
