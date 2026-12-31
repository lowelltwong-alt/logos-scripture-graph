# What this read covers

This is the result of the first confirm read of the 2026-12-26 corrections (attempt `rom_kr_rows_confirm_a1`). It is partial evidence, not a whole confirm.

- 101 changes were judged: 75 confirmed, 6 refused, 20 not settled.
- The reading gate was run on the run's record as it stood when each part's result was saved (`stage_gate_TF8.json`). Parts A, B, C and E pass. Parts D and F do not: the run's memory was shortened while they were open.
- So the confirmations of parts A, B, C and E stand (52, the two row changes R1 and R2 included), except where a text was changed after this read.
- Every change of parts D and F, every refused or unsettled change, and every text changed afterwards goes to a second confirm read.
- The `gen_*.py` files are the reader's own scripts. They only write out the verdicts the reader typed.
- These files were written with Windows line endings and are kept here with plain ones; nothing else differs. Digests of the originals: `part_B.json` `05f1ca191aaa6453150e6af05e54fd66d72fd068398018ea0b6613b4625c9871`; `part_C.json` `be3f0b976ebfc556b21c4ac13766f63d54ca25093adfcc7fb1fb9811e03f425f`; `part_D.json` `988ec15ce0b476ecf60e5f317672104c754f795e328b9b0b154934c8921e00e4`; `part_E.json` `ad28b27b0a0e390b3ff1db099aac640e974a4498eda146105db1542cf4632fd9`; `part_F.json` `e4a36c0a47c124bc3625c1e00a0322de205370a2ddaba75cbe16426c533cb053`.
