# Supplement to the two merged briefs of Romans

The briefs name files that their pin tables leave out, and give two sets of questions the same numbers. This page repairs both. Both lanes get the same page. It changes no item, no verdict rule and no budget, and it shows no view of any answer.

## Question numbers

The first set keeps `NQ-1` to `NQ-6`. The ten questions under "Items this book adds" and after the first set (the last rung, the BOSS record, the byte fixes, the doxology zone, row references, the parsing product, the routed items, models, the decision trail, the late corrections) are `NQ-7` to `NQ-16`, in that order. So where a pin note of the brief says NQ-n about one of those files, read NQ-(n+6). Use the keys `NQ-1` to `NQ-16` in `named_questions.json`; a key of any other form is not counted.

## Files you may open or run besides the brief's table

SP is `C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable`. Verify each digest before use. A row that is also in your brief's table carries the same digest.

| path | sha256 | use | what it is |
|---|---|---|---|
| `SP\campaign\_close_book.py` | `bc0e73af3f0fc9ee333774a656819e56f5babea19a1bd7b0da0ef1fe11475cab` | READ. RUN ONLY as `--book Rom --m8-root <the M8_fable folder> --dry-report <your OUT>\work\dry --acf item22 --next-book Rev` (it writes only there). NEVER any other mode | the close tool: the dry report, its `gates.json`, `UNMET_TYPES` and the text of the completion receipt |
| `SP\Rom\close\close_spec.v1.json` | `3f3cbdea6f746f61c8c3813100db58c293caef0a7a61ac1d0497c2afdae3bf35` | READ by script | the book's facts that the close tool uses |
| `SP\Rom\close\close_params.v1.json` | `5459c9f51b4d643da40f833e0ea59b546e81df1c7a1c32f658a23ac1ff5ad970` | READ by script | the close parameters |
| `SP\campaign\grader_models.v3.json` | `45a45ae1582c098f22979d674f2b479cb23e909cab383eaebbc9cbda20472d41` | READ in full | the grader carrier, with `book_close_shapes.Rom` |
| `SP\campaign\gen_grader_models_v3.py` | `b282bfa1bd44a6367ce778c3c311b0860582e7af5e4d319decd768d5f29fc035` | RUN with `--check` (writes nothing) | the carrier's generator |
| `SP\campaign\_transcript_coverage_census.py` | `6b9d55e6261d26f782a673e3d2a9c1d8b54d8576405db5415ac111435784112c` | RUN with no arguments from SP (reads only, prints JSON). Take `per_book.Rom` | the transcript census |
| `SP\campaign\_cwo_parity.py` | `2215a199c61ca7baf9d4706aab117f29659b5de960552d507e869d96f89ba534` | RUN as `--book Rom --check` from SP (writes nothing in that mode) | the parity tool |
| `SP\Rom\close\gen_support_sample_rom.py` | `42cba0a50f81f456ef2d6e0a23012f42cef5895891cc9599e663fbb69ca6c24c` | RUN with `--check` from SP | the support sample's builder |
| `SP\Rom\deliverables\check_atlas_rows.py` | `67eb1ee7abf8674570c6869d41c3724ddf9cb3179319013e36ee97d136b6d92f` | RUN ONLY with `--out-root` set to `work\atlas` in your OUT, or with `--check`, which writes nothing | the atlas rows' checker |
| `SP\Rom\deliverables\atlas_rows_check.v1.json` | `f03da3cb374a8f145668ad6eb41bfb2b49bd5d91a440351542adf01a64bf7b5a` | READ | its shipped record |
| `SP\Rom\deliverables\Rom_atlas_dimensions.v1.jsonl` | `67b801f6e66f258c09ec52a03a0cd7bf6258b0e5e29941611c43833e91395825` | READ by script | the dimensions file |
| `SP\Rom\deliverables\Rom_sidecar_derivation.v1.jsonl` | `6c2b083b6ca7f86dd078ae3a8e885ab3a3a8f1de3fc6d910659bc5da42f857b2` | READ by script | how each sidecar field was derived |
| `SP\Rom\deliverables\book_params.v1.json` | `cb43e5774a31ed75927f082f58782e278ddc670c33500d5e4ba4afc14ff696bf` | READ by script | the parameters of the atlas tools |
| `SP\Rom\deliverables\gen_proposals_adjudicated.py` | `9c63247f7af2ca08795d20ff129c561170d9727656b14ee53802f3910af3dd5e` | RUN with `--check` (writes nothing) | the join of proposals and adjudications |
| `SP\Rom\deliverables\method_change_proposals.Rom.adjudicated.jsonl` | `38414c106af0776939bff5277432f202f8f7977a6e777c069ee314bf995fbed1` | READ by script | what it writes |
| `SP\Rom\scholar_record\book_params.v1.json` | `cd75703a7851569b6e745509ae13f061370f5ecf5fc5a32fdd2a65b8255b235a` | READ by script | the parameters of the scholar record |
| `SP\Rom\review\BRIEF_D3.md` | `14162b241918ad1caa4824e89e97d2f69a412a2b815bd6e5affcf9cec7cf4e83` | READ | the proposer's brief for this book (item 23, scope) |
| `C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\METHOD_PROPOSER_BRIEF.md` | `d9cad3171014c32d856ad3a94518deff5ea45cbe227119de9921f04d169047e3` | READ | the campaign's standing brief for proposers (item 23, scope) |
| `C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\BIBLE_CHUNKING_METHOD.v9.md` | `470c4b6af10c3bbf1207d73fe4757a2f25e270dead17a5423ad3dff038f6cf19` | READ the sections you need | the method record before this book |
| `C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\BIBLE_CHUNKING_METHOD.v1.md` | `6c9948faf67d7741558fb565e863376b41d60b05269e995173f116230fa8236a` | COPY ONLY, for the checker run on a copy (item 21) | method v1 |
| `C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\BIBLE_CHUNKING_METHOD.v2.md` | `82fcfbe245ac675ab0158d2767d50e9dc43b3ad81505167993d8d34f78a41ed3` | COPY ONLY, for the checker run on a copy (item 21) | method v2 |
| `C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\BIBLE_CHUNKING_METHOD.v3.md` | `52657dc47bc6e975ff632a0dac6dc22564c79a85b86cab7a258cbaac02a4d382` | COPY ONLY, for the checker run on a copy (item 21) | method v3 |
| `C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\BIBLE_CHUNKING_METHOD.v4.md` | `2ed884c66cd64310c59abd521ec3e1888a0288df7730841666beaa85cebbda8b` | COPY ONLY, for the checker run on a copy (item 21) | method v4 |
| `C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\BIBLE_CHUNKING_METHOD.v5.md` | `64c75f0c820da3dc738c990d1d517ff76d3be8fd5d6b393c1e35c361bcfa973a` | COPY ONLY, for the checker run on a copy (item 21) | method v5 |
| `C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\BIBLE_CHUNKING_METHOD.v6.md` | `580b954187cac94ab2b19d9fb77a56718c63604b5f01032c3e3b04e5b89fa437` | COPY ONLY, for the checker run on a copy (item 21) | method v6 |
| `C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\BIBLE_CHUNKING_METHOD.v7.md` | `09a3f73fa7c0802ddb2eea6def57a711dced7ff3f6296f6c388e56b46c07f5a9` | COPY ONLY, for the checker run on a copy (item 21) | method v7 |
| `C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\BIBLE_CHUNKING_METHOD.v8.md` | `53601c73c3c0567b660b666a5e65baf9a06fae96b52afefa3c2cec0de8e29906` | COPY ONLY, for the checker run on a copy (item 21) | method v8 |
| `C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\gen_method_v10.py` | `3286e16127a386fb6b74b0f9f751f065e4fa94d69e82f846e1c4f178095e9dfb` | RUN with `--check` in place (writes nothing). READ | how v10 was built |
| `C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\method_version_engine.py` | `2f2548310bd3021a39cf0d52fdc0153f9bed07b57dc7eaf30e1e1953d3924e0e` | READ | the mechanics the generator imports |
| `C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\check_method_record.py` | `b1e92af2d2299a4d59c4eca07d02ba94c6eaf6ea8764029a5310545c88efb788` | READ. NEVER RUN IN PLACE: it writes its record beside the document. Run it only on a copy | the method checker |
| `C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\method_record_check.v10.json` | `dc820aa1852a1ded7d562ebc2e2454f38ef30f65666d04fdb8d14e313425b9ea` | READ | the shipped record for v10 |
| `C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\ERROR_PATTERN_LEDGER.v1.md` | `6ce57c251fcb0a14f6fc44c172782933efa0e48250039229c83f2a6a83e5bb3b` | READ by script: the OW-28, OW-36, OW-37 and OW-40 entries only | the owner's rulings on this close |

You may also open, by its exact path, any file that `Rom/close/rom_landed_outputs_manifest.frozen_for_merged_lanes.v1.json` lists in `outputs`, when an item needs it; check the digest listed there. That does not cover the other lane's OUT, transcripts or receipts files.

If a file that you need is still missing, list it once and go on; record what it stopped you from testing.
