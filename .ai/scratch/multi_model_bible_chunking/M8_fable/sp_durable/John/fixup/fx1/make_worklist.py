#!/usr/bin/env python3
"""Freeze the FIXUP-1 inputs measured on the pinned John draft: the refs_mirror worklist (S1-05 / S1-06 hand it to
the W5 and W6 authors) and the per-row triage baseline (register, universals, refs_mirror) the lander compares
against. Runs the installed suite on a scratch COPY (the suite writes its report beside its input, E-67).
Writes fixup/fx1/refs_worklist_pinned_draft.v1.json create-only; refuses different bytes.
usage: make_worklist.py SCRATCH_DIR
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
from fx1_licence import BK, PINNED, PINNED_SHA, WORKLIST  # noqa: E402

SP = BK.parent
env = dict(os.environ, PYTHONUTF8="1", PYTHONDONTWRITEBYTECODE="1", PYTHONIOENCODING="utf-8")
sha = lambda b: hashlib.sha256(b).hexdigest()  # noqa: E731


def row6(did):
    m = re.search(r"(W\d)-0*(\d+)$", did or "")
    return "%s-%03d" % (m.group(1), int(m.group(2))) if m else did


def triage(rows_file):
    """Run the suite on rows_file (a scratch copy) and return (report, per-row triage counters)."""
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


def main():
    scr = Path(sys.argv[1])
    b = PINNED.read_bytes()
    if sha(b) != PINNED_SHA:
        raise SystemExit("REFUSED: the pinned draft moved")
    scr.mkdir(parents=True, exist_ok=True)
    f = scr / "pinned_copy.jsonl"
    shutil.copyfile(PINNED, f)
    rc, rep, per = triage(f)
    wl = rep["refs_mirror"].get("worklist_citations") or []
    entries = [{"row": row6(x["decision_id"]), "field": x["field"], "citation": x["citation"], "raw": x["raw"],
                "class": x["class"], "kind": x["kind"], "verses_web": x.get("verses_web")} for x in wl]
    summ = rep["summary"]
    if summ.get("hard_status") != "GREEN" or len(entries) != summ["worklists"]["refs_mirror"]:
        raise SystemExit("REFUSED: suite on the pinned copy: %s, entries %d" % (summ, len(entries)))
    out = {"schema": "m8_john_fixup1_inputs.v1", "book": "John",
           "rows_file": {"path": "sp_durable/" + PINNED.relative_to(SP).as_posix(), "sha256": PINNED_SHA},
           "suite": {"path": "sp_durable/John/tools/run_validator_suite.py",
                     "sha256": sha((BK / "tools/run_validator_suite.py").read_bytes()), "rc": rc, "summary": summ},
           "entries_per_part": dict(Counter(e["row"][:2] for e in entries)), "entries": entries,
           "triage_baseline_per_row": per,
           "note": "MEASURED by the installed suite on a scratch copy of the pinned draft; read-only on the draft"}
    data = (json.dumps(out, ensure_ascii=False, indent=1) + "\n").encode("utf-8")
    if WORKLIST.exists():
        if WORKLIST.read_bytes() != data:
            raise SystemExit("REFUSED: %s exists with different bytes" % WORKLIST.name)
    else:
        tmp = WORKLIST.with_name(WORKLIST.name + ".tmp")
        tmp.write_bytes(data)
        os.replace(tmp, WORKLIST)
    print(json.dumps({"worklist": WORKLIST.name, "sha256": sha(WORKLIST.read_bytes()), "per_part": out["entries_per_part"],
                      "summary": summ}, ensure_ascii=False))


if __name__ == "__main__":
    main()
