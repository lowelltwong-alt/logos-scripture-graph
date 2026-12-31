import hashlib, json, os, shutil, sys
OUT = os.path.dirname(os.path.abspath(__file__))
M8 = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable"
SP = os.path.join(M8, "sp_durable")
PIN = [
 ("Acts/tool_candidates/spec_t3.a1.py","66bb17a04505d44d316f4ffafe519960f650b10803bea6790cda93f861a66df6","spec"),
 ("Acts/tools/_adapt_tools_acts.py","eac3cfecab8cf0f0c44e74287c3dac457ccd5c3c216bc56737a7af331d49c731","copy"),
 ("Acts/tools/_adapt_tools_acts_spec.py","2f0bc440ef7b2a341ff15ef84a335f6231f668a187580c3a41637923cac7634e","copy"),
 ("Rom/tools/check_marks.py","ab501091f8e7a67c71b79e965df4cde7d0e84f9b84e4ec022611672c609a0c6d","copy"),
 ("Rom/tools/normalize_greek_in_json.py","01ca0bbd3e07a799539e0402301a0fddb6565830b5d7b8fbe3eb55ee9dcbfb44","copy"),
 ("Rom/tools/run_validator_suite.py","57a32b1933ee1285a752886ef765e97a245c1f077bef206962bf8867e6027164","copy"),
 ("Rom/tools/_test_marks_tools_rom.py","12ee713187ffffb99b25bf5ca9abd5882aea047dafade3c7edd9ae9dce614fa6","copy"),
 ("Rom/tools/rom_lib.py","f7c1db160697efb370878af11c849277b7387d8fb03ac9016c1b11451f0d55d1","read"),
 ("Rom/tools/TOOLKIT.md","644367e721c1d0392f359df803d17e091101d747a0673ef28408b989ec181deb","read"),
 ("Rom/pmarks_Rom.json","434cac73952f3cb572fb694626173652c7bed397080357478b5d92695345e29f","read"),
 ("Acts/tools/check_web_quotes.py","7809cdfa3268c2a44803fb3519cc1c1162a1f36198eaf9db3a4de6cbaf575a4b","copy"),
 ("Acts/tools/check_refs_mirror.py","61d74d7c25504935b4a15818a55b49079073e700b6c5a8b2e0732ceaf1f80d40","copy"),
 ("Acts/tools/check_universals.py","feb04ff88766b6168f295d8ecd1ac19b7001ffd2527e5a63c03f89a7965f414d","copy"),
 ("Acts/tools/ngram7.py","685ec7b9345ccdcf465ff11ec8302dffe7605090de58f8219a7bc9fd4b51d622","copy"),
 ("Acts/tools/cap_sweep.py","b765dcc93a70a164e7345ab60245c60cc89308f7701386bd2672bd2db8fbdb94","copy"),
 ("Acts/tools/check_register.py","1a4cd784544b8062a6cf49c143de984326cb56bd09d9d65bc7c287a6329c6001","copy"),
 ("Acts/tools/check_role_tokens.py","e5699aadee8d21741b1012232e070ad85f8184c8dabf8fdb05eee4ad82cf36ef","copy"),
 ("Acts/tools/check_placeholders.py","eee7997f8218bae7bbbda2a001718e0e7ad2c5775d96588e9dd22bfbcb5ec867","copy"),
 ("Acts/tools/check_brief_vs_suite.py","a46e8c4d2b237d17683d262a815bce55d43fd0aaa734e8bfc0ad692dbf47c090","copy"),
 ("Acts/acts_device_inventory.json","ec3f0a6bc749edc2e74d19c2e2e1c66a56080587050d7cc586735ebe240cd852","copy"),
 ("../greek_substrate/tools/normalize_greek_in_json.py","7282972bdf94e26fe931927d29a51bddf804f512a4a8e235fde72f9639ab3623","read"),
 ("Acts/Acts_rp.txt","ec19d4afc3a3d5b0005afb97d8c3e0d36d25f12f4efa80d5034d5a33a50dbd82","copy"),
 ("Acts/Acts_sbl.txt","8460ad4a9c9a79e5b68f5fad3b4a3eb961f5fc69fcc4c64f13b2d68911433528","copy"),
 ("Acts/Acts_web_clean.txt","d7414d13711c5e00a98641491a0802c68c494c6108952864ec226ff8f436da3d","copy"),
 ("Acts/pmarks_Acts.json","17a662367910d67169866f4c7fcacb11a8341e1a37f2f8f1cf04ebf3e28952d3","copy"),
 ("Acts/web_greek_offset_map.json","cc2607465e9e523955efee13fa553971f10de4243b906ed52fe32199dbfb7d57","copy"),
 ("Acts/verse_inventory.json","5c62c3a6e173893ffd80f24971c292e857f20bbbb89a6945887aecac976d3440","copy"),
 ("Acts/web_greek_verse_check.json","60936de05e7c3aa46191f787044208ee547a873dda78770746eb0e239453cc2a","copy"),
 ("Acts/tools/acts_lib.py","d0c992866785af40e750ee6c5179f91dd8ab7cc5842f995be326b2a0b9a0525c","copy"),
 ("../greek_substrate/tools/greek_lib.py","a0bab9868a824784af2c521ff584bb5079738ed16e5cb72b4f300614b0911dfd","copy"),
 ("campaign/grader_models.v1.json","cf88544383c707c6e2d87c75829740d696ede0e537403284da0ee84cc239526d","read"),
 ("campaign/REVIEWER_CONTINUATION_CONTRACT.v1.md","4577a87363a9dc378bf07d0055b85eac70a3139f9cec97f7bfb22cbdb9ab9d66","read"),
 ("../ERROR_PATTERN_LEDGER.v1.md","0dce5c9798725f9200255667edc4e396664d3aa3fbce7eab573a82f6070ffdc4","read"),
]
def sha(p):
    with open(p, "rb") as f: return hashlib.sha256(f.read()).hexdigest()
