# Task Handoff

## Task

- task_id: T978
- title: M8 Revelation: working records
- phase: phase_4
- status: complete_pending_merge

## Agent

- agent_name: Claude (Anthropic). The publishing script and this text: claude-opus-5-6. The book itself: claude-opus-5-5, claude-opus-5-6 and claude-fable-5-2
- mode: build
- stage: final
- updated_at: 2026-12-31T05:48:04+00:00
- handoff_id: cd1245cf3c585d83

## Files read

- The campaign's working folder and the local git objects (read-only), and `main` at 9a28e6b7a60f

## Files changed

- `.ai/tasks/T978.task.yaml`
- `.ai/handoffs/T978/handoff.md`
- `.ai/control/handoff_ledger.jsonl`
- `.ai/control/roadmap_events.jsonl`
- `ROADMAP_STATE.yaml`
- `.ai/control/PROJECT_STATUS.md`
- `.ai/scratch/multi_model_bible_chunking/M8_fable/sp_durable/Rev/`

## Decisions made

- This is part 1 of 2. It adds 2,144 new files of Revelation (57.5 MB), each with exactly the bytes listed before the upload.
- 21 of them are old copies of working files (.pre_ in the name), published because the book's completeness check or its list of files to keep needs them.
- 523 other old copies are not published. `sp_durable/Rev/OLD_COPIES_LEFT_OUT.v1.tsv` lists each with its size and digest.
- The local account name of the computer stands in paths inside 626 of these files.
- The records are split over more than one pull request because one request would pass the size limit of 100 MB in all.
- Each file was compared with a fixed list of paths and digests before it was sent.
- Not published, on purpose: full conversations with the models, most raw command output (53 short output files of the checks are included), scratch folders, whole word tables, Swete's text, and extracts made only for reviewers.

## Validation run

- Every file has the size, SHA-256 and git id of the list.
- A script and a second model's separate search found no e-mail address, key, telephone number or private network address in the files, and no written-out password. Pattern searches can miss unusual forms.
- No file of this part was on main before.
- not checked: Nobody read all of these files one by one for this pull request. The patterns can't recognise a street address or a name they don't know.

## Known risks

- All the readers and checkers were Claude models from one company. When they agree, that supports the result, but it is not independent evidence from another source.
- Word meanings were looked up in Abbott-Smith's lexicon and in STEPBible's lexicon data. The credits are in SOURCE_TEXT_ATTRIBUTION.md.
- Paths inside the records are those of the computer where the work was done. Some name shared campaign files and a word table that are not in the repository, so those links can't be followed here.
- Until the last part is merged, main holds these records without the final passages.

## Open questions

- None for this part.

## Next agent instruction

Merge this part first. Then make a new copy of main and publish the next part with the same tool.
