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

You are reviewing the Logos master download list. Do not download any source file. Work only on the list files.

Files: master_download_list.csv, image_text_pairs.csv and README.md (read the README's Goal, Rules and Columns first; they define what the list is for and what counts as in scope).

Tasks:
1. Check every row against the Goal and Rules. Flag: wrong or dead official URLs (check with an HTTP HEAD request, nothing larger than 5 MB), unofficial or pirate sources, licence statements that don't match the source's own terms page, wrong rights class, wrong format group (images vs machine-readable text), and duplicates (same work listed twice under different IDs).
2. Find gaps: important items nobody has listed. Look especially at Greek NT and Septuagint papyri and codices, Hebrew Bible manuscripts, ancient versions, early printed Bibles, critical editions, lexicons, the church fathers' and theologians' commentaries, homilies and letters to each other, patristic Scripture-citation data, and open machine-readable Bible datasets. For each image witness, look for a machine-readable transcription and pair them in image_text_pairs.csv.
3. Mark the "Quotes Scripture" column for fathers, commentaries and letters (Very heavy / Heavy / Moderate).
4. Add new rows in exactly the same columns, with IDs prefixed `new.`, Status "Not yet listed (gap)", and "Listed in: Codex". Fix errors in place and describe each fix.

Output: open a pull request on the branch your session allows, changing only the list files (and a short CHANGES note listing every fix and addition with its reason and the source page you checked). Follow the repo's AGENTS.md conventions for task IDs, handoff and commit trailers. Do not change any other files. Only the owner decides source rights; mark anything uncertain "Check terms".
