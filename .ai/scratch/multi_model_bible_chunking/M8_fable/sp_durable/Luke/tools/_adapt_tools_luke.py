#!/usr/bin/env python3
"""Adapt the Romans toolkit members to Luke, deterministically, and record how.

Lineage: Rom/tools/<name> -> Luke/tools/<name>, ported 2026-12-09 from Rom/tools/_adapt_tools_rom.py 7f6aac6c297e
(John -> Romans, with its two installed fixes), itself ported from John/tools/_adapt_tools_john.py (1Cor -> John). The
Romans members carry John's closed-cycle amendments and Romans' Phase 0 fixes; they are the source pinned here (the
Mark session made the same choice). Both books are read on WEB plus the committed Greek substrate (RP primary, SBLGNT
secondary), so the witness binding carries over; what does not carry over is Romans' exception set. Luke is offset
zero with its own exact exception set (luke_lib: SBL_ABSENT = {23:17}, which WEB and RP print and SBLGNT does not;
WEB_EMPTY = {17:36}, an empty, footnote-only WEB marker INSIDE chapter 17, so 17:37 follows it). LAST_VERSE in
luke_lib is the last verse NUMBER (37 in chapter 17) and VERSES is the verse set; the inventory count is VERSE_COUNT.
Romans' doxology (14:24-26) and its 16:25 marker do not exist in Luke; Luke 14:24-26 and 16:20 are ordinary verses.
Two passes, both exact:
  1. CODE TOKENS. Using Python's tokenizer, every NAME token, non-docstring string token and f-string segment has
     its book token swapped:
         NAME:   rom_lib -> luke_lib,  ROM -> LUKE,  Rom -> Luke
         STRING: rom_lib -> luke_lib,  ROM -> LUKE,  Rom -> Luke,  rom -> luke
     Each swap matches the book token only as a whole token (Romans, ROMANS, from, prompt never match). Docstrings and
     comments are NOT swapped by this pass: they usually carry a Romans FACT that a swap would turn into a false Luke
     claim; they are left for the residual scan.
  2. PROSE, FIXTURES AND LOGIC. Per-tool exact-count substitutions (SUBS in the spec). Each `old` must occur exactly
     the stated number of times in the output so far, or the run refuses.
Then a residual scan lists every line that still carries:
  - a Romans token (Rom, ROM, rom, Romans, ROMANS, rom_lib, rom_p0) or a Romans-only fact (433 or 430 verses,
    14:24-26, 16:25-27, the doxology, the RP file ROM.csv or a LUKE.csv the token pass may have made: Luke's RP file is
    LUK.csv) or a WEB member name (eng-web);
  - 16:20 and "16 chapters" (Romans facts; 16:20 is also a Luke verse): each site is re-checked, never inherited;
  - any LAST_VERSE[...] or LAST_VERSE.get(...) site: luke_lib's LAST_VERSE is a verse NUMBER, so a walk over
    range(1, LAST_VERSE[c] + 1) visits the 17:36 marker; each site must walk VERSES / iter_verses(), skip WEB_EMPTY,
    or be kept with its reason (gap G5);
  - a John token or fact still carried in the Romans members (John, 879/878, 21 chapters, 5:4, 7:53, 8:11, the
    pericope / PA / PA.csv, double brackets: Luke has none);
  - a 1 Corinthians token or fact (1Cor, 437);
  - the word "identity" (Luke is not identity: SBLGNT lacks 23:17; every site must be rewritten or kept with its
    reason);
  - a Daniel or Ezekiel token, a Hebrew Bible fact pattern or any Hebrew character (each must be re-justified for
    Luke, not inherited);
  - a Luke ref that names no verse (luke_lib.web_to_greek is None: out of range, or the 17:36 marker), and an sbl:
    ref on an SBL_ABSENT verse (SBLGNT does not print it).
A line may remain only if it is listed in KEEP with its reason.

Modes:
  --stage DIR   write the adapted files to DIR (a scratch directory), compile them, print the residual report
  --install DIR copy staged files from DIR into Luke/tools (this file's own directory); refuses if a residual is
                unresolved, if a target exists and differs, or if the staged file no longer matches a fresh adaptation.
                It is the orchestrator's mode, never the porting lane's.
Option:
  --extra-spec PATH  adapt ONLY the tools named by that spec file's TOOLS, with its SUBS and KEEP, instead of the
                base spec. The file may also define RENAME {luke_name: rom_name}. A tool the base spec already
                adapts is refused.
Protected (never written by this script): luke_lib.py, TOOLKIT.md, _toolkit_selfcheck.py, _adapt_tools_luke.py,
_adapt_tools_luke_spec.py.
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

LUKE_TOOLS = Path(__file__).resolve().parent
SP = LUKE_TOOLS.parent.parent
SRC_TOOLS = SP / "Rom" / "tools"   # read only; pinned per tool in the report
PROTECTED = {"luke_lib.py", "TOOLKIT.md", "_toolkit_selfcheck.py", "_adapt_tools_luke.py", "_adapt_tools_luke_spec.py"}
sys.path.insert(0, str(LUKE_TOOLS))
from _adapt_tools_luke_spec import KEEP, SUBS, TOOLS  # noqa: E402  {tool: [(old, new, count)]}, {tool: [(substr, why)]}
from luke_lib import sbl_prints, web_to_greek  # noqa: E402  offset zero; SBLGNT lacks 23:17; 17:36 is no verse

# every Luke ref left in an adapted file must name a verse (a fixture carried from Romans may not)
LUKEREF = re.compile(r"(?<![\w.])(?:(web|rp|sbl):)?Luke\.(\d+)\.(\d+)")
HEBREW = re.compile("[֐-׿יִ-ﭏ]")
FACT = re.compile(
    r"(?:(?<![A-Za-z0-9])|(?<=\\b))(?:Rom|ROM|rom)(?![a-z])|[Rr]omans|ROMANS|rom_lib|rom_p0"    # Romans tokens
    r"|\b43[03]\b|\b14:2[456]\b|\b16:2[5-7]\b|[Dd]oxolog|DOXOLOG|ROM\.csv|LUKE\.csv|eng-web"  # Romans facts
    r"|\b16:20\b|\b16 chapters"                                             # Romans facts; 16:20 is a Luke verse too
    r"|LAST_VERSE\[|LAST_VERSE\.get\("                                       # G5: a NUMBER, not a count, in Luke
    r"|(?:(?<![A-Za-z0-9])|(?<=\\b))(?:John|JOHN|john)(?![a-z])|john_lib|john_p0|\bJHN\b|\bJOH\b"  # John tokens
    r"|\b87[89]\b|\b21 chapters|\b5:4\b|\b7:53\b|\b8:11\b|[Pp]ericope|\bPA\b|PA\.csv|[\u27e6\u27e7]"  # John facts
    r"|(?<![A-Za-z0-9])(?:1Cor|1COR|1cor)(?![a-z])|[Cc]orinth|cor_lib|cor_p0"     # 1 Corinthians tokens
    r"|(?:(?<![A-Za-z])|(?<=\\b))(?:Cor(?![a-z])|COR(?![A-Z]))"
    r"|\b437\b"                                                               # 1 Corinthians facts
    r"|[Ii]dentit"                                                            # the numbering claim
    r"|(?:(?<![A-Za-z])|(?<=\\b))(?:Daniel|DANIEL|[Dd]an(?![a-z])|DAN(?![A-Z]))|[Ee]zek|EZEK"
    r"|[Oo][Ss][Hh][Bb]|\bWLC\b|\bMT\b"
    r"|[Qq]ere\b|[Kk]etiv|\bK/Q\b|[Pp]aseq|[Pp]arashah|[Ss]amekh|[Mm]aqaf")
_NAME_MAP = [(re.compile(r"rom_lib"), "luke_lib"), (re.compile(r"(?:(?<![A-Za-z0-9])|(?<=_))ROM(?![A-Z])"), "LUKE"),
             (re.compile(r"(?:(?<![A-Za-z0-9])|(?<=_))Rom(?![a-z])"), "Luke")]
_STR_MAP = [(re.compile(r"rom_lib"), "luke_lib"), (re.compile(r"(?<![A-Za-z0-9])ROM(?![A-Z])"), "LUKE"),
            (re.compile(r"(?<![A-Za-z0-9])Rom(?![a-z])"), "Luke"),
            (re.compile(r"(?<![A-Za-z0-9])rom(?![a-z])"), "luke")]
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


RENAME: dict[str, str] = {}   # {luke_name: rom_name}; set only by --extra-spec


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
        for m in LUKEREF.finditer(line):
            face, c, v = m.group(1), int(m.group(2)), int(m.group(3))
            if web_to_greek(c, v) is None and not any(m.group(0) in k for k, _why in keeps):
                residual.append("%s:%d: NO SUCH VERSE %s" % (name, i, m.group(0)))  # exempt only by a KEEP naming this exact ref
            elif face == "sbl" and not sbl_prints(c, v) and not kept:
                residual.append("%s:%d: NOT ON THE SBLGNT FACE %s" % (name, i, m.group(0)))
    return residual


def adapt(name: str) -> tuple[str, list[str]]:
    out = pass1((SRC_TOOLS / RENAME.get(name, name)).read_text(encoding="utf-8"))
    for old, new, count in SUBS.get(name, []):
        n = out.count(old)
        if n != count:
            raise SystemExit("REFUSED %s: %r occurs %d times, spec says %d" % (name, old[:60], n, count))
        out = out.replace(old, new)
    return out, residual_of(name, out)


def main() -> int:
    sys.stdout.reconfigure(encoding="utf-8")
    if len(sys.argv) < 3:
        raise SystemExit("usage: _adapt_tools_luke.py --stage|--install DIR [--extra-spec PATH]")
    mode, target = sys.argv[1], Path(sys.argv[2])
    if mode not in ("--stage", "--install"):
        raise SystemExit("REFUSED: unknown mode %s" % mode)
    report = {"mode": mode, "token_map": TOKEN_MAP, "tools": {}, "residual": []}
    if len(sys.argv) == 5 and sys.argv[3] == "--extra-spec":
        load_extra(Path(sys.argv[4]))
        report["extra_spec"] = {"path": sys.argv[4],
                                "sha256": hashlib.sha256(Path(sys.argv[4]).read_bytes()).hexdigest()[:16]}
    elif len(sys.argv) != 3:
        raise SystemExit("usage: _adapt_tools_luke.py --stage|--install DIR [--extra-spec PATH]")
    if mode == "--stage" and target.resolve() in (LUKE_TOOLS, SRC_TOOLS):
        raise SystemExit("REFUSED: --stage writes to a scratch directory, never a toolkit directory")
    for name in TOOLS:
        if name in PROTECTED:
            raise SystemExit("REFUSED: %s is protected" % name)
        out, residual = adapt(name)
        report["residual"].extend(residual)
        sha = hashlib.sha256(out.encode("utf-8")).hexdigest()
        src = SRC_TOOLS / RENAME.get(name, name)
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
            dst = LUKE_TOOLS / name
            if dst.exists() and dst.read_text(encoding="utf-8") != fresh:
                raise SystemExit("REFUSED: %s exists and differs" % dst)
            dst.write_text(fresh, encoding="utf-8", newline="\n")
    report["residual_count"] = len(report["residual"])
    print(json.dumps(report, ensure_ascii=False, indent=0))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
