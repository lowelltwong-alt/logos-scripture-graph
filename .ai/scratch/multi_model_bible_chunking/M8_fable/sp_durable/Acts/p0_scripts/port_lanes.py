"""Port Rom/phase0_lanes/{append_launch_row,append_landing_row,_test_append_launch_row_entries}.py to Acts/phase0_lanes/
by count-asserted replacements, then a residual scan; compiled before writing. Source digests are pinned (full sha256
on the raw bytes, which are LF). The grant is read at run time from the installed launch check's AUTHORITY table, so no
OW number is typed into the recorder. The output files are new; nothing pinned is overwritten (refuses if present).
"""
import hashlib
import re
import sys
from pathlib import Path

SP = Path(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable")
SRC = SP / "Rom" / "phase0_lanes"
OUT = SP / "Acts" / "phase0_lanes"
PIN = {"append_launch_row.py": "bf72d173379f78825fc13d9aab2fb5f204dcda95c5e4b2945dc1449147adef0c",
       "append_landing_row.py": "acfcdfdfe0ea50bb92077ec53fa66f28c44a42ac7f879932ce5e18a32f53e4d5",
       "_test_append_launch_row_entries.py": "8481ae25c0546cf1bd67d2c5cbef7fe537cb14b45b180f83c1bab3fc87d231d4"}
SCR_OLD = 'SCR = r"C:\\Users\\lowel\\AppData\\Local\\Temp\\claude\\s\\765481833964\\scratchpad\\rom_p0"'
SCR_NEW = 'SCR = r"C:\\Users\\lowel\\AppData\\Local\\Temp\\claude\\s\\390119292798\\scratchpad\\acts_p0"'
LANES_NEW = '''LANES = {
    "D": ("acts_p0_device_inventory_a1", "device_inventory",
          "Acts device inventory: port Romans' builder to a self-asserting Acts builder measured on RP and SBLGNT, and "
          "write acts_device_inventory.json (not identity: the nine zones of web_greek_offset_map.json; citation_sweep "
          "device-arm constants; DEVICE_NO_ONSET with its reason). Builds in OUT only; installs nothing"),
    "T2": ("acts_p0_toolport_t2_a1", "toolport_t2",
           "write the base spec for the orchestrator's _adapt_tools_acts.py, classify the Romans tools as "
           "token-portable, portable with a logic change or Greek-bound, port the portable ones to residual 0 "
           "(resolving every identity and last-verse line for Acts' numbering: the interior gaps of chapters 8, 15 "
           "and 24 and the nine offset-map zones), and test them in an OUT mirror. Stages in OUT only; installs nothing"),
    "T1": ("acts_p0_toolport_t1_a1", "toolport_t1",
           "port citation_sweep.py and its test (_test_tools_acts.py, from _test_tools_rom.py) through an extra spec "
           "for the installed adapter, with the device arm bound to acts_device_inventory.json and the offset-map "
           "zones honoured; test in an OUT mirror. Stages in OUT only; installs nothing"),
    "T3": ("acts_p0_toolport_t3_a1", "toolport_t3",
           "port check_marks.py, normalize_greek_in_json.py and run_validator_suite.py through an extra spec for the "
           "installed adapter: three never-conflated mark types (RP pilcrows, ten of them mid-verse; WEB paragraph "
           "starts; SBLGNT sign sites) with SBLGNT's 19:40/19:41 renumbering and its absent 28:29; write "
           "_test_marks_tools_acts.py; test in an OUT mirror. Stages in OUT only; installs nothing"),
    "S": ("acts_strategy_a1", "book_strategy",
          "write book_strategy_Acts.md and strategy_plan_Acts.json in the controlling role (grader_fallback, OW-25): "
          "test the rival macro-structures against the bytes, byte-anchor the parents, tile the writer parts, cover the "
          "prepared scrutiny targets and the device review items, record the lens count (OW-19), and validate with "
          "_validate_strategy_acts.py. Writes in OUT only"),
    "C1": ("acts_strategy_check_c1_a1", "strategy_check_c1",
           "blind strategy check lane 1 of 2 (OW-19), by the bytes: re-measure every fact the candidate strategy states. "
           "Writes in OUT only"),
    "C2": ("acts_strategy_check_c2_a1", "strategy_check_c2",
           "blind strategy check lane 2 of 2 (OW-19), text first: a pre-registered reading of the book, then the "
           "candidate tested against it. Writes in OUT only"),
    "T4": ("acts_p0_toolkit_t4_a1", "toolkit_t4",
           "port gen_toolkit_rom.py and _toolkit_selfcheck.py onto Acts: every TOOLKIT.md figure computed and "
           "asserted from the Acts bytes and artifacts; run both in an OUT mirror and prove the selfcheck fails on "
           "three broken copies. Writes in OUT only; installs nothing"),
    "W0": ("acts_writer_tooling_w0_a1", "writer_tooling_w0",
           "port Romans' writer tooling onto Acts: the part validator with the Acts section-10 arms and its must-fail "
           "harness, the writer brief template and builder, and the writer receipt scripts; prove them in an OUT "
           "mirror. Writes in OUT only; installs nothing"),
    "K1": ("acts_toolkit_review_k1_a1", "toolkit_review_k1",
           "blind toolkit review lane 1 of 2 (OW-19), by the bytes: re-measure every figure, absence and rule "
           "TOOLKIT.md states against the witnesses and Phase 0 artifacts. Writes in OUT only"),
    "K2": ("acts_toolkit_review_k2_a1", "toolkit_review_k2",
           "blind toolkit review lane 2 of 2 (OW-19), by the code: check every tool contract TOOLKIT.md states against "
           "the tools' source, running no pinned file (E-67). Writes in OUT only"),
}
'''
PC_NEW = '''_PORT = "this lane (Acts Phase 0 toolkit port)"
_PORT_CATCH = ("the orchestrator's review and install gates; the two blind toolkit review lanes (OW-19); Fable at the "
               "campaign-end review (OW-28)")
_CHECK = ("the orchestrator's reconciliation of the two blind check lanes, byte-verifying every correction before "
          "applying it; Fable at the campaign-end review (OW-28)")
PRODUCER = {"D": "this lane (Acts device inventory)", "T2": _PORT, "T1": _PORT, "T3": _PORT,
            "S": "this lane (Acts book strategy, controlling role on grader_fallback)",
            "C1": "this lane (Acts strategy check, bytes)",
            "C2": "this lane (Acts strategy check, text first)"}
CATCHER = {"D": "the orchestrator's landing review; the strategy check lane that re-measures every device count the "
                "strategy cites (OW-19); Fable at the campaign-end review (OW-28)",
           "T2": _PORT_CATCH, "T1": _PORT_CATCH, "T3": _PORT_CATCH,
           "S": "the orchestrator's review and _validate_strategy_acts.py; the two blind strategy check lanes (OW-19); "
                "Fable at the campaign-end review (OW-28)", "C1": _CHECK, "C2": _CHECK}
_KCHECK = ("the orchestrator's reconciliation of the two blind toolkit review lanes, byte-verifying every correction "
           "before applying it; Fable at the campaign-end review (OW-28)")
PRODUCER.update({"K1": "this lane (Acts toolkit review, bytes)",
                 "K2": "this lane (Acts toolkit review, code)"})
CATCHER.update({"K1": _KCHECK, "K2": _KCHECK})
PRODUCER.update({"W0": "this lane (Acts writer tooling port)"})
CATCHER.update({"W0": "the orchestrator's landing review (harness and builder re-run on the real tree); the writer lanes' own validator runs and the review rounds; Fable at the campaign-end review (OW-28)"})
PRODUCER.update({"T4": "this lane (Acts toolkit generator and selfcheck port)"})
CATCHER.update({"T4": "the orchestrator's landing review (re-run of the generator and the selfcheck on the real artifacts); the two blind toolkit review lanes K1/K2 (OW-19); Fable at the campaign-end review (OW-28)"})
'''
GRANT_NEW = '''a = ap.parse_args()
# The grant is read from the installed launch check, never typed here (OW-43 a). It is looked up after argument parsing
# so that --help (the entries test) loads before the Acts grant is installed.
from _launch_message_check import AUTHORITY  # noqa: E402
if "Acts" not in AUTHORITY:
    raise SystemExit("REFUSED: the installed launch check grants no authority for Acts")
GRANT = AUTHORITY["Acts"][0]
'''
ORDERS_OLD = ('"orders": "launch message file (E-62): verify the brief sha, read it whole, execute; OW-36 grant; E-13 (NT "\n'
              '                 "preamble); E-19; M8-EFFICIENCY-V1",')
ORDERS_NEW = ('"orders": ("launch message file (E-62): verify the brief sha, read it whole, execute; %s grant; E-13 (NT "\n'
              '                  "preamble); E-19; M8-EFFICIENCY-V1" % GRANT),')
RESID = re.compile(r"\bRom\b|\brom_|_rom\b|Romans|OW-36|765481833964|\bJohn\b|\bjohn")   # word-bounded: "from" is not a hit
written = []


def port(name, R, allow=()):
    raw = (SRC / name).read_bytes()
    assert hashlib.sha256(raw).hexdigest() == PIN[name], (name, "source drifted from its pin")
    assert b"\r" not in raw, (name, "CR in source")
    s = raw.decode("utf-8")
    for old, new, n in R:
        c = s.count(old)
        assert c == n, (name, old[:70], c, n)
        s = s.replace(old, new)
    left = [ln.strip()[:110] for ln in s.splitlines()
            if RESID.search(ln) and not any(a in ln for a in allow)]
    compile(s, name, "exec")
    dst = OUT / name
    assert not dst.exists(), (name, "target exists; this port writes new files only")
    written.append((dst, s, left))


s_launch = (SRC / "append_launch_row.py").read_text(encoding="utf-8")
lanes_old = s_launch[s_launch.index("LANES = {\n"):s_launch.index("# Per-lane producer and catcher.")]
pc_old = s_launch[s_launch.index('_PORT = "this lane'):s_launch.index("if set(PRODUCER) != set(LANES)")]
port("append_launch_row.py", [
    ("Append the launch receipt of one Romans Phase 0 lane to SP/Rom/rom_phase0_attempt_receipts.jsonl.",
     "Append the launch receipt of one Acts Phase 0 lane to SP/Acts/acts_phase0_attempt_receipts.jsonl.", 1),
    ("Ported 2026-12-09 from John/phase0_lanes/append_launch_row.py (itself from 1Cor's); only the book constants, the lane descriptions and the\n"
     "scratch path changed. That file was ported 2026-10-14 from Dan/",
     "Ported 2026-12-09 from Rom/phase0_lanes/append_launch_row.py (bf72d173379f; itself from John's and 1Cor's); only the book\n"
     "constants, the lane table, the scratch path and the grant lookup changed. 1Cor's was ported 2026-10-14 from Dan/", 1),
    ("names OW-36, the owner's grant for this book, in place of Daniel's OW-11 exception.",
     "names the owner's grant for this book as the installed launch check's AUTHORITY table gives it, in place of Daniel's\n"
     "OW-11 exception.", 1),
    ("`_launch_message_check.py --book Rom`", "`_launch_message_check.py --book Acts`", 1),
    ("--lane D|T2|T1|T3|S|C1|C2|K1|K2 ", "--lane D|T2|T1|T3|T4|S|C1|C2|K1|K2|W0 ", 1),
    ('REC = SP / "Rom" / "rom_phase0_attempt_receipts.jsonl"', 'REC = SP / "Acts" / "acts_phase0_attempt_receipts.jsonl"', 1),
    (SCR_OLD, SCR_NEW, 1),
    (lanes_old, LANES_NEW + "", 1),
    (pc_old, PC_NEW, 1),
    ("a = ap.parse_args()\n", GRANT_NEW, 1),
    ('"--book", "Rom", "--message"', '"--book", "Acts", "--message"', 1),
    ('"--book", "Rom", "--target", "Rom/" + REC.name', '"--book", "Acts", "--target", "Acts/" + REC.name', 1),
    ('"book": "Rom",', '"book": "Acts",', 1),
    (ORDERS_OLD, ORDERS_NEW, 1),
    ('"brief": "sp_durable/Rom/phase0_lanes/"', '"brief": "sp_durable/Acts/phase0_lanes/"', 1),
], allow=("from Rom/phase0_lanes", "1Cor's was ported", "Romans' builder", "classify the Romans tools",
          "_test_tools_rom.py", "gen_toolkit_rom.py", "Romans' writer tooling", "constants, the lane table"))
port("append_landing_row.py", [
    ("Append the landing receipt of one Romans Phase 0 execution to SP/Rom/rom_phase0_attempt_receipts.jsonl.",
     "Append the landing receipt of one Acts Phase 0 execution to SP/Acts/acts_phase0_attempt_receipts.jsonl.", 1),
    ('record_kind "completion", book "Rom", an', 'record_kind "completion", book "Acts", an', 1),
    ("Ported 2026-12-09 from John/phase0_lanes/append_landing_row.py (itself from 1Cor's and Daniel's); only the",
     "Ported 2026-12-09 from Rom/phase0_lanes/append_landing_row.py (acfcdfdfe0ea; itself from John's, 1Cor's and\nDaniel's); only the", 1),
    ('REC = SP / "Rom" / "rom_phase0_attempt_receipts.jsonl"', 'REC = SP / "Acts" / "acts_phase0_attempt_receipts.jsonl"', 1),
    ('need = {"schema": "m8_attempt_receipt.v1", "record_kind": "completion", "book": "Rom"}',
     'need = {"schema": "m8_attempt_receipt.v1", "record_kind": "completion", "book": "Acts"}', 1),
    ('"--book", "Rom", "--target",', '"--book", "Acts", "--target",', 1),
    ('"Rom/" + REC.name', '"Acts/" + REC.name', 1),
], allow=("from Rom/phase0_lanes", "itself from John's"))
port("_test_append_launch_row_entries.py", [
    ("Ported 2026-12-09 from John/phase0_lanes/; only the producer anchor's book name changed.",
     "Ported 2026-12-09 from Rom/phase0_lanes/ (8481ae25c054); only the producer anchor's book name changed.", 1),
    ("""'"C2": "this lane (Romans strategy check, text first)"}'""", """'"C2": "this lane (Acts strategy check, text first)"}'""", 1),
], allow=("from Rom/phase0_lanes",))
bad = [(d.name, left) for d, _, left in written if left]
if bad:
    sys.exit("RESIDUAL book tokens: %r" % bad)
OUT.mkdir(exist_ok=True)
for d, s, _ in written:
    d.write_bytes(s.encode("utf-8"))
    print(d.name, hashlib.sha256(d.read_bytes()).hexdigest())
