# How decision_trail/checks/r205p/stages.v2.json was built (replay recipe, v2: one line per run X0-X4; v1 listed them ambiguously)

Run from sp_durable. The digest of every record in the chain is in stages.v2.json under "chain"; a rebuild must match them.

1. Generator steps. Start from p0_scripts/trail/gen_disputes.v_k13.py and run each maker on the previous output, in this order: mk_gen_disputes_vk14, mk_vk14b, mk_vk14c, mk_vk14d, mk_vk14e, mk_vk14f, mk_vk14g, mk_vk14h, mk_vk14i, mk_vk14j, mk_vk14k, mk_vk14l, mk_vk14m, mk_vk14n, mk_vk14o (each: `py p0_scripts/trail/<maker>.py PREV OUT`). The 15th output is byte-equal to gen_disputes.v_k14.py.
2. Shim. Steps older than P16 (v_k12, v_k13 and steps 01-11) cannot read story source code Q, which today's story files cite and which P16 (step 12) introduced. Run p0_scripts/trail/r205p/mk_shim.py on each of them. It maps a missing code to a placeholder fact, so any value that needs it is credited to P16.
3. Records. Every run writes `--out`. The arguments are --rows, --fix-list, --fix-log, --stories, --confirm-dir and --seen; steps 12-15 also take --attach Matt/decision_trail/entry_attachments.v1.json.
   - Y0: shimmed v_k12 with rows_fixed.b6, FIX_LIST/FIX_LOG b1-b6, seen_note.v3, and a stories folder holding the read-time story files (third_writing/b01.json.pre_14ec6c9c8931, b02.json.pre_1172e6ddc372, b03.json.pre_d5f08ddae6a7, copied in as b01-b03.json) plus today's b04.json.
   - X0: shimmed v_k12, today's stories, rows_fixed.b6 with FIX b1-b6, seen_note.v3.
   - X1: shimmed v_k13, today's stories, b6, seen v3.
   - X2: shimmed v_k13, today's stories, b6, seen v4.
   - X3: shimmed v_k13, today's stories, b7 with FIX b1-b7, seen v4.
   - X4: shimmed v_k13, today's stories, b8 with FIX b1-b8, seen v4. X4 equals rec00.
   - rec01-rec15: steps 01-15 on today's inputs (b8, FIX b1-b8, seen v4, today's stories; --attach from step 12 on). rec15 equals Matt/disputes.json.
4. Map. `py p0_scripts/trail/r205p/stages.v2.py decision_trail/checks/r205a/judge1640.v9.json <dir of the records> OUT`.

Stage read -> Y0 differs in two ways: today's check module (listed_because; its hard set grew from 190 to 193) and the three new entries 034, 070 and 164.
