import hashlib, json, os, sys
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
OUT = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_p0\lane_CK1C2"
PINS = """
Rev\\phase0_lanes\\BRIEF_CK1.md 996c64c8eeaab81372e9cfee0e17b68bd5527c5fa0c3382eb61b2bb1e02f7bf5
Rev\\close\\landed\\CK1_e1\\INSTALL_PLAN.md 408dfdd3afaf0406b1d8723fced9de93bf0bc2e3f3d601879e791e755dcb481e
Rev\\close\\landed\\CK1_e1\\close_spec_pairs.json 6062907839d39dfd4ff44b838607f5053f85d77ae57dd629be130a4fec55b96d
Rev\\close\\landed\\CK1_e1\\final_message.md 0043715339dd71e80fac7b93f8e2a517a1b0f448cb7eac3968a4b2a012ea7202
Rev\\close\\landed\\CK1_e1\\install\\Rev\\close\\close_lanes.v1.json 364bed8b1f05a996be3f548787b8638dfd81aed5d8bb13df30a15cf5d8890c89
Rev\\close\\landed\\CK1_e1\\install\\Rev\\close\\close_spec.v1.json a42964288a738fe5180cd73a726bef62e5cca74ce3442cdeabb4a70bdf472cba
Rev\\close\\landed\\CK1_e1\\install\\Rev\\close\\gen_close_evidence_rev.py fbe83b25a145ff30a1febd4537c33b7274ac06d43be5c832325689cdd57720b0
Rev\\close\\landed\\CK1_e1\\install\\Rev\\close\\gen_merged_params_rev.py 3c3bd7be9e05c59d6f40f4ec857113f35c742e702f47da4d506a033d711fe531
Rev\\close\\landed\\CK1_e1\\install\\Rev\\close\\gen_support_sample_rev.py d9cddc2b2a2d765f8cc557de3d13afc6d2815883603a2e25370b1ea569a07e9e
Rev\\close\\landed\\CK1_e1\\install\\Rev\\close\\lane_params.v1.json 9b3969d126841734244730ea61beecd087f19fd40ca1f0d12cb4ae9f1649039f
Rev\\close\\landed\\CK1_e1\\install\\Rev\\review\\BRIEF_CLOSE.template.md 33e5900fafd58b80405218bab107788bfef0ef5dd37ed68fe18f45619bbe3528
Rev\\close\\landed\\CK1_e1\\install\\Rev\\review\\append_close_row_rev.py 5f8a1aab3b64f59782951cdfc8da39928353b0fa68ea0002beec38229da652a6
Rev\\close\\landed\\CK1_e1\\install\\Rev\\review\\build_close_launch_rev.py 460a9bf8463d37562456e2d376c40be5c99ff13c15823dc987da367124aee89e
Rev\\close\\landed\\CK1_e1\\install\\Rev\\review\\task_MERGED_rev_addendum.md 03d96151efc8876a59a75ec36948a793289bf921f7b266ef8b68fbabdf3c4b35
Rev\\close\\landed\\CK1_e1\\report.json e88904430c2fbf9480faa1d75e7bff38e46ca8619135245d7b8f1c577b3cb228
Rev\\close\\landed\\CK1_e1\\shared_tool_patches\\campaign\\close_kit\\make_merged_lanes.py 84149a6d036e7c97f5a8a580c60a35fdc8ccd5f92cb3cd91a08495f7dbbbf7dc
Rev\\close\\landed\\CK1_e1\\shared_tool_patches\\make_merged_lanes.py.diff f5a5aeccb0acf0ff0356ef000310555e474cb996444ef5eb62d83d52baad2e54
Rev\\close\\landed\\CK1_e1\\work\\proof_results.json 7e15c47b4602ef133787cf2f42e7a861f68e2c73b9eeade2c274640b78c0680c
campaign\\close_kit\\README.md 1a85a84274501f8f8a999643bfe49462325ef6d8ba9c033b716cf179855b11a4
campaign\\_close_book.py 0c84ae72c55f7ff1b0e46a406152b854f3395916c022f9126a899754ee2f6f04
campaign\\_make_close_params.py d6037aa2d6444d5687d0e9e0be40b4a3f2ebf05c35ff6e7576490e377ffd3766
campaign\\_build_landed_manifest.py 5dc20c55fa4aee336502fd67f1046e0394d217d83b32144638639bbfd65ac57b
campaign\\gen_fable_end_packet.py 323b6d10003b67485f0a415a586b20e3e3e0f6a927de8eccc5a9286e84c88bcc
campaign\\_test_close_book_gates.py 657afdf6e7ca308e1e5ef2827cd94240b655e15f66f081671f2a0d685f7a42dd
campaign\\_book_close_status_ow12.py efcd309c2ee698f701c506fd68b1fd16acc5e7fe2ea2989633d0ddbb38862b8d
campaign\\grader_models.v3.json 45a45ae1582c098f22979d674f2b479cb23e909cab383eaebbc9cbda20472d41
campaign\\close_kit\\close_kit_lanes.v1.json 05bb9463285ecc79ae717d8dc47a2b25e75b79470f3831b27cc9f4a545679dcb
campaign\\close_kit\\make_close_lanes.py 592b56f9c760651f6b8dc1afb368a8e6b91ba97fbcdd3b215352c6b7bd60122a
campaign\\close_kit\\make_merged_lanes.py a000421cae2615c615ebcc198fc280ab0de019e30d68afae44656a2f49445232
campaign\\close_kit\\add_close_lane.py 709ae22977a8ce4260d311b7aaaa64cb17c4461fa19909593e1b4ecfe2164b7f
campaign\\close_kit\\install_close_outputs.py d6db939c28ecaed5106043f9be57e9333b83e52e5aa6b6f75b800ec8b5fc48a1
campaign\\close_kit\\land_merged_lanes.py 99a777050a69ff3467aa449ba0f8ed4b484a65ac4918934327d70ebcaaaa35f7
campaign\\close_kit\\ruling_duties.py cc84fb64385772f9b6e5845bf1955096c0dd85d2bd0c845884dcfaa216954a95
campaign\\close_kit\\retain_scratch_outputs.py 666f0b90cda84170824c78d5e63d96cf863f4d3be5c5e8740b72d3a6576d0a60
campaign\\close_kit\\build_lf_support_sample.py d087c3111da4b8c39c901773e3d792267142434e1228ced334b8700efdbc7797
campaign\\close_kit\\set_spec_text.py 2bc0095f2a82c42ae0962a68414033733fa805a6cedb1b7e28d3890ad9dc2e2c
campaign\\close_kit\\task_D1.md fc9a9967f6a6a30426b700d933de89e7acdc389b4950644d2bbee5d490d61048
campaign\\close_kit\\task_D2.md 732cd91d25322ae5a44130025862397505d5eb143e2d88cf6b2b035822432480
campaign\\close_kit\\task_D3.md 3406bfae1f4e6e687f1187500c45f7fb3c172a3e622d0e5aaa8bb455867bac33
campaign\\close_kit\\task_D5.md fa5ce1845735b7bab2029ee7c4312279f6cbf760f4d4157df8163116af5f712f
campaign\\close_kit\\task_MERGED.md 1007f1033a23953d1cd7fc76d6ba5077859d7935f09636f3ed94e091fd28cd1f
Rom\\close\\close_kit_install_receipt.v1.json f502af67bf15a29980eba40eb2d0ca04839aeb80e636914ad1e1ddf6415f95cf
Rom\\close\\close_lanes.v1.json 2217846f8d61f112ea124fc47bbe1de64a5872cc0eac1144eca5d05dd09f5ff2
Rom\\close\\lane_params.v1.json b4697bab50fc0fef57dcdaea03fa68edc8b1c47a7bc7a3783936c5fdf767c2bb
Rom\\close\\close_spec.v1.json 7f9e9062ebeecc2594bfc47cd10380b73a1a1474f02d4560ba23e7590b73ed09
Rom\\close\\merged_params.v1.json a3c181b4fa491df8b083ab5ca1a96f3b589decb58fcd0fa545d2e35f54584419
Rom\\close\\merged_texts.v1.json e432ca91b20d7d474e0c7253e6dda0688e0e73997e74c1d1cd8f40feab71c04d
Rom\\close\\close_evidence_inputs.v1.json 9c858535914e2d8f8749d359e963df2d6362719426bb0343ae971b8bcb5f308d
Rom\\close\\gen_close_evidence_rom.py 80329386966ba5640d727a2dd9d561ffd2e56f321178262701145a15c597c0f1
Rom\\close\\gen_merged_params_rom.py 6b81c5d3557e1b68781dce5e3feac72f082440df6aa50638822884d3d37413f9
Rom\\close\\gen_support_sample_rom.py 42cba0a50f81f456ef2d6e0a23012f42cef5895891cc9599e663fbb69ca6c24c
Rom\\close\\gen_reviewed_book_joined.py d2b99d6b32d5f31347c8de887acd6de8d8268dc97f1d8f604efc032910ea2f6c
Rom\\close\\gen_row_id_crosswalk.py fa49fdef2c7454d43cd0367ca2fc49c4d41318a45d2f7440f64b98928d2f7b78
Rom\\review\\BRIEF_CLOSE.template.md 563b98e8a3e2b45ea5a997594e9f4b4b40c14e7de23e94b6614972a14616c736
Rom\\review\\build_close_launch.py 40226569c088b5d926d3b5db167f3de6083e30d161a6537d4c88c88d26a57a87
Rom\\review\\append_close_row.py 23bab64499cc431cf2300d89c1242c10c5c07f33f031998415b0c04cdb4450a3
Rom\\review\\task_MERGED_rom_addendum.md e36d5d497acce153307dd9a377ce051d97008d63b4d8fc11c1a0da33f788edc4
Rom\\review\\cwo_sweep_rom.py 028a734f4c4b9eddfb177a5b0e0ae002330f14f807df81ef619b937fcd250c8b
Rom\\review\\gen_rom_boss_audit.py ec75d038f6b8b08c3bbd47e906795ad879318e7ffe8da53a616a130db4d8d661
Rom\\fable_end_review\\gen_routed_items_rom.py 7e6675002250b9e29e10d847cab39b4296b6b3da7f286a95ec37b724f2236449
Rev\\rows_v1_final.manifest.json 172a910fa9546dc95edc442c30307e1b4eed14edf2443df67cb752349354fbc1
Rev\\review\\rev_boss_audit.v1.json 02c88cabc159176f6329dfd2125397616299a803ee98f463f3ed0f6219e8395f
Rev\\fable_end_review\\routed_items.v1.jsonl 473a4570ee653be440844bdf4790c5e6dd26893ae8f87b0200ba5108e68a3ff1
Rev\\close\\close_spec.v1.json bbc4dff87b8a4901bd29376a831496bb19efbd9dd26836618ba7f032f576020f
Rev\\close\\close_params.v1.json 5c43eb737068f98249f1ccec3df57c3fa20efb862b1d836a94e57eccf8dbc806
Rev\\close\\gen_reviewed_book_joined_rev.py 8215604400042a3d857d14b0ebaef4d33256ff642da23992f1f5851fdeeb268e
Rev\\close\\gen_row_id_crosswalk_rev.py 771887dbbf4baac570b35ab9949134a1133609c324d2b48423fc8f37c3015696
Rev\\book_strategy_Rev.md 7902ee4a24f0436bd200117607fee75a76da516f5a27877694ba92dc1fbc5faf
Rev\\review\\rev_review_attempt_receipts.jsonl a99a27a59dbda9e2ae035e5b9975a316547befded6037b9f14574bbc16e7aa30
Rev\\rows_v1_final.jsonl 567d58477692f337239eb96ab5864963f365734b03767f16fdc459b9ecf442f7
..\\ERROR_PATTERN_LEDGER.v1.md effb9fef887221d3537b273151e62a9f21ce73861658a25c3d980c8b3be14419
Rev\\phase0_lanes\\build_launch.py 80553e7a1bb5cda31dbd194b5831a44e30b087adfa087ae0ab7670fe85a50370
campaign\\_launch_message_check.py 078e653b858a07a3f669ffd59e436e3ba73b556bd3e49910f3d8a3624689aa69
campaign\\m8_execution_efficiency.py c9262474f94bdb0eefa274e4e606856e94feeb45e5caaab71a549f737ede27a2
Rev\\review\\landed\\lens_L1_W1.json 0601a34188427aecc4699fb46543b8e88d38b9b9401a846e347022d2a081e827
Rev\\review\\landed\\lens_L1F_W1.json 8d04aa171a7a92108a4e9df8215dc4b3e9a3e51574bc11e8ce2f00fac3abe502
Rev\\close\\reviewed_book_changes.v1.json 520546b53591f12cec85aee9e46c8949280f53473930f10346cbe67732e16f6c
Rev\\review\\landed\\fixup_W3_changes.json 87c55c81fd92933afe3e54a9158f5cc16c52ddee5135ce12a716d72f38ef8508
Rev\\review\\landed\\fixup_W5_changes.json 12c6404b490f18d92589feede2006df67fc8d1afdc226a512124afa5d7a310ee
Rev\\review\\landed\\ruling_PB_W1.json 877e7dc6d00c1d5e84a275abeef02c2619a7842897b38a24775be8b597b1212f
Rev\\review\\coverage\\ruling_WBQ1.json 6181bed52cacfdc44aec20858ba410be2dc278a773ece4e88e4f58fcd259b5d8
Rev\\review\\coverage\\ruling_WBC.json 471b15236c959f1526ac399e64dc14d9c2c1beb6d38c502876c9931a6b4e8fdf
Rev\\review\\coverage\\confirm_WBF.json e1d909abb22fd3aea0e43e9c612c58a6c1b5357bf8a79b4d7ea5e53047302926
Rev\\review\\coverage\\confirm_WBF_followup.json 27201e9a113aa1e41cb7f8f729a86035904f611c86538e2941862aa940d8b75f
campaign\\REVIEWER_CONTINUATION_CONTRACT.v1.md 4577a87363a9dc378bf07d0055b85eac70a3139f9cec97f7bfb22cbdb9ab9d66
"""
rows = []
for line in PINS.strip().splitlines():
    rel, sha = line.rsplit(" ", 1)
    p = os.path.normpath(os.path.join(SP, rel))
    try:
        b = open(p, "rb").read()
    except Exception as e:
        rows.append({"path": rel, "pinned": sha, "ok": False, "error": repr(e)})
        continue
    raw = hashlib.sha256(b).hexdigest()
    lf = hashlib.sha256(b.replace(b"\r\n", b"\n")).hexdigest()
    rows.append({"path": rel, "pinned": sha, "raw": raw, "ok": raw == sha, "lf_ok": lf == sha,
                 "crlf_count": b.count(b"\r\n"), "lines": b.count(b"\n")})
os.makedirs(os.path.join(OUT, "work"), exist_ok=True)
json.dump(rows, open(os.path.join(OUT, "work", "inputs_verified.json"), "w"), indent=1)
bad = [r for r in rows if not r["ok"]]
print("total", len(rows), "ok", len(rows) - len(bad))
for r in bad:
    print("MISMATCH", r)
for r in rows:
    if r.get("crlf_count"):
        print("CRLF", r["path"], r["crlf_count"])
