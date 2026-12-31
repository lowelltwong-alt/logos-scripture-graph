"""Port SP/John/tools/_adapt_tools_john.py -> rom_p0/_adapt_tools_rom.py by count-asserted replacements."""
import hashlib
from pathlib import Path

SRC = Path(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\John\tools\_adapt_tools_john.py")
OUT = Path(__file__).resolve().parent / "_adapt_tools_rom.py"
b = SRC.read_bytes()
assert hashlib.sha256(b).hexdigest().startswith("7fc0471ff9f1"), hashlib.sha256(b).hexdigest()
s = b.decode("utf-8")
doc_end = s.index('from __future__ import annotations')
NEWDOC = '''#!/usr/bin/env python3
"""Adapt the John toolkit members to Romans, deterministically, and record how.

Lineage: John/tools/<name> -> Rom/tools/<name>, ported 2026-12-09 from John/tools/_adapt_tools_john.py 7fc0471ff9f1
(1Cor -> John), itself modelled on 1Cor/tools/_adapt_tools_1cor.py (Dan -> 1Cor). Both books are read on WEB plus the
committed Greek substrate (RP primary, SBLGNT secondary), so the witness binding carries over; what does not carry
over is John's exception set. Romans is offset zero with its own exact exception set (rom_lib: SBL_ABSENT = {14:24,
14:25, 14:26}, the doxology, which WEB and RP print there and SBLGNT prints nowhere; WEB_EMPTY = {16:25}, an empty,
footnote-only WEB marker that is not a verse). John's PA alternate text, its double brackets and its 5:4 do not exist
in Romans. Two passes, both exact:
  1. CODE TOKENS. Using Python's tokenizer, every NAME token, non-docstring string token and f-string segment has
     its book token swapped:
         NAME:   john_lib -> rom_lib,  JOHN -> ROM,  John -> Rom
         STRING: john_lib -> rom_lib,  JOHN -> ROM,  John -> Rom,  john -> rom
     Each swap matches the book token only as a whole token (1John/2John/3John never match: a digit before it
     refuses). Docstrings and comments are NOT swapped by this pass: they usually carry a John FACT that a swap
     would turn into a false Romans claim; they are left for the residual scan.
  2. PROSE, FIXTURES AND LOGIC. Per-tool exact-count substitutions (SUBS in the spec). Each `old` must occur exactly
     the stated number of times in the output so far, or the run refuses.
Then a residual scan lists every line that still carries:
  - a John token (John, JOHN, john, john_lib, john_p0, JHN, JOH) or a John-only fact (879 or 878 verses, 21
    chapters, 5:4, 7:53, 8:11, the pericope adulterae / PA / PA.csv, double brackets);
  - a 1 Corinthians token or fact carried in John's tools (1Cor, 437, 16 chapters is ALSO Romans' count and is
    flagged so each site is re-checked, never inherited);
  - the word "identity" (Romans is not identity: SBLGNT lacks 14:24-26; every site must be rewritten or kept with its
    reason);
  - a Daniel or Ezekiel token, a Hebrew Bible fact pattern or any Hebrew character (each must be re-justified for
    Romans, not inherited);
  - a Romans ref that names no verse on its face (including Rom.16.25, an empty marker), and any sbl:Rom.14.24-26
    (SBLGNT does not print them).
A line may remain only if it is listed in KEEP with its reason.

Modes:
  --stage DIR   write the adapted files to DIR (a scratch directory), compile them, print the residual report
  --install DIR copy staged files from DIR into Rom/tools (this file's own directory); refuses if a residual is
                unresolved, if a target exists and differs, or if the staged file no longer matches a fresh adaptation.
                It is the orchestrator's mode, never the porting lane's.
Option:
  --extra-spec PATH  adapt ONLY the tools named by that spec file's TOOLS, with its SUBS and KEEP, instead of the
                base spec. The file may also define RENAME {rom_name: john_name}. A tool the base spec already
                adapts is refused.
Protected (never written by this script): rom_lib.py, TOOLKIT.md, _toolkit_selfcheck.py, _adapt_tools_rom.py,
_adapt_tools_rom_spec.py.
"""
'''
R = [
    (s[:doc_end], NEWDOC, 1),
    ('JOHN_TOOLS = Path(__file__).resolve().parent\nSP = JOHN_TOOLS.parent.parent\nCOR_TOOLS = SP / "1Cor" / "tools"\n'
     'PROTECTED = {"john_lib.py", "TOOLKIT.md", "_toolkit_selfcheck.py", "_adapt_tools_john.py", "_adapt_tools_john_spec.py"}\n'
     'sys.path.insert(0, str(JOHN_TOOLS))\n'
     'from _adapt_tools_john_spec import KEEP, SUBS, TOOLS  # noqa: E402  {tool: [(old, new, count)]}, {tool: [(substr, why)]}\n'
     'from john_lib import LAST_VERSE, sbl_prints  # noqa: E402  offset zero; SBLGNT lacks 5:4\n',
     'ROM_TOOLS = Path(__file__).resolve().parent\nSP = ROM_TOOLS.parent.parent\nJOHN_TOOLS = SP / "John" / "tools"\n'
     'PROTECTED = {"rom_lib.py", "TOOLKIT.md", "_toolkit_selfcheck.py", "_adapt_tools_rom.py", "_adapt_tools_rom_spec.py"}\n'
     'sys.path.insert(0, str(ROM_TOOLS))\n'
     'from _adapt_tools_rom_spec import KEEP, SUBS, TOOLS  # noqa: E402  {tool: [(old, new, count)]}, {tool: [(substr, why)]}\n'
     'from rom_lib import LAST_VERSE, sbl_prints  # noqa: E402  offset zero; SBLGNT lacks 14:24-26; 16:25 is no verse\n', 1),
    ('# every John ref left in an adapted file must exist on its face (a fixture carried from 1 Corinthians may not);\n'
     '# 1John/2John/3John never match (the lookbehind refuses a digit)\n'
     'JOHNREF = re.compile(r"(?<![\\w.])(?:(web|rp|sbl):)?John\\.(\\d+)\\.(\\d+)")\n',
     '# every Romans ref left in an adapted file must exist on its face (a fixture carried from John may not)\n'
     'ROMREF = re.compile(r"(?<![\\w.])(?:(web|rp|sbl):)?Rom\\.(\\d+)\\.(\\d+)")\n', 1),
    ('    r"(?<![A-Za-z0-9])(?:1Cor|1COR|1cor)(?![a-z])|[Cc]orinth|cor_lib|cor_p0"     # 1 Corinthians tokens\n'
     '    r"|(?:(?<![A-Za-z])|(?<=\\\\b))(?:Cor(?![a-z])|COR(?![A-Z]))"\n'
     '    r"|\\b437\\b|\\b16 chapters"                                                 # 1 Corinthians facts\n',
     '    r"(?<![A-Za-z0-9])(?:John|JOHN|john)(?![a-z])|john_lib|john_p0|\\bJHN\\b|\\bJOH\\b"  # John tokens\n'
     '    r"|\\b87[89]\\b|\\b21 chapters|\\b5:4\\b|\\b7:53\\b|\\b8:11\\b|[Pp]ericope|\\bPA\\b|PA\\.csv|[\\u27e6\\u27e7]"  # John facts\n'
     '    r"|(?<![A-Za-z0-9])(?:1Cor|1COR|1cor)(?![a-z])|[Cc]orinth|cor_lib|cor_p0"     # 1 Corinthians tokens\n'
     '    r"|(?:(?<![A-Za-z])|(?<=\\\\b))(?:Cor(?![a-z])|COR(?![A-Z]))"\n'
     '    r"|\\b437\\b|\\b16 chapters"                                                 # 1 Corinthians facts\n', 1),
    ('_NAME_MAP = [(re.compile(r"cor_lib"), "john_lib"), (re.compile(r"(?:(?<![A-Za-z])|(?<=\\\\b))COR(?![A-Z])"), "JOHN"),\n'
     '             (re.compile(r"(?:(?<![A-Za-z])|(?<=\\\\b))Cor(?![a-z])"), "John")]\n'
     '_STR_MAP = [(re.compile(r"cor_lib"), "john_lib"), (re.compile(r"(?<![A-Za-z0-9])1COR(?![A-Z])"), "JOHN"),\n'
     '            (re.compile(r"(?<![A-Za-z0-9])1Cor(?![a-z])"), "John"),\n'
     '            (re.compile(r"(?<![A-Za-z0-9])1cor(?![a-z])"), "john")]\n',
     '_NAME_MAP = [(re.compile(r"john_lib"), "rom_lib"), (re.compile(r"(?:(?<![A-Za-z0-9])|(?<=_))JOHN(?![A-Z])"), "ROM"),\n'
     '             (re.compile(r"(?:(?<![A-Za-z0-9])|(?<=_))John(?![a-z])"), "Rom")]\n'
     '_STR_MAP = [(re.compile(r"john_lib"), "rom_lib"), (re.compile(r"(?<![A-Za-z0-9])JOHN(?![A-Z])"), "ROM"),\n'
     '            (re.compile(r"(?<![A-Za-z0-9])John(?![a-z])"), "Rom"),\n'
     '            (re.compile(r"(?<![A-Za-z0-9])john(?![a-z])"), "rom")]\n', 1),
    ('RENAME: dict[str, str] = {}   # {john_name: cor_name}; set only by --extra-spec', 'RENAME: dict[str, str] = {}   # {rom_name: john_name}; set only by --extra-spec', 1),
    ('        for m in JOHNREF.finditer(line):', '        for m in ROMREF.finditer(line):', 1),
    ('    out = pass1((COR_TOOLS / RENAME.get(name, name)).read_text(encoding="utf-8"))', '    out = pass1((JOHN_TOOLS / RENAME.get(name, name)).read_text(encoding="utf-8"))', 1),
    ('usage: _adapt_tools_john.py --stage|--install DIR [--extra-spec PATH]', 'usage: _adapt_tools_rom.py --stage|--install DIR [--extra-spec PATH]', 2),
    ('    if mode == "--stage" and target.resolve() in (JOHN_TOOLS, COR_TOOLS):', '    if mode == "--stage" and target.resolve() in (ROM_TOOLS, JOHN_TOOLS):', 1),
    ('        src = COR_TOOLS / RENAME.get(name, name)', '        src = JOHN_TOOLS / RENAME.get(name, name)', 1),
    ('            dst = JOHN_TOOLS / name\n', '            dst = ROM_TOOLS / name\n', 1),
]
for old, new, n in R:
    c = s.count(old)
    assert c == n, (old[:80], c, n)
    s = s.replace(old, new)
for tok in ("COR_TOOLS", "john_lib", "JOHNREF", "cor_lib\"),"):
    print(tok, [ln.strip()[:100] for ln in s.splitlines() if tok in ln])
compile(s, str(OUT), "exec")
OUT.write_bytes(s.encode("utf-8"))
print("wrote", hashlib.sha256(s.encode("utf-8")).hexdigest())
