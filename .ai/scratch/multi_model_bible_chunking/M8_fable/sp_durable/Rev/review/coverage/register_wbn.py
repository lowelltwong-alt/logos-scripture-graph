"""Register WBN5, WBN6, WBN8, WBN9, WBN10 (whole-book ruling, first job). Keeps .pre_ copies; guarded; read back. register_wbn.py [--write]"""
import hashlib, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent)); import pre_guard
SP = Path(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"); D = SP / "Rev/phase0_lanes"; sha = lambda b: hashlib.sha256(b).hexdigest()
A = '''# 2026-12-21: the whole-book ruling's first job, the step notes the first judges were not shown, one run per part (parts 3 and 5 together).
def _wbn_pins(name, parts):
    pk = json.loads((SP / ("Rev/review/coverage/%s/packets.json" % name)).read_text(encoding="utf-8"))["packets"]
    drop = ("Rev/review/makeup_W4/", "Rev/review/accepted/", "Rev/writer_landed/", "Rev/review/landed/lens_", "Rev/review/extracts/", "Rev/review/apply_part_ruling.py")
    pins = [("Rev/review/coverage/%s/%s" % (name, p["file"]), "READ whole, with your file-reading tool, in the order of work", "reading packet: " + p["covers"]) for p in pk]
    for part in parts:
        pins += [("Rev/review/accepted/%s_rows.jsonl" % part, "COPY to OUT\\\\work and run tools only on the copy", "part %s's accepted rows" % part)]
        pins += [("Rev/review/landed/lens_%s_%s.json" % (l, part), "READ by script where you need its bytes; the packets hold the notes and findings you need", "reviewer %s's deliverable on part %s, installed by receipt" % (l, part)) for l in ("L1", "L1F", "L2", "L2O")]
        pins += [("Rev/review/extracts/%s_word_study.v1.jsonl" % part, "READ only through scripts of yours that print counts and the fields you need, never whole", "part %s's word-study extract" % part)]
    return pins + [p for p in _pbr_pins() if not p[0].startswith(drop)]


for _n, _p in (("WBN5", ("W3", "W5")), ("WBN6", ("W6",)), ("WBN8", ("W8",)), ("WBN9", ("W9",)), ("WBN10", ("W10",))):
    if (SP / ("Rev/review/coverage/%s/packets.json" % _n)).is_file():
        LANES[_n] = {"attempt": "rev_review_%s_a1" % _n.lower(), "work": "reading the reviewers' step notes on candidate reading units (chunk rows) that an earlier judge was not shown",
                     "model": "fable", "model_line": FABLE_BOSS_LINE, "pins": _wbn_pins(_n, _p)}
'''
B = '''# 2026-12-21: the whole-book ruling's first job, one run per part (parts 3 and 5 together).
for _n, _w in (("WBN5", "parts W3 and W5"), ("WBN6", "part W6"), ("WBN8", "part W8"), ("WBN9", "part W9"), ("WBN10", "part W10")):
    if (SP / ("Rev/review/coverage/%s/packets.json" % _n)).is_file():
        LANES[_n] = ("rev_review_%s_a1" % _n.lower(), "review_%s" % _n.lower(), "the Fable BOSS reading the step notes the first judge of %s was not shown, against the accepted rows. Writes in OUT only" % _w)
        PRODUCER[_n] = "this lane (Fable boss, whole-book ruling, first job)"
        CATCHER[_n] = "the orchestrator measures the reading and applies nothing without the validators; a boundary change goes to the coordinator"
        MODEL[_n] = "claude-fable-5-2 (Agent model 'fable')"
'''
for name, old, anchor, new in (("build_launch.py", "bb9cf31de757", 'MESSAGE = """RESEARCH CONTEXT', A), ("append_launch_row.py", "46b74f754a1c", "if set(PRODUCER) != set(LANES) or set(CATCHER) != set(LANES):", B)):
    p = D / name; b = p.read_bytes(); assert sha(b).startswith(old) and b"\r" not in b, name; t = b.decode("utf-8"); assert t.count("\n" + anchor) == 1; n = t.replace("\n" + anchor, "\n" + new + anchor); compile(n, name, "exec")
    keep = D / ("%s.pre_%s" % (name, sha(b)[:12])); print(name, sha(n.encode())[:12])
    if "--write" in sys.argv:
        pre_guard.require_clear(p.relative_to(SP).as_posix()); keep.exists() or keep.write_bytes(b); p.write_bytes(n.encode("utf-8")); assert p.read_bytes() == n.encode("utf-8") and keep.read_bytes() == b; print("   written, old copy", keep.name)
