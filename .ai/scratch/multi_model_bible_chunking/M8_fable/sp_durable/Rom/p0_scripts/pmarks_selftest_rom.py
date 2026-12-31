"""Sandboxed selftest and mutation run of SP/Rom/_build_pmarks_rom.py (owed per playbook v5).

Each case copies the builder, its staged inputs, greek_lib and the RP csvs into its own fresh sandbox
(<tmp>/M8/sp_durable/Rom and <tmp>/M8/greek_substrate), applies one mutation there, and runs the builder there with
python -B. The real SP/Rom tree and the real RP csv directory are fingerprinted before and after; nothing is written
outside the sandboxes, which are removed at the end. A case passes only if the builder refuses with ITS intended
assert message (a crash or another refusal is not a kill); m0 is the GREEN control and must reproduce the installed
outputs byte for byte. Paths are absolute, so this file runs from wherever it is installed.
"""
import hashlib
import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

M8 = Path(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable")
ROM = M8 / "sp_durable" / "Rom"
RPDIR = M8 / "greek_substrate" / "byzantine_rp_PRIMARY"
GLIB = M8 / "greek_substrate" / "tools" / "greek_lib.py"
STAGED = ["_build_pmarks_rom.py", "rom_stage_report.json", "web_greek_verse_check.json", "Rom_web.usfm",
          "Rom_web_clean.txt", "Rom_rp.txt", "Rom_sbl.txt", "verse_inventory.json"]
OUTS = ["pmarks_Rom.json", "web_greek_offset_map.json"]


def sha(b):
    return hashlib.sha256(b).hexdigest()


def tree(d):
    return {p.name: sha(p.read_bytes()) for p in sorted(d.iterdir()) if p.is_file()}


def box(root):
    m8 = root / "M8"
    rom = m8 / "sp_durable" / "Rom"
    rom.mkdir(parents=True)
    for f in STAGED:
        shutil.copyfile(ROM / f, rom / f)
    (m8 / "greek_substrate" / "tools").mkdir(parents=True)
    shutil.copyfile(GLIB, m8 / "greek_substrate" / "tools" / "greek_lib.py")
    shutil.copytree(RPDIR, m8 / "greek_substrate" / "byzantine_rp_PRIMARY")
    return m8, rom


def jedit(p, fn):
    j = json.loads(p.read_text(encoding="utf-8"))
    fn(j)
    p.write_text(json.dumps(j, ensure_ascii=False, indent=1) + "\n", encoding="utf-8", newline="\n")


def vcheck(fn):
    """Mutate web_greek_verse_check.json and reseal its pinned sha, so the case reaches the assert it targets."""
    def g(m8, rom):
        jedit(rom / "web_greek_verse_check.json", fn)
        reseal_out(rom, "web_greek_verse_check.json")
    return g


def reseal_csv(m8, rom):
    b = (m8 / "greek_substrate" / "byzantine_rp_PRIMARY" / "ROM.csv").read_bytes()
    jedit(rom / "rom_stage_report.json", lambda j: j["sources"]["rp_csv"].update(sha256=sha(b)))


def reseal_out(rom, name):
    b = (rom / name).read_bytes()
    jedit(rom / "rom_stage_report.json", lambda j: j["outputs"][name].update(sha256=sha(b)))


def csv_edit(m8, ref_cv, fn):
    p = m8 / "greek_substrate" / "byzantine_rp_PRIMARY" / "ROM.csv"
    raw = p.read_bytes().decode("utf-8")
    lines = raw.split("\n")
    hits = [i for i, ln in enumerate(lines) if ln.startswith(ref_cv + ",")]
    assert len(hits) == 1, (ref_cv, hits)
    lines[hits[0]] = fn(lines[hits[0]])
    p.write_bytes("\n".join(lines).encode("utf-8"))


def mid_pilcrow(line):
    c, v, body = line.split(",", 2)
    q = body.startswith('"')
    words = body.strip('"').split(" ")
    words.insert(3, "\u00b6")
    body = " ".join(words)
    return "%s,%s,%s" % (c, v, '"%s"' % body if q else body)


def m_drop_rp_verse(m8, rom):
    p = rom / "Rom_rp.txt"
    lines = p.read_text(encoding="utf-8").split("\n")
    lines = [ln for ln in lines if not ln.startswith("Rom.14.24\t")]
    p.write_bytes("\n".join(lines).encode("utf-8"))
    reseal_out(rom, "Rom_rp.txt")


CASES = [
    ("m0_baseline", None, None),
    ("m1_staged_drift", lambda m8, rom: (rom / "Rom_sbl.txt").write_bytes((rom / "Rom_sbl.txt").read_bytes() + b"x"),
     "drifted from rom_stage_report.json"),
    ("m2_absent_set", vcheck(lambda j: j["verses_not_in_all_three"].pop(0)),
     "verses not in all three changed"),
    ("m3_doxology_not_sbl_only", vcheck(lambda j: j["verses_not_in_all_three"][0].update(rp=False)),
     "doxology absence is not SBL-only"),
    ("m4_empty_marker_printed", vcheck(lambda j: j["verses_not_in_all_three"][3].update(web=True)),
     "the empty marker verse is printed by a witness"),
    ("m5_divergent_chapters", vcheck(lambda j: j.update(divergent_chapters=[14, 16])),
     "divergent chapters changed"),
    ("m6_flag_dropped", vcheck(lambda j: j.update(crosswalk_flags=[])),
     "crosswalk flags changed"),
    ("m7_report_empty_markers", lambda m8, rom: jedit(rom / "rom_stage_report.json",
                                                     lambda j: j["web"].update(empty_verse_markers=[])),
     "stage report empty markers changed"),
    ("m8_rp_csv_drift", lambda m8, rom: csv_edit(m8, "12,1", lambda ln: ln.replace("\u03b8\u03b5\u03bf\u1fe6", "\u03b8\u03b5\u03bf\u1fe6\u03c2", 1)),
     "RP csv drifted from rom_stage_report.json"),
    ("m9_new_midverse_pilcrow", lambda m8, rom: (csv_edit(m8, "3,21", mid_pilcrow), reseal_csv(m8, rom)),
     "a verse carries more than one pilcrow|RP mid-verse pilcrows changed"),
    ("m10_rp_sbl_refsets", m_drop_rp_verse, "RP/SBL ref sets differ beyond SBL_ABSENT"),
]


def run_case(name, mut, want):
    root = Path(tempfile.mkdtemp(prefix="rom_pmarks_" + name + "_"))
    try:
        m8, rom = box(root)
        if mut:
            mut(m8, rom)
        r = subprocess.run([sys.executable, "-B", str(rom / "_build_pmarks_rom.py")], cwd=str(rom),
                           capture_output=True, text=True, encoding="utf-8", env={"PYTHONUTF8": "1",
                                                                                  "SYSTEMROOT": r"C:\Windows"})
        if want is None:
            same = {o: (rom / o).exists() and (rom / o).read_bytes() == (ROM / o).read_bytes() for o in OUTS}
            return {"rc": r.returncode, "byte_identical": same, "pass": r.returncode == 0 and all(same.values()),
                    "stderr_tail": r.stderr[-300:]}
        tail = r.stderr.strip().splitlines()[-1] if r.stderr.strip() else ""
        ok = r.returncode != 0 and tail.startswith("AssertionError") and any(w in tail for w in want.split("|"))
        return {"rc": r.returncode, "refusal": tail[:200], "pass": ok}
    finally:
        shutil.rmtree(root, ignore_errors=True)


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    before = (tree(ROM), tree(RPDIR))
    res = {n: run_case(n, m, w) for n, m, w in CASES}
    after = (tree(ROM), tree(RPDIR))
    res["real_trees_unchanged"] = {"pass": before == after}
    passed = sum(1 for v in res.values() if v["pass"])
    print(json.dumps({"results": res, "passed": passed, "of": len(res)}, ensure_ascii=False, indent=1))
    return 0 if passed == len(res) else 1


if __name__ == "__main__":
    sys.exit(main())
