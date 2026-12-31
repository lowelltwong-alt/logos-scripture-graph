# Romans: does each named word carry the SBLGNT sign? (2026-12-21)

Asked for by the coordinating session. No model was run and no closed file was changed.

**Read:** `rows_v1_final.jsonl` e575a241384a, every text field of 86 passages; `Rom_sbl.txt` 9c179cfd8467, which prints the signs. The apparatus was not opened.

**No sign is placed on a wrong word.**

| What was tested | Result |
|---|---|
| Greek strings in the rows that carry a sign | 221; each stands sign for sign in the verse named beside it |
| Greek quotations tied to an SBLGNT verse, with or without a sign | 229; each matches the edition, so none leaves a sign out |
| The matcher itself | a sign moved by one word was refused in 39 of 39 trials |
| Verses called a sign site, or called free of signs | all right in all 86 passages; every sign verse inside a passage's span is named somewhere in it |
| Statements in words only ("three signs at 2:13", "a sign before its formula" at 3:4, "two signs" at 1:24 and the like) | read one by one against the edition; right, except the three below |

**Three statements to tidy (in the waiting list, ROM-CW-10 and 11):**
- **W5-006, 9:3 (unclear):** "a verb form and an order inside a sign". Only the order stands inside the pair. The verb form comes two words before it opens.
- **W3-011, 6:1, and W8-001, 14:4 (loose):** "inside" a sign, where the word carries a single-word sign. The word is the right one. The judge of part 1 had called this wording false at 2:16, and it was corrected there only.

**Decision notes:** `disputes.json` places no sign on a word wrongly. Its one case, 2:16, tells the story of that correction.

## How many labels, and in what forms

The rows speak of signs in **245 statements that name 339 verses** (a verse named twice counts twice). The edition carries 229 sign openings in 163 verses of Romans.

| Where | Statements | Verses named |
|---|---|---|
| rationale | 24 | 28 |
| evidence references | 53 | 21 |
| signal list | 62 | 119 |
| device notes | 106 | 171 |

1. **Verse lists** ("SBLGNT sign sites at 3:2 and 3:4", "none", "a difference verse, not a sign site"): the bulk. Tested by script: is there a sign anywhere in that verse? This doesn't show which word carries it.
2. **Greek words printed with their sign:** 221. Tested by script, sign for sign.
3. **Statements in English words about which word carries the sign, or how many there are:** 18, read by me and not by script: 1:24, 2:13, 2:16, 3:4, 5:6, 6:1, 6:11, 8:28, 9:3, 9:19, 11:13, 12:20, 14:4, 15:16, 15:18, 15:27 and two at 16:24.

So "no sign on a wrong word" rests on forms 2 and 3. I found the statements by the word "sign" and the field name `sbl_variant_sites`; one put in other words could be missed. One reader read form 3.

**Not covered:** what stands behind a sign, which only the apparatus shows; the scholar record and other files built from the rows.

Scripts: `sg.py` (quotations and verse lists), `sg2.py` (strings with a sign, self-test).
