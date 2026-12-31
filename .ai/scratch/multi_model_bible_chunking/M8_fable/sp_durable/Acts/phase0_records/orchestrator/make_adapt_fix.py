"""Build two candidate files in scratch (never in the toolkit) and prove them in memory.
1. _adapt_tools_acts.py: the numbering-claim pattern also sees an underscore prefix (MT_LAST_VERSE and the like), and
   the stage report records full 64-character digests instead of 16.
2. _adapt_tools_acts_spec.py: three KEEP entries for check_refs_mirror.py's MT_LAST_VERSE uses, with the reason.
Each edit is asserted to match exactly once. The proof stages base, t1 and t3 through the INSTALLED adapter with the
candidate pattern and KEEP swapped in memory; every residual must be 0 and every staged file must equal the installed
tool byte for byte.
usage: make_adapt_fix.py OUTDIR"""
import hashlib
import importlib.util
import io
import json
import re
import subprocess
import sys
from pathlib import Path

T = Path(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Acts\tools")
OUT = Path(sys.argv[1])
OUT.mkdir(parents=True, exist_ok=True)
sha = lambda b: hashlib.sha256(b).hexdigest()  # noqa: E731

AD, SPEC = T / "_adapt_tools_acts.py", T / "_adapt_tools_acts_spec.py"
ad_b, sp_b = AD.read_bytes(), SPEC.read_bytes()
assert sha(ad_b) == "eac3cfecab8cf0f0c44e74287c3dac457ccd5c3c216bc56737a7af331d49c731", "adapter moved"
assert sha(sp_b) == "2f0bc440ef7b2a341ff15ef84a335f6231f668a187580c3a41637923cac7634e", "spec moved"
assert b"\r" not in ad_b and b"\r" not in sp_b

OLD_PAT = r'r"|[Ii]dentit|\bLAST_VERSE\b|\bVERSE_COUNT\b|\bTOTAL_VERSES\b"                           # the numbering claims'
NEW_PAT = (r'r"|[Ii]dentit|(?:\b|(?<=_))(?:LAST_VERSE|VERSE_COUNT|TOTAL_VERSES)\b"                   '
           r'# the numbering claims (2026-12-09: an underscore prefix too, e.g. MT_LAST_VERSE)')
AD_EDITS = [
    (OLD_PAT, NEW_PAT),
    ('"sha256": hashlib.sha256(Path(sys.argv[4]).read_bytes()).hexdigest()[:16]}',
     '"sha256": hashlib.sha256(Path(sys.argv[4]).read_bytes()).hexdigest()}'),
    ('report["tools"][name] = {"sha256": sha[:16], "source": src.name,',
     'report["tools"][name] = {"sha256": sha, "source": src.name,'),
    ('"source_sha256": hashlib.sha256(src.read_bytes()).hexdigest()[:16]}',
     '"source_sha256": hashlib.sha256(src.read_bytes()).hexdigest()}'),
]
ad = ad_b.decode("utf-8")
for old, new in AD_EDITS:
    assert ad.count(old) == 1, "adapter edit anchor count %d: %s" % (ad.count(old), old[:50])
    ad = ad.replace(old, new)
assert "[:16]" not in ad

WHY = ("MT_LAST_VERSE is acts_lib's GREEK_LAST_VERSE (API parity: the RP face), the highest RP verse NUMBER per chapter "
       "(a max over RP_VERSES), used here only as a range bound; every verse in the range maps through mt_to_web_all, "
       "which gives no WEB verse for one WEB does not print (8:37, 15:34, 24:7), so membership is never read from it; "
       "surfaced 2026-12-09 when the residual scan learned to see an underscore prefix")
NEW_KEEP = [
    "hi = v2 if ch == c2 else MT_LAST_VERSE.get(ch, 0)",
    "if ch in MT_LAST_VERSE and 1 <= v <= MT_LAST_VERSE[ch]:",
    "expand_ref_token(tok, MT_LAST_VERSE)",
]
crm = (T / "check_refs_mirror.py").read_text(encoding="utf-8").splitlines()
for k in NEW_KEEP:
    assert sum(k in line for line in crm) == 1, "KEEP substring is not on exactly one line: %s" % k
ANCHOR = "    'check_refs_mirror.py': [\n        ('ACTS NOTE (T2 port from Romans)',"
sp = sp_b.decode("utf-8")
assert sp.count(ANCHOR) == 1, "spec anchor count %d" % sp.count(ANCHOR)
ins = "".join("        (%r,\n         %r),\n" % (k, WHY) for k in NEW_KEEP)
head, tail = ANCHOR.split("\n", 1)
sp = sp.replace(ANCHOR, head + "\n" + ins + tail)

(OUT / "_adapt_tools_acts.py").write_text(ad, encoding="utf-8", newline="\n")
(OUT / "_adapt_tools_acts_spec.py").write_text(sp, encoding="utf-8", newline="\n")
for f in ("_adapt_tools_acts.py", "_adapt_tools_acts_spec.py"):
    compile((OUT / f).read_text(encoding="utf-8"), f, "exec")

# the proof: candidate KEEP and pattern in memory, installed adapter otherwise
ns = {}
exec(compile(sp, "spec", "exec"), ns)
import ast  # noqa: E402
fact_node = [n for n in ast.parse(ad).body if isinstance(n, ast.Assign) and getattr(n.targets[0], "id", "") == "FACT"]
assert len(fact_node) == 1
fact_src = ast.literal_eval(fact_node[0].value.args[0])  # the joined pattern literal, from the candidate's own source
proof = {}
for label, extra in (("base", None), ("t1", T / "_adapt_tools_acts_spec_t1.py"), ("t3", T / "_adapt_tools_acts_spec_t3.py")):
    spec = importlib.util.spec_from_file_location("adapt_" + label, AD)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    mod.FACT = re.compile(fact_src)
    mod.KEEP = ns["KEEP"]
    stage = OUT / ("stage_" + label)
    sys.argv = ["_adapt_tools_acts.py", "--stage", str(stage)] + (["--extra-spec", str(extra)] if extra else [])
    raw = io.BytesIO()
    buf = io.TextIOWrapper(raw, encoding="utf-8")
    real, sys.stdout = sys.stdout, buf
    try:
        mod.main()
    finally:
        buf.flush()
        sys.stdout = real
    rep = json.loads(raw.getvalue().decode("utf-8"))
    same = {n: (stage / n).read_bytes() == (T / n).read_bytes() for n in rep["tools"]}
    proof[label] = {"tools": len(rep["tools"]), "residual_count": rep["residual_count"], "residual": rep["residual"],
                    "byte_equal_installed": all(same.values()), "differs": [n for n, ok in same.items() if not ok]}
assert re.compile(fact_src).search("x = MT_LAST_VERSE") and not re.compile(fact_src).search("LAST_VERSES")
print(json.dumps({"adapter_candidate": sha((OUT / "_adapt_tools_acts.py").read_bytes()),
                  "spec_candidate": sha((OUT / "_adapt_tools_acts_spec.py").read_bytes()), "proof": proof}, indent=1))
