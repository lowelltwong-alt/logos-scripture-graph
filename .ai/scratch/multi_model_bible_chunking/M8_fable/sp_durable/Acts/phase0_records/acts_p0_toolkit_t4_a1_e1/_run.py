"""Lane T4 runner. Modes: gen | sc | broken | e65 | final. Writes only under OUT; LF only."""
import ast, hashlib, json, os, re, subprocess, sys
from pathlib import Path

OUT = Path(r"C:\Users\lowel\AppData\Local\Temp\claude\s\390119292798\scratchpad\acts_p0\lane_T4")
SPM = OUT / "mirror" / "M8" / "sp_durable"
T = SPM / "Acts" / "tools"
RUNS = OUT / "runs"
ENV = dict(os.environ, PYTHONUTF8="1", PYTHONDONTWRITEBYTECODE="1", TMP=str(OUT / "tmp"), TEMP=str(OUT / "tmp"),
           TMPDIR=str(OUT / "tmp"))
ROMTK_SRC = Path(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Rom\tools\TOOLKIT.md")
ROMTK_SHA = "644367e721c1d0392f359df803d17e091101d747a0673ef28408b989ec181deb"
sys.stdout.reconfigure(encoding="utf-8")


def sha(b):
    return hashlib.sha256(b).hexdigest()


def wjson(name, obj):
    RUNS.mkdir(parents=True, exist_ok=True)
    with open(RUNS / name, "w", encoding="utf-8", newline="\n") as f:
        json.dump(obj, f, ensure_ascii=False, indent=1)


def run(args):
    p = subprocess.run([sys.executable, "-B"] + args, cwd=T, capture_output=True, text=True, encoding="utf-8", env=ENV)
    return p.returncode, p.stdout, p.stderr


def prep_romtk():
    """Romans' pinned toolkit, byte-exact, so the mirror's E-65 floor has its named Romans source."""
    b = ROMTK_SRC.read_bytes()
    assert sha(b) == ROMTK_SHA
    dst = SPM / "Rom" / "tools" / "TOOLKIT.md"
    dst.parent.mkdir(parents=True, exist_ok=True)
    try:
        with open(dst, "xb") as f:
            f.write(b)
    except FileExistsError:
        pass
    assert sha(dst.read_bytes()) == ROMTK_SHA


def absent_list():
    tree = ast.parse((T / "_toolkit_selfcheck.py").read_text(encoding="utf-8"))
    vals = {}
    for a in tree.body:
        if isinstance(a, ast.Assign) and getattr(a.targets[0], "id", None) in ("PREDECESSOR_JSON", "PREDECESSOR_TOOLKITS"):
            vals[a.targets[0].id] = ast.literal_eval(a.value)
    out = []
    for rel in vals["PREDECESSOR_JSON"]:
        out += ["--absent-ok", rel]
    for rel in vals["PREDECESSOR_TOOLKITS"]:
        if rel != "Rom/tools/TOOLKIT.md":
            out += ["--absent-ok", rel]
    return out + ["--absent-ok", "Acts_web.usfm"]


def short(stdout):
    try:
        d = json.loads(stdout)
        return {k: d.get(k) for k in ("checks", "passed", "failed", "e65_sources_read", "cross_book_cv_skipped",
                                       "verdict", "scope")}
    except ValueError:
        return {"unparsed": stdout[-1500:]}


mode = sys.argv[1]
if mode == "gen":
    prep_romtk()
    tk = T / "TOOLKIT.md"
    try:
        tk.unlink()                     # the lane's own earlier mirror output; the generator itself is create-only
    except FileNotFoundError:
        pass
    rc, so, se = run([str(T / "gen_toolkit_acts.py"), str(tk)])
    print(json.dumps({"rc": rc, "stdout": so[-2500:], "stderr": se[-2500:]}, ensure_ascii=False))
    if rc == 0:
        b = tk.read_bytes()
        assert b"\r" not in b
        with open(OUT / "TOOLKIT.md", "wb") as f:
            f.write(b)
    wjson("gen_%s.json" % sys.argv[2], {"rc": rc, "stdout": so, "stderr": se})
elif mode == "sc":
    res = {}
    for tag, extra in (("full", []), ("artifacts_only", ["--artifacts-only"])):
        rc, so, se = run([str(T / "_toolkit_selfcheck.py")] + extra + absent_list())
        res[tag] = {"rc": rc, "summary": short(so), "stderr": se[-1500:]}
        wjson("sc_%s_%s.json" % (tag, sys.argv[2]), {"rc": rc, "stdout": so, "stderr": se})
    print(json.dumps(res, ensure_ascii=False, indent=1))
elif mode == "broken":
    text = (T / "TOOLKIT.md").read_text(encoding="utf-8")
    inv = json.loads((SPM / "Acts" / "verse_inventory.json").read_text(encoding="utf-8"))
    nv = inv["total_verses"]
    a_old, a_new = "**%d verses / " % nv, "**%d verses / " % (nv - 1)
    z_old = "`absent_in_sbl` (24:7, 28:29)"
    z_new = "`absent_in_sbl` (24:7, 28:28)"
    r_old = "Chapter counts are on the WEB face"
    r_new = "Romans prints 433 verses. Chapter counts are on the WEB face"
    res = {}
    for tag, old, new in (("verse_total", a_old, a_new), ("zone_verse", z_old, z_new), ("romans_433", r_old, r_new)):
        assert text.count(old) == 1, (tag, text.count(old))
        p = OUT / "broken" / ("TOOLKIT_%s.md" % tag)
        with open(p, "w", encoding="utf-8", newline="\n") as f:
            f.write(text.replace(old, new))
        rc, so, se = run([str(T / "_toolkit_selfcheck.py"), "--toolkit", str(p)] + absent_list())
        s = short(so)
        res[tag] = {"edit": [old, new], "rc": rc, "verdict": s.get("verdict"), "failed": s.get("failed"),
                    "stderr": se[-800:]}
    wjson("broken.json", res)
    print(json.dumps(res, ensure_ascii=False, indent=1))
elif mode == "e65":
    sys.path.insert(0, str(T))
    import _toolkit_selfcheck as sc
    al = absent_list()
    sc.ABSENT_OK.update(al[i + 1] for i in range(0, len(al), 2))
    seen = []
    want, read = sc.e65_sources(lambda n, ok: seen.append((n, ok)))
    reg = sc._generated_region((SPM / "Rom" / "tools" / "TOOLKIT.md").read_text(encoding="utf-8"))
    reg = sc.CODEPOINT.sub(" ", reg)
    rom_ints = sorted({int(x.replace(",", "")) for x in sc.NUM.findall(reg)})
    own = set()
    for n in sc.TOP_JSON:
        sc._ints(sc._j(sc.BK / n), own)
    res = {
        "sources_read": read, "want_size": len(want), "want_min": min(want), "433_in_want": 433 in want,
        "blind1_below_100": {"romans_region_ints_below_100": [x for x in rom_ints if x < 100],
                             "floor_threshold": "x >= 100 in e65_sources",
                             "probe_16_flagged": 16 in want},
        "blind2_also_acts_int": {"romans_region_ints_ge100_dropped_as_acts_ints": [x for x in rom_ints if x >= 100 and x in own],
                                 "count": sum(1 for x in rom_ints if x >= 100 and x in own)},
        "blind3_non_integer": {"NUM_on_433.5": sc.NUM.findall("Romans 433.5 x"), "NUM_on_4.33": sc.NUM.findall("ratio 4.33"),
                               "NUM_on_433": sc.NUM.findall("Romans 433 x"),
                               "json_floats_collected": "no: _ints keeps int only"},
    }
    ctx = []
    for rel in sc.OWN_PY:
        p = sc.BK / rel
        for v in sc._consts(p):
            for m in sc.NUM.finditer(v):
                if int(m.group(0).replace(",", "")) in want:
                    ctx.append([p.name, m.group(0), v[max(0, m.start() - 50):m.end() + 30]])
    res["hit_contexts"] = ctx
    wjson("e65_measure.json", res)
    print(json.dumps(res, ensure_ascii=False, indent=1))
elif mode == "final":
    d = {}
    for n in ("gen_toolkit_acts.py", "_toolkit_selfcheck.py", "TOOLKIT.md"):
        b = (T / n).read_bytes()
        assert b"\r" not in b
        with open(OUT / n, "wb") as f:
            f.write(b)
        d[n] = sha((OUT / n).read_bytes())
        assert d[n] == sha(b)
    print(json.dumps(d))
