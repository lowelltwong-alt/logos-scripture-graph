# REVELATION CLOSE - LANE CK1B: THE BOSS RULING ON THE CLOSE-KIT PORT CK1 AND ITS TWO CHECKS (Fable BOSS, OW-42, OW-44)

Attempt `rev_close_kit_boss_ck1b_a1`. An Opus build lane (CK1) ported Romans' close kit to Revelation in a scratch
mirror: 10 install files, a shared-tool patch, a close-spec revision and an install plan. Its outputs and its brief are
pinned below, filed under `Rev/close/landed/CK1_e1/`. Two blind lanes then checked it on the same brief, as OW-44 rule 1
requires: CK1C1 on Fable and CK1C2 on Opus. Each read the port against Romans' files and ran it in its own mirror. Their
outputs are pinned below, filed under `Rev/close/landed/CK1C1_e1/` and `Rev/close/landed/CK1C2_e1/`.

Under OW-42 and OW-44 rule 2 you are the BOSS. The orchestrator does not rule. It applies what you rule, by guarded
edits, and byte-verifies the result. Your ruling decides whether CK1's files are installed as they are, installed with
your corrections, or sent back for rework.

## Already decided: apply these, do not re-rule them

The coordinating session ruled on CK1's own twelve decisions. Its record, quoted word for word: "CK1 decisions:
support-sample frame = 47 rows both first lenses read (sample 10; 4 L1-only rows listed outside the frame); ITEM25_ROWS
keep 84; E7 = DUTY: W5-001/W5-002 in ITEM25_ROWS + named question for the merged blind pair (Fable+Opus) = the blind
confirmation (record readers are not blind); make_merged_lanes.py patch to me; Rev twin of NQ-9 added."

It also ruled that the close spec changes in ONE edit: CK1's two close-spec pairs, plus `CARRIER_REL` set to
`campaign/grader_models.v4.json` and `CARRIER_GEN_REL` set to `campaign/gen_grader_models_v4.py`. Both are installed
and pinned below; the closer pinned below already reads their per-lane model map. The coordinator installs the
`make_merged_lanes.py` patch itself. The WEB-quote gate (5 flags) is fixed separately, by an orchestrator byte fix of two
rows and a Fable confirm lane. It is not this lane's to fix, and no kit file may weaken that gate.

## Your method: adjudication by evidence

1. List every finding either check lane raised, and every point where they disagree or where one found what the other
   did not. Rule each UPHELD or DISMISSED, with your reason. Where the evidence does not settle it, measure it yourself
   with a short script in a mirror, and say that you did. Never rule by majority or by which lane sounds surer.
2. For each UPHELD finding, give the remedy as an EXACT correction to one of CK1's files. Each correction is a find
   and replace that is unique in that file. A correction to INSTALL_PLAN.md may rewrite a whole step.
3. Also give exact corrections that carry out the decided items above where they change CK1's files:
   - the support frame and its 4 excluded rows, each listed by id with the reason;
   - W5-001 and W5-002 in ITEM25_ROWS, and a named question by which the merged blind pair grades their prose;
   - the NQ-9 twin: a question pinning `Rev/disputes.json` and Revelation's decision index;
   - the close-spec edit.
   Each named question's text is yours to write. Write it as a question a blind grader can answer from the pinned
   rows.
4. Apply all corrections in order, in your mirror. Then:
   - rerun every changed generator twice: the outputs must be byte-identical;
   - rebuild the four dry briefs: each must pass the pin check and the launch-message check on its own ruled model;
   - rerun the closer's dry run: no gate the uncorrected port met may become unmet.
   Report each result.
5. Judge the check lanes (OW-42 makes Fable check its subagents). Did each do what its brief asked? Is anything
   material checked by neither? A gap you find is yours to close or to name.
6. Give one ruling for CK1: `ACCEPT`, `ACCEPT_WITH_CORRECTIONS` or `REWORK`.

`SP` below is `C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable`. `M8` is `C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable`. Your output directory, `OUT`, is `C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_p0\lane_CK1B`.

M8-EFFICIENCY-V1
EFFICIENCY-CONTRACT: C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\campaign\REVIEWER_CONTINUATION_CONTRACT.v1.md sha256 4577a87363a9dc378bf07d0055b85eac70a3139f9cec97f7bfb22cbdb9ab9d66
Save each complete bounded review unit and exact next cursor in your authorized OUT; partial output is not acceptance. Preserve the unchanged legacy final deliverable contract.
EFFICIENCY-OUT: C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_p0\lane_CK1B


## Your authority, and what is not yours (OW-11, OW-36, OW-42)

You write in `OUT`, and nowhere else. You never:
- commit, push, merge, clean or prune;
- run git;
- write receipts or touch any registry;
- modify, re-serialise, re-generate or run any pinned file in SP.

Build your mirror under `OUT\mirror\M8\sp_durable`:
- copy from the pins whose use line says to copy them, and from the files that CK1's `work/proof_results.json`
  'copied' list names, by those exact paths;
- verify each copy's digest;
- run tools only there.
Set `PYTHONUTF8=1` for anything that prints Greek. Your scripts live in `OUT` and run from there with `python -B`. They
open pinned files read-only, by exact path. Never print a whole file of rows; print counts and short slices.

## Budget

About 70 tool calls.

## Pinned inputs

