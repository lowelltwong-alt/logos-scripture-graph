"""Verify every pinned input of BRIEF_W0_e2 against its digest; copy the copy-designated ones
byte-exact into OUT\\mirror and verify each copy. Writes only under OUT (this file's directory).
Prints one line per input: status, sha prefix, line count, CR count."""
import hashlib, os, sys, json

OUT = os.path.dirname(os.path.abspath(__file__))
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
M8 = os.path.dirname(SP)
MIR_SP = os.path.join(OUT, "mirror", "M8", "sp_durable")
MIR_M8 = os.path.join(OUT, "mirror", "M8")

PINS = [
 ("Rom/writer_lanes/_validate_writer_part_rom.py","7a2c3e8c316b5e6baa7a9640b16e7c92d81619cd795a286592418e159404af4e",0),
 ("Rom/writer_lanes/_test_validate_writer_part_rom.py","ebd031034e0074a8a2f3a901d4018ec149d3edc3c167937e3b7b1fe159c49b7f",0),
 ("Rom/writer_lanes/BRIEF_W.template.md","2a88cecd4b608c521bc72d44f034013e75067c8c58ea50fb77a3e0c4da70a2fc",0),
 ("Rom/writer_lanes/build_writer_launch.py","2a6c1f1fbe17e9c858f69685eca4506ea31685bb3c94eb3672ea8507911a90ee",0),
 ("Rom/writer_lanes/append_launch_row.py","3f380fdfa86a70c29e25e069c6db70d4a7ea4f6069d394aafe5c8a7f625bd6e4",0),
 ("Rom/writer_lanes/append_landing_row.py","731ea029e7d7f462d9f7ab61fa691df82be005ab51030df294676889ec350578",0),
 ("Rom/writer_lanes/gen_receipt_scripts.py","8fd0175bb18966de21c531f1f842e09c6e97ce687906f1e10518c4fdff4df7d6",0),
 ("Rom/writer_lanes/combine_rom_writer.py","8064e0b242c00f26865ef1cdee495f56f58cf68c84632352ad2285d46268f809",0),
 ("Rom/book_strategy_Rom.md","abd1e8f4d10ae0c2a83b20f390ced7e290a97316e869dc959cd91d5b423baba4",0),
 ("Acts/Acts_rp.txt","ec19d4afc3a3d5b0005afb97d8c3e0d36d25f12f4efa80d5034d5a33a50dbd82",1),
 ("Acts/Acts_sbl.txt","8460ad4a9c9a79e5b68f5fad3b4a3eb961f5fc69fcc4c64f13b2d68911433528",1),
 ("Acts/Acts_web_clean.txt","d7414d13711c5e00a98641491a0802c68c494c6108952864ec226ff8f436da3d",1),
 ("Acts/pmarks_Acts.json","17a662367910d67169866f4c7fcacb11a8341e1a37f2f8f1cf04ebf3e28952d3",1),
 ("Acts/web_greek_offset_map.json","cc2607465e9e523955efee13fa553971f10de4243b906ed52fe32199dbfb7d57",1),
 ("Acts/verse_inventory.json","5c62c3a6e173893ffd80f24971c292e857f20bbbb89a6945887aecac976d3440",1),
 ("Acts/web_greek_verse_check.json","60936de05e7c3aa46191f787044208ee547a873dda78770746eb0e239453cc2a",1),
 ("Acts/acts_device_inventory.json","ec3f0a6bc749edc2e74d19c2e2e1c66a56080587050d7cc586735ebe240cd852",1),
 ("Acts/tools/TOOLKIT.md","3e92edd06d81f318b4a0d101ac9b2ffac49d83bcd9a988d42b5bc9dc5e5e55af",1),
 ("Acts/book_strategy_Acts.md","7f3e4ea1516306e12ff614c3bb661f0ed9ec25dfdc48744fe673745b031c8007",1),
 ("Acts/strategy_plan_Acts.json","fadb7d3f04d8fe0b4294bc5da0c32d7609d3a09143599e369b7a65212b122ddd",1),
 ("Acts/phase0_lanes/build_launch.py","25f4d6c062f7f68341864d9156f46f1277ec0c53133aa131b57fb2f1fe8e0251",1),
 ("campaign/_inflight_pin_guard.py","b22b8b71caad1099a5bf1d359ec4acf153b2b330dbf592b192187cb794f88866",1),
 ("campaign/m8_execution_efficiency.py","c9262474f94bdb0eefa274e4e606856e94feeb45e5caaab71a549f737ede27a2",1),
 ("campaign/_brief_pin_check.py","364ba8154fe77db02a244ef7799eb72a516a2db2181beea7ed4665ebd798f740",1),
 ("campaign/_launch_message_check.py","6bee41d9235bdcbfa392be5fb135bc33832cdc5e88480ec30b0695b02b997bd8",1),
 ("Acts/tools/run_validator_suite.py","c1d7f93e0aaf77f9e7e6ed0eea384bd5949192858ae185986ca5a86679b3c1aa",1),
 ("Acts/tools/check_tiling.py","9b8a95ef48e457e8e6f295fade652fdb063b78076006124be17536495bf43a13",1),
 ("Acts/tools/citation_sweep.py","da5855650f4bf48aa746327cb3116ea95673258665c09c1bdb96150924c6eb19",1),
 ("Acts/tools/normalize_greek_in_json.py","e76c367e515108f4c6cc30d22f41ddd10f6c7fa981bfcfeee09357ad7b9d023f",1),
 ("Acts/tools/check_web_quotes.py","7809cdfa3268c2a44803fb3519cc1c1162a1f36198eaf9db3a4de6cbaf575a4b",1),
 ("Acts/tools/check_refs_mirror.py","61d74d7c25504935b4a15818a55b49079073e700b6c5a8b2e0732ceaf1f80d40",1),
 ("Acts/tools/check_marks.py","d70fa7f9640c8bcc306fdf00a5b48962fb46250e8e1b4dca84a13dc0627a0f47",1),
 ("Acts/tools/check_universals.py","feb04ff88766b6168f295d8ecd1ac19b7001ffd2527e5a63c03f89a7965f414d",1),
 ("Acts/tools/ngram7.py","065f20cb48835a9a04b8aebc2e496d61bb3ec306c268027c6c9f9fa2326d6171",1),
 ("Acts/tools/cap_sweep.py","b765dcc93a70a164e7345ab60245c60cc89308f7701386bd2672bd2db8fbdb94",1),
 ("Acts/tools/check_register.py","1a4cd784544b8062a6cf49c143de984326cb56bd09d9d65bc7c287a6329c6001",1),
 ("Acts/tools/check_role_tokens.py","e5699aadee8d21741b1012232e070ad85f8184c8dabf8fdb05eee4ad82cf36ef",1),
 ("Acts/tools/check_placeholders.py","eee7997f8218bae7bbbda2a001718e0e7ad2c5775d96588e9dd22bfbcb5ec867",1),
 ("Acts/tools/acts_lib.py","d0c992866785af40e750ee6c5179f91dd8ab7cc5842f995be326b2a0b9a0525c",1),
 ("../greek_substrate/tools/greek_lib.py","a0bab9868a824784af2c521ff584bb5079738ed16e5cb72b4f300614b0911dfd",2),
 ("campaign/grader_models.v1.json","cf88544383c707c6e2d87c75829740d696ede0e537403284da0ee84cc239526d",0),
 ("campaign/REVIEWER_CONTINUATION_CONTRACT.v1.md","4577a87363a9dc378bf07d0055b85eac70a3139f9cec97f7bfb22cbdb9ab9d66",0),
 ("../ERROR_PATTERN_LEDGER.v1.md","0dce5c9798725f9200255667edc4e396664d3aa3fbce7eab573a82f6070ffdc4",0),
]

