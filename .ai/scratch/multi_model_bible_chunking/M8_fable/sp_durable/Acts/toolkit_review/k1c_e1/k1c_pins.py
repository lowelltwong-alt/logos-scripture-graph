import hashlib, os, sys
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
PINS = [
 (r"Acts\phase0_lanes\BRIEF_K1.md","0a712445a414d58861b47eaea7606c4df190079bf372bd5adf2a18640916e1e5"),
 (r"Acts\toolkit_review\k1_e1\toolkit_review_k1.json","80f1c133116964d5ac5cb6b0c0bea39a3fcae36d95f919d2638d40227b62133a"),
 (r"Acts\toolkit_review\k1_e1\final_message.md","c96f6855186e23719226045f0cc99e6d7ac7e856c7981d8ec550d09d088e79fa"),
 (r"Acts\toolkit_review\k1_e1\k1_measured.json","7455bf92763fc3b79ddf225fbdaf2bae9cfac442de4f8862d9b54078f878f568"),
 (r"Acts\toolkit_review\k1_e1\k1_strategy.json","28898f4bc1b24d456f0e8b5b2295a458ff08dc4c51727d3c8ae922e9dcb0bfdc"),
 (r"Acts\toolkit_review\k1_e1\k1_numbers.json","c615c5c16d99673d4b10137e97e49a988ae921abc7fc9d380e1f0efcac5c4131"),
 (r"Acts\toolkit_review\k1_e1\k1_findings.json","ece8a8d2b7d4caae63f26be194c395b6ccd99bd0ce21f382110a7df68e852177"),
 (r"Acts\toolkit_review\k1_e1\k1_util.py","6f6de570d5b9df98e42ef4c44eb4f9310478c8d1f80f2e16cb2117ad40acab8f"),
 (r"Acts\toolkit_review\k1_e1\k1_probe.py","fad83a6f8e38dd3a45ef49d11d6b2650c708e4fe5cdc402ab70f4e49c122979b"),
 (r"Acts\toolkit_review\k1_e1\k1_probe2.py","6baec65bd6805e7a8330dbf3fb0b215aab17c9ed168f836e29f2e5ad988372a9"),
 (r"Acts\toolkit_review\k1_e1\k1_measure.py","006ab433bc6eea675187c620a201eda4dfc9756fde83fea4e6c6ce2923b914e5"),
 (r"Acts\toolkit_review\k1_e1\k1_strategy.py","54e30a85b034082d0a2589b67bf9b3c45843a33c73807323cb2df27495a22f3c"),
 (r"Acts\toolkit_review\k1_e1\k1_numbers.py","edc306acba2123bd6d9221aeec953ef7e877548e6d182a963848541b8adef135"),
 (r"Acts\toolkit_review\k1_e1\k1_write.py","df63f0f788109c5ceb0a5147be36df4c9e9677b77fab1aef36eddb646dd808ac"),
 (r"Acts\acts_start_readiness.v1.json","53e07d34e0287001af8ac81c4c942fc7c28b4497ef1a14608e8434ef406dda41"),
 (r"Acts\tools\TOOLKIT.md","725ff6ac99b8fa0db6d909b7464c84fc1aa9ae3ccd4f28845abdcda8f288b3e0"),
 (r"Acts\Acts_rp.txt","ec19d4afc3a3d5b0005afb97d8c3e0d36d25f12f4efa80d5034d5a33a50dbd82"),
 (r"Acts\Acts_sbl.txt","8460ad4a9c9a79e5b68f5fad3b4a3eb961f5fc69fcc4c64f13b2d68911433528"),
 (r"Acts\Acts_web_clean.txt","d7414d13711c5e00a98641491a0802c68c494c6108952864ec226ff8f436da3d"),
 (r"Acts\pmarks_Acts.json","17a662367910d67169866f4c7fcacb11a8341e1a37f2f8f1cf04ebf3e28952d3"),
 (r"Acts\web_greek_offset_map.json","cc2607465e9e523955efee13fa553971f10de4243b906ed52fe32199dbfb7d57"),
 (r"Acts\verse_inventory.json","5c62c3a6e173893ffd80f24971c292e857f20bbbb89a6945887aecac976d3440"),
 (r"Acts\web_greek_verse_check.json","60936de05e7c3aa46191f787044208ee547a873dda78770746eb0e239453cc2a"),
 (r"Acts\Acts_web.usfm","dd2c9cab2078ad801d2d4834138c10ed333838dee0172da511e99d4c9fd65e68"),
 (r"Acts\acts_stage_report.json","cc1b45afb7cebcf254c59424fb27ea9c8b431b9570bff4e24657e860dbda9154"),
 (r"Acts\acts_device_inventory.json","ec3f0a6bc749edc2e74d19c2e2e1c66a56080587050d7cc586735ebe240cd852"),
 (r"Acts\book_strategy_Acts.md","7f3e4ea1516306e12ff614c3bb661f0ed9ec25dfdc48744fe673745b031c8007"),
 (r"Acts\strategy_plan_Acts.json","fadb7d3f04d8fe0b4294bc5da0c32d7609d3a09143599e369b7a65212b122ddd"),
 (r"Acts\_validate_strategy_acts.py","874f3ee8b7104c7978ed8ecbf61a77b23413219565cb120e115abcf2749c9c5d"),
 (r"Acts\tools\acts_lib.py","d0c992866785af40e750ee6c5179f91dd8ab7cc5842f995be326b2a0b9a0525c"),
 (r"..\greek_substrate\tools\greek_lib.py","a0bab9868a824784af2c521ff584bb5079738ed16e5cb72b4f300614b0911dfd"),
 (r"campaign\grader_models.v1.json","cf88544383c707c6e2d87c75829740d696ede0e537403284da0ee84cc239526d"),
 (r"campaign\REVIEWER_CONTINUATION_CONTRACT.v1.md","4577a87363a9dc378bf07d0055b85eac70a3139f9cec97f7bfb22cbdb9ab9d66"),
 (r"..\ERROR_PATTERN_LEDGER.v1.md","0dce5c9798725f9200255667edc4e396664d3aa3fbce7eab573a82f6070ffdc4"),
]
bad = 0
for rel, exp in PINS:
    p = os.path.normpath(os.path.join(SP, rel))
    with open(p, "rb") as f:
        got = hashlib.sha256(f.read()).hexdigest()
    if got != exp:
        bad += 1
        print("MISMATCH", rel, "expected", exp, "got", got)
print("pins", len(PINS), "mismatches", bad)
sys.exit(1 if bad else 0)
