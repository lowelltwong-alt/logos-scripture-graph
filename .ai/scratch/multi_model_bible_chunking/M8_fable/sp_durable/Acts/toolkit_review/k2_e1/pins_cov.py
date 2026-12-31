"""Which numbers in TOOLKIT.md lie inside a span a _toolkit_selfcheck.py pin formats? (read-only, by ast; never imports)
Builds a regex from every %-format string constant inside TOOLKIT_PINS and the helpers _renum_text, _zone_desc,
_q_status (%d -> digits, %s -> lazy text), marks the matched spans, adds the table-row, disposition, how-to,
census and apostrophe spans, and prints, per TOOLKIT line, the numbers left outside every span."""
import ast, re
from k2paths import P, out_utf8
out_utf8()
tk = open(P["TK"][0], encoding="utf-8").read()
src = open(P["sc"][0], encoding="utf-8").read()
tree = ast.parse(src)
fmts = []
for node in tree.body:
    tgt = None
    if isinstance(node, ast.Assign) and any(getattr(t, "id", None) == "TOOLKIT_PINS" for t in node.targets):
        tgt = node.value
    if isinstance(node, ast.FunctionDef) and node.name in ("_renum_text", "_zone_desc", "_q_status"):
        tgt = node
    if tgt is None:
        continue
    for n in ast.walk(tgt):
        if isinstance(n, ast.Constant) and isinstance(n.value, str) and re.search(r"%[ds]", n.value) and len(n.value) > 12:
            fmts.append(n.value)
cov = [False] * len(tk)
def mark(a, b):
    for i in range(a, b):
        cov[i] = True
nmatch = 0
for f in fmts:
    parts = re.split(r"(%[ds])", f.replace("%%", "%"))
    rx = "".join(r"\d+" if p == "%d" else (r".+?" if p == "%s" else re.escape(p)) for p in parts)
    for m in re.finditer(rx, tk):
        nmatch += 1
        mark(m.start(), m.end())
for m in re.finditer(r"\| [PW]\d\d \| [\d:]+-[\d:]+ \| \d+ \|", tk):
    mark(m.start(), m.end())
L = tk.split("\n")
off = [0]
for l in L:
    off.append(off[-1] + len(l) + 1)
def line_span(a, b):
    mark(off[a - 1], off[b])
line_span(175, 189); line_span(192, 198); line_span(97, 108)
for m in re.finditer(r"The generator's write-call\ncensus.*?carry none\.", tk, re.S):
    mark(m.start(), m.end())
for m in re.finditer(r"Apostrophes are U\+2019 \(\d+ of them; no U\+0027\)\.", tk):
    mark(m.start(), m.end())
NUM = re.compile(r"(?<![\w.:+])\d+(?![\w:]|\.\d)")
print("format_strings", len(fmts), "matches", nmatch)
tot = 0
for i, l in enumerate(L, 1):
    bad = [m.group(0) for m in NUM.finditer(l) if not cov[off[i - 1] + m.start()]]
    if bad:
        tot += len(bad)
        print("%d: %s" % (i, " ".join(bad[:30])))
print("uncovered_numbers", tot)
