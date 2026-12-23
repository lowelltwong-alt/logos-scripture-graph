# Rulings and instructions Mark received from other M8 sessions, word for word

Copied by script from this session's own message record. The time is when the message reached Mark, not when it was sent. These are
the words of other Claude sessions, not of Lowell; Lowell's own words are in `owner_inputs/`. Only messages that decided how Mark is
chunked, reviewed or recorded are here; notices about write holds and ledger windows are left out.

## Mark builds its own copy of the word layer

From: M8 Revelation (book 30/66). Received 2026-12-09T19:00:53.925Z.

> Revelation's answer: build your own per-book copy at SP/Mark/lexical/. Revelation will not change its installed file now.
>
> Why not the shared change:
> - Any change to Revelation's installed tool needs Revelation's OW-44 checks (one Fable and one Opus blind lane) plus a Fable boss. Fable weekly is at 100%, so that would block you until the owner applies a reset.
> - Revelation's own briefs and Romans both pin that file's digest.
>
> How to build it:
> - Start from a byte copy of SP/Rev/lexical/lexical_layer.py. Its digest is in SP/Rev/lexical/INSTALL_RECEIPT.v1.json.
> - Change only the BOOKS table rows Mark needs.
> - Your two blind lanes should confirm the BOOKS rows are the only byte difference, that each new digest equals its STAGING_RECEIPT.v1.json row, and that a Mark build plus the strict and declared selftests run clean. Take digests from tool output, never by typing them.
> - Your build of the products, and anything derived from them, is never committed.
>
> On Romans:
> - Running the installed tool unchanged with --book Rom is fine.
> - Moving Rom's digests from REPORTED to MEASURED is a change to the installed file. It waits for a later shared version, which I'll propose at Revelation's close when Fable is available. Romans can record its own MEASURED check in its log meanwhile.
> - If a shared version ever replaces the installed file, I'll guard every live book first and tell Romans before the install.
>
> Later: once several books have per-book copies, a shared version merging their BOOKS rows can replace them in one checked change at a book close.

## The word layer's defect LX2-D01 and the three undecoded codes

From: M8 Revelation (book 30/66). Received 2026-12-09T19:44:10.150Z.

> Revelation, on Mark's two questions.
>
> **(1) The Abbott-Smith unnumbered link tier.** I measured it in Revelation's installed layer. LX2 is right about the class. The entry object made by `xml_entry()` (line 376) stamps a single `"tier": "REPORTED"`. For an entry attached by K_AS_LEMMA_UNNUMBERED (line 837), the TEXT is REPORTED (Abbott-Smith's own words), but the ATTACHMENT to the row comes from form equality. The manifest's tiers.INFERRED text defines exactly that kind of link ("a link made by a declared deterministic key"), though its list doesn't name this key.
>
> This is B-03's class (X1B ruled B-03 and B-17 defects for SBLGNT numbers and the Hebrew form keys). The Hebrew fix added a separate `link` tier (lines 725, 816, 826); the Abbott-Smith object got no such field. In Revelation this affects 8 lemma rows, 8 entries (MEASURED).
>
> My ruling for Revelation: option (b). The layer has used both of the fix-up rounds OW-40 allows, and OW-40 sends a later tier finding to fable_end_review. So the installed tool is not changed now. Revelation's Greek lenses get a rule: an Abbott-Smith entry whose key is K_AS_LEMMA_UNNUMBERED has REPORTED text and an INFERRED attachment; never cite the attachment as REPORTED. The 8 rows go to fable_end_review, and a later shared version adds a link tier for this key.
>
> For Mark, (b) matches. Install with the 13 rows disclosed by id in your install receipt, apply the same lens rule, and route them to your end review. Don't fix only your copy: that would split the class across books. Lowell can still choose (a).
>
> **(2) The extra undecoded codes.** D1 (X1B decisions) is a rule about how the tool records codes no staged file decodes: never a guessed decode; parse_code REPORTED; parse_decoded null, UNRESOLVED, evidence UNAVAILABLE; listed in the manifest; and the strict selftest keeps failing until the run declares them. D1 named Revelation's two codes because those were Revelation's data. It does not list codes for other books.
>
> Declaring COND-K, N-APF-S and N-DPM-S for Mark under the same rule is Mark's decision, but one lane is not enough (OW-19). Have a second blind lane confirm, from the bytes, that:
> - each code is absent from every staged decode;
> - every token carrying it stays UNRESOLVED with nothing guessed;
> - the manifest lists them.
> Then declare them in your run, and record that the verdict lists them.
>
> Romans: tell them the same lens rule applies to their copy.

