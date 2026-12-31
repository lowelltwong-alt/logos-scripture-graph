"""Lane T1 generator: patch_cs.txt + patch_test.txt -> spec_t1.py, predicted outputs in pred/, and checks.

usage: python -B t1_gen.py [--init] [--bounds] [--res N] [--grep REGEX]
  --init    copy the pass-1 outputs of stage run 1 (stage/<tool>) to pass1/<tool> (run once, before stage run 2)
  --bounds  print each L block's first and last original line and the line after it
  --res N   print at most N replicated residual lines per tool (default 40)
  --grep R  print predicted lines (per tool) matching regex R (at most 30)
Writes only in OUT (this file's directory). Never runs the adapter or any pinned tool.
"""
import ast
import builtins
import hashlib
import re
import sys
from pathlib import Path

OUT = Path(__file__).resolve().parent
TOOLS_DIR = OUT / "mirror" / "M8" / "sp_durable" / "Acts" / "tools"
sys.path.insert(0, str(TOOLS_DIR))
import acts_lib  # noqa: E402
from acts_lib import RP_VERSES, WEB_VERSES, sbl_prints  # noqa: E402

TOOLS = ["citation_sweep.py", "_test_tools_acts.py"]
RENAME = {"_test_tools_acts.py": "_test_tools_rom.py"}
PATCH = {"citation_sweep.py": [OUT / "patch_cs.txt", OUT / "patch_cs2.txt"],
         "_test_tools_acts.py": [OUT / "patch_test.txt", OUT / "patch_test2.txt"]}

# copied verbatim from the adapter (lines 64-75) to predict its residual scan
ACTSREF = re.compile(r"(?<![\w.])(?:(web|rp|sbl):)?Acts\.(\d+)\.(\d+)")
HEBREW = re.compile("[\u0590-\u05ff\ufb1d-\ufb4f]")
FACT = re.compile(
    r"(?:(?<![A-Za-z0-9])|(?<=\\b))(?:Rom|ROM|rom)(?![a-zA-Z])|rom_lib|rom_p0|Romans|ROMANS"   # Romans tokens
    r"|\b43[03]\b|\b16 chapters|\b14:2[456]\b|\b16:2[05]\b|[Dd]oxolog"                       # Romans facts
    r"|(?:(?<![A-Za-z0-9])|(?<=\\b))(?:John|JOHN|john)(?![a-z])|john_lib|\bJHN\b|\bJOH\b"     # John tokens
    r"|\b87[89]\b|\b21 chapters|\b5:4\b|\b7:53\b|\b8:11\b|[Pp]ericope|\bPA\b|PA\.csv|[\u27e6\u27e7]"
    r"|(?<![A-Za-z0-9])(?:1Cor|1COR|1cor)(?![a-z])|cor_lib|cor_p0|\b437\b"                  # 1 Corinthians
    r"|[Ii]dentit|\bLAST_VERSE\b|\bVERSE_COUNT\b|\bTOTAL_VERSES\b"                           # the numbering claims
    r"|(?:(?<![A-Za-z])|(?<=\\b))(?:Daniel|DANIEL|[Dd]an(?![a-z])|DAN(?![A-Z]))|[Ee]zek|EZEK"
    r"|[Aa]ramaic|ARAMAIC|[Oo][Ss][Hh][Bb]|\bWLC\b|\bMT\b"
    r"|[Qq]ere\b|[Kk]etiv|\bK/Q\b|[Pp]aseq|[Pp]arashah|[Ss]amekh|[Mm]aqaf")


def parse(path):
    lines = path.read_text(encoding="utf-8").split("\n")
    blocks, i = [], 0
    while i < len(lines):
        ln = lines[i]
        if not ln.startswith("@@@ "):
            if ln.strip():
                raise SystemExit("stray line %d in %s: %r" % (i + 1, path.name, ln[:60]))
            i += 1
            continue
        hdr, parts, i = ln[4:], [[]], i + 1
        while lines[i] != "@@@ END":
            if lines[i] in ("@@@ TO", "@@@ WHY"):
                parts.append([])
            elif lines[i].startswith("@@@ "):
                raise SystemExit("unclosed block before line %d of %s" % (i + 1, path.name))
            else:
                parts[-1].append(lines[i])
            i += 1
        i += 1
        if hdr in ("G", "S"):
            blocks.append((hdr, "\n".join(parts[0]), "\n".join(parts[1])))
        elif hdr.startswith("L "):
            a, b = (int(x) for x in hdr[2:].split("-"))
            blocks.append(("L", (a, b), "\n".join(parts[0]) + "\n"))
        elif hdr == "KEEP":
            blocks.append(("KEEP", "\n".join(parts[0]), " ".join(parts[1]).strip()))
        else:
            raise SystemExit("bad header %r in %s" % (hdr, path.name))
    return blocks


