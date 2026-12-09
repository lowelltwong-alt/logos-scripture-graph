#!/usr/bin/env python3
"""Adapt the 1 Corinthians toolkit members to John, deterministically, and record how.

Lineage: 1Cor/tools/<name> -> John/tools/<name>, modelled on 1Cor/tools/_adapt_tools_1cor.py bcf1c7d2ea60 (Dan -> 1Cor).
Both books are read on WEB plus the committed Greek substrate (RP primary, SBLGNT secondary), so the witness binding
carries over; what does not carry over is 1 Corinthians' IDENTITY numbering. John is offset zero with an exact
exception set (john_lib: SBL_ABSENT = {5:4}, which WEB and RP print and SBLGNT does not; PA_ALTERNATE, the 11 verses of
7:53-8:11 where RP ships an alternate text; SBLGNT's double brackets around 7:53-8:11). Two passes, both exact:
  1. CODE TOKENS. Using Python's tokenizer, every NAME token, non-docstring string token and f-string segment has
     its book token swapped. A Python NAME cannot begin with a digit, so NAMES and STRINGS take different maps:
         NAME:   cor_lib -> john_lib,  COR -> JOHN,   Cor -> John
         STRING: cor_lib -> john_lib,  1COR -> JOHN,  1Cor -> John,  1cor -> john
     Each swap matches the book token only as a whole token. "1 Corinthians" and "Corinthians" are NOT swapped: they
     usually sit inside a 1 Corinthians FACT that a swap would turn into a false John claim; they are left for the
     residual scan. Docstrings and comments are NOT swapped by this pass, for the same reason.
  2. PROSE, FIXTURES AND LOGIC. Per-tool exact-count substitutions (SUBS in the spec). Each `old` must occur exactly
     the stated number of times in the output so far, or the run refuses.
Then a residual scan lists every line that still carries:
  - a 1 Corinthians token (1Cor, 1COR, 1cor, Cor, COR, cor_lib, cor_p0, Corinth...) or a 1 Corinthians-only fact
    (437 verses, 16 chapters);
  - the word "identity" (1 Corinthians' numbering claim, false for John at 5:4 on the SBLGNT face; every site must
    be rewritten or kept with its reason);
  - a Daniel or Ezekiel token, a Hebrew Bible fact pattern or any Hebrew character (carried into 1Cor's tools as
    KEEP lines; each must be re-justified for John, not inherited);
  - a John ref that names no verse on its face, including any sbl:John.5.4 (SBLGNT does not print 5:4).
A line may remain only if it is listed in KEEP with its reason.

Modes:
  --stage DIR   write the adapted files to DIR (a scratch directory), compile them, print the residual report
  --install DIR copy staged files from DIR into John/tools (this file's own directory); refuses if a residual is
                unresolved, if a target exists and differs, or if the staged file no longer matches a fresh adaptation.
                It is the orchestrator's mode, never the porting lane's.
Option:
  --extra-spec PATH  adapt ONLY the tools named by that spec file's TOOLS, with its SUBS and KEEP, instead of the
                base spec. The file may also define RENAME {john_name: cor_name}. A tool the base spec already
                adapts is refused.
Protected (never written by this script): john_lib.py, TOOLKIT.md, _toolkit_selfcheck.py, _adapt_tools_john.py,
_adapt_tools_john_spec.py.
"""
from __future__ import annotations

import hashlib
import io
import json
import py_compile
import re
import sys
import tokenize
from pathlib import Path

JOHN_TOOLS = Path(__file__).resolve().parent
SP = JOHN_TOOLS.parent.parent
COR_TOOLS = SP / "1Cor" / "tools"
PROTECTED = {"john_lib.py", "TOOLKIT.md", "_toolkit_selfcheck.py", "_adapt_tools_john.py", "_adapt_tools_john_spec.py"}
sys.path.insert(0, str(JOHN_TOOLS))
from _adapt_tools_john_spec import KEEP, SUBS, TOOLS  # noqa: E402  {tool: [(old, new, count)]}, {tool: [(substr, why)]}
from john_lib import LAST_VERSE, sbl_prints  # noqa: E402  offset zero; SBLGNT lacks 5:4

