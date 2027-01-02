# Red-Team / Pre-Mortem — T423 Fork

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

**Status:** fixes applied — see `REDTEAM_PREMORTEM_REPORT.md`; compare script + validators landed; ready for set-and-forget M1 marathon start after owner OK.

## Instructions for reviewer AI

1. Open and follow **every step** in:
   ```
   .ai/prompts/multi_model_whole_bible_chunking_redteam_premortem_prompt.md
   ```
2. Write your report here:
   ```
   .ai/scratch/multi_model_bible_chunking/redteam/REDTEAM_PREMORTEM_REPORT.md
   ```
3. Do **not** chunk the Bible. Review only.
4. End with verdict: `GO` | `HOLD` | `ABANDON_FORK`

## Owner handoff (paste to another AI)

Copy this block into a new chat with Codex, Claude, or Gemini:

---
You are an independent red-team reviewer for the Logos Scripture Graph repo.

Read and execute exactly:
`.ai/prompts/multi_model_whole_bible_chunking_redteam_premortem_prompt.md`

Write output to:
`.ai/scratch/multi_model_bible_chunking/redteam/REDTEAM_PREMORTEM_REPORT.md`

Assume the fork already failed in 30 days — write the pre-mortem narrative explaining how.
Attack all attack surfaces A–H in the prompt.
Verdict must be GO, HOLD, or ABANDON_FORK with minimum fixes before any marathon starts.

Do not chunk the Bible. Do not write canon surfaces. Read-only review except your report file.
---

## After review

Owner reads report → if GO or HOLD with fixes, apply minimum fixes → then start M1 marathon only.
