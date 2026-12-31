"""Register PBRW4B and PBRW2 beside PBRW4 (the split make-up ruling). Keeps .pre_ copies; guarded; read back."""
import hashlib, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent)); import pre_guard
SP = Path(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"); D = SP / "Rev/phase0_lanes"; sha = lambda b: hashlib.sha256(b).hexdigest()
A = '''# 2026-12-21: the make-up ruling split in three, because its packets are larger than one run's context.
def _pbr_split(folder, part):
    pk = json.loads((SP / ("Rev/review/%s/packets.json" % folder)).read_text(encoding="utf-8"))["packets"]
    drop = ("Rev/review/makeup_W4/", "Rev/review/accepted/", "Rev/writer_landed/", "Rev/review/landed/lens_", "Rev/review/extracts/", "Rev/review/apply_part_ruling.py")
    pins = [("Rev/review/%s/%s" % (folder, p["file"]), "READ whole, with your file-reading tool, in the order of work", "reading packet: " + p["covers"]) for p in pk]
    pins += [("Rev/writer_landed/%s/%s_rows.jsonl" % (part, part), "COPY to OUT\\\\work and run tools only on the copy", "part %s's landed rows" % part)]
    pins += [("Rev/review/landed/lens_%s_%s.json" % (l, part), "READ by script where you need its bytes, and only after the passage's first step; the packets hold its text on your rows",
              "lens %s's deliverable on part %s, installed by receipt" % (l, part)) for l in ("L1", "L1F", "L2", "L2O")]
    pins += [("Rev/review/extracts/%s_word_study.v1.jsonl" % part, "READ only through scripts of yours that print counts and the fields you need, never whole", "part %s's word-study extract" % part)]
    if part == "W4":
        pins += [("Rev/review/apply_part_ruling.py", "RUN only as `--part W4 --ruling <your draft> --digest-only` (it writes nothing and prints the corrected rows' sha256)", "the ruling applier")]
    return pins + [p for p in _pbr_pins() if not p[0].startswith(drop)]


for _n, _a, _f, _p in (("PBRW4B", "rev_review_pbr_w4b_a1", "makeup_W4B", "W4"), ("PBRW2", "rev_review_pbr_w2_a1", "makeup_W2", "W2")):
    if (SP / ("Rev/review/%s/packets.json" % _f)).is_file():
        LANES[_n] = {"attempt": _a, "work": "ruling afresh on four blind checks of some of the candidate reading units (chunk rows) of one part",
                     "model": "fable", "model_line": FABLE_BOSS_LINE, "pins": _pbr_split(_f, _p)}
'''
B = '''# 2026-12-21: the make-up ruling split in three (its packets are larger than one run's context).
for _n, _a, _l, _f, _w in (("PBRW4B", "rev_review_pbr_w4b_a1", "review_pbr_w4b", "makeup_W4B", "part W4 from 7:1 to 8:5"), ("PBRW2", "rev_review_pbr_w2_a1", "review_pbr_w2", "makeup_W2", "W2-003, W2-006 and W2-007")):
    if (SP / ("Rev/review/%s/packets.json" % _f)).is_file():
        LANES[_n] = (_a, _l, "the fresh Fable BOSS ruling on %s. Writes in OUT only" % _w)
        PRODUCER[_n] = "this lane (Fable boss, make-up ruling)"
        CATCHER[_n] = "the same boss compares it with the first ruling in step two; the orchestrator measures the reading and applies nothing without the validators"
        MODEL[_n] = "claude-fable-5-2 (Agent model 'fable')"
'''
for name, old, anchor, new in (("build_launch.py", "89ab2853083b", 'MESSAGE = """RESEARCH CONTEXT', A), ("append_launch_row.py", "875d2c52db61", "if set(PRODUCER) != set(LANES) or set(CATCHER) != set(LANES):", B)):
    p = D / name; b = p.read_bytes(); assert sha(b).startswith(old) and b"\r" not in b, name; t = b.decode("utf-8"); assert t.count("\n" + anchor) == 1; n = t.replace("\n" + anchor, "\n" + new + anchor); compile(n, name, "exec")
    keep = D / ("%s.pre_%s" % (name, sha(b)[:12])); print(name, sha(n.encode())[:12])
    if "--write" in sys.argv:
        pre_guard.require_clear(p.relative_to(SP).as_posix()); keep.exists() or keep.write_bytes(b); p.write_bytes(n.encode("utf-8")); assert p.read_bytes() == n.encode("utf-8") and keep.read_bytes() == b; print("   written, old copy", keep.name)