| input | sha256 |
|---|---|
| `SP\Rev\phase0_lanes\BRIEF_CK1.md` | `996c64c8eeaab81372e9cfee0e17b68bd5527c5fa0c3382eb61b2bb1e02f7bf5` |
| `SP\Rev\close\landed\CK1_e1\INSTALL_PLAN.md` | `408dfdd3afaf0406b1d8723fced9de93bf0bc2e3f3d601879e791e755dcb481e` |
| `SP\Rev\close\landed\CK1_e1\close_spec_pairs.json` | `6062907839d39dfd4ff44b838607f5053f85d77ae57dd629be130a4fec55b96d` |
| `SP\Rev\close\landed\CK1_e1\final_message.md` | `0043715339dd71e80fac7b93f8e2a517a1b0f448cb7eac3968a4b2a012ea7202` |
| `SP\Rev\close\landed\CK1_e1\install\Rev\close\close_lanes.v1.json` | `364bed8b1f05a996be3f548787b8638dfd81aed5d8bb13df30a15cf5d8890c89` |
| `SP\Rev\close\landed\CK1_e1\install\Rev\close\close_spec.v1.json` | `a42964288a738fe5180cd73a726bef62e5cca74ce3442cdeabb4a70bdf472cba` |
| `SP\Rev\close\landed\CK1_e1\install\Rev\close\gen_close_evidence_rev.py` | `fbe83b25a145ff30a1febd4537c33b7274ac06d43be5c832325689cdd57720b0` |
| `SP\Rev\close\landed\CK1_e1\install\Rev\close\gen_merged_params_rev.py` | `3c3bd7be9e05c59d6f40f4ec857113f35c742e702f47da4d506a033d711fe531` |
| `SP\Rev\close\landed\CK1_e1\install\Rev\close\gen_support_sample_rev.py` | `d9cddc2b2a2d765f8cc557de3d13afc6d2815883603a2e25370b1ea569a07e9e` |
| `SP\Rev\close\landed\CK1_e1\install\Rev\close\lane_params.v1.json` | `9b3969d126841734244730ea61beecd087f19fd40ca1f0d12cb4ae9f1649039f` |
| `SP\Rev\close\landed\CK1_e1\install\Rev\review\BRIEF_CLOSE.template.md` | `33e5900fafd58b80405218bab107788bfef0ef5dd37ed68fe18f45619bbe3528` |
| `SP\Rev\close\landed\CK1_e1\install\Rev\review\append_close_row_rev.py` | `5f8a1aab3b64f59782951cdfc8da39928353b0fa68ea0002beec38229da652a6` |
| `SP\Rev\close\landed\CK1_e1\install\Rev\review\build_close_launch_rev.py` | `460a9bf8463d37562456e2d376c40be5c99ff13c15823dc987da367124aee89e` |
| `SP\Rev\close\landed\CK1_e1\install\Rev\review\task_MERGED_rev_addendum.md` | `03d96151efc8876a59a75ec36948a793289bf921f7b266ef8b68fbabdf3c4b35` |
| `SP\Rev\close\landed\CK1_e1\report.json` | `e88904430c2fbf9480faa1d75e7bff38e46ca8619135245d7b8f1c577b3cb228` |
| `SP\Rev\close\landed\CK1_e1\shared_tool_patches\campaign\close_kit\make_merged_lanes.py` | `84149a6d036e7c97f5a8a580c60a35fdc8ccd5f92cb3cd91a08495f7dbbbf7dc` |
| `SP\Rev\close\landed\CK1_e1\shared_tool_patches\make_merged_lanes.py.diff` | `f5a5aeccb0acf0ff0356ef000310555e474cb996444ef5eb62d83d52baad2e54` |
| `SP\Rev\close\landed\CK1_e1\work\proof_results.json` | `7e15c47b4602ef133787cf2f42e7a861f68e2c73b9eeade2c274640b78c0680c` |
| `SP\campaign\close_kit\README.md` | `1a85a84274501f8f8a999643bfe49462325ef6d8ba9c033b716cf179855b11a4` |
| `SP\campaign\_close_book.py` | `0c84ae72c55f7ff1b0e46a406152b854f3395916c022f9126a899754ee2f6f04` |
| `SP\campaign\_make_close_params.py` | `d6037aa2d6444d5687d0e9e0be40b4a3f2ebf05c35ff6e7576490e377ffd3766` |
| `SP\campaign\_build_landed_manifest.py` | `5dc20c55fa4aee336502fd67f1046e0394d217d83b32144638639bbfd65ac57b` |
| `SP\campaign\gen_fable_end_packet.py` | `323b6d10003b67485f0a415a586b20e3e3e0f6a927de8eccc5a9286e84c88bcc` |
| `SP\campaign\_test_close_book_gates.py` | `657afdf6e7ca308e1e5ef2827cd94240b655e15f66f081671f2a0d685f7a42dd` |
| `SP\campaign\_book_close_status_ow12.py` | `efcd309c2ee698f701c506fd68b1fd16acc5e7fe2ea2989633d0ddbb38862b8d` |
| `SP\campaign\grader_models.v3.json` | `45a45ae1582c098f22979d674f2b479cb23e909cab383eaebbc9cbda20472d41` |
| `SP\campaign\close_kit\close_kit_lanes.v1.json` | `05bb9463285ecc79ae717d8dc47a2b25e75b79470f3831b27cc9f4a545679dcb` |
| `SP\campaign\close_kit\make_close_lanes.py` | `592b56f9c760651f6b8dc1afb368a8e6b91ba97fbcdd3b215352c6b7bd60122a` |
| `SP\campaign\close_kit\make_merged_lanes.py` | `84149a6d036e7c97f5a8a580c60a35fdc8ccd5f92cb3cd91a08495f7dbbbf7dc` |
| `SP\campaign\close_kit\add_close_lane.py` | `709ae22977a8ce4260d311b7aaaa64cb17c4461fa19909593e1b4ecfe2164b7f` |
| `SP\campaign\close_kit\install_close_outputs.py` | `d6db939c28ecaed5106043f9be57e9333b83e52e5aa6b6f75b800ec8b5fc48a1` |
| `SP\campaign\close_kit\land_merged_lanes.py` | `99a777050a69ff3467aa449ba0f8ed4b484a65ac4918934327d70ebcaaaa35f7` |
| `SP\campaign\close_kit\ruling_duties.py` | `cc84fb64385772f9b6e5845bf1955096c0dd85d2bd0c845884dcfaa216954a95` |
| `SP\campaign\close_kit\retain_scratch_outputs.py` | `666f0b90cda84170824c78d5e63d96cf863f4d3be5c5e8740b72d3a6576d0a60` |
| `SP\campaign\close_kit\build_lf_support_sample.py` | `d087c3111da4b8c39c901773e3d792267142434e1228ced334b8700efdbc7797` |
| `SP\campaign\close_kit\set_spec_text.py` | `2bc0095f2a82c42ae0962a68414033733fa805a6cedb1b7e28d3890ad9dc2e2c` |
| `SP\campaign\close_kit\task_D1.md` | `fc9a9967f6a6a30426b700d933de89e7acdc389b4950644d2bbee5d490d61048` |
| `SP\campaign\close_kit\task_D2.md` | `732cd91d25322ae5a44130025862397505d5eb143e2d88cf6b2b035822432480` |
| `SP\campaign\close_kit\task_D3.md` | `3406bfae1f4e6e687f1187500c45f7fb3c172a3e622d0e5aaa8bb455867bac33` |
| `SP\campaign\close_kit\task_D5.md` | `fa5ce1845735b7bab2029ee7c4312279f6cbf760f4d4157df8163116af5f712f` |
| `SP\campaign\close_kit\task_MERGED.md` | `1007f1033a23953d1cd7fc76d6ba5077859d7935f09636f3ed94e091fd28cd1f` |
| `SP\Rom\close\close_kit_install_receipt.v1.json` | `f502af67bf15a29980eba40eb2d0ca04839aeb80e636914ad1e1ddf6415f95cf` |
| `SP\Rom\close\close_lanes.v1.json` | `2217846f8d61f112ea124fc47bbe1de64a5872cc0eac1144eca5d05dd09f5ff2` |
| `SP\Rom\close\lane_params.v1.json` | `b4697bab50fc0fef57dcdaea03fa68edc8b1c47a7bc7a3783936c5fdf767c2bb` |
| `SP\Rom\close\close_spec.v1.json` | `7f9e9062ebeecc2594bfc47cd10380b73a1a1474f02d4560ba23e7590b73ed09` |
| `SP\Rom\close\merged_params.v1.json` | `a3c181b4fa491df8b083ab5ca1a96f3b589decb58fcd0fa545d2e35f54584419` |
| `SP\Rom\close\merged_texts.v1.json` | `e432ca91b20d7d474e0c7253e6dda0688e0e73997e74c1d1cd8f40feab71c04d` |
| `SP\Rom\close\close_evidence_inputs.v1.json` | `9c858535914e2d8f8749d359e963df2d6362719426bb0343ae971b8bcb5f308d` |
| `SP\Rom\close\gen_close_evidence_rom.py` | `80329386966ba5640d727a2dd9d561ffd2e56f321178262701145a15c597c0f1` |
| `SP\Rom\close\gen_merged_params_rom.py` | `6b81c5d3557e1b68781dce5e3feac72f082440df6aa50638822884d3d37413f9` |
| `SP\Rom\close\gen_support_sample_rom.py` | `42cba0a50f81f456ef2d6e0a23012f42cef5895891cc9599e663fbb69ca6c24c` |
| `SP\Rom\close\gen_reviewed_book_joined.py` | `d2b99d6b32d5f31347c8de887acd6de8d8268dc97f1d8f604efc032910ea2f6c` |
| `SP\Rom\close\gen_row_id_crosswalk.py` | `fa49fdef2c7454d43cd0367ca2fc49c4d41318a45d2f7440f64b98928d2f7b78` |
| `SP\Rom\review\BRIEF_CLOSE.template.md` | `563b98e8a3e2b45ea5a997594e9f4b4b40c14e7de23e94b6614972a14616c736` |
| `SP\Rom\review\build_close_launch.py` | `40226569c088b5d926d3b5db167f3de6083e30d161a6537d4c88c88d26a57a87` |
| `SP\Rom\review\append_close_row.py` | `23bab64499cc431cf2300d89c1242c10c5c07f33f031998415b0c04cdb4450a3` |
| `SP\Rom\review\task_MERGED_rom_addendum.md` | `e36d5d497acce153307dd9a377ce051d97008d63b4d8fc11c1a0da33f788edc4` |
| `SP\Rom\review\cwo_sweep_rom.py` | `028a734f4c4b9eddfb177a5b0e0ae002330f14f807df81ef619b937fcd250c8b` |
| `SP\Rom\review\gen_rom_boss_audit.py` | `ec75d038f6b8b08c3bbd47e906795ad879318e7ffe8da53a616a130db4d8d661` |
| `SP\Rom\fable_end_review\gen_routed_items_rom.py` | `7e6675002250b9e29e10d847cab39b4296b6b3da7f286a95ec37b724f2236449` |
| `SP\Rev\rows_v1_final.manifest.json` | `172a910fa9546dc95edc442c30307e1b4eed14edf2443df67cb752349354fbc1` |
| `SP\Rev\review\rev_boss_audit.v1.json` | `02c88cabc159176f6329dfd2125397616299a803ee98f463f3ed0f6219e8395f` |
| `SP\Rev\fable_end_review\routed_items.v1.jsonl` | `473a4570ee653be440844bdf4790c5e6dd26893ae8f87b0200ba5108e68a3ff1` |
| `SP\Rev\close\close_spec.v1.json` | `bbc4dff87b8a4901bd29376a831496bb19efbd9dd26836618ba7f032f576020f` |
| `SP\Rev\close\close_params.v1.json` | `5c43eb737068f98249f1ccec3df57c3fa20efb862b1d836a94e57eccf8dbc806` |
| `SP\Rev\close\gen_reviewed_book_joined_rev.py` | `8215604400042a3d857d14b0ebaef4d33256ff642da23992f1f5851fdeeb268e` |
| `SP\Rev\close\gen_row_id_crosswalk_rev.py` | `771887dbbf4baac570b35ab9949134a1133609c324d2b48423fc8f37c3015696` |
| `SP\Rev\book_strategy_Rev.md` | `7902ee4a24f0436bd200117607fee75a76da516f5a27877694ba92dc1fbc5faf` |
| `SP\Rev\review\rev_review_attempt_receipts.jsonl` | `a99a27a59dbda9e2ae035e5b9975a316547befded6037b9f14574bbc16e7aa30` |
| `SP\Rev\rows_v1_final.jsonl` | `567d58477692f337239eb96ab5864963f365734b03767f16fdc459b9ecf442f7` |
| `SP\..\ERROR_PATTERN_LEDGER.v1.md` | `effb9fef887221d3537b273151e62a9f21ce73861658a25c3d980c8b3be14419` |
| `SP\Rev\phase0_lanes\build_launch.py` | `6c7758879db2be4db5836aad8d57b1badd9fe302d938b5527c314fc17d339891` |
| `SP\campaign\_launch_message_check.py` | `078e653b858a07a3f669ffd59e436e3ba73b556bd3e49910f3d8a3624689aa69` |
| `SP\campaign\m8_execution_efficiency.py` | `c9262474f94bdb0eefa274e4e606856e94feeb45e5caaab71a549f737ede27a2` |
| `SP\Rev\review\landed\lens_L1_W1.json` | `0601a34188427aecc4699fb46543b8e88d38b9b9401a846e347022d2a081e827` |
| `SP\Rev\review\landed\lens_L1F_W1.json` | `8d04aa171a7a92108a4e9df8215dc4b3e9a3e51574bc11e8ce2f00fac3abe502` |
| `SP\Rev\close\reviewed_book_changes.v1.json` | `520546b53591f12cec85aee9e46c8949280f53473930f10346cbe67732e16f6c` |
| `SP\Rev\review\landed\fixup_W3_changes.json` | `87c55c81fd92933afe3e54a9158f5cc16c52ddee5135ce12a716d72f38ef8508` |
| `SP\Rev\review\landed\fixup_W5_changes.json` | `12c6404b490f18d92589feede2006df67fc8d1afdc226a512124afa5d7a310ee` |
| `SP\Rev\review\landed\ruling_PB_W1.json` | `877e7dc6d00c1d5e84a275abeef02c2619a7842897b38a24775be8b597b1212f` |
| `SP\Rev\review\coverage\ruling_WBQ1.json` | `6181bed52cacfdc44aec20858ba410be2dc278a773ece4e88e4f58fcd259b5d8` |
| `SP\Rev\review\coverage\ruling_WBC.json` | `471b15236c959f1526ac399e64dc14d9c2c1beb6d38c502876c9931a6b4e8fdf` |
| `SP\Rev\review\coverage\confirm_WBF.json` | `e1d909abb22fd3aea0e43e9c612c58a6c1b5357bf8a79b4d7ea5e53047302926` |
| `SP\Rev\review\coverage\confirm_WBF_followup.json` | `27201e9a113aa1e41cb7f8f729a86035904f611c86538e2941862aa940d8b75f` |
| `SP\Rev\close\landed\CK1C1_e1\check.json` | `d9a649c5a49f533d9d9a41b271b1e5dca6ea07c3e1e7f12a95379e24e1b9c3c4` |
| `SP\Rev\close\landed\CK1C1_e1\delta_01_static_read.json` | `312e9b5ad9dc0aba968e550248dc3f0d53c5ec9400c170f5a3864486d669058d` |
| `SP\Rev\close\landed\CK1C1_e1\delta_02_mirror_and_verdict.json` | `6605d59bdc205d7be0b671eff795bee2ff507526e38d36dac55ad103b222e8d8` |
| `SP\Rev\close\landed\CK1C1_e1\final_message.md` | `53b70fc2fe366bb0ddc408a3680d94438fd6dd3f4e17b75c1645bb3a8a4228d6` |
| `SP\Rev\close\landed\CK1C1_e1\work\facts.json` | `69b511065f1ea3c4c31f80919a1a28fceda82a1a20846402d3dae68e55b5aa60` |
| `SP\Rev\close\landed\CK1C1_e1\work\mirror_results.json` | `497b5c7c2f308797e0d418352ed33a6dbd280e59d22be01e35e8884a5464d668` |
| `SP\Rev\close\landed\CK1C1_e1\work\Rev__close__close_lanes.v1.json.diff` | `69cc9c21d57ff45ec36e9cc40a71550cff4494b1c4922e5de91c73daeecf9aab` |
| `SP\Rev\close\landed\CK1C1_e1\work\Rev__close__close_spec.v1.json.diff` | `1022779d40982972384329a3988e1e4faad029a01cfa99356e4362e7e5bd133f` |
| `SP\Rev\close\landed\CK1C1_e1\work\Rev__close__gen_close_evidence_rev.py.diff` | `fb0e36710dc770a28df4a31650706eb9468726d3ae4086d7fc9df2f0547cc5ea` |
| `SP\Rev\close\landed\CK1C1_e1\work\Rev__close__gen_merged_params_rev.py.diff` | `8ba0a817799683b6b822326add3ac050e8d3f9f4904c87e94d02a5311490eefd` |
| `SP\Rev\close\landed\CK1C1_e1\work\Rev__close__gen_support_sample_rev.py.diff` | `f29fbc02b06dbd618cce4eca3bcf3bcf8c7e12cb447d675ceddc51adf645f2c5` |
| `SP\Rev\close\landed\CK1C1_e1\work\Rev__close__lane_params.v1.json.diff` | `0252a63e223a23cb59f56a908e2ae37a6163117273a6aa36f1403e94df928342` |
| `SP\Rev\close\landed\CK1C1_e1\work\Rev__review__append_close_row_rev.py.diff` | `b46d12f124a61c39b7fcc9a058d009554a45a66a4b2da409d7a655f883d6ba79` |
| `SP\Rev\close\landed\CK1C1_e1\work\Rev__review__BRIEF_CLOSE.template.md.diff` | `7b0f9e7c8c51a3689a1de622a705c668d358b4480ae9aec167ce2d73da399df0` |
| `SP\Rev\close\landed\CK1C1_e1\work\Rev__review__build_close_launch_rev.py.diff` | `432527e499166ea9489cd1d73bd3af094c246cf443ec6a709cc53e326edecc45` |
| `SP\Rev\close\landed\CK1C1_e1\work\Rev__review__task_MERGED_rev_addendum.md.diff` | `5915506991c63f56d53b8e6eebac3878de0552a0602a2434da18e27bb0257e72` |
| `SP\Rev\close\landed\CK1C2_e1\check.json` | `94c95b9e98230b700fb5aba598f7b4e1f8c11b03ff9715fa73078f76cc365d60` |
| `SP\Rev\close\landed\CK1C2_e1\final_message.md` | `6e6f90d9fe721a4becbdf9c21b82f0695ae343ddb5ef9230d516297e08757bb1` |
| `SP\Rev\close\landed\CK1C2_e1\work\diffs\append_close_row_rev.py.diff` | `b501a43989ad0d05719002f7f40ca12a328b17fb97f0460e601292114b461adf` |
| `SP\Rev\close\landed\CK1C2_e1\work\diffs\BRIEF_CLOSE.template.md.diff` | `d0ae23bfb5612a47c043d54e84127e268fd6574cb357fa3c2db4c1c2a4f793dc` |
| `SP\Rev\close\landed\CK1C2_e1\work\diffs\build_close_launch_rev.py.diff` | `708021a288ae84909270a847f75a721e0ca5873a8802094d9f370e90202de5ec` |
| `SP\Rev\close\landed\CK1C2_e1\work\diffs\close_lanes.v1.json.diff` | `e7f87df073f9ea0156a3b03834d2998bc1be2601e5ae203a7f98c4caf8fb95cb` |
| `SP\Rev\close\landed\CK1C2_e1\work\diffs\close_spec.v1.json.diff` | `8462e76ec02fddf5710855448337a96cd770a4539896bc0ac50d143bc2857702` |
| `SP\Rev\close\landed\CK1C2_e1\work\diffs\gen_close_evidence_rev.py.diff` | `f2f7d3222f7121c83bcb39058c61db9070e63f3002685360296488a427ec6224` |
| `SP\Rev\close\landed\CK1C2_e1\work\diffs\gen_merged_params_rev.py.diff` | `df2bef04bdb2d79f06d520b86ceeba5e56b2816c584c658036bf32c3592233ec` |
| `SP\Rev\close\landed\CK1C2_e1\work\diffs\gen_support_sample_rev.py.diff` | `2c4199ee14e718172e83e96e3c9397f5e62d0ce003de78bc25bac317d1e58151` |
| `SP\Rev\close\landed\CK1C2_e1\work\diffs\lane_params.v1.json.diff` | `1732d564a33c99aa35b43368e9d91beff498ea371f868bd6d08d56fb9497114d` |
| `SP\Rev\close\landed\CK1C2_e1\work\diffs\make_merged_lanes.py.diff` | `d440f801d327cfedf0088c0fd0c0c5158836babf46182e2ee280d6151c3b4b0f` |
| `SP\Rev\close\landed\CK1C2_e1\work\diffs\task_MERGED_rev_addendum.md.diff` | `4eb6237f47f56104f85f1a9a7cc5cb17f72736b4a4b0d7fdc4309b5c13a0959a` |
| `SP\Rev\close\landed\CK1C2_e1\work\facts.json` | `f0555513c0e71dda864e92481fef8b88babe39b631110dcf2b0928cc7e079045` |
| `SP\Rev\close\landed\CK1C2_e1\work\refusals.json` | `58e6fb0da31e8164df87e68a8f5c12612dfdab7f949f3cdc94568e84f51cf029` |
| `SP\campaign\grader_models.v4.json` | `0213047adbfd30215817d0fba4e106944d6cf91ded147edcb900079d2ab69435` |
| `SP\campaign\gen_grader_models_v4.py` | `a401fd91a4387551d340ea5dd088d3d954bdadb0a4ab73a453c9db78a60d8d99` |
| `SP\Rom\review\build_review_launch.py` | `6270c484b75d1273d998fd6bc42e67d78a07e9ae5854dad6a1be7992a1240797` |
| `SP\campaign\REVIEWER_CONTINUATION_CONTRACT.v1.md` | `4577a87363a9dc378bf07d0055b85eac70a3139f9cec97f7bfb22cbdb9ab9d66` |

