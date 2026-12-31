# Correction note to `Rev_completion.json` (620a1ed7bff4): the transcript count

Filed 2026-12-29T18:32Z by the parent orchestrator under ruling R249 (first version 436459418be9 carried a wrong date, see R251). The completion record is unchanged.

The completion record repeats both closing readers' statements that the census finds "no retained transcript" for Revelation's attempts, with `attempts_with_a_transcript: 0`.

- That count is true of the campaign's own storage: no transcript of a Revelation run was ever copied there (MEASURED, 31,883 files searched, 2026-12-29T18:14Z).
- It is not true of Lowell's computer. A transcript of every one of the 179 indexed Revelation runs was found in the app's own folders on 2026-12-29 (MEASURED: 179 of 179, 179 distinct digests, 353,168,137 bytes; list in `sp_durable/Rev/close/evidence/transcripts_on_disk.v1.json`, 5519f20d6181). Two of them match on the app's run id only.
- NOT MEASURED: whether each transcript is complete. No transcript was audited for this close; the transcript audit stays owed, as the record says.
- The readers reported what the census told them. The census tool looks only in the campaign's own storage and states a reason it did not check. That fault is filed for correction after this close (ruling R249 point 3).
- The readers and the census count 171 attempts; the index counts 179 runs. The difference was not reconciled in this note.
