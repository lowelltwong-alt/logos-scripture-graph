from pathlib import Path
p = Path(__file__).resolve().parent / "gen_review_landing.py"; t = p.read_text(encoding="utf-8")
p.with_suffix(".py.lens_only_bak").write_text(t, encoding="utf-8", newline="\n")
a = t.index('L = SCR / ('); b = t.index('att = "rev_review_')
t = t[:a] + '''src = (SP / "Rev/review/build_review_launch.py").read_text(encoding="utf-8")
def table(name):   # the builder's own name tables, read by ast and never typed (as install_review_output.py does)
    for n in ast.parse(src).body:
        if isinstance(n, ast.Assign) and getattr(n.targets[0], "id", "") == name: return ast.literal_eval(n.value)
    raise SystemExit("REFUSED: no " + name)
D, I = table("DELIVERABLE"), table("INSTALL_TO"); keys = ["FIXUP", "FIXUP_CHANGES"] if lane == "FIXUP" else [lane]
prefixes = pre.split(",")
if len(prefixes) != len(keys): raise SystemExit("REFUSED: %d prefixes for %d deliverables" % (len(prefixes), len(keys)))
outs, inst = [], []
for k, px in zip(keys, prefixes):
    L = SCR / ("lane_%s_%s" % (lane, part)) / (D[k] % part); b = L.read_bytes()
    if b"\\r" in b: raise SystemExit("REFUSED: CR bytes in %s (E-73)" % L.name)
    d = hashlib.sha256(b).hexdigest()
    if not d.startswith(px): raise SystemExit("REFUSED: %s sha256 %s does not start with the lane-reported %s" % (L.name, d[:12], px))
    outs.append({"path": str(L), "sha256": d}); inst.append(I[k].replace("%s", part))
''' + t[b:]
t = t.replace('"outputs": [{"path": str(L), "sha256": d}]}', '"outputs": outs}')
t = t.replace('require_clear("Rev/review/rev_review_attempt_receipts.jsonl", "Rev/review/landed/lens_%s_%s.json" % (lane, part))',
              'require_clear("Rev/review/rev_review_attempt_receipts.jsonl", *inst)')
t = t.replace("import hashlib\n", "import ast\nimport hashlib\n", 1)
assert "lens_%s_%s" not in t and t.count('"outputs": outs') == 1 and "*inst" in t
p.write_text(t, encoding="utf-8", newline="\n")
