# Acts: the scripts that put the record readers' findings into the decision record (2026-12-29T20:21Z)

The corrected record is `Acts/disputes.json`; the version before it is `Acts/disputes.json.pre_547a80cc4373`. Every correction and its ground is in `Acts/decision_trail/record_answers.v1.json`. The findings are in the readers' reports under `Acts/decision_trail/readers`.

Order: `find_table.py` collects the findings, `gen_ruled_items.py` and `gen_routed_writer_question.py` write the end-review items, `runall.sh` plans, applies and checks, `gen_reader_test_acts.py` with `mkcfg.py` writes the reader test, `chk.sh` runs the closing check on a staged copy. The scripts were run from a scratch folder with this layout and an `out` folder beside it.

| File | sha256 | What it says it does |
|---|---|---|
| `apply_findings.py` | `99cd7b972e04b780be579f784ff560a4ed40b19a93d41578d0739eff5e771803` | Applies the record readers' findings to a STAGED copy of Acts/disputes.json, word for word, and writes the answer to each finding. Every finding must end as followed, alr |
| `mkplan.py` | `e2aa65d3befee181fbf2e1a82059be564ff8a373a1ae85c6e558f6cb1db33c21` | Writes PLAN.json for apply_findings.py. usage (SP): mkplan.py OUT.json ROUTED_085.jsonl ENTRY.json [ENTRY.json ...] |
| `plan.json` | `3c209116946307021095213d2d9f15c32901ccbd291fd11de808dd6fef0c8330` |  |
| `gen_ruled_items.py` | `20dcbf970c35f9e8703d174eab0c1d323b020c6a4304c2bcfe5a497f2f5853b3` | The end-review items ordered by the coordinating session's ruling R253, points 2, 4 and 5: one for each of the 16 passages whose row holds a statement a record reader cal |
| `gen_ruled_changes.py` | `f1dd414135c27a8c25ebb6569fed9dab1f0637cb9bb66ce9334f969f8c17bce8` | Lists the changes that rulings R253, R255 and R209 (point 3) ask for in Acts' decision record, one line per change. It changes nothing itself. usage (sp_durable): gen_rul |
| `gen_routed_writer_question.py` | `50d70a37baf1d38845ce7b7d73e674c4b42d39b586dc228824e17ebc6926cc5c` | A writer's own end-review question that no routed item carries (record finding K5-05, M8-Acts-085): its words are copied from the row by script. usage (sp_durable): gen_r |
| `gen_routed_later.py` | `e1a0b47fcf3ab3e03e8409738868358421af1578319921e945c015cd1dd4fa68` | One open end-review item for each reason a reader still calls thin when asked again (Lowell's OW-40; ruling R210; the form is Matthew's addendum_8). A later "false" is re |
| `runall.sh` | `bcde3199f16ee7129a1be869810bded0dadfb0ed04fc51e1a37baf71a2ad2079` |  |
| `chk.sh` | `d697001c299fbe997a4003f96d188d395f64cf0c16298f14eef623cd39bcab5d` |  |
| `check_staged_trail_v2.py` | `e965872bfba8a95d9422c3dd6ddcd599f3e903ee9e0d3a1c67256138df5a87c6` | Run the campaign's closing check on a record as it WOULD be after an install, before anything is installed. Version 2 (2026-12-29): also serves staged files that do not e |
| `mkcfg.py` | `9c51414016b67900d38b6f3389845f91178939b5319b016c7eb26e4d79aa7fa1` | Copy the three versions of the record that readers read, byte for byte, and write the settings of gen_reader_test_acts.py. usage (from sp_durable): mkcfg.py CORR_DIR |
| `gen_reader_test_acts.py` | `0a63a548ba21837fccc166cda1a85d7d9c09bcd8c8cc33ffdb86c659f729e096` | Write Acts' decision_trail/trail_reader_test.v1.json (T10) from the readers' own reports, the answers file and the versions of the disputes record. Nothing is typed by ha |
| `adv_gen.py` | `9537de91cabcc30275a48176d858d636129340d6cc6478f52a7de792f7df419d` | Damage a copy of one reader's report and see that gen_reader_test_acts.py refuses it. usage (from sp_durable): adv_gen.py CORR_DIR |
| `adv_ruled.py` | `ca58e87eb53b652a83d50fa2cad46f0815245be47571d1b6771af01eda856345` | Tests of the ruled changes in the drafted record. It writes only into a temporary folder of its own. usage (sp_durable): adv_ruled.py CORR_DIR FINDINGS.json |
| `cmp.py` | `cef79c41518b83ab307ee29f5cee75b77b3aace80b26dec3692e5f42f8454066` | usage: cmp.py OLD NEW RULED.json ENTRY109.json: every changed field between two drafts must be a ruled change, entry 109, or K33-01. |
| `joins.py` | `1e838af5e6f10be448af017dbfff4b478a2502492f6dec134050812a34614540` | Look for faults a join can leave in the corrected prose, and list only those the version before doesn't have. usage: joins.py BEFORE.json AFTER.json |
| `mine.py` | `b421f066c8807150be698b6d7d638d976a94d8fab795154b1a60417832e0e2d9` | For each corrected text not exactly in a reader's words: the words put in that stand in no reader's new text for that passage, and words taken out that no reader's old te |
| `mk_prose_set.py` | `5855936456b277aecdc54272ba5469ec6eb2c34597e1924eceddb0bd7c6b8d85` | Every text the corrections change, old beside new, for a fresh reader of the corrected prose. usage (from sp_durable): mk_prose_set.py DISPUTES_BEFORE.json DISPUTES_AFTER |
| `mk_rowf.py` | `4704fc202796abd4315d456f45371db84ad13db8e7da24a3c3c9559095a6efd2` | Write the list of every statement in Acts' closed rows that a record reader called false, from the readers' own reports. usage (from sp_durable): mk_rowf.py DRAFT_DISPUTE |
| `find_table.py` | `153cc7eabd8070be776855857dfc754eb8e565997ae79b0ef9fad12ed322516c` | Table of the record-check findings that stand (read-only). usage (SP): find_table.py OUT.json |
| `findings_K33.json` | `a7cfdefa064072c4f6242e9f2d47bb8ab8da3e5372af2b6990e44aac128ecb4e` |  |
| `stage_entry.py` | `fabf36b244d1ff806b16be19459095f819a5f6747c839012319532df59c8d2bb` | One new entry from the generator's own facts plus the story writer's words, in entry 048's form. usage (SP): stage_entry.py FACTS.json WORDS.json DAY.txt OUT_ENTRY.json |
| `facts109.json` | `249a27cd1cfc60842d1f91ba56d5905e1be9ababb23cf2a95495ce601c0b5fba` |  |
| `facts114.json` | `a26c0dfaf49ca654fe95d270bb9838a6f8a21b969a1d01c8c2e976117549a719` |  |
| `gen_worker_runs_v2.py` | `271503769c31c429a459541b02e368867c006a60f07a94ad382e39b6d6c4fecd` | Step d (T8), version 2: write Acts/decision_trail/worker_runs.v<n>.jsonl from Acts' three attempt-receipt files, one row per launch (#e2 executions included), by script o |
| `mk_ask_acts.py` | `eb7b7a649da7fe6b149f0fe6f94298c569c63f58eb2436b71d822a2d22d58493` | The one later question to a record reader about its own thin or false reasons (rulings R210, R214 and R243 point 4; the form is Matthew's mk_ask.v2.py and mk_ptr.py). For |
| `land_ask_acts.py` | `dd8b04aa244e31a20224611a6fc78f72dbc89730a44282aeaaa2037031ec04ad` | Acts' copy of Matt/p0_scripts/trail/k65/land_ask.v3.py; only the book, the run name, the reason for asking and one check differ (a single answer that names another decisi |
| `adv_land_ask_acts.py` | `c01a8042b8970f8577a85b9b3d8e77db0f07f2d059785e0f878e1c9bbaddad56` | usage: adv_land_ask.py LAND.py TRANSCRIPT PTR ASK REL FACTS ASKED_AT UB UA WORKDIR : damages a copy of a landed transcript in one way at a time; every copy must be refuse |
| `sham.py` | `d86f520e83510b743cd6f7822eddb48c352b475e1e98a59ed8f39df91891b1b4` | a made-up transcript of one reader's later answer, only to test land_ask_acts.py and its damage test. usage: sham.py ASKDIR HOME K OUT.jsonl [START, e.g. 2026-12-30T03:04 |
| `dry_later.sh` | `9d47f9e0fa9bf9ce2a435c8bb5f2b055be408ef8c89ffa74d24410a87a46274c` |  |
| `ask_all.sh` | `2d87dfaaf534724125524fa780d3bb0a1f934de59479c3223ddacf7b56652564` |  |
| `vdiff.py` | `19cdc6fd02eae9d44326327ee62e7b948f55101dc86a3373790e84507f8f7d91` |  |
| `budget2.py` | `427d13cf3c4341768879d9a826a242139688108e9f9178f27ff5cf5fa399f191` | What is left to spend for Acts, from measured figures. usage: budget2.py ASK_DIR |
| `v139.py` | `5e7a0d824cdb89082eaa087657085fcfaab4d681052f9e94a6bf74367f44e49f` |  |
| `eol_pairs.py` | `be3fc5a53336886bc2245fb5dd901d3418c1b58f8adc9aac732170b4e588ebb7` | eol_pairs.py SP OUT.jsonl UTC : one correction row for each kept answer file of an Acts record reader whose digest in the reader's report is that of the bytes with Window |
| `eol_add.py` | `0dac09b4d0dc5090b02d7589185dd518cf7a4ec69df7cfc355984d1e7be55e2f` | eol_add.py CURRENT.jsonl NEW_ROWS.jsonl OUT.jsonl : the current corrections file, byte for byte, with the new rows after it; refuses a pair already there. |
| `call_order.py` | `0ff997038e0883dc4a91409986c8fd7974ef814346e1dbc1de903f871fd38336` | call_order.py RECORD.jsonl : figures only. One line for each tool call of a reader: its number, its time, the tool, and the names of the files its input points to (no con |
| `shown_by_call.py` | `94a4ae7c9bd9ed0b59924defa5020c039dbbb30fbaaa4c84f9cfd0ba5fbca735` | shown_by_call.py RECORD.jsonl DOC[:FROM-TO] ... : figures only. For each document, how many of its lines (12 characters or more) stand in the result of each tool call. |
| `which_lines.py` | `bc499983ee9c461d274f70fc4ddc789c78b6a89fd44906e889c79f51d4a76b5d` | which_lines.py RECORD.jsonl DOC CALL : the numbers of DOC's lines that stand whole in the result of tool call CALL, and those of which only a beginning or an end of 30 ch |
| `amend_k29.py` | `2aa9d38a39dbbdb5cee47570da738f39076f4e1eb6e1929f1ed7c2e98b4c19ce` | amend_k29.py OLD_RECEIPTS OUT UTC : the receipts file with one amendment row added for K29 (R253 point 7). Earlier bytes unchanged. Recorded value is read from the row it |
| `amend_k29b.py` | `c6ab860c0cb2b19f7390234a3bc5c4455d5199866e567a1a016fa19de4505632` | amend_k29b.py OLD_RECEIPTS RULES.txt OUT UTC : a second amendment row for K29 that quotes the four rule lines shown before its answers (R255 point 2). Lines are copied fr |
| `where_compact.py` | `1afb205478913209d9780796e22931fd49d91bad20c202f7a944f45402231aaf` | where_compact.py RECORD.jsonl : figures only. The record line and time of every compaction mark, beside the lines and times of every file write and assembler run, and the |
| `unsure_drawn.py` | `60dab46ae24acd2ef84d4bdebb978bb707343282e657c0efd847d1d41e5b818d` | unsure_drawn.py SP : every place a full reader both drew and held unsure, how each of its parts marked it, what its own report's list says, and which passages on either s |
| `unsure_reach.py` | `1ff5fcfc171419dc8238aa2874ea35df290bdadd93d12bc44d2156454f97d092` | unsure_reach.py SP : which of the passages without an entry would be listed if every part's own unsure list counted (R35), beside the readers' final lists. |
| `draft.worker_runs.v2.jsonl` | `b1e057e061e01811321f3cf6372bf176b25ff4817980e965c328baba7bec1fd9` |  |
| `draft.trail_reader_test.v1.json` | `897de9d9d90fe5baedab84f55b4eb69e4789caf06a62021872955821c5977bb8` |  |
| `draft.prose_set.json` | `59596face81fb1cf24d3a685b0918ffd24b57700b17aae74861cf18e92891530` |  |
| `new/day.txt` | `a66b9c4b301908c09080e3003d4a279ba5231b158c962eb35e4cec1345f06140` |  |
| `new/words109.json` | `e1019b45e3e91fec97c7e6f9d1bccd3b3b4ff01fb1161082a5d932504ce54960` |  |
| `new/words114.json` | `f4782ece49a360316666a4de1363fca7a9e4151d6c8db94fb86449c97f2abe12` |  |
| `new/entry109.json` | `61d0766bc2fe030ba465c27ab5cff3be00d2afc23caf6c5a06ce16717a9e9cae` |  |
| `new/entry114.json` | `df46e7dd02c0a7f5a146452d2491a139716065d02142050c481ca1e5e2aa41cf` |  |
| `new/words_ruled.json` | `29d5b37ff05fa659b39737f551a8fc75855f2b8f2c2180e4a5a7793f5c4b6538` |  |
| `new/ruled_changes.json` | `3f88b9b5afc9906bf60f6d5c3a6f50dce2d85e8ba106b9bd292a2cdf3de80a33` |  |
