"""Append one section to Rev/freeze/CYCLE_STATE.md with a CLOCK-STAMPED heading (control for E-90).

The heading time is taken from the system clock (UTC) at write time, never typed. A title that carries its own time
literal (HH:MMZ, or an ISO date-time) is refused, and so is a body whose 'covers receipts lines' claim disagrees with
the receipts file's line count (E-81). The append is LF-only, prefix-preserving, and atomic (tmp + os.replace).
Ported 2026-12-09 from Rom/p0_scripts/append_cycle_state.py 2fed656ed74e (paths; an absent receipts file reads as 0 lines).
usage: append_cycle_state.py --title "T" --body-file F --covers N [--pending K] [--file PATH] [--receipts PATH]
       append_cycle_state.py --selftest      (sandboxed; never touches the real file)
"""
import argparse, datetime, json, os, re, sys, tempfile
from pathlib import Path

REV = Path(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Rev")
TIME_LIT = re.compile(r"\b\d{1,2}:\d{2}(?::\d{2})?Z\b|\d{4}-\d{2}-\d{2}T\d{2}:\d{2}")
HEAD = re.compile(r"^## (\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z) \(clock\) - ", re.M)


def now():
    return datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def append(file, receipts, title, body, covers, clock=now, pending=0):
    if TIME_LIT.search(title):
        raise SystemExit("REFUSED: the title carries a time literal; the heading time comes from the clock")
    # Rev port: a receipts file that does not exist yet has 0 lines (the log opens before the first launch row).
    n = sum(1 for ln in receipts.read_bytes().split(b"\n") if ln.strip()) if receipts.exists() else 0
    if n + pending != covers:  # pending: rows this section announces and the next command writes (E-81: section first)
        raise SystemExit("REFUSED: covers %d but the receipts file has %d lines + %d pending (E-81)" % (covers, n, pending))
    if not re.search(r"covers receipts lines? [^\n]*\b%d\b" % covers, body):
        raise SystemExit("REFUSED: the body does not state 'covers receipts line(s) ... %d'" % covers)
    b = file.read_bytes()
    if b.count(b"\r") or not b.endswith(b"\n"):
        raise SystemExit("REFUSED: target is not LF-clean or lacks a final LF")
    t = clock()
    prior = HEAD.findall(b.decode("utf-8"))
    if prior and prior[-1] > t:
        raise SystemExit("REFUSED: the last clock heading %s is later than the clock %s" % (prior[-1], t))
    add = "\n## %s (clock) - %s\n\n%s" % (t, title, body if body.endswith("\n") else body + "\n")
    new = b + add.encode("utf-8")
    assert new.startswith(b) and new.count(b"\r") == 0
    tmp = file.with_name(file.name + ".tmp")
    tmp.write_bytes(new)
    os.replace(tmp, file)
    return {"heading_time": t, "covers": covers, "bytes_added": len(add.encode("utf-8"))}


def selftest():
    res = {}
    with tempfile.TemporaryDirectory() as d:
        d = Path(d)
        f, r = d / "CS.md", d / "rc.jsonl"
        f.write_bytes(b"# log\n")
        r.write_bytes(b"{}\n{}\n")
        body = "This section covers receipts lines 1-2 (E-81).\n"

        def refused(**kw):
            try:
                append(**kw)
            except SystemExit as e:
                return str(e).startswith("REFUSED")
            return False
        res["typed_time_refused"] = refused(file=f, receipts=r, title="05:35Z - x", body=body, covers=2)
        res["iso_time_refused"] = refused(file=f, receipts=r, title="2026-12-09T05:35 x", body=body, covers=2)
        res["e81_mismatch_refused"] = refused(file=f, receipts=r, title="x", body=body, covers=3)
        res["pending_mismatch_refused"] = refused(file=f, receipts=r, title="x", body=body, covers=2, pending=1)
        res["body_claim_missing_refused"] = refused(file=f, receipts=r, title="x", body="no claim\n", covers=2)
        out = append(f, r, "ok", body, 2, clock=lambda: "2026-12-09T03:00:00Z")
        res["append_ok"] = out["heading_time"] == "2026-12-09T03:00:00Z" and f.read_bytes().startswith(b"# log\n")
        res["future_prior_refused"] = refused(file=f, receipts=r, title="y", body=body, covers=2,
                                              clock=lambda: "2026-12-09T02:00:00Z")
        crlf = d / "C.md"
        crlf.write_bytes(b"a\r\n")
        res["crlf_refused"] = refused(file=crlf, receipts=r, title="x", body=body, covers=2)
    ok = all(res.values())
    print(json.dumps({"selftest": res, "passed": sum(res.values()), "of": len(res)}))
    return 0 if ok else 1


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--title")
    ap.add_argument("--body-file")
    ap.add_argument("--covers", type=int)
    ap.add_argument("--pending", type=int, default=0)
    ap.add_argument("--file", default=str(REV / "freeze" / "CYCLE_STATE.md"))
    ap.add_argument("--receipts", default=str(REV / "rev_phase0_attempt_receipts.jsonl"))
    ap.add_argument("--selftest", action="store_true")
    a = ap.parse_args()
    if a.selftest:
        return selftest()
    body = Path(a.body_file).read_text(encoding="utf-8")
    print(json.dumps(append(Path(a.file), Path(a.receipts), a.title, body, a.covers, pending=a.pending)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