# every John ref left in an adapted file must exist on its face (a fixture carried from 1 Corinthians may not);
# 1John/2John/3John never match (the lookbehind refuses a digit)
JOHNREF = re.compile(r"(?<![\w.])(?:(web|rp|sbl):)?John\.(\d+)\.(\d+)")
HEBREW = re.compile("[֐-׿יִ-ﭏ]")
FACT = re.compile(
    r"(?<![A-Za-z0-9])(?:1Cor|1COR|1cor)(?![a-z])|[Cc]orinth|cor_lib|cor_p0"     # 1 Corinthians tokens
    r"|(?:(?<![A-Za-z])|(?<=\\b))(?:Cor(?![a-z])|COR(?![A-Z]))"
    r"|\b437\b|\b16 chapters"                                                 # 1 Corinthians facts
    r"|[Ii]dentit"                                                            # the numbering claim
    r"|(?:(?<![A-Za-z])|(?<=\\b))(?:Daniel|DANIEL|[Dd]an(?![a-z])|DAN(?![A-Z]))|[Ee]zek|EZEK"
    r"|[Aa]ramaic|ARAMAIC|[Oo][Ss][Hh][Bb]|\bWLC\b|\bMT\b"
    r"|[Qq]ere\b|[Kk]etiv|\bK/Q\b|[Pp]aseq|[Pp]arashah|[Ss]amekh|[Mm]aqaf")
_NAME_MAP = [(re.compile(r"cor_lib"), "john_lib"), (re.compile(r"(?:(?<![A-Za-z])|(?<=\\b))COR(?![A-Z])"), "JOHN"),
             (re.compile(r"(?:(?<![A-Za-z])|(?<=\\b))Cor(?![a-z])"), "John")]
_STR_MAP = [(re.compile(r"cor_lib"), "john_lib"), (re.compile(r"(?<![A-Za-z0-9])1COR(?![A-Z])"), "JOHN"),
            (re.compile(r"(?<![A-Za-z0-9])1Cor(?![a-z])"), "John"),
            (re.compile(r"(?<![A-Za-z0-9])1cor(?![a-z])"), "john")]
TOKEN_MAP = {"name": [(p.pattern, n) for p, n in _NAME_MAP], "string": [(p.pattern, n) for p, n in _STR_MAP]}


def swap(s: str, table) -> str:
    for pat, new in table:
        s = pat.sub(new, s)
    return s


def pass1(src: str) -> str:
    lines = src.splitlines(keepends=True)
    edits = []
    prev = None
    fmid = getattr(tokenize, "FSTRING_MIDDLE", -1)
    for t in tokenize.generate_tokens(io.StringIO(src).readline):
        if t.type in (tokenize.NL, tokenize.NEWLINE, tokenize.INDENT, tokenize.DEDENT, tokenize.COMMENT):
            if t.type == tokenize.NEWLINE:
                prev = t
            continue
        table = None
        if t.type == tokenize.NAME:
            table = _NAME_MAP
        elif t.type == fmid:
            table = _STR_MAP
        elif t.type == tokenize.STRING:
            triple = t.string.lstrip("rbuRBUfF").startswith(('"""', "'''"))
            is_doc = triple and (prev is None or prev.type == tokenize.NEWLINE or prev.string == ":")
            table = None if is_doc else _STR_MAP
        if table is not None:
            (sr, sc), (er, ec) = t.start, t.end
            # the SOURCE slice, not t.string: an f-string middle reports '{{' as '{' in t.string
            if sr == er:
                text = lines[sr - 1][sc:ec]
            else:
                text = lines[sr - 1][sc:] + "".join(lines[sr:er - 1]) + lines[er - 1][:ec]
            new = swap(text, table)
            if new != text:
                edits.append((t.start, t.end, new))
        prev = t
    for (sr, sc), (er, ec), new in reversed(edits):
        if sr != er:
            head, tail = lines[sr - 1][:sc], lines[er - 1][ec:]
            lines[sr - 1:er] = [head + new + tail]
        else:
            lines[sr - 1] = lines[sr - 1][:sc] + new + lines[sr - 1][ec:]
    return "".join(lines)


RENAME: dict[str, str] = {}   # {john_name: cor_name}; set only by --extra-spec


