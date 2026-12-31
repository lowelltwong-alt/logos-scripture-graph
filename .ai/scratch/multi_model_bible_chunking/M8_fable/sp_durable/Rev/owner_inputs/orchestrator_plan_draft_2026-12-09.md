# The orchestrator's draft plan for the owner's 2026-12-09 order (DRAFT, for the check lanes)

Written by the Revelation orchestrator (claude-opus-5-5) before any of it is recorded. Tiers: MEASURED (a command's
output), EXTRACTED (read from a named file), REPORTED (another record says so; not re-verified here), INFERRED,
ASSUMED. The check lanes judge whether this plan, together with the records that already exist, would carry out
everything in the owner's message 6, and especially the lessons.

## A. What the owner ordered (the orchestrator's reading; the verbatim words are in owner_words_2026-12-09.md)

1. **An original-language layer**, for Greek and for Hebrew. It covers:
   - grammar (word-by-word parsing);
   - the full range of a word's meaning, not a one-word gloss;
   - how the word was used in its own time (period literature and papyri);
   - how the word is used in the Bible itself: Scripture interprets Scripture, measured by a concordance over the
     whole canon, with Greek tied to the Hebrew behind it.

   It must be faithful: a lexicon's definition is REPORTED, a counted occurrence MEASURED, and a model's reading
   INFERRED (OW-18). Every file needs the owner's yes, given with its filename, source and size, and a safety
   measurement (license, upstream git blob sha1 by `gh api`, size, UTF-8 text only, and its witness text compared
   with our staged RP or SBLGNT text).
2. **Persistence (message 6).** Everything about how this was done is kept for later attempts: the check of the Bible
   at the end, and any re-run. That covers:
   - the method;
   - how the method improved during this run;
   - each iteration and WHY it was made;
   - the lessons.

   It must be easy to find.

## B. What already exists (EXTRACTED unless marked)

All paths below are under M8.
- `ORCHESTRATION_PLAYBOOK.v1.md` to `v6.md`: one new version at each book close (OW-14). v6 is an operational delta
  that names the learning-log entries justifying each recommendation.
- `orchestration_learning_log.v1.jsonl`: L-0001 to L-0133, appended through `campaign/_append_learning_log.py`
  (fields: id, date, stage, element, observation, recommendation, verdict, metric, evidence_refs).
- `orchestration_metrics.v1.json`.
- `BIBLE_CHUNKING_METHOD.v1.md` to `v9.md`: the cross-generation method record (OW-17 a). It is re-versioned and never
  overwritten, and it is checked by a method-record check at each close.
- `method_change_proposals.v1.jsonl`: OW-17 (c), one proposer per book at its close and an adjudicator who is
  neither proposer nor writer. Its fields include `change`, `evidence_from_this_book`, `blast_radius`, `adjudication`
  and `landed_in_version`.
- `METHOD_PROPOSER_BRIEF.md`.
- `ERROR_PATTERN_LEDGER.v1.md`: owner directives (OW-n) and error patterns (E-n), each with its cause and controls.
- `RESUME_PROMPT_CURRENT.md`: the resume carrier.
- `M8_PUBLIC_TRANSPARENCY_README.md`, and a public README in the repository (`docs/bible-chunking-campaign/README.md`;
  refreshed only with the owner's word).
- Per book, `sp_durable/<Book>/freeze/CYCLE_STATE.md`: the chronological log of every decision and landing. A
  snapshot of Revelation's is pinned.
- DAD lesson intake (another repository). Major lessons and ledger deltas are routed there with provenance.
  - REPORTED from the orchestrator's memory: the last ingested ledger entry is E-68. Not re-verified.
  - If that holds, E-69 to E-93 and OW-41 to OW-44 have not been ingested.
- The orchestrator's own cross-session memory (`memory_snapshot/*.md` copies are pinned). It is private to the
  assistant and is not a project record.

## C. What the orchestrator plans to record, and when

1. **Now:** a CYCLE_STATE section stating the order, with the owner's words verbatim and the plan.
2. **Now:** a learning-log entry L-0134, covering:
   - the owner's direction (an original-language layer; Scripture interprets Scripture; faithfulness through tiers);
   - why it was asked for at this point (the gap: no lemma or parsing data, so grammatical claims stay INFERRED);
   - the persistence order.
3. **Now:** an orchestrator memory entry, so later sessions recall the order.
4. **At the next quiet point** (the ledger is pinned while any lane's brief pins it): owner directive OW-45 in the
   ledger. It holds the owner's words verbatim, the order's scope, the per-file download rule, the faithfulness
   rule, and the persistence rule.
5. **After the owner's per-file yes:** stage each file under `greek_substrate/` (or a Hebrew sibling) with a staging
   receipt, and build a concordance and lexical tool. Its scope:
   - lemma occurrences across the canon (MEASURED);
   - Greek-Hebrew ties (from a lexicon that records them, REPORTED);
   - lexicon entries (REPORTED).

   Add the tool's outputs as pins to the Fable L2 (original-language) lens for every Revelation part, and to writers
   W8 to W10 (W1 to W7 were launched without it).
6. **At Revelation's close:**
   - the close proposer gets this as a method-change proposal, with its evidence;
   - the method record becomes v10, with a section on the lexical layer and a section on how the method improved
     during the run;
   - the playbook becomes v7;
   - DAD intake for the ledger delta.

## D. Lessons from this session that so far live only in Revelation's CYCLE_STATE (INFERRED: none has reached a durable record)

- **A Phase 0 boss brief named two clock times**, which the E-62 gate read as references to no Revelation verse. It
  refused the launch; nothing was sent.
- **A lane stopped by an outage (an expired sign-in, or the process exiting) was resumed in place by a message**, three
  times, with no relaunch. Every one landed verified.
- **A whole-file digest pin on a file that is retrofitted at every lane (`build_launch.py`) broke a harness.** The
  boss ruled the remedy: copy it unpinned and record its digest.
- **An install ran after the check before it had failed** on a path-format error, because the commands were not
  chained to stop on a failure. The outcome was verified correct afterwards: 12 of 12 files equal their verified
  sources.
- **A writer's private script held typed Greek search keys.** None was in any row, and it was replaced before any
  MEASURED claim.

## E. Open questions for the check lanes

1. Would sections B and C together let a later re-run, or the end-of-Bible check, find quickly how the method was
   done, how it improved over time, each iteration and why, and every lesson?
2. Is there one front door for that, or must a reader already know the file names? If there is none, what exactly
   should it be, where should it live, and what keeps it current?
3. Do lessons leak? Are there lessons that stay only in a per-book CYCLE_STATE, a lane's report, chat, or the
   assistant's private memory, and never reach a durable, findable record? What control would catch that?
4. Is anything in the owner's message 6 not covered at all?