How you may use each input:

- `SP\Rev\phase0_lanes\BRIEF_CK1.md`: READ whole, first. The brief CK1 worked under.
- `SP\Rev\close\landed\CK1_e1\INSTALL_PLAN.md`: READ whole. CK1's output: INSTALL_PLAN.md.
- `SP\Rev\close\landed\CK1_e1\close_spec_pairs.json`: READ whole. CK1's output: close_spec_pairs.json.
- `SP\Rev\close\landed\CK1_e1\final_message.md`: READ whole. CK1's output: final_message.md.
- `SP\Rev\close\landed\CK1_e1\install\Rev\close\close_lanes.v1.json`: READ in ranges; copy into your mirror at its install path. CK1's output: install/Rev/close/close_lanes.v1.json.
- `SP\Rev\close\landed\CK1_e1\install\Rev\close\close_spec.v1.json`: READ in ranges; copy into your mirror at its install path. CK1's output: install/Rev/close/close_spec.v1.json.
- `SP\Rev\close\landed\CK1_e1\install\Rev\close\gen_close_evidence_rev.py`: READ in ranges; copy into your mirror at its install path. CK1's output: install/Rev/close/gen_close_evidence_rev.py.
- `SP\Rev\close\landed\CK1_e1\install\Rev\close\gen_merged_params_rev.py`: READ in ranges; copy into your mirror at its install path. CK1's output: install/Rev/close/gen_merged_params_rev.py.
- `SP\Rev\close\landed\CK1_e1\install\Rev\close\gen_support_sample_rev.py`: READ in ranges; copy into your mirror at its install path. CK1's output: install/Rev/close/gen_support_sample_rev.py.
- `SP\Rev\close\landed\CK1_e1\install\Rev\close\lane_params.v1.json`: READ in ranges; copy into your mirror at its install path. CK1's output: install/Rev/close/lane_params.v1.json.
- `SP\Rev\close\landed\CK1_e1\install\Rev\review\BRIEF_CLOSE.template.md`: READ in ranges; copy into your mirror at its install path. CK1's output: install/Rev/review/BRIEF_CLOSE.template.md.
- `SP\Rev\close\landed\CK1_e1\install\Rev\review\append_close_row_rev.py`: READ in ranges; copy into your mirror at its install path. CK1's output: install/Rev/review/append_close_row_rev.py.
- `SP\Rev\close\landed\CK1_e1\install\Rev\review\build_close_launch_rev.py`: READ in ranges; copy into your mirror at its install path. CK1's output: install/Rev/review/build_close_launch_rev.py.
- `SP\Rev\close\landed\CK1_e1\install\Rev\review\task_MERGED_rev_addendum.md`: READ in ranges; copy into your mirror at its install path. CK1's output: install/Rev/review/task_MERGED_rev_addendum.md.
- `SP\Rev\close\landed\CK1_e1\report.json`: READ whole. CK1's output: report.json.
- `SP\Rev\close\landed\CK1_e1\shared_tool_patches\campaign\close_kit\make_merged_lanes.py`: READ in ranges. CK1's output: shared_tool_patches/campaign/close_kit/make_merged_lanes.py.
- `SP\Rev\close\landed\CK1_e1\shared_tool_patches\make_merged_lanes.py.diff`: READ in ranges. CK1's output: shared_tool_patches/make_merged_lanes.py.diff.
- `SP\Rev\close\landed\CK1_e1\work\proof_results.json`: READ in ranges; its 'copied' list names the files CK1 copied into its mirror, by path and digest: you may copy the same files by those exact paths. CK1's output: work/proof_results.json.
- `SP\campaign\close_kit\README.md`: READ whole. The order of a close.
- `SP\campaign\_close_book.py`: READ whole; RUN only on mirror copies. The closer.
- `SP\campaign\_make_close_params.py`: READ in ranges; RUN only on mirror copies. The parameter maker.
- `SP\campaign\_build_landed_manifest.py`: READ in ranges; RUN only on mirror copies. The landed-outputs manifest builder.
- `SP\campaign\gen_fable_end_packet.py`: READ in ranges; RUN only on mirror copies. The end-review packet generator.
- `SP\campaign\_test_close_book_gates.py`: READ in ranges; RUN only on mirror copies. The closer's gate tests.
- `SP\campaign\_book_close_status_ow12.py`: READ in ranges; RUN only on mirror copies. The close status report.
- `SP\campaign\grader_models.v3.json`: READ in ranges. The grader carrier the closer reads (do not change it).
- `SP\campaign\close_kit\close_kit_lanes.v1.json`: READ in ranges. Close kit: close_kit_lanes.v1.json.
- `SP\campaign\close_kit\make_close_lanes.py`: READ in ranges. Close kit: make_close_lanes.py.
- `SP\campaign\close_kit\make_merged_lanes.py`: READ in ranges. Close kit: make_merged_lanes.py.
- `SP\campaign\close_kit\add_close_lane.py`: READ in ranges. Close kit: add_close_lane.py.
- `SP\campaign\close_kit\install_close_outputs.py`: READ in ranges. Close kit: install_close_outputs.py.
- `SP\campaign\close_kit\land_merged_lanes.py`: READ in ranges. Close kit: land_merged_lanes.py.
- `SP\campaign\close_kit\ruling_duties.py`: READ in ranges. Close kit: ruling_duties.py.
- `SP\campaign\close_kit\retain_scratch_outputs.py`: READ in ranges. Close kit: retain_scratch_outputs.py.
- `SP\campaign\close_kit\build_lf_support_sample.py`: READ in ranges. Close kit: build_lf_support_sample.py.
- `SP\campaign\close_kit\set_spec_text.py`: READ in ranges. Close kit: set_spec_text.py.
- `SP\campaign\close_kit\task_D1.md`: READ in ranges. Close kit: task_D1.md.
- `SP\campaign\close_kit\task_D2.md`: READ in ranges. Close kit: task_D2.md.
- `SP\campaign\close_kit\task_D3.md`: READ in ranges. Close kit: task_D3.md.
- `SP\campaign\close_kit\task_D5.md`: READ in ranges. Close kit: task_D5.md.
- `SP\campaign\close_kit\task_MERGED.md`: READ in ranges. Close kit: task_MERGED.md.
- `SP\Rom\close\close_kit_install_receipt.v1.json`: READ whole. What Romans' own port installed.
- `SP\Rom\close\close_lanes.v1.json`: READ in ranges; the Romans source to port. Romans: close_lanes.v1.json.
- `SP\Rom\close\lane_params.v1.json`: READ in ranges; the Romans source to port. Romans: lane_params.v1.json.
- `SP\Rom\close\close_spec.v1.json`: READ in ranges; the Romans source to port. Romans: close_spec.v1.json.
- `SP\Rom\close\merged_params.v1.json`: READ in ranges; the Romans source to port. Romans: merged_params.v1.json.
- `SP\Rom\close\merged_texts.v1.json`: READ in ranges; the Romans source to port. Romans: merged_texts.v1.json.
- `SP\Rom\close\close_evidence_inputs.v1.json`: READ in ranges; the Romans source to port. Romans: close_evidence_inputs.v1.json.
- `SP\Rom\close\gen_close_evidence_rom.py`: READ in ranges; the Romans source to port. Romans: gen_close_evidence_rom.py.
- `SP\Rom\close\gen_merged_params_rom.py`: READ in ranges; the Romans source to port. Romans: gen_merged_params_rom.py.
- `SP\Rom\close\gen_support_sample_rom.py`: READ in ranges; the Romans source to port. Romans: gen_support_sample_rom.py.
- `SP\Rom\close\gen_reviewed_book_joined.py`: READ in ranges; the Romans source to port. Romans: gen_reviewed_book_joined.py.
- `SP\Rom\close\gen_row_id_crosswalk.py`: READ in ranges; the Romans source to port. Romans: gen_row_id_crosswalk.py.
- `SP\Rom\review\BRIEF_CLOSE.template.md`: READ in ranges; the Romans source to port. Romans: BRIEF_CLOSE.template.md.
- `SP\Rom\review\build_close_launch.py`: READ in ranges; the Romans source to port. Romans: build_close_launch.py.
- `SP\Rom\review\append_close_row.py`: READ in ranges; the Romans source to port. Romans: append_close_row.py.
- `SP\Rom\review\task_MERGED_rom_addendum.md`: READ in ranges; the Romans source to port. Romans: task_MERGED_rom_addendum.md.
- `SP\Rom\review\cwo_sweep_rom.py`: READ in ranges; the Romans source to port. Romans: cwo_sweep_rom.py.
- `SP\Rom\review\gen_rom_boss_audit.py`: READ in ranges; the Romans source to port. Romans: gen_rom_boss_audit.py.
- `SP\Rom\fable_end_review\gen_routed_items_rom.py`: READ in ranges; the Romans source to port. Romans: gen_routed_items_rom.py.
- `SP\Rev\rows_v1_final.manifest.json`: READ in ranges. Revelation's final-rows manifest.
- `SP\Rev\review\rev_boss_audit.v1.json`: READ in ranges. Revelation's BOSS record.
- `SP\Rev\fable_end_review\routed_items.v1.jsonl`: READ in ranges. Revelation's routed items.
- `SP\Rev\close\close_spec.v1.json`: READ in ranges. Revelation's close spec.
- `SP\Rev\close\close_params.v1.json`: READ in ranges. Revelation's close parameters.
- `SP\Rev\close\gen_reviewed_book_joined_rev.py`: READ in ranges. Revelation's joined-book generator.
- `SP\Rev\close\gen_row_id_crosswalk_rev.py`: READ in ranges. Revelation's row-id crosswalk generator.
- `SP\Rev\book_strategy_Rev.md`: READ in ranges. Revelation's book strategy.
- `SP\Rev\review\rev_review_attempt_receipts.jsonl`: READ in ranges. Revelation's review receipts, where the close lanes' rows will go.
- `SP\Rev\rows_v1_final.jsonl`: never print it whole; read it through scripts in OUT\work. Revelation's final rows (95).
- `SP\..\ERROR_PATTERN_LEDGER.v1.md`: READ OW-42 (lines 3974-4012), OW-43 (lines 4076-4105) and OW-44 (from line 4132 to the next entry) only. The M8 ledger: the rulings behind the lane models and the port rule.
- `SP\Rev\phase0_lanes\build_launch.py`: READ in ranges; RUN only on mirror copies. A file CK1 read in context.
- `SP\campaign\_launch_message_check.py`: READ in ranges; RUN only on mirror copies. A file CK1 read in context.
- `SP\campaign\m8_execution_efficiency.py`: READ in ranges; RUN only on mirror copies. A file CK1 read in context.
- `SP\Rev\review\landed\lens_L1_W1.json`: READ in ranges. A file CK1 read in context.
- `SP\Rev\review\landed\lens_L1F_W1.json`: READ in ranges. A file CK1 read in context.
- `SP\Rev\close\reviewed_book_changes.v1.json`: READ in ranges. A file CK1 read in context.
- `SP\Rev\review\landed\fixup_W3_changes.json`: READ in ranges. A file CK1 read in context.
- `SP\Rev\review\landed\fixup_W5_changes.json`: READ in ranges. A file CK1 read in context.
- `SP\Rev\review\landed\ruling_PB_W1.json`: READ in ranges. A file CK1 read in context.
- `SP\Rev\review\coverage\ruling_WBQ1.json`: READ in ranges. A file CK1 read in context.
- `SP\Rev\review\coverage\ruling_WBC.json`: READ in ranges. A file CK1 read in context.
- `SP\Rev\review\coverage\confirm_WBF.json`: READ in ranges. A file CK1 read in context.
- `SP\Rev\review\coverage\confirm_WBF_followup.json`: READ in ranges. A file CK1 read in context.
- `SP\Rev\close\landed\CK1C1_e1\check.json`: READ whole. CK1C1's verdict and findings.
- `SP\Rev\close\landed\CK1C1_e1\delta_01_static_read.json`: READ in ranges. CK1C1's evidence: delta_01_static_read.json.
- `SP\Rev\close\landed\CK1C1_e1\delta_02_mirror_and_verdict.json`: READ in ranges. CK1C1's evidence: delta_02_mirror_and_verdict.json.
- `SP\Rev\close\landed\CK1C1_e1\final_message.md`: READ whole. CK1C1's verdict and findings.
- `SP\Rev\close\landed\CK1C1_e1\work\facts.json`: READ in ranges. CK1C1's evidence: work/facts.json.
- `SP\Rev\close\landed\CK1C1_e1\work\mirror_results.json`: READ in ranges. CK1C1's evidence: work/mirror_results.json.
- `SP\Rev\close\landed\CK1C1_e1\work\Rev__close__close_lanes.v1.json.diff`: READ in ranges. CK1C1's evidence: work/Rev__close__close_lanes.v1.json.diff.
- `SP\Rev\close\landed\CK1C1_e1\work\Rev__close__close_spec.v1.json.diff`: READ in ranges. CK1C1's evidence: work/Rev__close__close_spec.v1.json.diff.
- `SP\Rev\close\landed\CK1C1_e1\work\Rev__close__gen_close_evidence_rev.py.diff`: READ in ranges. CK1C1's evidence: work/Rev__close__gen_close_evidence_rev.py.diff.
- `SP\Rev\close\landed\CK1C1_e1\work\Rev__close__gen_merged_params_rev.py.diff`: READ in ranges. CK1C1's evidence: work/Rev__close__gen_merged_params_rev.py.diff.
- `SP\Rev\close\landed\CK1C1_e1\work\Rev__close__gen_support_sample_rev.py.diff`: READ in ranges. CK1C1's evidence: work/Rev__close__gen_support_sample_rev.py.diff.
- `SP\Rev\close\landed\CK1C1_e1\work\Rev__close__lane_params.v1.json.diff`: READ in ranges. CK1C1's evidence: work/Rev__close__lane_params.v1.json.diff.
- `SP\Rev\close\landed\CK1C1_e1\work\Rev__review__append_close_row_rev.py.diff`: READ in ranges. CK1C1's evidence: work/Rev__review__append_close_row_rev.py.diff.
- `SP\Rev\close\landed\CK1C1_e1\work\Rev__review__BRIEF_CLOSE.template.md.diff`: READ in ranges. CK1C1's evidence: work/Rev__review__BRIEF_CLOSE.template.md.diff.
- `SP\Rev\close\landed\CK1C1_e1\work\Rev__review__build_close_launch_rev.py.diff`: READ in ranges. CK1C1's evidence: work/Rev__review__build_close_launch_rev.py.diff.
- `SP\Rev\close\landed\CK1C1_e1\work\Rev__review__task_MERGED_rev_addendum.md.diff`: READ in ranges. CK1C1's evidence: work/Rev__review__task_MERGED_rev_addendum.md.diff.
- `SP\Rev\close\landed\CK1C2_e1\check.json`: READ whole. CK1C2's verdict and findings.
- `SP\Rev\close\landed\CK1C2_e1\final_message.md`: READ whole. CK1C2's verdict and findings.
- `SP\Rev\close\landed\CK1C2_e1\work\diffs\append_close_row_rev.py.diff`: READ in ranges. CK1C2's evidence: work/diffs/append_close_row_rev.py.diff.
- `SP\Rev\close\landed\CK1C2_e1\work\diffs\BRIEF_CLOSE.template.md.diff`: READ in ranges. CK1C2's evidence: work/diffs/BRIEF_CLOSE.template.md.diff.
- `SP\Rev\close\landed\CK1C2_e1\work\diffs\build_close_launch_rev.py.diff`: READ in ranges. CK1C2's evidence: work/diffs/build_close_launch_rev.py.diff.
- `SP\Rev\close\landed\CK1C2_e1\work\diffs\close_lanes.v1.json.diff`: READ in ranges. CK1C2's evidence: work/diffs/close_lanes.v1.json.diff.
- `SP\Rev\close\landed\CK1C2_e1\work\diffs\close_spec.v1.json.diff`: READ in ranges. CK1C2's evidence: work/diffs/close_spec.v1.json.diff.
- `SP\Rev\close\landed\CK1C2_e1\work\diffs\gen_close_evidence_rev.py.diff`: READ in ranges. CK1C2's evidence: work/diffs/gen_close_evidence_rev.py.diff.
- `SP\Rev\close\landed\CK1C2_e1\work\diffs\gen_merged_params_rev.py.diff`: READ in ranges. CK1C2's evidence: work/diffs/gen_merged_params_rev.py.diff.
- `SP\Rev\close\landed\CK1C2_e1\work\diffs\gen_support_sample_rev.py.diff`: READ in ranges. CK1C2's evidence: work/diffs/gen_support_sample_rev.py.diff.
- `SP\Rev\close\landed\CK1C2_e1\work\diffs\lane_params.v1.json.diff`: READ in ranges. CK1C2's evidence: work/diffs/lane_params.v1.json.diff.
- `SP\Rev\close\landed\CK1C2_e1\work\diffs\make_merged_lanes.py.diff`: READ in ranges. CK1C2's evidence: work/diffs/make_merged_lanes.py.diff.
- `SP\Rev\close\landed\CK1C2_e1\work\diffs\task_MERGED_rev_addendum.md.diff`: READ in ranges. CK1C2's evidence: work/diffs/task_MERGED_rev_addendum.md.diff.
- `SP\Rev\close\landed\CK1C2_e1\work\facts.json`: READ in ranges. CK1C2's evidence: work/facts.json.
- `SP\Rev\close\landed\CK1C2_e1\work\refusals.json`: READ in ranges. CK1C2's evidence: work/refusals.json.
- `SP\campaign\grader_models.v4.json`: READ in ranges; copy into your mirror. The v4 carrier with the per-lane model map (installed).
- `SP\campaign\gen_grader_models_v4.py`: READ in ranges; copy into your mirror. The v4 carrier's generator (installed).
- `SP\Rom\review\build_review_launch.py`: READ lines 270-300. Romans' other-book pattern (CK1C2's F2 reference).
- `SP\campaign\REVIEWER_CONTINUATION_CONTRACT.v1.md`: READ whole. The continuation contract the efficiency block names.

