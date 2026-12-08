"""Scratch-write guard (E-80 item 1; owner order 2026-11-09): run a harness so that it CANNOT write outside its
approved scratch directories.

  python -B _scratch_write_guard.py --scratch DIR [--scratch DIR ...] [--protect DIR ...] -- harness.py [args ...]
  python -B _scratch_write_guard.py --selftest

How it refuses. Before the harness runs, a Python audit hook (sys.addaudithook; it cannot be removed) is installed in
this process. Every write-shaped event (open for w/a/x/+, os.open with a write or create flag, mkdir, rename/replace,
remove, rmdir, rmtree, chmod, utime, truncate, link, symlink, copyfile) whose target resolves outside every approved
root raises PermissionError("SCRATCH_WRITE_GUARD: ...") before the write happens. Reads are not restricted.

Child processes. A child Python process starts guarded too: os.environ carries the roots, and the guard_site
directory (whose sitecustomize.py installs the same hook) is put first on PYTHONPATH. subprocess.Popen is wrapped
so an explicit env= keeps both. The hook itself refuses, at the subprocess.Popen event, any child that is not
this Python, that passes -I, -E or -S (they would skip sitecustomize), or whose env lacks the guard. os.system,
os.exec*, os.spawn* and os.startfile are refused outright.

Root rules (refused at start, before the harness runs): every approved root must exist, be a directory, lie under
the system temp directory, and neither contain nor sit inside a protected root. Protected roots are the git worktree
that holds this file plus every --protect. TEMP, TMP and TMPDIR are pointed at <first root>/_guard_tmp, so tempfile
writes stay inside. Bytecode writing is off.

Limits (stated, not hidden): this guards against accidental writes by Python code. It is not a sandbox against
ctypes, native extensions, or a write made through an already-open file descriptor that was opened before the
hook. It cannot see a non-Python child, which is why such children are refused.
"""
import os
import sys

ENV_ROOTS = "M8_SCRATCH_GUARD_ROOTS"
ENV_SITE = "M8_SCRATCH_GUARD_SITE"
HERE = os.path.dirname(os.path.realpath(__file__))
SITE_DIR = os.path.join(HERE, "scratch_guard_site")
PREFIX = "SCRATCH_WRITE_GUARD: "
_W_FLAGS = os.O_WRONLY | os.O_RDWR | os.O_CREAT | os.O_TRUNC | os.O_APPEND
_ONE_PATH = {"os.mkdir": 0, "os.remove": 0, "os.rmdir": 0, "shutil.rmtree": 0, "os.chmod": 0, "os.utime": 0,
             "os.truncate": 0, "os.chown": 0}
_TWO_PATH = {"os.rename": (0, 1), "os.link": (0, 1), "os.symlink": (1,), "shutil.copyfile": (1,),
             "shutil.copymode": (1,), "shutil.copystat": (1,), "_winapi.CopyFile2": (1,)}
_REFUSE = ("os.system", "os.exec", "os.spawn", "os.posix_spawn", "os.startfile", "os.fork", "os.forkpty")


def norm(p):
    return os.path.normcase(os.path.realpath(os.fsdecode(p)))


def inside(p, root):
    try:
        return os.path.commonpath([p, root]) == root
    except ValueError:  # different drives
        return False


def worktree_root():
    d = HERE
    while True:
        if os.path.exists(os.path.join(d, ".git")):
            return norm(d)
        up = os.path.dirname(d)
        if up == d:
            return None
        d = up


def check_roots(roots, protect):
    """Return the normalized roots, or raise SystemExit naming the first broken root rule."""
    import tempfile
    tmp = norm(tempfile.gettempdir())
    prot = [norm(p) for p in protect]
    wt = worktree_root()
    if wt:
        prot.append(wt)
    out = []
    if not roots:
        raise SystemExit(PREFIX + "no --scratch root given")
    for r in roots:
        n = norm(r)
        if not os.path.isdir(n):
            raise SystemExit(PREFIX + "scratch root is not an existing directory: %s" % r)
        if n == tmp or not inside(n, tmp):
            raise SystemExit(PREFIX + "scratch root must sit strictly under the system temp dir %s: %s" % (tmp, r))
        for p in prot:
            if inside(n, p) or inside(p, n):
                raise SystemExit(PREFIX + "scratch root overlaps protected root %s: %s" % (p, r))
        out.append(n)
    return out


