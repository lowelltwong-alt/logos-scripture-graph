"""Lane K2: hash every pinned input by exact path (read-only). No listing, no glob."""
import hashlib, sys
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
PINS = [
 (r"Heb\tools\TOOLKIT.md", "5cae83e6ca3955aefba4fb4a24f85e49c52513da5a361abd0e7a2f70d201fc96"),
 (r"Heb\tools\run_validator_suite.py", "3863adc3709b700a1874434dbc97b1edeb460164e2bd2b8b1d59b02134aabe7c"),
 (r"Heb\tools\citation_sweep.py", "161587b3ce3242e601a2d2a23ed2936894bdd7c824fdc0f4538e0291dcf59a48"),
 (r"Heb\tools\normalize_greek_in_json.py", "155ff976b75e8e00cc941e13ee6e2b2c3609efa46aff39b20d79cbadaebdec50"),
 (r"Heb\tools\check_marks.py", "d3aecfa455360b00a5ffdc416f0eb4db6eeed9a2163ec15b68833b063d85fe3e"),
 (r"Heb\tools\check_role_tokens.py", "61c6991c9a9ecacb09a5228d3ee2b9ec5ba8c5b64aaede8e11fddd2b02f2cb6d"),
 (r"Heb\tools\check_brief_vs_suite.py", "cc083ec3863788beaab2e9bec4dbcd4f510dafb4afb35f833c171a12378e9649"),
 (r"Heb\tools\check_placeholders.py", "7832616760de3eb1e1376fe3194163afee0ec27f2e3493b422048a27fbd7c50b"),
 (r"Heb\tools\ngram7.py", "6cb702908a0ea461d7927ee0f2f1a3bef117dfd7215089c9a7ff6f788fea0be1"),
 (r"Heb\tools\cap_sweep.py", "1f71a6d720f0d610eca2432cd3222a56de8a584b72d64345d4d1b20fa36c8605"),
 (r"Heb\tools\heb_lib.py", "ff6556db34fca9b34dad7339e1077d5e86f53d8f357eab45349473bec8d02f43"),
 (r"Heb\tools\_toolkit_selfcheck.py", "7908279de3294189123a38f9edd691edcacfd26ec991ca83fc7f9265be3b46ec"),
 (r"Heb\tools\_test_tools_heb.py", "e545d19bd0476f954046336fb2805bec6c2c0e101ae40b8083b759a086882f49"),
 (r"Heb\tools\_test_marks_tools_heb.py", "21aea0d88849147dc5ca60d721696da04b7e3635f0f3618fea96724ebb8d4da5"),
 (r"Heb\tools\check_web_quotes.py", "deb94d6613d40b94107701ace3e9be6d880bcfa630466be352b2a5c76654a835"),
 (r"Heb\tools\check_refs_mirror.py", "e43af14b413b20745227fd02c5f45512511bf72a8cec112cfd04ee65d4ba4b67"),
 (r"Heb\tools\check_universals.py", "4f4ff4d7e2aacf636e62a6fa010372236097b66d4e21c945249c43649bbe411d"),
 (r"Heb\tools\check_register.py", "efac1ad796294fffa2b4f64ea4bce313be28bb44d178dcdf106e5a91ba0d80f6"),
 (r"Heb\tools\check_tiling.py", "70e033187bf22d5d76e8a6cd0947e853b9af567b1ef9444702ab07c5dbe09e42"),
 (r"Heb\tools\sweep.py", "196370d1224632c88d53fb22af39206f9e41576c0d044009b500bbb57b785261"),
 (r"Heb\tools\check_atomic_isolation.py", "8c87279a650e3328b79cc21ed80ffc486ad4d819e9fccafb0268bbbaeb70da0b"),
 (r"Heb\tools\_punct_boundary_sweep.py", "d3cb373f97fa0909005618e02745785bf45dbbdb6cac3fc0a4e006db419e6143"),
 (r"Heb\tools\_audit_book_token_transform.py", "8298f0e4dd5462abb53ab9ac83b0df94589a6bb7e155ce1157db22b8c861f1e9"),
 (r"Heb\tools\_adapt_tools_heb.py", "0a424cb6ccddc96305f5f17b4695ad8b3d19e3a1643897b82ebeb42ff5698559"),
 (r"Heb\tools\_adapt_tools_heb_spec.py", "43a4f89cb7846637006ac71356fae0f9aa2472915631e678be5c2df389c82450"),
 (r"Heb\tools\_adapt_tools_heb_spec_t1.py", "eb96d6562e366ef9f4dd16eb26c7f352ddd4b88ae48cc87b1658f0c85cce8058"),
 (r"Heb\tools\_adapt_tools_heb_spec_t3.py", "06f174180e0eb6a5b87fd90f2244859ef8b734b6faf558e503e78b2ceb8dfe59"),
 (r"Heb\tools\_test_ngram7_mask.py", "b5c78846e89c5e459578736b98b76df176f5c967a8f155a41405d0077be94d78"),
 (r"Heb\tools\ngram7.py.pre_ba1f8a14003d", "ba1f8a14003d52b00ebcefaaf13b83ac3c439a7e6b1f056fd0761147ad92dc6a"),
 (r"..\greek_substrate\tools\greek_lib.py", "a0bab9868a824784af2c521ff584bb5079738ed16e5cb72b4f300614b0911dfd"),
 (r"Heb\heb_device_inventory.json", "acd73b676f69ab2d9fa2ecb4f86fb33d75b63dc4dff4ef5fc7749f137d2bb8e4"),
 (r"campaign\_cure_verification.py", "e02491bfc4bea6b1111d3b12d32850e4f26b14780301420d895b597220445d8f"),
 (r"campaign\_launch_message_check.py", "6bee41d9235bdcbfa392be5fb135bc33832cdc5e88480ec30b0695b02b997bd8"),
 (r"campaign\grader_models.v1.json", "cf88544383c707c6e2d87c75829740d696ede0e537403284da0ee84cc239526d"),
 (r"campaign\REVIEWER_CONTINUATION_CONTRACT.v1.md", "4577a87363a9dc378bf07d0055b85eac70a3139f9cec97f7bfb22cbdb9ab9d66"),
 (r"..\ERROR_PATTERN_LEDGER.v1.md", "0dce5c9798725f9200255667edc4e396664d3aa3fbce7eab573a82f6070ffdc4"),
]
bad = 0
for rel, exp in PINS:
    p = SP + "\\" + rel
    with open(p, "rb") as f:
        b = f.read()
    h = hashlib.sha256(b).hexdigest()
    nl = b.count(b"\n"); cr = b.count(b"\r")
    ok = h == exp
    bad += (not ok)
    print(("OK " if ok else "MISMATCH ") + rel, ("" if ok else h), "lines=%d cr=%d" % (nl, cr))
print("mismatches:", bad, "of", len(PINS))