def build(name, src, blocks, out):
    text, subs, keeps = src, [], []
    for kind, a, b in (x for x in blocks if x[0] == "G"):
        n = text.count(a)
        if n == 0:
            out.append("  G ZERO (skipped): %r" % a)
            continue
        subs.append((a, b, n))
        text = text.replace(a, b)
    lines = text.splitlines(keepends=True)
    ls = sorted(x[1] for x in blocks if x[0] == "L")
    for (a1, b1), (a2, _b2) in zip(ls, ls[1:]):
        if a2 <= b1:
            raise SystemExit("%s: L blocks overlap %s %s" % (name, (a1, b1), a2))
    lsubs = []
    for kind, (a, b), new in (x for x in blocks if x[0] == "L"):
        lsubs.append(("".join(lines[a - 1:b]), new, (a, b)))
        if "--bounds" in sys.argv:
            out.append("  L %d-%d | %s | ... | %s | next: %s" % (a, b, lines[a - 1].rstrip()[:60], lines[b - 1].rstrip()[:60],
                                                             lines[b].rstrip()[:50] if b < len(lines) else "EOF"))
    for old, new, ab in lsubs:
        n = text.count(old)
        if n != 1:
            out.append("  L %s COUNT %d" % (ab, n))
        subs.append((old, new, n))
        text = text.replace(old, new)
    for kind, old, new in (x for x in blocks if x[0] == "S"):
        n = text.count(old)
        if n != 1:
            out.append("  S COUNT %d: %r" % (n, old[:70]))
        if n:
            subs.append((old, new, n))
            text = text.replace(old, new)
    for kind, sub, why in (x for x in blocks if x[0] == "KEEP"):
        keeps.append((sub, why))
    return text, subs, keeps


def residual_of(name, out_text, keeps):
    res = []
    for i, line in enumerate(out_text.splitlines(), 1):
        kept = any(k in line for k, _w in keeps)
        if (FACT.search(line) or HEBREW.search(line)) and not kept:
            res.append("%d: %s" % (i, line.strip()[:110]))
        for m in ACTSREF.finditer(line):
            face, c, v = m.group(1), int(m.group(2)), int(m.group(3))
            exact = any(m.group(0) in k for k, _w in keeps)
            if (c, v) not in RP_VERSES and not exact:
                res.append("%d: NO SUCH VERSE %s" % (i, m.group(0)))
            elif face == "web" and (c, v) not in WEB_VERSES and not exact:
                res.append("%d: NOT ON THE WEB FACE %s" % (i, m.group(0)))
            elif face == "sbl" and not sbl_prints(c, v) and not kept:
                res.append("%d: NOT ON THE SBLGNT FACE %s" % (i, m.group(0)))
    return res