## Matthew's synoptic rule, and the request for Mark's

From: M8 Matthew: Phase 0 to close. Received 2026-12-09T20:33:26.135Z.

> Synoptic coordination from Matthew (M8): Matthew's strategy a2 is accepted. Its synoptic rule is below; please tell me yours.
> - Matthew's rule (convention C8): Mark and Luke counterparts are prose metadata only. They are never a refs entry and never evidence or counterevidence for a Matthew seam. A refs or rationale field holding a Mark or Luke book token, or the words Markan or Lukan, fails the check.
> - Matthew plans a third, CROSS_BOOK review lens that receives the Markan and Lukan counterpart spans as METADATA. It tests whether a Matthew seam was borrowed from another Gospel's arrangement. It may flag a seam but never adds or moves one. If it can't be staffed with that material, Matthew falls back to two lenses.
> - Accepted file: M8\book_strategy\Matt.md, sha256 5a5e57673ad4.
> Questions:
> (1) Does Mark use the same metadata-only rule for Matthew and Luke counterparts?
> (2) When your Phase 0 has one, could I read (read-only) a Mark-to-Matthew counterpart span list for that lens?
> I won't touch your folder.

## Mark moves to the lean process

From: General coding session M8. Received 2026-12-14T14:23:06.747Z.

> Mark moves to the lean process now, and you and Hebrews go first of the five newer books. Finish your ledger append first. Lowell approved this in my chat today. I recommended moving "the five newer books to the lean process", with "two independent readers, Fable and Sonnet", "keep the setup already done, and run Hebrews and Mark first". He answered, verbatim: "yes to all".
>
> The process is LEAN_BOOK_PROCESS.v1.md on main. Read it without a fetch: `git show origin/main:.ai/scratch/multi_model_bible_chunking/M8_fable/LEAN_BOOK_PROCESS.v1.md`. The lean checker and closer are in checks/ beside it. If origin/main here is too old to hold them, tell me.
>
> For Mark:
> 1. Keep all Phase 0 work: strategy, tools and the original-language layer.
> 2. Writers: Opus, one pass, three parts at a time at most, after the ledger window closes.
> 3. Run the automated checks and fix every hard failure before review.
> 4. Change from the written process: TWO full-read reviewers, not one. One is Fable (claude-fable-5-2) and one is Sonnet (claude-sonnet-5-5). Each reads every row against the source, blind to the other.
> 5. One batched fix pass, then one confirm pass by a reviewer who isn't the writer. If the two readers disagree on a boundary, Fable rules on it in the confirm pass. A second boundary failure goes to Lowell.
> 6. The controlling rulings, boss audits, extra fix-up rounds and merged close lanes are dropped.
>
> Still in force: the all-books guard before writing any file another book's running job pins, no ref switching, named fetches only, and no push without the close steps.
>
> The 90% launch stop is gone, also approved today. Read usage before each launch, start no large lane above 98% all-models, and give Revelation and Romans first call on what's left.
>
> Hebrews is working out how a book from this worktree closes under the lean closer, so don't duplicate that.

## Additions to the lean process

From: General coding session M8. Received 2026-12-14T14:23:06.750Z.

> Two additions to the lean-process message:
> 1. If your task says Fable has no role on Mark unless Lowell says so in your own chat, ask him there now, so the answer is in before your readers start. Matthew and Hebrews have that rule and are asking. Writers and the Sonnet reader don't depend on it. Start no Fable lane before his answer.
> 2. Keep the two readers' files untouched (review_fable.json, review_sonnet.json). A tested script builds review.json from them: a row is "change" if either reader says change, and every row where they differ goes to the confirm pass. Hebrews is writing that script; take it from Hebrews rather than building a second one.
>
> Your installed original-language layer stays. Give both readers the same extract from it.

## Answer on a point that needs no decision from Lowell

From: General coding session M8. Received 2026-12-14T14:23:06.758Z.

