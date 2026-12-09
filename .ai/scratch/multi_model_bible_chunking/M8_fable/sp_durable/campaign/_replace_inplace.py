#!/usr/bin/env python3
"""Replace one file under sp_durable in place, under the guarded protocol (E-84; rebuilt 2026-11-25 after the scratch
loss recorded in John CYCLE_STATE, then installed here so the guard no longer lives in non-durable scratch).

  python -B _replace_inplace.py --book BOOK --target REL_UNDER_SP --source FILE --expect-before SHA256 [--dry]
  python -B _replace_inplace.py --selftest

Order of work:
  1. The target must resolve inside sp_durable. The in-flight pin guard (_inflight_pin_guard.py) must answer CLEAR.
  2. The source is read once. Any CR byte, a UTF-8 BOM or non-UTF-8 bytes refuse. Equal bytes refuse (no-op).
  3. The target's whole-file sha256 must equal --expect-before.
  4. A create-only pre copy <name>.pre_<sha12> keeps the old bytes. An existing pre copy must hold the same bytes.
  5. Under an exclusive lock, the target is re-read and must be unchanged. The bytes go to a temp file in binary
     mode, then os.replace. The result is read back and compared; on mismatch the old bytes are restored.
A refusal at steps 1-3 changes nothing. --dry stops after step 3. The output gives before and after LF sha256.
"""
import argparse
import hashlib
import json
import os
import subprocess
import sys
import tempfile
from pathlib import Path

sys.dont_write_bytecode = True
sys.stdout.reconfigure(encoding="utf-8")
SP = Path(__file__).resolve().parents[1]
sha = lambda b: hashlib.sha256(b).hexdigest()      # noqa: E731


class Refused(Exception):
    pass


def pin_guard(book, rel):
    env = dict(os.environ, PYTHONUTF8="1", PYTHONDONTWRITEBYTECODE="1")
    g = subprocess.run([sys.executable, "-B", str(SP / "campaign" / "_inflight_pin_guard.py"), "--book", book,
                        "--target", rel], capture_output=True, text=True, encoding="utf-8", cwd=str(SP), env=env)
    if '"verdict": "CLEAR"' not in g.stdout:
        raise Refused("pin guard on %s: %s" % (rel, (g.stdout + g.stderr)[-300:]))


def replace(root, target, source, expect_before, guard, dry=False):
    T = (root / target).resolve()
    try:
        rel = str(T.relative_to(root.resolve())).replace("\\", "/")
    except ValueError:
        raise Refused("target %s is outside %s" % (target, root))
    if not T.is_file():
        raise Refused("target %s is not an existing file" % rel)
    guard(rel)
    new = Path(source).read_bytes()
    if b"\r" in new:
        raise Refused("source has %d CR bytes (first at line %d)" % (new.count(b"\r"), new[:new.index(b"\r")].count(b"\n") + 1))
    if new.startswith(b"\xef\xbb\xbf"):
        raise Refused("source opens with a UTF-8 BOM")
    try:
        new.decode("utf-8")
    except UnicodeDecodeError as e:
        raise Refused("source is not UTF-8: %s" % e)
    old = T.read_bytes()
    if sha(old) != expect_before:
        raise Refused("%s is at %s, not the expected-before digest" % (rel, sha(old)[:12]))
    if new == old:
        raise Refused("source equals the target (no-op)")
    plan = {"target": rel, "before": sha(old), "after": sha(new), "pre_copy": T.name + ".pre_" + sha(old)[:12]}
    if dry:
        return dict(plan, mode="dry")
    pre = T.with_name(plan["pre_copy"])
    if pre.exists():
        if pre.read_bytes() != old:
            raise Refused("pre copy %s exists with different bytes" % pre.name)
    else:
        fd = os.open(str(pre), os.O_CREAT | os.O_EXCL | os.O_WRONLY | getattr(os, "O_BINARY", 0))
        with os.fdopen(fd, "wb") as fh:
            fh.write(old)
        if pre.read_bytes() != old:
            raise Refused("pre copy check failed")
    lock = T.with_name(T.name + ".lock")
    lfd = os.open(str(lock), os.O_CREAT | os.O_EXCL | os.O_WRONLY)
    try:
        if T.read_bytes() != old:
            raise Refused("target changed under the lock")
        tmp = T.with_name(T.name + ".tmp")
        tmp.write_bytes(new)
        os.replace(tmp, T)
        if T.read_bytes() != new:
            T.write_bytes(old)
            raise Refused("ROLLED BACK: post-write check failed")
    finally:
        os.close(lfd)
        lock.unlink()
    return dict(plan, mode="written")


def selftest():
    res = []
    with tempfile.TemporaryDirectory() as d:
        root = Path(d) / "sp"
        root.mkdir()
        t = root / "f.py"
        old = b"a = 1\n"
        t.write_bytes(old)
        src = Path(d) / "src.py"
        no_guard = lambda rel: None      # noqa: E731

        def expect_refused(name, **kw):
            args = dict(root=root, target="f.py", source=src, expect_before=sha(old), guard=no_guard)
            args.update(kw)
            try:
                replace(**args)
                ok = False
            except Refused:
                ok = t.read_bytes() == old and not list(root.glob("f.py.pre_*"))
            res.append((name, ok))

        src.write_bytes(b"a = 2\n")
        expect_refused("wrong_expect_before", expect_before="0" * 64)
        src.write_bytes(b"a = 2\r\n")
        expect_refused("crlf_source")
        src.write_bytes(b"a = 2\r")
        expect_refused("bare_cr_source")
        src.write_bytes(b"\xef\xbb\xbfa = 2\n")
        expect_refused("bom_source")
        src.write_bytes(old)
        expect_refused("no_op")
        outside = Path(d) / "out.py"
        outside.write_bytes(old)
        src.write_bytes(b"a = 2\n")
        expect_refused("outside_root", target="../out.py")

        def refusing_guard(rel):
            raise Refused("pinned")
        expect_refused("guard_refuses", guard=refusing_guard)
        r = replace(root, "f.py", src, sha(old), no_guard, dry=True)
        res.append(("dry_writes_nothing", r["mode"] == "dry" and t.read_bytes() == old))
        r = replace(root, "f.py", src, sha(old), no_guard)
        pre = root / ("f.py.pre_" + sha(old)[:12])
        res.append(("happy_path", r["mode"] == "written" and t.read_bytes() == b"a = 2\n" and pre.read_bytes() == old
                    and b"\r" not in t.read_bytes() and not (root / "f.py.lock").exists()))
    bad = [n for n, ok in res if not ok]
    print(json.dumps({"selftest": "ALL_PASS" if not bad else "FAIL", "vectors": len(res), "failed": bad}))
    return 0 if not bad else 1


def main():
    if sys.argv[1:] == ["--selftest"]:
        sys.exit(selftest())
    ap = argparse.ArgumentParser()
    for k in ("--book", "--target", "--source", "--expect-before"):
        ap.add_argument(k, required=True)
    ap.add_argument("--dry", action="store_true")
    a = ap.parse_args()
    try:
        out = replace(SP, a.target, a.source, a.expect_before, lambda rel: pin_guard(a.book, rel), a.dry)
    except Refused as e:
        raise SystemExit("REFUSED: %s" % e)
    print(json.dumps(out, ensure_ascii=False))


if __name__ == "__main__":
    main()
