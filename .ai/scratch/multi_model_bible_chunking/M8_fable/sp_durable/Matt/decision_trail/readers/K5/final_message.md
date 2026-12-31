```json
{"lane":"K5","deliverable_sha256":"2443791f353c0719e0cbeb02d14a5d5c714f600d23747fbc832c205f6b896064","verdict":"fail","grades":{"real":72,"thin":0,"false":0},"stories_false":["M8-Matt-049"],"stories_incomplete":["M8-Matt-014"],"entries_false":["M8-Matt-155","M8-Matt-156"],"entries_incomplete":["M8-Matt-004","M8-Matt-014"],"words_false":[],"decisions_missing":[],"units_checked":3,"row_statements_false":[],"boundary_wrong":[],"not_checked":["RP pilcrow positions","confirm-reader E-file and S-file quotes, and the confirm-reader quotes inside CONFIRM-NOTES-01","Abbott-Smith/LSJ items reported by the lexical layer","'shown beforehand' reasons and the shown_before source file","lemma counts that need the lexical layer (for example G4413, G3735, G3860, G2334, G4578/G4579, G0630, G3027)","WEB 24:20 comma in the 158 row claim (the viewer cannot search the WEB text)","whether the unseen reviewed_rows record states the reason for the medium grade at 157/171 (only the viewer's row fields were searched)"],"e19_selfreport":"I ran no listing and no glob. I did slip twice: `ls /dev/null`, and `ls .../work | grep -c '^d_'`, which listed my own work directory and returned 73. I ran no glob and no recursive search, and I opened every file by its exact path.","limit":"a summary of results, not independent proof"}
```

Fault detail, for relay:
- **M8-Matt-049, story false:** `still_open[1]` repeats RS's claim that WEB marks a paragraph at 9:10. WEB has paragraph starts at 9:9, 9:12 and 9:14 only.
- **M8-Matt-014, entry and story incomplete:** RF's end-review question at 4:1 (rows 013-015 stand or fall together) is missing from the entry's escalation and from the story's `still_open`.
- **M8-Matt-004, entry incomplete:** the escalation attaches the RS/RF 1:17 genealogy questions without saying they lie outside the unit.
- **M8-Matt-155 and M8-Matt-156, entry false (small):**
  - Row 155 lists fix item 106 in `before_after.fix_list_items[3]`, but that item touches only row 156.
  - Row 156 lists fix item 105 in `before_after.fix_list_items[2]`, but that item touches only row 155.

Part 1 units 125, 126 and 127 had 108 statements checked and none false. The 72 Part-2 decisions are in the deliverable in the required order, all graded real.

Deliverable: `C:\Users\lowel\AppData\Local\Temp\claude\s\114047245999\scratchpad\matt_rv\trailread_K5\record_check_K5.json`
