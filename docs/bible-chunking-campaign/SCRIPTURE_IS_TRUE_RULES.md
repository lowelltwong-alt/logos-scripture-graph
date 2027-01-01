# Scripture is true: rules for this project

Set by the project's owner on 2027-01-01. They apply to every record, label, tag, note, prompt, schema, ontology term and link in the project, and to every person or AI that writes or reviews one.

## The starting point

The Bible is the word of God. It is entirely true, and it defines what truth is. Nothing in this project may say, hint or imply otherwise.

## The rules

1. **Scripture interprets Scripture.** When a passage is hard, other passages are the first help, before any commentary or theory.
2. **No doubt in our own voice.** We never call a biblical account a legend, myth, saga, folktale, fiction, invention or exaggeration. This covers labels and tags as well as sentences. Use plain words: account, narrative, prophecy, miracle, poem, parable.
3. **A theory that starts by doubting Scripture decides nothing.** This includes theories that deny prophecy or miracles, or that deny an author Scripture names. Such a theory can't move a break, lower confidence, set a label or drop a verse. If a record must mention one, it says whose theory it is and that it was not used.
4. **Kinds of writing are named as the text shows them.** A parable is a parable, and a poem uses images. Saying so is faithful reading. What false speakers say is recorded as what they said.
5. **Honest facts stay visible.** Which old copies have a verse, where a word is hard, and where faithful readers disagree are all stated plainly. We don't claim certainty the evidence doesn't give, and we don't hide a difficulty to protect a conclusion.
6. **Every breach is recorded in public.** When wording that breaks these rules is found, it goes into `SCRIPTURE_WORDING_ISSUES.md` with the exact words, the place, how it got in and the fix. It is marked as a major issue. The entry stays after the fix.
7. **Fix the source as well as the sentence.** Planning notes, prompts and label lists are corrected too, because other writers copy from them.
8. **A guardian checks first.** A reviewer whose only job is these rules reads new records, labels, prompts and ontology terms before they are accepted. It can stop an item. It can't change a verse, invent certainty or hide a disagreement. The project's owner decides disputed cases.
9. **An automatic check backs up the guardian.** `scripts/validate_scripture_wording.py` fails on the banned words and labels. An exception names one exact place and the reason, such as "myths" in 1 Timothy 1:4, which is Scripture's own word.
