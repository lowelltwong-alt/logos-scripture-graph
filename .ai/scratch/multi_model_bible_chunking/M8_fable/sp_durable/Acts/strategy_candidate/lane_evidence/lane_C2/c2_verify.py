"""Lane C2: verify pinned digests (raw bytes; LF-normalised shown only on mismatch). Writes nothing but its own log."""
import hashlib, json, sys
OUT = r"C:\Users\lowel\AppData\Local\Temp\claude\s\390119292798\scratchpad\acts_p0\lane_C2"
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
M8 = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable"
PINS = [
 (SP + r"\Acts\Acts_rp.txt", "ec19d4afc3a3d5b0005afb97d8c3e0d36d25f12f4efa80d5034d5a33a50dbd82"),
 (SP + r"\Acts\Acts_sbl.txt", "8460ad4a9c9a79e5b68f5fad3b4a3eb961f5fc69fcc4c64f13b2d68911433528"),
 (SP + r"\Acts\Acts_web_clean.txt", "d7414d13711c5e00a98641491a0802c68c494c6108952864ec226ff8f436da3d"),
 (SP + r"\Acts\pmarks_Acts.json", "17a662367910d67169866f4c7fcacb11a8341e1a37f2f8f1cf04ebf3e28952d3"),
 (SP + r"\Acts\web_greek_offset_map.json", "cc2607465e9e523955efee13fa553971f10de4243b906ed52fe32199dbfb7d57"),
 (SP + r"\Acts\verse_inventory.json", "5c62c3a6e173893ffd80f24971c292e857f20bbbb89a6945887aecac976d3440"),
 (SP + r"\Acts\web_greek_verse_check.json", "60936de05e7c3aa46191f787044208ee547a873dda78770746eb0e239453cc2a"),
 (SP + r"\Acts\tools\acts_lib.py", "d0c992866785af40e750ee6c5179f91dd8ab7cc5842f995be326b2a0b9a0525c"),
 (M8 + r"\greek_substrate\tools\greek_lib.py", "a0bab9868a824784af2c521ff584bb5079738ed16e5cb72b4f300614b0911dfd"),
 (SP + r"\Acts\strategy_candidate\book_strategy_Acts.a1.md", "c7cbbd7c96a77aeeab2ae4edb6883b9bbfd8cec031396bf7d281c3856d234c93"),
 (SP + r"\Acts\strategy_candidate\strategy_plan_Acts.a1.json", "23e7dd08127025771ea26dbf6173b1b344fd386ad9ac426534fa57dc6dcc7b0e"),
 (SP + r"\campaign\hardness_batch_02.json", "7d3220fea2c92e6ed1eb533bcc7fb365c2b1276e8ef22ace607d61544995c133"),
 (SP + r"\Acts\acts_start_readiness.v1.json", "53e07d34e0287001af8ac81c4c942fc7c28b4497ef1a14608e8434ef406dda41"),
 (SP + r"\campaign\grader_models.v1.json", "cf88544383c707c6e2d87c75829740d696ede0e537403284da0ee84cc239526d"),
 (SP + r"\campaign\REVIEWER_CONTINUATION_CONTRACT.v1.md", "4577a87363a9dc378bf07d0055b85eac70a3139f9cec97f7bfb22cbdb9ab9d66"),
 (M8 + r"\ERROR_PATTERN_LEDGER.v1.md", "0dce5c9798725f9200255667edc4e396664d3aa3fbce7eab573a82f6070ffdc4"),
]
res = []
bad = 0
for p, want in PINS:
    with open(p, "rb") as f:
        b = f.read()
    got = hashlib.sha256(b).hexdigest()
    ok = got == want
    row = {"path": p, "pinned": want, "disk": got, "match": ok, "bytes": len(b), "cr": b.count(b"\r")}
    if not ok:
        bad += 1
        row["disk_lf"] = hashlib.sha256(b.replace(b"\r\n", b"\n")).hexdigest()
    res.append(row)
log = {"lane": "acts_strategy_check_c2_a1", "execution": "acts_strategy_check_c2_a1#e1", "mismatches": bad, "pins": res}
with open(OUT + r"\c2_digest_check.json", "w", encoding="utf-8", newline="\n") as f:
    json.dump(log, f, ensure_ascii=False, indent=1)
for r in res:
    print(("OK  " if r["match"] else "BAD ") + r["path"].split("\\")[-1], r["bytes"], "cr=%d" % r["cr"])
print("mismatches:", bad)
# initial final_message (E-29: write first)
fm = """# Lane C2 final message (acts_strategy_check_c2_a1#e1) - STAGE 0
- c2_independent_reading.json sha256: (not yet written)
- verdict: (pending)
- DEFECT count by kind: (pending)
- strategy_check_c2.json sha256: (pending)
- pinned digests: %s
- E-19: I ran no listing and no glob.
""" % ("all 16 match" if bad == 0 else "%d MISMATCH - HARD STOP" % bad)
with open(OUT + r"\final_message.md", "w", encoding="utf-8", newline="\n") as f:
    f.write(fm)
