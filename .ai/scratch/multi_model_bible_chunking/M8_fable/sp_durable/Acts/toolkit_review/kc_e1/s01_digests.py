import hashlib, os
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
PIN = [
 (r"Acts\toolkit_review\toolkit_corrections.v1.json", "5c03b1a9160eb8f5244c61e899d33e9adbe1e72a51724669b3e235adba9827ff"),
 (r"Acts\tools\TOOLKIT.md", "7050113878e8f2240b8b0d04c646f7b08e62939584168242129f362195eab9a8"),
 (r"Acts\tools\TOOLKIT.md.pre_725ff6ac99b8", "725ff6ac99b8fa0db6d909b7464c84fc1aa9ae3ccd4f28845abdcda8f288b3e0"),
 (r"Acts\tools\gen_toolkit_acts.py", "b89e249f70e9de5cfd4fdc9517fd7cb802c0a34303cfaa70c5d0d9d7b449e943"),
 (r"Acts\tools\run_validator_suite.py", "c1d7f93e0aaf77f9e7e6ed0eea384bd5949192858ae185986ca5a86679b3c1aa"),
 (r"Acts\tools\check_refs_mirror.py", "61d74d7c25504935b4a15818a55b49079073e700b6c5a8b2e0732ceaf1f80d40"),
 (r"Acts\tools\check_marks.py", "d70fa7f9640c8bcc306fdf00a5b48962fb46250e8e1b4dca84a13dc0627a0f47"),
 (r"Acts\tools\check_tiling.py", "9b8a95ef48e457e8e6f295fade652fdb063b78076006124be17536495bf43a13"),
 (r"Acts\tools\_test_marks_tools_acts.py", "8dd44dcbde1904efc3c749aed2f7d5dcb62335087dc41b257a1cf442ebdc1aa2"),
 (r"Acts\tools\normalize_greek_in_json.py", "e76c367e515108f4c6cc30d22f41ddd10f6c7fa981bfcfeee09357ad7b9d023f"),
 (r"Acts\tools\citation_sweep.py", "da5855650f4bf48aa746327cb3116ea95673258665c09c1bdb96150924c6eb19"),
 (r"Acts\tools\_toolkit_selfcheck.py", "55a8309c5a871357516566ba3acd5cf41a95f4917d4c998d9b5f3bbe44026602"),
 (r"Acts\Acts_rp.txt", "ec19d4afc3a3d5b0005afb97d8c3e0d36d25f12f4efa80d5034d5a33a50dbd82"),
 (r"Acts\Acts_sbl.txt", "8460ad4a9c9a79e5b68f5fad3b4a3eb961f5fc69fcc4c64f13b2d68911433528"),
 (r"Acts\Acts_web_clean.txt", "d7414d13711c5e00a98641491a0802c68c494c6108952864ec226ff8f436da3d"),
 (r"Acts\strategy_plan_Acts.json", "fadb7d3f04d8fe0b4294bc5da0c32d7609d3a09143599e369b7a65212b122ddd"),
 (r"Acts\strategy_candidate\a2_scripts\measure_a2_acts.py", "ac090d5f4be5586b9a22bcb56a6008e8bda824e6f8f6101b0a1b4004c99cf413"),
 (r"Acts\tools\acts_lib.py", "d0c992866785af40e750ee6c5179f91dd8ab7cc5842f995be326b2a0b9a0525c"),
 (r"..\greek_substrate\tools\greek_lib.py", "a0bab9868a824784af2c521ff584bb5079738ed16e5cb72b4f300614b0911dfd"),
 (r"campaign\grader_models.v1.json", "cf88544383c707c6e2d87c75829740d696ede0e537403284da0ee84cc239526d"),
 (r"campaign\REVIEWER_CONTINUATION_CONTRACT.v1.md", "4577a87363a9dc378bf07d0055b85eac70a3139f9cec97f7bfb22cbdb9ab9d66"),
 (r"..\ERROR_PATTERN_LEDGER.v1.md", "0dce5c9798725f9200255667edc4e396664d3aa3fbce7eab573a82f6070ffdc4"),
]
bad = 0
for rel, exp in PIN:
    p = os.path.join(SP, rel)
    b = open(p, "rb").read()
    raw = hashlib.sha256(b).hexdigest()
    lf = hashlib.sha256(b.replace(b"\r\n", b"\n")).hexdigest()
    ok = "MATCH" if raw == exp else ("LF_ONLY_MATCH" if lf == exp else "MISMATCH")
    if ok != "MATCH":
        bad += 1
    print(ok, len(b), b.count(b"\r"), rel, raw if ok != "MATCH" else "")
print("mismatches:", bad)
