"""Lane T4F setup: verify every pinned digest, mirror per use lines, copy starting gen/selfcheck."""
import hashlib, os, shutil, sys, json

SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
M8 = os.path.dirname(SP)
OUT = r"C:\Users\lowel\AppData\Local\Temp\claude\s\390119292798\scratchpad\acts_p0\lane_T4F"
MIR = os.path.join(OUT, "mirror", "M8", "sp_durable")

PINS = [
 ("Acts/tools/gen_toolkit_acts.py", "561b4ed345387dde146e34d831651e838d1fc57a1b5ccbc3187c52930187d08b", "m"),
 ("Acts/tools/_toolkit_selfcheck.py", "4bce59af081684d8587efdd44dea619a1ae781f602300fc294737d150d14fddf", "m"),
 ("Acts/tools/_test_ngram7_mask.py", "110b8e76f8ea0ebde3a849414ee92cbc2f6f97159ad6bcaaa0720e56da2baeeb", "m"),
 ("Acts/tools/_adapt_tools_acts_spec_ngm.py", "cd1ae8f97147d82da5bd7dc405156285f12a71cb91bb7aedaa9b96330798170b", "m"),
 ("Rom/tools/ngram7.py", "20d65fa373ff343f414e4e9b11059edf29811e8ddf2e901bd9dc6ba9bc776738", "-"),
 ("Rom/tools/gen_toolkit_rom.py", "f4d8c12244d17bfefb327cef9a0507df852868a0497167c59a5060ad67a46c68", "-"),
 ("Rom/tools/_toolkit_selfcheck.py", "d79dc6842ba78edd9f2b64cd5ab59f062f3ecf63944f9405106a476df2155cec", "-"),
 ("Rom/tools/TOOLKIT.md", "644367e721c1d0392f359df803d17e091101d747a0673ef28408b989ec181deb", "-"),
 ("Acts/Acts_rp.txt", "ec19d4afc3a3d5b0005afb97d8c3e0d36d25f12f4efa80d5034d5a33a50dbd82", "m"),
 ("Acts/Acts_sbl.txt", "8460ad4a9c9a79e5b68f5fad3b4a3eb961f5fc69fcc4c64f13b2d68911433528", "m"),
 ("Acts/Acts_web_clean.txt", "d7414d13711c5e00a98641491a0802c68c494c6108952864ec226ff8f436da3d", "m"),
 ("Acts/pmarks_Acts.json", "17a662367910d67169866f4c7fcacb11a8341e1a37f2f8f1cf04ebf3e28952d3", "m"),
 ("Acts/web_greek_offset_map.json", "cc2607465e9e523955efee13fa553971f10de4243b906ed52fe32199dbfb7d57", "m"),
 ("Acts/verse_inventory.json", "5c62c3a6e173893ffd80f24971c292e857f20bbbb89a6945887aecac976d3440", "m"),
 ("Acts/web_greek_verse_check.json", "60936de05e7c3aa46191f787044208ee547a873dda78770746eb0e239453cc2a", "m"),
 ("Acts/acts_stage_report.json", "cc1b45afb7cebcf254c59424fb27ea9c8b431b9570bff4e24657e860dbda9154", "m"),
 ("Acts/acts_device_inventory.json", "ec3f0a6bc749edc2e74d19c2e2e1c66a56080587050d7cc586735ebe240cd852", "m"),
 ("Acts/book_strategy_Acts.md", "7f3e4ea1516306e12ff614c3bb661f0ed9ec25dfdc48744fe673745b031c8007", "m"),
 ("Acts/strategy_plan_Acts.json", "fadb7d3f04d8fe0b4294bc5da0c32d7609d3a09143599e369b7a65212b122ddd", "m"),
 ("Acts/_validate_strategy_acts.py", "874f3ee8b7104c7978ed8ecbf61a77b23413219565cb120e115abcf2749c9c5d", "m"),
 ("Acts/tools/check_web_quotes.py", "7809cdfa3268c2a44803fb3519cc1c1162a1f36198eaf9db3a4de6cbaf575a4b", "m"),
 ("Acts/tools/check_refs_mirror.py", "61d74d7c25504935b4a15818a55b49079073e700b6c5a8b2e0732ceaf1f80d40", "m"),
 ("Acts/tools/check_universals.py", "feb04ff88766b6168f295d8ecd1ac19b7001ffd2527e5a63c03f89a7965f414d", "m"),
 ("Acts/tools/cap_sweep.py", "b765dcc93a70a164e7345ab60245c60cc89308f7701386bd2672bd2db8fbdb94", "m"),
 ("Acts/tools/check_register.py", "1a4cd784544b8062a6cf49c143de984326cb56bd09d9d65bc7c287a6329c6001", "m"),
 ("Acts/tools/check_role_tokens.py", "e5699aadee8d21741b1012232e070ad85f8184c8dabf8fdb05eee4ad82cf36ef", "m"),
 ("Acts/tools/check_tiling.py", "9b8a95ef48e457e8e6f295fade652fdb063b78076006124be17536495bf43a13", "m"),
 ("Acts/tools/check_placeholders.py", "eee7997f8218bae7bbbda2a001718e0e7ad2c5775d96588e9dd22bfbcb5ec867", "m"),
 ("Acts/tools/check_brief_vs_suite.py", "a46e8c4d2b237d17683d262a815bce55d43fd0aaa734e8bfc0ad692dbf47c090", "m"),
 ("Acts/tools/ngram7.py", "065f20cb48835a9a04b8aebc2e496d61bb3ec306c268027c6c9f9fa2326d6171", "m"),
 ("Acts/tools/_punct_boundary_sweep.py", "a301c58cf0070b7df5e8bf02fe91d8d5c17cf4fb7d1b188c387a253f1ad23eb3", "m"),
 ("Acts/tools/check_atomic_isolation.py", "d81fb33bc7863521d13543092a015ba954f334cafb0c5f766d28b0c1ebbad0bf", "m"),
 ("Acts/tools/sweep.py", "2bf29169dac72f031674a931e10bef09f36035e38bb2ea3ca86a85ef28561521", "m"),
 ("Acts/tools/_audit_book_token_transform.py", "1e965e8a6f0088b0cfbf8c9fc8bf38b9dd5c0f4d9ebaf559c553bf5ec52087a5", "m"),
 ("Acts/tools/run_validator_suite.py", "c1d7f93e0aaf77f9e7e6ed0eea384bd5949192858ae185986ca5a86679b3c1aa", "m"),
 ("Acts/tools/citation_sweep.py", "da5855650f4bf48aa746327cb3116ea95673258665c09c1bdb96150924c6eb19", "m"),
 ("Acts/tools/normalize_greek_in_json.py", "e76c367e515108f4c6cc30d22f41ddd10f6c7fa981bfcfeee09357ad7b9d023f", "m"),
 ("Acts/tools/check_marks.py", "d70fa7f9640c8bcc306fdf00a5b48962fb46250e8e1b4dca84a13dc0627a0f47", "m"),
 ("Acts/tools/_test_tools_acts.py", "6a98d77fc7efb25e118348e18312541f0b6a35c0dd03c69d6b5f690566e3d0ca", "m"),
 ("Acts/tools/_test_marks_tools_acts.py", "8dd44dcbde1904efc3c749aed2f7d5dcb62335087dc41b257a1cf442ebdc1aa2", "m"),
 ("Acts/tools/_adapt_tools_acts.py", "6cfb24957d7624bc60c2a93e8a252b216ea82bc30ca70789bf788aa1dca13a48", "m"),
 ("Acts/tools/_adapt_tools_acts_spec.py", "f179712aa4bba8c55e7d112e3e81bdf55cec6efe15fccb83312cf47d0a26f0bb", "m"),
 ("Acts/tools/_adapt_tools_acts_spec_t1.py", "045aaed9f34e07d22358b20828547a2d86a09b663cc66278e39176fd77d58f62", "m"),
 ("Acts/tools/_adapt_tools_acts_spec_t3.py", "b19e3ce94862fe0e561f3a890649eceb483e9d70129844228eb8cc961f977d4b", "m"),
 ("Acts/tools/acts_lib.py", "d0c992866785af40e750ee6c5179f91dd8ab7cc5842f995be326b2a0b9a0525c", "m"),
 ("../greek_substrate/tools/greek_lib.py", "a0bab9868a824784af2c521ff584bb5079738ed16e5cb72b4f300614b0911dfd", "g"),
 ("campaign/grader_models.v1.json", "cf88544383c707c6e2d87c75829740d696ede0e537403284da0ee84cc239526d", "-"),
 ("campaign/REVIEWER_CONTINUATION_CONTRACT.v1.md", "4577a87363a9dc378bf07d0055b85eac70a3139f9cec97f7bfb22cbdb9ab9d66", "-"),
 ("../ERROR_PATTERN_LEDGER.v1.md", "0dce5c9798725f9200255667edc4e396664d3aa3fbce7eab573a82f6070ffdc4", "-"),
]


