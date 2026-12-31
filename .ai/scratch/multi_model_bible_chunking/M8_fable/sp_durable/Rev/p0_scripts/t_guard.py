import ast, sys
src = open(sys.argv[1], encoding="utf-8").read()
t = ast.parse(src)
i = [k for k, n in enumerate(t.body) if isinstance(n, ast.Assign) and getattr(n.targets[0], "id", "") == "MESSAGE"][0]
assert isinstance(t.body[i + 1], ast.If)
def run(s):
    m = ast.Module(body=[t.body[i], t.body[i + 1]], type_ignores=[])
    code = compile(m, "x", "exec")
    ns = {}
    if s:
        ns_src = ast.get_source_segment(src, t.body[i]).replace("John, Romans, Revelation", s)
        code = compile(ns_src + "\n" + ast.get_source_segment(src, t.body[i + 1]), "x", "exec")
    try:
        exec(code, ns); return "ran"
    except SystemExit as e:
        return "refused: %s" % e
r1 = run(None); r2 = run("Rom, Revelation, Revelation"); r3 = run("John, Revelation, Revelation")
print("intact:", r1); print("damaged:", r2); print("damaged2:", r3)
print("GUARD TEST", "PASS" if r1 == "ran" and r2.startswith("refused") and r3.startswith("refused") else "FAIL")
