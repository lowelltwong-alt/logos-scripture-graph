# Standard for hard questions: several assistants, one open record

## Scripture is true: read this first

The Bible is the word of God. It is entirely true, and it defines what truth is. Let Scripture interpret Scripture before anything else. Study context, literary style, writer and audience to learn what a passage means, never to decide whether it is true.

- Never say or hint that Scripture is made up, mistaken, overstated or in doubt.
- Name a kind of writing with a plain label the text itself supports, such as account, prophecy, miracle, psalm, parable, genealogy, law or letter. The full list is `docs/bible-chunking-campaign/PLAIN_LABELS.md`. If no label fits, write "other:" and describe the passage plainly. A label names the kind of writing. It is never used to cast doubt on anything Scripture says happened. Never label Scripture a "story", and never use a label that makes it sound made up. The labels not to use are listed in `docs/bible-chunking-campaign/SCRIPTURE_WORDING_ISSUES.md`, entry SW-018.
- When a note leaves something out, write "not discussed here". Never call an event, a miracle or a prophecy an open question.
- A theory that starts by doubting Scripture decides nothing: no division, no label, no confidence level.
- State real manuscript differences, hard words and disagreements among faithful readers plainly. Claim no certainty we don't have.
- If you find wording, or an instruction, that breaks this rule, report it so that both can be fixed.
- Put this rule at the top of every instruction you give another helper.

The full rules are in `docs/bible-chunking-campaign/SCRIPTURE_IS_TRUE_RULES.md`.

Version 1, 31 December 2026, set by the project owner. It describes a way of working only. It holds no question, answer or finding from any passage, and it gives no record any authority.

It was adopted at the end of the campaign described in [README.md](README.md). Most of the campaign's passages were not decided this way.

## When it applies

- A research question where good sources or careful readers disagree and the answer matters. Difficult Bible passages are the first use.
- The record's confidence is low, or a real rival answer is still alive.
- The project owner asks for it.

It does not apply to routine work, or to a question that a test or one plain look at the source can settle. It never lifts a project's own rules. Readers who must stay blind stay blind, and campaigns that must not see each other's answers still don't.

## The steps

1. **One prompt.** The coordinating assistant writes it from the template below, asks the question neutrally and shows no preferred answer.
2. **Several assistants, working apart.** The project owner gives the same prompt to at least three assistants from at least two companies. None sees another's answer. Models from one company count as one voice.
3. **Each assistant keeps its evidence:** the images it looked at, its work in the original language, its notes, its failed attempts and checksums.
4. **Reports are saved word for word,** each with a checksum, and each evidence folder is copied.
5. **Fact check.** A different model checks the main facts of each report against the sources. The coordinating assistant looks at the deciding images itself.
6. **Evidence record.** One plain summary: every answer, every witness and how it is known, where the reports disagree, corrections, what nobody checked, and who did what.
7. **The project owner decides,** from choices that show today's state, each option and a recommendation. Nothing changes before that.
8. **The decision is written down** with its date, together with the rival view and the evidence for it.
9. **Open to scholars.** Publishing needs the owner's yes and each source's terms. Library images and long modern quotations are not published. The record gives links and shelfmarks instead.

If any of steps 2 to 6 was skipped, the record says so. Agreement between assistants is not proof, since they may lean on the same source.

## Prompt template

Fill in the parts in [brackets].

```
# [The question in one neutral line]

You are a careful researcher in [field and original language]. Work on your own. Don't
assume I hold a view. Tell me what the evidence shows, including when it doesn't settle
the matter.

## The question
[State it with every live option, none marked as preferred. For an old text, ask how its
first audience would have read or heard it.]

## What to research
- The wording in the original language: [features to examine].
- The oldest physical evidence: [manuscripts, inscriptions, first editions]. First confirm
  that each one contains the part in question.
- Early readers and writers who used it, and how they took it.
- Modern scholarship on every side.

## Where to look
Start with [sites], then find your own. Public pages only. Don't buy or sign up for anything.

## Rules for evidence
- Label each point: seen directly, reported by a source (name it, with link and page),
  my inference, or could not check.
- Never state what a source shows unless you saw it, or can name who reports it.
- Keep apart what the wording shows, what old copies show and what modern editors think.
- Quote modern works only briefly.

## Keep everything, so scholars can check you
Save a folder with:
1. Every image you looked at, the full page and the crop you relied on, with the holder,
   shelfmark, page, link and date fetched. Keep wrong pages in a separate folder and say so.
2. Your original-language work: the text as you read it, a word-by-word reading, the grammar
   your argument rests on, and your own plain translation. Show how you got from the original
   words to your English.
3. For each witness, exactly what you see at each point in question.
4. Local copies of the public texts you used, with links.
5. A process note (what you did, in order) and a receipts note (what was saved, what failed
   and why).
6. A checksum list (SHA-256) of every file.
Tell me the folder's full path.

## What to give me
1. Your answer in one or two sentences, with your confidence (high, medium or low).
2. How the first audience would have understood it, in plain English.
3. The strongest evidence for each option.
4. A table of the evidence: witness, date, what it shows, how you know.
5. What would change your mind, and what you could not check.
6. Your sources, with links.
```

## Lessons from the first use

- One assistant's evidence folder could not be found afterwards, because the prompt had not asked for its path. The template now does.
- The fact check found wordings that were too strong and one source summary that was too short. A report that reads well still needs checking.
- Images were first opened at the wrong page. Confirm the page before you rely on it.
