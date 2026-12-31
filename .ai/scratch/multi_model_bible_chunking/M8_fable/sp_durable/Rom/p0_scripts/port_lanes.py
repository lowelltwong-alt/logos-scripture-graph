"""Port John/phase0_lanes/{append_launch_row,append_landing_row,_test_append_launch_row_entries}.py to rom_p0/lanes/
by count-asserted replacements, then a residual scan; compiled before writing. Installs nothing."""
import hashlib
from pathlib import Path

SRC = Path(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\John\phase0_lanes")
OUT = Path(__file__).resolve().parent / "lanes"
SCR_OLD = ('SCR = (r"C:\\Users\\lowel\\AppData\\Local\\Temp\\claude\\C--Users-lowel-OneDrive-Desktop-Git-Projects-03-World-View"\n'
           '       r"\\26cf239a-a933-471d-b666-1c084000cf2e\\scratchpad\\john_p0")')
SCR_NEW = 'SCR = r"C:\\Users\\lowel\\AppData\\Local\\Temp\\claude\\s\\765481833964\\scratchpad\\rom_p0"'
LANES_NEW = '''LANES = {
    "D": ("rom_p0_device_inventory_a1", "device_inventory",
          "Romans device inventory: port John's builder to a self-asserting Romans builder measured on RP and "
          "SBLGNT, and write rom_device_inventory.json (zero ref offset but not identity: 14:24-26 absent in SBLGNT, "
          "the empty WEB marker 16:25; citation_sweep device-arm constants; DEVICE_NO_ONSET with its reason). Builds in "
          "OUT only; installs nothing"),
    "T2": ("rom_p0_toolport_t2_a1", "toolport_t2",
           "write the base spec for the orchestrator's _adapt_tools_rom.py, classify fourteen John tools as "
           "token-portable, portable with a logic change or Greek-bound, port the portable ones to residual 0 "
           "(resolving every identity line for Romans' non-identity numbering), and test them in an OUT mirror. Stages "
           "in OUT only; installs nothing"),
    "T1": ("rom_p0_toolport_t1_a1", "toolport_t1",
           "port citation_sweep.py and its test (_test_tools_rom.py, from _test_tools_john.py) through an extra spec "
           "for the installed adapter, with the device arm bound to rom_device_inventory.json and the 14:24-26 and "
           "16:25 zones honoured; test in an OUT mirror. Stages in OUT only; installs nothing"),
    "T3": ("rom_p0_toolport_t3_a1", "toolport_t3",
           "port check_marks.py, normalize_greek_in_json.py and run_validator_suite.py through an extra spec for the "
           "installed adapter: three never-conflated mark types (RP pilcrows, WEB paragraph starts, SBLGNT sign sites) "
           "with 14:24-26 absent from SBLGNT; write _test_marks_tools_rom.py; test in an OUT mirror. Stages in OUT only; "
           "installs nothing"),
    "S": ("rom_strategy_a1", "book_strategy",
          "write book_strategy_Rom.md and strategy_plan_Rom.json in the controlling role (grader_fallback, OW-25): "
          "test the rival macro-structures against the bytes, byte-anchor the parents, tile the writer parts, cover the "
          "prepared scrutiny targets and the device review items, record the lens count (OW-19), and validate with "
          "_validate_strategy_rom.py. Writes in OUT only"),
    "C1": ("rom_strategy_check_c1_a1", "strategy_check_c1",
           "blind strategy check lane 1 of 2 (OW-19), by the bytes: re-measure every fact the candidate strategy states. "
           "Writes in OUT only"),
    "C2": ("rom_strategy_check_c2_a1", "strategy_check_c2",
           "blind strategy check lane 2 of 2 (OW-19), text first: a pre-registered reading of the book, then the "
           "candidate tested against it. Writes in OUT only"),
    "K1": ("rom_toolkit_review_k1_a1", "toolkit_review_k1",
           "blind toolkit review lane 1 of 2 (OW-19), by the bytes: re-measure every figure, absence and rule "
           "TOOLKIT.md states against the witnesses and Phase 0 artifacts. Writes in OUT only"),
    "K2": ("rom_toolkit_review_k2_a1", "toolkit_review_k2",
           "blind toolkit review lane 2 of 2 (OW-19), by the code: check every tool contract TOOLKIT.md states against "
           "the tools' source, running no pinned file (E-67). Writes in OUT only"),
}
'''


def port(name, R, header_old, header_new):
    s = (SRC / name).read_text(encoding="utf-8")
    R = [(header_old, header_new, 1)] + R
    for old, new, n in R:
        c = s.count(old)
        assert c == n, (name, old[:70], c, n)
        s = s.replace(old, new)
    left = [ln.strip()[:120] for ln in s.splitlines() if "John" in ln or "john" in ln or "JOHN" in ln]
    compile(s, name, "exec")
    OUT.mkdir(exist_ok=True)
    (OUT / name).write_bytes(s.encode("utf-8"))
    print(name, hashlib.sha256(s.encode("utf-8")).hexdigest()[:12], "residual John lines:", left)


s_launch = (SRC / "append_launch_row.py").read_text(encoding="utf-8")
lanes_old = s_launch[s_launch.index("LANES = {\n"):s_launch.index("# Per-lane producer and catcher.")]
port("append_launch_row.py", [
    (SCR_OLD, SCR_NEW, 1),
    (lanes_old, LANES_NEW, 1),
    ('REC = SP / "John" / "john_phase0_attempt_receipts.jsonl"', 'REC = SP / "Rom" / "rom_phase0_attempt_receipts.jsonl"', 1),
    ("`_launch_message_check.py --book John`", "`_launch_message_check.py --book Rom`", 1),
    ('_PORT = "this lane (John Phase 0 toolkit port)"', '_PORT = "this lane (Romans Phase 0 toolkit port)"', 1),
    ('"D": "this lane (John device inventory)"', '"D": "this lane (Romans device inventory)"', 1),
    ('"S": "this lane (John book strategy, controlling role on grader_fallback)"', '"S": "this lane (Romans book strategy, controlling role on grader_fallback)"', 1),
    ('"C1": "this lane (John strategy check, bytes)"', '"C1": "this lane (Romans strategy check, bytes)"', 1),
    ('"C2": "this lane (John strategy check, text first)"', '"C2": "this lane (Romans strategy check, text first)"', 1),
    ("_validate_strategy_john.py; the two blind", "_validate_strategy_rom.py; the two blind", 1),
    ('"K1": "this lane (John toolkit review, bytes)"', '"K1": "this lane (Romans toolkit review, bytes)"', 1),
    ('"K2": "this lane (John toolkit review, code)"', '"K2": "this lane (Romans toolkit review, code)"', 1),
    ('"--book", "John", "--message"', '"--book", "Rom", "--message"', 1),
    ('"--book", "John", "--target", "John/" + REC.name', '"--book", "Rom", "--target", "Rom/" + REC.name', 1),
    ('"book": "John",', '"book": "Rom",', 1),
    ('"brief": "sp_durable/John/phase0_lanes/"', '"brief": "sp_durable/Rom/phase0_lanes/"', 1),
], '"""Append the launch receipt of one John Phase 0 lane to SP/John/john_phase0_attempt_receipts.jsonl.\n\nPorted 2026-11-04 from 1Cor/phase0_lanes/append_launch_row.py;',
   '"""Append the launch receipt of one Romans Phase 0 lane to SP/Rom/rom_phase0_attempt_receipts.jsonl.\n\nPorted 2026-12-09 from John/phase0_lanes/append_launch_row.py (itself from 1Cor\'s);')
port("append_landing_row.py", [
    ('REC = SP / "John" / "john_phase0_attempt_receipts.jsonl"', 'REC = SP / "Rom" / "rom_phase0_attempt_receipts.jsonl"', 1),
    ('record_kind "completion", book "John", an', 'record_kind "completion", book "Rom", an', 1),
    ('need = {"schema": "m8_attempt_receipt.v1", "record_kind": "completion", "book": "John"}',
     'need = {"schema": "m8_attempt_receipt.v1", "record_kind": "completion", "book": "Rom"}', 1),
    ('"--book", "John", "--target",\n                               "John/" + REC.name',
     '"--book", "Rom", "--target",\n                               "Rom/" + REC.name', 1),
    ("Ported 2026-11-04 from 1Cor/phase0_lanes/append_landing_row.py (itself ported 2026-10-14 from Daniel's); only the",
     "Ported 2026-12-09 from John/phase0_lanes/append_landing_row.py (itself from 1Cor's and Daniel's); only the", 1),
], '"""Append the landing receipt of one John Phase 0 execution to SP/John/john_phase0_attempt_receipts.jsonl.',
   '"""Append the landing receipt of one Romans Phase 0 execution to SP/Rom/rom_phase0_attempt_receipts.jsonl.')
port("_test_append_launch_row_entries.py", [
    ("""'"C2": "this lane (John strategy check, text first)"}'""", """'"C2": "this lane (Romans strategy check, text first)"}'""", 1),
], "Writes nothing in SP. Ported 2026-11-04 from 1Cor/phase0_lanes/; only the producer anchor's book name changed.",
   "Writes nothing in SP. Ported 2026-12-09 from John/phase0_lanes/; only the producer anchor's book name changed.")