def module_names(tree):
    names = set()

    def walk(node):
        for ch in ast.iter_child_nodes(node):
            if isinstance(ch, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
                names.add(ch.name)
                continue
            if isinstance(ch, (ast.Import, ast.ImportFrom)):
                names.update((a.asname or a.name).split(".")[0] for a in ch.names)
            if isinstance(ch, ast.Name) and isinstance(ch.ctx, ast.Store):
                names.add(ch.id)
            walk(ch)
    walk(tree)
    return names


def undefined(tree):
    bound = set(dir(builtins)) | {"__file__", "__name__"}
    for n in ast.walk(tree):
        if isinstance(n, ast.Name) and isinstance(n.ctx, (ast.Store, ast.Del)):
            bound.add(n.id)
        elif isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
            bound.add(n.name)
        elif isinstance(n, ast.arg):
            bound.add(n.arg)
        elif isinstance(n, (ast.Import, ast.ImportFrom)):
            bound.update((a.asname or a.name).split(".")[0] for a in n.names)
        elif isinstance(n, ast.ExceptHandler) and n.name:
            bound.add(n.name)
    used = {n.id for n in ast.walk(tree) if isinstance(n, ast.Name) and isinstance(n.ctx, ast.Load)}
    return sorted(used - bound)


def main():
    out = []
    if "--init" in sys.argv:
        (OUT / "pass1").mkdir()
        for t in TOOLS:
            data = (OUT / "stage" / t).read_bytes()
            assert b"\r" not in data
            (OUT / "pass1" / t).write_bytes(data)
    res_n = int(sys.argv[sys.argv.index("--res") + 1]) if "--res" in sys.argv else 40
    grep = re.compile(sys.argv[sys.argv.index("--grep") + 1]) if "--grep" in sys.argv else None
    spec_subs, spec_keep, preds = {}, {}, {}
    for t in TOOLS:
        src = (OUT / "pass1" / t).read_text(encoding="utf-8")
        out.append("== %s (pass-1 %d lines)" % (t, src.count("\n")))
        text, subs, keeps = build(t, src, [b for p in PATCH[t] for b in parse(p)], out)
        spec_subs[t], spec_keep[t], preds[t] = subs, keeps, text
    (OUT / "pred").mkdir(exist_ok=True)
    trees = {}
    for t in TOOLS:
        text = preds[t]
        (OUT / "pred" / t).write_bytes(text.encode("utf-8"))
        try:
            trees[t] = ast.parse(text)
            comp = "ok"
        except SyntaxError as e:
            comp = "SYNTAX %s line %s: %s" % (e.msg, e.lineno, (e.text or "").strip()[:80])
        res = residual_of(t, text, spec_keep[t])
        out.append("-- %s: %d subs, %d keeps, %d lines, compile %s, residual %d"
                   % (t, len(spec_subs[t]), len(spec_keep[t]), text.count("\n"), comp, len(res)))
        if t in trees:
            out.append("   undefined names: %s" % undefined(trees[t]))
            al = sorted({a.name for n in ast.walk(trees[t]) if isinstance(n, ast.ImportFrom) and n.module == "acts_lib"
                         for a in n.names})
            out.append("   acts_lib imports missing in acts_lib: %s" % [a for a in al if not hasattr(acts_lib, a)])
        out.extend("   R " + r for r in res[:res_n])
        if grep:
            hits = [(i, ln) for i, ln in enumerate(text.splitlines(), 1) if grep.search(ln)]
            out.append("   grep %d hits" % len(hits))
            out.extend("   G %d: %s" % (i, ln.strip()[:110]) for i, ln in hits[:30])
    if all(t in trees for t in TOOLS):
        csn = module_names(trees["citation_sweep.py"])
        attrs = sorted({n.attr for n in ast.walk(trees["_test_tools_acts.py"]) if isinstance(n, ast.Attribute)
                        and isinstance(n.value, ast.Name) and n.value.id == "cs"})
        out.append("-- cs.<attr> used by the test and not bound at cs module level: %s" % [a for a in attrs if a not in csn])
    body = ['"""Extra spec for _adapt_tools_acts.py --extra-spec: lane T1 (acts_p0_toolport_t1_a1#e1, claude-opus-5-5,',
            'grader_fallback (OW-25)). Ports Romans\' citation_sweep.py and _test_tools_rom.py (as _test_tools_acts.py) to',
            'Acts. Generated by OUT/t1_gen.py from OUT/patch_cs.txt and OUT/patch_test.txt; each SUBS entry is (old, new,',
            'exact count) applied in order after the adapter\'s token pass; each KEEP entry is (substring, why)."""',
            "", "TOOLS = %r" % TOOLS, "RENAME = %r" % RENAME, "", "SUBS = {"]
    for t in TOOLS:
        body.append("    %r: [" % t)
        body.extend("        (%r, %r, %d)," % s for s in spec_subs[t])
        body.append("    ],")
    body += ["}", "", "KEEP = {"]
    for t in TOOLS:
        body.append("    %r: [" % t)
        body.extend("        (%r, %r)," % k for k in spec_keep[t])
        body.append("    ],")
    body += ["}", ""]
    spec = "\n".join(body)
    compile(spec, "spec_t1.py", "exec")
    (OUT / "spec_t1.py").write_bytes(spec.encode("utf-8"))
    out.append("-- spec_t1.py %d bytes sha256 %s" % (len(spec.encode("utf-8")), hashlib.sha256(spec.encode("utf-8")).hexdigest()))
    print("\n".join(out))


if __name__ == "__main__":
    main()
