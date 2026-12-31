"""Verify every pinned input digest of BRIEF_A2_e2 (exact paths, no listing)."""
import hashlib, sys, json
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
M8 = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable"
PINS = [
    (SP + r"\Acts\strategy_candidate\book_strategy_Acts.a1.md", "c7cbbd7c96a77aeeab2ae4edb6883b9bbfd8cec031396bf7d281c3856d234c93"),
    (SP + r"\Acts\strategy_candidate\strategy_plan_Acts.a1.json", "23e7dd08127025771ea26dbf6173b1b344fd386ad9ac426534fa57dc6dcc7b0e"),
    (SP + r"\Acts\strategy_candidate\checks\strategy_check_c1.json", "c261f715cebe4339b98ff12cd8025b89f52bab236dd8116fdb0dac23fa9c2214"),
    (SP + r"\Acts\strategy_candidate\checks\strategy_check_c2.json", "f4d9eeab0cfd953720417c4575e461f42ba0bc764d3d5f1043d510644aee2ed2"),
    (SP + r"\Acts\strategy_candidate\checks\c2_independent_reading.json", "8b121395465e848dcd94f66659b56755854e2cbba03176a7ba7caab074f308eb"),
    (SP + r"\Acts\_validate_strategy_acts.py", "874f3ee8b7104c7978ed8ecbf61a77b23413219565cb120e115abcf2749c9c5d"),
    (SP + r"\Acts\acts_device_inventory.json", "ec3f0a6bc749edc2e74d19c2e2e1c66a56080587050d7cc586735ebe240cd852"),
    (SP + r"\Rom\strategy_candidate\a2_scripts\make_a2_rom.py", "8c7c9da4e28edf5fa6e5c704a205ff30f7faae4106e40b11383afdce25903d75"),
    (SP + r"\Acts\Acts_rp.txt", "ec19d4afc3a3d5b0005afb97d8c3e0d36d25f12f4efa80d5034d5a33a50dbd82"),
    (SP + r"\Acts\Acts_sbl.txt", "8460ad4a9c9a79e5b68f5fad3b4a3eb961f5fc69fcc4c64f13b2d68911433528"),
    (SP + r"\Acts\Acts_web_clean.txt", "d7414d13711c5e00a98641491a0802c68c494c6108952864ec226ff8f436da3d"),
    (SP + r"\Acts\pmarks_Acts.json", "17a662367910d67169866f4c7fcacb11a8341e1a37f2f8f1cf04ebf3e28952d3"),
    (SP + r"\Acts\web_greek_offset_map.json", "cc2607465e9e523955efee13fa553971f10de4243b906ed52fe32199dbfb7d57"),
    (SP + r"\Acts\verse_inventory.json", "5c62c3a6e173893ffd80f24971c292e857f20bbbb89a6945887aecac976d3440"),
    (SP + r"\Acts\web_greek_verse_check.json", "60936de05e7c3aa46191f787044208ee547a873dda78770746eb0e239453cc2a"),
    (SP + r"\Acts\tools\acts_lib.py", "d0c992866785af40e750ee6c5179f91dd8ab7cc5842f995be326b2a0b9a0525c"),
    (M8 + r"\greek_substrate\tools\greek_lib.py", "a0bab9868a824784af2c521ff584bb5079738ed16e5cb72b4f300614b0911dfd"),
    (SP + r"\Acts\acts_start_readiness.v1.json", "53e07d34e0287001af8ac81c4c942fc7c28b4497ef1a14608e8434ef406dda41"),
    (SP + r"\campaign\hardness_batch_02.json", "7d3220fea2c92e6ed1eb533bcc7fb365c2b1276e8ef22ace607d61544995c133"),
    (SP + r"\campaign\grader_models.v1.json", "cf88544383c707c6e2d87c75829740d696ede0e537403284da0ee84cc239526d"),
    (SP + r"\campaign\REVIEWER_CONTINUATION_CONTRACT.v1.md", "4577a87363a9dc378bf07d0055b85eac70a3139f9cec97f7bfb22cbdb9ab9d66"),
    (M8 + r"\ERROR_PATTERN_LEDGER.v1.md", "0dce5c9798725f9200255667edc4e396664d3aa3fbce7eab573a82f6070ffdc4"),
]
bad = 0
for p, want in PINS:
    got = hashlib.sha256(open(p, "rb").read()).hexdigest()
    ok = got == want
    bad += (not ok)
    print(("OK  " if ok else "BAD ") + p.split("\\")[-1] + ("" if ok else " got " + got))
# line counts of the a1 md and the CR count (LF check), measured with Python
md = open(PINS[0][0], "rb").read()
print("a1_md_lines", md.count(b"\n"), "CR", md.count(b"\r"), "bytes", len(md))
pl = open(PINS[1][0], "rb").read()
print("a1_plan_bytes", len(pl), "lines", pl.count(b"\n"), "CR", pl.count(b"\r"))
for i in (2, 3, 4):
    b = open(PINS[i][0], "rb").read()
    print(PINS[i][0].split("\\")[-1], "bytes", len(b), "lines", b.count(b"\n"))
print("BAD_COUNT", bad)
sys.exit(1 if bad else 0)