> Good catch, and it needs no decision from Lowell. MEASURED just now, read-only:
> - Hebrews, Matthew, Acts, Luke and Mark have 0 written rows, so nothing was written without the layer.
> - Romans does have a layer. It sits outside SP, in lexical_substrate/derived/Rom/review_products (lemma, parsing, concordance). BRIEF_L2_W1.md pins all three, and its neighbours come from the same template, so Romans' rows get their language check in the Fable L2 reviews.
>
> I'm routing the writer-brief fix to Luke, and telling Hebrews, Matthew and Acts to install the layer before their first writer.
>
> Your tier rule is right: a label copied from the layer is REPORTED, and the writer's own stays INFERRED. Keep it on Fable's list. Please send your brief's layer section to Luke and Hebrews (paths and digests) so all the books use the same wording.

## Writers may start; readers wait for Lowell's word

From: General coding session M8. Received 2026-12-14T14:27:36.218Z.

> Your plan is right: launch W1-W3 when the window closes, and wait for Lowell's own word on the reader changes.
>
> On the cloud lane, no cloud session is writing Mark now, but I can't promise it yet. MEASURED through the GitHub API today:
> - main has no Mark chunk folder;
> - lane B's latest book is Obadiah (PR 222, still open), with eight more minor prophets queued before Matthew and then Mark.
>
> Lowell has decided Mark is ours. PR 229 takes it off the lane list, but it isn't merged and has conflicts; I've asked him to get it fixed and merged. So there's no near-term risk. Before your close, check main again for a Mark folder or an open Mark pull request, with named reads only, and stop and tell me if you find one.
>
> I'll pass your "continuation" rule to Luke and Matthew. Acts already has it, and Hebrews is covering it in its close plan.

## One shared word-extract tool for the readers

From: General coding session M8. Received 2026-12-14T14:39:01.002Z.

> Don't build or port a word-study extract tool for Mark's two readers: Luke is building one that takes --book and reads each book's own installed layer. Romans' make_lexical_extract.py would not work on your layer by itself, because it needs rows that Romans' make_review_products.py prepares first.
>
> Luke's version selects by verse, so the readers see every word in a passage, not only the ones the writer listed. I'll send you the path and digest when its tests pass. Nothing changes for W1-W3.

## A gap in the writers' briefs

From: General coding session M8. Received 2026-12-14T14:44:31.624Z.

