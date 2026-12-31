import re
p = "gen_w8.py"; s = open(p, encoding="utf-8").read()
def rep(a, b, n=1):
    global s
    c = s.count(a)
    assert c == n, (c, a[:70])
    s = s.replace(a, b)
# bare Greek (E-15b): no curly quotes around Greek
rep('return "\\u201c%s\\u201d (%s:Rev.%d.%d)" % (g(c, v, i, j, w), w, c, v)', 'return "%s (%s:Rev.%d.%d)" % (g(c, v, i, j, w), w, c, v)')
k = s.count('\\u201c{g('); s = re.sub(r'\\u201c(\{g\([^}]*\)\})\\u201d', r'\1', s); print("bare refs", k, s.count('\\u201c{g('))
rep("Strongest", "Main", 0) if "Strongest" not in s else None
s = s.replace("The strongest rival", "The main rival")
# register fixes
rep("and the bowl narration of P28 says nothing further (INFERRED).", "and the bowl narration ends there (INFERRED).")
rep("so the showing gives way", "so the showing gives way")
rep("yet its object is the woman already in view, so it continues the scene and opens nothing (INFERRED).\",",
    "yet its object is the woman already in view, so it continues the scene (INFERRED).\",\n     \"That second seeing verb opens nothing new (INFERRED).\",")
rep("\"No RP pilcrow at 17:1 or 17:7 in pmarks_Rev.json (EXTRACTED).\",\n        \"Why a chapter's opening verse shows none is UNAVAILABLE, so the row rests nothing on that silence (UNAVAILABLE).\",",
    "\"No RP pilcrow at 17:7 in pmarks_Rev.json (EXTRACTED).\",")
rep("calls for insight, but it comments on what precedes and follows alike and opens nothing (INFERRED).\",",
    "calls for insight and comments on what precedes and follows alike (INFERRED).\",\n     \"That saying opens nothing by itself (INFERRED).\",")
rep("That close is weak, because the speaker of 17:15 goes unnamed and is most naturally the same angel, so 17:14/17:15 is a pause within one explanation and the row is held at medium_low (INFERRED).",
    "That close is weak, because the speaker of 17:15 goes unnamed and is most naturally the same angel, so 17:14/17:15 is a pause within one explanation and confidence is lowered (INFERRED).")
rep("since one speaker explains throughout and book_strategy_Rev.md names that span as its interpretation example (REPORTED).",
    "since one speaker explains from 17:7 to 17:18 and book_strategy_Rev.md names that span as its interpretation example (REPORTED).")
rep("\"It is not taken because that row would run to twelve verses, past the three to nine the strategy gives as guidance, and the renewed formula at 17:15 offers the clearest pause inside the speech (INFERRED).\",",
    "\"That span would run to twelve verses, past the three to nine that book_strategy_Rev.md gives as guidance (REPORTED).\",\n     \"The renewed formula at 17:15 offers a plain pause inside the speech (INFERRED).\",")
rep("which answers the woman first shown at 17:3 (INFERRED)", "which answers the woman shown at 17:3 (INFERRED)")
rep("\"It is kept as a live rival, and this row is medium_low, because the cut at 17:14/17:15 rests on a renewed formula and a change of topic, not on a change of speaker (INFERRED).\"]",
    "\"It is kept as a live rival, and confidence is lowered, because the cut at 17:14/17:15 rests on a renewed formula and a change of topic (INFERRED).\",\n     \"The speaker does not change at that seam (INFERRED).\"]")
rep("\"The voice is the angel's direct speech from 17:7 through 17:14, with no further seeing reported (INFERRED).\",",
    "\"The voice is the angel's direct speech from 17:7 through 17:14 (INFERRED).\",\n        \"The seer reports no further seeing in that stretch (INFERRED).\",")
rep("\"The cause of a missing pilcrow at a chapter's opening verse is UNAVAILABLE, and nothing is drawn from it here (UNAVAILABLE).\",\n", "")
rep("\"Nothing is concluded from the lack of a pilcrow at a chapter's opening verse, whose cause is UNAVAILABLE (UNAVAILABLE).\",\n", "")
rep("\"No RP pilcrow at 19:1 appears in pmarks_Rev.json, and the cause at a chapter's opening verse is UNAVAILABLE (UNAVAILABLE).\",\n", "")
rep("{Q(18, 9, 0, 10)}, with no speech formula to say who now speaks (INFERRED).\"]",
    "{Q(18, 9, 0, 10)} (INFERRED).\",\n     \"No speech formula at 18:9 says who now speaks (INFERRED).\"]")
