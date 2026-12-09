"""Sandboxed selftest and mutation run of SP/Rev/_build_pmarks_rev.py (owed since staging; Romans precedent).

Ported 2026-12-09 from Rom/p0_scripts/pmarks_selftest_rom.py 27d780041878: the sandbox, fingerprint and kill rules are
Romans'; the mutants are Revelation's, one per assert of the Revelation builder (the 12:18 SBL-only verse, the 13:1
split, the RP mid-verse pilcrow set and its multiplicity, WEB's 13:1 footnote). Each case copies the builder, its
staged inputs, greek_lib and the RP csvs into its own fresh sandbox (<tmp>/M8/sp_durable/Rev and
<tmp>/M8/greek_substrate), applies one mutation there, and runs the builder there with python -B. The real SP/Rev tree
and the real RP csv directory are fingerprinted before and after; nothing is written outside the sandboxes, which are
removed at the end. A case passes only if the builder refuses with ITS intended assert message (a crash or another
refusal is not a kill); m0 is the GREEN control and must reproduce the installed outputs byte for byte. A mutation of
a file the stage report pins reseals that digest, so the case reaches the assert it targets. Paths are absolute.
"""
import hashlib
import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

M8 = Path(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable")
REV = M8 / "sp_durable" / "Rev"
RPDIR = M8 / "greek_substrate" / "byzantine_rp_PRIMARY"
GLIB = M8 / "greek_substrate" / "tools" / "greek_lib.py"
STAGED = ["_build_pmarks_rev.py", "rev_stage_report.json", "web_greek_verse_check.json", "Rev_web.usfm",
          "Rev_web_clean.txt", "Rev_rp.txt", "Rev_sbl.txt", "verse_inventory.json"]
OUTS = ["pmarks_Rev.json", "web_greek_offset_map.json"]
PIL = "\u00b6"


def sha(b):
    return hashlib.sha256(b).hexdigest()


def tree(d):
    return {p.name: sha(p.read_bytes()) for p in sorted(d.iterdir()) if p.is_file()}


def box(root):
    m8 = root / "M8"
    rev = m8 / "sp_durable" / "Rev"
    rev.mkdir(parents=True)
    for f in STAGED:
        shutil.copyfile(REV / f, rev / f)
    (m8 / "greek_substrate" / "tools").mkdir(parents=True)
    shutil.copyfile(GLIB, m8 / "greek_substrate" / "tools" / "greek_lib.py")
    shutil.copytree(RPDIR, m8 / "greek_substrate" / "byzantine_rp_PRIMARY")
    return m8, rev


def jedit(p, fn):
    j = json.loads(p.read_text(encoding="utf-8"))
    fn(j)
    p.write_text(json.dumps(j, ensure_ascii=False, indent=1) + "\n", encoding="utf-8", newline="\n")


def reseal_out(rev, name):
    b = (rev / name).read_bytes()
    jedit(rev / "rev_stage_report.json", lambda j: j["outputs"][name].update(sha256=sha(b)))


def reseal_csv(m8, rev):
    b = (m8 / "greek_substrate" / "byzantine_rp_PRIMARY" / "REV.csv").read_bytes()
    jedit(rev / "rev_stage_report.json", lambda j: j["sources"]["rp_csv"].update(sha256=sha(b)))


def vcheck(fn):
    def g(m8, rev):
        jedit(rev / "web_greek_verse_check.json", fn)
        reseal_out(rev, "web_greek_verse_check.json")
    return g


def csv_edit(m8, ref_cv, fn):
    p = m8 / "greek_substrate" / "byzantine_rp_PRIMARY" / "REV.csv"
    lines = p.read_bytes().decode("utf-8").split("\n")
    hits = [i for i, ln in enumerate(lines) if ln.startswith(ref_cv + ",")]
    assert len(hits) == 1, (ref_cv, hits)
    new = fn(lines[hits[0]])
    assert new != lines[hits[0]], ("mutation changed nothing", ref_cv)
    lines[hits[0]] = new
    p.write_bytes("\n".join(lines).encode("utf-8"))


def mid_pilcrow(line):
    c, v, body = line.split(",", 2)
    q = body.startswith('"')
    words = body.strip('"').split(" ")
    words.insert(3, PIL)
    body = " ".join(words)
    return "%s,%s,%s" % (c, v, '"%s"' % body if q else body)


def drop_last_pilcrow(line):
    i = line.rindex(PIL)
    return line[:i] + line[i + (2 if line[i + 1:i + 2] == " " else 1):]


def tsv_edit(rev, name, ref, fn):
    p = rev / name
    lines = p.read_text(encoding="utf-8").split("\n")
    hits = [i for i, ln in enumerate(lines) if ln.startswith(ref + "\t")]
    assert len(hits) == 1, (name, ref, hits)
    if fn is None:
        del lines[hits[0]]
    else:
        r, t = lines[hits[0]].split("\t", 1)
        nt = fn(t)
        assert nt != t, ("mutation changed nothing", name, ref)
        lines[hits[0]] = r + "\t" + nt
    p.write_bytes("\n".join(lines).encode("utf-8"))
    reseal_out(rev, name)


def drop_web_13_1_footnote(m8, rev):
    p = rev / "Rev_web_clean.txt"
    lines = p.read_text(encoding="utf-8").split("\n")
    ch, cur, n = None, None, 0
    for i, ln in enumerate(lines):
        if ln.startswith("===== REVELATION "):
            ch = int(ln.split()[2])
            continue
        if ln.startswith("[v] "):
            cur = (ch, ln.split()[1])
        if cur == (13, "1") and "[fn]" in ln:
            n += ln.count("[fn]")
            lines[i] = ln.replace("[fn]", "")
    assert n >= 1, "no [fn] found in WEB 13:1"
    p.write_bytes("\n".join(lines).encode("utf-8"))
    reseal_out(rev, "Rev_web_clean.txt")


CASES = [
    ("m0_baseline", None, None),
    ("m1_staged_drift", lambda m8, rev: (rev / "Rev_sbl.txt").write_bytes((rev / "Rev_sbl.txt").read_bytes() + b"x"),
     "drifted from rev_stage_report.json"),
    ("m2_absent_set", vcheck(lambda j: j["verses_not_in_all_three"].pop(0)), "verses not in all three changed"),
    ("m3_1218_not_sbl_only", vcheck(lambda j: j["verses_not_in_all_three"][0].update(rp=True)),
     "the 12:18 divergence is not SBL-only"),
    ("m4_divergent_chapters", vcheck(lambda j: j.update(divergent_chapters=[12, 13])), "divergent chapters changed"),
    ("m5_crosswalk_flag", vcheck(lambda j: j.update(crosswalk_flags=["Rev.12.18"])), "crosswalk flags appeared"),
    ("m6_report_empty_markers", lambda m8, rev: jedit(rev / "rev_stage_report.json",
                                                     lambda j: j["web"].update(empty_verse_markers=[[16, 25]])),
     "stage report empty markers changed"),
    ("m7_rp_csv_drift", lambda m8, rev: csv_edit(m8, "1,1", lambda ln: ln.replace(" ", "  ", 1)),
     "RP csv drifted from rev_stage_report.json"),
    ("m8_new_midverse_pilcrow", lambda m8, rev: (csv_edit(m8, "4,1", mid_pilcrow), reseal_csv(m8, rev)),
     "RP mid-verse pilcrows changed|greek_lib's pilcrow verses differ"),
    ("m9_midverse_multiplicity", lambda m8, rev: (csv_edit(m8, "7,5", drop_last_pilcrow), reseal_csv(m8, rev)),
     "RP mid-verse multiplicity changed"),
    ("m10_rp_sbl_refsets", lambda m8, rev: tsv_edit(rev, "Rev_rp.txt", "Rev.22.21", None),
     "RP/SBL ref sets differ beyond SBL_ONLY"),
    ("m11_rp_13_1_head", lambda m8, rev: tsv_edit(rev, "Rev_rp.txt", "Rev.13.1", lambda t: t.split(" ", 2)[2]),
     "RP 13:1 no longer opens with the standing clause"),
    ("m12_sbl_12_18", lambda m8, rev: tsv_edit(rev, "Rev_sbl.txt", "Rev.12.18", lambda t: t + " \u03ba\u03b1\u1f76"),
     "SBLGNT 12:18 changed"),
    ("m13_sbl_13_1_head", lambda m8, rev: tsv_edit(rev, "Rev_sbl.txt", "Rev.13.1", lambda t: t.split(" ", 2)[2]),
     "SBLGNT 13:1 no longer opens after the clause"),
    ("m14_web_13_1_footnote", drop_web_13_1_footnote, "WEB's 13:1 footnote"),
]


def run_case(name, mut, want):
    root = Path(tempfile.mkdtemp(prefix="rev_pmarks_" + name + "_"))
    try:
        m8, rev = box(root)
        if mut:
            mut(m8, rev)
        r = subprocess.run([sys.executable, "-B", str(rev / "_build_pmarks_rev.py")], cwd=str(rev),
                           capture_output=True, text=True, encoding="utf-8",
                           env={"PYTHONUTF8": "1", "SYSTEMROOT": r"C:\Windows"})
        if want is None:
            same = {o: (rev / o).exists() and (rev / o).read_bytes() == (REV / o).read_bytes() for o in OUTS}
            return {"rc": r.returncode, "byte_identical": same, "pass": r.returncode == 0 and all(same.values()),
                    "stderr_tail": r.stderr[-300:]}
        tail = r.stderr.strip().splitlines()[-1] if r.stderr.strip() else ""
        ok = r.returncode != 0 and tail.startswith("AssertionError") and any(w in tail for w in want.split("|"))
        return {"rc": r.returncode, "refusal": tail[:200], "pass": ok}
    except AssertionError as e:  # a mutation that could not be applied is a harness failure, never a kill
        return {"rc": None, "harness_error": repr(e)[:200], "pass": False}
    finally:
        shutil.rmtree(root, ignore_errors=True)


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    before = (tree(REV), tree(RPDIR))
    res = {n: run_case(n, m, w) for n, m, w in CASES}
    after = (tree(REV), tree(RPDIR))
    res["real_trees_unchanged"] = {"pass": before == after}
    passed = sum(1 for v in res.values() if v["pass"])
    print(json.dumps({"results": res, "passed": passed, "of": len(res)}, ensure_ascii=False, indent=1))
    return 0 if passed == len(res) else 1


if __name__ == "__main__":
    sys.exit(main())
