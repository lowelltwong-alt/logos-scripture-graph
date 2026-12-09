"""Create-only installer that refuses CR bytes BEFORE it touches any destination (E-75, E-80 item 4; owner order
2026-11-09).

  python -B _create_only_install.py --pair SRC DST [--sha SRC_SHA256] [--pair ...] [--dry]
  python -B _create_only_install.py --manifest FILE.json [--dry]   # [{"src":..., "dst":..., "sha256": optional}]
  python -B _create_only_install.py --selftest

Order of work, all-or-nothing:
  1. PREFLIGHT every source, touching no destination at all (no stat, no open, no mkdir): the source is read once;
     any CR byte (CRLF or a bare CR) refuses, naming the first line; a UTF-8 BOM refuses; a non-UTF-8 source
     refuses; a given --sha must equal the source's sha256; two pairs may not name the same destination.
  2. Only if every source passed: each destination must not exist and its parent must be an existing directory.
  3. Install: bytes go to a create-only temp file beside the destination, are read back and compared, then the
     temp file is renamed onto the destination with os.rename, which refuses an existing target on Windows, so the
     install stays create-only even if the destination appears in between.
A refusal at step 1 or 2 changes nothing. --dry stops after step 2. The output gives each installed file's LF sha256.
"""
import hashlib
import json
import os
import sys

PREFIX = "CREATE_ONLY_INSTALL: "


def sha(b):
    return hashlib.sha256(b).hexdigest()


def preflight(pairs):
    """Step 1: sources only. Returns [(src, dst, bytes)] or raises SystemExit. Never touches a destination."""
    out, seen = [], set()
    for src, dst, want in pairs:
        key = os.path.normcase(os.path.abspath(dst))
        if key in seen:
            raise SystemExit(PREFIX + "REFUSED: two pairs name one destination: %s" % dst)
        seen.add(key)
        b = open(src, "rb").read()
        if b"\r" in b:
            i = b.index(b"\r")
            ln = b.count(b"\n", 0, i) + 1
            kind = "CRLF" if b[i + 1:i + 2] == b"\n" else "bare CR"
            raise SystemExit(PREFIX + "REFUSED: %s in %s (first at line %d; %d CR bytes). Nothing was installed. "
                             "Convert to LF and re-pin the source digest." % (kind, src, ln, b.count(b"\r")))
        if b.startswith(b"\xef\xbb\xbf"):
            raise SystemExit(PREFIX + "REFUSED: UTF-8 BOM in %s. Nothing was installed." % src)
        try:
            b.decode("utf-8")
        except UnicodeDecodeError as e:
            raise SystemExit(PREFIX + "REFUSED: %s is not UTF-8 (%s). Nothing was installed." % (src, e))
        if want and sha(b) != want.lower():
            raise SystemExit(PREFIX + "REFUSED: %s sha256 %s, expected %s. Nothing was installed."
                             % (src, sha(b), want))
        out.append((src, dst, b))
    return out


def dest_check(items):
    for src, dst, b in items:
        if os.path.lexists(dst):
            raise SystemExit(PREFIX + "REFUSED: destination exists (create-only): %s. Nothing was installed." % dst)
        par = os.path.dirname(os.path.abspath(dst))
        if not os.path.isdir(par):
            raise SystemExit(PREFIX + "REFUSED: destination parent is not a directory: %s. Nothing was installed."
                             % par)


def install(items):
    done = []
    for src, dst, b in items:
        tmp = dst + ".tmp_install_%s" % sha(b)[:12]
        with open(tmp, "xb") as fh:
            fh.write(b)
        if open(tmp, "rb").read() != b:
            os.remove(tmp)
            raise SystemExit(PREFIX + "FAILED: read-back mismatch on %s; installed so far: %s" % (tmp, done))
        try:
            os.rename(tmp, dst)
        except OSError:
            os.remove(tmp)
            raise SystemExit(PREFIX + "FAILED: %s appeared during install; installed so far: %s" % (dst, done))
        if open(dst, "rb").read() != b:
            raise SystemExit(PREFIX + "FAILED: %s differs after rename; installed so far: %s" % (dst, done))
        done.append(dst)
        print("INSTALLED %s %s" % (sha(b), dst))
    return done


def main(argv):
    if argv[:1] == ["--selftest"]:
        return selftest()
    dry = "--dry" in argv
    argv = [a for a in argv if a != "--dry"]
    pairs = []
    i = 0
    while i < len(argv):
        a = argv[i]
        if a == "--pair":
            src, dst = argv[i + 1], argv[i + 2]
            want = None
            i += 3
            if i < len(argv) and argv[i] == "--sha":
                want = argv[i + 1]
                i += 2
            pairs.append((src, dst, want))
        elif a == "--manifest":
            for r in json.load(open(argv[i + 1], encoding="utf-8")):
                pairs.append((r["src"], r["dst"], r.get("sha256")))
            i += 2
        else:
            raise SystemExit(PREFIX + "unknown argument %s\n%s" % (a, __doc__))
    if not pairs:
        raise SystemExit(PREFIX + "nothing to install\n" + __doc__)
    items = preflight(pairs)
    dest_check(items)
    if dry:
        for src, dst, b in items:
            print("DRY_OK %s %s -> %s" % (sha(b), src, dst))
        return 0
    install(items)
    return 0