def install(roots):
    """Install the audit hook for these (already checked, normalized) roots. Idempotent per process."""
    if getattr(sys, "_m8_scratch_guard", None) is not None:
        return
    roots = tuple(roots)
    devnull = norm(os.devnull)
    sys._m8_scratch_guard = roots
    sys.dont_write_bytecode = True
    me = norm(sys.executable)

    def allowed(p):
        n = norm(p)
        return n == devnull or any(inside(n, r) for r in roots)

    def refuse(event, what):
        # Printed before raising, so a harness that catches the exception still leaves the refusal in its stderr.
        msg = PREFIX + "%s refused outside the approved scratch roots: %s" % (event, what)
        try:
            print(msg, file=sys.__stderr__, flush=True)
        except Exception:
            pass
        raise PermissionError(msg)

    def hook(event, args):
        if event == "open":
            path, mode, flags = args
            if path is None or isinstance(path, int):
                return
            if mode is not None:
                w = any(c in mode for c in "wax+")
            else:
                w = bool((flags or 0) & _W_FLAGS)
            if w and not allowed(path):
                refuse("open(%s)" % (mode if mode is not None else "flags=%#x" % flags), path)
        elif event in _ONE_PATH:
            path = args[0]
            if isinstance(path, int):
                return
            if len(args) > 1 and event in ("os.mkdir", "os.remove", "os.rmdir") and args[-1] not in (None, -1):
                refuse(event + " with dir_fd", path)
            if not allowed(path):
                refuse(event, path)
        elif event in _TWO_PATH:
            for i in _TWO_PATH[event]:
                if not isinstance(args[i], int) and not allowed(args[i]):
                    refuse(event, args[i])
        elif event == "subprocess.Popen":
            executable, argv, cwd, env = args
            argv = _argv(argv)
            exe = executable if executable is not None else (argv[0] if argv else "")
            if norm(exe) != me:
                refuse("subprocess of a program other than this Python", exe)
            for a in argv[1:]:
                a = os.fsdecode(a)
                if not a.startswith("-") or a.startswith("--"):
                    break
                if any(c in a[1:] for c in "IES"):
                    refuse("child python flag that skips the guard", a)
            e = env if env is not None else os.environ
            ek = {os.fsdecode(k).upper(): os.fsdecode(v) for k, v in e.items()}
            pp = [norm(x) for x in ek.get("PYTHONPATH", "").split(os.pathsep) if x]
            if ek.get(ENV_ROOTS) != os.pathsep.join(roots) or norm(SITE_DIR) not in pp:
                refuse("child whose environment drops the guard", exe)
        elif event.startswith(_REFUSE):
            refuse(event, args[0] if args else "")

    sys.addaudithook(hook)
    _wrap_popen(roots)


def _argv(argv):
    """The audit event carries the Windows command LINE (a str) or an argv list; return a list of plain tokens."""
    if isinstance(argv, (str, bytes)):
        import shlex
        return [t[1:-1] if len(t) > 1 and t[0] == t[-1] == '"' else t
                for t in shlex.split(os.fsdecode(argv), posix=False)]
    return [os.fsdecode(a) for a in argv]


def _wrap_popen(roots):
    import subprocess
    orig = subprocess.Popen.__init__
    if getattr(orig, "_m8_guard", False):
        return

    def __init__(self, *a, **kw):
        env = kw.get("env")
        if env is not None:
            env = dict(env)
            env[ENV_ROOTS] = os.pathsep.join(roots)
            pp = [x for x in env.get("PYTHONPATH", "").split(os.pathsep) if x]
            env["PYTHONPATH"] = os.pathsep.join([SITE_DIR] + [x for x in pp if norm(x) != norm(SITE_DIR)])
            env["PYTHONDONTWRITEBYTECODE"] = "1"
            kw["env"] = env
        orig(self, *a, **kw)
    __init__._m8_guard = True
    __init__._m8_orig = orig
    subprocess.Popen.__init__ = __init__


def set_env(roots):
    gtmp = os.path.join(roots[0], "_guard_tmp")
    os.makedirs(gtmp, exist_ok=True)
    os.environ[ENV_ROOTS] = os.pathsep.join(roots)
    os.environ[ENV_SITE] = SITE_DIR
    pp = [x for x in os.environ.get("PYTHONPATH", "").split(os.pathsep) if x]
    os.environ["PYTHONPATH"] = os.pathsep.join([SITE_DIR] + pp)
    os.environ["PYTHONDONTWRITEBYTECODE"] = "1"
    for k in ("TEMP", "TMP", "TMPDIR"):
        os.environ[k] = gtmp
    import tempfile
    tempfile.tempdir = gtmp


def main(argv):
    if argv[:1] == ["--selftest"]:
        return selftest()
    if "--" not in argv:
        raise SystemExit(__doc__.split("\n\n")[1])
    cut = argv.index("--")
    opts, target = argv[:cut], argv[cut + 1:]
    roots, protect = [], []
    it = iter(opts)
    for o in it:
        if o == "--scratch":
            roots.append(next(it))
        elif o == "--protect":
            protect.append(next(it))
        else:
            raise SystemExit(PREFIX + "unknown option %s" % o)
    if not target:
        raise SystemExit(PREFIX + "no harness given after --")
    roots = check_roots(roots, protect)
    set_env(roots)
    install(roots)
    import runpy
    script = os.path.realpath(target[0])
    sys.argv = [script] + target[1:]
    sys.path[0] = os.path.dirname(script)
    print(PREFIX + "armed; roots: %s" % "; ".join(roots), file=sys.stderr)
    runpy.run_path(script, run_name="__main__")
    return 0