res, bad = [], []
for rel, exp, use in PIN:
    src = os.path.normpath(os.path.join(SP, rel))
    got = sha(src)
    row = {"input": rel, "sha256": got, "match": got == exp, "use": use}
    if got != exp: bad.append(rel)
    res.append(row)
if bad:
    print(json.dumps({"HARD_STOP_digest_mismatch": bad})); sys.exit(2)
for rel, exp, use in PIN:
    src = os.path.normpath(os.path.join(SP, rel))
    if use == "copy":
        dst = os.path.normpath(os.path.join(OUT, "mirror", "M8", "sp_durable", rel))
    elif use == "spec":
        dst = os.path.join(OUT, "spec_t3.py")
    else:
        continue
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    shutil.copyfile(src, dst)
    ok = sha(dst) == exp
    for r in res:
        if r["input"] == rel: r["copy"] = os.path.relpath(dst, OUT).replace("\\", "/"); r["copy_match"] = ok
    if not ok: bad.append("copy:" + rel)
for d in ("tmp", "broken"):
    os.makedirs(os.path.join(OUT, d), exist_ok=True)
with open(os.path.join(OUT, "inputs_verified.json"), "w", encoding="utf-8", newline="\n") as f:
    json.dump({"all_match": not bad, "rows": res}, f, indent=1, ensure_ascii=False); f.write("\n")
print(json.dumps({"n": len(res), "all_match": not bad, "bad": bad}))
lc = {}
for rel in ["Acts/tool_candidates/spec_t3.a1.py","Acts/tools/_adapt_tools_acts.py","Acts/tools/_adapt_tools_acts_spec.py","Rom/tools/check_marks.py","Rom/tools/normalize_greek_in_json.py","Rom/tools/run_validator_suite.py","Rom/tools/_test_marks_tools_rom.py","Acts/tools/check_role_tokens.py"]:
    with open(os.path.normpath(os.path.join(SP, rel)), "rb") as f: lc[rel] = f.read().count(b"\n")
print(json.dumps(lc))
