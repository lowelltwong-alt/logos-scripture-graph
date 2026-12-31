"""Build the campaign's index of one book as it WOULD be after an install. The overlay is that of check_staged_trail_v2.py; the generator is the campaign's own, unchanged.
usage (from sp_durable): staged_index.v2.py M8_ROOT BOOK FINAL_ROWS OUT_DIR REL=STAGED [...]"""
import fnmatch, io, os, sys
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8")
m8, book, final, outdir, *subs = sys.argv[1:]; SP = Path(m8) / "sp_durable"; key = lambda p: os.path.normcase(os.path.abspath(str(p)))  # noqa: E731
MAP, NEW = {}, []
for s in subs:
    rel, src = s.split("=", 1); p = SP / rel; MAP[key(p)] = Path(src).read_bytes()
    if not p.exists(): NEW.append(p)
hit = dict.fromkeys(MAP, 0); rb, rt, op, isf, ex, gl, rg = Path.read_bytes, Path.read_text, Path.open, Path.is_file, Path.exists, Path.glob, Path.rglob
def read_bytes(self):
    k = key(self)
    if k in MAP: hit[k] += 1; return MAP[k]
    return rb(self)
def read_text(self, encoding=None, errors=None, *a, **k):
    return read_bytes(self).decode(encoding or "utf-8", errors or "strict").replace("\r\n", "\n") if key(self) in MAP else rt(self, encoding, errors, *a, **k)
def open_(self, mode="r", *a, **k):
    if key(self) not in MAP: return op(self, mode, *a, **k)
    assert "r" in mode and "+" not in mode, "the check tried to write"; b = read_bytes(self)
    return io.BytesIO(b) if "b" in mode else io.StringIO(b.decode("utf-8"))
def extra(self, pat, deep):
    me = key(self) + os.sep
    for p in NEW:
        k = key(p)
        if not k.startswith(me): continue
        r = p.as_posix()[len(self.as_posix()) + 1:] if p.as_posix().startswith(self.as_posix()) else k[len(me):].replace(os.sep, "/")
        if deep: ok = fnmatch.fnmatchcase(p.name, pat) if "/" not in pat else fnmatch.fnmatchcase("/" + r, "*/" + pat.replace("**/", "*"))
        elif "**" in pat: ok = fnmatch.fnmatchcase(r, pat.replace("**/", "*"))
        else: ok = r.count("/") == pat.count("/") and fnmatch.fnmatchcase(r, pat)
        if ok: yield self / r
Path.read_bytes, Path.read_text, Path.open = read_bytes, read_text, open_
Path.is_file = lambda self, *a, **k: key(self) in MAP or isf(self, *a, **k)
Path.exists = lambda self, *a, **k: key(self) in MAP or ex(self, *a, **k)
Path.glob = lambda self, pat, *a, **k: iter([*gl(self, pat, *a, **k), *extra(self, str(pat), False)])
Path.rglob = lambda self, pat, *a, **k: iter([*rg(self, pat, *a, **k), *extra(self, str(pat), True)])
sys.path.insert(0, str(SP / "campaign/decision_index")); import gen_decision_index as C  # noqa: E402
# v2: the generator lists the book's folders with os.scandir, which the overlay above can't reach, so v1 gave a NEW file no step and no line in the side lists. Here each new file is added to that list.
T = next(c for c in vars(C).values() if isinstance(c, type) and "files" in vars(c) and "snapshot" in "".join(vars(c))); listed = T.files
def files(self, book_):
    first = book_ not in self.listing; out = listed(self, book_)
    if first and book_ == book: out = self.listing[book_] = sorted({*out, *(p.relative_to(Path(m8)).as_posix() for p in NEW)})
    return out
T.files = files
sys.argv = ["gen_decision_index.py", "--m8", m8, "--out", outdir, "--open-book", book, "--final", final, "--lean"]
try: rc = C.main()
except SystemExit as e: rc = e.code
print("staged reads:", {s.split("=", 1)[0]: hit[key(SP / s.split("=", 1)[0])] for s in subs})
sys.exit(3 if not all(hit.values()) else rc or 0)
