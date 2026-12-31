"""Lane T4F runner, in OUT only: install my generator/selfcheck in the mirror, run the generator and the selfcheck (full
and --artifacts-only), then the broken copies; write _runs.json. usage: _run.py [--fresh]  (--fresh: OUT/TOOLKIT.md is
mine from an earlier run of this script and is replaced)."""
import ast, hashlib, json, os, re, shutil, subprocess, sys
from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path

OUT = Path(r"C:\Users\lowel\AppData\Local\Temp\claude\s\390119292798\scratchpad\acts_p0\lane_T4F")
sys.path.insert(0, str(OUT))
sys.dont_write_bytecode = True
import _setup  # noqa: E402  (PINS only; its main() is not run)

SP = Path(_setup.SP)
MSP = OUT / "mirror" / "M8" / "sp_durable"
BK = MSP / "Acts"
TL = BK / "tools"
ENV = dict(os.environ, PYTHONUTF8="1", PYTHONDONTWRITEBYTECODE="1")
PINNED = {rel for rel, _, _ in _setup.PINS}
MIRRORED = {rel for rel, _, m in _setup.PINS if m in ("m", "g")} | {"Rom/tools/TOOLKIT.md"}
sha = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()  # noqa: E731
R = {"generator_runs": [], "selfcheck_runs": [], "broken_copies": [], "absent_ok": []}

# install my two files in the mirror; Romans' toolkit byte-exact (pinned; read by the E-65 floor; see report findings)
for n in ("gen_toolkit_acts.py", "_toolkit_selfcheck.py"):
    shutil.copyfile(OUT / n, TL / n)
rt = MSP / "Rom" / "tools" / "TOOLKIT.md"
rt.parent.mkdir(parents=True, exist_ok=True)
shutil.copyfile(SP / "Rom" / "tools" / "TOOLKIT.md", rt)
assert sha(rt) == "644367e721c1d0392f359df803d17e091101d747a0673ef28408b989ec181deb"

# --absent-ok: every named input the selfcheck reads that is not in the mirror; each must be unpinned
sc_tree = ast.parse((TL / "_toolkit_selfcheck.py").read_text(encoding="utf-8"))
lit = {a.targets[0].id: a.value for a in sc_tree.body if isinstance(a, ast.Assign) and hasattr(a.targets[0], "id")}
pred = list(ast.literal_eval(lit["PREDECESSOR_JSON"])) + list(ast.literal_eval(lit["PREDECESSOR_TOOLKITS"]))
st = json.loads((BK / "acts_stage_report.json").read_text(encoding="utf-8"))
dev = json.loads((BK / "acts_device_inventory.json").read_text(encoding="utf-8"))


def sp_rel(p):   # BK-relative name -> SP-relative
    return Path(os.path.relpath(os.path.normpath(BK / p), MSP)).as_posix()


absent = [r for r in pred if r not in MIRRORED]
absent += [n for n in list(st["outputs"]) + list(dev["inputs"]) if sp_rel(n) not in MIRRORED]
assert not [a for a in absent if (a in PINNED or sp_rel(a) in PINNED)], "a pinned file would be declared unread"
R["absent_ok"] = absent
AO = [x for a in absent for x in ("--absent-ok", a)]


def run(cmd):
    r = subprocess.run([sys.executable, "-B"] + [str(c) for c in cmd], capture_output=True, text=True, encoding="utf-8",
                       env=ENV, cwd=OUT)
    return r.returncode, r.stdout, r.stderr


def gen(out_md):
    rc, so, se = run([TL / "gen_toolkit_acts.py", out_md])
    head = json.loads(so) if rc == 0 else {}
    return {"rc": rc, "lines": head.get("lines"), "bytes": head.get("bytes"), "stderr_tail": se.strip()[-300:]}