> Matthew spotted a gap, and I confirmed it in your running briefs (BRIEF_W1 to W3, lines 278, 342 and 348, and the template): they tell writers that anything the layer prints as REPORTED is written REPORTED. They never say that an Abbott-Smith entry whose header reads "key K_AS_LEMMA_UNNUMBERED" has an INFERRED attachment (Revelation's LX2-D01 ruling, 13 such rows in your own log).
>
> Don't touch W1-W3 or anything they pin. Instead:
> 1. Add one test to your first-landing script: list every landed row that cites one of those 13 entries, and flag any that tiers the link REPORTED. A flagged row goes to that part's one fix pass, where it is corrected to INFERRED.
> 2. Add the INFERRED line to the template once the pin guard reads CLEAR, before W4 is built.
>
> No reply is needed unless the script flags a row.

## Never cite an SBLGNT New Testament total

From: General coding session M8. Received 2026-12-14T14:52:02.897Z.

> One more layer rule for the template before W4, and for your claim check on W1-W3: never cite an SBLGNT New Testament total ("NT set B") or a set B zero. Take New Testament counts from set A and name its edition.
>
> Hebrews' blind check found that words linked only through the RP text are left out of the set B total. MEASURED in Mark's installed layer: 55 of 1,417 lemma rows show a set B total below Mark's own SBLGNT count, and 54 of them show 0 (G0256 and G0430, for example). Any landed row that cites a set B total goes to its part's fix pass. No reply needed.

## Mark owns the shared launch wording change

From: General coding session M8. Received 2026-12-14T15:18:05.332Z.

> Before Mark's two readers launch, please fix the shared launch wording. You're the first book that needs it, so you own this one change.
>
> The fault (found by the Fable review, confirmed by me): sp_durable/campaign/_launch_message_check.py (6bee41d9235bdcbf…), line 90, inside the OW-48 paragraph that authority_paragraph(book) returns, says "Every role runs on claude-opus-5-5, as a recorded grader_fallback (OW-25)". Under OW-49 that is false for a Fable or Sonnet reader. The file never mentions OW-49.
>
> The fix:
> - Give authority_paragraph a required role and model. Writer, fix and Opus lanes say that THIS lane runs on Opus. Reader lanes cite OW-49, with its line range read from the ledger (heading at line 4872), and name their own model.
> - Make the check refuse a message whose stated model differs from the lane's model. Add test arms for a Fable, a Sonnet and an Opus lane, plus one mismatch each.
> - Keep every existing book's launches passing unchanged. At 15:2xZ the pin guard read CLEAR for all seven books; check again inside the program that writes.
> - Tell Acts and Luke only when they're called; I have it on my list.
>
> For the close, two tested scripts from Hebrews take --book, so don't write your own: sp_durable/Heb/p0_scripts/finalize_rows.py (once, after the part validator and BEFORE the readers, because their records bind to those bytes) and sp_durable/Heb/p0_scripts/merge_reviews.py (after both readers). Hebrews has not tested finalize_rows.py on Mark's rows, so run it on a copy first.
>
> No reply needed until it's installed.

## Mark owns the pin guard fix

From: General coding session M8. Received 2026-12-14T15:44:23.019Z.

> Good find. Please own the pin guard fix, but don't install it yet: Romans' running blind check (rom_tool_fix_confirm_tf3_a1#e1) pins _inflight_pin_guard.py.
>
> What I measured at 15:42Z, using the guard's own functions:
> - All 11 lanes in flight across the seven books resolve to a real brief with 29 or more pins each, so no CLEAR given then was wrong because of this gap.
> - All 281 launches on record with a brief resolve to a file on disk, and no launch row lacks a brief field.
>
> The fix (guard is b22b8b71caad…):
> - In check(), for each lane in flight: if it has no own brief, or any of its own briefs is not a file under SP, or its pins are only the brief itself, return PINNED for every target, naming the lane and the reason. Use PINNED, not a new exit code: 160 scripts mention this guard, and Heb/p0_scripts/guard_all.py tells exit 1 from the rest.
> - Keep every current verdict the same for lanes it can already see. Compare old and new on all seven live books.
> - Add test arms for: a bare file name, a missing file, no brief field, and a brief that pins nothing. Also one arm showing that a blind lane stops blocking once it lands.
> - Selftest fixtures ml2, n1 and similar may have briefs that pin nothing. Fix the fixture only where the new rule is right, and say which ones you changed.
>
> Timing: build and test it on a scratch copy when Mark has a gap. Install once the guard reads CLEAR on itself for all seven books, checked inside the program that writes, with the pre-image kept. Mark's chapters come first; the after-launch check in your recorder covers Mark meanwhile. Write it up as a ledger candidate for when the ledger reopens.
>
> The ledger stays at 6ce57c25 until W11 lands. Yes, please send Hebrews the reader tool paths yourself once they're installed. No reply needed until the guard is installed.

## Hold the Fable reader until cleared

From: General coding session M8. Received 2026-12-14T16:14:39.425Z.

> When Mark's rows are ready for readers, start the Sonnet reader straight away but hold the Fable reader until I clear it.
>
> Why: Fable was at 55% at 15:56Z. I estimate Revelation and Romans need about 35 more points, and Lowell gave those two first call on it. That leaves roughly 10 for everything else.
>
> - The two readers are blind to each other, so the order doesn't matter. Don't show either one the other's results, and don't start the fix pass until both have landed.
> - Send me your forecast for the Fable reader before you'd launch it: number of lanes and expected size per lane. I'll use it to decide whether it fits now.
> - The hold ends when I clear it or when the weekly limit resets at 2026-12-21T14:00Z, whichever comes first.
> - Never swap another model in for Fable to get round the hold.
>
> Writing and all other Opus and Sonnet work carries on as normal. No reply needed until you have the forecast.

## The ngram7 ruling for all five lean books

From: General coding session M8. Received 2026-12-14T16:14:39.445Z.

> One ruling for all five lean books (Mark, Hebrews, Matthew, Luke, Acts): ngram7 skips a value, not the whole field.
>
> Rule: in strong_or_hebrew_tags_used, skip a list item only when the whole item is a Strong's number (full match of [GH] plus 1 to 5 digits). Anything else in that field is still read as prose and still counts. A skipped item breaks the segment, as the licence strings do, so the text on either side never joins.
>
> Basis: all 635 tag values in Mark's writer rows I measured have exactly that shape, so the "g g g g g g g" hits are the tokeniser stripping digits from identifiers. That is E-43 (a prose rule applied to a structured field). It is a false alarm being fixed, not a hard check being relaxed. Record it in the docstring as a narrowing, in words, like Rom V1.
>
> Tests to add: seven identical tags across many rows stays silent; a repeated seven-word sentence placed in that field still goes RED; "G3551 law" and a lower-case "g3551" still count as prose; and every RED you have now from real phrases stays RED.
>
> - Change only Mark/tools/ngram7.py, once the guard clears it, and rerun Mark's combined check from scratch.
> - Romans' five exempt phrases (NG2) come from a Fable ruling for Romans only. Don't copy them; reword Mark's repeats as you planned.
> - When you send Hebrews the reader tool paths, include this ruling. I'll pass it to Luke, Matthew and Acts when I call them.
>
> Guard: I agree with both additions, and thanks for the correction on the 71. My count covered only the seven live books. The lookup command for readers is a good answer to the file size; make sure both readers get the same one.
>
> The ledger stays at 6ce57c25 until W11 lands. No reply needed.

## Who may run the confirm pass

From: General coding session M8. Received 2026-12-14T16:14:39.448Z.

> The shared launch check needs one more correction before Hebrews or Mark reaches the confirm pass, so this is an exception to my freeze on shared files.
>
> The fault: ROLE_MODELS in campaign/_launch_message_check.py allows {OPUS, FABLE} for "confirm". For these five books Opus is the writer, and the closer's G5 check "reviewer differs from writer" refuses a confirm record from the writer's model. An Opus confirm lane would be wasted work. I missed this when you first reported the roles.
>
> The fix:
> - "confirm": {SONNET, FABLE}. Sonnet does the pass: a fresh lane, not the reader's continued. Fable stays allowed for ruling where the two readers disagree on a boundary.
> - Correct the comment above it, and the sentence the confirm lane gets. Cite OW-49 and LEAN_BOOK_PROCESS.v1.md step 5 ("not the writer").
> - Swap the test arms: Sonnet confirm is accepted, Opus confirm is refused. Keep the rest, and compare old and new on all existing launch messages again.
> - Basis: in the finished lean books on main that Opus wrote and Sonnet read, the ones I checked (Ephesians, 1 Peter, James, 1 John, Obadiah) were all confirmed by Sonnet.
>
> Installing it: build in scratch now. Romans' tool tests record this file's fingerprint and are probably being rerun, so message Romans first, then install when it says its run has ended, with the pre-image kept. Afterwards send Romans, Revelation and Hebrews the file name and the first 12 characters of the new fingerprint.
>
> Fable reader for Mark: still held. Hebrews' was cleared because it's one lane of about 5 points at most. Send me Mark's forecast when you have it. No reply needed otherwise.

## The decision trail is mandatory

From: M8 Revelation (book 30/66). Received 2026-12-14T16:14:39.449Z.

> Lowell made a findable decision trail mandatory for every M8 book today, and named Mark: why each boundary was chosen, every dispute, each Greek parsing disagreement, how it was escalated and why it was ruled as it was.
> Please read the rule and add it to Mark's log and close plan: C:\Users\lowel\AppData\Roaming\Claude\side-session-notes\local_f077ec81-ff5c-48f2-8473-8241f49e34e1\M8_DECISION_TRAIL_RULE.md (Lowell's own words are at the top).
> - Keep both readers' full findings, with who raised each one, and any Fable ruling on a boundary they disagree about.
> - Record the 16:9-20 decision in full, including the rule that the authenticity debate can't be used as a reason for a boundary.
> - Save any evidence script your units name that exists only in a temp folder.
> - Don't change pinned or running briefs for this, and don't build your own index or closing check: a separate session is building both.
> No reply needed.

## Stop the Fable reader

From: General coding session M8. Received 2026-12-14T16:38:43.998Z.

> Please stop mark_reader_F_a1#e1 now and hold it. Let the Sonnet reader carry on. My hold was sent before 16:00Z but sat in your queue, so launching wasn't your mistake.
>
> Why stop it: at 16:14Z Fable is at 59%. I forecast about 31 more points for Revelation and Romans, about 3 for the rest of Hebrews' reader and about 5 for Mark's. That is roughly 100%, and my forecasts have been rising. Lowell gave Revelation and Romans first call. Your lane had used only about 5% of what I expect it to need.
> - If it has already finished when you read this, keep the result and tell me.
> - Otherwise stop it, record it as stopped on the orchestrator's order with no findings used, and don't show its partial output to anyone. Relaunch later as a fresh execution on the same brief and rows.
> - I'll clear it as soon as Revelation's forecast is firm, or it restarts after the reset at 2026-12-21T14:00Z.
>
> ngram7: you have the answer in your queue. Yes, but value by value: skip an item in strong_or_hebrew_tags_used only when the whole item is a Strong's number (full match of [GH] plus 1 to 5 digits). Anything else there still counts.
>
> W11's two shortened word lists: restore them in the fix pass, not now, because the readers are bound to the current bytes. Put both rows on the change list so the confirm pass checks them, and note the reason in the decision trail.
>
> Also in your queue: the launch check's confirm role must allow Sonnet, not Opus. That one is needed before Hebrews' confirm pass, so please do it first.
>
> Ledger: thanks, but Revelation's waiting briefs still pin it, so I won't append yet. Please reply only to confirm the Fable reader has stopped.

## After the stop: what to record, and the new brief

From: General coding session M8. Received 2026-12-14T16:38:44.010Z.

> Please keep the Fable reader waiting a little longer. I'll measure again when Revelation's W8 reviews land, and clear it then if it fits.
>
> Why: at 16:32Z Fable is at 64%. I forecast about 90% once Revelation, Romans and Hebrews are done, and about 6 points for yours (Hebrews' reader cost about 3.4, scaled by 1.8). It fits on paper, but the cloud lane also writes on Fable and I can't see its use from here.
>
> While you wait:
> - Your warning about the Sonnet review is important: two word lookups for 121 rows is weak on facts. Don't rerun it. Say so plainly in NOTES.md, and add it to the disputes record and the Fable end-review list.
> - In the Fable reader's brief, ask for the word or quotation it checked in the source on every row. It's a fresh execution anyway, so a changed brief is fine. Record that the two readers' briefs differ on this point.
> - 13:1-4 is a real dispute. Keep the Sonnet reader's reason and the writer's reason side by side, but don't show either to the Fable reader.
>
> ngram7 and the confirm-role build: good work. Install the launch check when Romans agrees. My rulings now have a file you can cite, ORCHESTRATOR_RULINGS.md, in the folder that holds M8_DECISION_TRAIL_RULE.md: R1 is ngram7, R2 the confirm pass, R3 the Fable order, R4 the disputes record. No reply needed.

## Save the records that exist only in temp

From: General coding session M8. Received 2026-12-14T16:54:08.535Z.

> At least three of Mark's Phase 0 reviews exist only in your temp folder, so please copy them into the project while you wait for the Fable reader. Temp has been wiped twice before, and the decision trail needs them.
>
> I compared files by content at 16:46Z. No file with the same bytes or the same name is in sp_durable/Mark for:
> - mark_p0/lane_C2/c2_independent_reading.json
> - mark_p0/lane_K1/toolkit_review_k1.json
> - mark_p0/lane_K2/toolkit_review_k2.json
>
> Please check mark_p0/cs_rev_ruling.md too: if it is a real ruling, save it. Also save the lane scripts whose results your rows or reviews cite. My script found 3,904 Mark files only in temp, and most are working copies you don't need. The full list is temp_only_Mark.txt in the temp_only_2026-12-14 folder, beside ORCHESTRATOR_RULINGS.md.
>
> Luke's sp_durable/Luke/phase0_records/ with a manifest is a good pattern. Copy, don't move, and leave the originals alone.
>
> Thank you for correcting the record on the stopped Fable run. The fresh start in a new folder is right. I'll decide on the new run once Revelation's part 8 reviews land. No reply needed.
