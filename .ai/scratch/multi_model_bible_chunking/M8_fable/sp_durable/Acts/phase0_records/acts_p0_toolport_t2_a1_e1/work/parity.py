"""Lane T2: AST parity scan. For each staged tool (stage dir given), every acts_lib name it uses
(from-import or attribute access on the module) must be defined at module level in the mirror's acts_lib.py.
Also reports rom_lib's module-level names that acts_lib lacks (for reference). Output: small JSON."""
import ast, json, sys

OUT = r"C:\Users\lowel\AppData\Local\Temp\claude\s\390119292798\scratchpad\acts_p0\lane_T2"
ACTS_LIB = OUT + r"\mirror\M8\sp_durable\Acts\tools\acts_lib.py"
ROM_LIB = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Rom\tools\rom_lib.py"
TOOLS = ["check_web_quotes.py", "check_refs_mirror.py", "check_universals.py", "cap_sweep.py", "check_register.py",
         "check_role_tokens.py", "check_tiling.py", "check_placeholders.py", "check_brief_vs_suite.py", "ngram7.py",
         "_punct_boundary_sweep.py", "check_atomic_isolation.py", "sweep.py", "_audit_book_token_transform.py"]


def defined(path):
    tree = ast.parse(open(path, encoding="utf-8").read())
    names = set()
    for n in tree.body:
        if isinstance(n, (ast.FunctionDef, ast.ClassDef, ast.AsyncFunctionDef)):
            names.add(n.name)
        elif isinstance(n, (ast.Assign, ast.AnnAssign)):
            tg = n.targets if isinstance(n, ast.Assign) else [n.target]
            for t in tg:
                for x in ast.walk(t):
                    if isinstance(x, ast.Name):
                        names.add(x.id)
        elif isinstance(n, (ast.Import, ast.ImportFrom)):
            for a in n.names:
                names.add(a.asname or a.name.split(".")[0])
        elif isinstance(n, (ast.If, ast.Try)):
            for x in ast.walk(n):
                if isinstance(x, (ast.FunctionDef, ast.ClassDef)):
                    names.add(x.name)
                elif isinstance(x, ast.Assign):
                    for t in x.targets:
                        if isinstance(t, ast.Name):
                            names.add(t.id)
                elif isinstance(x, (ast.Import, ast.ImportFrom)):
                    for a in x.names:
                        names.add(a.asname or a.name.split(".")[0])
    return names


def used(path, mod):
    tree = ast.parse(open(path, encoding="utf-8").read())
    names, aliases = set(), set()
    for n in ast.walk(tree):
        if isinstance(n, ast.ImportFrom) and n.module == mod:
            for a in n.names:
                names.add(a.name)
        elif isinstance(n, ast.Import):
            for a in n.names:
                if a.name == mod:
                    aliases.add(a.asname or mod)
    for n in ast.walk(tree):
        if isinstance(n, ast.Attribute) and isinstance(n.value, ast.Name) and n.value.id in aliases:
            names.add(n.attr)
    return names


stage = sys.argv[1]
A = defined(ACTS_LIB)
R = defined(ROM_LIB)
res = {"acts_lib_public": sorted(x for x in A if not x.startswith("_")), "per_tool": {}, "missing": {}}
for t in TOOLS:
    u = used(stage + "\\" + t, "acts_lib")
    res["per_tool"][t] = sorted(u)
    miss = sorted(u - A)
    if miss:
        res["missing"][t] = miss
res["rom_lib_not_in_acts_lib"] = sorted(x for x in R - A if not x.startswith("_"))
print(json.dumps(res, ensure_ascii=False))
