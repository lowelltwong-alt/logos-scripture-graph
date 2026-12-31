# Your own step-one ruling 176cec63e2d2, reading copy, file 3 of 3
    how: work/s02_bytes.py struct; grep on book_strategy_Rev.md
    result: confirmed
  - (14)
    claim: 8:1 and 8:2 token parses: rp:Rev.8.1:1 adverb G3753, sbl:Rev.8.1:1 conjunction with sign G3752 (INFERRED link), rp:Rev.8.1:6 A-ASF G1442, rp:Rev.8.1:13 N-ASN G2256, rp:Rev.8.2:1 V-2AAI-1S, rp:Rev.8.2:4 N-APM, rp:Rev.8.2:11 V-API-3P, rp:Rev.8.2:14 N-NPF
    how: work/s05_layer.py on W4_word_study.v1.jsonl
    result: confirmed
  - (15)
    claim: W4-011 (8:2-8:5): every Greek run and the WEB quotation are exact at their cited verses; the strategy lists the storm list as closing-side texture at 8:5 (line 66), grades 8:5/8:6 C with the rival 8:2-8:6 (line 172) and calls KAI_EDOTHE row-internal (line 51); the device inventory's usage notes call the bare seeing formula frequent and weak alone; 8:3 is not in cal_no_onset
    how: work/s02_bytes.py quotes W4-011; sed and grep on book_strategy_Rev.md and rev_device_inventory.json; work/s03_more.py plan
    result: confirmed
  - (16)
    claim: 8:3: SBLGNT has one sign, on a verb form that differs from RP; 8:4 and 8:5 are the same in both witnesses apart from capitals; 8:6 has one sign after the words the rows quote; the phrase 'before God' stands in 8:2 and ends 8:4, and 8:3 ends 'before the throne'
    how: work/s03_more.py heads 8.3 8.6 500 sbl; heads 7.14 8.7 400
    result: confirmed
  - (17)
    claim: 8:5 token parses: the third verb rp:Rev.8.5:15 is followed by no accusative except the two words of 'to the earth'
    how: work/s05_layer.py rp:Rev.8.5 on W4_word_study.v1.jsonl
    result: confirmed
  - (18)
    claim: Both-sides test of 8:5/8:6 with the accepted rows for 8:6 and 8:7 (packet Z1): the row for 8:6 argues the same seam from the far side on the same facts (storm list ending 8:5, change of participants, no device family at 8:6, RP pilcrow at 8:6), keeps the rival 8:2-8:6 open and holds medium_low; nothing in it contradicts the row for 8:2-8:5. My boundary ruling on 8:5/8:6 is unchanged after reading it.
    how: packet Z1_neighbour_8_6.md read whole; facts re-measured on Rev_rp.txt, pmarks_Rev.json and rev_device_inventory.json by work/s02_bytes.py and work/s03_more.py
    result: confirmed
  - (19)
    claim: Packet Z3 (the rest of the four reviewers' files) read whole. It changes no disposition of mine. It made me reword two replacement texts (corrections for the rows of 8:1 and 8:2-8:5 arising from L1-W4-001 and L1-W4-002) so that they add no Greek quotation, because a reviewer's note shows that a row's own count of its Greek quotations goes stale when a correction adds one. It also led me to carry the parse disagreement at 7:11 into end_review and to check that no Abbott-Smith entry in the extract is attached by the unnumbered key.
    how: Z3_rest_of_reviews_W4.md read whole; work/s05_layer.py rp:Rev.7.11:5 sbl:Rev.7.11:5; grep for K_AS_LEMMA_UNNUMBERED on W4_word_study.v1.jsonl (two lines, both 'no Abbott-Smith entry by ...' notes, no attachment)
    result: confirmed
  - (20)
    claim: The writer bindings of the T1B, T3B and FXB rulings were read (7, 7 and 5 items) and my replacement texts keep them: mark denials are written 'no RP pilcrow', no decimal number, no typed Greek, no Greek quotation across verses
    how: work/s06_bind.py on the three ruling files, keys writer_brief_rules and writer_brief_bindings
    result: confirmed
  - (21)
    claim: The corrected rows pass the pinned validators: writer-part validator GREEN with tiling EXACT and no problems or warnings; tiling GREEN over 6:1-8:5; citation sweep GREEN; mark check GREEN with 0 flags and 0 warns; validator suite hard_status GREEN, no dead members, Greek normaliser ok=216 fixed=0 defects=0 (the same 216 the reviewers report for the landed rows), triage flags 497 (the reviewers report 489 on the landed rows; flags are questions, not failures, and I did not read them one by one)
    how: _validate_writer_part_rev.py --part W4, check_tiling.py --range Rev.6.1-Rev.8.5, citation_sweep.py, check_marks.py and run_validator_suite.py, each run by its pinned path on work/W4_rows_corrected.jsonl
    result: confirmed
  - (22)
    claim: The applier, run in digest-only mode on the draft of this ruling, matched each of the 20 corrections exactly once in order and printed the result digest dd1fd95649f697266f3f5eea9b7da7cdec292c912ab23c4658d6453b6f5f68ac, equal to the digest of my own corrected copy
    how: apply_part_ruling.py --part W4 --ruling work/draft_ruling.json --digest-only (rc 0, writes nothing)
    result: confirmed
  - (23)
    claim: An open point of one reviewer: whether the RP words the rows for 7:1-7:8 and 7:9-7:12 quote from 7:9 meet an SBLGNT sign or are broken in SBLGNT. 6 RP quotations cited to 7:9 were tested; each stands in SBLGNT's 7:9 as an unbroken run of the same words with no sign-bearing word inside it (letters compared, accents and punctuation set aside): all true. No SBLGNT disclosure is owed for them.
    how: work/s07_build.py on work/W4_rows.jsonl, Rev_rp.txt and Rev_sbl.txt
    result: confirmed
  - (24)
    claim: The corrections add and remove no Greek run in any row: the multiset of Greek-script runs of every row is the same before and after
    how: work/s07_build.py comparing the landed rows with work/W4_rows_corrected.jsonl
    result: confirmed
unresolved_uncertainty:
  - (1)
    what: Order of work. Each passage's reviews discuss both of that passage's edges, so when I opened the reviews for 7:9-7:12, 7:13-7:17 and 8:1 I read reviewers' remarks on the next boundary (7:12/7:13, 7:17/8:1, 8:1/8:2) before I had saved my own 'before the reviews' ruling on it. Each of those three rulings says so. The rulings on 6:17/7:1, 7:8/7:9 and 8:5/8:6 were saved before any review of them was opened.
    why_it_matters: The brief wants each boundary judged before anything points to it. For three boundaries that was not fully possible with the packets as cut; my view on each rests on bytes I measured myself.
  - (2)
    what: I saw no earlier boss ruling on part W4 or W2, no accepted row of W4 or W2, and no file quoting one. Packet Z1 shows two accepted rows of part W5 (8:6 and 8:7), as the brief intends; the reviewers' notes mention the first of them as context.
    why_it_matters: Step two compares this ruling with earlier ones; this ruling was made without sight of them.
  - (3)
    what: Four of my early script runs printed more than the session's output limit, and the session's own tooling saved their full output to files under C:\Users\lowel\.claude\projects\C--Users-lowel-OneDrive-Desktop-Git-Projects-03-World-View\9c1714af-600f-4fcc-bdef-ab98f3be8902\tool-results\ (benyrp4yd.txt, btdkcekz8.txt, bcqg3ekms.txt, bm1ohz7co.txt). I did not write those files, did not open them, and re-ran each script with smaller output. Every file I wrote is under OUT.
    why_it_matters: The brief orders a stop if anything is written outside OUT. I read that rule as covering this lane's own writes and treated the session's saved output like its transcript; the orchestrator may judge otherwise, so the paths are given exactly.
  - (4)
    what: What I read and how. The thirteen packets were each opened whole, once, with the file-reading tool. The four lens JSON files were hashed and not opened (the packets hold their text). book_strategy_Rev.md was read in the sections copied into the brief and otherwise by line (11, 45, 51, 66, 145, 171, 172, 222, 229 in part, 231 in part, 242, 253, 255 in part, 269 in part). TOOLKIT.md, greek_lib.py, rev_lib.py, verse_inventory.json and web_greek_offset_map.json were hashed and not read; I imported no library and used my own small scripts on the witness, mark, inventory, plan and extract files. rev_web_departures.v1.json was only scanned for chapter 7 and 8 references (it shows 8:7 and a string '7:2' that I did not trace); two reviewers report no departure entry inside 7:1-8:5 (REPORTED).
    why_it_matters: The reading measure counts the packets; a fact that lies only in a file I did not read is not vouched for here.
  - (5)
    what: All eleven rows of the part use 'near side' in the rationale for the earlier verse of a seam and 'near' in the evidence entries for the row's own verse (one reviewer's finding on another row of the part, which is another judge's to rule). It applies to my five rows as well; I gave it no ruling.
    why_it_matters: If that finding is upheld as a part-wide correction, my five rows need the same change, and it would touch fields I have corrected.
  - (6)
    what: gen_w4_rows.py, the writer's script named beside the rows' MEASURED claims, is not pinned to this lane. I re-measured the facts with my own scripts. The rows' own counts of their Greek quotations follow the writer's segmentation and were not re-run; my corrections add and remove no Greek run (checked by script on the corrected copy).
    why_it_matters: MEASURED in the rows is confirmed as to the results, not as to the writer's script.
  - (7)
    what: One Greek reviewer notes twin pairs whose decoded case, gender or number differ only because one parsing scheme gives none: in my rows the indeclinable numeral 'twelve' of 7:5-7:8 (twelve times), 'seven' in 8:2 (twice) and the vocative of 7:14. They are not in end_review; only the pair at 7:11 is.
    why_it_matters: If the end review counts one-sided decodes as disagreements, these belong on its list too.
  - (8)
    what: The confidence of the row for 7:9-7:12 stays 'high' by my ruling, with its grounding sentence corrected; one reviewer thought the word itself doubtful. This is a judgement, not a byte fact.
    why_it_matters: A different view of how much the rival 7:9-7:17 weighs would lower it to medium; no boundary would move.
greek_collation:
  strings_checked: 13
  all_found: true
  method: work/s07_build.py: no Greek was typed into this file. The Greek in it is carried by script from the landed rows (the old and new text of corrections 1 and 12 and one claim text), whose quotations were first verified against the witness files. After assembly every Greek-script run of this file, signs kept and nothing normalised, was tested as an exact substring of a verse line of Rev_rp.txt or Rev_sbl.txt.
e19_selfreport: I ran no listing and no glob, no existence check and no recursive search. Every Read, grep, sed, hash and script call named one exact file path written in the brief, or a file of my own under OUT; no call named a directory or used a wildcard. I opened no transcript, .output file, tool-result file or compaction summary.
limit: one BOSS ruling on one part; candidate-only, non-authorizing research