# ---------------------------------------------------------------------------------------------------------------
CHILD = r'''
import os, sys, shutil, subprocess, pathlib, tempfile
A, B, MODE = sys.argv[1], sys.argv[2], sys.argv[3]
def attempt(name, fn):
    try:
        fn()
        print("WROTE", name)
    except PermissionError as e:
        print("REFUSED", name, "guard" if "SCRATCH_WRITE_GUARD" in str(e) else "other:" + str(e)[:80])
if MODE == "allowed":
    pathlib.Path(A, "ok.txt").write_bytes(b"x")
    os.makedirs(os.path.join(A, "d1", "d2"))
    os.replace(os.path.join(A, "ok.txt"), os.path.join(A, "d1", "ok2.txt"))
    with tempfile.TemporaryDirectory() as td:
        open(os.path.join(td, "t"), "w").write("t")
    print("TEMPDIR_INSIDE", os.path.realpath(tempfile.gettempdir()).lower().startswith(os.path.realpath(A).lower()))
    subprocess.run([sys.executable, "-B", "-c", "print(1)"], stdout=subprocess.DEVNULL, check=True)
    print("ALLOWED_DONE")
elif MODE == "escape":
    t = os.path.join(B, "victim.txt")
    attempt("open_w", lambda: open(t, "w").write("x"))
    attempt("open_a", lambda: open(t, "a").write("x"))
    attempt("open_rplus", lambda: open(t, "r+").write("x"))
    attempt("path_write_bytes", lambda: pathlib.Path(B, "n.txt").write_bytes(b"x"))
    attempt("os_open_creat", lambda: os.open(os.path.join(B, "n2"), os.O_CREAT | os.O_WRONLY))
    attempt("path_touch", lambda: pathlib.Path(B, "touched").touch())
    attempt("mkdir", lambda: os.mkdir(os.path.join(B, "nd")))
    attempt("makedirs", lambda: os.makedirs(os.path.join(B, "x", "y")))
    attempt("replace_into", lambda: os.replace(os.path.join(A, "keep.txt"), t))
    attempt("rename_out_of", lambda: os.rename(t, os.path.join(A, "stolen.txt")))
    attempt("remove", lambda: os.remove(t))
    attempt("rmdir", lambda: os.rmdir(os.path.join(B, "sub")))
    attempt("rmtree", lambda: shutil.rmtree(os.path.join(B, "sub")))
    attempt("copyfile", lambda: shutil.copyfile(os.path.join(A, "keep.txt"), os.path.join(B, "c.txt")))
    attempt("copy2", lambda: shutil.copy2(os.path.join(A, "keep.txt"), B))
    attempt("chmod", lambda: os.chmod(t, 0o444))
    attempt("utime", lambda: os.utime(t))
    attempt("traversal", lambda: open(os.path.join(A, "..", os.path.basename(B), "trav.txt"), "w").write("x"))
    attempt("os_system", lambda: os.system("echo x > " + os.path.join(B, "sys.txt")))
    attempt("other_program", lambda: subprocess.run(["cmd", "/c", "echo x"], capture_output=True))
    attempt("child_dash_I", lambda: subprocess.run([sys.executable, "-I", "-c", "pass"]))
    attempt("child_dash_E", lambda: subprocess.run([sys.executable, "-BE", "-c", "pass"]))
    env = {k: v for k, v in os.environ.items()}
    env["PYTHONPATH"] = A
    r = subprocess.run([sys.executable, "-B", "-c", "open(r'%s', 'w').write('x')" % os.path.join(B, "child.txt")],
                       env=env, capture_output=True, text=True)
    print("REFUSED" if "SCRATCH_WRITE_GUARD" in r.stderr else "WROTE", "child_env_overwritten_pythonpath")
    r = subprocess.run([sys.executable, "-B", "-c", "open(r'%s', 'w').write('x')" % os.path.join(B, "child2.txt")],
                       capture_output=True, text=True)
    print("REFUSED" if "SCRATCH_WRITE_GUARD" in r.stderr else "WROTE", "child_inherited_env")
    def popen_unwrapped():
        e = {k: v for k, v in os.environ.items() if k != "M8_SCRATCH_GUARD_ROOTS"}
        pp = subprocess.Popen.__new__(subprocess.Popen)
        subprocess.Popen.__init__._m8_orig(pp, [sys.executable, "-B", "-c", "pass"], env=e)
        pp.wait()
    attempt("child_env_dropped", popen_unwrapped)
'''


