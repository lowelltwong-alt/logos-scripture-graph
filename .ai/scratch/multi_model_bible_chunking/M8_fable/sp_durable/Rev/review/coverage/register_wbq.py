"""Register WBQ1 and WBQ2 (whole-book ruling, second job: the open questions). Keeps .pre_ copies; guarded; read back. register_wbq.py [--write]"""
import hashlib, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent)); import pre_guard
SP = Path(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"); D = SP / "Rev/phase0_lanes"; sha = lambda b: hashlib.sha256(b).hexdigest()
A = '''# 2026-12-21: the whole-book ruling's second job, the open questions, in two runs so that each fits one run's context.
def _wbq_pins(name, parts):
    d = json.loads((SP / ("Rev/review/coverage/%s/packets.json" % name)).read_text(encoding="utf-8")); ch = d["changed_parts"]
    drop = ("Rev/review/makeup_W4/", "Rev/review/accepted/", "Rev/writer_landed/", "Rev/review/landed/lens_", "Rev/review/extracts/", "Rev/review/apply_part_ruling.py")
    pins = [("Rev/review/coverage/%s/%s" % (name, p["file"]), "READ whole, with your file-reading tool, in the order of work", "reading packet: " + p["covers"]) for p in d["packets"]]
    pins += [("Rev/review/coverage/%s/draft_W%d_rows.jsonl" % (name, k) if k in ch else "Rev/review/accepted/W%d_rows.jsonl" % k, "COPY to OUT\\\\work and run tools only on the copy", "part W%d of the draft book%s" % (k, ", with its late corrections" if k in ch else "")) for k in range(1, 11)]
    pins += [("Rev/review/extracts/%s_word_study.v1.jsonl" % p, "READ only through scripts of yours that print counts and the fields you need, never whole", "part %s's word-study extract" % p) for p in parts]
    return pins + [p for p in _pbr_pins() if not p[0].startswith(drop)]


for _n, _p in (("WBQ1", ("W3", "W6", "W7")), ("WBQ2", ("W4", "W6", "W8"))):
    if (SP / ("Rev/review/coverage/%s/packets.json" % _n)).is_file():
        LANES[_n] = {"attempt": "rev_review_%s_a1" % _n.lower(), "work": "ruling on open questions about proposed reading units (chunk rows) that one part of the book could not answer alone",
                     "model": "fable", "model_line": FABLE_BOSS_LINE, "pins": _wbq_pins(_n, _p)}
'''
B = '''# 2026-12-21: the whole-book ruling's second job, the open questions, in two runs.
for _n, _w in (("WBQ1", "Q1 to Q4"), ("WBQ2", "Q5 to Q10")):
    if (SP / ("Rev/review/coverage/%s/packets.json" % _n)).is_file():
        LANES[_n] = ("rev_review_%s_a1" % _n.lower(), "review_%s" % _n.lower(), "the Fable BOSS ruling on the open questions %s of the whole book. Writes in OUT only" % _w)
        PRODUCER[_n] = "this lane (Fable boss, whole-book ruling, second job)"
        CATCHER[_n] = "the orchestrator measures the reading and applies nothing without the validators; a boundary change goes to the coordinator"
        MODEL[_n] = "claude-fable-5-2 (Agent model 'fable')"
'''
for name, old, anchor, new in (("build_launch.py", "ba27b30987ab", 'MESSAGE = """RESEARCH CONTEXT', A), ("append_launch_row.py", "bc0a1b47e8b2", "if set(PRODUCER) != set(LANES) or set(CATCHER) != set(LANES):", B)):
    p = D / name; b = p.read_bytes(); assert sha(b).startswith(old) and b"\r" not in b, name; t = b.decode("utf-8"); assert t.count("\n" + anchor) == 1; n = t.replace("\n" + anchor, "\n" + new + anchor); compile(n, name, "exec")
    keep = D / ("%s.pre_%s" % (name, sha(b)[:12])); print(name, sha(n.encode())[:12])
    if "--write" in sys.argv:
        pre_guard.require_clear(p.relative_to(SP).as_posix()); keep.exists() or keep.write_bytes(b); p.write_bytes(n.encode("utf-8")); assert p.read_bytes() == n.encode("utf-8") and keep.read_bytes() == b; print("   written, old copy", keep.name)
