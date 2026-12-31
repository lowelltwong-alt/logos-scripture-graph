"""Register lane PBRW4 (the make-up boss ruling) in Rev/phase0_lanes/build_launch.py and append_launch_row.py. Keeps .pre_ copies; guarded; read back."""
import hashlib, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent)); import pre_guard
SP = Path(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"); D = SP / "Rev/phase0_lanes"; sha = lambda b: hashlib.sha256(b).hexdigest()
A = '''# 2026-12-21 PBRW4 (Fable boss): the make-up ruling on part W4 whole and three W2 rows; the first rulings were made on a partial read (R48).
def _pbr_pins():
    pk = json.loads((SP / "Rev/review/makeup_W4/packets.json").read_text(encoding="utf-8"))["packets"]
    pins = [("Rev/review/makeup_W4/" + p["file"], "READ whole, with your file-reading tool", "reading packet: " + p["covers"]) for p in pk]
    pins += [("Rev/writer_landed/%s/%s_rows.jsonl" % (p, p), "COPY to OUT\\\\work and run tools only on the copy", w) for p, w in (
        ("W4", "THE ROWS UNDER REVIEW: part W4's landed rows"), ("W2", "part W2's landed rows, of which W2-003, W2-006 and W2-007 are under review"))]
    pins += [("Rev/review/accepted/W5_rows.jsonl", "READ only its lines 1 and 2, carried below; give them no finding", "the accepted rows of part W5, for the 8:5/8:6 seam")]
    pins += [("Rev/review/landed/lens_%s_%s.json" % (l, p), "READ by script where you need its bytes; the packets hold its text (all of it for W4, the three rows' share for W2)",
              "lens %s's deliverable on part %s, installed by receipt" % (l, p)) for p in ("W4", "W2") for l in ("L1", "L1F", "L2", "L2O")]
    pins += [("Rev/review/apply_part_ruling.py", "RUN only as `--part W4 --ruling <your draft> --digest-only` (it writes nothing and prints the corrected rows' sha256)", "the ruling applier")]
    pins += [("Rev/review/extracts/%s_word_study.v1.jsonl" % p, "READ only through scripts of yours that print counts and the fields you need, never whole",
              "part %s's word-study extract" % p) for p in ("W4", "W2")]
    by = "READ by script only; every byte test runs against this file"
    return pins + [
        ("Rev/book_strategy_Rev.md", "READ \\u00a78, \\u00a710 and \\u00a711 in full (copied below) and the rest where you check a fact. BINDING", "the reconciled book strategy"),
        ("Rev/strategy_plan_Rev.json", "READ, through scripts of yours", "the machine strategy plan: parts, parents and scrutiny targets"),
        ("Rev/tools/TOOLKIT.md", "READ the sections you need; where it and a tool's code differ, the code is the contract", "the book facts, the hazards and the tools' contracts"),
        ("Rev/Rev_rp.txt", by, "the primary Greek witness, Robinson-Pierpont, one verse per line"),
        ("Rev/Rev_sbl.txt", by, "the secondary Greek witness, SBLGNT, signs kept; it is quoted only to disclose"),
        ("Rev/Rev_web_clean.txt", by, "the WEB text"),
        ("Rev/pmarks_Rev.json", "READ by script", "the mark evidence: RP pilcrows, WEB paragraph starts, SBLGNT sign sites and the RP/SBLGNT difference verses"),
        ("Rev/web_greek_offset_map.json", "READ", "the WEB/Greek crosswalk and its two zones"), ("Rev/verse_inventory.json", "READ", "the per-chapter WEB verse counts"),
        ("Rev/rev_device_inventory.json", "READ by script", "the device spine, its formula keys and the two attribution lines"),
        ("Rev/rev_web_departures.v1.json", "READ by script", "the places where the WEB departs from the Greek in person, number or speaker"),
        ("Rev/tools/rev_lib.py", "IMPORT from your own scripts, running python -B; never run its selftest", "the Revelation library"),
        ("../greek_substrate/tools/greek_lib.py", "READ in ranges; rev_lib loads it at import time; never call its load_* functions", "the Greek substrate library"),
        ("campaign/REVIEWER_CONTINUATION_CONTRACT.v1.md", "READ whole", "the continuation contract the efficiency block names"),
        ("Rev/tools/run_validator_suite.py", "RUN only on a private copy of rows in your OUT\\\\work", "the validator suite"),
        ("Rev/tools/check_tiling.py", "RUN on a private copy with `--range`", "the tiling check"), ("Rev/tools/citation_sweep.py", "RUN on a private copy", "the citation sweep"),
        ("Rev/tools/check_marks.py", "RUN on a private copy", "the mark checker"), ("Rev/tools/sweep.py", "RUN for byte, accent-stripped and skeleton searches", "the witness search tool"),
        ("Rev/writer_lanes/_validate_writer_part_rev.py", "RUN on a private copy holding only one part's rows, with `--part`", "the writer-part validator"),
        ("Rev/phase0_landed/T1B/t1_ruling_t1b.json", "READ, through scripts of yours, the key `writer_brief_rules` only", "the T1B ruling: rules binding on every row"),
        ("Rev/phase0_landed/T3B/t3_ruling_t3b.json", "READ, through scripts of yours, the key `writer_brief_bindings` only", "the T3B ruling: bindings on every row"),
        ("Rev/phase0_landed/FXB/fx_ruling_fxb.json", "READ, through scripts of yours, the key `writer_brief_bindings` only", "the FXB ruling: bindings on every row")]


if (SP / "Rev/review/makeup_W4/packets.json").is_file():
    LANES["PBRW4"] = {"attempt": "rev_review_pbr_w4_a1", "work": "ruling afresh on four blind checks of candidate reading units (chunk rows) of one part, and of three rows of another",
                      "model": "fable", "model_line": FABLE_BOSS_LINE, "pins": _pbr_pins()}
'''
B = '''# 2026-12-21 PBRW4: the make-up boss ruling on part W4 whole and three W2 rows (R48: the first was made on a partial read).
if (SP / "Rev/review/makeup_W4/packets.json").is_file():
    LANES["PBRW4"] = ("rev_review_pbr_w4_a1", "review_pbr_w4", "the fresh Fable BOSS ruling on part W4 and on W2-003, W2-006 and W2-007. Writes in OUT only")
    PRODUCER["PBRW4"] = "this lane (Fable boss, make-up ruling)"
    CATCHER["PBRW4"] = "the same boss compares it with the first rulings in step two; the orchestrator measures the reading and applies nothing without the validators"
    MODEL["PBRW4"] = "claude-fable-5-2 (Agent model 'fable')"
'''
for name, old, anchor, new in (("build_launch.py", "01dca7a8e3c0", 'MESSAGE = """RESEARCH CONTEXT', A), ("append_launch_row.py", "3886df7b3c28", "if set(PRODUCER) != set(LANES) or set(CATCHER) != set(LANES):", B)):
    p = D / name; b = p.read_bytes(); assert sha(b).startswith(old) and b"\r" not in b, name; t = b.decode("utf-8"); assert t.count("\n" + anchor) == 1; n = t.replace("\n" + anchor, "\n" + new + anchor); compile(n, name, "exec")
    keep = D / ("%s.pre_%s" % (name, sha(b)[:12])); print(name, len(b), "->", len(n.encode()), sha(n.encode())[:12])
    if "--write" in sys.argv:
        pre_guard.require_clear(p.relative_to(SP).as_posix()); keep.exists() or keep.write_bytes(b); p.write_bytes(n.encode("utf-8")); assert p.read_bytes() == n.encode("utf-8") and keep.read_bytes() == b; print("   written, old copy", keep.name)