def sha(b): return hashlib.sha256(b).hexdigest()

def main():
    do_copy = "--copy" in sys.argv
    bad = 0; rows = []
    for rel, want, cp in PINS:
        src = os.path.normpath(os.path.join(SP, rel))
        b = open(src, "rb").read()
        got = sha(b); ok = got == want
        if not ok: bad += 1
        st = {"rel": rel, "ok": ok, "lines": b.count(b"\n"), "cr": b.count(b"\r")}
        if do_copy and ok and cp:
            dst = os.path.join(MIR_SP, rel) if cp == 1 else os.path.join(MIR_M8, "greek_substrate", "tools", "greek_lib.py")
            dst = os.path.normpath(dst)
            assert dst.startswith(OUT), dst
            os.makedirs(os.path.dirname(dst), exist_ok=True)
            open(dst, "wb").write(b)
            st["copy_ok"] = sha(open(dst, "rb").read()) == want
            if not st["copy_ok"]: bad += 1
        rows.append(st)
        print(("OK  " if ok else "BAD ") + rel, st["lines"], st["cr"], st.get("copy_ok", ""))
    print("pins", len(PINS), "bad", bad)
    json.dump(rows, open(os.path.join(OUT, "pins_verified.json"), "w", encoding="utf-8", newline="\n"), indent=1)
    return 1 if bad else 0

if __name__ == "__main__":
    sys.exit(main())
