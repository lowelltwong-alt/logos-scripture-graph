"""Lane T1 static scans of the staged files (no tool is run): acts_lib parity (AST), files read and written (AST),
and every number of two or more digits in string constants, docstrings and comments (tokenize), classed by a stated
rule. Writes OUT/scan.json (LF); prints a bounded summary."""
import ast
import io
import json
import re
import sys
import tokenize
from pathlib import Path

OUT = Path(__file__).resolve().parent
sys.path.insert(0, str(OUT / "mirror" / "M8" / "sp_durable" / "Acts" / "tools"))
import acts_lib  # noqa: E402
from acts_lib import RP_VERSES, SBL_VERSES, WEB_EMPTY, WEB_VERSES  # noqa: E402

FILES = ["citation_sweep.py", "_test_tools_acts.py"]
ALL = set(RP_VERSES) | set(SBL_VERSES) | set(WEB_VERSES) | set(WEB_EMPTY) | {(8, 37), (15, 34)}
MEASURED = {1004: "WEB verses", 1005: "RP verses", 1002: "SBLGNT verses", 28: "chapters", 60: "WEB footnote keys",
            689: "rp_sbl_differences", 677: "sbl_variant_sites", 63: "NARRATIVE_TRANSITION pairs",
            23: "SPEECH_ADDRESS pairs", 38: "consumer keys absent in Acts", 43: "verses in Acts 9",
            30: "verses in Acts 11", 41: "verses in Acts 19 (WEB/RP)", 40: "verses in Acts 19 (SBLGNT)"}
REF = re.compile(r"(?<![\d])(\d{1,2})[.:](\d{1,2})(?:-(?:(\d{1,2})[.:])?(\d{1,2}))?(?![\d])")
LINEAGE = re.compile(r"L: ported=|ported|predecessor|lineage|ruling|#e\d|OW-\d|E-\d|\bT\d|\bQ\d|\bR\d|CAL-1|"
                     r"source|Romans|Daniel|earlier|_a1|e15")
SIGLUM = re.compile(r"(?:P|𝔓|NA|GA |minuscule |\\U0001d513|by |of |\\b0|\b)$")
EMIT = {"citation_sweep.py": re.compile(r"\.append\(|print\(|json\.dumps|SystemExit|raise "),
        "_test_tools_acts.py": re.compile(r"\bcheck\(|DEFERRED_TO_MARKS_LANE|print\(")}


def classify(text, s, e, line):
    num = int(text[s:e])
    before, after = text[max(0, s - 12):s], text[e:e + 2]
    if re.search(r"(?:\\u|\\U|0x|chr\()[0-9a-fA-F]*$", before) or re.match(r"[a-fA-F]", after):
        return "neither", "code point / escape"
    for m in REF.finditer(text):
        if m.start() <= s and e <= m.end():
            c, v1 = int(m.group(1)), int(m.group(2))
            if (c, v1) in ALL:
                return "acts_measured", "Acts ref %d:%d" % (c, v1)
            return ("lineage", "ref form outside Acts") if LINEAGE.search(line) else ("neither", "ref form, no Acts verse")
    if (before[-1:].isalpha() or before[-1:] == "_" or after[:1] == "_" or after[:1].isalpha()):
        if re.search(r"(?:P|𝔓|NA|\\U0001d513)$", before):
            return "neither", "witness siglum (cross-tradition name)"
        return "lineage", "inside an id or token"
    if num in MEASURED:
        return "acts_measured", MEASURED[num]
    if num <= 28 and re.search(r"(?:[Cc]hapters?|Acts)\s+(?:\d+,?\s+(?:and\s+|or\s+)?)*$", text[max(0, s - 40):s]):
        return "acts_measured", "Acts chapter"
    if LINEAGE.search(line):
        return "lineage", "lineage context"
    if re.match(r"[rR][bB]?['\"]", text) or "re.compile" in line:
        return "neither", "regex pattern content"
    return "neither", ""