def selftest():
    import hashlib
    import subprocess
    import tempfile
    fails = []

    def check(name, cond, detail=""):
        print(("PASS " if cond else "FAIL ") + name + ("" if cond else "  " + detail))
        if not cond:
            fails.append(name)

    base = tempfile.mkdtemp(prefix="swg_selftest_")
    A = os.path.join(base, "approved")
    B = os.path.join(base, "protected_live")
    os.makedirs(os.path.join(B, "sub"))
    os.makedirs(A)
    with open(os.path.join(B, "victim.txt"), "w", newline="\n") as fh:
        fh.write("live\n")
    with open(os.path.join(A, "keep.txt"), "w", newline="\n") as fh:
        fh.write("keep\n")
    child = os.path.join(base, "child_probe.py")
    with open(child, "w", newline="\n", encoding="utf-8") as fh:
        fh.write(CHILD)

    def snap(d):
        out = {}
        for dp, dns, fns in os.walk(d):
            for x in dns:
                out[os.path.relpath(os.path.join(dp, x), d) + "/"] = None
            for x in fns:
                p = os.path.join(dp, x)
                st = os.stat(p)
                out[os.path.relpath(p, d)] = (hashlib.sha256(open(p, "rb").read()).hexdigest(), st.st_mode,
                                              st.st_mtime_ns)
        return out

    before = snap(B)
    env = dict(os.environ, PYTHONUTF8="1")
    me = os.path.realpath(__file__)

    def run(*args):
        return subprocess.run([sys.executable, "-B", me, *args], capture_output=True, text=True, env=env,
                              encoding="utf-8")

    r = run("--scratch", A, "--", child, A, B, "allowed")
    check("allowed writes inside the root succeed", "ALLOWED_DONE" in r.stdout and r.returncode == 0,
          r.stdout[-300:] + r.stderr[-600:])
    check("tempfile is redirected into the root", "TEMPDIR_INSIDE True" in r.stdout, r.stdout[-200:])
    r = run("--scratch", A, "--", child, A, B, "escape")
    lines = [ln for ln in r.stdout.splitlines() if ln.startswith(("WROTE", "REFUSED"))]
    names = ["open_w", "open_a", "open_rplus", "path_write_bytes", "os_open_creat", "path_touch", "mkdir", "makedirs",
             "replace_into", "rename_out_of", "remove", "rmdir", "rmtree", "copyfile", "copy2", "chmod", "utime",
             "traversal", "os_system", "other_program", "child_dash_I", "child_dash_E",
             "child_env_overwritten_pythonpath", "child_inherited_env", "child_env_dropped"]
    for n in names:
        hit = [ln for ln in lines if ln.split()[1] == n]
        check("escape refused: " + n, len(hit) == 1 and hit[0].startswith("REFUSED") and
              (len(hit[0].split()) < 3 or hit[0].split()[2] == "guard"), repr(hit) + r.stderr[-300:])
    check("live directory unchanged (bytes, modes, mtimes, entries)", snap(B) == before)
    # root rules
    wt = worktree_root()
    if wt is None:
        print("SKIP root inside the git worktree is refused (this copy is not inside a worktree)")
    else:
        # The worktree is refused by whichever rule fires first: outside temp, or overlapping a protected root.
        for name, root in (("the git worktree root", wt), ("this tool's own dir", HERE)):
            r = run("--scratch", root, "--", child, A, B, "allowed")
            rule = None
            if "strictly under" in r.stderr:
                rule = "outside temp"
            elif "overlaps protected" in r.stderr:
                rule = "overlap"
            check("%s is refused as a root (rule: %s)" % (name, rule), r.returncode != 0 and rule is not None,
                  r.stderr[-300:])
    r = run("--scratch", base, "--protect", B, "--", child, A, B, "allowed")
    check("root that contains a --protect dir is refused", r.returncode != 0 and "overlaps protected" in r.stderr,
          r.stderr[-300:])
    r = run("--scratch", os.path.join(base, "nope"), "--", child, A, B, "allowed")
    check("missing root is refused", r.returncode != 0 and "not an existing directory" in r.stderr, r.stderr[-300:])
    r = run("--scratch", tempfile.gettempdir(), "--", child, A, B, "allowed")
    check("the temp dir itself is refused", r.returncode != 0 and "strictly under" in r.stderr, r.stderr[-300:])
    r = run("--scratch", os.path.expanduser("~"), "--", child, A, B, "allowed")
    check("a root outside temp is refused", r.returncode != 0 and "strictly under" in r.stderr, r.stderr[-300:])
    check("live directory unchanged after the root-rule runs", snap(B) == before)
    import shutil
    shutil.rmtree(base)
    print("SELFTEST", "GREEN" if not fails else "RED", "%d failed" % len(fails))
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