## Outputs: write early, rewrite at every stage (E-29), digest after the final write

1. **`OUT\final_message.md`**, at most 20 lines. Write it FIRST and rewrite it at the end. Give the ruling, the count of
   findings upheld and dismissed, and each result of step 4.
2. **`OUT\ruling.json`** with these keys:
   - `attempt_id`, `model`, `inputs_verified` (each pin's path and digest as you measured it);
   - `findings`: one entry per finding, keyed by lane and id, each with `ruled` (UPHELD or DISMISSED), `why`, `measured`
     (what you ran, if anything) and `remedy_ids`;
   - `disagreements`: each point where the lanes differ, and how you ruled it;
   - `corrections_in_order`: each `{id, file, find, replace, why}`, where `file` is the install path as CK1 wrote it
     (for example `Rev/review/append_close_row_rev.py`, or `INSTALL_PLAN.md`);
   - `expected_corrected_sha256`: for each corrected file, the sha256 of its LF bytes after every correction;
   - `mirror_results`: the step 4 results;
   - `check_lanes_judged`;
   - `ruling`;
   - `unresolved_uncertainty` (a list; each item `{what, why_it_matters}`);
   - `what_i_did_not_check`.
3. **`OUT\corrected\`**: each corrected file at its install path, written with `newline="\n"`.

## E-19

Never run any existence check, listing, glob or recursive search outside your mirror. Every path you need is written
here: open each by that exact path. State in your final message that you ran no listing and no glob outside your
mirror.
