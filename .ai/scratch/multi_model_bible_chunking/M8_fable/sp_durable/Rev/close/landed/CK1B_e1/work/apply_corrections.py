"""Apply corrections_src.CORR in order to CK1's pinned files. Writes OUT/corrected/<file> (LF) and, for install files other than the
close spec, the same bytes into OUT/mirror/M8/sp_durable. Writes work/corrections_resolved.json. Read-only on SP."""
import ast, hashlib, json, os, re, sys
sys.stdout.reconfigure(encoding="utf-8")
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import corrections_src as S
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
CK1 = os.path.join(SP, "Rev", "close", "landed", "CK1_e1")
MSP = os.path.join(OUT, "mirror", "final", "M8_fable", "sp_durable")
sha = lambda b: hashlib.sha256(b).hexdigest()
src = lambda f: os.path.join(CK1, f) if f in (S.PLN, S.PRS) else os.path.join(CK1, "install", f.replace("/", os.sep))
text, before = {}, {}
resolved = []


def step_text(t, n):
    m = re.search(r"(?m)^%d\. " % n, t)
    e = re.search(r"(?m)^%d\. " % (n + 1), t)
    return t[m.start():e.start() if e else len(t)]


order = [x for x in S.CORR if x["file"] != S.PLN] + [x for x in S.CORR if x["file"] == S.PLN]
for x in order:
    f = x["file"]
    if f not in text:
        b = open(src(f), "rb").read()
        if b"\r" in b:
            raise SystemExit("CR in " + f)
        text[f] = b.decode("utf-8"); before[f] = sha(b)
    find, rep = x["find"], x["replace"]
    if f == S.PLN:
        find = step_text(text[f], x["step"])
        rep = rep.replace("{SPEC_SHA}", sha(text[S.SPC].encode("utf-8")))
    n = text[f].count(find)
    if n != 1:
        raise SystemExit("%s: find occurs %d times in %s" % (x["id"], n, f))
    text[f] = text[f].replace(find, rep)
    resolved.append({"id": x["id"], "file": f, "find": find, "replace": rep, "why": x["why"]})
resolved.sort(key=lambda r: [y["id"] for y in S.CORR].index(r["id"]))
exp = {}
for f, t in text.items():
    b = t.encode("utf-8")
    if f.endswith(".py"):
        ast.parse(t)
    if f.endswith(".json"):
        json.loads(t)
    for root in [os.path.join(OUT, "corrected")] + ([MSP] if f not in (S.PLN, S.PRS, S.SPC) else []):
        p = os.path.join(root, f.replace("/", os.sep))
        os.makedirs(os.path.dirname(p), exist_ok=True)
        with open(p, "wb") as fh:
            fh.write(b)
    exp[f] = {"before": before[f], "after": sha(b), "bytes": len(b), "cr": b.count(b"\r"), "longest_line": max(len(s) for s in t.split("\n"))}
# the pairs must reproduce the corrected spec from the installed spec's bytes
spec0 = open(os.path.join(SP, "Rev", "close", "close_spec.v1.json"), "rb").read().decode("utf-8")
t = spec0
for old, new in json.loads(text[S.PRS]):
    assert t.count(old) == 1, old
    t = t.replace(old, new)
same = t == text[S.SPC]
rom_tpl = open(os.path.join(SP, "Rom", "review", "BRIEF_CLOSE.template.md"), "rb").read().decode("utf-8")
json.dump({"corrections_in_order": resolved, "expected_corrected_sha256": {k: v["after"] for k, v in exp.items()}, "detail": exp,
           "pairs_reproduce_corrected_spec": same, "source_template_has_other_models_directories": "other models' directories" in rom_tpl},
          open(os.path.join(HERE, "corrections_resolved.json"), "w", encoding="utf-8", newline="\n"), ensure_ascii=False, indent=1)
print("applied", len(resolved), "files", len(exp), "pairs->spec", same, "rom tpl", "other models' directories" in rom_tpl)
for k, v in exp.items():
    print(" ", k, v["before"][:10], "->", v["after"][:16], v["bytes"], "longest", v["longest_line"])
