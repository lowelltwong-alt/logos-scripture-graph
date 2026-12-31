"""End-to-end cases for --accept-unaligned in Acts' copy of lexical_layer.py. Each case runs the tool's own main() in a
fresh process; the altered cases change the parsed text in memory only, so no staged or campaign file is written.
usage: test_accept_unaligned_acts.py TOOL HOME WORKROOT     (WORKROOT: a new folder outside M8_fable)"""
import concurrent.futures as cf, importlib.util, json, subprocess, sys
from pathlib import Path

CODES = ["--accept-undecoded", "COND-K", "--accept-undecoded", "N-ASM-S"]
G = ["--accept-unaligned", "Acts.24.7=13"]
# name: (flags, in-memory change, expected exit code, expected result, text the output must hold)
# FAILS: the checks that must fail, exactly these and no others. The injected 24:7 is invented data, so the check that
# compares every reported form with its source file must fail as well whenever it is injected.
STRICT, GAP, ARMS = "rp: every token with a Greek letter aligned (V1", "rp: every token with a Greek letter aligned EXCEPT", "arms: "
SOURCE, CODE = "every REPORTED word form and lemma", "every set A parse code"
FAILS = {"declared": [], "no_flag": [STRICT], "gap_flag_without_codes": [CODE], "count_12": [GAP, ARMS], "count_14": [GAP, ARMS],
         "other_verse_unparsed": [GAP, ARMS], "one_other_word_differs": [GAP, ARMS], "verse_aligns_after_all": [GAP, ARMS, SOURCE],
         "verse_aligns_no_flag": [SOURCE]}
CASES = {
    "declared": (CODES + G, None, 0, "PASS_WITH_DECLARED_GAP", "PASS WITH DECLARED GAP: Acts.24.7, 13 words unaligned, printed only in ACT24.csv, with no parsed copy upstream"),
    "no_flag": (CODES, None, 1, "FAIL", None),
    "gap_flag_without_codes": (G, None, 1, "FAIL", None),
    "count_12": (CODES + ["--accept-unaligned", "Acts.24.7=12"], None, 1, "FAIL", "12 declared"),
    "count_14": (CODES + ["--accept-unaligned", "Acts.24.7=14"], None, 1, "FAIL", "14 declared"),
    "other_verse_unparsed": (CODES + G, "drop", 1, "FAIL", "unaligned words outside the declared verse"),
    "one_other_word_differs": (CODES + G, "alter", 1, "FAIL", "unaligned words outside the declared verse"),
    "verse_aligns_after_all": (CODES + G, "align", 1, "FAIL", "the declaration is out of date"),
    "verse_aligns_no_flag": (CODES, "align", 1, "FAIL", None),
    "another_verse": (CODES + ["--accept-unaligned", "Acts.1.1=13"], None, 1, "REFUSED", "only Acts.24.7 may be declared"),
    "wildcard": (CODES + ["--accept-unaligned", "Acts.24.*=13"], None, 1, "REFUSED", "needs REF=WORDS"),
    "no_count": (CODES + ["--accept-unaligned", "Acts.24.7"], None, 1, "REFUSED", "needs REF=WORDS"),
    "named_twice": (CODES + G + G, None, 1, "REFUSED", "names one verse, once"),
}


def child(tool, home, work, name):
    spec = importlib.util.spec_from_file_location("lexical_layer_under_test", tool)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    flags, change, *_ = CASES[name]
    real = m.parse_A
    def altered(ctx, nm):
        A, st = real(ctx, nm)
        if nm != "ACT.csv": return A, st  # the tool parses every New Testament book; alter Acts only
        if change == "drop": del A[(1, 1)]
        if change == "alter": e = A[(1, 1)][0]; A[(1, 1)][0] = (A[(1, 1)][1][0],) + tuple(e[1:])
        if change == "align":
            like = A[(24, 8)][0]
            toks = next(t for _, k, t in ctx.witness("rp")[0] if k == (24, 7))
            A[(24, 7)] = [(t,) + tuple(like[1:]) for t in toks if m.norm(t)]
        return A, st
    if change: m.parse_A = altered
    return m.main(["--selftest", "--book", "Acts", "--home", home, "--workdir", str(Path(work) / name)] + flags)


def run(a):
    tool, home, work, name = a
    r = subprocess.run([sys.executable, "-B", "-X", "utf8", __file__, "--child", tool, home, work, name], capture_output=True, text=True, encoding="utf-8")
    want = CASES[name]
    out = r.stdout + r.stderr
    f = Path(work) / name / "selftest_result.json"
    got = json.loads(f.read_text(encoding="utf-8")) if f.exists() else None
    res = got["result"] if got else "REFUSED" if "REFUSED:" in r.stderr else "CRASH"
    failed = [c["check"][:80] for c in got["checks"] if c["result"] == "FAIL"] if got else []
    exp = FAILS.get(name, [])
    exact = len(failed) == len(exp) and all(any(f.startswith(e) for f in failed) for e in exp)
    ok = r.returncode == want[2] and res == want[3] and (want[4] is None or want[4] in out) and exact
    return {"case": name, "ok": ok, "rc": r.returncode, "result": res, "verdict": got and got["verdict"], "failed_checks": failed,
            "tail": "" if ok else out[-500:]}


if __name__ == "__main__":
    if sys.argv[1] == "--child": sys.exit(child(*sys.argv[2:6]))
    tool, home, work = sys.argv[1:4]
    if "M8_fable" in Path(work).resolve().parts: sys.exit("REFUSED: WORKROOT is inside M8_fable")
    Path(work).mkdir(parents=True)
    with cf.ThreadPoolExecutor(4) as ex: rows = list(ex.map(run, [(tool, home, work, n) for n in CASES]))
    (Path(work) / "cases.json").write_bytes((json.dumps(rows, ensure_ascii=False, indent=1) + "\n").encode("utf-8"))
    for r in rows: print(r["case"], "OK" if r["ok"] else "BAD", "rc", r["rc"], r["result"], "|", "; ".join(r["failed_checks"]) or r["verdict"] or "", r["tail"])
    print("CASES %d, BAD %d" % (len(rows), sum(not r["ok"] for r in rows)))
    sys.exit(1 if any(not r["ok"] for r in rows) else 0)
