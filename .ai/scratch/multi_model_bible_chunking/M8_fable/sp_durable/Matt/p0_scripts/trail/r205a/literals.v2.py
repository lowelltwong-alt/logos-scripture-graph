"""v2 of literals.py: the fixed template words of the generator and of the shared code it imports (check_minimum_trail as C, its G = gen_decision_index): every string constant
(f-string parts included), split at %-format fields and {} fields, with each file's digest. usage: literals.v2.py OUT.json GEN.py [MORE.py ...] (create-only)"""
import ast, hashlib, json, re, sys
from pathlib import Path
frags, files = set(), {}
for f in sys.argv[2:]:
    src = Path(f).read_bytes(); files[f] = hashlib.sha256(src).hexdigest()
    for n in ast.walk(ast.parse(src.decode("utf-8"))):
        if isinstance(n, ast.Constant) and isinstance(n.value, str):
            for x in re.split(r"%[-#0 +]*\d*(?:\.\d+)?[sdrf]|\{[^{}]*\}", n.value):
                if x: frags.add(x)
Path(sys.argv[1]).open("x", encoding="utf-8", newline="\n").write(json.dumps({"schema": "m8_generator_literals.v2", "files": files, "fragments": sorted(frags)}, ensure_ascii=False, indent=0) + "\n")
print(len(frags), "fragments", {k.rsplit("/", 1)[-1]: v[:12] for k, v in files.items()})
