# Research CI and promotion

Repository CI distinguishes unfinished, non-authorizing whole-Bible research from changes that can promote evidence. The required `validate` job still runs the source, repository, policy, schema, and test checks. Since T900 (2026-12-09) everyday CI runs the research (prefinal) profile for every pull request and push unless the diff touches a promotion-sensitive path: a path naming promotion, gold, release or registry, canonical output under `data/canonical/`, or gold data under `eval/chunking_gold/`. Those diffs, substantive changes to the family release record, and manual workflow runs use the strict profile. The two profiles run the same validators; they differ only in whether the unfinished 66-book comparison prerequisites (and the archived M7 test fixtures) fail the run or are reported as promotion blockers. The strict profile is the release gate, and it cannot pass until the M7 and M8 lanes hold all 66 books.

The research profile validates the existing T464 comparison as historical evidence. It reports that the comparison included M5 even though the archived M5 model manifest disagrees with its completed progress record. It separately reports absent book chunks, strategies, and aggregate outputs for the designated M7 corrective rereview and, while it was unfinished, the M8 research slot. The exact archived M7 progress record reports 66 books while the active corrective manifest reports a smaller count. CI exposes that conflict and excludes the lane from the completed comparison.

M8 finished its 66 books after the archived comparison was made. While that comparison file keeps its exact recorded bytes, the research profile holds M8 to every completeness rule of a finished slot, leaves it out of the comparison, and prints a promotion blocker. Any new comparison must include M8. The strict profile makes no exception.

The archived M7 campaign also pins an older manifest digest and references a generated observation manifest absent from a clean CI checkout. Research CI reports these specific blockers for that exact campaign revision. Unexpected digest drift, missing tracked inputs, invalid records, and unsafe campaign configuration still fail validation.

Research CI reports individual test prerequisites. These include absent archived M7 Hosea helpers and fixtures, absent M7 Gospels and Acts outputs, known byte-bound archival replay conflicts, and native Windows prerequisites. Deferrals apply only while their exact conditions hold. Missing-fixture cases run first and are reported as skipped only if they directly encounter the expected absent path. Other cases in the same test file still run. Strict mode invokes pytest without those exceptions. Full promotion testing requires the archived helpers and the appropriate native environment for platform-specific tests.

M8 book-close checkpoint PRs also qualify for the research profile. They carry campaign state and logs, their pre-write snapshots, `sp_durable` evidence, completion receipts, book chunks and strategies, and the campaign README. None of these authorize output. Any M8 path that names promotion, gold, release or registry stays strict. A diff that touches only the multi-model chunking scratch tree and the campaign README is scope-checked against T423.

Since T1901 (2026-12-09) the owner has archived 68 one-off July 2026 validators (packets, pilots, research queues and multi-model ceremony). Each has status `archived` in `.ai/control/validation_gate_lifecycle.yaml` with its trigger paths. In research-profile CI an archived gate runs only when the diff touches one of its trigger paths. Strict CI, manual runs, `--require-generated-data` and a plain local `validate_all.py` run every gate.

To validate promotion, run the `validate` workflow manually after selecting the exact branch or run this command in a checkout with the generated inputs:

```bash
python scripts/validate_all.py --require-generated-data
```

Promotion and campaign launch retain their existing owner, review, and qualification requirements. A successful research check only verifies the non-authorizing research surface and preserves the outstanding evidence requirements.
