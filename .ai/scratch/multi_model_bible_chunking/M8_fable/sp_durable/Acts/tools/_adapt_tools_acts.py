#!/usr/bin/env python3
"""Adapt the Romans toolkit members to Acts, deterministically, and record how.

Lineage: Rom/tools/<name> -> Acts/tools/<name>, written 2026-12-09 from Rom/tools/_adapt_tools_rom.py 7f6aac6c297e
(John -> Romans), itself modelled on John's and 1 Corinthians' adapters. Both books are read on WEB plus the committed
Greek substrate (RP primary, SBLGNT secondary), so the witness binding carries over; what does not carry over is
Romans' exception set, and one assumption: rom_lib's LAST_VERSE was a verse COUNT. Acts has interior WEB empty markers
(acts_lib: WEB_EMPTY = {8:37, 15:34, 24:7}; NONE_PRINTS = {8:37, 15:34}; RP prints 24:7 only from ACT24.csv;
SBL_ABSENT = {24:7, 28:29}; SBL_RENUMBERED = {19:41 -> 19:40}), so every LAST_VERSE / VERSE_COUNT use in a ported tool
is flagged for a re-check. Two passes, both exact:
  1. CODE TOKENS. Using Python's tokenizer, every NAME token, non-docstring string token and f-string segment has
     its book token swapped:
         NAME:   rom_lib -> acts_lib,  ROM -> ACTS,  Rom -> Acts
         STRING: rom_lib -> acts_lib,  ROM -> ACTS,  Rom -> Acts,  rom -> acts
     Each swap matches the book token only as a whole token (Romans, FROM, PROMPT, from never match). Docstrings and
     comments are NOT swapped by this pass: they usually carry a Romans FACT that a swap would turn into a false Acts
     claim; they are left for the residual scan.
  2. PROSE, FIXTURES AND LOGIC. Per-tool exact-count substitutions (SUBS in the spec). Each `old` must occur exactly
     the stated number of times in the output so far, or the run refuses.
Then a residual scan lists every line that still carries:
  - a Romans token (Rom, ROM, rom, rom_lib, rom_p0, Romans, ROMANS) or a Romans-only fact (433 or 430 verses,
    16 chapters, 14:24, 14:25, 14:26, 16:25, 16:20, doxology);
  - a John or 1 Corinthians token or fact the Romans tools still carry (John, JHN, JOH, 879, 878, 21 chapters, 5:4,
    7:53, 8:11, pericope, PA, PA.csv, double brackets, 1Cor, cor_lib, 437);
  - the word "identity" (Acts is not identity) and every LAST_VERSE / VERSE_COUNT / TOTAL_VERSES use (Acts' last verse
    differs from its count in chapters 8, 15 and 24);
  - a Daniel or Ezekiel token, a Hebrew Bible fact pattern or any Hebrew character;
  - an Acts ref that names no verse on any face (8:37 and 15:34 among them), a web: ref at 24:7 (WEB prints only an
    empty marker), and any sbl: ref SBLGNT does not print (19:41, 24:7, 28:29).
A line may remain only if it is listed in KEEP with its reason.

Modes:
  --stage DIR   write the adapted files to DIR (a scratch directory), compile them, print the residual report
  --install DIR copy staged files from DIR into Acts/tools (this file's own directory); refuses if a residual is
                unresolved, if a target exists and differs, or if the staged file no longer matches a fresh adaptation.
                It is the orchestrator's mode, never the porting lane's.
Option:
  --extra-spec PATH  adapt ONLY the tools named by that spec file's TOOLS, with its SUBS and KEEP, instead of the
                base spec. The file may also define RENAME {acts_name: rom_name}. A tool the base spec already
                adapts is refused.
Protected (never written by this script): acts_lib.py, TOOLKIT.md, _toolkit_selfcheck.py, _adapt_tools_acts.py,
_adapt_tools_acts_spec.py.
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

ACTS_TOOLS = Path(__file__).resolve().parent
SP = ACTS_TOOLS.parent.parent
ROM_TOOLS = SP / "Rom" / "tools"
PROTECTED = {"acts_lib.py", "TOOLKIT.md", "_toolkit_selfcheck.py", "_adapt_tools_acts.py", "_adapt_tools_acts_spec.py"}
sys.path.insert(0, str(ACTS_TOOLS))
from _adapt_tools_acts_spec import KEEP, SUBS, TOOLS  # noqa: E402  {tool: [(old, new, count)]}, {tool: [(substr, why)]}
from acts_lib import RP_VERSES, WEB_VERSES, sbl_prints  # noqa: E402  explicit faces; see the module docstring

# every Acts ref left in an adapted file must exist on its face (a fixture carried from Romans may not)
ACTSREF = re.compile(r"(?<![\w.])(?:(web|rp|sbl):)?Acts\.(\d+)\.(\d+)")
HEBREW = re.compile("[\u0590-\u05ff\ufb1d-\ufb4f]")
FACT = re.compile(
    r"(?:(?<![A-Za-z0-9])|(?<=\\b))(?:Rom|ROM|rom)(?![a-zA-Z])|rom_lib|rom_p0|Romans|ROMANS"   # Romans tokens
    r"|\b43[03]\b|\b16 chapters|\b14:2[456]\b|\b16:2[05]\b|[Dd]oxolog"                       # Romans facts
    r"|(?:(?<![A-Za-z0-9])|(?<=\\b))(?:John|JOHN|john)(?![a-z])|john_lib|\bJHN\b|\bJOH\b"     # John tokens
    r"|\b87[89]\b|\b21 chapters|\b5:4\b|\b7:53\b|\b8:11\b|[Pp]ericope|\bPA\b|PA\.csv|[\u27e6\u27e7]"
    r"|(?<![A-Za-z0-9])(?:1Cor|1COR|1cor)(?![a-z])|cor_lib|cor_p0|\b437\b"                  # 1 Corinthians
    r"|[Ii]dentit|(?:\b|(?<=_))(?:LAST_VERSE|VERSE_COUNT|TOTAL_VERSES)\b"                   # the numbering claims (2026-12-09: an underscore prefix too, e.g. MT_LAST_VERSE)
    r"|(?:(?<![A-Za-z])|(?<=\\b))(?:Daniel|DANIEL|[Dd]an(?![a-z])|DAN(?![A-Z]))|[Ee]zek|EZEK"
    r"|[Aa]ramaic|ARAMAIC|[Oo][Ss][Hh][Bb]|\bWLC\b|\bMT\b"
    r"|[Qq]ere\b|[Kk]etiv|\bK/Q\b|[Pp]aseq|[Pp]arashah|[Ss]amekh|[Mm]aqaf")
_NAME_MAP = [(re.compile(r"rom_lib"), "acts_lib"), (re.compile(r"(?:(?<![A-Za-z0-9])|(?<=_))ROM(?![A-Z])"), "ACTS"),
             (re.compile(r"(?:(?<![A-Za-z0-9])|(?<=_))Rom(?![a-z])"), "Acts")]
_STR_MAP = [(re.compile(r"rom_lib"), "acts_lib"), (re.compile(r"(?<![A-Za-z0-9])ROM(?![A-Z])"), "ACTS"),
            (re.compile(r"(?<![A-Za-z0-9])Rom(?![a-z])"), "Acts"),
            (re.compile(r"(?<![A-Za-z0-9])rom(?![a-z])"), "acts")]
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


RENAME: dict[str, str] = {}   # {acts_name: rom_name}; set only by --extra-spec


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
        for m in ACTSREF.finditer(line):
            face, c, v = m.group(1), int(m.group(2)), int(m.group(3))
            exact = any(m.group(0) in k for k, _why in keeps)   # exempt only by a KEEP naming this exact ref
            if (c, v) not in RP_VERSES and not exact:
                residual.append("%s:%d: NO SUCH VERSE %s" % (name, i, m.group(0)))
            elif face == "web" and (c, v) not in WEB_VERSES and not exact:
                residual.append("%s:%d: NOT ON THE WEB FACE %s" % (name, i, m.group(0)))
            elif face == "sbl" and not sbl_prints(c, v) and not kept:
                residual.append("%s:%d: NOT ON THE SBLGNT FACE %s" % (name, i, m.group(0)))
    return residual


def adapt(name: str) -> tuple[str, list[str]]:
    out = pass1((ROM_TOOLS / RENAME.get(name, name)).read_text(encoding="utf-8"))
    for old, new, count in SUBS.get(name, []):
        n = out.count(old)
        if n != count:
            raise SystemExit("REFUSED %s: %r occurs %d times, spec says %d" % (name, old[:60], n, count))
        out = out.replace(old, new)
    return out, residual_of(name, out)


def main() -> int:
    sys.stdout.reconfigure(encoding="utf-8")
    if len(sys.argv) < 3:
        raise SystemExit("usage: _adapt_tools_acts.py --stage|--install DIR [--extra-spec PATH]")
    mode, target = sys.argv[1], Path(sys.argv[2])
    if mode not in ("--stage", "--install"):
        raise SystemExit("REFUSED: unknown mode %s" % mode)
    report = {"mode": mode, "token_map": TOKEN_MAP, "tools": {}, "residual": []}
    if len(sys.argv) == 5 and sys.argv[3] == "--extra-spec":
        load_extra(Path(sys.argv[4]))
        report["extra_spec"] = {"path": sys.argv[4],
                                "sha256": hashlib.sha256(Path(sys.argv[4]).read_bytes()).hexdigest()}
    elif len(sys.argv) != 3:
        raise SystemExit("usage: _adapt_tools_acts.py --stage|--install DIR [--extra-spec PATH]")
    if mode == "--stage" and target.resolve() in (ACTS_TOOLS, ROM_TOOLS):
        raise SystemExit("REFUSED: --stage writes to a scratch directory, never a toolkit directory")
    for name in TOOLS:
        if name in PROTECTED:
            raise SystemExit("REFUSED: %s is protected" % name)
        out, residual = adapt(name)
        report["residual"].extend(residual)
        sha = hashlib.sha256(out.encode("utf-8")).hexdigest()
        src = ROM_TOOLS / RENAME.get(name, name)
        report["tools"][name] = {"sha256": sha, "source": src.name,
                                 "source_sha256": hashlib.sha256(src.read_bytes()).hexdigest()}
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
            dst = ACTS_TOOLS / name
            if dst.exists() and dst.read_text(encoding="utf-8") != fresh:
                raise SystemExit("REFUSED: %s exists and differs" % dst)
            dst.write_text(fresh, encoding="utf-8", newline="\n")
    report["residual_count"] = len(report["residual"])
    print(json.dumps(report, ensure_ascii=False, indent=0))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