def load_extra(path: Path) -> None:
    """Replace TOOLS/SUBS/KEEP with an extra spec file's own (see --extra-spec)."""
    global TOOLS, SUBS, KEEP, RENAME
    import importlib.util
    spec = importlib.util.spec_from_file_location("_extra_spec", str(path))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    clash = sorted(set(mod.TOOLS) & set(TOOLS))
    if clash:
        raise SystemExit("REFUSED: the base spec already adapts %s" % clash)
    TOOLS, SUBS, KEEP = list(mod.TOOLS), dict(mod.SUBS), dict(getattr(mod, "KEEP", {}))
    RENAME = dict(getattr(mod, "RENAME", {}))


def residual_of(name: str, out: str) -> list[str]:
    keeps = KEEP.get(name, [])
    residual = []
    for i, line in enumerate(out.splitlines(), 1):
        kept = any(k in line for k, _why in keeps)
        if (FACT.search(line) or HEBREW.search(line)) and not kept:
            residual.append("%s:%d: %s" % (name, i, line.strip()[:150]))
        for m in JOHNREF.finditer(line):
            face, c, v = m.group(1), int(m.group(2)), int(m.group(3))
            if v < 1 or v > LAST_VERSE.get(c, 0):
                residual.append("%s:%d: NO SUCH VERSE %s" % (name, i, m.group(0)))
            elif face == "sbl" and not sbl_prints(c, v) and not kept:
                residual.append("%s:%d: NOT ON THE SBLGNT FACE %s" % (name, i, m.group(0)))
    return residual


def adapt(name: str) -> tuple[str, list[str]]:
    out = pass1((COR_TOOLS / RENAME.get(name, name)).read_text(encoding="utf-8"))
    for old, new, count in SUBS.get(name, []):
        n = out.count(old)
        if n != count:
            raise SystemExit("REFUSED %s: %r occurs %d times, spec says %d" % (name, old[:60], n, count))
        out = out.replace(old, new)
    return out, residual_of(name, out)


def main() -> int:
    sys.stdout.reconfigure(encoding="utf-8")
    if len(sys.argv) < 3:
        raise SystemExit("usage: _adapt_tools_john.py --stage|--install DIR [--extra-spec PATH]")
    mode, target = sys.argv[1], Path(sys.argv[2])
    if mode not in ("--stage", "--install"):
        raise SystemExit("REFUSED: unknown mode %s" % mode)
    report = {"mode": mode, "token_map": TOKEN_MAP, "tools": {}, "residual": []}
    if len(sys.argv) == 5 and sys.argv[3] == "--extra-spec":
        load_extra(Path(sys.argv[4]))
        report["extra_spec"] = {"path": sys.argv[4],
                                "sha256": hashlib.sha256(Path(sys.argv[4]).read_bytes()).hexdigest()[:16]}
    elif len(sys.argv) != 3:
        raise SystemExit("usage: _adapt_tools_john.py --stage|--install DIR [--extra-spec PATH]")
    if mode == "--stage" and target.resolve() in (JOHN_TOOLS, COR_TOOLS):
        raise SystemExit("REFUSED: --stage writes to a scratch directory, never a toolkit directory")
    for name in TOOLS:
        if name in PROTECTED:
            raise SystemExit("REFUSED: %s is protected" % name)
        out, residual = adapt(name)
        report["residual"].extend(residual)
        sha = hashlib.sha256(out.encode("utf-8")).hexdigest()
        src = COR_TOOLS / RENAME.get(name, name)
        report["tools"][name] = {"sha256": sha[:16], "source": src.name,
                                 "source_sha256": hashlib.sha256(src.read_bytes()).hexdigest()[:16]}
        if mode == "--stage":
            target.mkdir(parents=True, exist_ok=True)
            (target / name).write_text(out, encoding="utf-8", newline="\n")
            py_compile.compile(str(target / name), doraise=True)
    if mode == "--install":
        if report["residual"]:
            raise SystemExit("REFUSED: %d unresolved residual lines" % len(report["residual"]))
        for name in TOOLS:
            staged = (target / name).read_text(encoding="utf-8")
            fresh, _ = adapt(name)
            if staged != fresh:
                raise SystemExit("REFUSED: staged %s no longer matches a fresh adaptation" % name)
            dst = JOHN_TOOLS / name
            if dst.exists() and dst.read_text(encoding="utf-8") != fresh:
                raise SystemExit("REFUSED: %s exists and differs" % dst)
            dst.write_text(fresh, encoding="utf-8", newline="\n")
    report["residual_count"] = len(report["residual"])
    print(json.dumps(report, ensure_ascii=False, indent=0))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