def selftest():
    import subprocess
    import tempfile
    fails = []

    def check(name, cond, detail=""):
        print(("PASS " if cond else "FAIL ") + name + ("" if cond else "  " + detail[-400:]))
        if not cond:
            fails.append(name)

    base = tempfile.mkdtemp(prefix="coi_selftest_")
    src = os.path.join(base, "src")
    dst = os.path.join(base, "dst")
    os.makedirs(src)
    os.makedirs(dst)
    files = {"lf.py": b"a = 1\nb = 2\n", "crlf.py": b"a = 1\r\nb = 2\r\n", "cr.py": b"a = 1\rb = 2\n",
             "mixed.py": b"a = 1\nb = 2\r\nc = 3\n", "bom.py": b"\xef\xbb\xbfa = 1\n", "latin.py": b"a = '\xe9'\n",
             "lf2.py": b"c = 3\n", "existing.py": b"old\n"}
    for n, b in files.items():
        open(os.path.join(src, n), "wb").write(b)
    open(os.path.join(dst, "existing.py"), "wb").write(b"live\n")

    def listing():
        return sorted((n, open(os.path.join(dst, n), "rb").read()) for n in os.listdir(dst))

    me = os.path.realpath(__file__)

    def run(*args):
        return subprocess.run([sys.executable, "-B", me, *args], capture_output=True, text=True, encoding="utf-8")

    def S(n):
        return os.path.join(src, n)

    def D(n):
        return os.path.join(dst, n)

    before = listing()
    for n, frag in (("crlf.py", "CRLF"), ("cr.py", "bare CR"), ("mixed.py", "line 2"), ("bom.py", "BOM"),
                    ("latin.py", "not UTF-8")):
        r = run("--pair", S(n), D(n))
        check("refuses %s (%s) and leaves the destination dir as it was" % (n, frag),
              r.returncode != 0 and frag in r.stderr and listing() == before, r.stderr)
    r = run("--pair", S("lf.py"), D("a.py"), "--pair", S("crlf.py"), D("b.py"), "--pair", S("lf2.py"), D("c.py"))
    check("one CRLF source in a batch installs nothing, not even the LF ones before it",
          r.returncode != 0 and "CRLF" in r.stderr and listing() == before, r.stderr + repr(listing()))
    r = run("--pair", S("crlf.py"), os.path.join(base, "no_such_dir", "x.py"))
    check("CR is refused before the destination is even examined (missing parent is not reported)",
          r.returncode != 0 and "CRLF" in r.stderr and "parent" not in r.stderr, r.stderr)
    r = run("--pair", S("existing.py"), D("existing.py"))
    check("refuses an existing destination and keeps its bytes",
          r.returncode != 0 and "destination exists" in r.stderr and listing() == before, r.stderr)
    r = run("--pair", S("lf.py"), D("a.py"), "--sha", "0" * 64)
    check("refuses a source digest mismatch", r.returncode != 0 and "expected" in r.stderr and listing() == before,
          r.stderr)
    r = run("--pair", S("lf.py"), D("a.py"), "--pair", S("lf2.py"), D("a.py"))
    check("refuses two pairs with one destination", r.returncode != 0 and "one destination" in r.stderr, r.stderr)
    r = run("--pair", S("lf.py"), D("a.py"), "--dry")
    check("--dry writes nothing", r.returncode == 0 and "DRY_OK" in r.stdout and listing() == before, r.stdout)
    want = sha(files["lf.py"])
    r = run("--pair", S("lf.py"), D("a.py"), "--sha", want, "--pair", S("lf2.py"), D("c.py"))
    check("installs LF sources with the right bytes and digests",
          r.returncode == 0 and open(D("a.py"), "rb").read() == files["lf.py"] and
          open(D("c.py"), "rb").read() == files["lf2.py"] and ("INSTALLED %s" % want) in r.stdout, r.stdout + r.stderr)
    check("no temp files are left", not [n for n in os.listdir(dst) if ".tmp_install_" in n], repr(os.listdir(dst)))
    man = os.path.join(base, "m.json")
    json.dump([{"src": S("lf.py"), "dst": D("m1.py")}, {"src": S("cr.py"), "dst": D("m2.py")}], open(man, "w"))
    after_ok = listing()
    r = run("--manifest", man)
    check("a manifest with a bare-CR source installs nothing", r.returncode != 0 and listing() == after_ok, r.stderr)
    import shutil
    shutil.rmtree(base)
    print("SELFTEST", "GREEN" if not fails else "RED", "%d failed" % len(fails))
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