def sc(*extra):
    rc, so, se = run([TL / "_toolkit_selfcheck.py", *extra, *AO])
    v = json.loads(so) if so.strip().startswith("{") else {}
    return {"mode": "artifacts-only" if "--artifacts-only" in extra else "full", "rc": rc, "checks": v.get("checks"),
            "passed": v.get("passed"), "failed": v.get("failed"), "verdict": v.get("verdict", "NO VERDICT"),
            "e65_sources_read": v.get("e65_sources_read"), "e65_exempt_unverified": v.get("e65_exempt_unverified"),
            "declared_unread_n": len(v.get("declared_unread", [])), "stderr_tail": se.strip()[-300:]}


tk = OUT / "TOOLKIT.md"
if "--fresh" in sys.argv:
    tk.unlink()
g = gen(tk)
g["mode"] = "normal, writes OUT/TOOLKIT.md"
R["generator_runs"].append(g)
print("GEN", json.dumps(g)[:400])
if g["rc"] == 0:
    for extra in (("--artifacts-only",), ("--toolkit", tk)):
        s = sc(*extra)
        R["selfcheck_runs"].append(s)
        print("SC", json.dumps({k: s[k] for k in ("mode", "rc", "checks", "passed", "failed", "verdict")}, ensure_ascii=False)[:900])
green = g["rc"] == 0 and all(s["verdict"] == "GREEN" for s in R["selfcheck_runs"]) and len(R["selfcheck_runs"]) == 2

if green:
    bd = OUT / "broken"
    bd.mkdir(exist_ok=True)
    text = tk.read_text(encoding="utf-8")
    spec = spec_from_file_location("sc_probe", TL / "_toolkit_selfcheck.py")
    scm = module_from_spec(spec)
    sys.path.insert(0, str(TL))
    spec.loader.exec_module(scm)
    scm.ABSENT_OK.update(absent)
    want, _read = scm.e65_sources(lambda name, ok: None)
    fig = min(x for x in want if str(x) not in text)
    # B1: TOOLKIT.md names a verse Acts does not have
    b1 = bd / "B1_TOOLKIT.md"
    b1.write_text(text + "\nBroken copy B1: a reference to 28:99.\n", encoding="utf-8", newline="\n")
    s = sc("--toolkit", b1)
    R["broken_copies"].append({"id": "B1", "targets": "chapter:verse existence in TOOLKIT.md", **s})
    # B2: TOOLKIT.md carries a predecessor-only figure
    b2 = bd / "B2_TOOLKIT.md"
    b2.write_text(text + "\nBroken copy B2: a figure of %d.\n" % fig, encoding="utf-8", newline="\n")
    s = sc("--toolkit", b2)
    R["broken_copies"].append({"id": "B2", "targets": "E-65 floor over TOOLKIT.md (figure %d)" % fig, **s})
    # B3: an Acts tool (not a device-inventory input) carries a predecessor-only figure; mirror file restored after
    ins = {sp_rel(n) for n in dev["inputs"]}
    victim = next(TL / n for n in ("sweep.py", "check_tiling.py", "_punct_boundary_sweep.py") if sp_rel("tools/" + n) not in ins)
    orig = victim.read_bytes()
    try:
        victim.write_bytes(orig + ('\n_B3_PROBE = "lane T4F broken copy B3: a figure of %d"\n' % fig).encode("utf-8"))
        s = sc("--artifacts-only")
    finally:
        victim.write_bytes(orig)
    assert victim.read_bytes() == orig
    R["broken_copies"].append({"id": "B3", "targets": "E-65 floor over %s (figure %d)" % (victim.name, fig), **s})
    # B4: ngram7.py without the call to attribution_lines(); the generator must refuse. Mirror file restored after
    ng = TL / "ngram7.py"
    orig = ng.read_bytes()
    t = orig.decode("utf-8")
    old = 'for s in attribution_lines(inv)) + "|"   # Rom V1'
    assert t.count(old) == 1
    try:
        ng.write_bytes(t.replace(old, 'for s in ()) + "|"   # Rom V1').encode("utf-8"))
        g4 = gen(bd / "B4_TOOLKIT.md")
    finally:
        ng.write_bytes(orig)
    assert sha(ng) == "065f20cb48835a9a04b8aebc2e496d61bb3ec306c268027c6c9f9fa2326d6171"
    g4["mode"] = "broken copy B4: ngram7.py with the call to attribution_lines() removed"
    R["generator_runs"].append(g4)
    R["broken_copies"].append({"id": "B4", "targets": "generator refuses an ngram7.py without the V1 call",
                               "rc": g4["rc"], "refused": "REFUSED: ngram7.py's device_key_pattern() does not call attribution_lines()"
                               in g4["stderr_tail"], "stderr_tail": g4["stderr_tail"]})
    for b in R["broken_copies"]:
        print("BROKEN", b["id"], b["rc"], json.dumps(b.get("failed", b.get("refused")), ensure_ascii=False)[:400])

