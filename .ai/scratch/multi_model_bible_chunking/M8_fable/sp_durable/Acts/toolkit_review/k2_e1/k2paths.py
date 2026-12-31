"""Exact-path map for lane K2 (no listing, no glob). Read-only use."""
import os, sys
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
T = SP + r"\Acts\tools"
P = {
 "TK": (T + r"\TOOLKIT.md", "725ff6ac99b8fa0db6d909b7464c84fc1aa9ae3ccd4f28845abdcda8f288b3e0"),
 "cwq": (T + r"\check_web_quotes.py", "7809cdfa3268c2a44803fb3519cc1c1162a1f36198eaf9db3a4de6cbaf575a4b"),
 "crm": (T + r"\check_refs_mirror.py", "61d74d7c25504935b4a15818a55b49079073e700b6c5a8b2e0732ceaf1f80d40"),
 "cu": (T + r"\check_universals.py", "feb04ff88766b6168f295d8ecd1ac19b7001ffd2527e5a63c03f89a7965f414d"),
 "cap": (T + r"\cap_sweep.py", "b765dcc93a70a164e7345ab60245c60cc89308f7701386bd2672bd2db8fbdb94"),
 "creg": (T + r"\check_register.py", "1a4cd784544b8062a6cf49c143de984326cb56bd09d9d65bc7c287a6329c6001"),
 "crt": (T + r"\check_role_tokens.py", "e5699aadee8d21741b1012232e070ad85f8184c8dabf8fdb05eee4ad82cf36ef"),
 "ct": (T + r"\check_tiling.py", "9b8a95ef48e457e8e6f295fade652fdb063b78076006124be17536495bf43a13"),
 "cph": (T + r"\check_placeholders.py", "eee7997f8218bae7bbbda2a001718e0e7ad2c5775d96588e9dd22bfbcb5ec867"),
 "cbs": (T + r"\check_brief_vs_suite.py", "a46e8c4d2b237d17683d262a815bce55d43fd0aaa734e8bfc0ad692dbf47c090"),
 "ng": (T + r"\ngram7.py", "065f20cb48835a9a04b8aebc2e496d61bb3ec306c268027c6c9f9fa2326d6171"),
 "pbs": (T + r"\_punct_boundary_sweep.py", "a301c58cf0070b7df5e8bf02fe91d8d5c17cf4fb7d1b188c387a253f1ad23eb3"),
 "cai": (T + r"\check_atomic_isolation.py", "d81fb33bc7863521d13543092a015ba954f334cafb0c5f766d28b0c1ebbad0bf"),
 "sw": (T + r"\sweep.py", "2bf29169dac72f031674a931e10bef09f36035e38bb2ea3ca86a85ef28561521"),
 "abt": (T + r"\_audit_book_token_transform.py", "1e965e8a6f0088b0cfbf8c9fc8bf38b9dd5c0f4d9ebaf559c553bf5ec52087a5"),
 "rvs": (T + r"\run_validator_suite.py", "c1d7f93e0aaf77f9e7e6ed0eea384bd5949192858ae185986ca5a86679b3c1aa"),
 "cs": (T + r"\citation_sweep.py", "da5855650f4bf48aa746327cb3116ea95673258665c09c1bdb96150924c6eb19"),
 "ngj": (T + r"\normalize_greek_in_json.py", "e76c367e515108f4c6cc30d22f41ddd10f6c7fa981bfcfeee09357ad7b9d023f"),
 "cm": (T + r"\check_marks.py", "d70fa7f9640c8bcc306fdf00a5b48962fb46250e8e1b4dca84a13dc0627a0f47"),
 "tt": (T + r"\_test_tools_acts.py", "6a98d77fc7efb25e118348e18312541f0b6a35c0dd03c69d6b5f690566e3d0ca"),
 "tmt": (T + r"\_test_marks_tools_acts.py", "8dd44dcbde1904efc3c749aed2f7d5dcb62335087dc41b257a1cf442ebdc1aa2"),
 "ad": (T + r"\_adapt_tools_acts.py", "6cfb24957d7624bc60c2a93e8a252b216ea82bc30ca70789bf788aa1dca13a48"),
 "ads": (T + r"\_adapt_tools_acts_spec.py", "f179712aa4bba8c55e7d112e3e81bdf55cec6efe15fccb83312cf47d0a26f0bb"),
 "ads1": (T + r"\_adapt_tools_acts_spec_t1.py", "045aaed9f34e07d22358b20828547a2d86a09b663cc66278e39176fd77d58f62"),
 "ads3": (T + r"\_adapt_tools_acts_spec_t3.py", "b19e3ce94862fe0e561f3a890649eceb483e9d70129844228eb8cc961f977d4b"),
 "al": (T + r"\acts_lib.py", "d0c992866785af40e750ee6c5179f91dd8ab7cc5842f995be326b2a0b9a0525c"),
 "sc": (T + r"\_toolkit_selfcheck.py", "c9a618a63142b2fff53ed879a3a29faabdde7817072c59366258dad55e316298"),
 "gen": (T + r"\gen_toolkit_acts.py", "ae488b38d1e8321f7d2bbdcd80bf1e092926f31a1c812d3b415bd56215bc94fc"),
 "tng": (T + r"\_test_ngram7_mask.py", "110b8e76f8ea0ebde3a849414ee92cbc2f6f97159ad6bcaaa0720e56da2baeeb"),
 "adsn": (T + r"\_adapt_tools_acts_spec_ngm.py", "cd1ae8f97147d82da5bd7dc405156285f12a71cb91bb7aedaa9b96330798170b"),
 "gl": (SP + r"\..\greek_substrate\tools\greek_lib.py", "a0bab9868a824784af2c521ff584bb5079738ed16e5cb72b4f300614b0911dfd"),
 "inv": (SP + r"\Acts\acts_device_inventory.json", "ec3f0a6bc749edc2e74d19c2e2e1c66a56080587050d7cc586735ebe240cd852"),
 "cure": (SP + r"\campaign\_cure_verification.py", "e02491bfc4bea6b1111d3b12d32850e4f26b14780301420d895b597220445d8f"),
 "lmc": (SP + r"\campaign\_launch_message_check.py", "6bee41d9235bdcbfa392be5fb135bc33832cdc5e88480ec30b0695b02b997bd8"),
 "gm": (SP + r"\campaign\grader_models.v1.json", "cf88544383c707c6e2d87c75829740d696ede0e537403284da0ee84cc239526d"),
 "rcc": (SP + r"\campaign\REVIEWER_CONTINUATION_CONTRACT.v1.md", "4577a87363a9dc378bf07d0055b85eac70a3139f9cec97f7bfb22cbdb9ab9d66"),
 "led": (SP + r"\..\ERROR_PATTERN_LEDGER.v1.md", "0dce5c9798725f9200255667edc4e396664d3aa3fbce7eab573a82f6070ffdc4"),
}
OUT = os.path.dirname(os.path.abspath(__file__))
def out_utf8():
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="backslashreplace")
    except Exception:
        pass
def lines(key):
    with open(P[key][0], "rb") as f:
        b = f.read()
    return b.decode("utf-8", errors="replace").split("\n")
