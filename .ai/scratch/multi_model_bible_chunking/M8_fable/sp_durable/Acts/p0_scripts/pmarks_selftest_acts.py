"""Sandboxed selftest and mutation run of SP/Acts/_build_pmarks_acts.py (owed per playbook v5), ported 2026-12-09 from
Rom/p0_scripts/pmarks_selftest_rom.py with Acts' exception sets as the mutation targets.

Each case copies the builder, acts_stage_report.json and every staged output it pins, greek_lib and the RP csv
directory into its own fresh sandbox (<tmp>/M8/sp_durable/Acts and <tmp>/M8/greek_substrate), applies one mutation
there, and runs the builder there with python -B. The real SP/Acts tree and the real RP csv directory are fingerprinted
before and after; nothing is written outside the sandboxes, which are removed at the end. A case passes only if the
builder refuses with ITS intended assert message (a crash or another refusal is not a kill); m0 is the GREEN control
and must reproduce the installed outputs byte for byte. usage: python -B pmarks_selftest_acts.py
"""
import hashlib
import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

M8 = Path(__file__).resolve().parents[3]
ACTS = M8 / "sp_durable" / "Acts"
RPDIR = M8 / "greek_substrate" / "byzantine_rp_PRIMARY"
GLIB = M8 / "greek_substrate" / "tools" / "greek_lib.py"
REPORT = json.loads((ACTS / "acts_stage_report.json").read_text(encoding="utf-8"))
STAGED = ["_build_pmarks_acts.py", "acts_stage_report.json"] + sorted(REPORT["outputs"])
OUTS = ["pmarks_Acts.json", "web_greek_offset_map.json"]
assert not set(OUTS) & set(STAGED), "an output is also a staged input"


def sha(b):
    return hashlib.sha256(b).hexdigest()


def tree(d):
    return {p.name: sha(p.read_bytes()) for p in sorted(d.iterdir()) if p.is_file()}


def box(root):
    m8 = root / "M8"
    acts = m8 / "sp_durable" / "Acts"
    acts.mkdir(parents=True)
    for f in STAGED:
        shutil.copyfile(ACTS / f, acts / f)
    (m8 / "greek_substrate" / "tools").mkdir(parents=True)
    shutil.copyfile(GLIB, m8 / "greek_substrate" / "tools" / "greek_lib.py")
    shutil.copytree(RPDIR, m8 / "greek_substrate" / "byzantine_rp_PRIMARY")
    return m8, acts


def jedit(p, fn):
    j = json.loads(p.read_text(encoding="utf-8"))
    fn(j)
    p.write_text(json.dumps(j, ensure_ascii=False, indent=1) + "\n", encoding="utf-8", newline="\n")


def reseal_out(acts, name):
    b = (acts / name).read_bytes()
    jedit(acts / "acts_stage_report.json", lambda j: j["outputs"][name].update(sha256=sha(b)))


def reseal_csv(m8, acts, key, fname):
    b = (m8 / "greek_substrate" / "byzantine_rp_PRIMARY" / fname).read_bytes()
    jedit(acts / "acts_stage_report.json", lambda j: j["sources"][key].update(sha256=sha(b)))


def vcheck(fn):
    """Mutate web_greek_verse_check.json and reseal its pinned sha, so the case reaches the assert it targets."""
    def g(m8, acts):
        jedit(acts / "web_greek_verse_check.json", fn)
        reseal_out(acts, "web_greek_verse_check.json")
    return g


def entry(ref, **upd):
    def f(j):
        hits = [e for e in j["verses_not_in_all_three"] if e["ref"] == ref]
        assert len(hits) == 1, (ref, len(hits))
        hits[0].update(upd)
    return f


def csv_edit(m8, fname, ref_cv, fn):
    p = m8 / "greek_substrate" / "byzantine_rp_PRIMARY" / fname
    raw = p.read_bytes().decode("utf-8")
    lines = raw.split("\n")
    hits = [i for i, ln in enumerate(lines) if ln.startswith(ref_cv + ",")]
    assert len(hits) == 1, (fname, ref_cv, hits)
    lines[hits[0]] = fn(lines[hits[0]])
    p.write_bytes("\n".join(lines).encode("utf-8"))


def pilcrow_at_word(k):
    def f(line):
        c, v, body = line.split(",", 2)
        q = body.startswith('"')
        words = body.strip('"').split(" ")
        words.insert(k, "\u00b6")
        body = " ".join(words)
        return "%s,%s,%s" % (c, v, '"%s"' % body if q else body)
    return f


def tsv_edit(acts, name, fn):
    p = acts / name
    p.write_bytes("\n".join(fn(p.read_text(encoding="utf-8").split("\n"))).encode("utf-8"))
    reseal_out(acts, name)


def drop_last_word(ref):
    def f(lines):
        out = []
        for ln in lines:
            if ln.startswith(ref + "\t"):
                ln = ln.rsplit(" ", 1)[0]
            out.append(ln)
        return out
    return f