# mirror intact after the broken copies (every mirrored pin, by digest)
bad = [rel for rel, want, m in _setup.PINS if m == "m" and rel not in ("Acts/tools/gen_toolkit_acts.py",
       "Acts/tools/_toolkit_selfcheck.py") and sha(MSP / rel) != want]
R["mirror_intact"] = not bad
R["lf_only"] = {n: (OUT / n).read_bytes().count(b"\r") == 0 for n in ("gen_toolkit_acts.py", "_toolkit_selfcheck.py", "TOOLKIT.md")
                if n != "TOOLKIT.md" or g["rc"] == 0}
sel = {s["mode"]: s for s in R["selfcheck_runs"]}
bc = {b["id"]: b for b in R["broken_copies"]}
R["final_lines"] = [
    "# Acts Phase 0 lane T4F (acts_p0_toolkit_t4f_a1#e1, claude-opus-5-5, grader_fallback (OW-25))",
    "- Inputs: all 49 pinned digests matched disk; brief and contract digests matched.",
    "- Item 1 (V1): generator now asserts Rom V1 as installed (AST: device_key_pattern() calls attribution_lines(); fail-closed lines; order); TOOLKIT.md states the mask, --no-key-strip, the test and its NOT RUN real arm.",
    "- Item 2 (gap): rows with invocation, arguments, arms, reads and writes for the nine tools plus _test_ngram7_mask.py and _adapt_tools_acts_spec_ngm.py, each clause asserted against source.",
    "- Item 3 (E-65): 21 E65_EXEMPT rows, one per (file, number), for the five measured hits; contexts located in source; the two new files join OWN_PY.",
    "- Generator: %s." % "; ".join("%s rc=%s" % (x["mode"], x["rc"]) for x in R["generator_runs"]),
    "- Selfcheck: %s." % "; ".join("%s %s %s/%s" % (k, v["verdict"], v["passed"], v["checks"]) for k, v in sel.items()),
    "- Broken copies: %s." % "; ".join("%s rc=%s failed=%s" % (k, v["rc"], v.get("failed", "REFUSED" if v.get("refused") else v.get("stderr_tail")))
                                      for k, v in bc.items()),
    "- --absent-ok: %d unpinned files (36 predecessor JSON, John's toolkit and unmirrored staging inputs), listed in report.json." % len(absent),
    "- Deviation: Rom/tools/TOOLKIT.md (pinned, use line READ) was copied byte-exact into the mirror so the floor reads it; --absent-ok is barred for pinned files.",
    "- Could not do: show the 21 new exemptions in use (their numbers live in unpinned predecessor files); the selfcheck lists them as e65_exempt_unverified in such a run. Only the orchestrator's SP run can confirm them.",
    "- Could not rerun T4's own three broken copies (unnamed in my inputs); B1-B3 are reconstructions.",
    "- Self-disclosed: one empty `python -B -c \"\"` ran in a Bash chain (no effect), against the no-inline-Python rule.",
    "- E-19: no listing, glob, recursive search or existence check was run.",
]
(OUT / "_runs.json").write_text(json.dumps(R, ensure_ascii=False, indent=1) + "\n", encoding="utf-8", newline="\n")
print("GREEN_MAIN", green, "MIRROR_INTACT", R["mirror_intact"], "LF", R["lf_only"], "ABSENT", len(absent))