def sha(p):
    with open(p, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


def main():
    bad, rows = [], []
    for rel, want, mode in PINS:
        src = os.path.normpath(os.path.join(SP, rel.replace("/", os.sep)))
        got = sha(src)
        ok = got == want
        if not ok:
            bad.append((rel, got))
        rows.append({"input": "SP/" + rel, "sha256": want, "match": ok})
    if bad:
        for rel, got in bad:
            print("MISMATCH", rel, got)
        json.dump({"inputs_verified": rows}, open(os.path.join(OUT, "_inputs_verified.json"), "w", newline="\n"), indent=1)
        sys.exit(2)
    copied = 0
    for rel, want, mode in PINS:
        src = os.path.normpath(os.path.join(SP, rel.replace("/", os.sep)))
        if mode == "m":
            dst = os.path.join(MIR, rel.replace("/", os.sep))
        elif mode == "g":
            dst = os.path.join(OUT, "mirror", "M8", "greek_substrate", "tools", "greek_lib.py")
        else:
            continue
        os.makedirs(os.path.dirname(dst), exist_ok=True)
        shutil.copyfile(src, dst)
        assert sha(dst) == want, dst
        copied += 1
    for name in ("gen_toolkit_acts.py", "_toolkit_selfcheck.py"):
        src = os.path.join(SP, "Acts", "tools", name)
        dst = os.path.join(OUT, name)
        shutil.copyfile(src, dst)
    json.dump({"inputs_verified": rows}, open(os.path.join(OUT, "_inputs_verified.json"), "w", newline="\n"), indent=1)
    print("ALL", len(PINS), "DIGESTS MATCH; mirrored", copied)
    # line counts and CR bytes of files to be read
    for rel in ("Acts/tools/gen_toolkit_acts.py", "Acts/tools/_toolkit_selfcheck.py", "Acts/tools/_test_ngram7_mask.py",
                "Acts/tools/_adapt_tools_acts_spec_ngm.py", "Acts/tools/ngram7.py", "Rom/tools/ngram7.py",
                "Rom/tools/gen_toolkit_rom.py", "Rom/tools/_toolkit_selfcheck.py", "Rom/tools/TOOLKIT.md",
                "Acts/tools/check_web_quotes.py", "Acts/tools/check_refs_mirror.py", "Acts/tools/check_universals.py",
                "Acts/tools/check_register.py", "Acts/tools/check_tiling.py", "Acts/tools/sweep.py",
                "Acts/tools/check_atomic_isolation.py", "Acts/tools/_punct_boundary_sweep.py",
                "Acts/tools/_audit_book_token_transform.py", "campaign/grader_models.v1.json"):
        b = open(os.path.join(SP, rel.replace("/", os.sep)), "rb").read()
        print(f"{rel}: lines={b.count(b'\n')} cr={b.count(b'\r')}")


if __name__ == "__main__":
    main()