CASES = [
    ("m0_baseline", None, None),
    ("m1_staged_drift", lambda m8, a: (a / "Acts_sbl.txt").write_bytes((a / "Acts_sbl.txt").read_bytes() + b"x"),
     "drifted from acts_stage_report.json"),
    ("m2_not_in_all_three_set", vcheck(lambda j: j["verses_not_in_all_three"].pop(0)),
     "verses not in all three changed"),
    ("m3_none_prints_printed", vcheck(entry("Acts.8.37", rp=True)), "is printed by a witness"),
    ("m4_rp_only_broken", vcheck(entry("Acts.24.7", rp=False)), "is not RP-only"),
    ("m5_sbl_absence_not_sbl_only", vcheck(entry("Acts.28.29", rp=False)), "absence is not SBL-only"),
    ("m6_renumbered_not_sbl_only", vcheck(entry("Acts.19.41", web=False)), "absence is not SBL-only"),
    ("m7_divergent_chapters", vcheck(lambda j: j.update(divergent_chapters=[19, 24])), "divergent chapters changed"),
    ("m8_flags_dropped", vcheck(lambda j: j.update(crosswalk_flags=[])), "crosswalk flags changed"),
    ("m9_report_empty_markers", lambda m8, a: jedit(a / "acts_stage_report.json",
                                                    lambda j: j["web"].update(empty_verse_markers=[])),
     "stage report empty markers changed"),
    ("m10_merged_set", lambda m8, a: jedit(a / "acts_stage_report.json",
                                           lambda j: j["sources"]["rp_separate_csv"].update(merged_MEASURED=[])),
     "RP merged set changed"),
    ("m11_separate_csv_drift", lambda m8, a: (m8 / "greek_substrate" / "byzantine_rp_PRIMARY" / "ACT24.csv").write_bytes(
        (m8 / "greek_substrate" / "byzantine_rp_PRIMARY" / "ACT24.csv").read_bytes() + b"\n"),
     "RP separate csv drifted from acts_stage_report.json"),
    # well-formed drift (a doubled space keeps the csv parseable). The first version cut the closing quote, so
    # greek_lib.load_rp() crashed on the row before the builder reached its digest assert: a harness defect, not a kill.
    ("m12_rp_csv_drift", lambda m8, a: csv_edit(m8, "ACT.csv", "1,2", lambda ln: ln.replace(" ", "  ", 1)),
     "RP csv drifted from acts_stage_report.json"),
    ("m13_new_midverse_pilcrow", lambda m8, a: (csv_edit(m8, "ACT.csv", "1,2", pilcrow_at_word(3)),
                                                reseal_csv(m8, a, "rp_csv", "ACT.csv")),
     "RP mid-verse pilcrows changed"),
    ("m14_second_midverse_pilcrow", lambda m8, a: (csv_edit(m8, "ACT.csv", "7,2", pilcrow_at_word(12)),
                                                   reseal_csv(m8, a, "rp_csv", "ACT.csv")),
     "carries more than one mid-verse pilcrow"),
    ("m15_rp_sbl_refsets", lambda m8, a: tsv_edit(a, "Acts_rp.txt",
                                                  lambda ls: [x for x in ls if not x.startswith("Acts.28.29\t")]),
     "RP/SBL ref sets differ beyond the exception sets"),
    ("m16_moved_words_not_at_host_end", lambda m8, a: tsv_edit(a, "Acts_sbl.txt", drop_last_word("Acts.19.40")),
     "Acts.19.41's words are not at the end of SBLGNT Acts.19.40"),
]


def run_case(name, mut, want):
    root = Path(tempfile.mkdtemp(prefix="acts_pmarks_" + name + "_"))
    try:
        m8, acts = box(root)
        if mut:
            mut(m8, acts)
        r = subprocess.run([sys.executable, "-B", str(acts / "_build_pmarks_acts.py")], cwd=str(acts),
                           capture_output=True, text=True, encoding="utf-8", env={"PYTHONUTF8": "1",
                                                                                  "SYSTEMROOT": r"C:\Windows"})
        if want is None:
            same = {o: (acts / o).exists() and (acts / o).read_bytes() == (ACTS / o).read_bytes() for o in OUTS}
            return {"rc": r.returncode, "byte_identical": same, "pass": r.returncode == 0 and all(same.values()),
                    "stderr_tail": r.stderr[-300:]}
        tail = r.stderr.strip().splitlines()[-1] if r.stderr.strip() else ""
        ok = r.returncode != 0 and tail.startswith("AssertionError") and want in tail
        return {"rc": r.returncode, "refusal": tail[:200], "pass": ok}
    finally:
        shutil.rmtree(root, ignore_errors=True)


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    before = (tree(ACTS), tree(RPDIR))
    res = {n: run_case(n, m, w) for n, m, w in CASES}
    after = (tree(ACTS), tree(RPDIR))
    res["real_trees_unchanged"] = {"pass": before == after}
    passed = sum(1 for v in res.values() if v["pass"])
    fails = {k: v for k, v in res.items() if not v["pass"]}
    print(json.dumps({"passed": passed, "of": len(res), "failures": fails}, ensure_ascii=False, indent=1))
    return 0 if passed == len(res) else 1


if __name__ == "__main__":
    sys.exit(main())