def scan(name):
    path = OUT / "stage" / name
    src = path.read_text(encoding="utf-8")
    tree = ast.parse(src)
    docs = {id(n.body[0].value) for n in ast.walk(tree) if isinstance(n, (ast.Module, ast.FunctionDef, ast.ClassDef))
            and n.body and isinstance(n.body[0], ast.Expr) and isinstance(n.body[0].value, ast.Constant)}
    imported = sorted({a.name for n in ast.walk(tree) if isinstance(n, ast.ImportFrom) and n.module == "acts_lib"
                       for a in n.names})
    attrs = sorted({n.attr for n in ast.walk(tree) if isinstance(n, ast.Attribute) and isinstance(n.value, ast.Name)
                    and n.value.id == "acts_lib"})
    used = imported + attrs
    files = sorted({n.value for n in ast.walk(tree) if isinstance(n, ast.Constant) and isinstance(n.value, str)
                    and id(n) not in docs and re.fullmatch(r"[\w./-]+\.(?:json|jsonl|txt|csv|py)", n.value)})
    writes = []
    for n in ast.walk(tree):
        if isinstance(n, ast.Call):
            f = n.func
            fn = f.attr if isinstance(f, ast.Attribute) else (f.id if isinstance(f, ast.Name) else "")
            if fn in ("write_text", "write_bytes", "mkdir", "unlink", "rename", "replace", "rmdir", "TemporaryDirectory",
                      "mkdtemp", "NamedTemporaryFile") or (fn == "open" and any(
                    isinstance(a, ast.Constant) and isinstance(a.value, str) and re.search("[wax]", a.value)
                    for a in n.args[1:] + [k.value for k in n.keywords if k.arg == "mode"])):
                if fn == "replace" and isinstance(f, ast.Attribute) and not (n.args and len(n.args) == 1):
                    continue
                writes.append("%d:%s" % (n.lineno, fn))
    lines = src.splitlines()
    nums = []
    prev = None
    fmid = getattr(tokenize, "FSTRING_MIDDLE", -1)
    for t in tokenize.generate_tokens(io.StringIO(src).readline):
        kind = None
        if t.type == tokenize.COMMENT:
            kind = "comment"
        elif t.type == tokenize.STRING:
            triple = t.string.lstrip("rbuRBUfF").startswith(('"""', "'''"))
            kind = "docstring" if triple and (prev is None or prev.type in (tokenize.NEWLINE, tokenize.INDENT)
                                              or prev.string == ":") else "string"
        elif t.type == fmid:
            kind = "string"
        if kind:
            line = lines[t.start[0] - 1]
            for m in re.finditer(r"(?<![0-9])\d{2,}(?![0-9])", t.string):
                cls, why = classify(t.string, m.start(), m.end(), t.string if kind == "docstring" else line)
                emitted = kind == "string" and bool(EMIT[name].search(line))
                nums.append({"line": t.start[0] + t.string[:m.start()].count("\n"), "number": m.group(0), "where": kind,
                             "class": cls, "why": why, "emitted": emitted})
        if t.type not in (tokenize.NL, tokenize.COMMENT):
            prev = t
    return {"acts_lib_used": used, "acts_lib_missing": [u for u in used if not hasattr(acts_lib, u)],
            "file_names_in_strings": files, "write_calls": writes, "numbers": nums}


def main():
    res = {n: scan(n) for n in FILES}
    (OUT / "scan.json").write_bytes((json.dumps(res, ensure_ascii=False, indent=1) + "\n").encode("utf-8"))
    for n, r in res.items():
        nums = r["numbers"]
        cnt = {}
        for x in nums:
            k = "%s%s" % (x["class"], "/emitted" if x["emitted"] else "")
            cnt[k] = cnt.get(k, 0) + 1
        print("== %s acts_lib used %d missing %s; files %s; writes %s" % (n, len(r["acts_lib_used"]), r["acts_lib_missing"],
                                                                         r["file_names_in_strings"], r["write_calls"]))
        print("   numbers %d: %s" % (len(nums), cnt))
        for x in [x for x in nums if x["class"] == "neither" and x["emitted"]][:25]:
            print("   NE %d %s (%s) %s" % (x["line"], x["number"], x["where"], x["why"]))
        ne = [x for x in nums if x["class"] == "neither" and not x["emitted"]]
        print("   neither, not emitted: %d; first: %s" % (len(ne), ["%d:%s:%s" % (x["line"], x["number"], x["why"][:12])
                                                               for x in ne[:30]]))


if __name__ == "__main__":
    main()