rep("The voice first summons a group,", "The voice begins by summoning a group,")
rep("\"A second rival joins 18:9-18:10 to the voice of 18:4, since 18:9 has no speech formula of its own to mark a new speaker (INFERRED).\"]",
    "\"A second rival joins 18:9-18:10 to the voice of 18:4 (INFERRED).\",\n     \"No speech formula at 18:9 marks a new speaker (INFERRED).\"]")
rep("so the refrain closes this group's lament (INFERRED)", "so the refrain closes the group's lament (INFERRED)")
rep("\"The inventory of goods in 18:12-18:13", "\"The list of goods in 18:12-18:13")
rep("the cry's last clause {Q(18, 17, 0, 7)} runs into 18:17", "the cry's closing clause {Q(18, 17, 0, 7)} runs into 18:17")
rep("so that the cry's last clause stays with its group", "so that the cry's closing clause stays with its group")
rep("while that verse's first clause still belongs to the earlier cry", "while that verse's opening clause still belongs to the earlier cry")
rep("{Q(18, 20, 0, 4)}, without a speech formula and with a change of addressee, and gives as ground {Q(18, 20, 13, 22)} (INFERRED).\",",
    "{Q(18, 20, 0, 4)}, with a change of addressee, and gives as ground {Q(18, 20, 13, 22)} (INFERRED).\",\n     \"No speech formula introduces 18:20 (INFERRED).\",")
rep("\"It is not taken because 18:20 has no speech formula to open a row and a one-verse row there would stand outside the strategy's candidates (INFERRED).\",",
    "\"It is not taken because a one-verse row at 18:20 would stand outside the one-verse candidates listed in book_strategy_Rev.md (REPORTED).\",\n     \"18:20 also lacks a speech formula to open a row (INFERRED).\",")
rep("\"The address of 18:20 goes to heaven and to the faithful, a change of addressee after the cries about the city, and its speaker is not named (INFERRED).\",",
    "\"The address of 18:20 goes to heaven and to the faithful, a change of addressee after the cries about the city (INFERRED).\",\n        \"The speaker of 18:20 is not named (INFERRED).\",")
rep("\"It is not taken because 18:24 has no opening signal of its own and its first words join it to the saying before it (INFERRED).\"]",
    "\"It is not taken because the opening words of 18:24, {Q(18, 24, 0, 3)}, join it to the saying before it (INFERRED).\",\n     \"18:24 carries no opening signal of its own (INFERRED).\"]")
rep("\"It is not taken because the opening words of 18:24, {Q", "f\"It is not taken because the opening words of 18:24, {Q")
rep("\"Where the angel's words of 18:21 end is open, which the strategy lists as a low-confidence region (INFERRED).\",",
    "\"Where the angel's words of 18:21 end is open, which book_strategy_Rev.md lists among its low-confidence regions (REPORTED).\",")
rep("19:9 opens with a speech formula that names no speaker, {Q(19, 9, 0, 4)}, so what follows is reported hearing with no vision formula governing it (INFERRED).\",",
    "19:9 opens with a speech formula, {Q(19, 9, 0, 4)}, and what follows is reported hearing (INFERRED).\",\n     \"The formula names no speaker (INFERRED).\",\n     \"No vision formula governs 19:9-19:10 (INFERRED).\",\n     \"book_strategy_Rev.md lets a beatitude verse open a row where a speech formula heads it, naming 19:9 (REPORTED).\",")
rep("[WARRANT-onset:near] a speech formula with no named speaker", "[WARRANT-onset:near] an unnamed speaker's formula")
rep("\"m_w8.py finds no angel named in 19:1-19:10, while chapters 17 and 18 name one at 17:1, 17:7, 18:1 and 18:21 (MEASURED).\",",
    "\"m_w8.py finds no angel named in 19:1-19:10 (MEASURED).\",\n        \"m_w8.py finds the angel stem at 17:1, 17:7, 18:1 and 18:21 in chapters 17 and 18 (MEASURED).\",")
rep("\"The command to write points toward the risen speaker of the opening chapters,", "\"The command to write points toward the speaker who gives it in chapters 1 to 3,")
rep("\"The words of Jesus were weighed for a red-letter layer, and none is marked because the speaker is contested (INFERRED).\",",
    "\"The row leaves the red-letter question open because the speaker is contested (INFERRED).\",")
rep("\"The two differ in the form of the verb of fulfilment only (INFERRED).\",", "\"The two differ in one verb form, the verb of fulfilment (INFERRED).\",")
rep("and m_w8.py finds the relative clause with the second-person verb of seeing at 17:8, 17:12, 17:15, 17:16 and 17:18 (MEASURED).\",",
    "and m_w8.py finds the verb of its relative clause, {Q(17, 8, 3, 4)}, at 17:8, 17:12, 17:15, 17:16 and 17:18 (MEASURED).\",")
open(p, "w", encoding="utf-8", newline="\n").write(s)
print("patched")
